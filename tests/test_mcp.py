"""Intégration locale via un vrai client MCP stdio, sans compte."""
import asyncio
from contextlib import asynccontextmanager
from pathlib import Path
import sys
import subprocess
from importlib.util import find_spec
import unittest

if find_spec("mcp") is None:
    raise unittest.SkipTest("SDK MCP facultatif absent. Utiliser .venv/bin/python.")

from mcp import ClientSession, StdioServerParameters
from mcp.client.stdio import stdio_client

SCRIPT = Path(__file__).resolve().parents[1] / "bridge_mcp.py"


@asynccontextmanager
async def client():
    server = StdioServerParameters(command=sys.executable, args=[str(SCRIPT), "--demo"])
    async with stdio_client(server) as streams, ClientSession(*streams) as session:
        await session.initialize()
        yield session


async def ask(session, text, **options):
    return await session.call_tool("codex_dialogue", {"text": text, **options})


class MCPTests(unittest.IsolatedAsyncioTestCase):
    async def test_discovery(self):
        async with client() as c:
            tools = (await c.list_tools()).tools
            self.assertEqual([t.name for t in tools], ["codex_dialogue"])
            self.assertEqual(tools[0].input_schema["required"], ["text"])
            self.assertEqual(set(tools[0].input_schema["properties"]), {"text", "conversation", "quality", "resume"})

    async def test_follow_up_and_isolation(self):
        async with client() as c:
            first = (await ask(c, "alpha")).structured_content
            second = (await ask(c, "beta")).structured_content
            self.assertNotEqual(first["conversation"], second["conversation"])
            reply = await ask(c, "suite", conversation=first["conversation"])
            self.assertEqual(reply.structured_content["text"], "2 — suite")
            self.assertEqual(reply.structured_content["durationMs"], 0)
            handle = first["conversation"]
        async with client() as other:
            self.assertTrue((await ask(other, "suite", conversation=handle)).is_error)

    async def test_refuse_bad_arguments(self):
        async with client() as c:
            for args in [{"text": ""}, {"text": "x" * 16385}, {"text": "x", "threadId": "private"},
                         {"text": "x", "conversation": "private"}]:
                self.assertTrue((await c.call_tool("codex_dialogue", args)).is_error)

    async def test_no_server_details(self):
        async with client() as c:
            for text in ["/error", "/approval", "/disconnect"]:
                result = await ask(c, text)
                self.assertTrue(result.is_error)
                self.assertNotIn("secret", str(result))

    async def test_parallel(self):
        async with client() as c:
            a, b = await asyncio.gather(ask(c, "/slow"), ask(c, "fast"))
            self.assertEqual(a.structured_content["text"], "1 — /slow")
            self.assertEqual(b.structured_content["text"], "1 — fast")

    async def test_busy_and_expiry(self):
        from bridge_mcp import Conversations
        from dialogue import DEMO
        pool = Conversations(DEMO, idle=.05)
        self.addAsyncCleanup(pool.close)
        first = await pool.call("codex_dialogue", {"text": "A"})
        args = dict(text="/slow", conversation=first["conversation"])
        active = asyncio.create_task(pool.call("codex_dialogue", args))
        await asyncio.sleep(0)
        self.assertEqual((await pool.call("codex_dialogue", args)).content[0].text, "busy")
        self.assertEqual((await active)["text"], "2 — /slow")
        await asyncio.sleep(.1)
        self.assertEqual((await pool.call("codex_dialogue", args)).content[0].text, "expired")

    async def test_cancel_discards_handle(self):
        from bridge_mcp import Conversations
        from dialogue import DEMO
        pool = Conversations(DEMO)
        self.addAsyncCleanup(pool.close)
        first = await pool.call("codex_dialogue", {"text": "A"})
        args = dict(text="/wait", conversation=first["conversation"])
        active = asyncio.create_task(pool.call("codex_dialogue", args))
        async with asyncio.timeout(2):
            while not pool.sessions[first["conversation"]].turn:
                await asyncio.sleep(.01)
        active.cancel()
        with self.assertRaises(asyncio.CancelledError):
            await active
        self.assertFalse(pool.sessions)


class RelayTests(unittest.TestCase):
    def test_relay(self):
        cmd = [sys.executable, SCRIPT.with_name("relay.py"), "--demo"]
        proc = subprocess.run(cmd, input="Bonjour\n", text=True, capture_output=True, timeout=10)
        self.assertEqual(proc.returncode, 0)
        self.assertEqual(proc.stdout, "1 — Bonjour\n")
        self.assertEqual(proc.stderr, "")
