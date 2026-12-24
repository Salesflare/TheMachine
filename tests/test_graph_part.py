"""A Graph build of only the people a change concerns (machine/graph/part.py): what it makes again, that everyone else is as
an everyone build has them, and what it keeps for the next one."""
import json
import random
import sys
import unittest
from pathlib import Path
from unittest import mock

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / 'tests'))
import graph_equality as g  # noqa: E402
from machine.graph import core as graph, fill, lists, part, same_person  # noqa: E402
from test_graph_lists import Base, NOW  # noqa: E402

KEPT = ('graph_person', 'graph_find', 'graph_who_due', 'graph_about')


class Part(Base):
    def setUp(self):
        super().setUp()
        self.fill()
        g.build(self.store)  # over everyone: what the next ones start from

    def build(self, **how):
        with self.store.connect() as db:
            db.commit()
            db.isolation_level = None
            return graph.build(db, g.CONFIG, NOW, history=True, lock_last=False, tries=1, **how)

    def again(self):
        """How many people a build made again (None: everyone), after holding everything against builds over everyone."""
        want = self.from_messages()
        built = self.build()
        self.assertTrue(built['from_lists'])
        self.assertSame(want)
        self.assertEqual(self.build(lists='whole')['wrote'], {})  # what it keeps for the next build too
        return built['again']

    def someone(self, at=0):
        with self.store.connect() as db:
            return db.execute("SELECT id FROM graph_nodes WHERE kind='person' AND id LIKE 'email:%' ORDER BY strength DESC,id LIMIT 1 OFFSET ?", (at,)).fetchone()[0]

    def write(self, sql, *values):
        with self.store.connect() as db:
            db.execute(sql, values)


