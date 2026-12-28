"""A Graph build of only the people a change concerns (machine/graph/part.py): what it makes again, that everyone else is as
an everyone build has them, and what it keeps for the next one."""
import json
import random
import sqlite3
import sys
import unittest
from pathlib import Path
from unittest import mock

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / 'tests'))
import graph_equality as g  # noqa: E402
from machine.graph import core as graph, fill, follow, gather, held, lists, part, same_person  # noqa: E402
from test_graph_lists import Base, NOW, Undone  # noqa: E402

KEPT = ('graph_person', 'graph_find', 'graph_who_due', 'graph_about')


class Part(Base):
    def setUp(self):
        super().setUp()
        self.fill()
        self.follow()
        g.build(self.store)  # over everyone: what the next ones start from

    def follow(self):
        with self.store.connect() as db:
            db.commit()
            follow.follow(db)

    def build(self, **how):
        with self.store.connect() as db:
            db.commit()
            db.isolation_level = None
            return graph.build(db, g.CONFIG, NOW, history=True, lock_last=False, tries=1, **how)

    def held(self):
        with self.store.connect() as db:
            db.commit()
            db.isolation_level = None
            return held.both(db, g.CONFIG, NOW, some=True)

    def again(self):
        """How many people a build made again (None: everyone), after holding everything against builds over everyone."""
        want = self.from_messages()
        built = self.build()
        self.assertTrue(built['from_lists'])
        self.assertSame(want)
        self.assertEqual(self.held(), {})  # what it keeps for the next build too
        return built['again']

    def someone(self, at=0):
        with self.store.connect() as db:
            return db.execute("SELECT id FROM graph_nodes WHERE kind='person' AND id LIKE 'email:%' ORDER BY strength DESC,id LIMIT 1 OFFSET ?", (at,)).fetchone()[0]

    def query(self, sql):
        with self.store.connect() as db:
            return db.execute(sql).fetchone()[0]

    def write(self, sql, *values):
        with self.store.connect() as db:
            db.execute(sql, values)

    def texts(self):
        """Everything in the tables of a build of only some, opened."""
        out = []
        with self.store.connect() as db:
            who = lists.Who(db)
            cursor = db.cursor()
            cursor.row_factory = None
            for table in KEPT:
                for row in cursor.execute('SELECT * FROM ' + table).fetchall():
                    out += [str(who.sealer.open(v) if who.sealer and table == 'graph_person' and isinstance(v, (str, bytes)) else v) for v in row]
        return '\n'.join(out).lower()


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
            self.assertIsNone(self.build()['again'])
        self.again()


class AtRandom(Part):
    n = 200

    def small(self, rnd):
        """One to three things that happen on an ordinary day."""
        with self.store.connect() as db:
            people = [r[0] for r in db.execute("SELECT id FROM graph_nodes WHERE kind='person' ORDER BY id")]
        done, one = [], lambda: rnd.choice(people)
        for _ in range(rnd.randrange(1, 4)):
            what = rnd.choice(('mail', 'role', 'name', 'org', 'merge', 'by hand', 'company', 'profile', 'project', 'gone', 'pair', 'told apart', 'deleted meanwhile'))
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
            elif what == 'pair':  # two of one name on threads of their own, each with somebody else
                g.put(self.store, {}, [self.rows.mail(self.rows.when(0, 4), f'Jordan Vale <jordan@{d}.example>', g.OWNER, cc=one()[6:]) for d in ('north', 'south')])
            elif what == 'told apart':
                self.write('DELETE FROM graph_merges')
            elif what == 'deleted meanwhile':  # while everyone's rows are written
                self.write('UPDATE graph_person SET digest=0 WHERE n>=0')
                with self.store.connect() as db:
                    lists.set_state(db, {k: v for k, v in lists.state(db).items() if k != part.KEPT})
                with mock.patch.object(part, 'PIECE', 7), mock.patch.object(part.time, 'sleep', lambda _: rnd.random() < 0.1 and self.write(
                        'UPDATE events SET deleted=1 WHERE id=(SELECT max(id) FROM events WHERE deleted=0)')):
                    self.build()
        return ' '.join(done)

    def test_what_a_day_brings(self):
        few = 0
        for seed in range(2):
            rnd = random.Random(seed)
            for step in range(6):
                with self.subTest(seed=seed, step=step, what=self.small(rnd)):
                    few += self.again() is not None
        self.assertGreater(few, 6)


