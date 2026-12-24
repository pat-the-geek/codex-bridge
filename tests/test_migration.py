"""Contrat MCP 2 et CLI local de la v0.4.7."""
import json
import os
import subprocess
import sys
import tempfile
import unittest
from importlib.metadata import version
from importlib.util import find_spec
from pathlib import Path
from unittest.mock import patch


@unittest.skipUnless(find_spec("mcp"), "SDK MCP requis")
class MigrationTests(unittest.IsolatedAsyncioTestCase):
    def test_local_cli_without_path(self):
        from mcp_runtime import mcp_command
        self.assertEqual(version("mcp"), "2.4.1")
        self.assertEqual(version("openai-codex-cli-bin"), "0.180.0")
        with tempfile.TemporaryDirectory() as home, patch.dict(
                os.environ, {"CODEX_HOME": home, "PATH": ""}):
            (Path(home) / "config.toml").write_text("[mcp_servers.example]\n")
            cmd = mcp_command()
            self.assertTrue(Path(cmd[0]).is_absolute())
            self.assertIn("mcp_servers.example.enabled=false", cmd)
            self.assertIn("shell_tool", cmd)
            output = subprocess.check_output([cmd[0], "--version"], timeout=15, text=True)
            self.assertEqual(output.strip(), "codex-cli 0.180.0")

    async def test_result_formats(self):
        from mcp import ClientSession, StdioServerParameters
        from mcp.client.stdio import stdio_client
        for script, tool, args in [
            ("bridge_mcp.py", "codex_dialogue", {"text": "écho"}),
            ("debate_mcp.py", "codex_debat", {"phase": "prepare"}),
        ]:
            path = Path(__file__).resolve().parents[1] / script
            server = StdioServerParameters(command=sys.executable, args=[str(path), "--demo"])
            async with stdio_client(server) as pipes, ClientSession(*pipes) as client:
                await client.initialize()
                reply = await client.call_tool(tool, args)
                self.assertFalse(reply.is_error)
                self.assertEqual(json.loads(reply.content[0].text), reply.structured_content)
                error = await client.call_tool(tool, dict(args, extra="NE_PAS_REPRENDRE"))
                self.assertTrue(error.is_error)
                self.assertNotIn("NE_PAS_REPRENDRE", str(error))
                self.assertIsNone(error.structured_content)
