"""Run stamps on what the AI writes (machine/runs/run_stamp.py): a fact, a promise, a role, an organization and a relation a review
writes name its run and try; so does a role a profile turn writes, and a skill a to-do's run proposes. Outside a run
(the owner's own edit, an older plugin) they stay NULL. A person's delete takes the rows and their stamps; the run
keeps only ids and model names. A temporary store with made-up data, no model call, no send."""
import json
from pathlib import Path
import tempfile
import unittest

from machine.graph import core as graph
import machine.main as machine_main
from machine.store.profile import PROFILE_SESSION_PREFIX
from machine.store.review import REVIEW_SESSION_PREFIX
from machine.runs import run_record
from machine.runs import run_stamp
from machine.skills import core as skills
from machine import timeutil

ANN, LEE = 'email:ann@example.com', 'email:lee@example.com'
RUN = 'a' * 32


class RunStampWriterTests(unittest.TestCase):
    def setUp(self):
        temp = tempfile.TemporaryDirectory()
        self.addCleanup(temp.cleanup)
        self.dir = Path(temp.name)
        self.store = machine_main.Store(self.dir / 'events.sqlite')
        self.store.commit_page('work', {}, [{'account_id': 'work', 'source_id': 'one', 'kind': 'gmail.message', 'occurred_at': timeutil.now(),
                                             'title': 'Quote', 'body': 'Ann will send the signed contract on Friday.', 'metadata': {}, 'deleted': False}])
        self.sid = self.store.suggest('task', 'Send the quote', 'I can draft this.', [1])['id']
        with self.store.connect() as db:
            for node, name in ((ANN, 'Ann Example'), (LEE, 'Lee Example')):
                db.execute("INSERT INTO graph_nodes(id,kind,name,strength,last_at,signals,info) VALUES(?,'person',?,1,?,3,?)",
                           (node, name, timeutil.now(), json.dumps({'identifiers': [node]})))
            db.execute('INSERT INTO graph_events(node_id,event_id,at,direct) VALUES(?,1,?,1)', (ANN, timeutil.now()))  # her own message
            run_record.open_run(db, RUN, 'review', timeutil.now(), REVIEW_SESSION_PREFIX + RUN, 'release-test')
            run_record.open_attempt(db, RUN, timeutil.now(), {'provider': 'openai', 'model': 'gpt-made-up'})

    def rows(self, sql, *args):
        with self.store.connect() as db:
            return [tuple(r) for r in db.execute(sql, args)]

    def write_all(self, call):
        """A review's facts, promise, role, organization and relation, inside the call the plugin bound (or none)."""
        self.store.decide(self.sid, 'other', 'Ann prefers calls in the morning', 'note-1', 'dashboard')
        with run_stamp.bound(dict(call)):
            self.store.remember_fact('Ann prefers calls in the morning.', 'note-1', quote='Ann prefers calls in the morning')
            self.store.promise({'direction': 'theirs', 'event_id': 1, 'who': 'Ann Example', 'what': 'send the signed contract'})
            with self.store.connect() as db:
                graph.set_role(db, ANN, 'customer', 'review', timeutil.now())
                graph.set_org(db, ANN, 'Example Corp', 'agent', timeutil.now(), 1, 'Ann will send the signed contract')
                graph.relate(db, ANN, LEE, 'colleague of', 'review', timeutil.now())

    def stamps(self):
        return {table: self.rows(f'SELECT run_id,run_attempt FROM {table}')
                for table in ('facts', 'promises', 'person_roles', 'person_orgs', 'graph_relations')}

    def test_a_reviews_writes_name_its_run_and_try(self):
        self.write_all({'_session': REVIEW_SESSION_PREFIX + RUN})
        self.assertEqual(self.stamps(), {table: [(RUN, 1)] for table in ('facts', 'promises', 'person_roles', 'person_orgs', 'graph_relations')})
        with self.store.connect() as db:
            said = run_stamp.resolve(db, RUN, 1)
        self.assertEqual((said['run']['kind'], said['run']['code_version'], said['attempt']['asked_model']), ('review', 'release-test', 'gpt-made-up'))

    def test_outside_a_run_and_under_a_spoofed_one_they_stay_null(self):
        self.write_all({})
        self.assertEqual(set(sum(self.stamps().values(), [])), {(None, None)})
        with self.store.connect() as db, run_stamp.bound({'_session': REVIEW_SESSION_PREFIX + 'b' * 32}):  # a run this Machine never started
            graph.set_role(db, LEE, 'supplier', 'review', timeutil.now())
            self.assertEqual(db.execute('SELECT run_id FROM person_roles WHERE identifier=?', (LEE,)).fetchone()[0], None)
            graph.set_role(db, ANN, 'partner', 'owner', timeutil.now())  # the owner's own word: no run
            self.assertEqual(db.execute('SELECT run_id FROM person_roles WHERE identifier=?', (ANN,)).fetchone()[0], None)

    def test_a_profile_turn_names_its_run_from_its_session(self):
        turn = 'c' * 32
        with self.store.connect() as db:
            db.execute("INSERT INTO profile_runs(run_id,status,started_at,updated_at,evidence,kind,auto) VALUES(?,'running',?,?,'{}','roles',1)",
                       (turn, timeutil.now(), timeutil.now()))
            with run_stamp.bound({'_session': PROFILE_SESSION_PREFIX + turn}):
                graph.set_role(db, LEE, 'accountant', 'agent', timeutil.now())
        self.assertEqual(self.rows('SELECT run_id,run_attempt FROM person_roles WHERE identifier=?', LEE), [(turn, None)])  # no try known without the record

    def test_a_skill_a_todo_run_proposes_names_that_run(self):
        keeper = skills.Skills(self.store.connect, self.dir / 'workspace')
        body = 'Check the contract dates first.\nThen send the quote with the signed terms attached.'
        keeper.propose('Quote sending', 'When a customer asks for a quote', body, task=self.sid, job=RUN)
        keeper.propose('Other work', 'When something else keeps coming back', body + '\nAnd more.')
        self.assertEqual(sorted(self.rows("SELECT name,run_id,run_attempt FROM skills WHERE status='proposed'")),
                         [('Other work', None, None), ('Quote sending', RUN, 1)])

    def test_a_persons_delete_takes_the_rows_and_their_stamps(self):
        self.write_all({'_session': REVIEW_SESSION_PREFIX + RUN})
        with self.store.connect() as db:
            graph.delete_person(db, ANN, {'accounts': []}, timeutil.now())
        for table in ('person_roles', 'person_orgs', 'graph_relations'):
            self.assertEqual(self.rows(f'SELECT run_id FROM {table} WHERE run_id IS NOT NULL'), [], table)
        kept = json.dumps(self.rows('SELECT * FROM runs') + self.rows('SELECT * FROM run_attempts'))
        for needle in ('Ann', 'Example Corp', 'customer', 'colleague'):  # the run says which run and model, nothing about the person
            self.assertNotIn(needle, kept)

    def test_stamp_columns_only_on_the_listed_tables(self):
        """columns adds the stamp to a listed table once and refuses any other name, so no caller's string reaches SQL."""
        with self.store.connect() as db:
            have = {r[1] for r in db.execute('PRAGMA table_info(facts)')}
            self.assertTrue({'run_id', 'run_attempt'} <= have)
            run_stamp.columns(db, 'facts')  # a second time adds nothing
            self.assertEqual({r[1] for r in db.execute('PRAGMA table_info(facts)')}, have)
            for bad in ('events', 'facts; DROP TABLE events', 'facts"--', None):
                with self.assertRaises(ValueError):
                    run_stamp.columns(db, bad)
            self.assertTrue(db.execute("SELECT 1 FROM sqlite_master WHERE name='events'").fetchone())
            self.assertNotIn('run_id', {r[1] for r in db.execute('PRAGMA table_info(events)')})


if __name__ == '__main__':
    unittest.main()
