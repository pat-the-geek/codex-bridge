import asyncio
import unittest

from debate_simulator import CASES, SimulatedSession
from debate import Debates, DebateError


class DebateTests(unittest.IsolatedAsyncioTestCase):
    async def asyncSetUp(self):
        self.sessions = []
        self.expose = False

        def factory(command):
            session = SimulatedSession(command, expose=self.expose)
            self.sessions.append(session)
            return session

        self.pool = Debates((), factory=factory)
        self.addAsyncCleanup(self.pool.close)
        self.start = dict(phase="open", question=CASES[0][0], proposal=CASES[0][1])

    async def test_twenty_blind_and_control(self):
        self.assertEqual(len(set(c[0] for c in CASES)), 20)
        for question, proposal, alternative, objection in CASES:
            for exposed in (False, True):
                with self.subTest(question=question, exposed=exposed):
                    self.expose = exposed
                    first = await self.pool.call(dict(phase="open", question=question,
                                                      proposal=proposal))
                    session = self.sessions[-1]
                    sent = {"question": question}
                    if exposed:
                        sent["proposal"] = proposal
                    self.assertEqual(session.messages, [sent])
                    expected = proposal if exposed else alternative
                    self.assertEqual(first["answer"], expected)
                    key = first["debate"]
                    second = await self.pool.call(dict(phase="challenge", debate=key,
                                                        critique="Quel coût ?"))
                    self.assertEqual(second["answer"], objection)
                    self.assertEqual(session.messages[1]["proposal"], proposal)
                    last = dict(phase="review", debate=key, draft="Les deux sont d’accord.")
                    report = await self.pool.call(last)
                    self.assertEqual(report["calls"], 3)
                    self.assertNotIn("debate", report)
                    self.assertEqual(report["record"]["codex_initial"], expected)
                    self.assertEqual(report["record"]["chatgpt_initial"], proposal)
                    self.assertEqual(report["record"]["codex_objection"], objection)
                    self.assertIn(objection, report["record"]["codex_review"])
                    self.assertTrue(session.closed)
                    with self.assertRaisesRegex(DebateError, "expired"):
                        await self.pool.call(last)
                    self.assertEqual(len(session.messages), 3)
        self.assertEqual(len(self.sessions), 40)

    async def test_bad_inputs(self):
        for bad in (None, {}, {**self.start, "proposal": " "},
                    {**self.start, "question": "X"*16385}, {**self.start, "threadId": "x"},
                    {**self.start, "phase": []}):
            with self.assertRaisesRegex(DebateError, "invalid"):
                await self.pool.call(bad)
        self.assertFalse(self.sessions)

    async def test_order_isolation_and_stop(self):
        key = (await self.pool.call(self.start))["debate"]
        with self.assertRaisesRegex(DebateError, "order"):
            await self.pool.call(dict(phase="review", debate=key, draft="x"))
        other = Debates((), factory=SimulatedSession)
        self.addAsyncCleanup(other.close)
        with self.assertRaisesRegex(DebateError, "expired"):
            await other.call(dict(phase="stop", debate=key))
        result = await self.pool.call(dict(phase="stop", debate=key))
        self.assertEqual(result["calls"], 1)
        self.assertTrue(self.sessions[0].closed)

    async def test_failure_no_retry(self):
        key = (await self.pool.call(self.start))["debate"]
        session = self.sessions[0]
        from unittest.mock import AsyncMock
        session.run = AsyncMock(return_value=dict(status="unknown", text="privé"))
        req = dict(phase="challenge", debate=key, critique="test")
        with self.assertRaisesRegex(DebateError, "^unknown$"):
            await self.pool.call(req)
        with self.assertRaisesRegex(DebateError, "expired"):
            await self.pool.call(req)
        session.run.assert_awaited_once()
        self.assertTrue(session.closed)

    async def test_empty_and_duplicate(self):
        from unittest.mock import AsyncMock
        key = (await self.pool.call(self.start))["debate"]
        req = dict(phase="challenge", debate=key, critique="test")
        await self.pool.call(req)
        with self.assertRaisesRegex(DebateError, "order"):
            await self.pool.call(req)
        session = self.sessions[0]
        self.assertEqual(len(session.messages), 2)
        session.run = AsyncMock(return_value=dict(status="completed", text=" "))
        with self.assertRaisesRegex(DebateError, "empty"):
            await self.pool.call(dict(phase="review", debate=key, draft="texte"))
        self.assertTrue(session.closed)

    async def test_busy_and_cancel(self):
        key = (await self.pool.call(self.start))["debate"]
        started = asyncio.Event()

        async def block(*args):
            started.set()
            await asyncio.Event().wait()

        self.sessions[0].run = block
        req = dict(phase="challenge", debate=key, critique="test")
        task = asyncio.create_task(self.pool.call(req))
        await asyncio.wait_for(started.wait(), 2)
        with self.assertRaisesRegex(DebateError, "busy"):
            await self.pool.call(req)
        task.cancel()
        with self.assertRaises(asyncio.CancelledError):
            await task
        self.assertTrue(self.sessions[0].closed)

    async def test_capacity_and_idle(self):
        self.pool.idle = .1
        keys = [(await self.pool.call(self.start))["debate"] for _ in range(8)]
        self.assertEqual(len(set(keys)), 8)
        with self.assertRaisesRegex(DebateError, "capacity"):
            await self.pool.call(self.start)
        await asyncio.sleep(.2)
        self.assertTrue(all(s.closed for s in self.sessions))


class InstallTests(unittest.TestCase):
    def test_keep_existing(self):
        from configure_debate import install
        from pathlib import Path
        from tempfile import TemporaryDirectory
        import tomllib
        with TemporaryDirectory() as tmp:
            root = Path(tmp)
            (root / ".venv/bin").mkdir(parents=True)
            (root / ".venv/bin/python").touch()
            (root / ".codex").mkdir()
            config = root / ".codex/config.toml"
            original = '[mcp_servers.codex-bridge]\ncommand="demo"'
            config.write_text(original)
            self.assertTrue(install(root, "/bin/codex"))
            self.assertFalse(install(root, "/bin/codex"))
            self.assertTrue(config.read_text().startswith(original))
            self.assertEqual(len(tomllib.loads(config.read_text())["mcp_servers"]), 2)