class Few(Part):
    def test_nothing_new_makes_nobody_again(self):
        g.build(self.store)
        self.assertLessEqual(self.again(), 20)  # the chats whose sender the Graph may know by now are read each time

    def test_people_on_a_project_are_no_change_by_themselves(self):
        with self.store.connect() as db:
            db.execute("INSERT INTO projects(name,created_at) VALUES('Harbor',?)", (NOW,))
            db.execute("INSERT INTO event_projects(event_id,project_id,source,created_at) SELECT DISTINCT event_id,(SELECT max(id) FROM projects),'review',? FROM graph_events LIMIT 12", (NOW,))
        self.again()
        with mock.patch.object(part.Part, '__init__', autospec=True, side_effect=part.Part.__init__) as tries:
            self.assertLessEqual(self.build()['again'], 20)
        self.assertEqual(tries.call_count, 1)

    def test_a_small_project_brings_those_it_may_make_one_person(self):
        when, count = self.rows.when(1, 5), "SELECT count(*) FROM graph_nodes WHERE name='Quilla Vexmore'"
        g.put(self.store, {}, [self.rows.mail(when, 'Quilla Vexmore <quilla@vex.example>', g.OWNER, thread='vex'), self.rows.mail(when, 'Bo Ames <bo@vex.example>', g.OWNER, thread='vex'),
                               self.rows.said('whatsapp.message', when, 'phone', chat_id='32470009911@s.whatsapp.net', chat_name='Quilla Vexmore', from_me=False)])
        self.again()
        with self.store.connect() as db:
            self.assertEqual(db.execute(count).fetchone()[0], 2)  # a work and a personal contact of one name, and nothing else in common
            db.execute("INSERT INTO projects(name,created_at) VALUES('Vex',?)", (NOW,))
        for whose in ('wa:32470009911', 'email:bo@vex.example'):  # the second: not on the message, only in its conversation
            self.write("INSERT INTO event_projects(event_id,project_id,source,created_at) SELECT event_id,(SELECT max(id) FROM projects),'review',? FROM graph_events WHERE node_id=?", NOW, whose)
            self.assertLessEqual(self.again(), 20)
        with self.store.connect() as db:
            self.assertEqual(db.execute(count).fetchone()[0], 1)

    def test_an_address_written_in_a_chat_brings_the_chats_it_fits(self):
        when = self.rows.when(1, 5)
        chat = lambda number, name, body: {**self.rows.said('whatsapp.message', when, 'phone', chat_id=f'3247000991{number}@s.whatsapp.net', chat_name=name, from_me=False), 'body': body}

        def people():
            with self.store.connect() as db:
                return set(json.loads(db.execute("SELECT info FROM graph_nodes WHERE id='email:quilla@vex.example'").fetchone()[0])['identifiers'])
        g.put(self.store, {}, [chat(1, 'Quilla Vexmore', 'Hello')])
        self.again()
        g.put(self.store, {}, [self.rows.mail(when, 'quilla@vex.example', g.OWNER)])  # fits that chat, and says nothing of it
        with mock.patch.object(part.Part, '_chats', autospec=True, side_effect=part.Part._chats) as asked:
            self.build()
        self.assertFalse([c for c in asked.call_args_list if c.args[1] == 'wa:32470009911'])
        self.again()
        g.put(self.store, {}, [chat(1, 'Quilla Vexmore', 'Mail me at quilla@vex.example')])
        self.assertLessEqual(self.again(), 20)
        self.assertEqual(people(), {'email:quilla@vex.example', 'wa:32470009911'})
        g.put(self.store, {}, [chat(2, 'Quilla', 'I am at quilla@vex.example too')])  # passed around in two chats: nobody's
        self.assertLessEqual(self.again(), 20)
        self.assertEqual(people(), {'email:quilla@vex.example'})

    def test_what_the_owner_says_of_someone(self):
        one, other = self.someone(), self.someone(3)
        people = self.build()['people']
        for what, sql, values in (
                ('a role', 'INSERT INTO person_roles(identifier,role,source,created_at) VALUES(?,?,?,?)', (one, 'accountant', 'owner', NOW)),
                ('a name', 'INSERT INTO graph_names(node_id,name,created_at) VALUES(?,?,?)', (one, 'Zuzu Quell', NOW)),
                ('another name', "UPDATE graph_names SET name='Zuzu Marsh'", ()),
                ('no name again', 'DELETE FROM graph_names', ()),
                ('where they work', "INSERT INTO person_orgs(identifier,org,source,said_at,created_at) VALUES(?,?,'owner',?,?)", (one, 'Blue Harbor', NOW, NOW)),
                ('an edit', 'INSERT INTO person_edits(identifier,fields,updated_at) VALUES(?,?,?)', (other, json.dumps({'side': 'personal'}), NOW)),
                ('a relation', "INSERT INTO graph_relations(a,b,relation,source,created_at) VALUES(?,?,'assistant of','owner',?)", (one, other, NOW)),
                ('no relation again', 'DELETE FROM graph_relations', ())):
            with self.subTest(what):
                self.write(sql, *values)
                self.assertLess(self.again(), people)

    def test_joined_by_hand_and_told_apart_again(self):
        a, b = sorted((self.someone(), self.someone(4)))
        for same in (True, False):
            with self.store.connect() as db:
                graph.merge(db, a, b, same, NOW, source='owner')
            self.again()

    def test_a_question_past_the_most_it_asks_comes_in_when_another_goes(self):
        with mock.patch.object(same_person, 'SAME_MOST', 2), mock.patch.object(part, 'SAME_MOST', 2):
            self.write('DELETE FROM graph_same')
            self.build(lists=False)
            for step in range(3):
                with self.subTest(step=step):
                    with self.store.connect() as db:
                        a, b = db.execute('SELECT a,b FROM graph_same ORDER BY score DESC,a,b LIMIT 1').fetchone()
                        graph.merge(db, a, b, False, NOW, source='owner')
                    self.again()

    def test_more_people_than_one_batch(self):
        with mock.patch.object(lists, 'chunks', lambda values, size=5000, cut=lists.chunks: cut(values, 3)):
            g.put(self.store, {}, [self.rows.row(self.rows.when(0, 3)) for _ in range(6)])
            self.assertIsNotNone(self.again())

    def test_past_one_in_so_many_it_is_everyone(self):
        with mock.patch.object(part, 'FEW', 1):
            g.put(self.store, {}, [self.rows.row(self.rows.when(0, 3)) for _ in range(30)])
            self.assertIsNone(self.again())

    def test_when_something_changed_of_everyone_it_sees_so_before_it_looks_around(self):
        with self.store.connect() as db:
            db.execute("INSERT INTO person_facts(identifier,field,value,rank,source,seen_at) SELECT id,'title','Harbor pilot',5,'slack',? FROM graph_nodes WHERE kind='person'", (NOW,))
        with mock.patch.object(part, 'FEW', 5), mock.patch.object(part.Part, 'reach', side_effect=AssertionError('looked around')):
            self.assertIsNone(self.again())


