"""The owner's browser history (machine/kinds.py BROWSING) can be private context, never a to-do's evidence,
a result's, a project's message, a stage move's, a relation's or a Graph link. One
place holds it (machine/store/browsing_refs.py): readers drop it by the event's kind, writers are refused, and triggers
keep it out of the tables that hold one event id. All data is made up."""
import json
import re
import sqlite3
import urllib.parse
from unittest.mock import patch

from machine.graph import core as graph
from machine.projects import success as project_success
from machine.app import prep_reads, preparation
from machine.kinds import BROWSING_REFUSED
from machine.owner_error import OwnerError
from machine.store import browsing_refs, done_checks, result_checks, review_saves, views
from machine.text import encoded
from test_ai_access import ACCOUNTS, CLAUDE, Base, a, pkce

BROWSER = {'id': 'browser', 'service': 'browser', 'transport': 'extension', 'boundary': 'personal:browser'}
PAGE_TITLE = 'Private page about a health worry'
PAGE_URL = 'https://health.example/worry?q=private'
WORDS = 'private search words'


class Browsing(Base):
    def setUp(self):
        super().setUp()
        self.app.config['accounts'] = [*[dict(x) for x in ACCOUNTS], dict(BROWSER)]
        meta = {'source_url': PAGE_URL, 'host': 'health.example', 'from_me': True, 'synced': False}
        self.store.commit_page('browser', {}, [
            {'account_id': 'browser', 'source_id': 'v1', 'kind': 'browser.visit', 'occurred_at': a.now(), 'title': PAGE_TITLE,
             'body': PAGE_URL, 'metadata': meta, 'deleted': False, 'reviewed': True},
            {'account_id': 'browser', 'source_id': 's1', 'kind': 'browser.search', 'occurred_at': a.now(), 'title': WORDS,
             'body': '', 'metadata': {**meta, 'source_url': 'https://www.google.com/search?q=private+search+words'}, 'deleted': False,
             'reviewed': True}])
        with self.db() as db:
            ids = {r['source_id']: r['id'] for r in db.execute('SELECT id,source_id FROM events')}
        self.mail, self.page, self.search = ids['w1'], ids['v1'], ids['s1']
        self.browsing = [self.page, self.search]

    def leaks(self, value):
        said = json.dumps(value, default=str)
        return [w for w in (PAGE_TITLE, 'health.example', WORDS, 'private+search', 'browser.') if w in said]


