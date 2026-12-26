"""A Do it's start reads the database on one connection a thread, not one a read (machine/app/prep_starts.py,
prep_context.py). The reused connection carries nothing from one step into the next: no open transaction, no older state
of the database, and it never leaves its thread (machine/timing.py round_connections)."""
from pathlib import Path
import sqlite3
import subprocess
import sys
import tempfile
import threading
import unittest
from unittest.mock import patch

import machine.main as machine_main
from machine import timing
from machine.store import core
from machine import timeutil


class Starts(unittest.TestCase):
    def setUp(self):
        temp = tempfile.TemporaryDirectory()
        self.addCleanup(temp.cleanup)
        self.path = Path(temp.name) / 'events.sqlite'
        self.store = machine_main.Store(self.path)
        self.store.commit_page('work', {}, [{'account_id': 'work', 'source_id': f'm{n}', 'kind': 'gmail.message', 'occurred_at': timeutil.now(),
                                             'title': f'Mail {n}', 'body': 'Body', 'metadata': {}, 'deleted': False} for n in range(1, 5)])
        self.sid = self.store.suggest('task', 'Prepare a draft', 'I can draft this.', [1])['id']
        self.app = object.__new__(machine_main.App)
        self.app.store, self.app.config, self.app.stop = self.store, {'accounts': []}, threading.Event()

    def elsewhere(self, title):
        """Another process changes a message, committed when this returns."""
        subprocess.run([sys.executable, '-c', 'import sqlite3,sys; db=sqlite3.connect(sys.argv[1],timeout=20); '
                        'db.execute("CREATE TABLE IF NOT EXISTS elsewhere(title TEXT)"); db.execute("DELETE FROM elsewhere"); '
                        'db.execute("INSERT INTO elsewhere VALUES(?)",(sys.argv[2],)); db.commit(); db.close()', str(self.path), title], check=True, timeout=60)

    def seen(self):
        with self.store.connect() as db:
            return db, db.execute('SELECT title FROM elsewhere').fetchone()[0]

    def test_a_step_sees_what_another_process_wrote_since_the_step_before(self):
        self.elsewhere('first')
        with timing.round_connections():
            before, title = self.seen()
            self.assertEqual(title, 'first')
            self.elsewhere('second')
            after, title = self.seen()
        self.assertIs(before, after, 'the same connection')
        self.assertEqual(title, 'second')

    def test_also_after_a_query_that_was_not_read_to_its_end(self):
        self.elsewhere('first')
        with timing.round_connections():
            with self.store.connect() as first:
                half = first.execute('SELECT id FROM events ORDER BY id')  # held here past its step
                half.fetchone()
            self.elsewhere('second')
            again, title = self.seen()
            self.assertIs(first, again)
            self.assertEqual(title, 'second')
            with self.assertRaises(sqlite3.ProgrammingError):  # as when each step closed its connection
                half.fetchone()

    def test_no_transaction_goes_into_the_next_step_also_not_from_one_that_failed(self):
        with timing.round_connections():
            with self.assertRaises(RuntimeError):
                with self.store.connect() as db:
                    db.execute('BEGIN IMMEDIATE')
                    db.execute("UPDATE suggestions SET title='Half done' WHERE id=?", (self.sid,))
                    raise RuntimeError('stopped')
            with self.store.connect() as db:
                self.assertFalse(db.in_transaction)
                self.assertEqual(db.execute('SELECT title FROM suggestions WHERE id=?', (self.sid,)).fetchone()[0], 'Prepare a draft')
            self.elsewhere('written while the round goes on')  # nothing holds the write lock

    def test_a_review_round_reuses_one_connection_and_waits_with_none(self):
        rounds, waits = [], []

        def step():
            for _ in range(3):
                with self.store.connect() as db:
                    rounds[-1].append(db)

        def wait(seconds):
            waits.append(seconds)
            for db in rounds[-1] if rounds else ():
                with self.assertRaises(sqlite3.ProgrammingError):
                    db.execute('SELECT 1')
            rounds.append([])
            return len(waits) > 2
        self.app.review_wait = wait
        self.app.review_tick = lambda: 7
        self.app.follow_config = step
        for name in ('model_check_kick', 'first_pass_step', 'review_step', 'profile_step', 'first_profile_step', 'orgs_backfill_step',
                     'share_history_step', 'roles_backlog_step', 'recap_step', 'still_needed_step', 'blockers_step'):
            setattr(self.app, name, lambda: None)
        self.app.review_worker()
        self.assertEqual(waits, [7, 7, 7])
        self.assertEqual([len({id(db) for db in dbs}) for dbs in rounds], [1, 1, 0])
        self.assertIsNot(rounds[0][0], rounds[1][0])
        self.assertIsNone(getattr(timing._ROUND, 'value', None))

    def started(self):
        """One start through its worker: ({thread: connections it opened}, the connections, what was sent)."""
        opened, real, sent = {}, sqlite3.connect, []
        made = []

        class Counted:
            def __getattr__(self, name):
                return getattr(sqlite3, name)

            def connect(self, *args, **kwargs):
                db = real(*args, **kwargs)
                made.append((threading.get_ident(), db))
                return db
        self.store.decide(self.sid, 'accept', '', 'click', 'dashboard')
        self.app.prep_apart = True
        done = threading.Event()

        def runner(request):
            sent.append(request)
            return {'status': 'admitted'}
        real_start = machine_main.App._prep_start

        def start(app, job, run):
            opened['start'] = threading.get_ident()
            try:
                real_start(app, job, run)
            finally:
                done.set()
        with patch.object(core, 'sqlite3', Counted()), patch.object(machine_main.App, '_prep_start', start):
            self.app.preparation_step(runner)
            self.assertTrue(done.wait(60))
        return opened['start'], made, sent

    def test_a_start_opens_one_connection_on_its_thread_and_closes_all_it_opened(self):
        thread, made, sent = self.started()
        self.assertEqual(len(sent), 1)
        own = [db for ident, db in made if ident == thread]
        self.assertLessEqual(len(own), 3, 'one, and one for each read made inside another')
        for ident, db in made:
            if ident != threading.get_ident():
                with self.assertRaisesRegex(sqlite3.ProgrammingError, 'closed|thread'):
                    db.execute('SELECT 1')
        self.assertIsNone(getattr(timing._ROUND, 'value', None))

    def test_the_parts_read_side_by_side_never_share_a_connection(self):
        by_thread, both = {}, threading.Barrier(2, timeout=30)

        def part(sid):
            both.wait()  # passes only while two parts are being read
            for _ in range(3):
                with self.store.connect() as db:
                    by_thread.setdefault(threading.get_ident(), set()).add(id(db))
            both.wait()
            return ''
        self.app.related_lines = part
        with patch.object(machine_main.App, 'note_lines', lambda app, sid: part(sid)):
            _, _, sent = self.started()
        self.assertEqual(len(sent), 1)
        self.assertEqual(len(by_thread), 2)
        first, second = by_thread.values()
        self.assertEqual((len(first), len(second)), (1, 1), 'each part reuses its own')
        self.assertFalse(first & second)


if __name__ == '__main__':
    unittest.main()
