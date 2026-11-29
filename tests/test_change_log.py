"""Log before overwrite (change_log.py): a write that replaces a role, an organization, a relation, a merge, a name, a
fact or the owner's details keeps what was there first, in `changes`, with who changed it, why, the evidence the old
and new value rested on and, inside a run, the run and try. A value written where none was, or the same value again
from the same writer, keeps nothing. A temporary store with made-up data, no model call, no send."""
import json
from pathlib import Path
import tempfile
import unittest

import change_log
import enrichment
import graph
import machine.main as machine_main
from machine.store.review import REVIEW_SESSION_PREFIX
import run_record
import run_stamp
import timeutil

ANN, LEE = 'email:ann@example.com', 'email:lee@example.com'
RUN = 'c' * 32


class ChangeLogTests(unittest.TestCase):
    def setUp(self):
        temp = tempfile.TemporaryDirectory()
        self.addCleanup(temp.cleanup)
        self.store = machine_main.Store(Path(temp.name) / 'events.sqlite')
        self.store.commit_page('work', {}, [{'account_id': 'work', 'source_id': 'one', 'kind': 'gmail.message', 'occurred_at': timeutil.now(),
                                             'title': 'Intro', 'body': 'Ann is our new Head of Sales at Example Corp.', 'metadata': {}, 'deleted': False}])
        with self.store.connect() as db:
            for node, name in ((ANN, 'Ann Example'), (LEE, 'Lee Example')):
                db.execute("INSERT INTO graph_nodes(id,kind,name,strength,last_at,signals,info) VALUES(?,'person',?,1,?,3,?)",
                           (node, name, timeutil.now(), json.dumps({'identifiers': [node]})))
            db.execute('INSERT INTO graph_events(node_id,event_id,at,direct) VALUES(?,1,?,1)', (ANN, timeutil.now()))

    def changes(self, table=None):
        with self.store.connect() as db:
            return change_log.history(db, [ANN, LEE], table)

    def test_replacing_a_role_twice_keeps_two_changes(self):
        with self.store.connect() as db:
            graph.set_role(db, ANN, 'Sales', 'owner', timeutil.now())  # where none was: nothing to keep
            graph.set_role(db, ANN, 'Head of Sales', 'owner', timeutil.now())
            graph.set_role(db, ANN, 'VP Sales', 'owner', timeutil.now())
            graph.set_role(db, ANN, 'VP Sales', 'owner', timeutil.now())  # the same again: no change
        rows = self.changes('person_roles')
        self.assertEqual([(r['old'], r['new'], r['actor'], r['why'], r['field']) for r in rows],
                         [('Sales', 'Head of Sales', 'owner', 'set', 'role'), ('Head of Sales', 'VP Sales', 'owner', 'set', 'role')])
        self.assertEqual(json.loads(rows[0]['old_row'])['source'], 'owner')

    def test_a_reviews_role_confirmed_and_then_cleared_by_the_owner(self):
        with self.store.connect() as db:
            graph.set_role(db, ANN, 'Head of Sales', 'review', timeutil.now(), 1, 'our new Head of Sales')
            graph.set_role(db, ANN, 'Head of Sales', 'review', timeutil.now(), 1)  # read again: no change
            graph.set_role(db, ANN, 'Head of Sales', 'owner', timeutil.now())  # the owner's ✓
            graph.set_role(db, ANN, '', 'owner', timeutil.now())
        rows = self.changes('person_roles')
        self.assertEqual([(r['old'], r['new'], r['actor'], r['why'], r['old_event_id']) for r in rows],
                         [('Head of Sales', 'Head of Sales', 'owner', 'confirmed', 1), ('Head of Sales', '', 'owner', 'cleared', 1)])
        self.assertEqual(json.loads(rows[0]['old_row'])['quote'], 'our new Head of Sales')  # the old value's evidence is kept with it

    def test_organization_relation_merge_name_and_details(self):
        now = timeutil.now()
        with self.store.connect() as db:
            graph.set_org(db, ANN, 'Example Corp', 'agent', now, 1, 'Head of Sales at Example Corp')
            graph.set_org(db, ANN, 'Other Corp', 'owner', now)
            graph.relate(db, ANN, LEE, 'colleague of', 'owner', now)
            graph.relate(db, ANN, LEE, 'manager of', 'owner', now)
            graph.rename(db, ANN, 'Ann E.', now)
            graph.rename(db, ANN, '', now)
            graph.person_edit(db, ANN, {'location': 'Ghent'}, now)
            graph.person_edit(db, ANN, {'location': 'Antwerp'}, now)
        got = {(r['tbl'], r['old'], r['new'], r['why']) for r in self.changes()}
        self.assertIn(('person_orgs', 'Example Corp', 'Other Corp', 'set'), got)
        self.assertIn(('graph_relations', 'colleague of', 'manager of', 'set'), got)
        self.assertIn(('graph_names', 'Ann E.', None, 'cleared'), got)
        edits = [r for r in self.changes('person_edits')]
        self.assertEqual(len(edits), 1)
        self.assertEqual((json.loads(edits[0]['old'])['location'], json.loads(edits[0]['new'])['location']), ('Ghent', 'Antwerp'))
        org = next(r for r in self.changes('person_orgs'))
        self.assertEqual((org['old_event_id'], org['event_id']), (1, None))

    def test_a_merge_undone_is_kept(self):
        with self.store.connect() as db:
            graph.merge(db, ANN, LEE, False, timeutil.now(), 'owner')  # kept apart
            graph.merge(db, ANN, LEE, True, timeutil.now(), 'owner')  # then the same
        rows = self.changes('graph_merges')
        self.assertEqual([(r['old'], r['new'], r['node_id'], r['other_id']) for r in rows], [('0', '1', min(ANN, LEE), max(ANN, LEE))])

    def test_a_connectors_fact_replaced_and_cleared(self):
        with self.store.connect() as db:
            enrichment.offer_facts(db, [([ANN], {'title': 'Sales lead'}, 1)], 'slack', timeutil.now())
            enrichment.offer_facts(db, [([ANN], {'title': 'Sales lead'}, 1)], 'slack', timeutil.now())  # seen again: no change
            enrichment.offer_facts(db, [([ANN], {'title': 'Head of Sales'}, 1)], 'slack', timeutil.now())
            enrichment.offer_facts(db, [([ANN], {'title': ''}, 1)], 'slack', timeutil.now())
        rows = self.changes('person_facts')
        self.assertEqual([(r['field'], r['old'], r['new'], r['actor'], r['why']) for r in rows],
                         [('title', 'Sales lead', 'Head of Sales', 'slack', 'set'), ('title', 'Head of Sales', None, 'slack', 'cleared')])

    def test_inside_a_run_the_change_names_it(self):
        with self.store.connect() as db:
            run_record.open_run(db, RUN, 'review', timeutil.now(), REVIEW_SESSION_PREFIX + RUN, 'release-test')
            run_record.open_attempt(db, RUN, timeutil.now(), {'provider': 'openai', 'model': 'gpt-made-up'})
            graph.set_role(db, ANN, 'Sales', 'review', timeutil.now())
        with run_stamp.bound({'_session': REVIEW_SESSION_PREFIX + RUN}), self.store.connect() as db:
            graph.set_role(db, ANN, 'Head of Sales', 'review', timeutil.now(), 1, 'our new Head of Sales')
        with self.store.connect() as db:
            graph.set_role(db, ANN, 'VP Sales', 'owner', timeutil.now())  # the owner's own: no run
        self.assertEqual([(r['run_id'], r['run_attempt']) for r in self.changes('person_roles')], [(RUN, 1), (None, None)])

    def test_the_owner_role_stays_and_nothing_is_kept(self):
        with self.store.connect() as db:
            graph.set_role(db, ANN, 'Head of Sales', 'owner', timeutil.now())
            graph.set_role(db, ANN, 'Intern', 'review', timeutil.now(), 1)  # the owner's word stays: nothing replaced
        self.assertEqual(self.changes(), [])


if __name__ == '__main__':
    unittest.main()