class NeverWritten(Browsing):
    def test_a_to_do_or_a_result_never_rests_on_browsing(self):
        for ids in ([self.page], [self.mail, self.search]):
            with self.assertRaises(OwnerError) as caught:
                self.store.suggest(f'w:new{ids[-1]}', 'Look into it', 'Something to check.', ids, when='now', work=True)
            self.assertEqual(str(caught.exception), BROWSING_REFUSED)
        with self.db() as db:  # the review's save says it first, with what to change
            with self.assertRaises(ValueError) as caught:
                review_saves.ready(db, {'title': 'Look into it', 'body': 'Something to check.', 'event_ids': [self.mail, self.page]})
            self.assertEqual(str(caught.exception), BROWSING_REFUSED)
            self.assertTrue(review_saves.ready(db, {'title': 'Look into it', 'body': 'Something to check.', 'event_ids': [self.mail]})['dedupe_key'])
        for close in (self.store.looks_handled, self.store.bill_paid, self.store.plan_changed):  # every close path
            for ids in ([self.mail, self.search], [self.mail, float(self.page)]):  # 12.0 is event 12 too
                with self.assertRaises(OwnerError, msg=close.__name__):
                    close(self.work_card, 'Sam signed it already', ids)
        with self.assertRaises(OwnerError):
            self.store.suggest('w:decimal', 'Look into it', 'Something to check.', [self.mail, f'{self.page}'], when='now', work=True)
        with self.db() as db:  # a result waiting to be checked keeps only the messages
            row = db.execute('SELECT * FROM suggestions WHERE id=?', (self.work_card,)).fetchone()
            result_checks.request(db, row, 'message', 'It came', None, a.now(), [self.page, self.mail])
            check = json.loads(db.execute('SELECT result_check FROM suggestions WHERE id=?', (self.work_card,)).fetchone()[0])
        self.assertEqual(check['event_ids'], [self.mail])

    def test_a_project_or_stage_never_takes_browsing(self):
        for args in ({'project': 'Health plan', 'event_ids': [self.mail, self.page]},
                     {'split': [{'project': 'Health plan', 'event_ids': [self.mail]}, {'project': 'Other', 'event_ids': [self.search]}]}):
            with self.assertRaises(OwnerError) as caught:
                self.app.graph_action(args)
            self.assertEqual(str(caught.exception), BROWSING_REFUSED)
        with self.db() as db:
            self.assertEqual(db.execute('SELECT count(*) FROM event_projects').fetchone()[0], 0)
            graph.label(db, [self.mail, *self.browsing], 'Health plan', 'review', a.now())  # any other path: only the mail
            self.assertEqual([r[0] for r in db.execute('SELECT event_id FROM event_projects')], [self.mail])
            db.execute("INSERT INTO boards(name,stages,source,created_at) VALUES(?,?,?,?)", ('Deals', json.dumps([{'name': 'Talking'}, {'name': 'Won'}]), 'owner', a.now()))
            with self.assertRaises(OwnerError):  # a board move resting on a search
                graph.set_stage(db, 'Health plan', 'Won', 'review', a.now(), board='Deals', stages=['Talking', 'Won'],
                                reason='They searched for it', event_id=self.search)
            db.executemany("INSERT INTO graph_nodes(id,kind,name,strength,signals,info) VALUES(?,'person',?,1,1,'{}')", [('person:x', 'Sam'), ('person:y', 'Kim')])
            with self.assertRaises(ValueError) as caught:  # a relation resting on a page
                graph.relate(db, 'person:x', 'person:y', 'sister of', 'review', a.now(), event_id=self.page)
            self.assertEqual(str(caught.exception), BROWSING_REFUSED)

    def test_the_store_itself_never_keeps_one_whoever_writes(self):
        """Every table that keeps a message as a link or evidence, written in plain SQL: links are left out, evidence
        lists, moves, stages and relations are refused."""
        with self.db() as db:
            pid = graph.label(db, [self.mail], 'Health plan', 'review', a.now())
            db.execute("INSERT INTO graph_nodes(id,kind,name,strength,signals,info) VALUES('person:x','person','Sam',1,1,'{}')")
            db.execute('INSERT INTO graph_events(node_id,event_id,at) VALUES(?,?,?)', ('person:x', self.page, a.now()))
            db.execute('INSERT INTO graph_history_events(node_id,event_id,at) VALUES(?,?,?)', ('person:x', self.search, a.now()))
            db.execute('INSERT INTO event_projects(event_id,project_id,source,created_at) VALUES(?,?,?,?)', (self.page, pid, 'x', a.now()))
            db.execute('INSERT INTO proposal_evidence(proposal_id,suggestion_id,revision,event_id) VALUES(?,?,?,?)', ('p1', self.work_card, 1, self.page))
            for table in ('graph_events', 'graph_history_events', 'proposal_evidence'):
                self.assertEqual(db.execute(f'SELECT count(*) FROM {table} WHERE event_id IN (?,?)', self.browsing).fetchone()[0], 0, table)
            self.assertEqual(db.execute('SELECT count(*) FROM event_projects WHERE event_id=?', (self.page,)).fetchone()[0], 0)
            db.execute("INSERT INTO graph_nodes(id,kind,name,strength,signals,info) VALUES('person:y','person','Kim',1,1,'{}')")
            for sql, args in (('UPDATE suggestions SET event_ids=? WHERE id=?', (json.dumps([self.mail, f'{self.page}.0']), self.work_card)),
                              ('INSERT INTO graph_relations(a,b,relation,source,event_id,created_at) VALUES(?,?,?,?,?,?)',
                               ('person:x', 'person:y', 'sister of', 'review', self.page, a.now())),
                              ('INSERT INTO project_moves(project_id,stage,event_id,source,at,created_at) VALUES(?,?,?,?,?,?)',
                               (pid, 'Won', self.search, 'review', a.now(), a.now())),
                              ('UPDATE projects SET stage_event_id=? WHERE id=?', (self.page, pid))):
                with self.assertRaises(sqlite3.IntegrityError, msg=sql) as caught:
                    db.execute(sql, args)
                self.assertIn('browser history', str(caught.exception))


