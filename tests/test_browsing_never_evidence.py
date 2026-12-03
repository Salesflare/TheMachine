"""The owner's browser history (machine/kinds.py BROWSING) is read only in their own Search, Ask and Talk: a page or
search is never a to-do's evidence, a result's, a project's message, a stage move's or a Graph link. One place holds
it (machine/store/browsing_refs.py): its checks for a writer's own words, triggers on every table and list that keeps
such a reference, and a one-time cleanup of what was kept before, after a copy of the database. All data is made up."""
import json
import sqlite3
import urllib.parse

import graph
from machine.app import prep_reads, preparation
from machine.kinds import BROWSING_REFUSED
from machine.owner_error import OwnerError
from machine.store import browsing_refs, result_checks, review_saves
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
        with self.assertRaises(OwnerError):
            self.store.looks_handled(self.work_card, 'Sam signed it already', [self.mail, self.search])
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

    def test_the_store_itself_never_keeps_one_whoever_writes(self):
        """Every table and list that keeps a message as evidence or a link, written in plain SQL: links are left out,
        evidence lists and moves are refused."""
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
            for sql, args in (('UPDATE suggestions SET event_ids=? WHERE id=?', (json.dumps([self.mail, self.page]), self.work_card)),
                              ('INSERT INTO project_moves(project_id,stage,event_id,source,at,created_at) VALUES(?,?,?,?,?,?)',
                               (pid, 'Won', self.search, 'review', a.now(), a.now())),
                              ('UPDATE projects SET stage_event_id=? WHERE id=?', (self.page, pid))):
                with self.assertRaises(sqlite3.IntegrityError, msg=sql) as caught:
                    db.execute(sql, args)
                self.assertIn('browser history', str(caught.exception))


class KeptBefore(Browsing):
    """A Machine from before the rule: every kind of reference attached the old way, then the store starts again."""

    def setUp(self):
        super().setUp()
        with self.db() as db:
            for (name,) in db.execute("SELECT name FROM sqlite_master WHERE type='trigger' AND name LIKE 'browsing_never_%'").fetchall():
                db.execute(f'DROP TRIGGER {name}')
            db.execute("DELETE FROM store_fixes WHERE name='browsing-unlinked'")
            refs = [self.page, self.mail, self.search]
            db.execute('UPDATE suggestions SET event_ids=? WHERE id=?', (json.dumps(refs), self.work_card))
            check = {'source': 'message', 'reason': 'It came', 'decision_id': None, 'at': a.now(), 'episode': ':', 'attempts': 0,
                     'event_ids': refs, 'url': None, 'came': None}
            db.execute('UPDATE suggestions SET result_check=? WHERE id=?', (encoded(check), self.work_card))
            pid = graph.label(db, [self.mail], 'Health plan', 'review', a.now())
            db.executemany('INSERT INTO event_projects(event_id,project_id,source,created_at) VALUES(?,?,?,?)',
                           [(e, pid, 'review', a.now()) for e in self.browsing])
            db.execute("INSERT INTO graph_nodes(id,kind,name,strength,signals,info) VALUES('person:x','person','Sam',1,1,'{}')")
            db.executemany('INSERT INTO graph_events(node_id,event_id,at) VALUES(?,?,?)', [('person:x', e, a.now()) for e in refs])
            db.executemany('INSERT INTO graph_history_events(node_id,event_id,at) VALUES(?,?,?)', [('person:x', e, a.now()) for e in self.browsing])
            proposal = db.execute('SELECT proposal_id FROM proposal_evidence WHERE suggestion_id=?', (self.work_card,)).fetchone()[0]
            db.execute('INSERT INTO proposal_evidence(proposal_id,suggestion_id,revision,event_id) VALUES(?,?,?,?)',
                       (proposal, self.work_card, 1, self.search))
            db.execute('INSERT INTO project_moves(project_id,stage,reason,event_id,source,at,created_at) VALUES(?,?,?,?,?,?,?)',
                       (pid, 'Talking', 'They searched for ' + WORDS, self.search, 'review', a.now(), a.now()))
            db.execute('UPDATE projects SET stage=?,stage_event_id=?,stage_reason=?,next_step_event_id=? WHERE id=?',
                       ('Talking', self.search, 'They searched for ' + WORDS, self.page, pid))
            self.assertTrue(browsing_refs.found(db))
        self.proposal, self.project = proposal, pid
        self.store = a.Store(self.store.path)  # the next start: the cleanup runs once, after a copy
        self.app.store = self.store

    def test_the_cleanup_copies_first_and_leaves_no_reference(self):
        copies = list(self.store.path.parent.glob(self.store.path.name + '.before-browsing-unlinked-*'))
        self.assertEqual(len(copies), 1)
        with self.db() as db:
            self.assertEqual(browsing_refs.found(db), {})
            self.assertEqual(json.loads(db.execute('SELECT event_ids FROM suggestions WHERE id=?', (self.work_card,)).fetchone()[0]), [self.mail])
            move = db.execute('SELECT stage,reason,event_id FROM project_moves WHERE project_id=?', (self.project,)).fetchone()
            self.assertEqual(tuple(move), ('Talking', None, None))  # the stage stays; the search and its words go
            project = db.execute('SELECT stage,stage_reason,stage_event_id,next_step_event_id FROM projects WHERE id=?', (self.project,)).fetchone()
            self.assertEqual(tuple(project), ('Talking', None, None, None))
            # what rested on it is redacted (proposals.py), so a kept version says no more
            self.assertEqual(db.execute('SELECT gap_state FROM proposal_revisions WHERE id=?', (self.proposal,)).fetchone()[0], 'redacted')
            self.assertEqual([r[0] for r in db.execute("SELECT name FROM sqlite_master WHERE type='trigger' AND name LIKE 'browsing_never_%' ORDER BY name")],
                             sorted(browsing_refs.TRIGGER_NAMES))
        self.assertEqual(a.Store(self.store.path).unlink_browsing(), {})  # once
        self.assertEqual(len(list(self.store.path.parent.glob(self.store.path.name + '.before-browsing-unlinked-*'))), 1)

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
            found['preparation sources'] = preparation.card_sources(db, self.work_card)
            found['graph links'] = {t: [r[0] for r in db.execute(f'SELECT event_id FROM {t}')]
                                    for t in ('event_projects', 'graph_events', 'graph_history_events')}
            db.execute("UPDATE suggestions SET status='waiting',done_when='Signed' WHERE id=?", (self.work_card,))
            found['result check'] = result_checks.claim(db, a.now(), limit=5)
        found['graph view'] = self.app.graph_event_lines([self.mail, *self.browsing])
        error, found['connected AI'] = self.tool(self.joined(), 'get_todo', id=self.work_card, history=True)
        self.assertFalse(error, found['connected AI'])
        for reader, value in found.items():
            self.assertEqual(self.leaks(value), [], reader)
        self.assertNotIn(PAGE_URL, json.dumps(found['agent brief'], default=str))
        self.assertEqual([s['kind'] for s in found['connected AI']['sources']], ['gmail.message'])
        self.assertEqual(found['preparation sources'], [(self.mail, 'w')])
        self.assertEqual(found['graph links'], {'event_projects': [self.mail], 'graph_events': [self.mail], 'graph_history_events': []})


if __name__ == '__main__':
    import unittest
    unittest.main()