class AtRandomInTurnsUndone(Undone, AtRandom):
    pass


class AtRandomCareful(AtRandom):
    """The same with careful_names on, and what that looks at: facts, conversations of two, headlines, how common a name is."""
    n = 400

    def setUp(self):
        for on in (mock.patch.dict(g.CONFIG, {'careful_names': True}), mock.patch.object(part, 'FEW', 10 ** 6)):  # so many always may: few are here at all
            on.start()
            self.addCleanup(on.stop)
        super().setUp()

    def small(self, rnd):
        done, at = [], lambda: self.rows.when(0, 4)
        for what in rnd.sample(('fact', 'both write', 'linkedin', 'crowd', 'spelling', 'spelling'), 2):
            done.append(what)
            with self.store.connect() as db:
                r = rnd.choice(db.execute("SELECT id,name FROM graph_nodes WHERE kind='person' AND id LIKE 'email:%' AND name LIKE '% %' ORDER BY id").fetchall())
            who, name = r['id'], r['name']
            if what == 'fact':
                field, value = rnd.choice((('birthday', '1980-01-02'), ('birthday', '1981-03-04'), ('location', 'Ghent, Belgium'), ('location', 'Lyon, France'), ('phone', '+1 555 010 0199'), ('phone', '15550100199'),
                                           ('linkedin_url', 'https://linkedin.com/in/one'), ('linkedin_url', 'https://linkedin.com/in/two')))
                self.write("INSERT OR REPLACE INTO person_facts(identifier,field,value,rank,source,seen_at) VALUES(?,?,?,1,'google',?)", who, field, value, NOW)
            elif what == 'both write':
                n, two = rnd.randrange(1000), f'other{rnd.randrange(5)}@{rnd.choice(("north", "south"))}.example'
                g.put(self.store, {}, [self.rows.mail(at(), f'{name} <{one}>', g.OWNER, cc=f'{name} <{other}>', thread=f'both{n}') for one, other in
                                       ((who[6:], two), (two, who[6:]))[:rnd.randrange(1, 3)]])
            elif what == 'linkedin':
                n = rnd.randrange(1000)
                g.put(self.store, {}, [{**self.rows.mail(at(), '', ''), 'account_id': 'linkedin', 'kind': 'linkedin.message', 'metadata': {
                    'conversation_id': f'c{n}', 'from_me': False, 'from': name, 'chat_name': name, 'name': name, 'headline': rnd.choice(('CEO at Co3', 'Engineer at Blue Harbor'))}}])
            elif what == 'spelling':  # one name in other letters or another order, at one company or not
                one = rnd.choice((('Minjun Kim', '김민준', 'Kim Min-jun'), ('Ivan Petrov', 'Иван Петров', 'Петров Иван'), (name, ' '.join(name.split()[::-1]))))
                n, chat = rnd.randrange(3), rnd.random() < 0.5
                g.put(self.store, {}, [{**self.rows.mail(at(), '', ''), 'account_id': 'linkedin', 'kind': 'linkedin.message', 'metadata': {
                    'conversation_id': f's{n}', 'from_me': False, 'from': (said := rnd.choice(one)), 'chat_name': said, 'name': said, 'headline': rnd.choice(('CEO at Co3', 'Engineer at North'))}}
                    if chat else self.rows.mail(at(), f'{rnd.choice(one)} <spelled{n}@{rnd.choice(("co3", "north"))}.example>', g.OWNER)])
                if rnd.random() < 0.2:  # the last of them goes, and with them that script
                    self.write("UPDATE events SET deleted=1 WHERE metadata LIKE '%spelled%' OR metadata LIKE '%\"s_\"%'")
            else:  # more of that first name, and of that last name
                first, last = name.split()[0], name.split()[-1]
                g.put(self.store, {}, [self.rows.mail(at(), f'{x} <c{rnd.randrange(10**6)}@crowd{k}.example>', g.OWNER)
                                       for k in range(4) for x in (f'{first} Q{"abcdefgh"[k]}zz', f'W{"abcdefgh"[k]}zz {last}')])
        return ' '.join(done) + ' ' + super().small(rnd)

    def test_what_a_day_brings(self):
        few = 0
        for seed in range(3):
            rnd = random.Random(seed)
            for step in range(6):
                with self.subTest(seed=seed, step=step, what=self.small(rnd)):
                    few += self.again() is not None
        self.assertGreater(few, 4)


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
            self.assertIn(follow.group(one), {r[0] for r in db.execute('SELECT mark FROM graph_about')})
        self.assertIsNotNone(self.again())

    def test_the_last_message_of_someone_deleted_while_a_build_computes(self):
        g.put(self.store, {}, [self.rows.mail(self.rows.when(0, 3), 'Quilla Vex <quilla@once.example>', g.OWNER)])
        real = part.of_build

        def meanwhile(*args):
            out = real(*args)
            self.write('UPDATE events SET deleted=1 WHERE id=(SELECT max(id) FROM events)')
            return out
        with mock.patch.object(part, 'of_build', meanwhile), self.assertRaises(graph.Outdated):  # nothing of it is published
            self.build()
        self.assertNotIn('quilla', self.texts())
        self.again()

    def test_messages_read_by_a_release_without_these_notes_send_the_next_build_over_everyone(self):
        def state(change):
            with self.store.connect() as db:
                lists.set_state(db, change(lists.state(db)))
        g.put(self.store, {}, [self.rows.mail(self.rows.when(0, 3), 'Quilla Vex <quilla@once.example>', g.OWNER)])
        with self.store.connect() as db:
            before = lists.state(db)['counted']
        self.assertTrue(fill.catch_up(self.store.connect, g.CONFIG, NOW))
        state(lambda now: {**now, 'counted': before})  # as that release leaves it: read, and neither counted nor noted
        self.write('DELETE FROM graph_who_due')
        self.assertIsNone(self.again())
        with self.store.connect() as db:
            self.assertEqual(tuple(lists.state(db)['counted'][:2]), lists.counted(db))
            self.assertEqual(db.execute('SELECT signals FROM graph_state').fetchone()[0], lists.counted(db)[0])
        self.assertIsNotNone(self.again())

    def test_the_count_is_of_the_snapshot(self):
        real = gather.Gathered.evidence

        def meanwhile(gathered, db, config):  # another writer reads a message into the lists between the catch-up and the snapshot
            if not came:
                came.append(1)
                g.put(self.store, {}, [self.rows.mail(self.rows.when(0, 3), 'Quilla Vex <quilla@once.example>', g.OWNER)])
                self.assertTrue(fill.catch_up(self.store.connect, g.CONFIG, NOW))
            return real(gathered, db, config)
        came = []
        with mock.patch.object(gather.Gathered, 'evidence', meanwhile):
            self.build()
        with self.store.connect() as db:
            self.assertEqual(db.execute('SELECT signals FROM graph_state').fetchone()[0], lists.counted(db)[0])
        self.assertIsNotNone(self.again())

    def test_a_mistake_of_its_own_is_everyone_from_the_lists_and_in_the_log(self):
        with mock.patch.object(part.Part, 'check_work', side_effect=KeyError('x')), self.assertLogs('personal-assistant', 'ERROR') as log:
            self.assertIsNone(self.again())
        self.assertIn('everyone made again error=KeyError', '\n'.join(log.output))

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

    def test_the_last_message_of_someone_deleted_meanwhile_leaves_nothing_of_them(self):
        g.put(self.store, {}, [self.rows.mail(self.rows.when(0, 3), 'Quilla Vex <quilla@once.example>', g.OWNER)])
        for how in ('DELETE FROM events WHERE id=(SELECT max(id) FROM events)', 'UPDATE events SET deleted=1 WHERE id=(SELECT max(id) FROM events)'):
            for at in (1, 4):
                with self.subTest(how=how, at=at):
                    self.everyone()
                    pauses = []

                    def pause(_):
                        pauses.append(1)
                        if len(pauses) == at:
                            self.write(how)
                    with mock.patch.object(part.time, 'sleep', pause):
                        self.build()
                    self.assertGreater(len(pauses), at)
                    self.assertNotIn('quilla', self.texts())
                    self.assertIsNone(self.again())
                    self.assertIsNotNone(self.again())
                    g.put(self.store, {}, [self.rows.mail(self.rows.when(0, 3), 'Quilla Vex <quilla@once.example>', g.OWNER)])

    def test_messages_that_only_come_in_meanwhile_are_not_gone_over(self):
        self.everyone()
        come = lambda _: g.put(self.store, {}, [self.rows.row(self.rows.when(0, 3))])
        with mock.patch.object(follow, 'emptied_since', side_effect=AssertionError), mock.patch.object(part.time, 'sleep', come):
            self.build()
        self.assertIsNotNone(self.again())

    def test_stopped_in_between_the_next_is_over_everyone(self):
        self.everyone()
        with mock.patch.object(part.time, 'sleep', side_effect=KeyboardInterrupt), self.assertRaises(KeyboardInterrupt):
            self.build()
        self.assertIsNone(self.again())


