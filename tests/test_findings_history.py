"""What a finding of the look back rests on is history (older messages, never reviewed): what was said since, also in another conversation, and the
to-do made from it on the dashboard, in Telegram and on the phone. Made-up data, nothing is sent."""
import functools
import unittest
from unittest import mock

import machine.main as machine_main
import test_handled_first as handled
import timeutil
from machine.app import promise_checks
from machine.delivery import push, telegram
from machine.graph import core as graph
from machine.store import graph_history


class Base(unittest.TestCase):
    commit = handled.HandledFirst.commit
    event = handled.HandledFirst.event

    def setUp(self):
        with mock.patch.object(machine_main, 'Store', functools.partial(machine_main.Store, protect=True)):  # as on a real Machine: SQL sees no text
            handled.HandledFirst.setUp(self)
        self.assertTrue(self.store.protected)
        self.older('h-ask', '2026-04-10T08:00:00+00:00', 'h1')
        self.past = self.event('h-ask')
        self.build()

    def older(self, name, at, thread, history=True, **more):
        self.store.commit_page('work', None, [handled.email(name, at, thread=thread, **more)], record_sync=False, history=history)

    def build(self):
        with self.store.connect() as db:
            graph_history.advance(db, '2025-10-01T00:00:00+00:00', timeutil.now())
        with self.store.connect() as db:
            db.isolation_level = None
            graph.build(db, {'accounts': [handled.GMAIL, handled.SLACK]}, timeutil.now(), history=True)

    def since(self, event_ids=None, **more):
        with self.store.connect() as db:
            return [(x['id'], x['who'], x['where']) for x in promise_checks.activity_since(db, event_ids or [self.past], **{'history': True, **more})]


class Since(Base):
    def test_an_answer_in_another_conversation_counts_from_history_and_from_signals(self):
        self.older('h-same', '2026-04-11T08:00:00+00:00', 'h1', sent=True)
        self.older('h-other', '2026-04-12T08:00:00+00:00', 'h7', sent=True)
        self.older('live', '2026-10-18T08:00:00+00:00', 't8', history=False, sent=True)
        self.older('stranger', '2026-04-13T08:00:00+00:00', 'h9', who='pat@other.example')
        self.older('before', '2026-04-09T08:00:00+00:00', 'h6', sent=True)
        self.build()
        # the message of setUp (live, from Sam) is one of them too
        self.assertEqual(self.since(), [(self.event('h-same'), 'the owner', 'same conversation'), (self.event('h-other'), 'the owner', 'elsewhere'),
                                        (self.event('live'), 'the owner', 'elsewhere'), (self.ask, 'sam@client.example', 'elsewhere')])
        # as every caller of before asks: nothing of it changed
        self.assertEqual(self.since(history=False), [(self.event('h-same'), 'the owner', 'same conversation')])
        self.assertEqual(self.since([self.ask]), [])

    def test_it_reads_the_persons_own_rows_and_never_an_account(self):
        with self.store.connect() as db:
            for sql, values in ((promise_checks._ELSEWHERE_TOO, {'people': '[]', 'after': '', 'until': '9', 'kinds': '[]', 'most': 9, 'near': 9, 'only': None, 'done': None}),
                                (promise_checks._PEOPLE_OF_HISTORY, ('[]',))):
                plan = [r[3] for r in db.execute('EXPLAIN QUERY PLAN ' + sql, values)]
                self.assertFalse([p for p in plan if p.startswith('SCAN') and 'json_each' not in p and p != 'SCAN g'], plan)
                self.assertFalse([p for p in plan if p.startswith('SEARCH e ') and 'INTEGER PRIMARY KEY' not in p], plan)


class Shown(Base):
    def test_a_to_do_that_rests_on_history_alone_reads_as_any_other(self):
        made = self.store.suggest('look_further:x', 'Send Sam the draft contract', 'Sam asked for it on April 10.', [self.past])
        with self.store.connect() as db:
            card = dict(db.execute('SELECT * FROM suggestions WHERE id=?', (made['id'],)).fetchone())
            self.store.card_views(db, [card], jobs=False)
            self.store.card_views(db, [card], jobs=True)
            self.assertEqual(db.execute('SELECT status FROM deliveries WHERE suggestion_id=?', (made['id'],)).fetchone()[0], 'queued')
        self.assertEqual(card['source_line'], 'Source: email from Sam Lee · Fri, Apr 10')
        sent = []
        with mock.patch.object(telegram, 'telegram_request', lambda config, request: sent.append(request) or {}):
            telegram.telegram({'telegram_owner': '1', 'dashboard_host': 'https://x.example'}, {**card, 'message_id': None}, 'send')
        self.assertIn('Send Sam the draft contract', sent[0]['message'])
        self.assertIn('email from Sam Lee', sent[0]['message'])
        pushed = []
        with mock.patch.object(push, 'push_send', lambda store, config, subscriptions, payload, *rest, **more: pushed.append(payload) or []), \
                mock.patch.object(push, 'push_reach', lambda *a, **k: ([1], [])):
            push.push_notify(self.store, {'dashboard_host': 'https://x.example'}, {**card, '_first': True, 'message_id': None, 'reminder': 0})
        self.assertEqual((pushed[0]['title'], pushed[0]['body'], pushed[0]['tag']), ('Send Sam the draft contract', 'Sam asked for it on April 10.', made['id']))


if __name__ == '__main__':
    unittest.main()
