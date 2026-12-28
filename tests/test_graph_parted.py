"""machine/graph/parted.py: people an earlier build made of namesakes come apart by themselves, and what was kept on them goes to whom
it is about; the dry run says how many, and writes nothing."""
import contextlib
import datetime as dt
import importlib.util
import io
import json
import unittest
from pathlib import Path

import graph_equality
import test_doubles
import test_people_around
import timeutil
from machine.graph import core as graph, fill, lists, parted
from machine.learning import ai_learnings, team_learnings
from machine.store import facts

ONE, TWO, BO = 'email:ann.lee@globex.example', 'email:a.lee@globex.example', 'email:bo@initech.example'
KEPT = ('person_roles', 'person_orgs', 'graph_relations', 'fact_about')


class Parted(unittest.TestCase):
    build_ = test_people_around.PeopleAround.build
    mail, event = test_doubles.Doubles.mail, test_doubles.Doubles.event

    def setUp(self):
        test_people_around.PeopleAround.setUp(self)
        self.config['careful_names'] = True

    def life(self):
        """Two of one name at one company, one longer known than the other, and one more."""
        for n in (60, 40, 20):
            self.mail(n, 'Ann Lee', ONE[6:], f'one{n}', body='I run purchasing')
            self.mail(n - 1, 'Ann Lee', ONE[6:], f'one{n}', sent=True)
        for n in (30, 10):
            self.mail(n, 'Ann Lee', TWO[6:], f'two{n}', body='I am the new lawyer')
            self.mail(n - 1, 'Ann Lee', TWO[6:], f'two{n}', sent=True)
        self.mail(15, 'Bo Berg', BO[6:], 'bo')
        for n, (one, other) in enumerate(((ONE, TWO), (TWO, ONE))):  # both write in one conversation: they are two
            self.mail(9 - n / 10, 'Ann Lee', one[6:], 'together')
            self.events[-1]['metadata']['cc'] = f'Ann Lee <{other[6:]}>'

    def build(self):
        self.build_()
        with self.store.connect() as db:
            state = fill.on(db)
        while state is not None and not fill.some(self.store.connect, self.config, timeutil.stamp(), 5):
            pass

    def fused(self):
        """As an earlier build left it: the two are one record, with everything on it."""
        self.life()
        self.build()
        with self.store.connect() as db:
            self.assertEqual(self.ids(db), sorted((ONE, TWO, BO)))
            rows = {i: db.execute('SELECT info FROM graph_nodes WHERE id=?', (i,)).fetchone()[0] for i in (ONE, TWO)}
            info = json.loads(rows[ONE])
            info.update(identifiers=[TWO, ONE], joined=[{'a': ONE, 'b': TWO, 'by': 'thread', 'why': 'the same name in one conversation'}])
            db.execute('UPDATE graph_nodes SET info=? WHERE id=?', (json.dumps(info), ONE))
            db.execute('DELETE FROM graph_nodes WHERE id=?', (TWO,))

    def ids(self, db):
        return sorted(r[0] for r in db.execute("SELECT id FROM graph_nodes WHERE kind='person'"))

    def later(self):
        """The builds and what follows them (machine/app/graph_actions.py)."""
        self.mail(0.5, 'Bo Berg', BO[6:], 'bo')
        self.build()
        moved = parted.step(self.store.connect, timeutil.stamp())
        self.build()
        return moved

    def at(self, days):
        return (test_people_around.NOW - dt.timedelta(days=days)).isoformat()

    def role(self, role, thread, source='review', at=None):
        with self.store.connect() as db:
            db.execute('INSERT OR REPLACE INTO person_roles(identifier,role,source,created_at,event_id) VALUES(?,?,?,?,?)',
                       (ONE, role, source, at or self.at(5.5), thread and self.event(thread)))

    def roles(self):
        with self.store.connect() as db:
            return {r[0]: r[1] for r in db.execute('SELECT identifier,role FROM person_roles')}

    def test_they_come_apart_and_each_has_what_their_own_messages_say(self):
        self.fused()
        self.role('lawyer', 'two30')
        with self.store.connect() as db:
            theirs = facts.history_fact(db, 'Moves the warehouse', False, False, self.event('one40'), '2026-11-10', 'warehouse', 'work', ONE)
            other = facts.history_fact(db, 'Checks the contract', False, False, self.event('two10'), '2026-12-10', 'contract', 'work', ONE)
            graph.relate(db, ONE, BO, 'lawyer of', 'review', timeutil.stamp(), self.event('two10'))
            db.execute("INSERT INTO person_orgs(identifier,org,source,created_at,event_id) VALUES(?,'Globex Legal','review',?,?)", (ONE, self.at(5), self.event('two10')))
        self.assertEqual(self.later(), 4)
        with self.store.connect() as db:
            self.assertEqual(self.ids(db), sorted((ONE, TWO, BO)))
            self.assertEqual({r[0]: r[1] for r in db.execute('SELECT fact_id,node_id FROM fact_about')}, {theirs: ONE, other: TWO})
            self.assertEqual([{r['a'], r['b']} for r in db.execute('SELECT a,b FROM graph_relations')], [{TWO, BO}])
            self.assertEqual([r[0] for r in db.execute('SELECT identifier FROM person_orgs')], [TWO])
            self.assertEqual(db.execute('SELECT count(*) FROM graph_parted').fetchone()[0], 0)
        self.assertEqual(self.roles(), {TWO: 'lawyer'})
        self.assertEqual(self.later(), 0)

    def test_what_a_contact_list_found_by_their_name_goes_and_the_rest_comes_back(self):
        self.fused()
        self.role('lawyer', 'two30')
        with self.store.connect() as db:
            db.executemany('INSERT INTO person_facts(identifier,field,value,rank,source,seen_at) VALUES(?,?,?,1,?,?)',
                           [(ONE, 'title', 'Buyer', 'leaddelta', self.at(5)), (ONE, 'location', 'Ghent', 'google', self.at(5))])
        self.later()
        with self.store.connect() as db:
            self.assertEqual({r[0] for r in db.execute('SELECT source FROM person_facts')}, {'google'})
            self.assertEqual(db.execute('SELECT count(*) FROM graph_parted').fetchone()[0], 0)
        self.assertEqual(self.roles(), {TWO: 'lawyer'})

    def test_what_no_message_tells_goes_from_both_or_to_the_only_one_there_was(self):
        for at, left in ((5, {}), (50, {ONE: 'buyer'})):  # both were there by then; or only the first
            with self.subTest(at):
                self.setUp()
                self.fused()
                self.role('buyer', None, at=self.at(at))
                self.later()
                self.assertEqual(self.roles(), left)

    def test_a_message_with_both_of_them_tells_nothing(self):
        self.life()
        self.mail(8, 'Ann Lee', ONE[6:], 'both')
        self.events[-1]['metadata']['cc'] = f'Ann Lee <{TWO[6:]}>'
        self.life = lambda: None
        self.fused()
        self.role('buyer', 'both')
        self.later()
        self.assertEqual(self.roles(), {})

    def test_what_the_owner_wrote_stays_where_they_put_it(self):
        self.fused()
        self.role('sister', 'two30', source='owner')
        with self.store.connect() as db:
            db.execute('INSERT INTO person_edits(identifier,fields,updated_at) VALUES(?,?,?)', (ONE, json.dumps({'notes': 'Met at the fair'}), timeutil.stamp()))
        self.later()
        self.assertEqual(self.roles(), {ONE: 'sister'})
        with self.store.connect() as db:
            self.assertEqual(graph.detail(db, ONE)['notes'], 'Met at the fair')

    def test_a_fact_nobody_can_place_is_no_general_one(self):
        """Not on their pages, and not out to connected AIs, the team or Work either; what holds with one of them only follows them."""
        self.life()
        self.mail(8, 'Ann Lee', ONE[6:], 'both')
        self.events[-1]['metadata']['cc'] = f'Ann Lee <{TWO[6:]}>'
        self.life = lambda: None
        self.fused()
        with self.store.connect() as db:
            lost = facts.history_fact(db, 'Is getting a divorce', False, False, self.event('both'), '2026-12-10', 'divorce', 'work', ONE)
            theirs = facts.history_fact(db, 'Wants short emails', True, False, self.event('two10'), '2026-12-10', 'short', 'work', ONE)
            db.execute('UPDATE facts SET side=NULL,source=NULL WHERE id=?', (lost,))
        self.later()
        with self.store.connect() as db:
            self.assertEqual({r[0]: r[1] for r in db.execute('SELECT fact_id,node_id FROM fact_about')}, {lost: facts.NOBODY, theirs: TWO})
            self.assertEqual(db.execute('SELECT scope FROM facts WHERE id=?', (theirs,)).fetchone()[0], 'with:' + TWO)
            self.assertNotIn(lost, [f['id'] for f in ai_learnings.rows(db, [], None)[1]])
            self.assertNotIn(lost, [r['id'] for r in db.execute(team_learnings._TAUGHT_FACTS[team_learnings._fact_form(db)], (40,))])
            self.assertIsNone(db.execute('SELECT side FROM facts WHERE id=?', (lost,)).fetchone()[0])
            db.execute("INSERT INTO fact_about(fact_id,node_id,by,created_at) VALUES(?,?,'history',?)", (lost, ONE, timeutil.stamp()))
            facts.move_link(db, lost, ONE, None, private=True)
            self.assertEqual(db.execute('SELECT side FROM facts WHERE id=?', (lost,)).fetchone()[0], 'personal')

    def test_the_owners_own_merge_stays(self):
        self.life()
        self.build()
        with self.store.connect() as db:
            graph.merge(db, ONE, TWO, True, timeutil.stamp(), 'owner')
        self.role('buyer', 'two30')
        self.assertEqual(self.later(), 0)
        with self.store.connect() as db:
            self.assertEqual(len(self.ids(db)), 2)
        self.assertEqual(list(self.roles().values()), ['buyer'])

    def test_after_it_the_graph_is_the_one_of_a_machine_that_never_joined_them(self):
        def out(fused):
            self.setUp()
            self.fused() if fused else (self.life(), self.build())
            self.later()
            return graph_equality.outputs(self.store)
        self.assertEqual(graph_equality.differences(out(True), out(False)), [])

    def test_the_dry_run_counts_what_it_would_do_and_writes_nothing(self):
        self.fused()
        self.role('lawyer', 'two30')
        with self.store.connect() as db:
            lists.set_state(db, {**lists.state(db), 'with': 'an earlier version'})  # asked before the update: lists the version before filled
            db.commit()
            before = list(db.iterdump())
            db.execute('PRAGMA query_only=ON')
            said = parted.dry_run(db, self.config, timeutil.stamp())
            db.execute('PRAGMA query_only=OFF')
            self.assertEqual(list(db.iterdump()), before)
        self.assertEqual({k: v for k, v in said.items() if k != 'seconds'}, {
            'people': 2, 'with several addresses or numbers': 1, 'come apart': 1, 'into': 2, 'come apart, by what says they are two': {'both write in one conversation': 1},
            'come apart, by what had made them one': {'thread': 1}, 'newly one': 0, 'names that are common here': 0, 'names looked at': 1,
            'surely one on mail and LinkedIn, by company': {}, 'kept things that move': {'person_roles: to the other one': 1}})
        path = Path(self.config['database']).with_name('config.json')  # and as a command, with the setting still off
        path.write_text(json.dumps({**self.config, 'careful_names': False}))
        spec = importlib.util.spec_from_file_location('assistant_cli', Path(__file__).parent.parent / 'cli.py')
        cli = importlib.util.module_from_spec(spec)
        spec.loader.exec_module(cli)
        for more in ((), ('--json',)):
            with contextlib.redirect_stdout(io.StringIO()) as out:
                cli.main(['--config', str(path), 'careful-names', *more])
        self.assertEqual({**json.loads(out.getvalue()), 'seconds': 0}, {**said, 'seconds': 0})

    def test_without_the_setting_nobody_comes_apart(self):
        self.fused()
        self.config['careful_names'] = False
        self.role('buyer', 'two30')
        self.later()
        with self.store.connect() as db:
            self.assertEqual(db.execute('SELECT count(*) FROM graph_parted').fetchone()[0], 0)
        self.assertEqual(self.roles(), {ONE: 'buyer'})


if __name__ == '__main__':
    unittest.main()
