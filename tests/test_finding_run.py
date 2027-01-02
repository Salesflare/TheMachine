"""A look with tools for a finding (App.finding_ask, machine/routines/finding_run.py and the engine's kind `finding`), without a model: what it may
call, that it reads one area only whatever it asks for, its answer, and when it doesn't begin."""
import json
import tempfile
import threading
import unittest
from pathlib import Path
from types import SimpleNamespace
from unittest import mock

import machine.main as main
import test_handled_first as handled
from machine.engine import finish, kinds
from machine.engine.tools import finding_result, policy, signals
from machine.routines import finding_run
from machine.store import findings

ACCOUNTS = [{'id': 'work', 'service': 'gmail', 'boundary': 'work:Example'}, {'id': 'home', 'service': 'gmail', 'boundary': 'personal:Home'}]
SCHEMA = {'type': 'object', 'required': ['parts'], 'additionalProperties': False, 'properties': {
    'parts': {'type': 'array', 'maxItems': 2, 'items': {'type': 'object', 'required': ['who', 'sure'], 'properties': {'who': {'type': 'string', 'maxLength': 20}, 'sure': {'enum': ['certain', 'maybe']}}}}}}
GOOD = {'parts': [{'who': 'Hotel Alba', 'sure': 'certain'}]}


class Loop:
    """Our engine as the app sees it. `plays(job)` is what the model does."""
    def __init__(self, plays):
        self.asked, self.plays = [], plays

    def takes(self, request):
        return True

    def start(self, request):
        self.asked.append(request)
        if request['action'] == 'start':
            threading.Thread(target=self.plays, args=(request['job_id'],), daemon=True).start()
        return {'status': 'admitted'}


class Base(unittest.TestCase):
    def setUp(self):
        folder = tempfile.TemporaryDirectory()
        self.addCleanup(folder.cleanup)
        self.app = object.__new__(main.App)
        self.app.config = {'accounts': ACCOUNTS}
        self.app.store = main.Store(Path(folder.name) / 'test.sqlite')
        self.app.store.accounts = ACCOUNTS
        self.app.background_pause = lambda **k: None
        self.app.background_override = lambda kind: ('openai', 'gpt-6-luna')
        self.app.background_started = lambda: None
        self.addCleanup(finding_run._now.clear)
        for account in ('work', 'home'):
            mail = handled.email('offer-' + account, '2026-10-12T08:00:00+00:00', thread=account, title='The offer of ' + account, body='The offer is ready.')
            self.app.store.commit_page(account, None, [{**mail, 'account_id': account}], record_sync=False)
        with self.app.store.connect() as db:
            self.ids = {r[1]: r[0] for r in db.execute('SELECT id,account_id FROM events')}

    def run_of(self, job):
        return SimpleNamespace(kind=kinds.of('finding'), job=job, session='s', act=lambda name, args: self.app.action(name, args))

    def ask(self, plays, area='work'):
        self.loop = Loop(plays)
        self.app.own_loop = lambda: self.loop
        self.app.preparation_gateway = self.loop.start
        return self.app.finding_ask(area, 'What does this change touch?', SCHEMA)


class Look(Base):
    def test_its_answer_comes_back_with_what_it_used_and_the_purse_paid(self):
        def plays(job):
            finding_result.do(self.run_of(job), 'finding_result', {'answer': json.dumps(GOOD)})
            finding_run.ended(job, 'ok', None, [30_000, 1_000], 'openai/gpt-6-luna')
        with mock.patch.object(findings, '_purse', lambda config: 2.0):
            out = self.ask(plays)
            with self.app.store.connect() as db:
                left = findings.left(db, self.app.config)
        self.assertEqual(out, {'ok': True, 'answer': GOOD, 'reason': None, 'tokens_in': 30_000, 'tokens_out': 1_000, 'model': 'openai/gpt-6-luna'})
        self.assertAlmostEqual(left, 2.0 - (30_000 * 2 + 1_000 * 12) / 1e6)
        self.assertIn('"maxItems": 2', self.loop.asked[0]['message'])
        self.assertTrue(self.loop.asked[0]['background'])
        self.assertEqual(finding_run._now, {})

    def test_one_that_ends_without_an_answer_says_so_and_is_paid_too(self):
        with mock.patch.object(findings, '_purse', lambda config: 2.0):
            out = self.ask(lambda job: finding_run.ended(job, 'error', 'review_not_finished', [10_000, 100], ''))
        self.assertEqual((out['ok'], out['reason'], out['tokens_in']), (False, 'no_answer', 10_000))
        self.assertEqual(self.ask(lambda job: finding_run.ended(job, 'error', 'provider_error', [0, 0], ''))['reason'], 'model')

    def test_it_does_not_begin_while_paused_without_money_or_without_our_engine(self):
        never = lambda job: self.fail('began')  # noqa: E731
        self.app.background_pause = lambda **k: {'until': 1}
        self.assertEqual(self.ask(never)['reason'], 'waits')
        self.app.background_pause = lambda **k: None
        with mock.patch.object(findings, '_purse', lambda config: 0.01):
            self.assertEqual(self.ask(never)['reason'], 'purse')
        with mock.patch.object(Loop, 'takes', lambda self, request: False):
            self.assertEqual(self.ask(never)['reason'], 'no_engine')
        with self.assertRaises(ValueError):
            self.ask(never, area='both')
        self.assertEqual(self.loop.asked, [])

    def test_its_money_is_held_while_it_runs_and_stays_spent_when_nobody_settles_it(self):
        room = (60_000 * 2 + 4_000 * 12) / 1e6

        def left():
            with self.app.store.connect() as db:
                return findings.left(db, self.app.config)
        with mock.patch.object(findings, '_purse', lambda config: room * 1.5):
            during = []

            def plays(job):
                during.append(left())
                with self.app.store.connect() as db:
                    during.append(findings.reserve(db, self.app.config, *finding_run.ROOM, 'openai/gpt-6-luna'))  # no room for a second one meanwhile
                finding_run.ended(job, 'error', 'provider_error', [0, 0], '')
            self.ask(plays)
            self.assertAlmostEqual(during[0], room * 0.5)
            self.assertIsNone(during[1])
            self.assertAlmostEqual(left(), room * 1.5)
            with mock.patch.object(Loop, 'start', lambda self, request: {'status': 'refused'}):
                self.assertEqual(self.ask(plays)['reason'], 'model')  # never began: given back
            self.assertAlmostEqual(left(), room * 1.5)
            with mock.patch.object(finding_run, 'take', lambda job: (None, None)):
                self.ask(lambda job: finding_run.of(job)['over'].set())
            self.assertAlmostEqual(left(), room * 0.5)


