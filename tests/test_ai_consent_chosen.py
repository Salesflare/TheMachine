"""The access chosen on the account's page with the trial (ai_access.approve_chosen, docs/ai-connections.md "Chosen on
the account's page"). Security-critical: the page skips its question only with the account's gate's word on this very
request (GATE_HEADER), on a hosted Machine, for the official Claude or ChatGPT's first connection here; nothing is
granted before the token exchange proves the choice with the account's PKCE verifier; a code works once; a late
exchange never undoes what the owner did meanwhile. Everything else gets the ordinary page, with its own defaults."""
import unittest
import urllib.parse

from machine import ai_access
from test_ai_access import Base, ISSUER, pkce

CALLBACK = ai_access.OFFICIAL_CALLBACK + 'claude'
RESOURCE = ISSUER + '/mcp'


class Chosen(Base):
    def setUp(self):
        super().setUp()
        self.app.config['manage_url'] = 'https://app.themachine.computer/setup'  # a hosted Machine
        _, self.client = self.register((CALLBACK,))
        self.verifier, self.challenge = pkce()

    def confirm(self, level='draft', area='both', expiry='1y', messages=False, verifier=None, client=None, challenge=None):
        return ai_access.consent_mac(verifier or self.verifier, client or self.client['client_id'], CALLBACK, challenge or self.challenge,
                                     RESOURCE, level, area, expiry, messages)

    def ask(self, level='draft', area='both', expiry='1y', messages=False, confirm=None, uri=CALLBACK, client=None, gate=True,
            challenge=None):
        """The consent page as the account sends a trial's choice to it; gate: the gate's word (True: on this confirm)."""
        confirm = confirm or self.confirm(level, area, expiry, messages, challenge=challenge)
        query = {'response_type': 'code', 'client_id': (client or self.client)['client_id'], 'redirect_uri': uri, 'state': 'pending1',
                 'code_challenge': challenge or self.challenge, 'code_challenge_method': 'S256', 'resource': RESOURCE, 'scope': 'read draft',
                 'level': level, 'area': area, 'expiry': expiry, 'confirm': confirm, **({'messages': 'on'} if messages else {})}
        return self.app.ai_consent_page(urllib.parse.urlencode(query), 'csrf', confirm if gate is True else gate or '')

    def exchange(self, where, verifier=None):
        code = urllib.parse.parse_qs(urllib.parse.urlsplit(where).query)['code'][0]
        return self.token({'grant_type': 'authorization_code', 'code': code, 'redirect_uri': CALLBACK,
                           'client_id': self.client['client_id'], 'code_verifier': verifier or self.verifier})

    def connections(self):
        with self.db() as db:
            return [dict(r) for r in db.execute('SELECT id, level, area, expires_at, messages FROM ai_connections')]

    def assert_ordinary(self, status, page, name=''):
        """The ordinary page with its own defaults, whatever the link said."""
        self.assertEqual(status, 200, name)
        self.assertIn('value="draft" checked', page, name)  # from the scope the AI asked for, as always
        self.assertIn('name="area" value="both" checked', page, name)
        self.assertIn('<option value="1y" selected>', page, name)
        self.assertNotIn('value="on" checked', page, name)

    def test_the_choice_needs_no_second_press_and_is_granted_at_the_token_exchange(self):
        status, where = self.ask(messages=True, area='work')
        self.assertEqual(status, 303)
        self.assertTrue(where.startswith(CALLBACK + '?'))
        self.assertEqual(self.connections(), [])  # nothing granted by the page itself
        status, tokens = self.exchange(where)
        self.assertEqual(status, 200, tokens)
        self.assertEqual(tokens['scope'], 'read draft')
        [made] = self.connections()
        self.assertEqual((made['level'], made['area'], made['messages']), ('draft', 'work', 1))
        self.assertGreater(made['expires_at'], ai_access.stamp(ai_access._now() + ai_access.dt.timedelta(days=360)))
        self.assertIn('Read & edit · Work only · 1 year · Messages: on', [r['detail'] for r in self.activity()])

    def test_without_the_gates_word_on_this_request_the_ordinary_page_asks(self):
        # an older account (no gate word), a forged or another request's word, a crafted link with Messages: all the
        # ordinary page, nothing of the link filled in
        cases = {'old account': '', 'other confirm': 'B' * 43, 'crafted Messages link': ''}
        for name, gate in cases.items():
            status, page = self.ask(level='read', area='personal', expiry='1d', messages=True, gate=gate)
            self.assert_ordinary(status, page, name)
        self.assertEqual(self.connections(), [])

    def test_a_choice_the_verifier_did_not_confirm_grants_nothing(self):
        # widened in the address (Read confirmed, Read & edit and Messages asked), the gate passing what it was given
        status, where = self.ask(level='draft', messages=True, confirm=self.confirm(level='read'))
        self.assertEqual(status, 303)
        status, answer = self.exchange(where)
        self.assertEqual((status, answer['error']), (400, 'invalid_grant'))
        self.assertEqual(self.connections(), [])
        # someone else's verifier, its own confirm: PKCE fails first, nothing granted either
        other, _ = pkce()
        status, where = self.ask(confirm=self.confirm(verifier=other))
        self.assertEqual(self.exchange(where, verifier=other)[0], 400)
        self.assertEqual(self.connections(), [])

    def test_only_a_first_connection_skips_the_question(self):
        status, where = self.ask(level='read')
        self.assertEqual(self.exchange(where)[0], 200)
        status, page = self.ask(level='draft', messages=True)  # the same AI again, its own choice: the owner decides
        self.assert_ordinary(status, page)
        self.assertEqual((self.connections()[0]['level'], self.connections()[0]['messages']), ('read', 0))

    def test_two_sign_ins_at_once_grant_only_the_first(self):
        v2, c2 = pkce()
        status, first = self.ask(level='read')
        self.assertEqual(status, 303)
        status, second = self.ask(level='draft', messages=True, challenge=c2,
                                  confirm=self.confirm('draft', messages=True, verifier=v2, challenge=c2))
        self.assertEqual(status, 303)
        self.assertEqual(self.exchange(first)[0], 200)
        status, answer = self.exchange(second, verifier=v2)
        self.assertEqual((status, answer['error']), (400, 'invalid_grant'))
        [made] = self.connections()
        self.assertEqual((made['level'], made['messages']), ('read', 0))

    def test_a_late_exchange_never_undoes_a_restriction(self):
        late_verifier, late_challenge = pkce()
        status, late = self.ask(level='draft', messages=True, challenge=late_challenge,
                                confirm=self.confirm('draft', messages=True, verifier=late_verifier, challenge=late_challenge))
        self.assertEqual(status, 303)
        status, now = self.ask(level='draft', messages=True)
        self.assertEqual(self.exchange(now)[0], 200)
        cid = self.connections()[0]['id']
        with self.db() as db:  # the owner narrows it, then turns it off
            ai_access.change(db, cid, level='read', messages=False)
        status, answer = self.exchange(late, verifier=late_verifier)
        self.assertEqual((status, answer['error']), (400, 'invalid_grant'))
        self.assertEqual((self.connections()[0]['level'], self.connections()[0]['messages']), ('read', 0))

    def test_a_code_waiting_when_the_owner_removes_the_ai_grants_nothing_after(self):
        late_verifier, late_challenge = pkce()
        _, late = self.ask(challenge=late_challenge, confirm=self.confirm(verifier=late_verifier, challenge=late_challenge))
        _, now = self.ask()
        self.assertEqual(self.exchange(now)[0], 200)
        with self.db() as db:
            ai_access.remove(db, self.connections()[0]['id'])
        self.assertEqual(self.connections(), [])
        with self.db() as db:  # the waiting code went with it (drop_chosen)
            self.assertIsNone(db.execute("SELECT 1 FROM ai_codes WHERE chosen IS NOT NULL AND used_at IS NULL").fetchone())
        status, answer = self.exchange(late, verifier=late_verifier)
        self.assertIn(status, (400, 401), answer)  # the code, and here its registration too, are gone
        self.assertEqual(self.connections(), [])

    def test_a_code_works_once(self):
        status, where = self.ask()
        self.assertEqual(self.exchange(where)[0], 200)
        status, answer = self.exchange(where)
        self.assertEqual((status, answer['error']), (400, 'invalid_grant'))

    def test_elsewhere_the_ordinary_page_asks(self):
        cases = {'self-hosted': {}, 'direct redirect': {'uri': 'https://claude.ai/api/mcp/auth_callback'},
                 'unverified AI': {'uri': ai_access.OFFICIAL_CALLBACK + 'other'}, 'malformed confirm': {'confirm': 'short'}}
        for name, over in cases.items():
            if name == 'self-hosted':
                self.app.config.pop('manage_url')
            uri = over.get('uri', CALLBACK)
            _, client = self.register((uri,))
            status, page = self.ask(level='read', expiry='7d', messages=True, client=client, **over)
            self.assert_ordinary(status, page, name)
            self.app.config['manage_url'] = 'https://app.themachine.computer/setup'
        self.assertEqual(self.connections(), [])

    def test_every_new_connection_starts_at_one_year(self):
        _, client = self.register()
        query = {'response_type': 'code', 'client_id': client['client_id'], 'redirect_uri': 'https://claude.ai/api/mcp/auth_callback',
                 'state': 's', 'code_challenge': self.challenge, 'code_challenge_method': 'S256'}
        page = self.app.ai_consent_page(urllib.parse.urlencode(query), 'csrf')[1]
        self.assertIn('<option value="1y" selected>', page)
        self.assertEqual(page.count(' selected>'), 1)
        self.assertNotIn('name="messages" value="on" checked', page)

    def test_the_mac_matches_the_accounts(self):
        """The same vector as the cloud's tests/test_connector_trial_access.py: both sides make `confirm` the same way."""
        self.assertEqual(ai_access.consent_mac('v' * 43, 'tmc_1', CALLBACK, 'c' * 43, 'https://a.mcp.example/mcp', 'draft', 'both', '1y', True),
                         'myRIOQcz_5rMD5sWJlFEhjdBPg55UVpWyWzADqILLBw')


if __name__ == '__main__':
    unittest.main()
