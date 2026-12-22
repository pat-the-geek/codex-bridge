"""Trois évaluations distinctes, avec conservation du texte de relecture."""
import unittest
import subprocess
import sys
from importlib.util import find_spec
from pathlib import Path
from debate import Debates, DebateError
from debate_simulator import REVIEWS, SimulatedSession

FIELDS = ('premise_status', 'reasoning_status', 'conclusion_status')
U = 'unassessed'


class Stub(SimulatedSession):
    override = None

    async def run(self, text, *args):
        result = await super().run(text, *args)
        if len(self.messages) == 3 and self.override is not None:
            result['text'] = self.override
        return result


class Dimensions(unittest.IsolatedAsyncioTestCase):
    async def asyncSetUp(self):
        self.pool = Debates((), factory=Stub)
        self.addAsyncCleanup(self.pool.close)

    async def assess(self, question=next(iter(REVIEWS)), override=None):
        proposal, _, critique, draft, expected = REVIEWS[question]
        prep = await self.pool.call(dict(phase='prepare', question=question, domain='Test',
            objective='Évaluer', constraints='Selon énoncé'))
        key = prep['debate']
        session = self.pool.active[key].session
        session.override = override
        for phase, field, value in [('open','proposal',proposal), ('challenge','critique',critique)]:
            r = await self.pool.call(dict(phase=phase, debate=key, **{field:value}))
            self.assertFalse(set(FIELDS).intersection(r))
        req = dict(phase='review', debate=key, draft=draft)
        result = await self.pool.call(req)
        self.assertEqual(result['answer'], override or expected)
        self.assertEqual(result['record']['codex_review'], result['answer'])
        self.assertEqual(result['record']['brief'], prep['brief'])
        self.assertEqual(session.messages[0], prep['brief'])
        self.assertEqual(result['calls'], 3)
        self.assertTrue(session.closed)
        with self.assertRaisesRegex(DebateError,'expired'):
            await self.pool.call(req)
        return tuple(result[k] for k in FIELDS)

    async def test_independent_dimensions(self):
        cases = [('supported','invalid','contradicted'), ('supported','invalid','supported'),
                 ('supported','missing','supported'), ('uncertain','valid','uncertain')]
        for q, scores in zip(REVIEWS, cases, strict=True):
            with self.subTest(q=q):
                self.assertEqual(await self.assess(q), scores)

    async def test_legacy(self):
        self.assertEqual(await self.assess(override='[none]\nDésaccord.'), ('none', U, U))

    async def test_partial_or_ambiguous(self):
        for header in ('[reasoning:bad]', '[reasoning:valid]\n[reasoning:invalid]', ''):
            reply = f'[contradicted]\n{header}\n[conclusion:uncertain]\nExplication.'
            self.assertEqual(await self.assess(override=reply), ('contradicted', U, 'uncertain'))

    async def test_no_justification(self):
        reply = '[supported]\n[reasoning:valid]\n[conclusion:supported]'
        self.assertEqual(await self.assess(override=reply), (U,U,U))

    async def test_no_inference_from_body(self):
        reply = 'Sans classement.\n[reasoning:valid]\n[conclusion:supported]\nCitation.'
        self.assertEqual(await self.assess(override=reply), (U,U,U))

    async def test_malformed_premise_does_not_erase_other_axes(self):
        reply = '[unknown]\n[reasoning:valid]\n[conclusion:uncertain]\nJustification.'
        self.assertEqual(await self.assess(override=reply), (U,'valid','uncertain'))


@unittest.skipUnless(find_spec('mcp'), 'SDK MCP requis')
class WireTests(unittest.TestCase):
    def test_three_fields_over_stdio(self):
        demo = Path(__file__).resolve().parents[1] / 'examples' / 'debate_demo.py'
        output = subprocess.check_output([sys.executable, str(demo), '--dimensions'],
                                         text=True, timeout=30)
        for line in ('premise_status supported', 'reasoning_status invalid',
                     'conclusion_status contradicted'):
            self.assertIn(line, output.splitlines())
