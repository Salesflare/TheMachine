"""A later run on the same to-do without the earlier runs' starts (machine/engine/later.py)."""
import json
import sys
import unittest
import uuid
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path[:0] = [str(ROOT), str(ROOT / 'tests')]
import test_own_loop  # noqa: E402
from machine.app import preparation, workers  # noqa: E402
from machine.engine import gate, later, sessions  # noqa: E402
from machine.engine.tools import policy  # noqa: E402
from machine.runs import run_record  # noqa: E402
from machine.store import runtime_items  # noqa: E402
from test_own_loop import FakeModel, calls, says  # noqa: E402

DO_IT = later.WHOLE[0] + ': the owner tapped Do it.'
PAGE = 'A long made-up page. ' * 60


def message(text, role='user'):
    return {'type': 'message', 'role': role, 'text': text}


def called(ident, name, output, **params):
    return [{'type': 'call', 'id': ident, 'name': name, 'arguments': json.dumps(params)}, {'type': 'result', 'call': ident, 'output': output}]


class Starts(unittest.TestCase):
    def test_what_only_a_whole_start_says(self):
        job = {'job_id': 'j', 'suggestion_id': 's', 'ahead': False}
        step = {'label': 'Pay', 'instructions': 'Pay it', 'preview': 'EUR 10', 'body': '', 'kind': 'finish'}
        for more in ({}, {'ahead': True}, {'scheduled_check': 'Look again'}, {'finish': step}, {'owner_step': True}):
            for tools in (None, {'browser', gate.NAME}):
                self.assertTrue(later.whole(message(preparation.preparation_prompt({**job, **more}, config={}, tools=tools))), more)
        self.assertFalse(later.whole(message(preparation.chat_prompt(job, {}))))
        self.assertIn(later.FLAG, workers.LIVE_ENGINE)

    def test_what_only_looks(self):
        look = lambda name, **params: later.only_looked(name, json.dumps(params))  # noqa: E731
        for name, params in ((gate.NAME, {'action': 'events', 'args': {'ids': [1]}}), (gate.NAME, {'action': 'preparation_history'}), (gate.NAME, {'action': 'graph', 'args': {'query': 'Mara'}}),
                             ('browser', {'action': 'snapshot'}), ('web_fetch', {'url': 'https://a.example'}), ('web_search', {'query': 'a'}), ('read', {'path': 'a.md'}), ('memory_search', {'query': 'a'})):
            self.assertTrue(look(name, **params), (name, params))
        for name, params in ((gate.NAME, {'action': 'prepare', 'args': {}}), (gate.NAME, {'action': 'graph', 'args': {'join': [1, 2]}}), (gate.NAME, {'action': policy.SHOP}), (gate.NAME, {'action': 'one_of_later'}),
                             ('browser', {'action': 'act'}), ('browser', {'action': 'open', 'url': 'https://a.example'}), ('exec', {'command': 'ls'}), ('write', {'path': 'a'}), ('linear__get_issue', {'id': 1}), ('unknown', {})):
            self.assertFalse(look(name, **params), (name, params))
        self.assertFalse(later.only_looked('read', '{"path": '))


