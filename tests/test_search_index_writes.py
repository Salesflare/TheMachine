"""A write to a table with a full-text index doesn't fail because another connection just changed the database's tables
(machine/timing.py INDEXED_TABLES). Each test opens a connection, has another one make a table, then writes: without the
check first, SQLite answers "no such table: events" or "vtable constructor failed" every time."""
import contextlib
from pathlib import Path
import re
import sqlite3
import sys
import tempfile
import threading
import time
import unittest
from unittest import mock

sys.path.insert(0, str(Path(__file__).parent))
import seams  # noqa: E402,F401
from machine import message_seal  # noqa: E402
from machine.search import result_search  # noqa: E402
from machine import timing  # noqa: E402
from machine.main import Store  # noqa: E402
from machine.search import passages  # noqa: E402

WRITES = re.compile(r'(?:INSERT(?:\s+OR\s+\w+)?\s+INTO|REPLACE\s+INTO|UPDATE(?:\s+OR\s+\w+)?|DELETE\s+FROM)\s+"?(\w+)', re.I)
EVENT = ("INSERT INTO events(account_id,source_id,kind,occurred_at,title,body,metadata,deleted,content_hash,ingested_at) "
         "VALUES('work',?,'gmail.message','2026-11-06T09:00:00+00:00','Hello','A message','{}',0,?,'2026-11-06T09:00:00+00:00')")


def message(n):
    return {'account_id': 'work', 'source_id': f'm{n}', 'kind': 'gmail.message', 'occurred_at': '2026-11-06T09:00:00+00:00',
            'title': 'Hello', 'body': f'Message {n}', 'metadata': {'from': 'Sam <sam@acme.example>'}, 'deleted': False}


