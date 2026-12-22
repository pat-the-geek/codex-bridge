"""Exemple MCP reproductible hors ligne. Aucune option connectée."""
import asyncio
from pathlib import Path
import sys

from mcp import ClientSession, StdioServerParameters
from mcp.client.stdio import stdio_client


async def demo():
    script = Path(__file__).resolve().parents[1] / "debate_mcp.py"
    server = StdioServerParameters(command=sys.executable, args=[str(script), "--demo"])
    async with stdio_client(server) as streams, ClientSession(*streams) as client:
        await client.initialize()

        async def ask(**args):
            response = await client.call_tool("codex_debat", args)
            if response.isError:
                raise RuntimeError(response.content[0].text)
            return response.structuredContent

        prepared = await ask(phase="prepare", question="Comment découper une petite application ?",
                             domain="Application de notes", objective="Faciliter les déploiements",
                             constraints="Deux développeurs et un seul serveur")
        key = prepared["debate"]
        print("Contexte commun —", prepared["brief"])
        await ask(phase="open", debate=key, proposal="Créer des microservices.")
        await ask(phase="challenge", debate=key,
                  critique="Comment publier les modules à des rythmes différents ?")
        last = await ask(phase="review", debate=key, draft="Nous sommes d’accord pour séparer les services.")
        for label, text in last["record"].items():
            print(f"{label} — {text}")
        print("Synthèse simulée — Désaccord sur le coût des déploiements. "
              "Mesurer le besoin de livraisons indépendantes avant de séparer les services.")


if __name__ == "__main__":
    asyncio.run(demo())
