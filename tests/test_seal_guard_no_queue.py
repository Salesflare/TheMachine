"""A new table's seal guards never queue the owner's presses. After an install the owner's Send waited over four minutes:
every connect that saw the schema changed read every sealed column of the database again, some 13 s of CPU each, and
the presses, workers and imports that came by all did it at once, sharing one interpreter. Now only the columns whose
guards were just made are read, and a request hands the guards to the side thread instead of waiting for the write
lock behind an import."""
import os
import sqlite3
import tempfile
import threading
import time
import unittest
import unittest.mock
from pathlib import Path

import message_seal
import machine.main as machine_main
from machine import timing as request_timing

CANARY = 'Zanzibarquill'
NEW_TABLE = 'CREATE TABLE network_replies(ask_id TEXT PRIMARY KEY,body TEXT NOT NULL,at TEXT NOT NULL)'


def event(i):
    return {'account_id': 'acct', 'source_id': f'm{i}', 'kind': 'gmail.message', 'occurred_at': f'2026-10-1{i % 9}T09:00:00+00:00',
            'title': f'{CANARY} subject {i}', 'body': f'The {CANARY} contract {i}', 'deleted': False,
            'metadata': {'thread_id': f't{i}', 'from': 'Pat <pat@example.com>'}}


class SealGuardNoQueue(unittest.TestCase):
    def setUp(self):
        patcher = unittest.mock.patch.dict(os.environ)
        patcher.start()
        self.addCleanup(patcher.stop)
        os.environ.pop('MESSAGE_PROTECTION_TEST', None)
        self.temp = tempfile.TemporaryDirectory()
        self.addCleanup(self.temp.cleanup)
        self.path = Path(self.temp.name) / 'events.sqlite'
        self.store = machine_main.Store(self.path, protect=True)
        self.store.commit_page('acct', {'cursor': 1}, [event(i) for i in range(20)])
        with self.store.connect() as db:
            db.execute('DROP TABLE IF EXISTS network_replies')
        with self.store.connect():  # the schema as the store knows it
            pass
        self.read = []  # the columns each leftovers call read
        plain = message_seal.leftovers

        def leftovers(db, seal=False, columns=None):
            self.read.append(list(message_seal.sealed_columns(db) if columns is None else columns))
            return plain(db, seal) if columns is None else plain(db, seal, columns)
        patcher = unittest.mock.patch.object(message_seal, 'leftovers', leftovers)
        patcher.start()
        self.addCleanup(patcher.stop)
        self.addCleanup(request_timing.aside_settled)

    def raw(self, *statements):
        """Code that knew nothing of sealing changes the schema (a migration, joining a Fleet)."""
        with sqlite3.connect(self.path) as raw:
            for statement in statements:
                raw.execute(*statement) if isinstance(statement, tuple) else raw.execute(statement)

    def sealed(self):
        with sqlite3.connect(self.path) as raw:
            return raw.execute("SELECT count(*) FROM network_replies WHERE typeof(body)='blob'").fetchone()[0]

    def test_a_schema_change_reads_no_sealed_column_again(self):
        self.raw('CREATE TABLE plain_new(id INTEGER PRIMARY KEY, at TEXT)')
        with self.store.connect() as db:
            db.execute('SELECT 1').fetchone()
        self.assertEqual(self.read, [[]])  # before: every sealed column, events.title, body and metadata among them

    def test_threads_after_a_new_table_read_only_its_column_and_seal_it(self):
        self.raw(NEW_TABLE, ("INSERT INTO network_replies VALUES('a',?,'t')", (CANARY,)))
        start = threading.Barrier(8)

        def connect():
            start.wait()
            with self.store.connect() as db:
                db.execute('SELECT count(*) FROM events').fetchone()
        threads = [threading.Thread(target=connect) for _ in range(8)]
        [t.start() for t in threads]
        [t.join(30) for t in threads]
        read = {column[:2] for columns in self.read for column in columns}
        self.assertEqual(read, {('network_replies', 'body')})  # before: 8 threads, each every sealed column
        self.assertEqual(self.sealed(), 1)

    def test_a_press_never_waits_for_the_guards_behind_a_held_write_lock(self):
        self.raw(NEW_TABLE)
        held = sqlite3.connect(self.path, timeout=5, isolation_level=None, check_same_thread=False)
        held.execute('BEGIN IMMEDIATE')  # an import's page, holding the write lock
        held.execute("INSERT OR REPLACE INTO checkpoints(account_id,state) VALUES('held','{}')")
        release = threading.Timer(15, held.rollback)
        release.start()
        self.addCleanup(lambda: (release.cancel(), held.close()))
        timing = {'db_wait': 0.0, 'db_held': 0.0, 'db_connections': 0, 'cpu': time.thread_time(), 'read': False}
        request_timing._REQUEST_TIMING.value = timing  # a press (a POST) being answered on this thread
        started = time.monotonic()
        try:
            with unittest.mock.patch.object(machine_main.Store, 'BUSY_TIMEOUT', 5), self.store.connect() as db:
                self.assertEqual(db.execute('SELECT count(*) FROM events').fetchone()[0], 20)
        finally:
            request_timing._REQUEST_TIMING.value = None
            request_timing.close_kept(timing)
        self.assertLess(time.monotonic() - started, 2.0)  # before: it waited for the lock, then failed
        held.rollback()
        self.assertTrue(request_timing.aside_settled(15))
        with sqlite3.connect(self.path) as raw:  # the side thread made the guards once the lock was free
            names = {r[0] for r in raw.execute("SELECT name FROM sqlite_master WHERE type='trigger' AND tbl_name='network_replies'")}
        self.assertEqual(names, {'mc_network_replies_body_insert', 'mc_network_replies_body_update'})
        with self.store.connect() as db:
            db.execute("INSERT INTO network_replies VALUES('b',?,'t')", (CANARY,))
        self.assertEqual(self.sealed(), 1)


if __name__ == '__main__':
    unittest.main()
