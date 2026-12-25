"""Deux processus MCP successifs, sans compte ni réseau."""
import asyncio
from pathlib import Path
import sys

from mcp import ClientSession, StdioServerParameters
from mcp.client.stdio import stdio_client

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))
from quality_simulator import QUESTIONS, SUMMARY


async def run(questions, **options):
    server = StdioServerParameters(command=sys.executable, args=[str(ROOT / "bridge_mcp.py"), "--demo"])
    async with stdio_client(server) as streams, ClientSession(*streams) as client:
        await client.initialize()
        for question in questions:
            print("\nChatGPT simulé —", question)
            response = await client.call_tool("codex_dialogue", dict(text=question, quality=True, **options))
            if response.is_error:
                raise RuntimeError(response.content[0].text)
            row = response.structured_content
            options = dict(conversation=row["conversation"])
            print("Codex simulé")
            for key, value in row["quality"].items():
                print(" ", key, "—", value)


async def main():
    await run(QUESTIONS[:2])
    print("\nServeur arrêté. Résumé fictif approuvé pour la reprise", SUMMARY)
    await run([QUESTIONS[2], "Un essai contrôlé sur la copie confirme un effet de la purge."],
              resume=SUMMARY)


if __name__ == "__main__":
    asyncio.run(main())