class Checked(Part):
    def check(self):
        with self.store.connect() as db:
            db.commit()
            db.isolation_level = None
            made = []

            def build(how):
                made.append(how)
                return graph.build(db, g.CONFIG, NOW, history=True, lock_last=False, tries=1, lists=how)
            build(True)
            made.clear()
            return fill.check_changed(db, lambda: held.both(db, g.CONFIG, NOW, some=True), build), made

    def test_equal_writes_nothing(self):
        g.put(self.store, {}, [self.rows.row(self.rows.when(0, 3)) for _ in range(2)])
        self.assertEqual(self.check(), ({}, []))
        before = g.outputs(self.store)
        self.assertEqual(self.check(), ({}, []))
        self.assertSame(before)

    def test_someone_left_out_is_found_and_put_right(self):
        g.build(self.store)
        one, real = self.someone(), part.Part._turn
        self.write('INSERT INTO person_roles(identifier,role,source,created_at) VALUES(?,?,?,?)', one, 'accountant', 'owner', NOW)
        want = self.from_messages()
        with mock.patch.object(part.Part, '_turn', lambda self: real(self) - {one}):
            differs, made = self.check()
        self.assertGreater(differs.get('graph_nodes', 0), 0)
        self.assertEqual(made, [True, True])
        self.assertSame(want)
        self.assertEqual(self.check()[0], {})


