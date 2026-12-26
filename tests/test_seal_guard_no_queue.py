"""A new table's seal guards never queue the owner's presses, and never leave text in the clear. After an install the
owner's Send waited over four minutes: every connect that saw the schema changed read every sealed column of the
database again, some 13 s of CPU each, and the presses, workers and imports that came by all did it at once, sharing
one interpreter. Now a column is read whole only until it is on record as guarded and sealed through (the record comes
last, so a sealing cut short is done again), one thread at a time, and a request hands it to the side thread instead
of waiting for the write lock behind an import."""
import contextlib
import os
import sqlite3
import tempfile
import threading
import time
import unittest
import unittest.mock
from pathlib import Path

from machine import message_seal
import machine.main as machine_main
from machine import timing as request_timing

CANARY = 'Zanzibarquill'
NEW_TABLE = 'CREATE TABLE network_replies(ask_id TEXT PRIMARY KEY,body TEXT NOT NULL,at TEXT NOT NULL)'
PLAIN_ROW = ("INSERT INTO network_replies VALUES('a',?,'t')", (CANARY,))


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
        self.read = []  # the columns read whole
        plain = message_seal.guard_column

        def guard_column(db, table, column, plain_keys):
            self.read.append((table, column))
            return plain(db, table, column, plain_keys)
        patcher = unittest.mock.patch.object(message_seal, 'guard_column', guard_column)
        patcher.start()
        self.addCleanup(patcher.stop)
        self.addCleanup(request_timing.aside_settled)

    def connect(self):
        return contextlib.closing(sqlite3.connect(self.path, isolation_level=None))

    def raw(self, *statements):
        """Code that knew nothing of sealing changes the schema (a migration, joining a Fleet)."""
        with self.connect() as raw:
            for statement in statements:
                raw.execute(*statement) if isinstance(statement, tuple) else raw.execute(statement)

    def plain_rows(self):
        with self.connect() as raw:
            return raw.execute("SELECT count(*) FROM network_replies WHERE typeof(body)='text'").fetchone()[0]

    def test_a_schema_change_reads_no_sealed_column_again(self):
        self.raw('CREATE TABLE plain_new(id INTEGER PRIMARY KEY, at TEXT)')
        with self.store.connect() as db:
            db.execute('SELECT 1').fetchone()
        self.assertEqual(self.read, [])  # before: every sealed column, events.title, body and metadata among them
        with machine_main.Store(self.path).connect():  # a restart reads none either
            pass
        self.assertEqual(self.read, [])

    def test_threads_after_a_new_table_read_only_its_column_and_seal_it(self):
        self.raw(NEW_TABLE, PLAIN_ROW)
        start = threading.Barrier(8)

        def connect():
            start.wait()
            with self.store.connect() as db:
                db.execute('SELECT count(*) FROM events').fetchone()
        threads = [threading.Thread(target=connect) for _ in range(8)]
        [t.start() for t in threads]
        [t.join(30) for t in threads]
        self.assertEqual(self.read, [('network_replies', 'body')])  # before: 8 threads, each every sealed column
        self.assertEqual(self.plain_rows(), 0)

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
        with self.connect() as raw:  # the side thread made the guards once the lock was free
            names = {r[0] for r in raw.execute("SELECT name FROM sqlite_master WHERE type='trigger' AND tbl_name='network_replies'")}
        self.assertEqual(names, {'mc_network_replies_body_insert', 'mc_network_replies_body_update'})
        with self.store.connect() as db:
            db.execute("INSERT INTO network_replies VALUES('b',?,'t')", (CANARY,))
        self.assertEqual(self.plain_rows(), 0)

    def test_guards_that_never_got_the_write_lock_are_made_by_the_next_connect(self):
        self.raw(NEW_TABLE, PLAIN_ROW)
        held = sqlite3.connect(self.path, timeout=5, isolation_level=None)
        self.addCleanup(held.close)
        held.execute('BEGIN IMMEDIATE')
        with unittest.mock.patch.object(machine_main.Store, 'BUSY_TIMEOUT', 0.1), self.assertLogs('personal-assistant', 'WARNING') as logged:
            for _ in range(2):  # not taken for guarded: each tries, and goes on without
                with self.store.connect() as db:
                    self.assertEqual(db.execute("SELECT count(*) FROM sqlite_master WHERE type='trigger' AND tbl_name='network_replies'").fetchone()[0], 0)
        self.assertEqual(sum('sealed guards wait' in line for line in logged.output), 2)
        held.rollback()
        with self.store.connect() as db:
            self.assertEqual(db.execute("SELECT count(*) FROM sqlite_master WHERE type='trigger' AND tbl_name='network_replies'").fetchone()[0], 2)
        self.assertEqual(self.plain_rows(), 0)  # what came in before them is sealed too

    def test_a_sealing_cut_short_after_the_guards_is_done_again_after_a_restart(self):
        self.raw(NEW_TABLE, PLAIN_ROW)
        with unittest.mock.patch.object(message_seal.Sealer, 'seal', side_effect=RuntimeError('stopped')):
            with self.assertRaises(RuntimeError), self.store.connect():
                pass
        with self.connect() as raw:  # the guards were made, the old row not sealed yet
            self.assertEqual(raw.execute("SELECT count(*) FROM sqlite_master WHERE tbl_name='network_replies' AND type='trigger'").fetchone()[0], 2)
        self.assertEqual(self.plain_rows(), 1)
        with machine_main.Store(self.path).connect():  # the service starts again
            pass
        self.assertEqual(self.plain_rows(), 0)  # judged by the guards' names alone, it was never read again

    def rebuild_with_a_plain_row(self):
        """A migration rebuilds a table that was on record as sealed through: its guards go with the old table, and a
        row written before they are back is plain."""
        self.raw('CREATE TABLE nr_new(ask_id TEXT PRIMARY KEY,body TEXT NOT NULL,at TEXT NOT NULL)',
                 'INSERT INTO nr_new SELECT * FROM network_replies', 'DROP TABLE network_replies',
                 'ALTER TABLE nr_new RENAME TO network_replies',
                 "INSERT INTO network_replies VALUES('r2','written before the guards were back','t')")

    def test_a_rebuilt_table_cut_short_after_its_guards_is_sealed_after_a_restart(self):
        self.raw(NEW_TABLE, PLAIN_ROW)
        with self.store.connect():  # guarded, sealed, on record
            pass
        self.assertEqual(self.plain_rows(), 0)
        self.rebuild_with_a_plain_row()
        with unittest.mock.patch.object(message_seal.Sealer, 'seal', side_effect=RuntimeError('stopped')):
            with self.assertRaises(RuntimeError), machine_main.Store(self.path).connect():
                pass
        self.assertEqual(self.plain_rows(), 1)  # the guards are back, the row not sealed yet
        with machine_main.Store(self.path).connect():
            pass
        self.assertEqual(self.plain_rows(), 0)  # before: the old record made it look sealed through

    def test_guards_put_back_elsewhere_after_a_rebuild_leave_the_column_to_be_read(self):
        self.raw(NEW_TABLE, PLAIN_ROW)
        with self.store.connect():
            pass
        self.rebuild_with_a_plain_row()
        store = machine_main.Store(self.path)
        with unittest.mock.patch.object(message_seal, 'seal_new', return_value=0), store.connect() as db:
            message_seal.ensure_triggers(db)  # a feature's own write path puts the guards back (responsibilities, shared graph)
        with machine_main.Store(self.path).connect():
            pass
        self.assertEqual(self.plain_rows(), 0)

    def test_a_table_changed_while_it_is_read_is_not_put_on_record(self):
        self.raw(NEW_TABLE, PLAIN_ROW)
        made = message_seal._table_made
        calls = []

        def changed_meanwhile(db, table):
            calls.append(table)
            if len(calls) == 2:  # between the read and the record: a migration rebuilds the table
                self.rebuild_with_a_plain_row()
            return made(db, table)
        with unittest.mock.patch.object(message_seal, '_table_made', side_effect=changed_meanwhile), self.store.connect():
            pass
        with self.connect() as raw:
            self.assertEqual(raw.execute('SELECT count(*) FROM seal_backfills WHERE guard_hash=?',
                                         (message_seal._guard_hash('network_replies', 'body', None),)).fetchone()[0], 0)
        with machine_main.Store(self.path).connect():
            pass
        self.assertEqual(self.plain_rows(), 0)

    def test_sealing_in_place_never_holds_the_log_for_a_reader(self):
        self.raw(NEW_TABLE, PLAIN_ROW)
        reader = sqlite3.connect(self.path, isolation_level=None)
        self.addCleanup(reader.close)
        reader.execute('BEGIN')
        reader.execute('SELECT count(*) FROM events').fetchone()  # a page's read, its snapshot open
        started = time.monotonic()
        with self.store.connect():
            pass
        self.assertLess(time.monotonic() - started, 3)  # before: the log's emptying waited the 20 s busy timeout
        self.assertEqual(self.plain_rows(), 0)

    def test_a_guard_unlike_todays_is_made_anew_and_its_column_sealed(self):
        self.raw(NEW_TABLE)
        with self.store.connect():
            pass
        self.raw('DROP TRIGGER mc_network_replies_body_insert',  # an older or damaged guard, under today's name
                 'CREATE TRIGGER mc_network_replies_body_insert AFTER INSERT ON network_replies BEGIN SELECT 1; END', PLAIN_ROW)
        self.assertEqual(self.plain_rows(), 1)
        with machine_main.Store(self.path).connect():
            pass
        self.assertEqual(self.plain_rows(), 0)
        with self.connect() as raw:
            sql = raw.execute("SELECT sql FROM sqlite_master WHERE name='mc_network_replies_body_insert'").fetchone()[0]
        self.assertEqual(sql, message_seal._guard_sql('network_replies', 'body')[0])

    def test_the_backfill_runs_fixed_sql_for_the_listed_columns_only(self):
        with self.store.connect() as db:
            for bad in (('events', 'title; DROP TABLE events'), ('notes_x', 'body'), (None, None)):
                with self.assertRaises(ValueError):
                    message_seal.guard_column(db, *bad, None)
            self.assertTrue(db.execute("SELECT 1 FROM sqlite_master WHERE name='events'").fetchone())

    def test_a_table_made_while_the_check_runs_is_guarded_on_the_next_connect(self):
        self.raw('CREATE TABLE plain_new(id INTEGER PRIMARY KEY, at TEXT)')  # a schema change to check
        listed = message_seal.unguarded

        def unguarded(db):
            found = listed(db)
            self.raw(NEW_TABLE, PLAIN_ROW)  # a worker makes a sealed table meanwhile, and writes to it
            return found
        with unittest.mock.patch.object(message_seal, 'unguarded', unguarded), self.store.connect():
            pass
        self.assertEqual(self.plain_rows(), 1)
        with self.store.connect():  # before: the later schema version was kept, this connect checked nothing
            pass
        self.assertEqual(self.plain_rows(), 0)


if __name__ == '__main__':
    unittest.main()
