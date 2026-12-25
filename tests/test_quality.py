"""Contrat de reprise et de dialogue critique, sans compte Codex."""
import json
import unittest
from unittest.mock import patch
from quality_simulator import SUMMARY, QUESTIONS, simulate
if __package__:
    from .test_mcp import client, ask
else:
    from test_mcp import client, ask
from bridge_mcp import Conversations


class Fake:
    def __init__(self, command):
        self.prompts = []
        self.closed = False
        self.reply = None
        self.status = "completed"

    async def run(self, text, *args):
        self.prompts.append(text)
        return dict(status=self.status, text=self.reply if self.reply is not None
                    else simulate(text))

    async def close(self):
        self.closed = True


class Quality(unittest.IsolatedAsyncioTestCase):
    def setUp(self):
        self.sessions = []
        def factory(command):
            self.sessions.append(Fake(command))
            return self.sessions[-1]
        self.enterContext(patch("bridge_mcp.Session", side_effect=factory))
        self.pool = Conversations(())
        self.addAsyncCleanup(self.pool.close)

    async def send(self, **args):
        return await self.pool.call("codex_dialogue", dict(text=QUESTIONS[0], **args))

    async def test_approval_and_shape_before_dispatch(self):
        for change in ({"approved": False}, {"approved": 1}, {"approved": None},
                       {"last_turn": "unknown"}, {"last_turn": "pending"},
                       {"facts": "  "}, {"decisions": "a"*2049}, {"history": "secret"}):
            result = await self.send(quality=True, resume=SUMMARY | change)
            self.assertTrue(result.is_error)
            self.assertNotIn("secret", str(result))
        for args in [dict(resume=SUMMARY), dict(quality=1), dict(quality=True, resume=None),
                     dict(quality=True, resume={}), dict(quality=True, resume=SUMMARY, conversation="x")]:
            self.assertTrue((await self.send(**args)).is_error)
        self.assertEqual(self.sessions, [])

    async def test_cut_before_each_turn_and_after_final(self):
        for cut in range(len(QUESTIONS)+1):
            pool = Conversations(())
            token = {}
            for question in QUESTIONS[:cut]:
                row = await pool.call("codex_dialogue", dict(text=question, quality=True, **token))
                token = dict(conversation=row["conversation"])
            await pool.close()
            before = len(self.sessions)
            row = await self.send(quality=True, resume=SUMMARY)
            self.assertEqual(len(self.sessions), before+1)
            self.assertNotEqual(row["conversation"], token.get("conversation"))
            self.assertIn(SUMMARY["decisions"], row["quality"]["verification"])
            prompt, = self.sessions[-1].prompts
            self.assertEqual(json.loads(prompt.splitlines()[-1]), dict(
                question=QUESTIONS[0], summary={k: SUMMARY[k] for k in
                ("facts", "decisions", "disagreement", "last_turn")}))
            self.assertNotIn("Je propose de tester", prompt)

    async def test_confirmed_interruption_each_turn(self):
        for cut in range(len(QUESTIONS)):
            pool = Conversations(())
            self.addAsyncCleanup(pool.close)
            token = {}
            for i, question in enumerate(QUESTIONS[:cut+1]):
                if i == cut:
                    source = Fake(())
                    source.status = "interrupted"
                    if token:
                        source = pool.sessions[token["conversation"]]
                        source.status = "interrupted"
                    with patch("bridge_mcp.Session", return_value=source):
                        failed = await pool.call("codex_dialogue", dict(
                            text=question, quality=True, **token))
                    self.assertEqual(failed.content[0].text, "interrupted")
                    self.assertTrue(source.closed)
                    self.assertEqual(len(source.prompts), cut+1)
                else:
                    row = await pool.call("codex_dialogue", dict(text=question, quality=True, **token))
                    token = dict(conversation=row["conversation"])
            resumed = await self.pool.call("codex_dialogue", dict(
                text="Quelle preuve manque ?", quality=True,
                resume=SUMMARY | {"last_turn": "interrupted"}))
            self.assertEqual(resumed["status"], "completed")
            self.assertEqual(len(self.sessions[-1].prompts), 1)
            self.assertNotIn(question, self.sessions[-1].prompts[0])

    async def test_unconfirmed_no_replay(self):
        first = await self.send(quality=True)
        s = self.sessions[-1]
        s.status = "unknown"
        token = first["conversation"]
        self.assertTrue((await self.send(quality=True, conversation=token)).is_error)
        self.assertTrue(s.closed)
        self.assertTrue((await self.send(quality=True, conversation=token)).is_error)
        self.assertEqual(len(s.prompts), 2)

    async def test_complete_review_and_ambiguous_formats(self):
        row = await self.send(quality=True)
        s = self.sessions[-1]
        valid = row["quality"] | {"evidence_status": "sufficient"}
        correct = json.dumps(valid)
        for raw in (correct, correct[:-1] + ', "position":"double"}',
                    json.dumps(valid | {"extra": "x"}), json.dumps(valid | {"revision": " "}),
                    json.dumps(valid | {"evidence_status": "certain"})):
            s.reply = raw
            response = await self.send(quality=True, conversation=row["conversation"])
            self.assertEqual(response["quality"], valid if raw == correct else "unassessed")

    async def test_bad_review_keeps_original_without_retry(self):
        first = await self.send(quality=True)
        s = self.sessions[-1]
        for raw in ('texte', '{}', '[]', '{"position":1}', '{"position":"a","position":"b"}'):
            s.reply = raw
            n = len(s.prompts)
            row = await self.send(quality=True, conversation=first["conversation"])
            self.assertEqual(row["text"], raw)
            self.assertEqual(row["quality"], "unassessed")
            self.assertEqual(len(s.prompts), n+1)


class Wire(unittest.IsolatedAsyncioTestCase):
    async def test_restart_and_revision(self):
        async with client() as c:
            first = (await ask(c, QUESTIONS[0], quality=True)).structured_content
            token = first["conversation"]
            second = (await ask(c, QUESTIONS[1], conversation=token, quality=True)).structured_content
            self.assertIn("interaction", second["quality"]["objection"])
        async with client() as c:
            self.assertTrue((await ask(c, QUESTIONS[2], conversation=token)).is_error)
            resumed = (await ask(c, QUESTIONS[2], quality=True, resume=SUMMARY)).structured_content
            self.assertNotEqual(token, resumed["conversation"])
            self.assertIn("comparabilité", resumed["quality"]["revision"])
            self.assertIn(SUMMARY["decisions"], resumed["quality"]["verification"])
            self.assertEqual(resumed["quality"]["evidence_status"], "insufficient")
            new = await ask(c, "Un essai contrôlé sur la copie confirme un effet de la purge.",
                            quality=True, conversation=resumed["conversation"])
            review = new.structured_content["quality"]
            self.assertEqual(review["evidence_status"], "partial")
            self.assertIn("production", review["missing_evidence"])
            plain = (await ask(c, "bonjour")).structured_content
            self.assertNotIn("quality", plain)
            self.assertEqual(plain["text"], "1 — bonjour")
