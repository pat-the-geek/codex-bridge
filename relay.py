"""Client MCP ponctuel pour une session locale disposant d’un terminal."""
import argparse
import asyncio
from pathlib import Path
import sys

from mcp import ClientSession, StdioServerParameters
from mcp.client.stdio import stdio_client


async def relay(text, mode):
    server = StdioServerParameters(command=sys.executable,
                                   args=[str(Path(__file__).with_name("bridge_mcp.py")), mode])
    async with stdio_client(server) as streams, ClientSession(*streams) as client:
        await client.initialize()
        reply = await client.call_tool("codex_dialogue", {"text": text})
        if reply.is_error:
            return None
        return reply.structured_content["text"]


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    mode = parser.add_mutually_exclusive_group(required=True)
    mode.add_argument("--demo", action="store_true")
    mode.add_argument("--live", action="store_true")
    options = parser.parse_args()
    prompt = sys.stdin.read(16386).rstrip("\n")
    if not 0 < len(prompt) <= 16384 or not prompt.strip():
        parser.error("Texte attendu de 1 à 16384 caractères")
    try:
        answer = asyncio.run(asyncio.wait_for(
            relay(prompt, "--demo" if options.demo else "--live"), 110))
    except Exception:
        sys.exit("Transport MCP interrompu. Vérifier avant toute nouvelle demande.")
    if answer is None:
        sys.exit("Échec de la demande MCP")
    print(answer)
