"""Créer la configuration locale du projet, sans écraser un fichier existant."""
import json
from pathlib import Path
import shutil
import sys
import tomllib

root = Path(__file__).resolve().parent
python = root / ".venv/bin/python"
codex = shutil.which("codex")
if not python.exists() or not codex:
    sys.exit("Installer le CLI et préparer .venv avant la configuration.")
folder = root / ".codex"
folder.mkdir(mode=0o700, exist_ok=True)
path = folder / "config.toml"
if path.exists():
    sys.exit("Configuration existante conservée. Voir docs/mcp.md.")
config = f"""[mcp_servers.codex-bridge]
command = {json.dumps(str(python), ensure_ascii=False)}
args = [{json.dumps(str(root / 'bridge_mcp.py'), ensure_ascii=False)}, "--live"]
tool_timeout_sec = 110
enabled_tools = ["codex_dialogue"]

[mcp_servers.codex-bridge.env]
PATH = {json.dumps(str(Path(codex).parent) + ":/usr/bin:/bin:/usr/sbin:/sbin", ensure_ascii=False)}
"""
tomllib.loads(config)
with path.open("x") as stream:
    stream.write(config)
