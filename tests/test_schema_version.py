"""The schema version (machine/store/schema_version.py): a new database starts at SCHEMA_VERSION with one
schema_migrations row per step, an older one steps up once, a newer one (after a rollback) keeps its number, and a
change to the set of tables can't land without a new version. Temporary databases only, no model call, no send."""
import sqlite3
import tempfile
import unittest
from contextlib import closing
from pathlib import Path

from pinned import pinned

import machine.main as machine_main
from machine.export import inventory
from machine.store import list_refs, salesflare_links, schema_version

NOW = '2026-11-29T09:00:00+00:00'


def notes(first):
    """Every step's note on an old database with no other data: the first step's as given, the side tables' fill with
    nothing in the lists (list_refs.py), and None for a step that changes no data."""
    known = {1: first, list_refs.STEP: list_refs.note({mirror: 0 for mirror in list_refs.MIRRORS}),
             salesflare_links.STEP: 'salesflare links: 0 of 0 moved to the feed'}
    return [known.get(n) for n in sorted(schema_version.MIGRATIONS)]


class SchemaVersion(unittest.TestCase):
    def setUp(self):
        temp = tempfile.TemporaryDirectory()
        self.addCleanup(temp.cleanup)
        self.dir = Path(temp.name)

    def old_database(self, *rows):
        """A database from before the version: user_version 0, with the orphan network_sent and these rows in it."""
        path = self.dir / 'old.sqlite'
        with closing(sqlite3.connect(path)) as db, db:
            db.execute('CREATE TABLE network_sent(ask_id TEXT PRIMARY KEY,at TEXT NOT NULL)')
            db.executemany('INSERT INTO network_sent VALUES(?,?)', rows)
        return path

    def migrations(self, path):
        with closing(sqlite3.connect(path)) as db:
            return db.execute('PRAGMA user_version').fetchone()[0], db.execute('SELECT version,name,at,note FROM schema_migrations').fetchall()

    @pinned(NOW)
    def test_a_new_database_is_at_the_version_with_a_row_per_step(self):
        path = self.dir / 'events.sqlite'
        machine_main.Store(path)
        version, rows = self.migrations(path)
        self.assertEqual(version, schema_version.SCHEMA_VERSION)
        self.assertEqual([(r[0], r[1], r[2]) for r in rows], [(n, schema_version.MIGRATIONS[n], NOW) for n in sorted(schema_version.MIGRATIONS)])
        self.assertEqual(rows[0][3], 'network_sent: not there')
        machine_main.Store(path)  # a second start adds nothing
        self.assertEqual(self.migrations(path), (version, rows))

    @pinned(NOW)
    def test_an_older_database_steps_up_once_and_its_empty_orphan_goes(self):
        path = self.old_database()
        machine_main.Store(path)
        version, rows = self.migrations(path)
        self.assertEqual((version, [r[3] for r in rows]), (schema_version.SCHEMA_VERSION, notes('network_sent: dropped, empty')))
        with closing(sqlite3.connect(path)) as db:
            self.assertIsNone(db.execute("SELECT 1 FROM sqlite_master WHERE name='network_sent'").fetchone())

    @pinned(NOW)
    def test_an_orphan_with_a_row_stays_as_it_is(self):
        path = self.old_database(('ask-1', NOW))
        machine_main.Store(path)
        self.assertEqual([r[3] for r in self.migrations(path)[1]], notes('network_sent: kept, 1 row(s)'))
        with closing(sqlite3.connect(path)) as db:
            self.assertEqual(db.execute('SELECT * FROM network_sent').fetchall(), [('ask-1', NOW)])

    def test_a_newer_database_keeps_its_number_and_rows(self):
        path = self.dir / 'newer.sqlite'
        with closing(sqlite3.connect(path)) as db, db:
            db.execute('CREATE TABLE schema_migrations(version INTEGER PRIMARY KEY,name TEXT NOT NULL,at TEXT NOT NULL,note TEXT)')
            db.execute("INSERT INTO schema_migrations VALUES(?, 'a later step', ?, NULL)", (schema_version.SCHEMA_VERSION + 1, NOW))
            db.execute(f'PRAGMA user_version={schema_version.SCHEMA_VERSION + 1}')
        machine_main.Store(path)
        version, rows = self.migrations(path)
        self.assertEqual((version, [r[0] for r in rows]), (schema_version.SCHEMA_VERSION + 1, [schema_version.SCHEMA_VERSION + 1]))

    def test_a_change_to_the_tables_raises_the_version(self):
        self.assertEqual(sorted(schema_version.MIGRATIONS), list(range(1, schema_version.SCHEMA_VERSION + 1)))
        self.assertEqual(schema_version.tables_digest(inventory.TABLES), schema_version.TABLES_DIGEST,
                         'the set of tables changed: raise SCHEMA_VERSION in machine/store/schema_version.py, add its line '
                         'to MIGRATIONS (a step in STEPS if data changes) and set TABLES_DIGEST to the new digest')
        self.assertNotEqual(schema_version.tables_digest([*inventory.TABLES, 'brand_new_things']), schema_version.TABLES_DIGEST)


if __name__ == '__main__':
    unittest.main()
