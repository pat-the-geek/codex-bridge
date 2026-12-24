"""Dialogue JSON par ligne avec un App Server éphémère par conversation."""
import argparse
import asyncio
import json
import os
import re
from pathlib import Path
import sys
import tempfile
import tomllib

VERSION = "0.2.0"
DEMO = (sys.executable, str(Path(__file__).resolve().parent / "examples/dialogue_server.py"))
LIMIT = 32 * 1024 * 1024


def live_command(executable="codex"):
    command = [executable]
    for feature in ("apps", "plugins", "hooks", "shell_tool", "unified_exec", "multi_agent"):
        command.extend(["--disable", feature])
    home = Path(os.environ.get("CODEX_HOME", Path.home() / ".codex"))
    config = home / "config.toml"
    if config.is_file():
        with config.open("rb") as stream:
            servers = tomllib.load(stream).get("mcp_servers", {})
        for name in servers:
            if not re.fullmatch(r"[a-zA-Z0-9_-]+", name):
                raise ValueError
            command.extend(["-c", f"mcp_servers.{name}.enabled=false"])
    return tuple(command)


class Rejected(Exception):
    pass


class Session:
    def __init__(self, command):
        self.command = command
        self.proc = self.thread = self.turn = self.task = None
        self.closed = False
        self.seq = 0
        self.folder = None

    async def send(self, **obj):
        self.proc.stdin.write((json.dumps(obj) + "\n").encode())
        await self.proc.stdin.drain()

    async def receive(self):
        line = await self.proc.stdout.readline()
        if not line:
            raise EOFError
        obj = json.loads(line)
        if "method" in obj and "id" in obj:
            await self.send(id=obj["id"], error=dict(code=-32601, message="Unsupported"))
            raise Rejected
        return obj

    async def request(self, method, **params):
        self.seq += 1
        await self.send(id=self.seq, method=method, params=params)
        while True:
            obj = await self.receive()
            if obj.get("id") == self.seq:
                if "error" in obj:
                    raise RuntimeError
                return obj["result"]

    async def start(self):
        self.folder = tempfile.TemporaryDirectory()
        self.proc = await asyncio.create_subprocess_exec(
            *self.command, "app-server", "--listen", "stdio://",
            cwd=self.folder.name, stdin=asyncio.subprocess.PIPE,
            stdout=asyncio.subprocess.PIPE, stderr=asyncio.subprocess.DEVNULL,
            limit=LIMIT)
        await self.request("initialize", clientInfo=dict(name="codex-bridge", version=VERSION))
        await self.send(method="initialized")
        catalog = await self.request("model/list")
        model = next((m["model"] for m in catalog["data"] if m["isDefault"]), None)
        if not model:
            raise RuntimeError
        result = await self.request(
            "thread/start", model=model, ephemeral=True, sandbox="read-only", approvalPolicy="never",
            config={"web_search": "disabled"},
            developerInstructions="Respond only in text. Never use tools or access files.")
        self.thread = result["thread"]["id"]

    async def exchange(self, text):
        if self.proc is None:
            await self.start()
        result = await self.request("turn/start", threadId=self.thread,
                                    input=[dict(type="text", text=text)])
        self.turn = result["turn"]["id"]
        messages = {}

        def collect(item):
            if (item.get("type") == "agentMessage" and
                    item.get("phase") == "final_answer" and item.get("text")):
                messages[item["id"]] = item["text"]

        while True:
            obj = await self.receive()
            p = obj.get("params", {})
            if p.get("threadId") != self.thread:
                continue
            if obj.get("method") == "item/completed" and p.get("turnId") == self.turn:
                collect(p["item"])
            if obj.get("method") != "turn/completed" or p["turn"]["id"] != self.turn:
                continue
            turn = p["turn"]
            for item in turn.get("items") or []:
                collect(item)
            status = turn["status"]
            if status not in ("interrupted", "completed", "failed"):
                raise ValueError
            return dict(status=status, durationMs=turn.get("durationMs"),
                        text="\n".join(messages.values()) if status == "completed" else "")

    async def run(self, text, cancel, timeout, grace):
        if cancel.is_set():
            return dict(status="cancelled")
        self.turn = None
        worker = asyncio.create_task(self.exchange(text))
        signal = asyncio.create_task(cancel.wait())
        try:
            done, _ = await asyncio.wait([worker, signal], timeout=timeout,
                                         return_when=asyncio.FIRST_COMPLETED)
            if worker in done:
                return worker.result()
            if self.turn is None:
                return dict(status="unknown")
            async with asyncio.timeout(grace):
                self.seq += 1
                await self.send(id=self.seq, method="turn/interrupt",
                                params=dict(threadId=self.thread, turnId=self.turn))
                return await worker
        except Rejected:
            return dict(status="refused")
        except (RuntimeError, FileNotFoundError):
            return dict(status="error")
        except (EOFError, OSError, ValueError, KeyError, TypeError, AttributeError):
            return dict(status="unknown")
        finally:
            for task in (worker, signal):
                task.cancel()
            await asyncio.gather(worker, signal, return_exceptions=True)
            self.turn = None

    async def close(self):
        self.closed = True
        if self.proc and self.proc.returncode is None:
            try:
                self.proc.terminate()
                await asyncio.wait_for(self.proc.wait(), 3)
            except TimeoutError:
                self.proc.kill()
                await self.proc.wait()
            except ProcessLookupError:
                await self.proc.wait()
        if self.folder:
            self.folder.cleanup()