class Plans(Part):
    def test_a_deletion_looks_up_only_those_it_concerns(self):
        """Its triggers run under the write lock, once per message: no table is read through."""
        with self.store.connect() as db:
            for sql in follow.TABLES:
                if 'WITH lost(n)' in sql:
                    update = sql[sql.index('UPDATE graph_person'):sql.rindex('; END')].replace('old.id', '1')
                    plan = [r[3] for r in db.execute('EXPLAIN QUERY PLAN ' + update)]
                    self.assertEqual([p for p in plan if p.startswith('SCAN') and p.split()[1] not in ('p', 'l', 't', 'theirs', 'graph_touched')], [])

    def scans(self, db, sql):
        """What a statement and the triggers it sets off read through."""
        return {r[3] for r in db.execute('EXPLAIN QUERY PLAN ' + sql) if (r[3] or '').startswith('SCAN')}

    @unittest.skipUnless(hasattr(sqlite3, 'SQLITE_DBCONFIG_TRIGGER_EQP'), 'Python 3.12 shows the plans of triggers')
    def test_no_write_reads_a_table_through(self):
        """Each trigger, and the statements of a merge, a person picked for a to-do and a message read into the lists: all of
        them hold the write lock."""
        one, other = self.someone(3), self.someone(5)
        with self.store.connect() as db:
            db.commit()
            db.setconfig(sqlite3.SQLITE_DBCONFIG_TRIGGER_EQP, True)
            found = {}
            for table in sorted({r[0] for r in db.execute("SELECT tbl_name FROM sqlite_master WHERE type='trigger' AND name GLOB 'graph_*' AND tbl_name!='graph_noted'")}):
                columns = [r[1] for r in db.execute(f'PRAGMA table_info({table})')]
                for sql in (f'INSERT INTO {table} DEFAULT VALUES', f"UPDATE {table} SET {','.join(f'{c}={c}' for c in columns)} WHERE {columns[0]}=1", f'DELETE FROM {table} WHERE {columns[0]}=1'):
                    found[sql] = self.scans(db, sql) - {s for s in self.scans(db, f'SELECT 1 FROM {table} WHERE {columns[0]}=1')}
            g.put(self.store, {}, [self.rows.mail(self.rows.when(0, 3), 'Quilla Vex <quilla@once.example>', g.OWNER)])
            ran = []
            db.set_trace_callback(ran.append)
            graph.merge(db, one, other, True, NOW, source='owner')
            graph.link_people(db, db.execute('SELECT max(event_id) FROM graph_events WHERE node_id!=?', (one,)).fetchone()[0], [one], NOW)
            db.commit()
            fill.step(db, g.CONFIG, NOW)
            follow.emptied_since(db)
            db.set_trace_callback(None)
            for sql in ran:
                if sql.startswith(('INSERT', 'UPDATE', 'DELETE')):
                    found[sql] = self.scans(db, sql)
        # few rows: the messages changed since the last build (500 at most looked at), and what a trigger's own steps found
        small = {'graph_touched', 'lost', 'theirs', 'l', 't', 'p', 'j', 'went', '(subquery-1)', 'json_each'}
        self.assertEqual({sql: left for sql, scans in found.items() if (left := {s for s in scans if s.split()[1].lower() not in small})}, {})