class KeptBefore(Browsing):
    """A Machine from before the rule: references attached the old way, in every id form SQLite reads as the same event
    (42, "42", 42.0), and no cleanup: every reader drops them by kind."""

    def setUp(self):
        super().setUp()
        with self.db() as db:
            for (name,) in db.execute("SELECT name FROM sqlite_master WHERE type='trigger' AND name LIKE 'browsing_never_%'").fetchall():
                db.execute(f'DROP TRIGGER {name}')
            refs = [str(self.page), self.mail, float(self.search)]
            db.execute('UPDATE suggestions SET event_ids=? WHERE id=?', (json.dumps(refs), self.work_card))
            check = {'source': 'message', 'reason': 'It came', 'decision_id': None, 'at': a.now(), 'episode': ':', 'attempts': 0,
                     'event_ids': refs, 'url': None, 'came': None}
            db.execute('UPDATE suggestions SET result_check=? WHERE id=?', (encoded(check), self.work_card))
            pid = graph.label(db, [self.mail], 'Health plan', 'review', a.now())
            db.executemany('INSERT INTO event_projects(event_id,project_id,source,created_at) VALUES(?,?,?,?)',
                           [(e, pid, 'review', a.now()) for e in self.browsing])
            db.execute("INSERT INTO graph_nodes(id,kind,name,strength,signals,info) VALUES('person:x','person','Sam',1,1,'{}')")
            db.executemany('INSERT INTO graph_events(node_id,event_id,at) VALUES(?,?,?)', [('person:x', e, a.now()) for e in (self.mail, *self.browsing)])
            proposal = db.execute('SELECT proposal_id FROM proposal_evidence WHERE suggestion_id=?', (self.work_card,)).fetchone()[0]
            db.execute('INSERT INTO proposal_evidence(proposal_id,suggestion_id,revision,event_id) VALUES(?,?,?,?)',
                       (proposal, self.work_card, 1, self.search))
            db.execute('UPDATE projects SET stage=?,stage_event_id=?,next_step_event_id=? WHERE id=?', ('Talking', self.search, self.page, pid))
        with patch.object(a.Store, 'record_error') as recorded:
            self.store = a.Store(self.store.path)
        self.recorded = recorded.call_args_list
        self.app.store = self.store

    def test_the_next_start_reports_it_counts_only(self):
        with self.db() as db:
            left = browsing_refs.legacy(db)
        self.assertEqual(left, 2 + 2 + 2 + 1 + 1)  # the to-do's list ("12" and 12.0), links, graph events, kept version, the project
        self.assertEqual([c.args[:3] for c in self.recorded], [('service', 'OwnerError', f'legacy browsing references: {left}')])

    def test_the_count_at_each_start_never_reads_all_messages(self):
        plans, texts = [], []
        with self.db() as db:
            db.set_trace_callback(texts.append)
            browsing_refs.legacy(db)
            db.set_trace_callback(None)
            counts = [sql for sql in texts if 'count(*)' in sql]
            for sql in counts:
                plans += [r[3] for r in db.execute('EXPLAIN QUERY PLAN ' + sql)]
        self.assertEqual(len(counts), len(browsing_refs.LEGACY) + 1)
        reads = [p for p in plans if re.match(r'(SCAN|SEARCH) events\b', p)]
        self.assertGreaterEqual(len(reads), len(counts))
        self.assertEqual([p for p in reads if 'events_browsing' not in p and 'PRIMARY KEY' not in p], [])

    def test_without_browsing_history_a_start_reads_no_table_for_the_count(self):
        texts = []
        with self.db() as db:
            db.execute('DELETE FROM events WHERE id IN (SELECT value FROM json_each(?))', (json.dumps([self.search, self.page, *self.browsing]),))
            self.assertEqual(db.execute(browsing_refs._B).fetchall(), [])
            db.set_trace_callback(texts.append)
            self.assertEqual(browsing_refs.legacy(db), 0)
            db.set_trace_callback(None)
            self.assertEqual([sql for sql in texts if 'count(*)' in sql], [])
            self.assertEqual(sum(db.execute(sql).fetchone()[0] for sql in browsing_refs.LEGACY.values()), 0)  # and that is what counting gives

    def test_a_later_update_drops_it_and_still_refuses_a_new_one(self):
        self.store.suggest('w:again', 'Send the contract', 'Sam asked again.', [self.mail], when='now', work=True, match=True, card_id=self.work_card)
        with self.db() as db:
            self.assertEqual(json.loads(db.execute('SELECT event_ids FROM suggestions WHERE id=?', (self.work_card,)).fetchone()[0]), [self.mail])
        with self.assertRaises(OwnerError):
            self.store.suggest('w:task', 'Send the contract', 'Sam asked again.', [self.mail, self.page], when='now', work=True, match=True, card_id=self.work_card)

    def test_no_page_from_browsing_is_opened_as_proof(self):
        opened = []
        with self.assertRaises(OwnerError):
            project_success.check_links(self.store.connect, self.app.config['accounts'], [{'url': PAGE_URL, 'event_id': self.page}], fetch=opened.append)
        self.assertEqual(opened, [])
        with self.db() as db:
            self.assertFalse(done_checks.in_evidence(PAGE_URL, done_checks.evidence_texts(db, self.work_card)))

    def test_nothing_stored_is_rewritten(self):
        with self.db() as db:
            self.assertEqual(len(json.loads(db.execute('SELECT event_ids FROM suggestions WHERE id=?', (self.work_card,)).fetchone()[0])), 3)
            self.assertEqual(db.execute('SELECT count(*) FROM event_projects WHERE event_id IN (?,?)', self.browsing).fetchone()[0], 2)
            self.assertEqual(sorted(r[0] for r in db.execute("SELECT name FROM sqlite_master WHERE type='trigger' AND name LIKE 'browsing_never_%'")),
                             sorted(browsing_refs.TRIGGER_NAMES))
            self.assertEqual(browsing_refs.kept(db, [str(self.page), self.mail, float(self.search)]), [self.mail])

    def joined(self):
        _, client = self.register()
        verifier, challenge = pkce()
        form = {'client_id': client['client_id'], 'redirect_uri': CLAUDE, 'state': 'st', 'code_challenge': challenge, 'scope': 'read',
                'level': 'read', 'area': 'both', 'expiry': '30d', 'choice': 'connect', 'messages': 'on'}
        code = urllib.parse.parse_qs(urllib.parse.urlsplit(self.app.ai_consent_post(form)).query)['code'][0]
        _, tokens = self.token({'grant_type': 'authorization_code', 'code': code, 'redirect_uri': CLAUDE,
                                'client_id': client['client_id'], 'code_verifier': verifier})
        return tokens['access_token']

    def test_every_reader_gets_none_of_it(self):
        found = {}
        found['agent brief'] = self.app.agent_card(self.work_card)
        found['card sources'] = self.store.originals(self.work_card)
        with self.db() as db:
            found['card chat'] = self.app.card_chat_service(db, self.work_card)
            found['preparation'] = prep_reads.review_brief(db, self.work_card)
        found['preparation inline'] = prep_reads.inline_block(self.app, self.work_card)  # its messages whole, never a visit
        self.assertIn('Read for you already', found['preparation inline'][0])
        with self.db() as db:
            found['preparation sources'] = preparation.card_sources(db, self.work_card)
            db.execute("UPDATE suggestions SET status='waiting',done_when='Signed' WHERE id=?", (self.work_card,))
            found['result check'] = result_checks.claim(db, a.now(), limit=5)
        found['graph view'] = self.app.graph_event_lines([self.mail, *self.browsing])
        with self.db() as db:
            card = dict(db.execute('SELECT * FROM suggestions WHERE id=?', (self.work_card,)).fetchone())
            found['card result'] = self.store.suggestion_result(dict(card), db)  # single and batched
            found['card result, batched'] = self.store.suggestion_result(dict(card), db, views.card_reads(db, [card]))
        error, found['connected AI'] = self.tool(self.joined(), 'get_todo', id=self.work_card, history=True)
        self.assertFalse(error, found['connected AI'])
        for reader, value in found.items():
            self.assertEqual(self.leaks(value), [], reader)
        self.assertNotIn(PAGE_URL, json.dumps(found['agent brief'], default=str))
        self.assertEqual(found['card result']['original_urls'], found['card result, batched']['original_urls'])
        self.assertEqual([s['kind'] for s in found['connected AI']['sources']], ['gmail.message'])
        self.assertEqual(found['preparation sources'], [(self.mail, 'w')])


if __name__ == '__main__':
    import unittest
    unittest.main()
