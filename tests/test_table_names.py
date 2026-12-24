"""A name in a statement (machine/table_names.py): only a table or column that database has, quoted whatever is in it,
and what goes over every table (removing accounts, merging one, forgetting copied history, OpenClaw's databases in an
export) also reaches one added later, whatever its name."""
import ast
import shutil
import sqlite3
import tempfile
import unittest
from contextlib import closing
from pathlib import Path

import machine.main as machine_main
from machine import table_names
from machine.export import home
from machine.store import events as event_store

ROOT = Path(__file__).resolve().parent.parent
ODD = 'new "notes" {marks} {}; DROP TABLE plain; --'  # quotes, spaces, SQL and the places' own marks
COLUMN = 'a "b", c=1 {table}'


def quote(name):
    return '"' + name.replace('"', '""') + '"'


class Names(unittest.TestCase):
    def setUp(self):
        self.db = sqlite3.connect(':memory:')
        self.addCleanup(self.db.close)
        self.db.execute('CREATE TABLE plain(id INTEGER)')
        self.db.execute('INSERT INTO plain VALUES(1)')
        self.db.execute(f'CREATE TABLE {quote(ODD)}(id INTEGER,{quote(COLUMN)} TEXT)')

    def test_a_name_with_quotes_spaces_and_sql_is_only_a_name(self):
        put = table_names.sql(self.db, 'INSERT INTO {table}({columns}) VALUES({marks})', ODD, ['id', COLUMN], 2)
        self.db.execute(put, (1, 'x'))
        self.db.execute(table_names.sql(self.db, 'UPDATE {table} SET {columns}=? WHERE {columns}=?', ODD, COLUMN), ('y', 'x'))
        self.assertEqual(self.db.execute(table_names.sql(self.db, 'SELECT * FROM {table}', ODD)).fetchall(), [(1, 'y')])
        self.db.execute('CREATE TABLE seen(name TEXT)')
        self.db.execute(table_names.sql(self.db, 'CREATE TRIGGER {new} AFTER DELETE ON {table} BEGIN INSERT INTO seen VALUES({value}); END', ODD, new='on ' + ODD))
        self.db.execute(table_names.sql(self.db, 'DELETE FROM {table}', ODD))
        self.assertEqual(self.db.execute('SELECT name FROM seen').fetchall(), [(ODD,)])
        self.assertEqual(self.db.execute('SELECT id FROM plain').fetchall(), [(1,)])

    def test_anything_the_database_does_not_have_is_refused(self):
        self.db.execute('CREATE VIEW seen AS SELECT 1 AS id')
        self.db.execute("ATTACH ':memory:' AS here")
        self.db.execute('CREATE TABLE here.other(id INTEGER)')
        for name in ('gone', 'Plain', '"plain"', 'plain; DROP TABLE plain', 'main.plain', 'seen', 'other', '', None, 1):
            with self.subTest(table=name), self.assertRaises(ValueError):
                table_names.sql(self.db, 'DELETE FROM {table}', name)
        for name in ('gone', 'ID', 'id=1 OR id', '"id"', '', None):
            with self.subTest(column=name), self.assertRaises(ValueError):
                table_names.sql(self.db, 'DELETE FROM {table} WHERE {columns}=?', 'plain', [name])
        self.assertEqual(table_names.sql(self.db, 'SELECT * FROM here.{table}', 'other', schema='here'), 'SELECT * FROM here."other"')
        with self.assertRaises(ValueError):  # one the other database has
            table_names.sql(self.db, 'SELECT * FROM here.{table}', 'plain', schema='here')

    def test_the_statement_itself_is_written_out(self):
        """What a caller gives as text is in the code as it runs: put together there, the names' check would mean nothing."""
        calls = 0
        for path in [*ROOT.glob('*.py'), *(ROOT / 'machine').rglob('*.py'), *(ROOT / 'sandbox').rglob('*.py')]:
            source = path.read_text(encoding='utf-8')
            if 'table_names.sql(' not in source:
                continue
            for node in ast.walk(ast.parse(source)):
                if isinstance(node, ast.Call) and ast.unparse(node.func) == 'table_names.sql':
                    calls += 1
                    counted = path.name == 'stamps.py' and ast.unparse(node.args[1]) == 'text'  # one of stamps.COUNTED, made when it loads
                    self.assertTrue(counted or isinstance(node.args[1], ast.Constant), f'{path.name}:{node.lineno}')
        self.assertGreater(calls, 10)


class EveryTable(unittest.TestCase):
    def setUp(self):
        self.dir = Path(tempfile.mkdtemp(prefix='table-names-'))
        self.addCleanup(shutil.rmtree, self.dir, True)

    def store(self, *accounts):
        store = machine_main.Store(self.dir / 'events.sqlite')
        for account in accounts:
            store.commit_page(account, {}, [{'account_id': account, 'source_id': 'gmail.message:1', 'kind': 'gmail.message', 'occurred_at': '2026-10-10T09:00:00+00:00',
                                             'title': 'A made-up subject', 'body': 'Made up', 'deleted': False, 'metadata': {}}])
        with store.connect() as db:
            ids = dict(db.execute('SELECT account_id,id FROM events').fetchall())
            db.execute(f'CREATE TABLE {quote(ODD)}(event_id INTEGER,account_id TEXT)')
            db.executemany(f'INSERT INTO {quote(ODD)} VALUES(?,?)', [(i, a) for a, i in ids.items()])
        return store, ids

    def test_merging_an_account_reaches_a_table_added_later(self):
        store, ids = self.store('shared', 'own')
        self.assertEqual(store.merge_account('shared', 'own'), 1)
        with store.connect() as db:
            self.assertEqual([tuple(r) for r in db.execute(f'SELECT * FROM {quote(ODD)}')], [(ids['shared'], 'own')])

    def test_forgetting_copied_history_reaches_a_table_added_later(self):
        store, ids = self.store('copied', 'stays')
        with store.connect() as db:
            event_store.forget_copied(db, (), ['copied'])
            self.assertEqual([tuple(r) for r in db.execute(f'SELECT * FROM {quote(ODD)}')], [(ids['stays'], 'stays')])

    def test_openclaw_sign_in_tables_stay_out_of_an_export_and_an_import_keeps_the_new_ones(self):
        table = 'auth_profile_ ' + ODD
        self.assertTrue(home.inventory.OPENCLAW_SECRET.search(table))
        for name, value in (('old', 'old'), ('new', 'new')):
            with closing(sqlite3.connect(self.dir / name)) as db, db:
                db.execute(f'CREATE TABLE {quote(table)}(secret TEXT)')
                db.execute(f'INSERT INTO {quote(table)} VALUES(?)', (value,))
                db.execute('CREATE TABLE chats(text TEXT)')
                db.execute('INSERT INTO chats VALUES(?)', (value,))

        def held(path):
            with closing(sqlite3.connect(path)) as db:
                return db.execute(f'SELECT * FROM {quote(table)}').fetchall(), db.execute('SELECT * FROM chats').fetchall()
        self.assertEqual(home.copy_db(self.dir / 'old', self.dir / 'copy', keys=False), [table])
        self.assertEqual(held(self.dir / 'copy'), ([], [('old',)]))
        home._keep_signins(self.dir / 'copy', self.dir / 'new')
        self.assertEqual(held(self.dir / 'copy'), ([('new',)], [('old',)]))


if __name__ == '__main__':
    unittest.main()
