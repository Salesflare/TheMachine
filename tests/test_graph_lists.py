"""The Graph built from the lists of who is on each message (machine/graph/lists.py, fill.py, gather.py): the same rows as
reading every message, after every kind of change; filled a little at a time; and nothing of whom the owner deleted stays."""
import ast
import contextlib
import hashlib
import itertools
import json
import random
import re
import sqlite3
import sys
import tempfile
import unittest
from pathlib import Path
from unittest import mock

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / 'tests'))
from machine.export import chat_mirrors  # noqa: E402
import graph_equality as g  # noqa: E402
import timeutil  # noqa: E402
from machine import work_removal  # noqa: E402
from machine.apart import running  # noqa: E402
from machine.app import graph_actions  # noqa: E402
from machine.app.graph_actions import GraphActionsApp  # noqa: E402
from machine.graph import apart, core as graph, fill, follow, gather, held, lists, part, publish as graph_publish, setup  # noqa: E402
from machine.sources import phone_chats  # noqa: E402

NOW = g.NOW.isoformat()
DAY = '2026-12-23'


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
        built = apart.run(self.store, g.CONFIG, NOW, set(), {}, history=True, lock_last=True)
        self.assertTrue(built['from_lists'])
        self.assertEqual(apart.check(self.store, g.CONFIG, NOW, set(), {}, DAY, 'full'), {})
        self.assertSame(want)
        with self.store.connect() as db:
            self.assertFalse(fill.check_due(db, DAY)[0])  # once a day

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


    def test_a_mail_another_writer_lists_while_a_build_computes_is_not_lost(self):
        self.fill()
        g.build(self.store)
        with self.store.connect() as db:
            known = db.execute("SELECT id FROM graph_nodes WHERE kind='person' AND id LIKE 'email:%' ORDER BY strength DESC,id LIMIT 1").fetchone()[0][6:]
        real, came = graph_publish.compare, []

        def compare(*args):
            found = real(*args)
            if not came:
                came.append(1)
                g.put(self.store, {}, [self.rows.mail(self.rows.when(0, 1), f'Known <{known}>', g.OWNER)])
                self.fill()
            return found
        with mock.patch.object(graph_publish, 'compare', compare):
            g.build(self.store)
        want = self.from_messages()
        self.assertTrue(g.build(self.store)['from_lists'])
        self.assertSame(want)

    def test_a_list_that_can_not_be_written_or_read_never_fails_a_build(self):
        self.fill()
        full = sqlite3.OperationalError('database or disk is full')
        for kept, (where, name, error) in itertools.product((False, True), ((fill, 'due', full), (lists.Lists, 'apply', full), (gather.Gathered, 'contact', KeyError('x')))):
            with self.subTest(fails=name, kept=kept):
                with self.store.connect() as db:
                    db.commit()
                    (follow.follow if kept else follow.unfollow)(db)
                g.put(self.store, {}, [self.rows.mail(self.rows.when(0, 1), 'New Person <new.person@late.example>', g.OWNER)])
                want = self.from_messages()
                with mock.patch.object(where, name, side_effect=error), self.assertLogs('personal-assistant', 'ERROR') as log:
                    self.assertFalse(g.build(self.store)['from_lists'])
                self.assertNotIn('late.example', str(log.output))
                self.assertSame(want)
                want = self.from_messages()
                self.assertTrue(g.build(self.store)['from_lists'])  # nothing half done stayed
                self.assertSame(want)

    def test_a_childs_failure_with_the_lists_reaches_the_log(self):
        self.fill()
        with self.store.connect() as db:
            db.execute('DROP TABLE graph_talks')
            db.execute('CREATE TABLE graph_talks(other)')
        want = self.from_messages()
        with self.assertLogs('personal-assistant', 'ERROR') as log:
            built = apart.run(self.store, g.CONFIG, NOW, set(), {}, history=True, lock_last=True)
        self.assertRegex('\n'.join(log.output), 'graph build with the lists failed.*error=OperationalError')
        self.assertFalse(built['from_lists'])
        self.assertSame(want)

    def test_a_failure_that_is_not_the_lists_still_fails_the_build(self):
        self.fill()
        with mock.patch('machine.graph.relations.relation_links', side_effect=RuntimeError), self.assertRaises(RuntimeError):
            g.build(self.store)

    def test_other_settings_fill_them_again(self):
        self.fill()
        elsewhere = {'timezone': 'America/New_York'}, {'owner_emails': ['sam.other@acme.example'], 'accounts': [*g.CONFIG['accounts'], {'id': 'work2', 'email': 'sam.two@acme.com'}]}
        for change in elsewhere:
            with self.subTest(change=list(change)), mock.patch.dict(g.CONFIG, change):
                want = self.from_messages()
                self.assertFalse(g.build(self.store)['from_lists'])
                self.assertSame(want)
                with self.store.connect() as db:
                    self.assertTrue(fill.wanted(db))
                self.fill()
                want = self.from_messages()
                self.assertTrue(g.build(self.store)['from_lists'])
                self.assertSame(want)


