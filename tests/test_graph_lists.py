"""The Graph built from the lists of who is on each message (machine/graph/lists.py, fill.py, gather.py): the same rows as
reading every message, after every kind of change; filled a little at a time; and nothing of whom the owner deleted stays."""
import contextlib
import random
import sqlite3
import sys
import tempfile
import unittest
from pathlib import Path
from unittest import mock

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / 'tests'))
import chat_mirrors  # noqa: E402
import graph_equality as g  # noqa: E402
import timeutil  # noqa: E402
import work_removal  # noqa: E402
from machine.graph import apart, core as graph, fill, lists, setup  # noqa: E402

NOW = g.NOW.isoformat()


class Base(unittest.TestCase):
    kind, n = 'm', 150

    def setUp(self):
        temp = tempfile.TemporaryDirectory()
        self.addCleanup(temp.cleanup)
        self.folder = Path(temp.name)
        timeutil.pin(g.NOW)
        self.addCleanup(timeutil.pin, None)
        accounts = mock.patch.dict(g.CONFIG, {'accounts': [*g.CONFIG['accounts'], {'id': 'phone', 'service': 'whatsapp', 'email': 'WhatsApp'}]})
        accounts.start()
        self.addCleanup(accounts.stop)
        self.store, _ = g.make(self.folder / 'store', self.kind, self.n)
        self.rows = g.Rows(self.kind, seed=99)
        self.rows.n = 10 ** 6
        g.build(self.store)  # it finds the owner's own addresses, which decide what the lists hold

    def fill(self):
        while not fill.some(self.store.connect, g.CONFIG, NOW, 5):
            pass

    def from_messages(self):
        """What a build that reads every message makes of the store as it is now."""
        fresh = g.scratch(self.store, self.folder / 'scratch', emptied=False)
        self.assertFalse(g.build(fresh, lists=False)['from_lists'])
        return g.outputs(fresh)

    def assertSame(self, want):
        self.assertEqual(g.differences(g.outputs(self.store), want), [])

    def all_text(self):
        """Every text the lists hold, opened."""
        with self.store.connect() as db:
            who = lists.Who(db)
            return {who.sealer.open(r[0]) if who.sealer else r[0] for r in db.execute('SELECT who FROM graph_who WHERE who IS NOT NULL')}


class Changes(Base):
    def test_every_kind_of_change_gives_what_reading_every_message_gives(self):
        self.fill()
        rnd = random.Random(5)
        for step, (what, change, undo) in enumerate(rnd.sample(g.CASES, len(g.CASES))):
            with self.subTest(change=what):
                done = change(self.store, self.rows)
                if undo and step % 2:
                    undo(self.store, done)
                want = self.from_messages()
                g.build(self.store)  # from the lists, or from the messages when the change found an address of the owner's
                self.assertSame(want)
                self.fill()

    def test_permanent_ids_get_the_message_they_came_from(self):
        with mock.patch.dict(g.CONFIG, {'entity_ids': True}):
            self.fill()
            other = g.scratch(self.store, self.folder / 'other', emptied=False)
            self.assertTrue(g.build(self.store)['from_lists'])
            g.build(other, lists=False)
            found = []
            for store in (self.store, other):
                with store.connect() as db:
                    found.append(sorted(tuple(r) for r in db.execute('SELECT identifier,basis,event_id FROM entity_identifiers')))
        self.assertTrue(found[0])
        self.assertEqual(*found)


class Filling(Base):
    def test_a_build_reads_the_messages_until_every_piece_is_in(self):
        with mock.patch.object(fill, 'PIECE', 40):
            with self.store.connect() as db:
                self.assertTrue(fill.wanted(db))
                self.assertTrue(fill.step(db, g.CONFIG, NOW))
            with self.store.connect() as db:
                read = db.execute('SELECT count(*) FROM graph_message').fetchone()[0]
            self.assertTrue(0 < read <= 40)
            want = self.from_messages()
            self.assertFalse(g.build(self.store)['from_lists'])
            self.assertSame(want)
            self.fill()  # goes on where it was
            with self.store.connect() as db:
                self.assertFalse(fill.wanted(db))
            want = self.from_messages()
            self.assertTrue(g.build(self.store)['from_lists'])
            self.assertSame(want)

    def test_a_piece_that_fails_leaves_everything_to_read_again(self):
        with mock.patch.object(lists.Lists, 'apply', side_effect=RuntimeError), self.assertRaises(RuntimeError), self.store.connect() as db:
            fill.step(db, g.CONFIG, NOW)
        self.fill()
        want = self.from_messages()
        self.assertTrue(g.build(self.store)['from_lists'])
        self.assertSame(want)

    def test_the_child_fills_and_then_builds_from_the_lists(self):
        want = self.from_messages()
        self.assertIs(apart.fill(self.store, g.CONFIG, NOW, 60), True)
        built = apart.run(self.store, g.CONFIG, NOW, set(), {}, history=True, lock_last=True, check='2026-12-23')
        self.assertTrue(built['from_lists'])
        self.assertEqual(built['differs'], {})
        self.assertSame(want)
        built = apart.run(self.store, g.CONFIG, NOW, set(), {}, history=True, lock_last=True, check='2026-12-23')
        self.assertIsNone(built['differs'])  # once a day

    def test_a_mail_that_comes_in_while_the_lists_are_read_is_built_next_time(self):
        self.fill()
        real = fill.catch_up

        def catch_up(*args):
            ready = real(*args)
            g.put(self.store, {}, [self.rows.mail(self.rows.when(0, 1), 'New Person <new.person@late.example>', g.OWNER)])
            return ready
        with mock.patch.object(fill, 'catch_up', catch_up):
            built = g.build(self.store)
        with self.store.connect() as db:
            self.assertFalse(setup.unchanged(db, built['mark']))
        want = self.from_messages()
        self.assertTrue(g.build(self.store)['from_lists'])
        self.assertSame(want)
        self.assertIn('late.example', str(want))