class Reads(Base):
    def setUp(self):
        super().setUp()
        finding_run.begin('j', 'work', ['work'], SCHEMA)

    def look(self, action, **args):
        return json.loads(signals.do(self.run_of('j'), signals.NAME, {'action': action, 'args': args}))

    def test_it_reads_its_own_area_whatever_it_asks_for(self):
        both = list(self.ids.values())
        for asked in ({'account_ids': ['all']}, {'account_ids': ['home']}, {'area': 'personal'}, {'_finding_run': 'other'}, {}):
            self.assertEqual([e['id'] for e in self.look('events', event_ids=both, **asked)['events']], [self.ids['work']], asked)
            self.assertEqual([m['id'] for m in self.look('filter_messages', words='offer', **asked)['messages']], [self.ids['work']], asked)
            self.assertEqual([e['id'] for e in self.look('events', query='offer', **asked)['events']], [self.ids['work']], asked)
        with self.assertRaises(ValueError):
            self.look('read_around', event_id=self.ids['home'])

    def test_a_personal_message_in_a_work_mailbox_stays_out_of_work(self):
        from machine.app import findings as part
        with mock.patch.object(part.event_store, 'message_check', lambda db, config, area: lambda row: 'personal' if area == 'work' and row['id'] == self.ids['work'] else None):
            self.assertEqual(self.look('events', event_ids=[self.ids['work']])['events'], [])

    def test_a_look_nobody_waits_for_reads_nothing(self):
        finding_run.take('j')
        with self.assertRaises(ValueError):
            self.look('events', query='offer')
        with self.assertRaises(ValueError):
            finding_run.give('j', GOOD)


class Border(unittest.TestCase):
    def test_it_has_the_tools_to_look_and_no_other(self):
        rule = policy.RULES['finding']
        self.assertEqual(rule.tools, {'assistant_signals', 'finding_result'})
        self.assertEqual(set(kinds.of('finding').tools), rule.tools)
        self.assertEqual(rule.addresses, 'refuse')
        self.assertTrue(policy.only_reads('finding'))
        given = signals.tools('finding')[0]['parameters']['properties']['action']['enum']
        self.assertEqual(set(given), {'events', 'related', 'read_around', 'filter_messages'})
        self.assertTrue(kinds.on({'own_loop_kinds': []}, 'finding'))
        for action in ('prepare', 'suggest', 'remember_fact', 'graph', 'mail_attachment'):
            with self.assertRaises(ValueError):
                signals.do(SimpleNamespace(kind=kinds.of('finding'), job='j', session='s'), signals.NAME, {'action': action})


class Answer(unittest.TestCase):
    def setUp(self):
        finding_run.begin('j', 'work', ['work'], SCHEMA)
        self.addCleanup(finding_run._now.clear)

    def test_an_answer_of_another_shape_is_told_back_and_not_kept(self):
        for bad in (None, [], {}, {'parts': 'x'}, {'parts': [], 'more': 1}, {'parts': [{'who': 'A'}]}, {'parts': [{'who': 'A', 'sure': 'surely'}]}, {'parts': [{'who': 5, 'sure': 'maybe'}]},
                    {'parts': [{'who': 'A' * 21, 'sure': 'maybe'}]}, {'parts': GOOD['parts'] * 3}):
            with self.assertRaises(ValueError, msg=bad):
                finding_run.give('j', bad)
        self.assertTrue(finding_run.waits('j'))
        self.assertIn('finding_result', finish.left_open(kinds.of('finding'), None, 'j'))
        finding_run.give('j', GOOD)
        self.assertEqual(finish.left_open(kinds.of('finding'), None, 'j'), '')

    def test_numbers_and_yes_or_no_are_not_mixed_up(self):
        self.assertEqual(finding_run.amiss(3, {'type': 'integer'}), '')
        self.assertEqual(finding_run.amiss(None, {'type': ['string', 'null']}), '')
        for value, kind in ((True, 'integer'), (3.5, 'integer'), (1, 'boolean'), (None, 'string')):
            self.assertTrue(finding_run.amiss(value, {'type': kind}), (value, kind))


if __name__ == '__main__':
    unittest.main()