class Merged(Base):
    """Who is one person, by both readers."""
    n = 40

    def label(self, db, source_id, project):
        db.execute("INSERT OR IGNORE INTO event_projects(event_id,project_id,source,created_at) SELECT id,?,'owner',? FROM events WHERE source_id=?", (project, NOW, source_id))

    def one_name(self):
        """A work contact and a personal chat of the same name; a project's mail in the contact's thread, where nobody counts any more."""
        name, at = 'Nora Field', self.rows.when(1, 2)
        spam = self.rows.mail(at, 'Someone Else <someone@other.example>', g.OWNER, labels=('SPAM',), thread='shared')
        mail = self.rows.mail(at, f'{name} <nora.field@fieldwork.example>', g.OWNER, thread='shared')
        chat = self.rows.said('whatsapp.message', at, 'phone', chat_id='32499000111@s.whatsapp.net', chat_name=name, from_me=False)
        for row in (spam, mail, chat):
            g.put(self.store, {}, [row])
        with self.store.connect() as db:
            db.execute('INSERT INTO projects(name,created_at) VALUES(?,?)', ('Garden', NOW))
            project = db.execute('SELECT max(id) FROM projects').fetchone()[0]
            self.label(db, spam['source_id'], project)
            self.label(db, chat['source_id'], project)

    def whole(self, how='compare'):
        """A build from the messages, and then the check of the lists against it."""
        with self.store.connect() as db:
            db.commit()
            db.isolation_level = None
            again = lambda lists: graph.build(db, g.CONFIG, NOW, history=True, lock_last=False, tries=1, lists=lists)
            again(how == 'full')
            both = lambda: held.both(db, g.CONFIG, NOW)
            return both() if how == 'compare' else fill.check(db, both, again, DAY)

    def test_a_project_message_where_nobody_counts_joins_nobody(self):
        self.one_name()
        self.fill()
        want = self.from_messages()
        self.assertEqual(sum('Nora Field' in row for row in want['graph_nodes']), 2)
        self.assertTrue(g.build(self.store)['from_lists'])
        self.assertSame(want)
        self.assertEqual(self.whole(), {})

    def test_the_whole_check_finds_a_merge_only_the_lists_make(self):
        self.one_name()
        self.fill()
        for how in ('compare', 'full'):
            with self.subTest(how=how), mock.patch.object(gather.Keys, 'on_projects', lambda *_: {1}):
                self.fill()
                self.assertGreater(self.whole(how).get('graph_nodes', 0), 0)

    def test_on_projects_at_random(self):
        for seed in range(4):
            rnd = random.Random(seed)
            with self.store.connect() as db:
                db.execute('DELETE FROM event_projects')
                for n in range(12):
                    db.execute('INSERT INTO projects(name,created_at) VALUES(?,?)', (f'Project {seed} {n}', NOW))
                ids = [r[0] for r in db.execute('SELECT id FROM projects ORDER BY id DESC LIMIT 12')]
                for (event,) in db.execute('SELECT id FROM events').fetchall():
                    if rnd.random() < 0.3:
                        db.execute("INSERT INTO event_projects(event_id,project_id,source,created_at) VALUES(?,?,'review',?)", (event, rnd.choice(ids), NOW))
            g.put(self.store, {}, [self.rows.mail(self.rows.when(0, 20), g.fmt(rnd.randrange(60)), g.OWNER, labels=(rnd.choice(('SPAM', 'TRASH', 'INBOX')),),
                                                  thread=f'm{rnd.randrange(20)}') for _ in range(40)])
            self.fill()
            want = self.from_messages()
            self.assertTrue(g.build(self.store)['from_lists'])
            self.assertSame(want)