class Many(Part):
    n = 700

    def rows_of(self, sql):
        with self.store.connect() as db:
            return db.execute(sql).fetchone()[0]

    def test_an_account_removed_empties_every_row_and_the_next_build_fills_them(self):
        for sql in ('UPDATE events SET deleted=1 WHERE id IN (SELECT id FROM events WHERE deleted=0 ORDER BY id LIMIT 520)', 'DELETE FROM events WHERE id IN (SELECT id FROM events WHERE deleted=1 LIMIT 100)'):
            self.write(sql)
        self.assertEqual(self.rows_of('SELECT count(*) FROM graph_person WHERE n>=0'), 0)
        self.assertEqual(self.rows_of('SELECT count(*) FROM graph_find'), 0)
        self.assertIsNone(self.again())
        self.assertGreater(self.rows_of('SELECT count(*) FROM graph_person'), 5)
        self.assertEqual(self.rows_of('SELECT count(*) FROM graph_person WHERE n<0'), 0)
        self.assertIsNotNone(self.again())

    def test_every_row_that_goes_while_a_build_writes_them_is_still_known(self):
        real, came = part.Stored.write, []

        def write(stored, made, gone):
            if made and not came:
                came.append(1)
                stored.db.execute('UPDATE events SET deleted=1 WHERE id IN (SELECT id FROM events WHERE deleted=0 ORDER BY id LIMIT 520)')
            return real(stored, made, gone)
        g.put(self.store, {}, [self.rows.row(self.rows.when(0, 3)) for _ in range(2)])
        with mock.patch.object(part.Stored, 'write', write):
            self.build()
        self.assertTrue(came)
        self.assertEqual(self.rows_of('SELECT count(*) FROM graph_person WHERE n=-1'), 1)
        self.assertIsNone(self.again())
        self.assertIsNotNone(self.again())


