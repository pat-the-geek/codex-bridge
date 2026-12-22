"""Essai connecté via le client MCP de Codex App Server, avec deux textes fixes."""
import asyncio
import json
from pathlib import Path
import sys

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))
from dialogue import Session, live_command, LIMIT


async def check():
    client = Session(live_command())
    try:
        client.proc = await asyncio.create_subprocess_exec(
            *client.command, "app-server", "--listen", "stdio://", cwd=ROOT,
            stdin=asyncio.subprocess.PIPE, stdout=asyncio.subprocess.PIPE,
            stderr=asyncio.subprocess.DEVNULL, limit=LIMIT)
        await client.request("initialize", clientInfo=dict(name="bridge-check", version="0.3.0"))
        await client.send(method="initialized")
        catalog = await client.request("model/list")
        model = next(m["model"] for m in catalog["data"] if m["isDefault"])
        thread = await client.request("thread/start", model=model, ephemeral=True,
                                      sandbox="read-only", approvalPolicy="never")
        args = {}
        for index, text in enumerate(("Réponds uniquement BRIDGE_OK",
                                      "Répète ta réponse précédente"), 1):
            args["text"] = text
            result = await client.request("mcpServer/tool/call", threadId=thread["thread"]["id"],
                                          server="codex-bridge", tool="codex_dialogue",
                                          arguments=args)
            if result.get("isError"):
                sys.exit("Échec de l’appel MCP")
            answer = result.get("structuredContent") or json.loads(result["content"][0]["text"])
            if answer["text"].strip() != "BRIDGE_OK" or answer["status"] != "completed":
                sys.exit("Réponse inattendue")
            args["conversation"] = answer["conversation"]
            print(f"Tour MCP {index} — BRIDGE_OK", flush=True)
    finally:
        await client.close()


if __name__ == "__main__":
    try:
        asyncio.run(asyncio.wait_for(check(), 240))
    except (RuntimeError, TimeoutError, OSError, EOFError, ValueError, KeyError) as exc:
        sys.exit(f"Échec du contrôle MCP ({type(exc).__name__})")
