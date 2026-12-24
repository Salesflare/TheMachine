"""The promise check costs the same however much mail there is, reads a chat's new lines only, and never runs on the
worker that sends what the owner approved."""
import json
import sqlite3
import tempfile
import threading
import unittest
from pathlib import Path
from unittest.mock import patch

from machine.people import bounces
import machine.store.cards as cards
from machine import timing
from machine.main import App, Store
from machine.store import core
from pinned import pinned

NOW = '2026-12-16T12:00:00+00:00'
MADE = '2026-12-01T12:00:00+00:00'


class PromiseCheckCost(unittest.TestCase):
    def setUp(self):
        self.enterContext(pinned(NOW))
        tmp = tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        self.store = Store(Path(tmp.name) / 'events.sqlite', protect=True)
        self.app = object.__new__(App)
        self.app.store, self.app.config = self.store, {'accounts': [], 'openclaw_state': tmp.name + '/offline'}
        self.made = 0

    def events(self, kind, metadata, count=1, at='2026-12-05T12:00:00+00:00'):
        with self.store.connect() as db:
            for _ in range(count):
                self.made += 1
                last = db.execute('INSERT INTO events(account_id,source_id,kind,occurred_at,title,body,metadata,content_hash,ingested_at) '
                                  "VALUES('a',?,?,?,'Example','Example',?,'x',?)", (str(self.made), kind, at, json.dumps(metadata), at)).lastrowid
        return last

    def promise(self, kind, metadata, **watch):
        eid = self.events(kind, metadata, at=MADE)
        with self.store.connect() as db:
            return db.execute("INSERT INTO promises(direction,who,what,check_at,event_id,account_id,watch,status,created_at,updated_at) "
                              "VALUES('theirs','Contact','send the sample','2099-01-01',?,'a',?,'open',?,?)",
                              (eid, json.dumps({'account_id': 'a', 'kind': kind, 'since': MADE, **watch}), MADE, MADE)).lastrowid

    def mail_promise(self):
        return self.promise('gmail.message', {'thread_id': 't1', 'from': 'sam@example.com', 'labels': []}, thread_id='t1', **{'from': 'sam@example.com'})

    def chat_promise(self):
        return self.promise('whatsapp.message', {'chat_id': 'c1', 'from': 'sam'}, conversation='c1', sender='sam')

    def steps(self):
        """How much SQLite works for one look (in units of 100 of its instructions), and what the look found."""
        count = [0]

        def tick():
            count[0] += 1

        with self.store.connect() as db:
            db.set_progress_handler(tick, 100)
            found = self.store.promise_settlement(db)
            db.set_progress_handler(None, 0)
        return count[0], found[2]

    def test_other_mail_costs_a_look_nothing(self):
        self.mail_promise()
        self.events('gmail.message', {'thread_id': 'other', 'from': 'someone@example.com', 'labels': []}, 100)
        few, _ = self.steps()
        self.events('gmail.message', {'thread_id': 'other', 'from': 'someone@example.com', 'labels': []}, 1500)
        many, _ = self.steps()
        self.assertLessEqual(many, few + 5)

    def test_a_reply_in_the_thread_is_found(self):
        pid = self.mail_promise()
        self.events('gmail.message', {'thread_id': 't1', 'from': 'owner@example.com', 'labels': ['SENT']})
        self.assertEqual(self.steps()[1], [])
        reply = self.events('gmail.message', {'thread_id': 't1', 'from': 'Sam <sam@example.com>', 'labels': []})
        self.assertEqual([(p, e) for p, _, e in self.steps()[1]], [(pid, reply)])

    def test_a_long_chat_is_read_once(self):
        pid = self.chat_promise()
        self.events('whatsapp.message', {'chat_id': 'c1', 'from': 'someone else'}, 200)
        with patch.object(cards, 'awaiting_match', wraps=cards.awaiting_match) as match:
            self.assertEqual(self.steps()[1], [])
            self.assertEqual(match.call_count, 200)
            self.assertEqual(self.steps()[1], [])
            self.assertEqual(match.call_count, 200)
            reply = self.events('whatsapp.message', {'chat_id': 'c1', 'from': 'sam'})
            for _ in range(2):  # found again until it is saved
                self.assertEqual([(p, e) for p, _, e in self.steps()[1]], [(pid, reply)])
            self.assertEqual(match.call_count, 202)
        self.store.settle_due_promises()
        with self.store.connect() as db:
            self.assertEqual([tuple(r) for r in db.execute('SELECT promise_id,kind,detail FROM promise_log')], [(pid, 'replied', str(reply))])

    def test_do_it_on_a_promise_reads_before_it_takes_the_write_lock(self):
        pid, locked, settlement = self.mail_promise(), [], self.store.promise_settlement
        with patch.object(self.store, 'promise_settlement', lambda db: locked.append(db.in_transaction) or settlement(db)), \
                patch.object(self.app, 'promise_card', side_effect=RuntimeError('far enough')), self.assertRaisesRegex(RuntimeError, 'far enough'):
            self.app.promise_todo_action('promise_todo', {'id': pid}, owner_dashboard=True)
        self.assertEqual(locked, [False])

    def test_the_worker_that_sends_never_runs_a_check(self):
        checks = ('owed_step', 'held_step', 'promise_step', 'handled_step', 'done_elsewhere_step', 'style_step', 'bounce_step', 'follow_up_step')
        sends = ('send_later_step', 'action_step', 'undo_step', 'merge_effect_step', 'thread_snooze_step')

        class Once:
            left = 1

            def wait(self, _seconds):
                self.left -= 1
                return self.left < 0

        def ran(worker):
            done = []
            for name in checks + sends:
                setattr(self.app, name, lambda *_, name=name, **__: done.append(name))
            self.app.stop = Once()
            with patch('time.monotonic', return_value=10_000):
                worker()
            return done

        self.assertEqual(ran(self.app.action_worker), list(sends))
        self.assertEqual(sorted(ran(self.app.follow_worker)), sorted(checks))


    def test_mail_about_a_bounced_address_is_read_once(self):
        with self.store.connect() as db:
            bounces.ensure(db)
            db.execute("INSERT INTO email_bounces(address,kind,bounced_at,updated_at) VALUES('sam@example.com','hard',?,?)", (MADE, MADE))
        other = {'from': 'someone@example.com', 'to': 'owner@example.com', 'thread_id': 'x', 'labels': []}
        self.events('gmail.message', other, 1500)
        self.events('gmail.message', {**other, 'from': 'owner@example.com', 'to': 'someone@example.com', 'labels': ['SENT']})
        self.app.bounce_step()
        count = [0]

        def tick():
            count[0] += 1

        def look():
            count[0] = 0
            with self.store.connect() as db:
                db.execute('SELECT 1 FROM events LIMIT 1').fetchall()  # a new connection reads the schema first: not the look's
                db.set_progress_handler(tick, 100)
                proofs = (bounces.clear_due(db, NOW, (), self.app._bounce_mail) or ((), []))[1]
                db.set_progress_handler(None, 0)
            return count[0], [(flag['address'], eid, how) for flag, eid, how in proofs]

        self.app._bounce_mail.clear()
        first, _ = look()
        again, _ = look()
        self.assertLess(again, first / 10)
        reply = self.events('gmail.message', {**other, 'from': 'Sam <sam@example.com>'})
        self.assertEqual(look()[1], [('sam@example.com', reply, 'reply')])
        self.assertEqual(look()[1], [('sam@example.com', reply, 'reply')])  # found again until it is saved

    def test_a_workers_round_opens_one_connection(self):
        opened, connect, stop = [], sqlite3.connect, threading.Event()
        with patch.object(core.sqlite3, 'connect', lambda *a, **k: opened.append(connect(*a, **k)) or opened[-1]):
            for turn in timing.rounds(stop, 0):
                for _ in range(3):
                    with self.store.connect() as db:
                        db.execute('SELECT 1 FROM promises').fetchall()
                if len(opened) == 2:
                    stop.set()
            self.assertEqual(len(opened), 2)  # two rounds
            for db in opened:
                with self.assertRaises(sqlite3.ProgrammingError):  # closed with its round
                    db.execute('SELECT 1')
            with self.store.connect():
                pass
            self.assertEqual(len(opened), 3)  # outside a round: its own, as before


if __name__ == '__main__':
    unittest.main()