class AtRandom(Part):
    n = 200

    def small(self, rnd):
        """One to three things that happen on an ordinary day."""
        with self.store.connect() as db:
            people = [r[0] for r in db.execute("SELECT id FROM graph_nodes WHERE kind='person' ORDER BY id")]
        done, one = [], lambda: rnd.choice(people)
        for _ in range(rnd.randrange(1, 4)):
            what = rnd.choice(('mail', 'role', 'name', 'org', 'merge', 'by hand', 'company', 'profile', 'project', 'gone'))
            done.append(what)
            if what == 'mail':
                g.put(self.store, {}, [self.rows.row(self.rows.when(0, 3)) for _ in range(rnd.randrange(1, 4))])
            elif what == 'role':
                self.write('INSERT OR REPLACE INTO person_roles(identifier,role,source,created_at) VALUES(?,?,?,?)', one(), rnd.choice(('CEO', 'brother')), 'owner', NOW)
            elif what == 'name':
                self.write('INSERT OR REPLACE INTO graph_names(node_id,name,created_at) VALUES(?,?,?)', one(), rnd.choice((g.person(rnd.randrange(60))[0], 'Zuzu')), NOW)
            elif what == 'org':
                self.write("INSERT OR REPLACE INTO person_orgs(identifier,org,source,said_at,created_at) VALUES(?,?,'owner',?,?)", one(), rnd.choice(('Co3', 'Blue Harbor')), NOW, NOW)
            elif what == 'merge' and (pair := sorted({one(), one()}))[1:]:
                with self.store.connect() as db:
                    graph.merge(db, *pair, rnd.random() < 0.7, NOW, source='owner')
            elif what == 'by hand':
                n = rnd.randrange(100)
                self.write("INSERT OR REPLACE INTO manual_nodes(identifier,kind,name,created_at) VALUES(?,'person',?,?)", f'email:hand{n}@{rnd.choice(g.DOMAINS[:9])}', g.person(n)[0], NOW)
            elif what == 'company':
                self.write('INSERT OR REPLACE INTO org_edits(domain,fields,updated_at) VALUES(?,?,?)', rnd.choice(g.DOMAINS[:9]), json.dumps({'name': rnd.choice(('Blue Harbor', 'Co3'))}), NOW)
            elif what == 'profile':
                self.write("INSERT OR REPLACE INTO person_profiles(identifier,status,profile,fetched_at) VALUES(?,'found',?,?)", one(),
                           json.dumps({'linkedin_url': f'https://linkedin.com/in/p{rnd.randrange(4)}'}), NOW)
            elif what == 'project':
                self.write("INSERT INTO projects(name,created_at) SELECT 'Hand',? WHERE NOT EXISTS(SELECT 1 FROM projects WHERE name='Hand')", NOW)
                self.write("INSERT OR IGNORE INTO project_people(project_id,node_id,created_at) SELECT id,?,? FROM projects WHERE name='Hand'", one(), NOW)
            elif what == 'gone':
                self.write('DELETE FROM person_roles WHERE identifier=(SELECT identifier FROM person_roles LIMIT 1)')
        return ' '.join(done)

    def test_what_a_day_brings(self):
        few = 0
        for seed in range(2):
            rnd = random.Random(seed)
            for step in range(6):
                with self.subTest(seed=seed, step=step, what=self.small(rnd)):
                    few += self.again() is not None
        self.assertGreater(few, 6)


