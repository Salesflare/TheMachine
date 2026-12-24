"""The ids of six JSON lists as rows (machine/store/list_refs.py): every write keeps the side tables equal to what the
lists hold, by trigger, whoever writes; the schema step fills them from an older database in chunks, and again gives
the same; a lookup by the side table finds every row the list scan found; a side table dropped is filled again; a
reader without one reads the lists as before. Temporary databases, made-up rows, no model call, no send."""
import json
import random
import sqlite3
import tempfile
import unittest
from contextlib import closing
from pathlib import Path

import deletion_reach
import machine.main as machine_main
from machine.export import inventory
from machine.owner_error import OwnerError
from machine.store import list_refs, review_last_look, schema_version

NOW = '2026-11-29T09:00:00+00:00'
# A list with every kind of JSON value. A side table keeps what a lookup by id matched in the list before: whole
# numbers (9.0 as 9), texts with their type ("5" is not 5), and true and false as 1 and 0; never null, 2.5, an object or a list
ODD = [1, True, False, 2.5, None, 'x', {'id': 3}, [4], '5', 5, 7, 7, 9.0]
ODD_IDS = {1, 0, 'x', '5', 5, 7, 9}
ODD_ITEMS = [{'id': 1}, {'id': True}, {'id': None}, {'id': 2.5}, {'id': 'x'}, {'no': 3}, 4, [5], {'id': 7}, {'id': 9.0}]  # analyses: an item's id
ODD_ITEM_IDS = {1, 'x', 7, 9}


def as_ref(v):
    """A list value as its side table keeps it, or None when it is no id."""
    if isinstance(v, bool):
        return int(v)
    if isinstance(v, float):
        return int(v) if v.is_integer() else None
    return v if isinstance(v, (int, str)) else None


def expected(db, mirror):
    """What the side table should hold, read from the lists in Python: (key..., id) with the id's type."""
    table, keys, column = list_refs.MIRRORS[mirror]
    out = set()
    for row in db.execute(f'SELECT {",".join(k for k, _ in keys)},{column} FROM "{table}"'):
        key, raw = tuple(row[:-1]), row[-1]
        try:
            value = json.loads(raw) if isinstance(raw, str) else None
        except ValueError:
            continue
        if None in key:
            continue
        values = value if isinstance(value, list) else list(value.values()) if isinstance(value, dict) else [value]
        for v in values:
            if column == 'items':
                v = v.get('id') if isinstance(v, dict) else None
            v = as_ref(v)
            if v is not None:
                out.add((*key, (type(v).__name__, v)))
    return out


def held(db, mirror):
    rows = db.execute(f'SELECT * FROM "{mirror}"').fetchall()
    return {(*r[:-1], (type(r[-1]).__name__, r[-1])) for r in rows}


def two_argument_json_valid(sql):
    """Each json_valid(...) in `sql` that passes a second argument at its own paren depth."""
    found, at = [], sql.find('json_valid(')
    while at >= 0:
        depth, i, start = 1, at + len('json_valid('), at
        while i < len(sql) and depth:
            depth += {'(': 1, ')': -1}.get(sql[i], 0)
            if sql[i] == ',' and depth == 1:
                found.append(sql[start:sql.find(')', i) + 1])
                break
            i += 1
        at = sql.find('json_valid(', at + 1)
    return found


def unmirror(db):
    """The database as before the side tables: none, and no trigger writing them."""
    for mirror in list_refs.MIRRORS:
        for op in ('insert', 'update', 'delete'):
            db.execute(f'DROP TRIGGER IF EXISTS {mirror}_{op}')
        db.execute(f'DROP TABLE IF EXISTS {mirror}')


