"""Forme du lien, indépendance des quatre champs et compatibilité."""
import subprocess
import sys
import unittest
from importlib.util import find_spec
from pathlib import Path

from debate import Debates, DebateError, TASKS, review_statuses
from debate_simulator import LINK_QUESTION, LINK_REVIEWS, SimulatedSession

HEADER = "[supported]\n[reasoning:missing]\n[conclusion:uncertain]\n"
OLD = dict(premise_status="supported", reasoning_status="missing", conclusion_status="uncertain",
           relation_type="unassessed")


class LinkTests(unittest.TestCase):
    def test_legacy_header(self):
        self.assertEqual(review_statuses(HEADER + "Pas de déduction."),
                         dict(OLD, link_status="unassessed"))

    def test_bad_or_ambiguous_link_is_local(self):
        for marker in ("[link:bad]", "[link:explicit]\n[link:implicit]",
                       "[link:absent]\n[link:absent]", "[link:]", "[link]"):
            with self.subTest(marker=marker):
                self.assertEqual(review_statuses(HEADER + marker + "\nRéserve."),
                                 dict(OLD, link_status="unassessed"))

    def test_body_does_not_supply_link(self):
        self.assertEqual(review_statuses(HEADER + "Citation.\n[link:implicit]"),
                         dict(OLD, link_status="unassessed"))

    def test_markers_alone_are_not_a_review(self):
        self.assertEqual(list(review_statuses(HEADER + "[link:explicit]").values()),
                         ["unassessed"] * 5)

    def test_incomplete_legacy_labels_do_not_damage_link(self):
        for tag in ("reasoning", "conclusion", "premise"):
            result = review_statuses(HEADER + f"[link:implicit]\n[{tag}]\nRéserve.")
            self.assertEqual(result["link_status"], "implicit")
            self.assertEqual(result[tag + "_status"], "unassessed")

    def test_review_only(self):
        for phase in ("open", "challenge"):
            self.assertNotIn("[link:", TASKS[phase])
        for value in ("absent", "implicit", "explicit"):
            self.assertIn(f"[link:{value}]", TASKS["review"])


class LinkDebates(unittest.IsolatedAsyncioTestCase):
    async def test_forms_on_same_facts(self):
        pool = Debates((), factory=SimulatedSession)
        self.addAsyncCleanup(pool.close)
        expected = [("absent","missing","uncertain"), ("implicit","missing","uncertain"),
                    ("explicit","invalid","uncertain"), ("absent","missing","uncertain"),
                    ("explicit","valid","supported")]
        for draft, scores in zip(LINK_REVIEWS, expected, strict=True):
            with self.subTest(draft=draft):
                prep = await pool.call(dict(phase="prepare", question=LINK_QUESTION,
                    domain="Sondage", objective="Estimer la satisfaction",
                    constraints="Logo bleu, pas d’autre réponse."))
                key = prep["debate"]
                session = pool.active[key].session
                for phase, field, msg in (("open","proposal","90 % des membres."),
                                          ("challenge","critique","Est-ce représentatif ?")):
                    result = await pool.call(dict(phase=phase, debate=key, **{field:msg}))
                    self.assertNotIn("link_status", result)
                args = dict(phase="review", debate=key, draft=draft)
                r = await pool.call(args)
                self.assertEqual((r["link_status"], r["reasoning_status"],
                                  r["conclusion_status"]), scores)
                self.assertEqual(r["premise_status"], "supported")
                self.assertEqual(r["relation_type"], "unassessed")
                self.assertEqual(r["record"]["codex_review"], LINK_REVIEWS[draft])
                self.assertEqual(r["answer"], r["record"]["codex_review"])
                self.assertEqual(session.messages[0], prep["brief"])
                self.assertEqual(r["calls"], 3)
                self.assertTrue(session.closed)
                with self.assertRaisesRegex(DebateError, "expired"):
                    await pool.call(args)


@unittest.skipUnless(find_spec("mcp"), "SDK MCP requis")
class LinkTransport(unittest.TestCase):
    def test_stdio(self):
        demo = Path(__file__).resolve().parents[1] / "examples" / "debate_demo.py"
        output = subprocess.check_output([sys.executable, str(demo), "--link"],
                                         text=True, timeout=30)
        for line in ("link_status implicit", "reasoning_status missing",
                     "conclusion_status uncertain", "premise_status supported"):
            self.assertIn(line, output.splitlines())
