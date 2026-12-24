"""Contrat de préparation locale et séparation des avis en v0.4.1."""
import asyncio
import json
import sys
import unittest
from importlib.util import find_spec
from pathlib import Path

from debate import Debates, DebateError
from debate_simulator import CASES, SimulatedSession


FACTS = dict(question=CASES[3][0], domain="Galerie de photos sur mobile",
             objective="Afficher rapidement les images", constraints="Connexion instable")


class Probe(SimulatedSession):
    async def run(self, text, *args):
        self.prompts = getattr(self, "prompts", []) + [text]
        return await super().run(text, *args)


class ContextTests(unittest.IsolatedAsyncioTestCase):
    async def asyncSetUp(self):
        self.pool = Debates((), factory=Probe)
        self.addAsyncCleanup(self.pool.close)

    async def prepare(self, **updates):
        return await self.pool.call(dict(phase="prepare", **{**FACTS, **updates}))

    async def test_same_facts_and_private_opinion(self):
        for question, proposal, _, _ in CASES:
            with self.subTest(question=question):
                facts = dict(FACTS, question=question, domain="Application de notes",
                             objective="Évaluer les options", constraints="Équipe de deux")
                prepared = await self.prepare(**facts)
                self.assertEqual(prepared["brief"], facts)
                self.assertEqual(prepared["calls"], 0)
                key = prepared["debate"]
                session = self.pool.active[key].session
                self.assertFalse(session.messages)
                prepared["brief"]["domain"] = "mutation"
                opinion = "AVIS_CONFIDENTIEL " + proposal
                first = await self.pool.call(dict(phase="open", debate=key, proposal=opinion))
                self.assertEqual(first["calls"], 1)
                self.assertEqual(session.messages, [facts])
                self.assertNotIn("AVIS_CONFIDENTIEL", session.prompts[0])
                self.assertNotIn(key, session.prompts[0])
                await self.pool.call(dict(phase="challenge", debate=key, critique="Et le coût ?"))
                self.assertEqual(session.messages[1]["proposal"], opinion)
                last = await self.pool.call(dict(phase="review", debate=key, draft="Consensus."))
                self.assertEqual(last["record"]["brief"], facts)
                self.assertEqual(last["record"]["chatgpt_initial"], opinion)
                self.assertEqual(last["calls"], 3)
                self.assertEqual(len(session.prompts), 3)
                self.assertTrue(session.closed)

    async def test_missing_facts_use_no_slot(self):
        result = await self.pool.call(dict(phase="prepare", question="Quelle galerie ?"))
        self.assertEqual(result["status"], "needs_clarification")
        self.assertEqual(set(result["missing"]), {"domain", "objective", "constraints"})
        self.assertNotIn("debate", result)
        self.assertEqual(result["calls"], 0)
        self.assertFalse(self.pool.active)

    async def test_invalid_inputs(self):
        for extra in ({"proposal": "caché"}, {"domain": []}, {"objective": "a"*16385},
                      {"preferences": "oui"}, {"constraints": None}):
            with self.assertRaisesRegex(DebateError, "invalid"):
                await self.prepare(**extra)
        self.assertFalse(self.pool.active)

    async def test_immutable_and_ordered(self):
        key = (await self.prepare())["debate"]
        for bad in (dict(phase="challenge", critique="test"), dict(phase="review", draft="test"),
                    dict(phase="open", proposal="x", question="modifiée"),
                    dict(phase="open", proposal="x", domain="autre")):
            with self.assertRaises(DebateError):
                await self.pool.call(dict(debate=key, **bad))
        self.assertFalse(self.pool.active[key].session.messages)
        req = dict(phase="open", debate=key, proposal="Précharger.")
        await self.pool.call(req)
        with self.assertRaisesRegex(DebateError, "order"):
            await self.pool.call(req)
        self.assertEqual(len(self.pool.active[key].session.messages), 1)

    async def test_stop_and_expiry_before_open(self):
        self.pool.idle = .05
        key = (await self.prepare())["debate"]
        stopped = await self.pool.call(dict(phase="stop", debate=key))
        self.assertEqual(stopped["calls"], 0)
        key = (await self.prepare())["debate"]
        await asyncio.sleep(.1)
        with self.assertRaisesRegex(DebateError, "expired"):
            await self.pool.call(dict(phase="open", debate=key, proposal="X"))

    async def test_legacy_exact_shape(self):
        first = await self.pool.call(dict(phase="open", question=FACTS["question"], proposal="X"))
        key = first["debate"]
        self.assertEqual(self.pool.active[key].session.messages, [{"question": FACTS["question"]}])
        await self.pool.call(dict(phase="challenge", debate=key, critique="Y"))
        last = await self.pool.call(dict(phase="review", debate=key, draft="Z"))
        self.assertNotIn("brief", last["record"])
        self.assertEqual(len(last["record"]), 7)


@unittest.skipUnless(find_spec("mcp"), "SDK MCP requis")
class ContextTransportTests(unittest.IsolatedAsyncioTestCase):
    async def test_wire(self):
        from mcp import ClientSession, StdioServerParameters
        from mcp.client.stdio import stdio_client
        script = Path(__file__).resolve().parents[1] / "debate_mcp.py"
        server = StdioServerParameters(command=sys.executable, args=[str(script), "--demo"])
        async with stdio_client(server) as pipes, ClientSession(*pipes) as c:
            await c.initialize()
            tool, = (await c.list_tools()).tools
            self.assertEqual(tool.name, "codex_debat")
            self.assertTrue(FACTS.keys() <= tool.input_schema["properties"].keys())

            async def ask(**args):
                result = await c.call_tool(tool.name, args)
                self.assertFalse(result.is_error)
                return result.structured_content

            prepared = await ask(phase="prepare", **FACTS)
            self.assertEqual(prepared["brief"], FACTS)
            key = prepared["debate"]
            first = await ask(phase="open", debate=key, proposal="Tout précharger.")
            self.assertEqual(first["next"], "challenge")
            await ask(phase="challenge", debate=key, critique="Quel volume ?")
            result = await ask(phase="review", debate=key, draft="Accord complet.")
            self.assertEqual(result["record"]["brief"], FACTS)
            self.assertNotIn(key, json.dumps(result))
