"""Deux demandes successives, sans interaction manuelle."""
import argparse
import json
from pathlib import Path
import subprocess
import sys

parser = argparse.ArgumentParser()
parser.add_argument("--live", action="store_true", help="Envoyer deux messages à Codex")
live = parser.parse_args().live
script = Path(__file__).resolve().parents[1] / "dialogue.py"
with subprocess.Popen([sys.executable, script, "--live" if live else "--demo"],
                      stdin=subprocess.PIPE, stdout=subprocess.PIPE, text=True) as proc:
    for n, prompt in enumerate(["Réponds uniquement BRIDGE_OK", "Répète ta réponse précédente"], 1):
        request = dict(id=str(n), conversation="demo", text=prompt)
        print(json.dumps(request), file=proc.stdin, flush=True)
        answer = json.loads(proc.stdout.readline())
        expected = "BRIDGE_OK" if live else f"{n} — {prompt}"
        if (answer["id"] != str(n) or answer["status"] != "completed"
                or answer["text"].strip() != expected):
            sys.exit(f"Tour {n} : {answer['status']}, résultat inattendu")
        print(f"Tour {n} — {expected}", flush=True)