class Followed(Part):
    """What is noted and kept, and that it goes."""

    def test_a_group_is_the_same_in_the_trigger(self):
        with self.store.connect() as db:
            for text in ('', 'a', 'email:a@b.c', 'org:named:Ромашка', 'wa:32470009911', 'email:zoë.vale+x@example.example', 'org:x', 'logo:shop1.example', 'x' * 300):
                db.execute('DELETE FROM graph_about')
                db.execute("INSERT INTO graph_noted VALUES('person_roles',?)", (text,))
                self.assertEqual([tuple(r) for r in db.execute('SELECT what,mark FROM graph_about')], [('person_roles', follow.group(text))], text)
            db.execute("INSERT INTO graph_noted VALUES('graph_nodes','project:12')")
            self.assertEqual(db.execute('SELECT count(*) FROM graph_about').fetchone()[0], 1)

    def test_a_note_says_nothing_of_whom(self):
        one = self.someone()
        with self.store.connect() as db:
            db.execute('INSERT INTO person_roles(identifier,role,source,created_at) VALUES(?,?,?,?)', (one, 'accountant', 'owner', NOW))
            db.execute('CREATE TABLE IF NOT EXISTS share_threads(thread TEXT PRIMARY KEY,verdict TEXT,hand TEXT,hand_at TEXT,event_id INTEGER,at TEXT NOT NULL)')
        self.follow()
        self.again()
        self.write('INSERT OR REPLACE INTO person_roles(identifier,role,source,created_at) VALUES(?,?,?,?)', one, 'supplier', 'owner', NOW)
        self.write("INSERT INTO share_threads(thread,verdict,at) VALUES('private-thread-key','personal',?)", NOW)
        with self.store.connect() as db:
            notes = [tuple(r) for r in db.execute('SELECT what,mark FROM graph_about ORDER BY at')]
        self.assertEqual(notes, [('person_roles', follow.group(one)), ('share_threads', follow.group('private-thread-key'))])
        self.assertIsNotNone(self.again())
        self.write('DELETE FROM share_threads')
        self.assertIsNone(self.again())  # which conversation it was is not known any more

    def test_the_last_message_with_a_name_takes_the_text_along(self):
        only = ('quentin', 'vale', 'gone.example', 'harborworks', 'moonlight')
        for how in ('excluded', 'gone at the source', 'one of two', 'both at once'):
            with self.subTest(how=how):
                g.put(self.store, {}, [self.rows.mail(self.rows.when(1, 1), '"Quentin Vale (Harborworks)" <quentin.vale@gone.example>', g.OWNER, subject='Moonlight 0470112233')
                                       for _ in range(1 + how.startswith(('one', 'both')))])
                self.again()
                with self.store.connect() as db:
                    ids = [r[0] for r in db.execute("SELECT DISTINCT o.event_id FROM graph_on o JOIN graph_who w ON w.n=o.n WHERE w.mark=?", (lists.Who(db).mark('email:quentin.vale@gone.example'),))]
                self.assertIn('quentin', self.texts())
                self.assertNotIn('moonlight', self.texts())
                sql = 'UPDATE events SET deleted=1 WHERE id=?' if how.startswith('gone') else 'DELETE FROM events WHERE id=?'
                with self.store.connect() as db:
                    for i in ids[:1] if how == 'one of two' else ids:
                        db.execute(sql, (i,))
                if how == 'one of two':
                    self.assertIn('quentin', self.texts())  # the other one still says it
                    self.assertIsNotNone(self.again())
                    with self.store.connect() as db:
                        db.execute(sql, (ids[1],))
                left = self.texts()
                self.assertFalse([w for w in (*only, '0470112233') if w in left])
                self.assertIsNone(self.again())
                left = self.texts()
                self.assertFalse([w for w in (*only, '0470112233') if w in left])

    def test_an_older_version_leaves_nothing_either(self):
        """It knows the lists only, and empties those: the rows and notes go along."""
        g.put(self.store, {}, [self.rows.mail(self.rows.when(1, 1), 'Quentin Vale <quentin.vale@gone.example>', g.OWNER)])
        self.again()
        with mock.patch.object(part, 'empty'), self.store.connect() as db:
            graph.delete_person(db, 'email:quentin.vale@gone.example', g.CONFIG, NOW)
        left = self.texts()
        self.assertFalse([w for w in ('quentin', 'vale', 'gone.example') if w in left])
        with self.store.connect() as db:
            self.assertEqual(db.execute('SELECT count(*) FROM graph_person').fetchone()[0], 0)
        self.fill()
        self.assertIsNone(self.again())

    def test_people_at_a_company_nobody_writes_from_any_more(self):
        when = self.rows.when(1, 5)
        g.put(self.store, {}, [self.rows.mail(when, 'Quilla Vexmore <quilla@vex.example>', g.OWNER), self.rows.mail(when, 'Bo Ames <bo.ames77@gmail.com>', g.OWNER)])
        self.again()
        self.write("INSERT INTO person_orgs(identifier,org,org_id,source,said_at,created_at) VALUES('email:bo.ames77@gmail.com','Vex','org:vex.example','owner',?,?)", NOW, NOW)
        self.again()
        self.write("INSERT INTO org_edits(domain,fields,updated_at) VALUES('vex.example',?,?)", json.dumps({'name': 'Blue Harbor'}), NOW)
        self.again()
        with self.store.connect() as db:
            db.execute("UPDATE events SET metadata=json_set(metadata,'$.labels',json_array('SPAM')) WHERE id IN (SELECT event_id FROM graph_events WHERE node_id=?)", ('email:quilla@vex.example',))
        self.assertIsNotNone(self.again())
        with self.store.connect() as db:
            self.assertEqual(db.execute("SELECT count(*) FROM graph_nodes WHERE id='org:vex.example'").fetchone()[0], 0)

    def test_someone_added_by_hand_brings_the_messages_of_who_was_nobody(self):
        """No message has the address, so it has no number; the chat of that name was too long ago to be in the Graph."""
        g.put(self.store, {}, [self.rows.said('linkedin.message', self.rows.when(330, 340), 'li', conversation_id='c9', chat_name='Quilla Vexmore', from_me=False, headline='Director')])
        self.again()
        count = "SELECT (SELECT count(*) FROM graph_nodes WHERE name='Quilla Vexmore'),(SELECT count(*) FROM graph_events WHERE node_id='email:quilla@never.example')"
        with self.store.connect() as db:
            self.assertEqual(tuple(db.execute(count).fetchone()), (0, 0))
        self.write("INSERT INTO manual_nodes(identifier,kind,name,created_at) VALUES('email:quilla@never.example','person','Quilla Vexmore',?)", NOW)
        self.assertIsNotNone(self.again())
        with self.store.connect() as db:
            self.assertEqual(tuple(db.execute(count).fetchone()), (1, 1))

    def test_someone_who_is_nowhere_yet_is_said_to_work_at_a_company_with_others(self):
        when = self.rows.when(1, 5)
        g.put(self.store, {}, [self.rows.mail(when, 'Quilla Vexmore <quilla@vex.example>', g.OWNER), self.rows.mail(when, 'Bo Ames <bo.ames77@gmail.com>', g.OWNER)])
        self.again()
        self.write("INSERT INTO person_orgs(identifier,org,org_id,source,said_at,created_at) VALUES('email:bo.ames77@gmail.com','Vex','org:vex.example','owner',?,?)", NOW, NOW)
        self.assertIsNotNone(self.again())

    def test_a_merge_makes_only_those_two_again(self):
        """A merge moves the messages itself, before the build that joins them."""
        self.again()
        one, other = self.someone(3), self.someone(5)
        for keep in (one, other):
            with self.subTest(keep=keep):
                with self.store.connect() as db:
                    graph.merge(db, one, other, True, NOW, source='owner', keep=keep)
                self.assertIsNotNone(self.again())
                self.write('DELETE FROM graph_merges')  # and undone
                self.assertIsNotNone(self.again())

    def test_two_others_of_one_name_who_both_were_with_someone_told_apart(self):
        """The people two of one name were both with is what makes the question: it goes with a merge undone, and comes with one."""
        at = self.rows.when(1, 5)
        g.put(self.store, {}, [self.rows.mail(at, f'Jordan Vale <jordan@{d}.example>', g.OWNER, cc=f'{name} <{cc}@{d}side.example>')
                               for d, name, cc in (('north', 'Quilla Vex', 'quilla'), ('south', 'Bram Oost', 'bram'))])
        self.again()
        asked = lambda: self.query("SELECT count(*) FROM graph_same WHERE a LIKE 'email:jordan@%' AND b LIKE 'email:jordan@%'")
        self.assertEqual(asked(), 0)
        with self.store.connect() as db:
            graph.merge(db, 'email:bram@southside.example', 'email:quilla@northside.example', True, NOW, source='owner')
        self.assertIsNotNone(self.again())
        self.assertEqual(asked(), 1)
        self.write('DELETE FROM graph_merges')
        self.assertIsNotNone(self.again())
        self.assertEqual(asked(), 0)

    def test_the_others_on_a_message_with_two_told_apart(self):
        """How much a message says of two people goes by how many are on it, up to eight: joining two of them changes it for the rest."""
        those = ['quilla@north.example', 'bram@south.example', *(f'kit{i}@east{i}.example' for i in range(7))]
        g.put(self.store, {}, [self.rows.mail(self.rows.when(1, 5), 'Ann Moss <ann@west.example>', g.OWNER, cc=', '.join(those[:many - 1])) for many in (4, 9)])
        self.again()
        with self.store.connect() as db:
            graph.merge(db, 'email:' + those[1], 'email:' + those[0], True, NOW, source='owner')
        self.assertIsNotNone(self.again())
        self.write('DELETE FROM graph_merges')
        self.assertIsNotNone(self.again())

    def test_messages_moved_by_something_else_go_over_everyone(self):
        self.again()
        self.write('DELETE FROM graph_events WHERE node_id=?', self.someone())
        self.assertIsNone(self.again())

    def test_a_person_picked_for_a_to_do(self):
        self.again()
        one = self.someone(4)
        with self.store.connect() as db:
            graph.link_people(db, db.execute('SELECT max(event_id) FROM graph_events WHERE node_id!=?', (one,)).fetchone()[0], [one], NOW)
        self.assertIsNotNone(self.again())

    def test_a_name_of_too_many_that_is_no_longer(self):
        with mock.patch.object(same_person, 'SAME_BUCKET', 6), mock.patch.object(part, 'SAME_BUCKET', 6):
            last = ('Moss', 'Moss', 'Birch', 'Cole', 'Dunn', 'Eads', 'Frey')
            g.put(self.store, {}, [self.rows.mail(self.rows.when(1, 5), f'Zander {name} <z{i}@{"vex" if i < 2 else f"zed{i}"}.example>', g.OWNER) for i, name in enumerate(last)])
            with self.store.connect() as db:
                lists.set_state(db, {k: v for k, v in lists.state(db).items() if k != part.KEPT})  # kept with another most
            self.again()
            asked = "SELECT count(*) FROM graph_same WHERE a LIKE 'email:z_@%' AND b LIKE 'email:z_@%'"
            with self.store.connect() as db:
                before = db.execute(asked).fetchone()[0]
            self.write("INSERT INTO graph_names(node_id,name,created_at) VALUES('email:z6@zed6.example','Quilla Frey',?)", NOW)
            self.assertIsNotNone(self.again())
            with self.store.connect() as db:
                self.assertGreater(db.execute(asked).fetchone()[0], before)


if __name__ == '__main__':
    unittest.main()
