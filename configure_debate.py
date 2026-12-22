"""Enregistrer uniquement le serveur v0.4 dans le projet courant."""
import json
from pathlib import Path
import shutil
import sys
import tomllib


def install(root, codex):
    python = root / ".venv/bin/python"
    if not python.exists() or not codex:
        raise ValueError("Préparer .venv et le CLI Codex.")
    folder = root / ".codex"
    path = folder / "config.toml"
    if folder.is_symlink() or path.is_symlink():
        raise ValueError("Vérifier le chemin de la configuration.")
    folder.mkdir(mode=0o700, exist_ok=True)
    original = path.read_bytes() if path.exists() else b""
    base = tomllib.loads(original.decode())
    servers = base.setdefault("mcp_servers", {})
    if "codex-debate" in servers:
        return False
    env_path = str(Path(codex).absolute().parent) + ":/usr/bin:/bin:/usr/sbin:/sbin"
    entry = dict(command=str(python), args=[str(root / "debate_mcp.py"), "--live"],
                 tool_timeout_sec=110, enabled_tools=["codex_debat"])
    block = "\n[mcp_servers.codex-debate]\n"
    for name, value in entry.items():
        block += f"{name} = {json.dumps(value, ensure_ascii=False)}\n"
    block += f"\n[mcp_servers.codex-debate.env]\nPATH = {json.dumps(env_path, ensure_ascii=False)}\n"
    servers["codex-debate"] = dict(entry, env=dict(PATH=env_path))
    if tomllib.loads(original.decode() + block) != base:
        raise ValueError("Configuration incompatible")
    with path.open("ab") as stream:
        if path.read_bytes() != original:
            raise ValueError("Configuration modifiée pendant la préparation")
        stream.write(block.encode())
    return True


if __name__ == "__main__":
    try:
        added = install(Path(__file__).resolve().parent, shutil.which("codex"))
        print("Serveur ajouté au projet." if added else "Déclaration existante conservée.")
    except (ValueError, OSError) as exc:
        sys.exit(str(exc))