class Checked(Base):
    def test_what_differs_is_put_right_counted_and_the_lists_are_made_again(self):
        self.fill()
        want = self.from_messages()
        g.build(self.store)
        with self.store.connect() as db:
            db.execute('UPDATE graph_days SET units=units*3 WHERE n=(SELECT n FROM graph_flags WHERE signals>0 ORDER BY signals DESC LIMIT 1)')
            follow.concern(db, [db.execute('SELECT n FROM graph_flags WHERE signals>0 ORDER BY signals DESC LIMIT 1').fetchone()[0]])  # a build reads only who changed
        with self.store.connect() as db:
            db.commit()
            db.isolation_level = None
            built = graph.build(db, g.CONFIG, NOW, history=True)
            self.assertTrue(built['from_lists'])
            differs = fill.check(db, lambda: held.both(db, g.CONFIG, NOW), lambda lists: graph.build(db, g.CONFIG, NOW, history=True, lists=lists), DAY)
            self.assertGreater(differs['graph_nodes'], 0)
            self.assertTrue(all(isinstance(n, int) for n in differs.values()))
            self.assertTrue(fill.wanted(db))
        self.assertSame(want)
        self.fill()
        self.assertTrue(g.build(self.store)['from_lists'])
        self.assertSame(want)

    def test_wrong_lists_are_emptied_in_steps_and_nobody_reads_them_meanwhile(self):
        self.fill()
        g.build(self.store)
        every = (*lists.OF_MESSAGES, 'graph_who')

        def left(db):
            return sum(db.execute(f'SELECT count(*) FROM {table}').fetchone()[0] for table in every)
        with mock.patch.object(fill, 'OUT', 200):
            with self.store.connect() as db:
                before = left(db)
                fill.empty_first(db)
                self.assertEqual((left(db), bool(fill.readable(db)), bool(fill.ready(db, g.CONFIG, NOW)), fill.wanted(db)), (before, False, False, True))
            self.assertGreater(before, 800)
            for _ in range(2):
                with self.store.connect() as db:
                    self.assertTrue(fill.step(db, g.CONFIG, NOW))
                    self.assertEqual(before - left(db), 200)
                    before = left(db)
            with contextlib.suppress(RuntimeError), self.store.connect() as db:  # the app stops in the middle of a step
                fill.step(db, g.CONFIG, NOW)
                raise RuntimeError
            g.put(self.store, {}, [self.rows.mail(self.rows.when(0, 1), g.fmt(1), g.OWNER)])
            want = self.from_messages()
            self.assertFalse(g.build(self.store)['from_lists'])
            self.assertSame(want)
            with self.store.connect() as db:
                self.assertEqual((left(db), bool(fill.readable(db)), fill.wanted(db)), (before, False, True))
            self.fill()
        self.assertTrue(g.build(self.store)['from_lists'])
        self.assertSame(want)

    def test_mail_that_comes_in_all_the_time_holds_no_check_up(self):
        """Before the snapshot, while the messages are read and while the lists are: both sides are of one moment."""
        self.fill()
        g.build(self.store)
        came, identities = [], gather.Gathered.identities

        def mail(real):
            def then(*args, **more):
                came.append(1)
                g.put(self.store, {}, [self.rows.mail(self.rows.when(0, 1), g.fmt(len(came)), g.OWNER)])
                fill.some(self.store.connect, g.CONFIG, NOW, 5)
                return real(*args, **more)
            return then
        for wrong in (False, True):
            with self.store.connect() as db:
                if wrong:
                    db.execute('UPDATE graph_days SET units=units*3 WHERE n=(SELECT n FROM graph_flags WHERE signals>0 ORDER BY signals DESC LIMIT 1)')
                db.commit()
                db.isolation_level = None
                before = [tuple(r) for r in db.execute('SELECT * FROM graph_nodes ORDER BY id')]
                with mock.patch.object(gather.Gathered, 'identities', mail(identities)), mock.patch.object(graph, '_signals', mail(graph._signals)):
                    differs = held.both(db, g.CONFIG, NOW)
                self.assertEqual(set(differs) & {'graph_nodes'}, {'graph_nodes'} if wrong else set())
                self.assertEqual([tuple(r) for r in db.execute('SELECT * FROM graph_nodes ORDER BY id')], before)
                self.assertFalse(db.in_transaction or setup.temp_tables(db))
            if not wrong:
                self.assertEqual(differs, {})
        self.assertEqual(len(came), 4)
        caught_up, more = fill.catch_up, [3]

        def then_one_more(*args):  # a mail right after the lists were brought up to date, more[0] times
            done = caught_up(*args)
            more[0] -= 1
            if more[0] >= 0:
                g.put(self.store, {}, [self.rows.mail(self.rows.when(0, 1), g.fmt(5), g.OWNER)])
            return done
        with self.store.connect() as db, mock.patch.object(fill, 'catch_up', then_one_more):
            db.commit()
            db.isolation_level = None
            self.assertIn('graph_nodes', held.both(db, g.CONFIG, NOW))
            more[0] = 10 ** 6
            self.assertIsNone(held.both(db, g.CONFIG, NOW))

    def test_it_stops_when_too_much_is_written_beside_it(self):
        self.fill()
        g.build(self.store)
        real = graph._signals

        def meanwhile(*args):
            with self.store.connect() as other:
                other.execute('CREATE TABLE much(b)')
                other.execute('INSERT INTO much VALUES(randomblob(3000000))')
            return real(*args)
        with self.store.connect() as db, mock.patch.object(graph, '_signals', meanwhile):
            db.commit()
            db.isolation_level = None
            with mock.patch.object(held, 'LOG_MOST', 2 ** 20):
                self.assertIsNone(held.both(db, g.CONFIG, NOW))
            self.assertFalse(db.in_transaction or setup.temp_tables(db))
        with self.store.connect() as db:
            db.commit()
            db.isolation_level = None
            self.assertEqual(held.both(db, g.CONFIG, NOW), {})

    def test_rows_an_earlier_build_left_wrong_are_found(self):
        self.fill()
        g.build(self.store)
        with self.store.connect() as db:
            db.execute('DELETE FROM graph_events WHERE (node_id,event_id)=(SELECT node_id,event_id FROM graph_events ORDER BY 1,2 LIMIT 1)')
            state = lists.state(db)
            lists.set_state(db, {**state, 'published': gather.published_mark(db)})
            db.commit()
            db.isolation_level = None
            self.assertEqual(held.both(db, g.CONFIG, NOW), {'graph_events': 1})

    def part(self, seconds=60):
        with self.store.connect() as db:
            db.commit()
            db.isolation_level = None
            return fill.check_part(db, g.CONFIG, NOW, DAY, seconds)

    def test_in_parts_it_goes_on_where_it_stopped_and_writes_nothing(self):
        self.fill()
        g.build(self.store)
        with mock.patch.object(fill, 'PIECE', 40), mock.patch.object(fill, 'PEOPLE', 20):
            self.assertEqual(self.part(0.01), {})
            with self.store.connect() as db:
                at = lists.state(db)['part']
                self.assertFalse(fill.check_due(db, DAY)[0])
            self.assertTrue(at['message'] and at['person'])
            with self.store.connect() as db:
                every = {table: [tuple(r) for r in db.execute(f'SELECT * FROM {table}')] for table in lists.OF_MESSAGES}
            self.assertEqual(self.part(), {})  # everyone and everything once
            with self.store.connect() as db:
                for table in set(lists.OF_MESSAGES) - {'graph_who_due'}:  # notes of whom a chat read again is about, no list
                    self.assertEqual([tuple(r) for r in db.execute(f'SELECT * FROM {table}')], every[table], table)

    def test_in_parts_it_finds_a_wrong_total_and_a_wrong_message(self):
        for table, wrong in (('graph_days', 'UPDATE graph_days SET units=units+1 WHERE n=(SELECT max(n) FROM graph_days)'),
                             ('graph_pairs', 'UPDATE graph_pairs SET steps=steps+1 WHERE a=(SELECT max(a) FROM graph_pairs)'),
                             ('graph_on', 'UPDATE graph_on SET units=units+1 WHERE event_id=(SELECT max(event_id) FROM graph_on)'),
                             ('graph_on', 'DELETE FROM graph_message WHERE event_id=(SELECT max(event_id) FROM graph_on)')):
            with self.subTest(wrong=wrong):
                self.fill()
                g.build(self.store)
                with self.store.connect() as db:
                    db.execute(wrong)
                self.assertIn(table, self.part())
                with self.store.connect() as db:
                    self.assertTrue(fill.wanted(db))


    def test_in_parts_it_ends_once_everything_is_read(self):
        self.fill()
        g.build(self.store)
        with self.store.connect() as db:
            events, people = ({r[0] for r in db.execute(sql)} for sql in ('SELECT id FROM events', 'SELECT n FROM graph_who'))
        middle = {'message': sorted(events)[len(events) // 2], 'person': sorted(people)[len(people) // 2]}
        for began in ({}, middle, {'message': max(events) + 9, 'person': max(people) + 9}):  # the last: whoever it stopped at is gone
            with self.subTest(began=began), mock.patch.object(fill, 'PIECE', 40), mock.patch.object(fill, 'PEOPLE', 20), \
                    mock.patch.object(fill.time, 'monotonic', return_value=0), mock.patch.object(fill.time, 'sleep') as rests:  # its minute never ends
                rests.side_effect = lambda _: self.assertLess(rests.call_count, 2 * (len(events) + len(people)), 'round and round')
                with self.store.connect() as db:
                    lists.set_state(db, {**lists.state(db), 'part': began})
                read, added, apply, added_up = set(), set(), fill.lists.Lists.apply, fill.lists.Lists.added_up
                with mock.patch.object(fill.lists.Lists, 'apply', lambda it, ids: (read.update(ids), apply(it, ids))[1]), \
                        mock.patch.object(fill.lists.Lists, 'added_up', lambda it, n: (added.add(n), added_up(it, n))[1]):
                    self.assertEqual(self.part(), {})
                self.assertLessEqual(events, read)
                self.assertEqual(people, added)

    def test_lists_that_contradict_themselves_never_fail_a_build(self):
        self.fill()
        with self.store.connect() as db:
            event = db.execute('SELECT max(event_id) FROM graph_on').fetchone()[0]
            db.execute('DELETE FROM graph_message WHERE event_id=?', (event,))
            db.execute('INSERT OR IGNORE INTO graph_touched VALUES(?)', (event,))
        want = self.from_messages()
        with self.assertLogs('personal-assistant', 'ERROR'):
            self.assertFalse(g.build(self.store)['from_lists'])
        self.assertSame(want)
        self.fill()
        self.assertTrue(g.build(self.store)['from_lists'])
        self.assertSame(want)


class Switch(Base):
    def setUp(self):
        super().setUp()
        self.path = self.folder / 'config.json'
        self.app = mock.Mock(store=self.store, config=g.CONFIG, config_path=self.path, spec=['store', 'config', 'config_path', 'graph_fill_room'])
        self.app.graph_fill_room = True
        self.app.fleet_addresses, self.app.fleet_circles = set, dict
        self.app._graph_build = lambda *args: GraphActionsApp._graph_build(self.app, *args)

    def set(self, value):
        self.path.write_text(json.dumps({**{k: v for k, v in g.CONFIG.items() if k in setup.IDENTITY}, **({} if value is None else {'graph_lists': value})}))

    def build(self):
        self.app.__dict__.pop('graph_checked_at', None)
        return GraphActionsApp.graph_build(self.app, apart=True)

    def works_on_a_todo(self, status):
        with self.store.connect() as db:
            db.execute("INSERT INTO review_runs(run_id,status,started_at,updated_at,preview) VALUES('now',?,?,?,1) ON CONFLICT DO UPDATE SET status=excluded.status", (status, NOW, NOW))

    def test_off_ignores_the_lists_and_on_again_goes_on_from_there(self):
        self.fill()
        for value, used in ((None, True), ('off', False), ('on', True), (False, False), ('typo', False), ('compare', False), ('changed', True), ('on', True)):
            with self.subTest(value=value):
                self.set(value)
                g.put(self.store, {}, [self.rows.mail(self.rows.when(0, 1), 'New Person <new.person@late.example>', g.OWNER)])
                want = self.from_messages()
                self.assertEqual(self.build()['from_lists'], used)
                self.assertSame(want)

    def test_only_changed_makes_only_some_people_again(self):
        self.fill()
        for value, some in (('on', False), ('on', False), ('changed', False), ('changed', True), ('on', False), ('changed', False), ('changed', True)):
            with self.subTest(value=value):
                self.set(value)
                g.put(self.store, {}, [self.rows.mail(self.rows.when(0, 1), 'New Person <new.person@late.example>', g.OWNER)])
                want = self.from_messages()
                self.assertEqual(self.build()['again'] is not None, some)
                self.assertSame(want)
                self.assertEqual(self.left()[0], ['graph_person'] if value == 'changed' else [])

    def left(self):
        """(which of a build of only some's tables have a row, what the schema has of them)."""
        names = [r for table in (*follow.TABLES, *(sql for sqls in follow.TRIGGERS.values() for sql in sqls)) for r in re.findall(r'IF NOT EXISTS (\w+)', table)]
        with self.store.connect() as db:
            there = [r[0] for r in db.execute('SELECT name FROM sqlite_master WHERE name IN (SELECT value FROM json_each(?))', (json.dumps(names),))]
            return [t for t in ('graph_person', 'graph_who_due', 'graph_about') if t in there and db.execute(f'SELECT 1 FROM {t}').fetchone()], there

    def test_without_the_setting_there_is_nothing_of_a_build_of_only_some(self):
        """The default, compare and off: no table, trigger or note, also after the setting was 'changed', and no state of it."""
        self.fill()
        for value in ('on', 'compare', 'off'):
            for before in (value, 'changed', 'changed-checked'):
                with self.subTest(value=value, before=before):
                    self.set(before)
                    self.build()
                    if before != value:
                        self.assertGreater(len(self.left()[1]), 60)
                    self.set(value)
                    with mock.patch.object(part, 'Part') as some, mock.patch.object(part, 'describe') as described, mock.patch.object(part, 'write') as wrote:
                        built = self.build()
                        g.put(self.store, {}, [self.rows.mail(self.rows.when(0, 1), 'New Person <new.person@late.example>', g.OWNER)])
                        with self.store.connect() as db:
                            db.execute("INSERT OR REPLACE INTO person_roles(identifier,role,source,created_at) VALUES(?,'accountant','owner',?)", (before + '@role.example', NOW))
                        self.fill()
                        self.build()
                        if value == 'compare':
                            GraphActionsApp.graph_check(self.app, NOW)
                    for new in (some, described, wrote):
                        new.assert_not_called()
                    self.assertEqual(self.left(), ([], []))
                    with self.store.connect() as db:
                        self.assertFalse(set(follow.STATE) & lists.state(db).keys())

    def test_changed_checked_looks_once_an_hour_and_never_beside_a_run(self):
        self.fill()
        self.set('changed-checked')
        with self.store.connect() as db:
            lists.set_state(db, {**lists.state(db), 'checked': g.NOW.date().isoformat()})
        self.build()
        with mock.patch.object(apart, 'check', return_value={}) as check, mock.patch.object(graph_actions.time, 'monotonic', return_value=10_000) as at:
            self.works_on_a_todo('running')
            GraphActionsApp.graph_check(self.app, NOW)
            check.assert_not_called()
            self.works_on_a_todo('ok')
            for moment, times in ((10_000, 1), (13_000, 1), (13_700, 2)):
                at.return_value = moment
                GraphActionsApp.graph_check(self.app, NOW)
                self.assertEqual(check.call_count, times)
            self.assertEqual(check.call_args.args[6], 'changed')
            self.set('changed')
            at.return_value = 99_000
            GraphActionsApp.graph_check(self.app, NOW)
            self.assertEqual(check.call_count, 2)

    def test_the_daily_part_check_holds_everyone_against_the_changed_builds(self):
        self.fill()
        self.set('changed')
        self.build()
        for how in ('part', 'full', 'changed'):
            self.assertEqual(apart.check(self.store, g.CONFIG, NOW, set(), {}, DAY, how), {}, how)
        with self.store.connect() as db:
            db.execute('UPDATE graph_person SET digest=0 WHERE n=(SELECT max(n) FROM graph_person)')
        self.assertEqual(apart.check(self.store, g.CONFIG, NOW, set(), {}, DAY, 'part'), {'graph_person': 1})
        self.build()  # over everyone
        self.assertEqual(apart.check(self.store, g.CONFIG, NOW, set(), {}, DAY, 'part'), {})

    def test_compare_says_what_differs_and_writes_none_of_it(self):
        self.fill()
        self.set('compare')
        with self.assertLogs('personal-assistant', 'INFO') as log:
            GraphActionsApp.graph_check(self.app, self.build() and NOW)
        self.assertIn('graph lists checked how=compare equal', '\n'.join(log.output))
        with self.store.connect() as db:
            db.execute('UPDATE graph_days SET units=units*3')
        want = g.outputs(self.store)
        with self.assertLogs('personal-assistant', 'ERROR') as log:
            GraphActionsApp.graph_check(self.app, self.build() and NOW)
        self.assertRegex(log.output[-1], r'how=compare .*graph_nodes=\d+')
        self.assertSame(want)

    def test_on_a_small_machine_neither_filling_nor_checking_runs_beside_a_run(self):
        self.set('on')
        self.works_on_a_todo('running')
        with mock.patch.object(graph_actions.openclaw_cli, 'SLOTS', 1), mock.patch.object(apart, '_child') as child:
            GraphActionsApp.graph_fill(self.app)
            GraphActionsApp.graph_check(self.app, NOW)
        child.assert_not_called()
        self.assertIsNone(apart.fill(self.store, g.CONFIG, NOW, 60, yields=True))  # one that starts just after: the child stops
        with self.store.connect() as db:
            self.assertTrue(fill.wanted(db))
        self.works_on_a_todo('ok')
        self.assertIs(apart.fill(self.store, g.CONFIG, NOW, 60, yields=True), True)

    def test_filling_gives_way_on_every_machine(self):
        self.set('on')
        with mock.patch.object(graph_actions.openclaw_cli, 'SLOTS', 3), mock.patch.object(apart, '_child', return_value={}) as child:
            GraphActionsApp.graph_fill(self.app)
            self.assertTrue(child.call_args.args[1]['yields'])
            child.reset_mock()
            self.works_on_a_todo('running')
            GraphActionsApp.graph_fill(self.app)
            child.assert_not_called()

    def test_the_check_is_of_the_builds_own_moment(self):
        """A meeting that begins between the two is no difference."""
        begins = g.NOW + g.dt.timedelta(seconds=1)
        g.put(self.store, {}, [self.rows.meeting(begins, [3])])
        self.fill()
        self.set('compare')
        built = self.build()
        timeutil.pin(g.NOW + g.dt.timedelta(seconds=5))
        with self.assertLogs('personal-assistant', 'INFO') as log:
            GraphActionsApp.graph_check(self.app, self.app.graph_mark[3])
        self.assertIn('how=compare equal', '\n'.join(log.output))

    def test_a_review_left_behind_when_reviews_were_turned_off_holds_nothing_up(self):
        ago = lambda minutes: (timeutil.clock() - g.dt.timedelta(minutes=minutes)).isoformat()
        on, off = {**g.CONFIG, 'review_worker': {'enabled': True}}, g.CONFIG
        for status, minutes, preview, config, runs in (('recovering', 90, 0, off, False), ('running', 90, 0, off, False), ('running', 5, 0, off, True),
                                                       ('running', 90, 1, off, True), ('recovering', 90, 0, on, True)):
            with self.subTest(status=status, minutes=minutes, preview=preview, on=config is on), self.store.connect() as db:
                db.execute('DELETE FROM review_runs')
                db.execute("INSERT INTO review_runs(run_id,status,started_at,updated_at,preview) VALUES('r',?,?,?,?)", (status, ago(minutes), ago(minutes), preview))
                self.assertEqual(running(db, config), runs)
        self.set('on')
        with self.store.connect() as db:
            db.execute("UPDATE review_runs SET status='recovering',preview=0")
        GraphActionsApp.graph_fill(self.app)  # the child doesn't give way to it either
        with self.store.connect() as db:
            self.assertFalse(fill.wanted(db))

    def test_compare_catches_up_lists_filled_before_there_was_any_message(self):
        with self.store.connect() as db:
            for table in ('events', 'graph_nodes', 'graph_identifiers', 'graph_links', 'graph_events', 'graph_history_events'):
                db.execute(f'DELETE FROM {table}')
        self.set('compare')
        with mock.patch.dict(g.CONFIG, {'accounts': []}):
            self.fill()
        g.put(self.store, {}, [self.rows.mail(self.rows.when(0, 1), 'New Person <new.person@late.example>', g.OWNER)])
        GraphActionsApp.graph_check(self.app, self.build() and NOW)
        with self.store.connect() as db:
            self.assertTrue(fill.wanted(db))
        self.fill()
        with self.assertLogs('personal-assistant', 'INFO') as log:
            GraphActionsApp.graph_check(self.app, self.build() and NOW)
        self.assertIn('how=compare equal', '\n'.join(log.output))

    def test_nothing_is_filled_without_room_on_the_disk(self):
        self.set('on')
        with mock.patch.object(graph_actions, 'free_disk', return_value=False), mock.patch.object(apart, '_child') as child:
            with self.assertLogs('personal-assistant', 'WARNING') as log:
                GraphActionsApp.graph_fill(self.app)
                GraphActionsApp.graph_fill(self.app)
        child.assert_not_called()
        self.assertEqual(len(log.output), 1)

    def test_compare_checks_at_most_once_an_hour(self):
        self.set('compare')
        self.fill()
        self.build()
        with mock.patch.object(apart, 'check', return_value=None) as check, mock.patch.object(graph_actions.time, 'monotonic', return_value=10_000) as at:
            for moment, answer, times in ((10_000, None, 1), (10_010, {}, 2), (13_500, {}, 2), (13_620, {}, 3)):  # one that could not be done: after the next build
                at.return_value, check.return_value = moment, answer
                GraphActionsApp.graph_check(self.app, NOW)
                self.assertEqual(check.call_count, times)

    def test_a_day_without_a_check_is_said_once(self):
        self.set('compare')
        self.fill()
        self.build()

        def rounds(hours, answer):
            for hour in hours:
                timeutil.pin(g.NOW + g.dt.timedelta(hours=hour))
                self.app.__dict__.pop('graph_checked_at', None)
                with mock.patch.object(graph_actions, 'local_tz', return_value=g.dt.timezone.utc), mock.patch.object(apart, 'check', return_value=answer):
                    GraphActionsApp.graph_check(self.app, NOW)
        with self.assertLogs('personal-assistant', 'INFO') as log:
            rounds((0,), {})  # done
            rounds((1, 12, 23, 24, 25, 47), None)
        self.assertEqual([line for line in log.output if 'WARNING' in line], ['WARNING:personal-assistant:graph lists not checked for a day how=compare missed=4'])
        with self.assertLogs('personal-assistant', 'INFO') as log:
            rounds((48,), {})
            rounds((60, 73), None)
        self.assertIn('missed=2', '\n'.join(log.output))

    def test_a_check_that_would_not_fit_goes_in_parts(self):
        self.set('on')
        self.fill()
        built = self.build()
        for memory, how in ((64 * 10 ** 9, 'full'), (10 ** 6, 'part'), (None, 'part')):
            with mock.patch.object(graph_actions.openclaw_cli, 'memory_bytes', return_value=memory), mock.patch.object(apart, '_child', return_value={}) as child:
                GraphActionsApp.graph_check(self.app, NOW)
            self.assertEqual(child.call_args.args[1]['how'], how)


READ = {2: '568f96cde49167d0'}  # lists.VERSION: what these messages are read as


class Reading(Base):
    """A new way to read a message reaches what was read before it only by lists.VERSION."""

    def unnamed(self):
        """Two people whose chats carry no name, only what the source calls them."""
        chats = [('32471000001@s.whatsapp.net', 'WhatsApp chat'), ('32471000002@s.whatsapp.net', '+32 471 00 00 02')]
        g.put(self.store, {}, [self.rows.said('whatsapp.message', g.NOW - g.dt.timedelta(days=d), 'phone', chat_id=chat, chat_name=name, from_me=bool(d % 2))
                               for chat, name in chats for d in (1, 2, 3)])

    def test_another_reading_makes_the_lists_again(self):
        self.unnamed()
        read = graph.their_name  # until version 2 what the source called a chat was a name
        before = lambda m, mine: m.get('chat_name') if str(m.get('chat_name')).startswith(('WhatsApp chat', '+')) else read(m, mine)
        with mock.patch.object(graph, 'their_name', before), mock.patch.object(lists, 'VERSION', lists.VERSION - 1):
            self.fill()
        with mock.patch.object(lists, 'VERSION', lists.VERSION - 1), self.store.connect() as db:  # nobody raised it: the lists keep the old names
            db.commit()
            db.isolation_level = None
            self.assertEqual(held.both(db, g.CONFIG, NOW), {'graph_nodes': 2})
        self.assertFalse(g.build(self.store)['from_lists'])
        self.fill()
        want = self.from_messages()
        self.assertTrue(g.build(self.store)['from_lists'])
        self.assertSame(want)

    def test_what_is_read_of_a_message_changes_only_with_the_version(self):
        self.unnamed()
        self.fill()
        with self.store.connect() as db:
            who = lists.Who(db)
            text = {n: who.sealer.open(t) if who.sealer else t for n, t in db.execute('SELECT n,who FROM graph_who WHERE who IS NOT NULL')}
            read = [[*r[:2], text[r[2]], *r[3:6], text.get(r[6])] for r in db.execute('SELECT event_id,seq,n,units,role||\'/\'||why,bits,name FROM graph_on ORDER BY 1,2')]
            read += [[*r[:3], text[r[3]], text[r[4]]] for r in db.execute('SELECT event_id,seq,what,key,value FROM graph_says ORDER BY 1,2')]
            read += [list(r) for r in db.execute('SELECT event_id,at,day,pair_day,bits,account,exact,copy IS NULL,chat IS NULL FROM graph_message ORDER BY 1')]
        self.assertEqual(READ, {lists.VERSION: hashlib.sha256(json.dumps(read).encode()).hexdigest()[:16]},
                         'what the Graph reads of a message changed: raise lists.VERSION (machine/graph/lists.py) so every Machine reads its messages again, '
                         'and put the new version and digest in READ. When only the made-up messages here changed, only the digest')


class Written(unittest.TestCase):
    def test_the_sql_is_fixed_text(self):
        """No SQL is put together from parts; bits are in it as numbers, which are the constants' own."""
        self.assertEqual(phone_chats.KIND, 'android.notification')
        for module in (fill, follow, gather, lists, part):
            tree = ast.parse(Path(module.__file__).read_text(encoding='utf-8'))
            for node in ast.walk(tree):
                if isinstance(node, (ast.JoinedStr, ast.BinOp)):
                    parts = node.values if isinstance(node, ast.JoinedStr) else (node.left, node.right)
                    self.assertFalse([p for p in parts if isinstance(p, ast.Constant) and re.match(r'(SELECT|INSERT|UPDATE|DELETE|CREATE)\b', str(p.value))], (module.__name__, node.lineno))
                elif isinstance(node, ast.Constant) and isinstance(node.value, str):
                    for bit in re.findall(r'bits&(\d+)', node.value):
                        self.assertIn(int(bit), {1 << i for i in range(22)}, (module.__name__, node.lineno))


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

    def test_a_group_mail_that_stays_has_nothing_of_who_was_deleted(self):
        address, name = 'quentin.vale@gone.example', 'Quentin Vale'
        mail = lambda days, sender, to: self.rows.mail(self.rows.when(days, 1), sender, to)
        self_, ann = g.OWNER, 'Ann Marsh <ann.marsh@stays.example>'
        g.put(self.store, {}, [mail(1, ann, f'{self_}, {name} <{address}>'), mail(2, self_, f'{ann}, {name} <{address}>'), mail(3, f'{name} <{address}>', self_)])
        self.fill()
        g.build(self.store)
        with self.store.connect() as db:
            mark = lists.Who(db).mark
            theirs = {mark(t) for t in (f'email:{address}', f'name:{name}', f'email:{address}'.upper(), f'name:{name}'.lower())}
            before = db.execute('SELECT count(*) FROM events').fetchone()[0]
            self.assertTrue(theirs & self.numbers(db))
            graph.delete_person(db, f'email:{address}', g.CONFIG, NOW)
            self.assertEqual(db.execute('SELECT count(*) FROM events').fetchone()[0], before - 1)  # the group's mails stay
        for when in ('at once', 'read again'):
            with self.subTest(when=when):
                with self.store.connect() as db:
                    self.assertFalse(theirs & self.numbers(db))
                self.assertFalse([t for t in self.all_text() if 'quentin' in t.lower() or 'vale' in t.lower()])
                self.fill()
        want = self.from_messages()
        self.assertTrue(g.build(self.store)['from_lists'])
        self.assertSame(want)
        with self.store.connect() as db:
            self.assertFalse(theirs & self.numbers(db))

    def test_a_deleted_chat_and_an_earlier_name_leave_nothing_whatever_the_switch(self):
        chat = lambda name: {**self.rows.said('whatsapp.message', self.rows.when(1, 2), 'phone', chat_id='32499000222@s.whatsapp.net', chat_name=name, from_me=False), 'source_id': 'w1'}
        g.put(self.store, {}, [chat('Zelda Marrow')])
        self.fill()
        g.put(self.store, {}, [chat('Zelda Quill')])
        self.fill()
        g.build(self.store)
        self.assertIn('name:Zelda Marrow', self.all_text())
        with self.store.connect() as db:
            mark = lists.Who(db).mark
            talk = db.execute("SELECT talk FROM graph_message WHERE event_id=(SELECT id FROM events WHERE source_id='w1')").fetchone()[0]
            theirs = {talk, *map(mark, ('wa:32499000222', 'name:Zelda Marrow', 'name:Zelda Quill'))}
            self.assertTrue(theirs & self.numbers(db))
            graph.delete_person(db, 'wa:32499000222', g.CONFIG, NOW)
            self.assertFalse(theirs & self.numbers(db))  # in the same transaction, and nothing else runs with the switch off
        self.assertFalse([t for t in self.all_text() if 'Zelda' in t])
        self.fill()
        self.assertFalse([t for t in self.all_text() if 'Zelda' in t])
        with self.store.connect() as db:
            self.assertFalse(theirs & self.numbers(db))

    @staticmethod
    def numbers(db):
        return {v for table in (*lists.OF_MESSAGES, 'graph_who', 'graph_kept') for row in db.execute(f'SELECT * FROM {table}') for v in tuple(row) if isinstance(v, int)}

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
