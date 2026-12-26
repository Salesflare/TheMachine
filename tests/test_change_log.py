"""Log before overwrite (machine/change_log.py): a write that replaces a role, an organization, a relation, a merge, a name, a
fact or the owner's details keeps what was there first, in `changes`, with who changed it, why, the evidence the old
and new value rested on and, inside a run, the run and try. A value written where none was, or the same value again
from the same writer, keeps nothing. A temporary store with made-up data, no model call, no send."""
import json
from pathlib import Path
import tempfile
import unittest

from machine import change_log
from machine.people import crm_fields
from machine.sources import enrichment
from machine.graph import core as graph
from machine.learning import loop as learning_loop
import machine.main as machine_main
from machine.store import facts, outcomes
from machine.store.review import REVIEW_SESSION_PREFIX
from machine.people import person_summary
from machine.runs import run_record
from machine.runs import run_stamp
from machine import timeutil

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


class OtherStoresTests(unittest.TestCase):
    """The stores beyond the Graph (change_log.COLUMNS and the rest of TABLES): a custom field, a voice, a person's
    summary, a to-do's done-when, a promise's date and note, a note's words. Each through its real writer."""
    setUp = ChangeLogTests.setUp

    def node(self, node):
        with self.store.connect() as db:
            return [(r['field'], r['old'], r['new'], r['actor'], r['why']) for r in change_log.history(db, [node])]

    def test_a_custom_field_set_changed_and_cleared(self):
        with self.store.connect() as db:
            field = crm_fields.save_field(db, {'kind': 'person', 'name': 'Budget', 'type': 'number'})['id']
            for value in ('100', '100', '250', ''):
                crm_fields.set_value(db, ANN, field, value, timeutil.now())
            crm_fields.set_value(db, ANN, field, '300', timeutil.now(), actor='ai')
        self.assertEqual(self.node(ANN), [(f'field:{field}', '100', '250', 'owner', 'set'), (f'field:{field}', '250', None, 'owner', 'cleared')])

    def test_a_voice_and_a_summary(self):
        self.store.save_voice('Email', 'Short and warm.', 'owner')
        self.store.save_voice('Email', 'Short and warm. Signs off with Cheers.', 'owner')
        self.store.save_voice('Email', '', 'owner')
        with self.store.connect() as db:
            person_summary.edit(db, ANN, ['Leads sales at Example Corp.'])
            person_summary.edit(db, ANN, ['Runs sales at Example Corp.'])
            person_summary.reset(db, ANN)
        self.assertEqual([(o, n, w) for _, o, n, _, w in self.node('voice:Email')],
                         [('Short and warm.', 'Short and warm. Signs off with Cheers.', 'set'), ('Short and warm. Signs off with Cheers.', None, 'cleared')])
        lines = [(json.loads(o)[0]['text'], n and json.loads(n)[0]['text']) for f, o, n, _, _ in self.node(ANN) if f == 'lines']
        self.assertEqual(lines, [('Leads sales at Example Corp.', 'Runs sales at Example Corp.'), ('Runs sales at Example Corp.', None)])

    def test_a_todos_done_when_a_promises_date_and_a_notes_words(self):
        now = timeutil.now()
        with self.store.connect() as db:
            db.execute("INSERT INTO suggestions(id,dedupe_key,title,body,event_ids,account_ids,created_at) VALUES('s1','k1','Send the quote','',?,?,?)",
                       ('[1]', '["work"]', now))
            outcomes.set_done_when(db, 's1', 'Quote sent', 'run')
            outcomes.set_done_when(db, 's1', 'Quote signed', 'run')
            promise = db.execute("INSERT INTO promises(direction,who,what,due,check_at,event_id,account_id,status,created_at,updated_at) "
                                 "VALUES('mine','Ann','send the quote','2026-12-01',?,1,'work','open',?,?)", (now, now, now)).lastrowid
            fact = db.execute("INSERT INTO facts(text,decision_id,created_at) VALUES('Quotes go out as PDF',?,?)", ('d1', now)).lastrowid
        self.store.update_promise({'id': promise, 'due': '2026-12-20'}, source='dashboard')
        self.store.edit_fact(fact, 'Quotes go out as a signed PDF')
        self.assertEqual(self.node('todo:s1'), [('done_when', 'Quote sent', 'Quote signed', 'run', 'set')])
        with self.store.connect() as db:
            todo = change_log.history(db, ['todo:s1'])[0]
            self.assertEqual(set(json.loads(todo['old_row'])), {'id', 'done_when', 'done_when_by', 'status'})  # not the to-do's words
        self.assertEqual(self.node(f'promise:{promise}'), [('due', '2026-12-01', '2026-12-20', 'owner', 'set')])
        self.assertEqual(self.node(f'fact:{fact}'), [('text', 'Quotes go out as PDF', 'Quotes go out as a signed PDF', 'owner', 'set')])
        with self.store.connect() as db:  # a to-do that goes, by whichever road: its changes go the next night
            db.execute("DELETE FROM suggestions WHERE id='s1'")
            self.assertEqual(change_log.prune(db), 1)
            self.assertEqual(change_log.prune(db), 0)
        self.assertEqual(self.node('todo:s1'), [])
        self.assertEqual(len(self.node(f'fact:{fact}')), 1)

    def test_the_learning_writers_keep_what_they_replace(self):
        """A correction, a rewording, an Undo of a connected AI's fact, the one-time unquote, and the learning loop's
        own voice writes and their undos: each keeps the old words first."""
        now = timeutil.now()
        with self.store.connect() as db:
            fact = db.execute("INSERT INTO facts(text,decision_id,created_at) VALUES('Quotes go out as PDF','d1',?)", (now,)).lastrowid
            learning_loop.set_fact(db, fact, 'Quotes go out as a signed PDF', None, 'fix:1')
            self.assertTrue(facts.reword_fact(db, fact, 'Quotes go out as a signed PDF', 'Quotes are sent as a signed PDF'))
            self.assertFalse(facts.reword_fact(db, fact, 'Not what it says', 'Anything'))  # an edit since stays: nothing kept
            kept = facts.fact_state(db, fact)
            db.execute("UPDATE facts SET text='Quotes go by mail' WHERE id=?", (fact,))  # not a change: this test's own setup
            facts.fact_restore(db, kept)
            imported = db.execute("INSERT INTO facts(text,decision_id,created_at,kind,source) VALUES('\"Ann prefers calls\"','import:x:1',?,'fact','import:x')",
                                  (now,)).lastrowid
        self.store.imports_unquoted_once()
        self.assertEqual(self.node(f'fact:{fact}'), [
            ('text', 'Quotes go out as PDF', 'Quotes go out as a signed PDF', 'owner', 'set'),
            ('text', 'Quotes go out as a signed PDF', 'Quotes are sent as a signed PDF', 'notes_people', 'set'),
            ('text', 'Quotes go by mail', 'Quotes are sent as a signed PDF', 'owner', 'undo')])
        self.assertEqual(self.node(f'fact:{imported}'), [('text', '"Ann prefers calls"', 'Ann prefers calls', 'import', 'set')])

        with self.store.connect() as db:  # the loop's voice change, put back by its Undo
            db.execute("INSERT INTO voices(channel,text,source,ref,updated_at) VALUES('Email','Short.','learned','tune:r0',?)", (now,))
            db.execute("INSERT INTO profile_runs(run_id,kind,status,started_at,updated_at,draft,evidence) VALUES('r1','tune','ok',?,?,?,'{}')",
                       (now, now, json.dumps({'changes': [{'kind': 'voice', 'channel': 'Email', 'text': 'Short and warm.', 'why': 'edits'}]})))
            self.assertEqual(learning_loop.apply(db, 'r1', lambda channel, text, current: (channel, text)), 1)
            change = db.execute("SELECT id FROM learning_changes WHERE run_id='r1'").fetchone()[0]
            learning_loop.undo(db, change)
            # a condensed voice taken back (unmerge_fact)
            db.execute("UPDATE voices SET text='Merged words.',ref='condense:1' WHERE channel='Email'")  # not a change: this test's own setup
            db.execute("INSERT INTO voice_merges(channel,previous,merged_text,merged_ref) VALUES('Email',?,'Merged words.','condense:1')",
                       (json.dumps({'text': 'Short.', 'source': 'learned', 'ref': 'tune:r0'}),))
            db.execute("INSERT INTO facts(text,decision_id,created_at,removed_at,merged_into) VALUES('Signs off with Cheers','d2',?,?,'voice:Email')", (now, now))
        self.store.unmerge_fact(channel='Email')
        self.assertEqual([(o, n, a, w) for _, o, n, a, w in self.node('voice:Email')],
                         [('Short.', 'Short and warm.', 'learned', 'set'), ('Short and warm.', 'Short.', 'owner', 'undo'),
                          ('Merged words.', 'Short.', 'owner', 'undo')])


