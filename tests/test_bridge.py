import asyncio
import contextlib
import io
import os
from pathlib import Path
import sys
import tempfile
import unittest
from unittest.mock import patch

import codex_bridge as bridge


class ProtocolTests(unittest.TestCase):
    def read(self, target):
        server = Path(__file__).resolve().parents[1] / "examples" / "demo.py"
        with contextlib.redirect_stdout(io.StringIO()) as output:
            asyncio.run(bridge.main(target, (sys.executable, str(server))))
        return output.getvalue()

    def test_final_only(self):
        self.assertEqual(self.read("demo"), "État : completed\nDurée : 1.250 s\nBRIDGE_OK\n")

    def test_interrupted(self):
        for scenario in ("interrupted", "missing"):
            with self.subTest(scenario=scenario):
                self.assertEqual(
                    self.read(scenario),
                    "État : interrupted\nDurée : indéterminée\n"
                    "Aucune réponse finale dans ce tour\n",
                )

    def test_zero_duration_is_known(self):
        self.assertIn("Durée : 0.000 s", self.read("zero"))

    def test_large_line_and_stream_limit(self):
        # Le vrai sous-processus émet une ligne de plus de 128 Kio.
        with patch("asyncio.create_subprocess_exec",
                   wraps=asyncio.create_subprocess_exec) as spawn:
            output = self.read("large")
        self.assertEqual(spawn.await_args.kwargs["limit"], 32 * 1024 * 1024)
        self.assertEqual(output, "État : completed\nDurée : 1.250 s\nBRIDGE_OK\n")

    def test_list(self):
        self.assertEqual(self.read(None), "demo 100\n")

    def test_empty(self):
        self.assertEqual(self.read("empty"), "Aucun tour\n")

    def test_disconnect(self):
        with self.assertRaisesRegex(RuntimeError, "Connexion interrompue"):
            self.read("closed")

    def test_error_without_payload(self):
        with self.assertRaises(RuntimeError) as error:
            self.read("error")
        self.assertEqual(str(error.exception), "thread/turns/list : erreur RPC -1")


class ConfigTests(unittest.TestCase):
    @patch.dict(os.environ, {}, clear=True)
    def test_priority(self):
        with tempfile.TemporaryDirectory() as folder:
            config = Path(folder) / "local.toml"
            with self.assertRaises(ValueError):
                bridge.choose_thread(None, config)
            config.write_text('thread_id = "local"')
            self.assertEqual(bridge.choose_thread(None, config), "local")
            os.environ["CODEX_BRIDGE_THREAD_ID"] = "env"
            self.assertEqual(bridge.choose_thread(None, config), "env")
            self.assertEqual(bridge.choose_thread("cli", config), "cli")
