"""Exemple MCP reproductible hors ligne. Aucune option connectée."""
import argparse
import asyncio
from pathlib import Path
import sys

from mcp import ClientSession, StdioServerParameters
from mcp.client.stdio import stdio_client


async def demo(check=False):
    script = Path(__file__).resolve().parents[1] / "debate_mcp.py"
    server = StdioServerParameters(command=sys.executable, args=[str(script), "--demo"])
    async with stdio_client(server) as streams, ClientSession(*streams) as client:
        await client.initialize()

        async def ask(**args):
            response = await client.call_tool("codex_debat", args)
            if response.isError:
                raise RuntimeError(response.content[0].text)
            return response.structuredContent

        if check:
            prepared = await ask(phase="prepare",
                                 question="Peut-on stocker les 200 photos de 2 Mo dans 300 Mo ?",
                                 domain="Stockage", objective="Conserver les originaux",
                                 constraints="Aucune compression")
            key = prepared["debate"]
            await ask(phase="open", debate=key, proposal="Oui, 200 Mo suffisent.")
            await ask(phase="challenge", debate=key, critique="Quelle marge reste-t-il ?")
            last = await ask(phase="review", debate=key, draft="Nous prévoyons 200 Mo.")
            print("Simulation —", last["calls"], "appels")
            for name in ("chatgpt_initial", "codex_initial", "codex_review"):
                print(name, last["record"][name])
            print("premise_status", last["premise_status"])
            return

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
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--check", action="store_true", help="Simuler une erreur commune")
    asyncio.run(demo(parser.parse_args().check))