class IndexedWrites(unittest.TestCase):
    protect = False

    def setUp(self):
        tmp = tempfile.TemporaryDirectory(); self.addCleanup(tmp.cleanup)
        self.store = Store(Path(tmp.name) / 'events.sqlite', protect=self.protect)
        with self.store.connect() as db:
            passages.ensure(db)
            result_search.ensure(db)
        self.made = 0

    def change_tables(self):
        """Another connection makes a table, as joining a Fleet or a first use does."""
        self.made += 1
        with contextlib.closing(sqlite3.connect(self.store.path)) as other:
            other.execute(f'CREATE TABLE made_meanwhile_{self.made}(a TEXT)')
            other.commit()

    def count(self, table='events'):
        with self.store.connect() as db:
            return db.execute(f'SELECT count(*) FROM {table}').fetchone()[0]

    def test_every_table_whose_triggers_reach_an_index_is_known(self):
        with self.store.connect() as db:
            made = [dict(r) for r in db.execute('SELECT type,name,tbl_name,sql FROM sqlite_master')]
        reach = {r['name'] for r in made if r['type'] == 'table' and 'using fts5' in (r['sql'] or '').lower()}
        self.assertTrue(reach)
        indexes, triggers = set(reach), [(r['tbl_name'], set(WRITES.findall(r['sql'].split('BEGIN', 1)[1]))) for r in made if r['type'] == 'trigger']
        while more := {table for table, written in triggers if written & reach} - reach:
            reach |= more
        self.assertEqual(sorted(reach - indexes), sorted(timing.INDEXED_TABLES), 'machine/timing.py INDEXED_TABLES: every table with a trigger that '
                         'writes a full-text index, also through another table')

    def test_a_write_after_another_connection_changed_the_tables(self):
        for name, sql, values in (('insert', EVENT, ('a', 'a')), ('update', "UPDATE events SET title='New' WHERE source_id=?", ('a',)),
                                  ('delete', 'DELETE FROM events WHERE source_id=?', ('a',)),
                                  ('fact', "INSERT INTO facts(text,decision_id,created_at) VALUES(?,'d1','2026-11-06')", ('Sam likes tea',))):
            with self.subTest(name), self.store.connect() as db:
                db.execute('SELECT 1 FROM events LIMIT 1').fetchall()
                self.change_tables()
                self.assertEqual(db.execute(sql, values).rowcount, 1)
        with self.subTest('many at once'), self.store.connect() as db:
            db.execute('SELECT 1 FROM events LIMIT 1').fetchall()
            self.change_tables()
            db.executemany(EVENT, ((f'b{n}', f'b{n}') for n in range(3)))
        self.assertEqual((self.count(), self.count('facts')), (3, 1))

    def test_a_search_while_another_connection_changes_the_tables(self):
        """SQLite bears one change while it opens the index for a search, not two: then it is asked once more, and what stays broken is said."""
        with self.store.connect() as db:
            db.execute(EVENT, ('r', 'r'))
        words, asked = message_seal.match(self.store, ['hello'], ''), []

        def search(changes, fixed=True):
            asked.clear()

            def seen(sql):  # SQLite's own questions while it opens the index
                asked.append(sql)
                if len(asked) <= changes:
                    self.change_tables()
            with self.opened('implicit', fixed) as db:
                db.set_trace_callback(seen)
                try:
                    return len(db.execute('SELECT rowid FROM event_search WHERE event_search MATCH ?', (words,)).fetchall())
                finally:
                    db.set_trace_callback(None)
        self.assertEqual((search(0), search(1)), (1, 1))
        with self.assertRaisesRegex(sqlite3.OperationalError, timing.INDEX_NOT_OPENED):
            search(2, fixed=False)
        self.assertEqual(search(2), 1)
        with self.assertRaisesRegex(sqlite3.OperationalError, timing.INDEX_NOT_OPENED):
            search(99, fixed=False)
        once = len(asked)
        with self.assertRaisesRegex(sqlite3.OperationalError, timing.INDEX_NOT_OPENED):
            search(99)
        self.assertEqual(len(asked), 2 * once)  # one time more, not on and on

    def test_an_import_and_an_event_of_our_own(self):
        real = timing.StoreConnection.execute
        changed = []

        def meanwhile(db, sql, parameters=(), /):  # just before the first write to events: the narrowest moment
            if sql.lstrip().startswith('INSERT') and 'INTO events(' in sql and not changed:
                changed.append(1)
                self.change_tables() if not db.in_transaction else None
            return real(db, sql, parameters)
        for name, write in (('import', lambda: self.store.commit_page('work', {'cursor': 1}, [message(n) for n in range(3)])),
                            ('own event', lambda: self.store.reviewed_event('work', 'own', 'fleet.brief', 'A brief line', 'Its words', {}))):
            changed.clear()
            with self.subTest(name), mock.patch.object(timing.StoreConnection, 'execute', meanwhile):
                write()
            self.assertTrue(changed)
        self.assertEqual(self.count(), 4)

    def test_a_connection_without_transactions_commits_the_write_at_once(self):
        with self.store.connect() as db:
            db.isolation_level = None
            db.execute('SELECT 1 FROM events LIMIT 1').fetchall()
            self.change_tables()
            db.execute(EVENT, ('c', 'c'))
            self.assertFalse(db.in_transaction)
            self.assertEqual(self.count(), 1)
            with self.assertRaises(sqlite3.IntegrityError):
                db.execute(EVENT, ('c', 'c'))
            self.assertFalse(db.in_transaction)

    def test_one_check_a_transaction_however_many_rows(self):
        asked = []
        with self.store.connect() as db:
            db.set_trace_callback(asked.append)
            for n in range(20):
                db.execute(EVENT, (f'd{n}', f'd{n}'))
            db.commit()
            db.execute(EVENT, ('e', 'e'))
            db.set_trace_callback(None)
        self.assertEqual(asked.count(timing.SCHEMA_CHECK), 2)
        self.assertEqual(sum(s.startswith('BEGIN') for s in asked), 2)

    @contextlib.contextmanager
    def opened(self, mode, fixed=True):
        """A connection in each way a transaction starts; fixed False: as it was, without the check."""
        db = sqlite3.connect(self.store.path, timeout=20, factory=timing.StoreConnection if fixed else timing.Connection)
        with contextlib.closing(db):
            if self.store.sealer:
                message_seal.attach(db, self.store.sealer)
            db.execute('SELECT 1 FROM events LIMIT 1').fetchall()
            if mode == 'autocommit':
                db.isolation_level = None
            elif mode != 'implicit':
                db.execute(mode)
            yield db

    def lock_free(self):
        with contextlib.closing(sqlite3.connect(self.store.path, timeout=0)) as other:
            try:
                other.execute('BEGIN IMMEDIATE')
            except sqlite3.OperationalError:
                return False
            return True

    MODES = ('implicit', 'autocommit', 'BEGIN', 'SAVEPOINT one')

    def test_a_write_waits_for_the_lock_another_connection_holds(self):
        for n, mode in enumerate(self.MODES):
            held, waiting = threading.Event(), threading.Event()

            def hold():
                with contextlib.closing(sqlite3.connect(self.store.path, timeout=20)) as other:
                    other.execute('BEGIN IMMEDIATE')
                    held.set()
                    waiting.wait(20)
                    time.sleep(0.3)  # the write below is asking by now; later is fine too
                    other.commit()
            with self.subTest(mode), self.opened(mode) as db:
                holder = threading.Thread(target=hold)
                holder.start()
                self.assertTrue(held.wait(20))
                waiting.set()
                try:
                    db.execute(EVENT, (f'w{n}', f'w{n}'))
                    if db.in_transaction:
                        db.execute('COMMIT')
                finally:
                    holder.join()
                self.assertEqual(self.count(), n + 1)

    def test_a_write_that_fails_keeps_the_lock_no_longer_than_before(self):
        with self.store.connect() as db:
            db.execute(EVENT, ('g', 'g'))
        for mode in self.MODES:
            after = []
            for fixed in (False, True):
                with self.opened(mode, fixed) as db:
                    with self.assertRaises(sqlite3.IntegrityError):
                        db.execute(EVENT, ('g', 'g'))
                    after.append((db.in_transaction, self.lock_free()))
                    if db.in_transaction:
                        db.rollback()
                    self.assertTrue(self.lock_free())
            with self.subTest(mode):
                self.assertEqual(after[1], after[0])
                self.assertEqual(after[1], (False, True) if mode == 'autocommit' else (True, False))

    def test_a_transaction_that_already_read_is_refused_at_once_as_before(self):
        for fixed in (False, True):
            with self.subTest(fixed=fixed), self.opened('BEGIN', fixed) as db:
                db.execute('SELECT count(*) FROM events').fetchall()
                self.change_tables()
                with self.assertRaisesRegex(sqlite3.OperationalError, 'locked'):
                    db.execute(EVENT, ('h', 'h'))
                db.rollback()

    def test_many_rows_are_worked_out_before_the_lock(self):
        with self.store.connect() as db:
            def rows():
                with contextlib.closing(sqlite3.connect(self.store.path, timeout=0)) as other:  # nobody holds the write lock
                    other.execute('BEGIN IMMEDIATE')
                    other.rollback()
                yield ('f', 'f')
            db.executemany(EVENT, rows())
        self.assertEqual(self.count(), 1)

    def test_a_page_that_failed_is_read_again_with_nothing_lost(self):
        """What a failure here meant before: the page and its cursor go in together, so neither is kept."""
        real = timing.StoreConnection.execute

        def fails(db, sql, parameters=(), /):
            if 'INTO events(' in sql and parameters and 'm1' in parameters:
                raise sqlite3.OperationalError('no such table: events')
            return real(db, sql, parameters)
        page = [message(n) for n in range(3)]
        with mock.patch.object(timing.StoreConnection, 'execute', fails), self.assertRaises(sqlite3.OperationalError):
            self.store.commit_page('work', {'cursor': 2}, page)
        self.assertEqual((self.count(), self.store.checkpoint('work')), (0, None))
        self.store.commit_page('work', {'cursor': 2}, page)
        self.assertEqual((self.count(), self.store.checkpoint('work')), (3, {'cursor': 2}))


class IndexedWritesSealed(IndexedWrites):
    protect = True


if __name__ == '__main__':
    unittest.main()
