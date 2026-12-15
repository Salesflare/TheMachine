"""The access chosen on the account's page with the trial (ai_access.approve_chosen, docs/ai-connections.md "Chosen on
the account's page"). Security-critical: a choice never grants anything before the token exchange proves it with the
account's PKCE verifier, never grants more than was proven, works once, and only for the official Claude or ChatGPT
on a hosted Machine; everything else gets the ordinary page and the owner's own Connect."""
import unittest
import urllib.parse

import ai_access
from test_ai_access import Base, ISSUER, pkce

CALLBACK = ai_access.OFFICIAL_CALLBACK + 'claude'
RESOURCE = ISSUER + '/mcp'


class Chosen(Base):
    def setUp(self):
        super().setUp()
        self.app.config['manage_url'] = 'https://app.themachine.computer/setup'  # a hosted Machine
        _, self.client = self.register((CALLBACK,))
        self.verifier, self.challenge = pkce()

    def confirm(self, level='draft', area='both', expiry='1y', messages=False, verifier=None, client=None):
        return ai_access.consent_mac(verifier or self.verifier, client or self.client['client_id'], CALLBACK, self.challenge,
                                     RESOURCE, level, area, expiry, messages)

    def ask(self, level='draft', area='both', expiry='1y', messages=False, confirm=None, uri=CALLBACK, client=None):
        query = {'response_type': 'code', 'client_id': (client or self.client)['client_id'], 'redirect_uri': uri, 'state': 'pending1',
                 'code_challenge': self.challenge, 'code_challenge_method': 'S256', 'resource': RESOURCE, 'scope': 'read draft',
                 'level': level, 'area': area, 'expiry': expiry, 'confirm': confirm or self.confirm(level, area, expiry, messages),
                 **({'messages': 'on'} if messages else {})}
        return self.app.ai_consent_page(urllib.parse.urlencode(query), 'csrf')

    def exchange(self, where, verifier=None):
        code = urllib.parse.parse_qs(urllib.parse.urlsplit(where).query)['code'][0]
        return self.token({'grant_type': 'authorization_code', 'code': code, 'redirect_uri': CALLBACK,
                           'client_id': self.client['client_id'], 'code_verifier': verifier or self.verifier})

    def connections(self):
        with self.db() as db:
            return [dict(r) for r in db.execute('SELECT level, area, expires_at, messages FROM ai_connections')]

    def test_the_choice_needs_no_second_press_and_is_granted_at_the_token_exchange(self):
        status, where = self.ask(messages=True)
        self.assertEqual(status, 303)
        self.assertTrue(where.startswith(CALLBACK + '?'))
        self.assertEqual(self.connections(), [])  # nothing granted by the page itself
        status, tokens = self.exchange(where)
        self.assertEqual(status, 200, tokens)
        self.assertEqual(tokens['scope'], 'read draft')
        [made] = self.connections()
        self.assertEqual((made['level'], made['area'], made['messages']), ('draft', 'both', 1))
        self.assertGreater(made['expires_at'], ai_access.stamp(ai_access._now() + ai_access.dt.timedelta(days=360)))
        self.assertIn('Read & edit · Work and Personal · 1 year · Messages: on', [r['detail'] for r in self.activity()])

    def test_a_choice_the_verifier_did_not_confirm_grants_nothing(self):
        # widened in the address (Read confirmed, Read & edit and Messages asked): refused at the exchange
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

    def test_an_existing_connection_is_never_changed_by_the_page_alone(self):
        status, where = self.ask(level='read')
        self.assertEqual(self.exchange(where)[0], 200)
        self.assertEqual(self.connections()[0]['level'], 'read')
        status, where = self.ask(level='draft', messages=True, confirm='A' * 43)  # a link someone else made
        self.assertEqual(status, 303)
        self.assertEqual((self.connections()[0]['level'], self.connections()[0]['messages']), ('read', 0))
        self.assertEqual(self.exchange(where)[0], 400)
        self.assertEqual((self.connections()[0]['level'], self.connections()[0]['messages']), ('read', 0))

    def test_a_code_works_once(self):
        status, where = self.ask()
        self.assertEqual(self.exchange(where)[0], 200)
        status, answer = self.exchange(where)
        self.assertEqual((status, answer['error']), (400, 'invalid_grant'))

    def test_elsewhere_the_owner_still_presses_connect_with_the_choice_filled_in(self):
        cases = {'self-hosted': {}, 'direct redirect': {'uri': 'https://claude.ai/api/mcp/auth_callback'},
                 'unverified AI': {'uri': ai_access.OFFICIAL_CALLBACK + 'other'}, 'no confirm': {'confirm': 'short'}}
        for name, over in cases.items():
            if name == 'self-hosted':
                self.app.config.pop('manage_url')
            uri = over.get('uri', CALLBACK)
            _, client = self.register((uri,))
            status, page = self.ask(level='draft', expiry='7d', client=client, **over)
            self.assertEqual(status, 200, name)
            self.assertIn('value="draft" checked', page, name)
            self.assertIn('<option value="7d" selected>', page, name)
            self.app.config['manage_url'] = 'https://app.themachine.computer/setup'
        self.assertEqual(self.connections(), [])

    def test_an_area_this_machine_does_not_have_gets_the_page(self):
        self.app.config['accounts'] = [a for a in self.app.config['accounts'] if a['id'] == 'w']
        status, _ = self.ask(area='personal')
        self.assertEqual(status, 200)

    def test_every_new_connection_starts_at_one_year(self):
        _, client = self.register()
        query = {'response_type': 'code', 'client_id': client['client_id'], 'redirect_uri': 'https://claude.ai/api/mcp/auth_callback',
                 'state': 's', 'code_challenge': self.challenge, 'code_challenge_method': 'S256'}
        page = self.app.ai_consent_page(urllib.parse.urlencode(query), 'csrf')[1]
        self.assertIn('<option value="1y" selected>', page)
        self.assertEqual(page.count(' selected>'), 1)
        self.assertNotIn('name="messages" value="on" checked', page)

    def test_the_mac_matches_the_accounts(self):
        """The same vector as the cloud's tests/test_mcp_shared.py: both sides make `confirm` the same way."""
        self.assertEqual(ai_access.consent_mac('v' * 43, 'tmc_1', CALLBACK, 'c' * 43, 'https://a.mcp.example/mcp', 'draft', 'both', '1y', True),
                         'myRIOQcz_5rMD5sWJlFEhjdBPg55UVpWyWzADqILLBw')

if __name__ == '__main__':
    unittest.main()