class Later(test_own_loop.Base):
    def setUp(self):
        super().setUp()
        with self.connect() as db:
            run_record.ensure(db)
            db.execute("CREATE TABLE preparation_runs(job_id TEXT,suggestion_id TEXT,session_job_id TEXT,started_at TEXT)")

    def kept(self, run, *items):
        runtime_items.Record(self.connect, self.job, run, lambda: '2026-12-10T10:00:00+00:00').add(items)

    def said(self, run, text):
        with self.connect() as db:
            run_record.add_turn(db, run, 'owner', text, '2026-12-10T10:00:00+00:00', 'decision:' + run, 'dashboard')

    def earlier(self):
        """One earlier run: it looked, booked a table, answered, and heard the owner while it worked."""
        self.said(self.job, 'Six people, not five.')
        self.kept(self.job, message(DO_IT + ' OLD CONTEXT ' * 200), *called('c1', 'web_fetch', PAGE, url='https://canal.example/menu'), {**message('It is a nice place.', 'assistant'), 'counted': 90_000, 'by': 'fake-model'},
                  *called('c2', 'browser', 'Booked CH-5521. ' + PAGE, action='act', request={'kind': 'click'}), message('And a high chair.'), *called('c3', gate.NAME, '{"saved":true}', action='prepare', args={'body': 'Booked.' * 200}),
                  *called('c4', gate.NAME, '{"events":[]}', action='events', args={'ids': [1]}), message('It is booked.', 'assistant'))

    def go(self, fake, text, on=True, job=None):
        app = self.app(fake, **({later.FLAG: True} if on else {}))
        runs, job = test_own_loop.runner.Runner(app, self.engine), job or uuid.uuid4().hex
        runs.handle({'action': 'start', 'job_id': job, 'session_job_id': self.job, 'message': text, 'provider': 'included', 'model': 'fake-model'})
        self.assertTrue(runs.runs[job].over.wait(20))
        return job

    @staticmethod
    def sent(body):
        return json.dumps(body['input'], ensure_ascii=False)

    def test_a_whole_start_replaces_the_one_before(self):
        self.earlier()
        fake = FakeModel([calls('events', ids=[1])], [says('Done.')])
        self.go(fake, DO_IT + ' NEW CONTEXT')
        first, second = map(self.sent, fake.asked)
        for text in ('Six people, not five.', 'It is a nice place.', 'Booked CH-5521. A long', 'And a high chair.', 'Booked.Booked.', 'It is booked.', 'https://canal.example/menu', 'NEW CONTEXT', later.LOOKED[:30], later.START[:40]):
            self.assertIn(text, first)
        self.assertIn('may have been a guess', first)  # what it typed then has nothing beside it any more that says where it came from
        self.assertEqual((first.count('OLD CONTEXT'), first.count('A long made-up page. ' * 60)), (0, 1))  # the click's page stays
        self.assertEqual(fake.asked[1]['input'][:len(fake.asked[0]['input'])], fake.asked[0]['input'])  # the same on each turn
        asked = [i['call_id'] for i in fake.asked[0]['input'] if i.get('type') == 'function_call']
        self.assertEqual(asked, [i['call_id'] for i in fake.asked[0]['input'] if i.get('type') == 'function_call_output'])
        self.assertEqual(asked, ['c1', 'c2', 'c3', 'c4'])
        with self.connect() as db:  # nothing of it is gone
            self.assertIn('OLD CONTEXT', json.dumps([r[0] for r in db.execute('SELECT item FROM runtime_items')]))

    def test_off_sends_all_of_it(self):
        self.earlier()
        rows = runtime_items.Record(self.connect, self.job, self.job, None)
        fake = FakeModel([says('Done.')])
        self.go(fake, DO_IT + ' NEW CONTEXT', on=False)
        self.assertIn('OLD CONTEXT', self.sent(fake.asked[0]))
        self.assertIn(PAGE, self.sent(fake.asked[0]))
        self.assertEqual(rows.items(), [item for _, item in rows.by_run()])

    def test_a_chat_keeps_the_newest_whole_start_and_its_beginning(self):
        self.earlier()
        second = FakeModel([says('Second.')])
        self.go(second, DO_IT + ' SECOND CONTEXT')
        fake = FakeModel([says('Hi.')])
        self.go(fake, 'The owner wrote to you in the chat. ' + PAGE)
        self.assertEqual(fake.asked[0]['input'][:len(second.asked[0]['input'])], second.asked[0]['input'])
        self.assertIn('SECOND CONTEXT', self.sent(fake.asked[0]))
        third = FakeModel([says('Third.')])
        self.go(third, DO_IT + ' THIRD CONTEXT')
        sent = self.sent(third.asked[0])
        self.assertNotIn('SECOND CONTEXT', sent)
        self.assertNotIn('The owner wrote to you in the chat.', sent)
        self.assertIn('Hi.', sent)

    def test_a_chat_on_the_first_run_gets_all_of_it(self):
        self.earlier()
        fake = FakeModel([says('Hi.')])
        self.go(fake, 'The owner wrote to you in the chat.')
        self.assertIn('OLD CONTEXT', self.sent(fake.asked[0]))
        self.assertIn(PAGE, self.sent(fake.asked[0]))

    def test_what_was_said_in_openclaw_stays(self):
        self.kept(self.job, message(sessions.BEFORE + '\n\nThe owner: Never on a Monday.\n\n' + DO_IT))
        fake = FakeModel([says('Done.')])
        self.go(fake, DO_IT + ' NEW CONTEXT')
        self.assertIn('Never on a Monday.', self.sent(fake.asked[0]))

    def test_asked_again_in_the_same_run(self):
        """After a restart its own part is kept: whole, and the earlier part as it was."""
        self.earlier()
        connect, config, job = self.connect, {later.FLAG: True}, 'b' * 32
        rows = runtime_items.Record(connect, self.job, job, None)
        first = later.items(config, connect, rows.by_run(), job, DO_IT + ' NEW')
        self.kept(job, message(DO_IT + ' NEW'), *called('n1', 'web_fetch', PAGE, url='https://b.example'))
        again = later.items(config, connect, rows.by_run(), job, '(Go on.)')
        self.assertEqual(again[:len(first)], first)
        self.assertEqual(again[len(first):], rows.items()[len(first):])
        self.assertFalse([i for i in first if 'counted' in i])

    def test_without_the_record_of_what_was_said_nothing_is_left_out(self):
        self.earlier()
        rows = runtime_items.Record(self.connect, self.job, 'b' * 32, None)
        self.assertEqual(later.items({later.FLAG: True, run_record.FLAG: False}, self.connect, rows.by_run(), 'b' * 32, DO_IT), rows.items())


if __name__ == '__main__':
    unittest.main()
