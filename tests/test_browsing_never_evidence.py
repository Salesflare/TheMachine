"""The owner's browser history (machine/kinds.py BROWSING) is read only in their own Search, Ask and Talk: a page or
search never becomes a to-do's evidence or a project's message, and one attached before is left out wherever a to-do's
or project's messages go further: a connected AI's get_todo (and its history), an agent's brief and card chat, and the
agent's Graph view. All data here is made up."""
import json
import urllib.parse

import graph
from machine.kinds import BROWSING_REFUSED
from machine.owner_error import OwnerError
from machine.store import review_saves
from test_ai_access import ACCOUNTS, CLAUDE, Base, a, pkce

BROWSER = {'id': 'browser', 'service': 'browser', 'transport': 'extension', 'boundary': 'personal:browser'}
PAGE_TITLE = 'Private page about a health worry'


class BrowsingNeverEvidence(Base):
    def setUp(self):
        super().setUp()
        self.app.config['accounts'] = [*[dict(x) for x in ACCOUNTS], dict(BROWSER)]
        self.store.commit_page('browser', {}, [
            {'account_id': 'browser', 'source_id': 'v1', 'kind': 'browser.visit', 'occurred_at': a.now(), 'title': PAGE_TITLE,
             'body': 'https://health.example/worry', 'metadata': {'from_me': True}, 'deleted': False, 'reviewed': True},
            {'account_id': 'browser', 'source_id': 's1', 'kind': 'browser.search', 'occurred_at': a.now(), 'title': 'private search words',
             'body': '', 'metadata': {'from_me': True, 'engine': 'Google'}, 'deleted': False, 'reviewed': True}])
        with self.db() as db:
            ids = {r['source_id']: r['id'] for r in db.execute('SELECT id,source_id FROM events')}
        self.mail, self.page, self.search = ids['w1'], ids['v1'], ids['s1']

    def attached(self):
        """The work to-do with the page attached as it may have been before this rule: an existing reference."""
        with self.db() as db:
            db.execute('UPDATE suggestions SET event_ids=? WHERE id=?', (json.dumps([self.page, self.mail, self.search]), self.work_card))

    # ---- never saved

    def test_a_to_do_never_takes_browsing_as_evidence(self):
        for ids in ([self.page], [self.mail, self.search]):
            with self.assertRaises(OwnerError) as caught:
                self.store.suggest(f'w:new{ids[-1]}', 'Look into it', 'Something to check.', ids, when='now', work=True)
            self.assertEqual(str(caught.exception), BROWSING_REFUSED)
        with self.db() as db:  # the review's save checks it first, with what to change
            with self.assertRaises(ValueError) as caught:
                review_saves.ready(db, {'title': 'Look into it', 'body': 'Something to check.', 'event_ids': [self.mail, self.page]})
            self.assertEqual(str(caught.exception), BROWSING_REFUSED)
            self.assertTrue(review_saves.ready(db, {'title': 'Look into it', 'body': 'Something to check.', 'event_ids': [self.mail]})['dedupe_key'])

    def test_a_project_never_takes_browsing(self):
        for args in ({'project': 'Health plan', 'event_ids': [self.mail, self.page]},
                     {'split': [{'project': 'Health plan', 'event_ids': [self.mail]}, {'project': 'Other', 'event_ids': [self.search]}]}):
            with self.assertRaises(OwnerError) as caught:
                self.app.graph_action(args)
            self.assertEqual(str(caught.exception), BROWSING_REFUSED)
        with self.db() as db:
            self.assertEqual(db.execute('SELECT count(*) FROM event_projects').fetchone()[0], 0)
            graph.label(db, [self.mail, self.page, self.search], 'Health plan', 'review', a.now())  # any other path: only the mail
            self.assertEqual([r[0] for r in db.execute('SELECT event_id FROM event_projects')], [self.mail])

    # ---- one attached before: left out where it goes further

    def test_the_agents_graph_view_leaves_browsing_out(self):
        lines = self.app.graph_event_lines([self.mail, self.page, self.search])
        self.assertEqual([line.split(' ', 1)[0] for line in lines], [str(self.mail)])
        self.assertNotIn(PAGE_TITLE, ' '.join(lines))

    def test_an_agents_brief_and_card_chat_leave_browsing_out(self):
        self.attached()
        self.assertEqual([v['event_id'] for v in self.store.originals(self.work_card)], [self.mail])
        parts = self.app.agent_card(self.work_card)
        self.assertNotIn(PAGE_TITLE, json.dumps(parts, default=str))
        self.assertNotIn('private search words', json.dumps(parts, default=str))
        with self.db() as db:
            told = json.dumps(self.app.card_chat_service(db, self.work_card), default=str)
        self.assertNotIn(PAGE_TITLE, told)
        self.assertNotIn('private search words', told)

    def joined(self, messages=True):
        _, client = self.register()
        verifier, challenge = pkce()
        form = {'client_id': client['client_id'], 'redirect_uri': CLAUDE, 'state': 'st', 'code_challenge': challenge, 'scope': 'read',
                'level': 'read', 'area': 'both', 'expiry': '30d', 'choice': 'connect', **({'messages': 'on'} if messages else {})}
        code = urllib.parse.parse_qs(urllib.parse.urlsplit(self.app.ai_consent_post(form)).query)['code'][0]
        _, tokens = self.token({'grant_type': 'authorization_code', 'code': code, 'redirect_uri': CLAUDE,
                                'client_id': client['client_id'], 'code_verifier': verifier})
        return tokens['access_token']

    def test_a_connected_ai_never_gets_browsing_from_a_to_do(self):
        self.attached()
        error, out = self.tool(self.joined(), 'get_todo', id=self.work_card, history=True)
        self.assertFalse(error, out)
        self.assertEqual([s['kind'] for s in out['sources']], ['gmail.message'])  # not even as a kind and a time
        said = json.dumps(out)
        self.assertNotIn(PAGE_TITLE, said)
        self.assertNotIn('private search words', said)
        self.assertNotIn('browser.', said)


if __name__ == '__main__':
    import unittest
    unittest.main()
