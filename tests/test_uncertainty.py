"""Contrat de relecture v0.4.6 et démonstration sans réseau."""
import json
from importlib.util import find_spec
from pathlib import Path
import subprocess
import sys
import unittest

from debate import Debate, Debates
from debate_simulator import SIGNAL_QUESTION, SIGNAL_REVIEWS, SimulatedSession


class UncertaintyTests(unittest.IsolatedAsyncioTestCase):
    def test_review_instructions(self):
        args = {"draft": "Un triangle figure sur le dossier."}
        prompt = json.loads(Debate(None, {}).prompt("review", args))
        self.assertEqual(prompt["data"], args)
        for phrase in ("relations restent à égalité", "conclusion incertaine",
                       "hypothèse manquante", "vérification concrète"):
            self.assertIn(phrase, prompt["task"])

    async def test_same_uncertainty_different_relations(self):
        pool = Debates((), factory=SimulatedSession)
        self.addAsyncCleanup(pool.close)
        choices = [("inference", "implicit", "missing"),
                   ("unassessed", "absent", "missing"),
                   ("inference", "explicit", "invalid")]
        for draft, (relation, link, reasoning) in zip(SIGNAL_REVIEWS, choices, strict=True):
            with self.subTest(draft=draft):
                prep = await pool.call(dict(phase="prepare", question=SIGNAL_QUESTION,
                    domain="Classement", objective="Établir la priorité",
                    constraints="Triangle visible, légende indisponible."))
                key = prep["debate"]
                session = pool.active[key].session
                await pool.call(dict(phase="open", debate=key, proposal="Probablement prioritaire."))
                await pool.call(dict(phase="challenge", debate=key, critique="Que signifie le symbole ?"))
                result = await pool.call(dict(phase="review", debate=key, draft=draft))
                axes = {k: v for k, v in result.items() if k.endswith("_status") or k == "relation_type"}
                self.assertEqual(axes, dict(premise_status="supported", reasoning_status=reasoning,
                    conclusion_status="uncertain", link_status=link, relation_type=relation))
                self.assertEqual(result["calls"], 3)
                self.assertEqual(result["answer"], SIGNAL_REVIEWS[draft])
                self.assertIn("légende", result["record"]["codex_review"])
                self.assertTrue(session.closed)

    @unittest.skipUnless(find_spec("mcp"), "SDK MCP requis")
    def test_uncertain_stdio(self):
        script = Path(__file__).resolve().parents[1] / "examples" / "debate_demo.py"
        output = subprocess.check_output([sys.executable, str(script), "--uncertain"],
                                         text=True, timeout=30)
        for line in ("relation_type inference", "conclusion_status uncertain",
                     "reasoning_status missing", "link_status implicit"):
            self.assertIn(line, output.splitlines())
        self.assertIn("légende", output)