class Checked(Base):
    def test_what_differs_is_put_right_counted_and_the_lists_are_made_again(self):
        self.fill()
        want = self.from_messages()
        g.build(self.store)
        with self.store.connect() as db:
            db.execute('UPDATE graph_days SET units=units*3 WHERE n=(SELECT n FROM graph_flags WHERE signals>0 ORDER BY signals DESC LIMIT 1)')
        with self.store.connect() as db:
            db.commit()
            db.isolation_level = None
            built = graph.build(db, g.CONFIG, NOW, history=True)
            self.assertTrue(built['from_lists'])
            differs = fill.check(db, lambda: graph.build(db, g.CONFIG, NOW, history=True, lists=False), built, '2026-12-23')
            self.assertGreater(differs['graph_nodes'], 0)
            self.assertTrue(all(isinstance(n, int) for n in differs.values()))
            self.assertTrue(fill.wanted(db))
        self.assertSame(want)
        self.fill()
        self.assertTrue(g.build(self.store)['from_lists'])
        self.assertSame(want)


class Gone(Base):
    def test_someone_deleted_for_good_leaves_no_text(self):
        self.fill()
        before = self.all_text()
        g._forget(self.store, self.rows)
        at_once = self.all_text()
        with self.store.connect() as db:
            check = graph.forgotten(db)
        self.assertFalse([t for t in at_once if not t.startswith('name:') and check(t)])
        self.fill()
        gone = before - self.all_text()
        with self.store.connect() as db:
            check = graph.forgotten(db)
        self.assertTrue([t for t in gone if check(t)])
        self.assertFalse([t for t in self.all_text() if not t.startswith('name:') and check(t)])
        want = self.from_messages()
        self.assertTrue(g.build(self.store)['from_lists'])
        self.assertSame(want)

    def test_leaving_a_work_fleet_empties_them(self):
        self.fill()
        with self.store.connect() as db:
            wa = db.execute("SELECT count(*) FROM events WHERE account_id='phone'").fetchone()[0]
        self.assertTrue(wa)
        config = {**g.CONFIG, 'accounts': [a for a in g.CONFIG['accounts'] if a['id'] != 'phone']}
        with mock.patch.dict(g.CONFIG, config):
            work_removal.purge({**config, 'database': str(self.store.path)}, ['phone'], self.store)
            self.assertEqual(self.all_text(), set())
            self.fill()
            want = self.from_messages()
            self.assertTrue(g.build(self.store)['from_lists'])
            self.assertSame(want)

    def test_a_backup_or_an_export_has_none_of_them(self):
        self.fill()
        with self.store.connect() as db:
            whos = [r[0] for r in db.execute('SELECT mark FROM graph_who')]
        copy = self.folder / 'copy.sqlite'
        chat_mirrors.scrubbed_copy(self.store.path, copy)
        with contextlib.closing(sqlite3.connect(copy)) as db:
            for table in (*lists.OF_MESSAGES, 'graph_who', 'graph_lists'):
                self.assertEqual(db.execute(f'SELECT count(*) FROM {table}').fetchone()[0], 0, table)
        self.assertTrue(whos and all(mark.to_bytes(8, 'big', signed=True) not in copy.read_bytes() for mark in whos))
        self.assertTrue(self.all_text())  # the Machine's own stay

    def test_under_another_message_key_they_are_made_again(self):
        self.fill()
        with self.store.connect() as db:
            lists.set_state(db, {**lists.state(db), 'key': 1})
            self.assertFalse(fill.ready(db, g.CONFIG, NOW))
        self.fill()
        want = self.from_messages()
        self.assertTrue(g.build(self.store)['from_lists'])
        self.assertSame(want)

    def test_no_name_or_address_is_in_them_in_the_clear(self):
        self.fill()
        with self.store.connect() as db:
            self.assertTrue(db.sealer, 'this store is sealed')
            cursor = db.cursor()
            cursor.row_factory = None  # as the file has it, not opened
            for table in (*lists.OF_MESSAGES, 'graph_who'):
                for row in cursor.execute(f'SELECT * FROM {table}').fetchall():
                    self.assertFalse([v for v in tuple(row) if isinstance(v, str) and ('@' in v or ' ' in v)], table)


if __name__ == '__main__':
    unittest.main()
