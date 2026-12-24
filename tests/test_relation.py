"""Nature de la relation et compatibilité des relectures."""
import subprocess
import sys
import unittest
from importlib.util import find_spec
from pathlib import Path

from debate import Debates, TASKS, review_statuses
from debate_simulator import RELATION_QUESTION, RELATION_REVIEWS, SimulatedSession

HEADER = "[supported]\n[reasoning:invalid]\n[conclusion:contradicted]\n[link:explicit]\n"
LEGACY = dict(premise_status="supported", reasoning_status="invalid",
              conclusion_status="contradicted", link_status="explicit")


class RelationTests(unittest.TestCase):
    def test_legacy_and_unusable_relations(self):
        for marker in ("", "[relation]", "[relation:]", "[relation:other]",
                       "[relation:inference]\n[relation:inference]",
                       "[relation:inference]\n[relation:equivalence]",
                       "Citation.\n[relation:inference]"):
            with self.subTest(marker=marker):
                self.assertEqual(review_statuses(HEADER + marker + "\nErreur."),
                                 dict(LEGACY, relation_type="unassessed"))

    def test_no_comment(self):
        self.assertEqual(list(review_statuses(HEADER + "[relation:inference]").values()),
                         ["unassessed"] * 5)

    def test_broken_link_preserves_relation(self):
        text = HEADER.replace("explicit", "unknown") + "[relation:inference]\nErreur."
        self.assertEqual(review_statuses(text), dict(LEGACY, link_status="unassessed",
                                                     relation_type="inference"))

    def test_review_only(self):
        for phase in ("open", "challenge"):
            self.assertNotIn("[relation:", TASKS[phase])
        for kind in ("reformulation", "equivalence", "inference", "unassessed"):
            self.assertIn(f"[relation:{kind}]", TASKS["review"])


class RelationDebates(unittest.IsolatedAsyncioTestCase):
    async def test_independent_axes(self):
        expected = [
            ("reformulation", "absent", "missing", "supported"),
            ("equivalence", "absent", "missing", "supported"),
            ("inference", "implicit", "missing", "supported"),
            ("inference", "explicit", "valid", "supported"),
            ("inference", "explicit", "invalid", "contradicted"),
            ("unassessed", "absent", "missing", "supported"),
        ]
        pool = Debates((), factory=SimulatedSession)
        self.addAsyncCleanup(pool.close)
        for draft, scores in zip(RELATION_REVIEWS, expected, strict=True):
            with self.subTest(draft=draft):
                prep = await pool.call(dict(phase="prepare", question=RELATION_QUESTION,
                    domain="Stock", objective="Calculer le solde", constraints="Aucun retour."))
                key = prep["debate"]
                session = pool.active[key].session
                for phase, field, msg in (("open", "proposal", "75 colis."),
                                          ("challenge", "critique", "Quel calcul ?")):
                    result = await pool.call(dict(phase=phase, debate=key, **{field: msg}))
                    self.assertNotIn("relation_type", result)
                r = await pool.call(dict(phase="review", debate=key, draft=draft))
                self.assertEqual((r["relation_type"], r["link_status"], r["reasoning_status"],
                                  r["conclusion_status"]), scores)
                self.assertEqual(r["premise_status"], "supported")
                self.assertEqual(r["answer"], RELATION_REVIEWS[draft])
                self.assertEqual(r["record"]["codex_review"], r["answer"])
                self.assertEqual(r["calls"], 3)
                self.assertTrue(session.closed)


@unittest.skipUnless(find_spec("mcp"), "SDK MCP requis")
class RelationTransport(unittest.TestCase):
    def test_stdio(self):
        demo = Path(__file__).resolve().parents[1] / "examples" / "debate_demo.py"
        output = subprocess.check_output([sys.executable, str(demo), "--relation"],
                                         text=True, timeout=30)
        for line in ("relation_type equivalence", "link_status absent", "reasoning_status missing",
                     "conclusion_status supported", "premise_status supported"):
            self.assertIn(line, output.splitlines())
