"""Read one stored Codex turn over local stdio."""
import argparse
import asyncio
import json
import os
from pathlib import Path
import sys
import tomllib

VERSION = "0.1.1"
CONFIG = Path(__file__).with_name("config.local.toml")


def choose_thread(argument, config=CONFIG):
    if argument:
        return argument
    if value := os.environ.get("CODEX_BRIDGE_THREAD_ID"):
        return value
    if config.is_file():
        with config.open("rb") as stream:
            value = tomllib.load(stream).get("thread_id")
        if isinstance(value, str) and value.strip():
            return value.strip()
    raise ValueError("Fil manquant")


async def main(target, command=("codex",)):
    proc = await asyncio.create_subprocess_exec(
        *command, "app-server", "--listen", "stdio://",
        stdin=asyncio.subprocess.PIPE, stdout=asyncio.subprocess.PIPE,
        limit=32 * 1024 * 1024)

    async def send(obj):
        proc.stdin.write((json.dumps(obj) + "\n").encode())
        await proc.stdin.drain()

    async def request(n, method, params):
        async with asyncio.timeout(30):
            await send(dict(id=n, method=method, params=params))
            while True:
                line = await proc.stdout.readline()
                if not line:
                    raise RuntimeError("Connexion interrompue")
                msg = json.loads(line)
                if "method" in msg:
                    if "id" in msg:
                        raise RuntimeError("Requête serveur non prise en charge")
                    continue
                if msg.get("id") != n:
                    continue
                if "error" in msg:
                    raise RuntimeError(f"{method} : erreur RPC {msg['error'].get('code')}")
                return msg["result"]

    try:
        await request(1, "initialize", {
            "clientInfo": {"name": "codex-bridge", "version": VERSION}})
        await send({"method": "initialized"})
        if target is None:
            page = await request(2, "thread/list", {"limit": 10})
            for thread in page["data"]:
                print(thread["id"], thread.get("updatedAt", ""))
            if not page["data"]:
                print("Aucun fil visible")
            return
        page = await request(2, "thread/turns/list", {
            "threadId": target, "limit": 1,
            "sortDirection": "desc", "itemsView": "full"})
        if not page["data"]:
            print("Aucun tour")
            return
        turn = page["data"][0]
        ms = turn.get("durationMs")
        print("État :", turn["status"])
        print("Durée :", "indéterminée" if ms is None else f"{ms/1000:.3f} s")
        texts = [i["text"] for i in turn.get("items") or []
                 if i.get("type") == "agentMessage"
                 and i.get("phase") == "final_answer" and i.get("text")]
        print("\n".join(texts) or "Aucune réponse finale dans ce tour")
    finally:
        if proc.returncode is None:
            try:
                proc.terminate()
                await asyncio.wait_for(proc.wait(), 5)
            except TimeoutError:
                proc.kill()
                await proc.wait()
            except ProcessLookupError:
                await proc.wait()


def cli():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--version", action="version", version=VERSION)
    group = parser.add_mutually_exclusive_group()
    group.add_argument("--list", action="store_true", help="Lister dix fils au plus")
    group.add_argument("thread_id", nargs="?", help="Identifiant du fil à lire")
    args = parser.parse_args()
    try:
        target = None if args.list else choose_thread(args.thread_id)
    except (OSError, ValueError):
        parser.error("Fil absent ou configuration invalide. Essayez --list ou un ID.")
    try:
        asyncio.run(main(target))
    except FileNotFoundError:
        sys.exit("Codex introuvable dans le PATH")
    except TimeoutError:
        sys.exit("Délai de 30 s dépassé")
    except RuntimeError as exc:
        sys.exit(str(exc))
    except (OSError, ValueError, KeyError, TypeError, AttributeError) as exc:
        sys.exit(f"Échec de lecture ({type(exc).__name__})")


if __name__ == "__main__":
    cli()
