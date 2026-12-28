"""The same person or company twice (machine/graph/doubles.py, flag people_doubles): what is merged, what is asked once, and an Undo
that leaves the Graph exactly as if it had never been merged, also with newer messages."""
import datetime as dt
import json
import unittest

import timeutil
import graph_equality
import test_people_around
from machine.graph import core as graph, doubles
from machine.people import crm
from machine.store import facts
from test_people_around import OWNER

HOME, WORK, BO = 'ann.lee@gmail.com', 'ann.lee@globex.example', 'bo@globex.example'
OUT = ('graph_nodes', 'graph_links', 'graph_events', 'person_roles', 'person_orgs', 'graph_relations', 'fact_about', 'projects')
LINK = 'https://www.linkedin.com/in/ann-lee-made-up'


class Doubles(unittest.TestCase):
    build_ = test_people_around.PeopleAround.build

    def setUp(self):
        self.fresh()

    def fresh(self):
        test_people_around.PeopleAround.setUp(self)
        self.app.config = self.store.config = self.config = {**self.config, 'people_doubles': True}

    def mail(self, days, name, address, thread, to=OWNER, sent=False, body='Hello'):
        self.n += 1
        own, other = f'Sam Owner <{OWNER}>', f'{name} <{address}>'
        self.events.append({'account_id': 'work', 'source_id': f'm{self.n}', 'kind': 'gmail.message', 'occurred_at': (test_people_around.NOW - dt.timedelta(days=days)).isoformat(),
                            'title': 'Plan', 'body': body, 'deleted': False, 'metadata': {
                                'from': own if sent else other, 'to': other if sent else own, 'thread_id': thread, 'message-id': f'<{self.n}@x>', 'labels': ['SENT'] if sent else ['INBOX']}})

    def build(self):
        self.build_()

    def step(self, days=0):
        now = (graph.parse_time(timeutil.stamp()) + dt.timedelta(days=days)).isoformat()
        done = doubles.step(self.store.connect, self.config, now)
        if done:
            self.build()
        return done

    def two(self, name='Ann Lee', other='Ann Lee'):
        """The same person twice, at home and at work, each with messages both ways."""
        for n in (40, 30, 20):
            self.mail(n, name, HOME, f'h{n}')
            self.mail(n - 1, name, HOME, f'h{n}', sent=True)
            self.mail(n, other, WORK, f'w{n}')
            self.mail(n - 1, other, WORK, f'w{n}', sent=True)
        self.mail(15, 'Bo Berg', BO, 'bo')

    def linked(self, *addresses):
        with self.store.connect() as db:
            db.executemany("INSERT OR REPLACE INTO person_facts(identifier,field,value,rank,source,seen_at) VALUES(?,'linkedin_url',?,1,'google',?)",
                           [('email:' + a, LINK, timeutil.stamp()) for a in addresses])

    def ids(self):
        with self.store.connect() as db:
            return sorted(r[0] for r in db.execute("SELECT id FROM graph_nodes WHERE kind='person'"))

    def event(self, thread):
        with self.store.connect() as db:
            return next(r['id'] for r in db.execute('SELECT id,metadata FROM events ORDER BY id') if json.loads(r['metadata']).get('thread_id') == thread)

    def test_the_same_name_and_linkedin_profile_is_merged_with_its_reason(self):
        self.two()
        self.linked(HOME, WORK)
        self.build()
        self.assertEqual(self.step(), 1)
        self.assertEqual(len([i for i in self.ids() if 'ann' in i]), 1)
        joined = self.app.graph_read({'node_id': 'email:' + HOME, 'lines': False})['joined']
        self.assertEqual([j['why'] for j in joined], ['same name and LinkedIn profile'])
        self.assertEqual(self.step(), 0)

    def test_a_name_and_a_phone_number_are_never_enough(self):
        self.two()
        with self.store.connect() as db:
            db.executemany("INSERT OR REPLACE INTO person_facts(identifier,field,value,rank,source,seen_at) VALUES(?,'phone','+32 9 000 00 01',1,'google',?)",
                           [('email:' + a, timeutil.stamp()) for a in (HOME, WORK)])
        self.build()
        self.assertEqual(self.step(), 0)
        self.assertEqual(len([i for i in self.ids() if 'ann' in i]), 2)
        self.assertEqual(self.pairs(), [])

    def test_another_name_with_the_same_profile_is_not_merged(self):
        self.two(other='Ann Berg')
        self.linked(HOME, WORK)
        self.build()
        self.assertEqual(self.step(), 0)
        self.assertEqual(self.pairs(), [('email:' + WORK, 'email:' + HOME)])  # but asked: people marry

    def test_a_pair_somebody_told_apart_stays_apart(self):
        self.two()
        self.linked(HOME, WORK)
        self.build()
        with self.store.connect() as db:
            graph.merge(db, 'email:' + HOME, 'email:' + WORK, False, timeutil.stamp(), 'owner')
        self.build()
        self.assertEqual(self.step(), 0)

    def test_off_does_nothing(self):
        self.two()
        self.linked(HOME, WORK)
        self.build()
        self.config = {**self.config, 'people_doubles': None}
        self.assertEqual(self.step(), 0)

    def test_undo_leaves_the_graph_as_if_it_had_never_been_merged_also_with_newer_messages(self):
        home, work, bo = 'email:' + HOME, 'email:' + WORK, 'email:' + BO

        def life(merged):
            """The same life, with and without the merge in the middle."""
            self.fresh()
            self.two()
            self.linked(HOME, WORK)
            self.build()
            stamp = timeutil.stamp()
            with self.store.connect() as db:
                graph.set_role(db, home, 'neighbor', 'owner', stamp)
                graph.set_role(db, work, 'supplier', 'review', stamp)
                graph.relate(db, home, bo, 'old friend of', 'review', stamp)
                fact = facts.history_fact(db, 'Likes tea', False, False, self.event('h40'), '2026-11-10', 'tea', 'personal', home)
            self.build()
            timeutil.pin(test_people_around.NOW + dt.timedelta(days=1))
            if merged:
                self.assertEqual(self.step(), 1)
            for thread, address, days in (('new h', HOME, 0.5), ('new w', WORK, 0.4)):
                self.mail(days, 'Ann Lee', address, thread)
                self.mail(days - 0.1, 'Ann Lee', address, thread, sent=True)
            self.build()
            stamp = timeutil.stamp()
            with self.store.connect() as db:
                node = lambda i: graph.resolve(db, i)['id']
                self.assertEqual(node(home) == node(work), merged)
                facts.history_fact(db, 'Moves the warehouse', False, False, self.event('new w'), '2026-12-20', 'warehouse', 'work', node(work))
                facts.history_fact(db, 'Has a new dog', False, False, self.event('new h'), '2026-12-20', 'dog', 'personal', node(home))
                graph.relate(db, node(work), bo, 'manager of', 'review', stamp, self.event('new w'))
            self.build()
            if merged:
                self.app.graph_same_action('graph_same', {'a': home, 'b': work, 'same': False}, owner_dashboard=True)
            self.build()
            with self.store.connect() as db:
                self.assertEqual(db.execute('SELECT COUNT(*) FROM graph_doubles').fetchone()[0], 0)
                out = {table: sorted(self.row(r) for r in db.execute(f'SELECT * FROM {table}')) for table in OUT}
            timeutil.pin(test_people_around.NOW)
            return out, fact
        self.app.graph_later = lambda *a, **k: None
        self.maxDiff = None
        merged, plain = life(True)[0], life(False)[0]
        for table in OUT:
            with self.subTest(table):
                self.assertEqual(merged[table], plain[table])

    @staticmethod
    def row(r):
        """A row without when it was written, and without the question whether these two are one: that is answered now."""
        r = {k: v for k, v in dict(r).items() if k not in ('created_at', 'checked_at', 'run_id')}
        if r.get('info'):
            r['info'] = {k: v for k, v in json.loads(r['info']).items() if k != 'same'}
        return repr(r)

    def test_what_a_message_of_the_other_side_replaced_comes_back(self):
        self.two()
        self.linked(HOME, WORK)
        self.build()
        home, work = 'email:' + HOME, 'email:' + WORK
        with self.store.connect() as db:
            graph.set_role(db, home, 'neighbor', 'review', timeutil.stamp())
        self.build()
        timeutil.pin(test_people_around.NOW + dt.timedelta(days=1))
        self.step()
        self.mail(0.5, 'Ann Lee', WORK, 'new w', body='I run purchasing here')
        self.build()
        with self.store.connect() as db:
            node = graph.resolve(db, work)['id']
            graph.set_role(db, node, 'purchaser', 'review', timeutil.stamp(), self.event('new w'), 'I run purchasing here')
            graph.merge(db, home, work, False, timeutil.stamp(), 'owner')
            self.assertEqual({r['identifier']: r['role'] for r in db.execute('SELECT * FROM person_roles')}, {home: 'neighbor', work: 'purchaser'})

    def merged_and_undone(self, lists_ready=True):
        """{fact: whose it is after an Undo}: learned from a message of the one, of the other, and with both of them."""
        self.fresh()
        self.two()
        self.linked(HOME, WORK)
        self.build()
        timeutil.pin(test_people_around.NOW + dt.timedelta(days=1))
        self.step()
        self.mail(0.5, 'Ann Lee', HOME, 'new h')
        self.mail(0.45, 'Ann Lee', WORK, 'new w')
        self.mail(0.4, 'Ann Lee', HOME, 'both')
        self.events[-1]['metadata']['cc'] = f'Ann Lee <{WORK}>'
        self.build()
        with self.store.connect() as db:
            node = graph.resolve(db, 'email:' + WORK)['id']
            made = [facts.history_fact(db, text, False, False, self.event(thread), '2026-12-20', 'x', 'work', node)
                    for text, thread in (('Has a new dog', 'new h'), ('Moves the warehouse', 'new w'), ('Is getting a divorce', 'both'))]
            if not lists_ready:
                for thread in ('new h', 'new w', 'both'):
                    db.execute('DELETE FROM graph_on WHERE event_id=?', (self.event(thread),))
                    db.execute('INSERT INTO graph_left(first,last) VALUES(?1,?1)', (self.event(thread),))
            graph.merge(db, 'email:' + HOME, 'email:' + WORK, False, timeutil.stamp(), 'owner')
            out = {r[0]: r[1] for r in db.execute('SELECT fact_id,node_id FROM fact_about WHERE removed_at IS NULL')}
        timeutil.pin(test_people_around.NOW)
        return [out[f] for f in made]

    def test_an_undo_leaves_no_fact_on_the_wrong_one(self):
        self.assertEqual(self.merged_and_undone(), ['email:' + HOME, 'email:' + WORK, facts.NOBODY])
        self.assertEqual(self.merged_and_undone(lists_ready=False), ['email:' + HOME, 'email:' + WORK, facts.NOBODY], 'while the lists are being filled the message itself says it')

    def test_the_name_somebody_had_before_a_merge_is_there_again_after_an_undo(self):
        self.two(other='Annie L.')
        self.build()
        home, work = 'email:' + HOME, 'email:' + WORK
        name = lambda i: next(iter(db.execute('SELECT name FROM graph_nodes WHERE id=?', (graph.resolve(db, i)['id'],)).fetchone()))
        with self.store.connect() as db:
            for i, given in ((home, 'Ann at home'), (work, 'Ann at work')):
                graph.rename(db, i, given, timeutil.stamp())
            graph.merge(db, home, work, True, timeutil.stamp(), 'owner')
        self.build()
        with self.store.connect() as db:
            node = graph.resolve(db, home)['id']
            graph.rename(db, node, '', timeutil.stamp())
        self.build()
        with self.store.connect() as db:
            self.assertIn(name(node), ('Ann Lee', 'Annie L.'), 'the name from their messages')
            graph.merge(db, home, work, False, timeutil.stamp(), 'owner')
        self.build()
        with self.store.connect() as db:
            other = work if node == home else home
            self.assertEqual(name(other), 'Ann at work' if other == work else 'Ann at home')
            self.assertIn(name(node), ('Ann Lee', 'Annie L.'))

    def test_a_question_is_asked_for_thirty_days_and_ten_at_a_time(self):
        for n in range(14):
            for address in (f'pat{n}.made@one{n}.example', f'p.made{n}@one{n}.example'):
                self.mail(20, f'Pat{chr(97 + n)}a {"Made" if address.startswith("pat") else "Wed"}{chr(97 + n)}', address, address)
        with self.store.connect() as db:  # one profile with two surnames
            db.executemany("INSERT INTO person_facts(identifier,field,value,rank,source,seen_at) VALUES(?,'linkedin_url',?,1,'google',?)",
                           [(f'email:{a}@one{n}.example', f'https://www.linkedin.com/in/pat-{n}', timeutil.stamp()) for n in range(14) for a in (f'pat{n}.made', f'p.made{n}')])
        self.build()
        ask = lambda: self.pairs()
        self.step()
        first = ask()
        self.assertEqual(len(first), 10)
        with self.store.connect() as db:
            graph.merge(db, *first[0], False, timeutil.stamp(), 'owner')
        self.build()
        self.step()
        self.assertEqual(len(ask()), 10)  # the next one takes its place
        timeutil.pin(test_people_around.NOW + dt.timedelta(days=31))
        self.step(0)
        left = ask()
        self.assertEqual(len(left), 3)
        self.assertFalse(set(left) & set(first))
        timeutil.pin(test_people_around.NOW + dt.timedelta(days=70))
        self.step(0)
        self.assertEqual(ask(), [])

    def pairs(self):
        with self.store.connect() as db:
            return [(p['a']['id'], p['b']['id']) for p in doubles.asked(db, 'person')]

    def companies(self, second='glx.example'):
        for n, who in enumerate(('Ann Lee', 'Bo Berg')):
            local = who.lower().replace(' ', '.')
            for d in ('globex.example', second):
                self.mail(20 - n, who, f'{local}@{d}', f'{local}{d}')
                self.mail(19 - n, who, f'{local}@{d}', f'{local}{d}', sent=True)
        for who, d in (('Cy', 'globex.example'), ('Dee', second)):  # each also has somebody of its own
            self.mail(12, f'{who} Moss', f'{who.lower()}@{d}', who)
        self.build()
        with self.store.connect() as db:
            for d in ('globex.example', second):
                db.execute("INSERT OR REPLACE INTO graph_names(node_id,name,created_at) VALUES(?,'Globex',?)", ('org:' + d, timeutil.stamp()))
        self.build()

    def test_two_people_at_both_and_the_same_name_make_one_company_and_split_off_undoes_it(self):
        self.companies()
        with self.store.connect() as db:
            for who in ('ann.lee', 'bo.berg'):
                graph.merge(db, f'email:{who}@globex.example', f'email:{who}@glx.example', True, timeutil.stamp(), 'owner')
        self.build()
        self.assertEqual(self.step(), 1)
        with self.store.connect() as db:
            (alias, target), = [tuple(r) for r in db.execute('SELECT alias,target FROM org_aliases')]
            db.execute("INSERT INTO projects(name,created_at,org,org_by) VALUES('New one',?,?,'auto')", (timeutil.stamp(), target[4:]))
            crm.split_org(db, alias)
            self.assertEqual([tuple(r) for r in db.execute('SELECT org,org_by FROM projects')], [(None, None)])  # the next build places it by its people
        self.build()
        self.assertEqual(self.step(), 0)

    def test_a_build_after_it_is_the_same_as_one_from_scratch(self):
        def scratch():
            have = graph_equality.outputs(self.store)
            with self.store.connect() as db:
                for table in graph_equality.OUTPUTS:
                    if db.execute("SELECT 1 FROM sqlite_master WHERE type='table' AND name=?", (table,)).fetchone():
                        db.execute(f'DELETE FROM {table}')
            self.build()
            self.assertEqual(graph_equality.differences(have, graph_equality.outputs(self.store)), [])
        self.two()
        self.linked(HOME, WORK)
        self.build()
        self.assertEqual(self.step(), 1)
        scratch()
        self.mail(0.2, 'Ann Lee', WORK, 'newer')
        self.build()
        with self.store.connect() as db:
            graph.merge(db, 'email:' + HOME, 'email:' + WORK, False, timeutil.stamp(), 'owner')
        self.build()
        scratch()

    def test_nothing_of_someone_deleted_for_good_stays_in_an_undo(self):
        self.two()
        self.linked(HOME, WORK)
        self.build()
        with self.store.connect() as db:
            graph.relate(db, 'email:' + HOME, 'email:' + BO, 'old friend of', 'review', timeutil.stamp())
        self.build()
        self.assertEqual(self.step(), 1)

        def undo():
            with self.store.connect() as db:
                return [json.loads(r[0]) for r in db.execute('SELECT undo FROM graph_doubles')]
        self.assertIn(BO, json.dumps(undo()))
        with self.store.connect() as db:
            graph.delete_person(db, 'email:' + BO, self.config, timeutil.stamp())
        self.assertNotIn(BO, json.dumps(undo()))
        self.build()
        with self.store.connect() as db:
            graph.delete_person(db, graph.resolve(db, 'email:' + HOME)['id'], self.config, timeutil.stamp())
        self.assertEqual(undo(), [])

    def test_the_same_company_name_alone_is_only_asked(self):
        self.companies()
        self.assertEqual(self.step(), 0)
        with self.store.connect() as db:
            self.assertEqual(len(doubles.asked(db, 'org')), 1)

    def test_an_imitated_domain_is_never_merged(self):
        self.companies('globex-group.example')
        with self.store.connect() as db:
            crm.merge_orgs(db, 'org:globex-group.example', into='org:globex.example')
        self.build()
        self.assertEqual(self.step(), 0)

    def test_the_same_address_at_two_websites_of_one_company(self):
        self.companies()
        with self.store.connect() as db:
            crm.merge_orgs(db, 'org:glx.example', into='org:globex.example')
        self.build()
        self.assertEqual(self.step(), 2)
        self.assertEqual(len(self.ids()), 4)


if __name__ == '__main__':
    unittest.main()
