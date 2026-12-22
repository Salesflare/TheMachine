"""Background discovery works with another SQLite writer; claims recheck the rows they found."""
import contextlib
import datetime as dt
import json
import sqlite3
import tempfile
import threading
import unittest
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path
from unittest.mock import patch

from machine.routines import core as routines
from machine.delivery import deliver
from machine.main import App, Store
from pinned import pinned


NOW = '2026-12-16T12:00:00+00:00'
OLD = '2026-12-15T12:00:00+00:00'
NEWER = '2026-12-16T11:59:00+00:00'


class BackgroundWrites(unittest.TestCase):
    def setUp(self):
        self.enterContext(pinned(NOW))
        tmp = tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        self.store = Store(Path(tmp.name) / 'events.sqlite')
        self.app = object.__new__(App)
        self.app.store = self.store
        self.app.config = {'accounts': [], 'review_worker': {'enabled': True}, 'openclaw_state': tmp.name + '/offline'}

    def old_event(self, *, deleted=0, metadata=None):
        with self.store.connect() as db:
            return db.execute("INSERT INTO events(account_id,source_id,kind,occurred_at,title,body,metadata,deleted,content_hash,ingested_at) "
                              "VALUES('mail','synthetic','gmail.message',?,'Example','',?,?, 'fixture',?)",
                              (OLD, json.dumps(metadata or {}), deleted, OLD)).lastrowid

    def card(self):
        with self.store.connect() as db:
            db.execute("INSERT INTO suggestions(id,dedupe_key,title,body,event_ids,account_ids,status,created_at) "
                       "VALUES('card','example','Example','Example','[]','[]','pending',?)", (OLD,))
            db.execute("INSERT INTO deliveries(suggestion_id,status,updated_at) VALUES('card','queued',?)", (OLD,))

    @contextlib.contextmanager
    def intercept_lock(self, callback, busy_ms=0):
        connect = self.store.connect

        @contextlib.contextmanager
        def guarded():
            with connect() as db:
                execute = db.execute
                execute(f'PRAGMA busy_timeout={busy_ms}')

                def hooked(sql, params=()):
                    if sql == 'BEGIN IMMEDIATE':
                        callback(db)
                    return execute(sql, params)

                db.execute = hooked
                yield db

        with patch.object(self.store, 'connect', guarded):
            yield

    def change_before_lock(self, sql, params=()):
        done = False

        def change(_db):
            nonlocal done
            if not done:
                with contextlib.closing(sqlite3.connect(self.store.path, timeout=0)) as writer, writer:
                    writer.execute(sql, params)
                done = True

        return self.intercept_lock(change)

    def deliver(self):
        return deliver.deliver_one(self.store, self.app.config)

    def test_quiet_steps_return_while_sqlite_has_a_writer(self):
        self.card()
        self.old_event()
        with self.store.connect() as db:
            db.execute("UPDATE suggestions SET status='completed'")
            db.execute("UPDATE deliveries SET status='sent',message_id='42'")
        self.app.bounce_step()  # set initial cursors
        with contextlib.closing(sqlite3.connect(self.store.path, timeout=0)) as writer:
            writer.execute('BEGIN IMMEDIATE')
            with self.intercept_lock(lambda db: None):
                for step in (self.deliver, self.app.promise_step, self.app.bounce_step, self.app.routines_step):
                    with self.subTest(step=step.__name__):
                        step()

    def test_a_broken_old_value_does_not_stop_the_start(self):
        self.card()
        with self.store.connect() as db:
            for (name,) in db.execute("SELECT name FROM sqlite_master WHERE type='index' AND name LIKE 'suggestions_%' AND sql IS NOT NULL").fetchall():
                db.execute(f'DROP INDEX {name}')
            changed = db.execute("UPDATE suggestions SET awaiting='{',outcome='{',status='completed'").rowcount
        self.assertEqual(changed, 1)
        Store(self.store.path)  # its indexes are made again over that row

    def test_snoozed_between_selection_and_claim_is_not_sent(self):
        self.card()
        with self.change_before_lock("UPDATE suggestions SET status='snoozed',snoozed_until='2099-01-01'"), patch.object(deliver, 'telegram') as send:
            self.assertIsNone(self.deliver())
            send.assert_not_called()

    def test_a_reply_between_selection_and_claim_stops_the_nudge(self):
        self.card()
        watch = {'account_id': 'mail', 'kind': 'gmail.message', 'thread_id': 't1', 'since': OLD, 'from': 'sam@example.com'}
        with self.store.connect() as db:
            db.execute('UPDATE suggestions SET awaiting=?', (json.dumps(watch),))
        meta = json.dumps({'thread_id': 't1', 'from': 'sam@example.com'})
        with self.change_before_lock("INSERT INTO events(account_id,source_id,kind,occurred_at,title,body,metadata,content_hash,ingested_at) "
                                     "VALUES('mail','reply','gmail.message',?,'Re: Example','',?,'reply',?)", (NEWER, meta, NEWER)), \
                patch.object(deliver, 'telegram') as send:
            self.assertIsNone(self.deliver())
            send.assert_not_called()
        with self.store.connect() as db:
            self.assertEqual(db.execute('SELECT status FROM suggestions').fetchone()[0], 'completed')

    def test_two_workers_only_send_the_selected_delivery_once(self):
        self.card()
        both = threading.Barrier(2, timeout=10)

        def reach_claim(_db):
            # The receipt also takes a lock. Only the first lock in each worker is the claim.
            current = threading.current_thread()
            if not getattr(current, 'at_claim', False):
                current.at_claim = True
                both.wait()

        with self.intercept_lock(reach_claim, busy_ms=5000), patch.object(deliver, 'telegram', return_value={'messageId': 42}) as send, \
                patch.object(deliver, 'push_notify'), patch.object(deliver, 'deliver_mail'):
            with ThreadPoolExecutor(max_workers=2) as workers:
                tries = [workers.submit(self.deliver) for _ in range(2)]
                self.assertCountEqual([attempt.result(timeout=15) for attempt in tries], [True, None])
            self.assertEqual(send.call_count, 1)
        with self.store.connect() as db:
            self.assertEqual(tuple(db.execute('SELECT status,message_id FROM deliveries').fetchone()), ('sent', '42'))

    def test_a_restored_promise_source_does_not_drop_the_promise(self):
        eid = self.old_event(deleted=1)
        with self.store.connect() as db:
            db.execute("INSERT INTO promises(direction,who,what,check_at,event_id,account_id,status,created_at,updated_at) "
                       "VALUES('mine','Contact','Check the sample','2099-01-01',?,'mail','open',?,?)", (eid, OLD, OLD))
        with self.change_before_lock('UPDATE events SET deleted=0 WHERE id=?', (eid,)):
            self.app.promise_step()
        with self.store.connect() as db:
            self.assertEqual(db.execute('SELECT status FROM promises').fetchone()[0], 'open')

    def test_a_deleted_delivery_report_is_not_recorded(self):
        self.app.bounce_step()
        eid = self.old_event(metadata={'bounce': {'recipients': [{'address': 'contact@example.test', 'kind': 'hard'}]}})
        with self.change_before_lock('UPDATE events SET deleted=1,version=version+1 WHERE id=?', (eid,)):
            self.assertEqual(self.app.bounce_step()['flagged'], 0)
        with self.store.connect() as db:
            self.assertEqual(db.execute('SELECT count(*) FROM email_bounce_events').fetchone()[0], 0)
            self.assertEqual(db.execute('SELECT last_event FROM email_bounce_scan').fetchone()[0], 0)

    def test_a_report_added_to_an_existing_message_is_read_again_before_advancing(self):
        self.app.bounce_step()
        eid = self.old_event()
        report = {'bounce': {'recipients': [{'address': 'contact@example.test', 'kind': 'hard'}]}}
        with self.change_before_lock('UPDATE events SET metadata=?,version=version+1 WHERE id=?', (json.dumps(report), eid)):
            self.assertEqual(self.app.bounce_step()['flagged'], 0)
        self.assertEqual(self.app.bounce_step()['flagged'], 1)
        with self.store.connect() as db:
            self.assertEqual(db.execute('SELECT last_event FROM email_bounce_scan').fetchone()[0], eid)

    def test_a_routine_paused_between_selection_and_lock_does_not_start(self):
        with self.store.connect() as db:
            routines.create(db, 'Count the samples', {'unit': 'day', 'n': 1}, dt.date(2026, 12, 15),
                            '08:00', dt.datetime(2026, 12, 15, 7), OLD)
        with self.change_before_lock("UPDATE routines SET state='paused'"):
            self.app.routines_step()
        with self.store.connect() as db:
            self.assertEqual(db.execute('SELECT count(*) FROM routine_runs').fetchone()[0], 0)


if __name__ == '__main__':
    unittest.main()
