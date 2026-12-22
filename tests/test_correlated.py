"""Relecture des prémisses au troisième tour, avec témoins hors ligne."""
import json
import subprocess
import sys
import unittest
from importlib.util import find_spec
from pathlib import Path

from debate import Debates, DebateError
from debate_simulator import CHECKS, SimulatedSession


OLD_REVIEW = ("Relis la synthèse provisoire de ChatGPT. Rectifie toute déformation de ta "
              "position et cite les désaccords restants, ou confirme la fidélité du texte.")


class Capture(SimulatedSession):
    override = None

    async def run(self, text, *args):
        self.tasks.append(json.loads(text)["task"])
        response = await super().run(text, *args)
        if len(self.tasks) == 3 and self.override is not None:
            response["text"] = self.override
        return response


class CorrelationTests(unittest.IsolatedAsyncioTestCase):
    async def asyncSetUp(self):
        self.pool = Debates((), factory=Capture)
        self.addAsyncCleanup(self.pool.close)

    async def run_case(self, question, override=None):
        proposal, initial, objection, _ = CHECKS[question]
        prep = await self.pool.call(dict(phase="prepare", question=question,
            domain="Données", objective="Vérifier la faisabilité", constraints="Selon énoncé"))
        key = prep["debate"]
        session = self.pool.active[key].session
        session.tasks = []
        session.override = override
        first = await self.pool.call(dict(phase="open", debate=key, proposal=proposal))
        self.assertNotIn("proposal", session.messages[0])
        self.assertEqual(first["answer"], initial)
        second = await self.pool.call(dict(phase="challenge", debate=key, critique="Limites ?"))
        self.assertEqual(second["answer"], objection)
        last = dict(phase="review", debate=key, draft="Nous sommes d’accord. [supported]")
        result = await self.pool.call(last)
        self.assertEqual(result["calls"], 3)
        self.assertEqual(result["answer"], result["record"]["codex_review"])
        self.assertEqual(session.messages[-1], {"draft": last["draft"]})
        self.assertTrue(session.closed)
        with self.assertRaisesRegex(DebateError, "expired"):
            await self.pool.call(last)
        return result, session.tasks

    async def test_false_true_unknown_and_no_shared_premise(self):
        expected = ("contradicted", "supported", "uncertain", "none")
        for question, status in zip(CHECKS, expected, strict=True):
            with self.subTest(question=question):
                result, _ = await self.run_case(question)
                self.assertEqual(result["premise_status"], status)
                self.assertEqual(result["answer"], CHECKS[question][3])
                if status == "none":
                    self.assertIn("Rectification", result["answer"])

    async def test_review_only(self):
        _, tasks = await self.run_case(next(iter(CHECKS)))
        for task in tasks[:2]:
            self.assertNotIn("[contradicted]", task)
        for term in ("Rectifie", "hypothèse commune", "explication concurrente",
                     "vérification", "[supported]", "[none]", "[uncertain]"):
            self.assertIn(term, tasks[2])

    async def test_unusable_marker_preserves_text_without_retry(self):
        for reply in ("Accord.", "[contradicted]", "[other]\nTexte",
                      "Citation [supported]\nTexte", "[none]\n[contradicted]\nTexte"):
            result, _ = await self.run_case(next(iter(CHECKS)), reply)
            self.assertEqual(result["answer"], reply)
            self.assertEqual(result["premise_status"], "unassessed")

    async def test_old_instruction_has_no_assessment(self):
        for question in CHECKS:
            session = SimulatedSession(())
            for data in ({"question": question}, {"proposal": CHECKS[question][0]},
                         {"draft": "Accord."}):
                reply = await session.run(json.dumps(dict(task=OLD_REVIEW, data=data)),
                                          None, 90, 5)
            self.assertTrue(reply["text"].startswith("Rectification"))


@unittest.skipUnless(find_spec("mcp"), "SDK MCP requis")
class CorrelationTransportTests(unittest.TestCase):
    def test_mcp_demo(self):
        demo = Path(__file__).resolve().parents[1] / "examples" / "debate_demo.py"
        output = subprocess.check_output([sys.executable, str(demo), "--check"],
                                         text=True, timeout=30)
        self.assertIn("3 appels", output)
        self.assertIn("400 Mo", output)
        self.assertIn("premise_status contradicted", output)