class Bridge:
    def __init__(self, command, emit, timeout=90, grace=5):
        self.command, self.emit = command, emit
        self.timeout, self.grace = timeout, grace
        self.sessions, self.pending, self.seen = {}, {}, set()

    def submit(self, obj):
        if isinstance(obj, dict) and set(obj) == {"cancel"}:
            key = obj["cancel"]
            if isinstance(key, str) and key in self.pending:
                self.pending[key].set()
            else:
                self.emit(dict(id=None, status="invalid"))
            return
        if (not isinstance(obj, dict) or set(obj) != {"id", "conversation", "text"}
                or not all(isinstance(v, str) and v.strip() for v in obj.values())):
            self.emit(dict(id=None, status="invalid"))
            return
        key, name = obj["id"], obj["conversation"]
        if key in self.seen:
            self.emit(dict(id=key, status="duplicate"))
            return
        self.seen.add(key)
        if name not in self.sessions:
            if len(self.sessions) >= 8:
                self.emit(dict(id=key, status="capacity"))
                return
            self.sessions[name] = Session(self.command)
        session = self.sessions[name]
        if session.closed or (session.task and not session.task.done()):
            self.emit(dict(id=key, status="closed" if session.closed else "busy"))
            return
        self.pending[key] = asyncio.Event()
        session.task = asyncio.create_task(self.answer(session, key, obj["text"]))

    async def answer(self, session, key, text):
        result = await session.run(text, self.pending[key], self.timeout, self.grace)
        del self.pending[key]
        if result["status"] in ("unknown", "error", "refused"):
            await session.close()
        self.emit(dict(id=key, **result))

    async def close(self):
        try:
            await asyncio.gather(*(s.task for s in self.sessions.values() if s.task))
        finally:
            await asyncio.gather(*(s.close() for s in self.sessions.values() if not s.closed))


async def serve(command):
    bridge = Bridge(command, lambda obj: print(json.dumps(obj), flush=True))
    try:
        while line := await asyncio.to_thread(sys.stdin.buffer.readline):
            try:
                obj = json.loads(line)
            except (ValueError, RecursionError):
                obj = None
            bridge.submit(obj)
    finally:
        if asyncio.current_task().cancelling():
            for event in bridge.pending.values():
                event.set()
        await bridge.close()


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--version", action="version", version=VERSION)
    modes = parser.add_mutually_exclusive_group(required=True)
    modes.add_argument("--demo", action="store_true", help="Serveur fictif hors ligne")
    modes.add_argument("--live", action="store_true", help="Envoyer les textes à Codex")
    args = parser.parse_args()
    try:
        asyncio.run(serve(DEMO if args.demo else live_command()))
    except (OSError, ValueError):
        sys.exit("Erreur de configuration ou de transport")
    except KeyboardInterrupt:
        sys.exit(130)
