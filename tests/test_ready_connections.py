"""The service keeps a few database connections open for the next request or worker's round: a new one reads the whole schema
at its first query, some 10 ms, three or four times on a person's page. What one request leaves never reaches the next."""
import os
import shutil
import sqlite3
import tempfile
import threading
import unittest
from pathlib import Path
from unittest import mock

import machine.main as machine_main
from machine import timing


def event(i):
    return {'account_id': 'acct', 'source_id': f'm{i}', 'kind': 'gmail.message', 'occurred_at': '2026-10-11T09:00:00+00:00', 'title': f'Subject {i}',
            'body': f'Body {i}', 'deleted': False, 'metadata': {'thread_id': f't{i}', 'from': 'Pat <pat@example.com>'}}


class ReadyConnections(unittest.TestCase):
    def setUp(self):
        self.temp = tempfile.TemporaryDirectory()
        self.addCleanup(self.temp.cleanup)
        self.store = machine_main.Store(Path(self.temp.name) / 'events.sqlite', protect=True)
        self.store.commit_page('acct', {'cursor': 1}, [event(i) for i in range(5)])
        self.opened, real = [], sqlite3.connect
        patcher = mock.patch.object(sqlite3, 'connect', lambda *a, **k: (self.opened.append(1), real(*a, **k))[1])
        patcher.start()
        self.addCleanup(patcher.stop)

    def service(self):
        keeper = self.store.keep_open()
        keeper.__enter__()
        self.addCleanup(keeper.__exit__, None, None, None)
        self.opened.clear()

    def round(self, step, apart=False):
        """step(connection) in a round of its own; apart: on another thread, as each browser connection has its own."""
        found = []

        def run():
            with timing.round_connections(), self.store.connect() as db:
                found.append(step(db))
        if apart:
            thread = threading.Thread(target=run)
            thread.start()
            thread.join(20)
        else:
            run()
        return found[0]

    def titles(self, db):
        return [r['title'] for r in db.execute('SELECT title FROM events WHERE deleted=0 ORDER BY id')]

    def test_the_next_request_uses_an_open_one_also_on_another_thread_and_reads_what_is_there_now(self):
        self.service()
        self.assertEqual(len(self.round(self.titles)), 5)
        self.assertEqual(len(self.opened), 1)
        self.store.commit_page('acct', {'cursor': 2}, [event(7)])  # on a connection of its own, as a sync's
        self.opened.clear()
        self.assertEqual(self.round(self.titles, apart=True)[-1], 'Subject 7')  # opened and sealed as before
        self.assertEqual(self.opened, [])

    def test_a_query_left_half_read_neither_shows_the_next_one_old_rows_nor_keeps_the_log_file(self):
        self.service()
        held = []

        def half(db):
            rows = db.execute('SELECT title FROM events ORDER BY id')
            rows.fetchone()
            held.append(rows)
        self.round(half)
        self.store.commit_page('acct', {'cursor': 2}, [event(7)])
        self.assertTrue(self.store.empty_wal())
        self.assertIn('Subject 7', self.round(self.titles))

    def test_one_with_a_table_of_its_own_is_closed(self):
        self.service()
        self.round(lambda db: db.execute('CREATE TEMP TABLE mine(x)'))
        self.assertEqual(self.store._ready, [])

    def test_a_failed_write_leaves_nothing_behind(self):
        self.service()
        with self.assertRaises(ZeroDivisionError):
            self.round(lambda db: (db.execute('DELETE FROM events'), 1 / 0))
        self.assertEqual(len(self.round(self.titles)), 5)

    def test_what_a_caller_set_on_it_is_not_there_for_the_next(self):
        self.service()

        def odd(db):
            db.row_factory, db.isolation_level = None, None
        self.round(odd)
        self.assertEqual(self.round(lambda db: (db.execute('SELECT id FROM events').fetchone()['id'], db.isolation_level)), (1, ''))

    def test_a_database_put_in_its_place_is_read_not_the_one_before(self):
        self.service()
        self.round(self.titles)
        other = Path(self.temp.name) / 'other.sqlite'
        self.assertTrue(self.store.empty_wal())
        shutil.copy(self.store.path, other)
        with sqlite3.connect(other) as db:
            db.execute('PRAGMA journal_mode=DELETE')
            db.execute('CREATE TABLE only_here(x)')
        db.close()
        for tail in ('-wal', '-shm'):
            Path(str(self.store.path) + tail).unlink(missing_ok=True)
        os.replace(other, self.store.path)
        self.assertEqual(self.round(lambda db: db.execute("SELECT COUNT(*) FROM sqlite_master WHERE name='only_here'").fetchone()[0]), 1)

    def test_what_was_kept_on_it_does_not_hide_what_another_connection_wrote(self):
        from machine.people import crm
        self.service()
        with self.store.connect() as db:
            db.execute("INSERT INTO org_aliases(alias,target,created_at) VALUES('old.example','new.example','2026-01-01')")
        self.assertEqual(self.round(crm.aliases), {'old.example': 'new.example'})
        with sqlite3.connect(self.store.path) as other:
            other.execute('DELETE FROM org_aliases')
        other.close()
        self.assertEqual(self.round(crm.aliases), {})

    def test_only_a_few_stay_and_none_after_the_service(self):
        with self.store.keep_open():
            with timing.round_connections(), self.store.connect(), self.store.connect(), self.store.connect(), self.store.connect(), self.store.connect():
                pass
            kept = list(self.store._ready)
            self.assertEqual(len(kept), self.store.READY)
        for db in kept:
            with self.assertRaises(sqlite3.ProgrammingError):
                db.execute('SELECT 1')
        self.round(self.titles)
        self.assertIsNone(self.store._ready)


if __name__ == '__main__':
    unittest.main()