class ListRefs(unittest.TestCase):
    def setUp(self):
        temp = tempfile.TemporaryDirectory()
        self.addCleanup(temp.cleanup)
        self.dir = Path(temp.name)
        self.path = self.dir / 'events.sqlite'
        self.store = machine_main.Store(self.path)

    def connect(self, path=None):
        db = sqlite3.connect(path or self.path, isolation_level=None)
        self.addCleanup(db.close)
        return db

    def put(self, db, table, key, value, dedupe=None):
        """A row of a list table with this list (text as given), the other columns made up."""
        lists = {'suggestions': "INSERT OR REPLACE INTO suggestions(id,dedupe_key,title,body,event_ids,account_ids,status,created_at) VALUES(?,?,'t','',?,?,'pending',?)",
                 'analyses': "INSERT OR REPLACE INTO analyses(id,started_at,items,status) VALUES(?,?,?,'complete')",
                 'card_uses': 'INSERT OR REPLACE INTO card_uses(decision_id,suggestion_id,event_ids,mail,created_at) VALUES(?,?,?,0,?)',
                 'board_backfill_asks': "INSERT OR REPLACE INTO board_backfill_asks(board_id,key,name,event_ids,fit,created_at) VALUES(?,?,'n',?,'asked',?)",
                 'graph_unnamed': "INSERT OR REPLACE INTO graph_unnamed(key,event_ids,people,titles,size,last_at) VALUES(?,?,'[]','[]',1,?)"}
        args = {'suggestions': lambda: (key, dedupe or f'k-{key}', value, value, NOW), 'analyses': lambda: (key, NOW, value),
                'card_uses': lambda: (key, 's', value, NOW), 'board_backfill_asks': lambda: (*key, value, NOW),
                'graph_unnamed': lambda: (key, value, NOW)}[table]()
        db.execute(lists[table], args)

    def test_the_registry_knows_each_side_table(self):
        self.assertEqual(set(inventory.LIST_ROWS), set(list_refs.MIRRORS))
        lists = {(l.table, l.column) for l in inventory.links() if l.json}
        self.assertEqual({(t, c) for t, c in inventory.LIST_ROWS.values()}, lists - set(inventory.SMALL_LISTS))
        self.assertLessEqual(set(inventory.SMALL_LISTS), lists)
        self.assertTrue(all(inventory.SMALL_LISTS.values()), 'each with its reason')
        self.assertLessEqual(set(list_refs.MIRRORS), set(inventory.TABLES))
        self.assertEqual(set(list_refs.FILL), set(list_refs.MIRRORS))
        self.assertEqual(set(list_refs.HOLDING), set(list_refs.MIRRORS))

    def test_no_sql_needs_sqlite_3_45_for_json_valid(self):
        """json_valid with a second argument (JSON5) needs SQLite 3.45 or newer, which older systems such as Debian 12
        lack: their start, or every to-do write, would fail. Neither the side tables' SQL nor any schema SQL uses it."""
        self.assertEqual(two_argument_json_valid('json_valid(x,2) json_valid(x) json_valid(json_extract(x,"$.a"))'), ['json_valid(x,2)'])
        def strings(value):
            if isinstance(value, str):
                yield value
            elif isinstance(value, dict):
                for item in value.values():
                    yield from strings(item)
            elif isinstance(value, (tuple, list)):
                for item in value:
                    yield from strings(item)
        sql = [s for name in ('CREATE', 'FILL', 'HOLDING') for s in strings(getattr(list_refs, name))]
        self.assertTrue(any('json_valid(' in s for s in sql))
        sql += [r[0] for r in self.connect().execute('SELECT sql FROM sqlite_master WHERE sql IS NOT NULL')]
        self.assertEqual([hit for s in sql for hit in two_argument_json_valid(s)], [])
        source = Path(list_refs.__file__).read_text(encoding='utf-8')
        self.assertIn('json_valid(', source)
        self.assertEqual(two_argument_json_valid(source), [])

    def test_every_write_keeps_the_rows_equal_to_the_lists(self):
        db = self.connect()
        odd, items = json.dumps(ODD), json.dumps(ODD_ITEMS)
        self.put(db, 'suggestions', 's1', odd)
        self.put(db, 'suggestions', 's2', '[2,3]')
        self.put(db, 'suggestions', 's3', 'not json')
        self.put(db, 'analyses', 'a1', items)
        self.put(db, 'card_uses', 'd1', odd)
        self.put(db, 'board_backfill_asks', (1, 'org:x'), odd)
        self.put(db, 'graph_unnamed', 9, odd)
        self.put(db, 'graph_unnamed', 10, '5')  # a scalar: json_each reads it as one value, as deletion_reach does
        for mirror in list_refs.MIRRORS:
            self.assertEqual(held(db, mirror), expected(db, mirror), mirror)
        self.assertEqual({r[0] for r in db.execute("SELECT ref FROM ref_suggestion_events WHERE suggestion_id='s1'")}, ODD_IDS)
        self.assertEqual({r[0] for r in db.execute("SELECT ref FROM ref_analysis_events WHERE analysis_id='a1'")}, ODD_ITEM_IDS)
        # JSON5 holds no ids: the one-argument json_valid, which SQLite before 3.45 also has, says it is not JSON
        for key, five in ((11, '[5,]'), (12, '[0x5]')):
            self.put(db, 'graph_unnamed', key, five)
            self.assertEqual(db.execute('SELECT ref FROM ref_graph_unnamed_events WHERE key=?', (key,)).fetchall(), [])
            db.execute('DELETE FROM graph_unnamed WHERE key=?', (key,))
        # an update of the list, of the key, a replace onto another key, and a delete
        db.execute("UPDATE suggestions SET event_ids='[8]' WHERE id='s1'")
        db.execute("UPDATE suggestions SET account_ids='[\"work\"]' WHERE id='s2'")
        db.execute("UPDATE suggestions SET id='s4' WHERE id='s2'")
        db.execute("UPDATE suggestions SET title='same list' WHERE id='s4'")
        db.execute("UPDATE OR REPLACE card_uses SET decision_id='d2', event_ids='[11]' WHERE decision_id='d1'")
        self.put(db, 'card_uses', 'd2', '[12]')  # INSERT OR REPLACE: no delete trigger, the old rows still go
        db.execute("UPDATE board_backfill_asks SET key='org:y' WHERE board_id=1")
        db.execute("UPDATE analyses SET items=json_set(items,'$[0].excluded','person_deleted')")
        db.execute('DELETE FROM graph_unnamed WHERE key=9')
        db.execute("DELETE FROM suggestions WHERE id='s3'")
        for mirror in list_refs.MIRRORS:
            self.assertEqual(held(db, mirror), expected(db, mirror), mirror)
        self.assertEqual(db.execute("SELECT suggestion_id,ref FROM ref_suggestion_accounts WHERE ref='work'").fetchall(), [('s4', 'work')])
        self.assertEqual(db.execute('SELECT * FROM ref_card_use_events').fetchall(), [('d2', 12)])

    def test_a_replace_on_another_unique_column_leaves_no_to_do_behind(self):
        """INSERT OR REPLACE onto a dedupe_key takes the other to-do out without a delete trigger: its side rows may stay,
        and no reader finds it by them."""
        db = self.connect()
        self.put(db, 'suggestions', 'old', '[5]', dedupe='same')
        self.put(db, 'suggestions', 'new', '[6]', dedupe='same')
        self.assertEqual(db.execute('SELECT id FROM suggestions').fetchall(), [('new',)])
        row = {'id': 5, 'metadata': '{}', 'account_id': 'a'}
        self.assertFalse(review_last_look.decided(db, row))
        self.assertTrue(review_last_look.decided(db, {**row, 'id': 6}))
        self.assertEqual(list_refs.holding(db, 'suggestions', 'event_ids', [5]), [])
        self.assertEqual(list_refs.keys(db, 'suggestions', 'event_ids', [5, 6]), {'new'})
        self.put(db, 'suggestions', 'old', '[7]')  # the key's next write clears what it left
        self.assertEqual(held(db, 'ref_suggestion_events'), expected(db, 'ref_suggestion_events'))

    def test_the_step_fills_an_older_database_in_chunks_and_again_gives_the_same(self):
        db = self.connect()
        rng = random.Random(4)
        for n in range(60):
            ids = [rng.choice([rng.randrange(1, 40), str(rng.randrange(1, 40)), True, None, 1.5, 3.0]) for _ in range(rng.randrange(0, 5))]
            self.put(db, 'suggestions', f's{n}', json.dumps(ids))
            self.put(db, 'analyses', f'a{n}', json.dumps([{'id': i} for i in ids]))
            self.put(db, 'card_uses', f'd{n}', json.dumps(ids))
            self.put(db, 'board_backfill_asks', (n % 3, f'k{n}'), json.dumps(ids))
            self.put(db, 'graph_unnamed', n, json.dumps(ids))
        db.execute("DELETE FROM suggestions WHERE id IN ('s3','s30')")  # rowids with gaps
        want = {m: expected(db, m) for m in list_refs.MIRRORS}
        # as a database from before the step: no side table, no trigger, at the version before it
        unmirror(db)
        db.execute('DELETE FROM schema_migrations WHERE version>=?', (list_refs.STEP,))
        db.execute(f'PRAGMA user_version={list_refs.STEP - 1}')
        old = list_refs.FILL_ROWS
        list_refs.FILL_ROWS = 7
        self.addCleanup(setattr, list_refs, 'FILL_ROWS', old)
        machine_main.Store(self.path)
        self.assertEqual({m: held(db, m) for m in list_refs.MIRRORS}, want)
        note = db.execute('SELECT note FROM schema_migrations WHERE version=?', (list_refs.STEP,)).fetchone()[0]
        self.assertIn(f"ref_suggestion_events {len(want['ref_suggestion_events'])}", note)
        self.assertEqual(db.execute('PRAGMA user_version').fetchone()[0], schema_version.SCHEMA_VERSION)
        db.execute('BEGIN')
        list_refs.fill(db)  # again: the same rows
        db.execute('COMMIT')
        self.assertEqual({m: held(db, m) for m in list_refs.MIRRORS}, want)
        # a trigger missing past the step (writes it did not see): the next start fills that table again
        db.execute('DROP TRIGGER ref_card_use_events_insert')
        self.put(db, 'card_uses', 'late', '[99]')
        machine_main.Store(self.path)
        self.assertIn(('late', ('int', 99)), held(db, 'ref_card_use_events'))
        self.assertEqual(held(db, 'ref_card_use_events'), expected(db, 'ref_card_use_events'))

    def test_a_side_table_dropped_comes_back_full_and_deletion_reaches_as_the_lists_say(self):
        db = self.connect()
        for n, ids in enumerate([[1, 2], [1], [2, 3], [True], ['1'], [1.0]]):
            self.put(db, 'card_uses', f'd{n}', json.dumps(ids))
        db.execute('DROP TABLE ref_card_use_events')  # its triggers stay on card_uses
        machine_main.Store(self.path)
        self.assertEqual(held(db, 'ref_card_use_events'), expected(db, 'ref_card_use_events'))
        # deletion reach with the side table, against the same database read list by list (no side tables, as before)
        plain = self.dir / 'plain.sqlite'
        other = self.connect(plain)
        db.backup(other)
        unmirror(other)
        for each in (db, other):
            deletion_reach.gone(each, 'message', [1])
        rows = 'SELECT decision_id,event_ids FROM card_uses ORDER BY decision_id'
        self.assertEqual(db.execute(rows).fetchall(), other.execute(rows).fetchall())
        # message 1 also as the text "1"; true and 1.0 are no message (deletion_reach.py)
        self.assertEqual(db.execute(rows).fetchall(), [('d0', '[2]'), ('d2', '[2, 3]'), ('d3', '[true]'), ('d5', '[1.0]')])

    def test_a_lookup_finds_every_row_the_list_scan_found(self):
        """holding() against the scan deletion_reach made before (json_each, ids only): every row it found, and more only
        where a list holds true, false or a whole number written with a fraction."""
        db = self.connect()
        rng = random.Random(9)
        values = [1, 2, 3, '1', '2', 'x', True, False, None, 2.5, 3.0, {'id': 1}]
        for n in range(80):
            self.put(db, 'card_uses', f'd{n}', json.dumps([rng.choice(values) for _ in range(rng.randrange(0, 4))]))
        self.put(db, 'card_uses', 'broken', '[1,')
        lists = dict(db.execute('SELECT rowid,event_ids FROM card_uses'))
        for _ in range(30):
            ids = deletion_reach._forms(rng.sample([0, 1, 2, 3, 'x', 'y'], rng.randrange(1, 3)))
            marks = ','.join('?' * len(ids))
            scan = {r[0] for r in db.execute("SELECT rowid FROM card_uses WHERE EXISTS (SELECT 1 FROM json_each(CASE WHEN json_valid(event_ids) "
                                             f"THEN event_ids ELSE '[]' END) WHERE type IN ('integer','text') AND value IN ({marks}))", ids)}
            found = {r[0] for r in list_refs.holding(db, 'card_uses', 'event_ids', ids)}
            self.assertLessEqual(scan, found, ids)
            for rowid in found - scan:
                self.assertTrue(any(isinstance(v, (bool, float)) and as_ref(v) in ids for v in json.loads(lists[rowid])), (ids, lists[rowid]))

    def test_without_a_side_table_a_reader_reads_the_list(self):
        with closing(sqlite3.connect(':memory:')) as db:
            db.execute('CREATE TABLE card_uses(decision_id TEXT PRIMARY KEY,event_ids TEXT)')
            self.assertIsNone(list_refs.holding(db, 'card_uses', 'event_ids', [1]))
            self.assertIsNone(list_refs.keys(db, 'card_uses', 'event_ids', [1]))
            db.execute("INSERT INTO card_uses VALUES('d','[1,2]')")
            deletion_reach.gone(db, 'message', [1])
            self.assertEqual(db.execute('SELECT event_ids FROM card_uses').fetchone()[0], '[2]')

    def message(self, account, source_id, **meta):
        self.store.commit_page(account, None, [{'account_id': account, 'source_id': source_id, 'kind': 'android.notification',
                                                'occurred_at': NOW, 'title': 'Hi', 'body': 'Hi', 'deleted': False, 'metadata': meta}], record_sync=False)
        with self.store.connect() as db:
            return db.execute('SELECT id FROM events WHERE account_id=? AND source_id=?', (account, source_id)).fetchone()[0]

    def test_merging_history_and_accounts_reads_the_lists_without_side_tables(self):
        """Store.coalesce_android_history's check and Store.merge_account's rewrites, with the side tables and without
        (an older database): the same outcome."""
        for unmirrored in (False, True):
            with self.subTest(unmirrored=unmirrored):
                self.setUp()
                first = self.message('phone', 'forwarded:a', notification_key_hash='k')
                twin_own = self.message('own', 'm1')
                twin_shared = self.message('shared', 'm1')
                db = self.connect()
                self.put(db, 'suggestions', 'on-phone', json.dumps([first]))
                self.put(db, 'suggestions', 'on-twin', json.dumps([twin_own, 'x']))  # the own copy goes, the shared one stays
                db.execute("UPDATE suggestions SET account_ids='[\"shared\",\"own\"]' WHERE id='on-twin'")
                if unmirrored:
                    unmirror(db)
                with self.assertRaises(OwnerError):
                    self.store.coalesce_android_history({'id': 'phone'})
                self.store.merge_account('shared', 'own')
                self.assertEqual(db.execute("SELECT event_ids,account_ids FROM suggestions WHERE id='on-twin'").fetchone(),
                                 (json.dumps([twin_shared, 'x']), '["own"]'))


if __name__ == '__main__':
    unittest.main()