class Kept(Part):
    def test_a_build_that_stops_halfway_leaves_its_notes(self):
        one = self.someone()
        self.write('INSERT INTO person_roles(identifier,role,source,created_at) VALUES(?,?,?,?)', one, 'accountant', 'owner', NOW)
        with mock.patch.object(part, 'write', side_effect=graph.Outdated), self.assertRaises(graph.Outdated):
            self.build()
        self.assertIsNotNone(self.again())

    def test_what_changes_while_a_build_computes_is_for_the_next(self):
        one, real = self.someone(), part.of_build

        def meanwhile(*args):
            self.write("INSERT INTO person_facts(identifier,field,value,rank,source,seen_at) VALUES(?,'title','Harbor pilot',5,'slack',?)", one, NOW)
            return real(*args)
        with mock.patch.object(part, 'of_build', meanwhile):
            self.build()
        with self.store.connect() as db:
            self.assertIn(one, {r[0] for r in db.execute('SELECT id FROM graph_about')})
        self.assertIsNotNone(self.again())

    def test_a_mistake_of_its_own_is_everyone_from_the_lists_and_in_the_log(self):
        with mock.patch.object(part.Part, 'check_work', side_effect=KeyError('x')), self.assertLogs('personal-assistant', 'ERROR') as log:
            self.assertIsNone(self.again())
        self.assertIn('everyone made again error=KeyError', log.output[0])

    def test_someone_deleted_for_good_leaves_nothing_in_them(self):
        g.put(self.store, {}, [self.rows.mail(self.rows.when(1, 1), 'Quentin Vale <quentin.vale@gone.example>', g.OWNER)])
        self.again()
        with self.store.connect() as db:
            self.assertTrue(any('quentin' in t.lower() for t in self.rows_text(db)))
            graph.delete_person(db, 'email:quentin.vale@gone.example', g.CONFIG, NOW)
            for table in KEPT:  # in the same transaction
                self.assertEqual(db.execute('SELECT count(*) FROM ' + table).fetchone()[0], 0, table)
        self.fill()
        self.again()
        with self.store.connect() as db:
            self.assertFalse([t for t in self.rows_text(db) if 'quentin' in t.lower() or 'vale' in t.lower()])

    @staticmethod
    def rows_text(db):
        who = lists.Who(db)
        return [who.sealer.open(r[0]) if who.sealer else r[0] for r in db.execute('SELECT what FROM graph_person')]

    def test_nothing_in_them_is_in_the_clear(self):
        with self.store.connect() as db:
            self.assertTrue(db.sealer, 'this store is sealed')
            cursor = db.cursor()
            cursor.row_factory = None
            for table in KEPT:
                for row in cursor.execute('SELECT * FROM ' + table).fetchall():
                    self.assertFalse([v for v in row if isinstance(v, str) and ('@' in v or ' ' in v)], table)


class Pieces(Part):
    """Everyone's rows are written after the publish, a few at a time."""

    def setUp(self):
        pieces = mock.patch.object(part, 'PIECE', 7)
        pieces.start()
        self.addCleanup(pieces.stop)
        super().setUp()

    def everyone(self):
        with self.store.connect() as db:
            db.execute('UPDATE graph_person SET digest=0')
            lists.set_state(db, {k: v for k, v in lists.state(db).items() if k != part.KEPT})

    def test_they_are_all_there_after(self):
        self.everyone()
        self.assertIsNone(self.build()['again'])
        self.assertIsNotNone(self.again())

    def test_someone_deleted_for_good_meanwhile_does_not_come_back(self):
        self.everyone()
        one, real, calls = self.someone(), part.Stored.write, []

        def write(stored, *args):
            calls.append(1)
            return real(stored, *args)

        def pause(_):
            if len(calls) == 2:
                with self.store.connect() as db:
                    graph.delete_person(db, one, g.CONFIG, NOW)
        with mock.patch.object(part.Stored, 'write', write), mock.patch.object(part.time, 'sleep', pause):
            self.build()
        with self.store.connect() as db:
            for table in KEPT:
                self.assertEqual(db.execute('SELECT count(*) FROM ' + table).fetchone()[0], 0, table)
        self.fill()
        self.assertIsNone(self.again())

    def test_stopped_in_between_the_next_is_over_everyone(self):
        self.everyone()
        with mock.patch.object(part.time, 'sleep', side_effect=KeyboardInterrupt), self.assertRaises(KeyboardInterrupt):
            self.build()
        self.assertIsNone(self.again())


class Compare(Part):
    def compare(self):
        with self.store.connect() as db:
            db.commit()
            db.isolation_level = None
            made = []

            def build(how):
                done = graph.build(db, g.CONFIG, NOW, history=True, lock_last=False, tries=1, lists=how)
                made.append((how, done.get('again')))
                return done
            return fill.compare(db, build, build(False)['mark']), made

    def test_it_holds_the_few_and_then_everyone_against_the_messages(self):
        rnd = random.Random(3)
        for step in range(4):
            g.put(self.store, {}, [self.rows.row(self.rows.when(0, 3)) for _ in range(rnd.randrange(1, 4))])
            differs, made = self.compare()
            self.assertEqual(differs, {})
            self.assertEqual([how for how, _ in made], [False, 'compare', 'whole'])
            self.assertIsNotNone(made[1][1])

    def test_it_finds_someone_the_few_left_out(self):
        g.build(self.store)
        one = self.someone()
        real = part.Part._turn
        self.write('INSERT INTO person_roles(identifier,role,source,created_at) VALUES(?,?,?,?)', one, 'accountant', 'owner', NOW)
        with mock.patch.object(part.Part, '_turn', lambda self: real(self) - {one}):
            self.assertGreater(self.compare()[0].get('graph_person', 0), 0)
        self.assertEqual(self.compare()[0], {})  # and then it starts with everyone


if __name__ == '__main__':
    unittest.main()
