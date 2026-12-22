import asyncio
import json
import os
from pathlib import Path
import subprocess
import sys
import tempfile
import unittest
from unittest.mock import patch

from dialogue import Bridge, DEMO, live_command


class DialogueTests(unittest.IsolatedAsyncioTestCase):
    async def asyncSetUp(self):
        self.results = asyncio.Queue()
        self.bridge = Bridge(DEMO, self.results.put_nowait, timeout=3, grace=0.3)
        self.addAsyncCleanup(self.bridge.close)

    def send(self, key, text, conversation="a"):
        self.bridge.submit(dict(id=key, conversation=conversation, text=text))

    async def result(self):
        return await asyncio.wait_for(self.results.get(), 5)

    async def test_two_turns_no_repeated_or_foreign_output(self):
        for n, text in enumerate(["/events", "/snapshot"], 1):
            self.send(str(n), text)
            self.assertEqual(await self.result(), dict(
                id=str(n), status="completed", durationMs=0, text=f"{n} — {text}"))
        self.assertTrue(self.results.empty())

    async def test_parallel_and_busy(self):
        self.send("1", "/slow")
        self.send("2", "ignored")
        self.send("3", "bonjour", "b")
        self.assertEqual(await self.result(), dict(id="2", status="busy"))
        answers = [await self.result(), await self.result()]
        self.assertEqual({x["id"]: x["text"] for x in answers},
                         {"1": "1 — /slow", "3": "1 — bonjour"})

    async def test_duplicate_and_empty(self):
        self.send("1", "/empty")
        self.assertEqual((await self.result())["text"], "")
        self.send("1", "again")
        self.assertEqual(await self.result(), dict(id="1", status="duplicate"))

    async def test_cancel(self):
        self.send("1", "/wait")
        async with asyncio.timeout(2):
            while not self.bridge.sessions["a"].turn:
                await asyncio.sleep(.01)
        self.bridge.submit({"cancel": "1"})
        self.assertEqual(await self.result(), dict(
            id="1", status="interrupted", durationMs=None, text=""))

    async def test_unconfirmed_timeout(self):
        self.bridge.timeout = .5
        self.send("1", "/timeout")
        self.assertEqual(await self.result(), dict(id="1", status="unknown"))

    async def test_fail_closed(self):
        for text, status in [("/error", "error"), ("/approval", "refused"),
                             ("/disconnect", "unknown")]:
            self.send(text, text, text)
            self.assertEqual(await self.result(), dict(id=text, status=status))
            self.send(text+"2", "again", text)
            self.assertEqual((await self.result())["status"], "closed")

    async def test_invalid_input(self):
        for obj in [None, {}, {"id": "1", "text": "x", "conversation": []}]:
            self.bridge.submit(obj)
            self.assertEqual((await self.result())["status"], "invalid")

    async def test_cancel_before_start(self):
        self.send("1", "/wait")
        self.bridge.submit({"cancel": "1"})
        self.assertEqual(await self.result(), dict(id="1", status="cancelled"))
        self.assertIsNone(self.bridge.sessions["a"].proc)


class ClientTests(unittest.TestCase):
    def test_cli_demo(self):
        root = Path(__file__).resolve().parents[1]
        proc = subprocess.run([sys.executable, root / "examples/client.py"],
                              capture_output=True, text=True, check=True, timeout=10)
        self.assertIn("Tour 2 — 2 —", proc.stdout)
        self.assertEqual(proc.stderr, "")

    def test_disable_mcp(self):
        with tempfile.TemporaryDirectory() as home, patch.dict(os.environ, CODEX_HOME=home):
            (Path(home) / "config.toml").write_text('[mcp_servers.demo-test]\ncommand="demo"')
            self.assertIn("mcp_servers.demo-test.enabled=false", live_command())

    def test_json_lines_and_eof(self):
        script = Path(__file__).resolve().parents[1] / "dialogue.py"
        proc = subprocess.run([sys.executable, script, "--demo"], text=True,
                              input='bad json\n{"id":"i","conversation":"c","text":"ok"}\n',
                              capture_output=True, check=True, timeout=10)
        bad, good = map(json.loads, proc.stdout.splitlines())
        self.assertEqual(bad, dict(id=None, status="invalid"))
        self.assertEqual(good["text"], "1 — ok")
