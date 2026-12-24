import sys
import unittest
from pathlib import Path
from importlib.util import find_spec

if find_spec("mcp") is None:
    raise unittest.SkipTest("Utiliser .venv/bin/python avec le SDK MCP")

from mcp import ClientSession, StdioServerParameters
from mcp.client.stdio import stdio_client
from debate_simulator import CASES


class TransportTests(unittest.IsolatedAsyncioTestCase):
    async def test_full_stdio_debate(self):
        server = StdioServerParameters(command=sys.executable, args=[
            str(Path(__file__).resolve().parents[1] / "debate_mcp.py"), "--demo"])
        async with stdio_client(server) as streams, ClientSession(*streams) as client:
            await client.initialize()
            self.assertEqual([t.name for t in (await client.list_tools()).tools], ["codex_debat"])

            async def call(**args):
                return await client.call_tool("codex_debat", args)

            question, proposal, alternative, objection = CASES[1]
            invalid = await call(phase="open", question=question, proposal=proposal, extra="privé")
            self.assertTrue(invalid.is_error)
            self.assertNotIn("privé", str(invalid))
            first = (await call(phase="open", question=question, proposal=proposal)).structured_content
            key = first["debate"]
            self.assertEqual(first["answer"], alternative)
            second = (await call(phase="challenge", debate=key, critique="Coût ?")).structured_content
            self.assertEqual(second["answer"], objection)
            third = await call(phase="review", debate=key, draft="Consensus.")
            self.assertEqual(third.structured_content["calls"], 3)
            self.assertNotIn(key, str(third))
            self.assertIn(objection, third.structured_content["answer"])
            self.assertTrue((await call(phase="review", debate=key, draft="Encore")).is_error)