class FixedSqlTests(unittest.TestCase):
    """row() and prune() run fixed statements: no table or column name is joined into SQL at run time."""

    def test_each_statement_matches_its_table(self):
        tables = {**change_log.TABLES, **change_log.COLUMNS}
        self.assertEqual(set(change_log.ROW_SQL), set(tables))
        for table, (keys, _) in tables.items():
            self.assertEqual(change_log.ROW_SQL[table], f'SELECT * FROM {table} WHERE ' + ' AND '.join(k + '=?' for k in keys))
        self.assertEqual(set(change_log.PRUNE_SQL), set(change_log.RECORDS))
        for table, (records, column) in change_log.RECORDS.items():
            self.assertEqual(change_log.PRUNE_SQL[table], f"DELETE FROM changes WHERE tbl='{table}' AND substr(node_id,"
                             f"{len(change_log.PREFIX[table]) + 1}) NOT IN (SELECT CAST({column} AS TEXT) FROM {records})")

    def test_a_table_name_from_outside_never_reaches_sql(self):
        import sqlite3
        db = sqlite3.connect(':memory:')
        db.execute('CREATE TABLE voices(channel TEXT, text TEXT)')
        db.execute("INSERT INTO voices VALUES('Email','Short.')")
        self.assertEqual(change_log.row(db, 'voices', 'Email'), {'channel': 'Email', 'text': 'Short.'})
        for table in ('voices WHERE 1=1 --', 'sqlite_master', 'voices; DROP TABLE voices'):
            with self.assertRaises(KeyError):
                change_log.row(db, table, 'Email')
        self.assertEqual(db.execute('SELECT count(*) FROM voices').fetchone()[0], 1)


if __name__ == '__main__':
    unittest.main()
