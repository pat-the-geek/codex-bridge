"""Transport commun aux deux serveurs MCP et choix du CLI embarqué."""
from contextlib import asynccontextmanager
import json

import anyio
from codex_cli_bin import bundled_codex_path
from mcp import types
from mcp.server import Server
from mcp.server.stdio import stdio_server

from dialogue import live_command


def mcp_command():
    return live_command(str(bundled_codex_path()))


async def serve_tool(name, version, tool, call, close):
    @asynccontextmanager
    async def lifespan(server):
        try:
            yield {}
        finally:
            with anyio.CancelScope(shield=True):
                await close()

    async def tools(ctx, params):
        return types.ListToolsResult(tools=[tool])

    async def dispatch(ctx, params):
        # Les contrôles locaux évitent de renvoyer les entrées dans les erreurs.
        result = await call(params.name, params.arguments or {})
        if isinstance(result, types.CallToolResult):
            return result
        return types.CallToolResult(
            content=[types.TextContent(type="text", text=json.dumps(result, ensure_ascii=False))],
            structured_content=result,
        )

    server = Server(name, version=version, lifespan=lifespan,
                    on_list_tools=tools, on_call_tool=dispatch)
    async with stdio_server() as streams:
        await server.run(*streams, server.create_initialization_options())
