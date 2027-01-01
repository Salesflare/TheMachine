"""Connected AIs, connect_source (docs/ai-connections.md, Connecting a source): a link to the owner's own press, how it
went when called again, and signing one in again. Behind the ai_setup flag. Fake fixture data only; nothing is contacted."""
import datetime as dt
import json
from pathlib import Path
import sys
import unittest
from unittest.mock import patch

sys.path.insert(0, str(Path(__file__).parent.parent))
from machine import ai_access, owner_tools
from machine.store import ai_asks
import timeutil
from test_ai_access import ISSUER, LISTED, Base

SLACK = {'id': 's', 'boundary': 'work:acme.example', 'service': 'slack', 'transport': 'api', 'workspace_name': 'Acme'}
SHARED = {'id': 'f', 'boundary': 'work:acme.example', 'service': 'intercom', 'transport': 'api', 'workspace_name': 'Team desk', 'shared': {'fleet': 'fl_1'}}


class ConnectSource(Base):
    def setUp(self):
        super().setUp()
        self.app.config.pop('ai_setup')
        _, self.tokens = self.signed_in('read')

    def ask(self, tokens=None, **args):
        error, out = self.tool((tokens or self.tokens)['access_token'], 'connect_source', **args)
        self.assertFalse(error, out)
        return out

    def refused(self, tokens=None, **args):
        error, out = self.tool((tokens or self.tokens)['access_token'], 'connect_source', **args)
        self.assertTrue(error, out)
        return out if isinstance(out, str) else json.dumps(out)

    def press(self, out, action='ai_ask_press'):
        return self.app.action(action, {'id': out['url'][-32:]}, owner_dashboard=True)

    def failing(self, account, error):
        with self.db() as db:
            db.execute('UPDATE checkpoints SET error=? WHERE account_id=?', (error, account))

    def setup_run(self, source, state):
        self.app.__dict__['connect_sessions'] = {'k': {'source': source, 'state': state, 'at': 1.0}}

    def test_a_link_to_the_owners_own_dashboard_and_nothing_connected(self):
        accounts = json.dumps(self.app.config['accounts'])
        out = self.ask(service='WhatsApp')
        self.assertEqual(out['state'], 'waiting_for_owner')
        self.assertRegex(out['url'], '^' + ISSUER + r'/#ask=[A-Za-z0-9_-]{32}$')
        self.assertIn('own network', out['steps'])
        left = dt.datetime.fromisoformat(out['expires_at']) - timeutil.clock()
        self.assertLessEqual(left, dt.timedelta(minutes=ai_asks.MINUTES))
        self.assertEqual(json.dumps(self.app.config['accounts']), accounts)
        page = self.app.action('ai_ask', {'id': out['url'][-32:]}, owner_dashboard=True)
        self.assertEqual((page['kind'], page['source']), ('connect', 'whatsapp'))
        self.assertEqual(self.activity()[-1]['tool'], 'connect_source')

    def test_the_link_their_own_chat_gives_opens_and_works(self):
        for surface in ('chat', 'voice', 'telegram', 'slack', 'siri', 'android'):
            with self.subTest(surface=surface):
                out = owner_tools.call(self.app, surface, 'connect_source', {'service': 'WhatsApp'}, {'connect_source'})
                page = self.app.action('ai_ask', {'id': out['url'][-32:]}, owner_dashboard=True)
                self.assertEqual((page['kind'], page['source']), ('connect', 'whatsapp'))
                self.assertEqual(self.press(out), {'done': True})
        with self.db() as db:
            self.assertIsNone(ai_asks.live(db, 'owner:nobody', ai_asks.stamp(timeutil.clock())))

    def test_hosted_it_goes_through_the_accounts_sign_in(self):
        self.app.config['manage_url'] = 'https://app.example.org/setup'
        out = self.ask(service='slack')
        self.assertRegex(out['url'], r'^https://app\.example\.org/open\?to=ask&q=[A-Za-z0-9_-]{32}$')
        self.assertNotIn('own network', out['steps'])

    def test_called_again_it_says_how_it_went(self):
        first = self.ask(service='slack')
        self.assertEqual(self.ask(service='slack')['state'], 'waiting_for_owner')  # not opened yet: the first link still works
        self.assertEqual(self.press(first), {'done': True})
        self.assertEqual(self.ask(service='slack')['state'], 'connecting')
        self.setup_run('slack', 'running')
        running = self.ask(service='slack')
        self.assertEqual((running['state'], 'url' in running), ('connecting', False))
        self.setup_run('slack', 'failed')
        failed = self.ask(service='slack')
        self.assertEqual((failed['state'], 'url' in failed), ('failed', True))
        self.app.config['accounts'].append(dict(SLACK))
        done = self.ask(service='slack')
        self.assertEqual((done['state'], done['connection']['id'], 'url' in done), ('waiting', 's', False))  # its first read is still to come

    def test_a_setup_of_the_owners_own_is_not_told_as_this_ais(self):
        self.setup_run('slack', 'failed')
        self.assertEqual(self.ask(service='slack')['state'], 'waiting_for_owner')

    def test_an_old_press_no_longer_counts(self):
        self.press(self.ask(service='slack'))
        later = timeutil.clock() + dt.timedelta(minutes=31)
        with patch.object(timeutil, 'clock', return_value=later):
            self.assertEqual(self.ask(service='slack')['state'], 'waiting_for_owner')

    def test_one_that_is_connected_gets_no_link_and_one_more_of_it_does(self):
        out = self.ask(service='gmail')
        self.assertEqual((out['connection']['service'], 'url' in out), ('gmail', False))
        with patch.object(self.app, 'fleet', object(), create=True), patch('machine.app.ai_connections.available',
                          return_value=[{'service': 'slack', 'name': 'Slack', 'how': 'signin', 'can_add': True}]):
            self.app.config['accounts'].append(dict(SLACK))
            more = self.ask(service='slack', another=True)
            self.assertEqual(more['state'], 'waiting_for_owner')
            self.press(more)
            self.assertEqual(self.ask(service='slack', another=True)['state'], 'connecting')
            self.app.config['accounts'].append({**SLACK, 'id': 's2', 'workspace_name': 'Side'})
            self.assertEqual(self.ask(service='slack', another=True)['connection']['id'], 's2')

    def test_one_that_stopped_is_signed_in_again(self):
        self.failing('w', 'gmail_auth_expired')
        for args in ({'account': 'w'}, {'service': 'gmail'}):
            out = self.ask(**args)
            self.assertEqual((out['state'], out['connection']['id']), ('waiting_for_owner', 'w'), out)
            self.assertNotIn('gmail_auth', json.dumps(out))
            page = self.app.action('ai_ask', {'id': out['url'][-32:]}, owner_dashboard=True)
            self.assertEqual((page['kind'], page['account']), ('reconnect', 'w'))
        fine = self.ask(account='p')
        self.assertNotIn('url', fine)

    def test_signing_in_again_starts_that_connection_and_no_other(self):
        self.app.config['accounts'].append(dict(SLACK))
        self.failing('w', 'gmail_auth_expired')
        started = []
        with patch.object(type(self.app), 'connect_action', lambda app, name, args: started.append((name, args)) or {'state': 'started'}):
            for name in ('connect_start', 'connect_signin'):
                ident = self.ask(account='w')['url'][-32:]
                out = self.app.action(name, {'name': 'slack', 'account': 's', 'ask': ident}, owner_dashboard=True)
                self.assertEqual(out, {'state': 'started'})
                self.assertEqual(self.app.action(name, {'name': 'slack', 'ask': ident}, owner_dashboard=True), {'gone': True})
        self.assertEqual([(n, {k: a.get(k) for k in ('name', 'account')}) for n, a in started],
                         [('connect_start', {'name': 'gmail', 'account': 'w'}), ('connect_signin', {'name': 'gmail', 'account': None})])

    def test_one_area_never_hears_of_the_other(self):
        _, work = self.signed_in('read', 'work')
        self.assertIn('No such connection', self.refused(work, account='p'))
        self.assertIn('No such connection', self.refused(work, account='nothing'))
        self.app.config['accounts'].append({**SLACK, 'boundary': 'personal:pat@home.example', 'workspace_name': 'Home crew'})
        out = self.ask(work, service='slack')
        self.assertEqual(out['state'], 'waiting_for_owner')
        self.press(out)
        self.assertNotIn('Home crew', json.dumps(self.ask(work, service='slack')))

    def test_a_reconnect_link_ends_when_the_ai_no_longer_sees_it(self):
        self.failing('p', 'gmail_auth_expired')
        out = self.ask(account='p')
        with self.db() as db:
            db.execute("UPDATE ai_connections SET area='work'")
        self.assertEqual(self.app.action('ai_ask', {'id': out['url'][-32:]}, owner_dashboard=True), {'gone': True})

    def test_never_one_shared_from_a_fleet(self):
        self.app.config['accounts'].append(dict(SHARED))
        self.assertIn('No such connection', self.refused(account='f'))

    def test_what_it_refuses(self):
        self.assertIn('no such source', self.refused(service='https://evil.example'))
        self.assertIn('Give service', self.refused())
        self.assertIn('Give service', self.refused(service='slack', account='w'))
        for secret in ({'password': 'x'}, {'key': 'x'}, {'code': '123'}):
            self.refused(service='slack', **secret)
            self.assertNotIn(next(iter(secret.values())), json.dumps([r['detail'] for r in self.activity()[-1:]]))

    def test_read_access_is_enough_and_it_is_not_called_read_only(self):
        _, _, listed = self.call(self.tokens['access_token'], 'tools/list')
        tool = next(t for t in listed['result']['tools'] if t['name'] == 'connect_source')
        self.assertEqual([tool['annotations'][k] for k in ('readOnlyHint', 'destructiveHint', 'idempotentHint')], [False, False, False])
        self.assertNotIn('Read & edit', tool['description'])
        self.assertIn('connect my Telegram', tool['description'])
        self.assertIn('telegram', tool['inputSchema']['properties']['service']['description'])

    def test_the_instructions_name_it_only_with_the_flag(self):
        said = lambda: self.call(self.tokens['access_token'], 'initialize', {'protocolVersion': '2025-06-18'})[2]['result']['instructions']
        self.assertIn(ai_access.SETUP_LINE, said())
        self.app.config['ai_setup'] = False
        self.assertNotIn('connect_source', said())
        _, _, listed = self.call(self.tokens['access_token'], 'tools/list')
        self.assertEqual([t['name'] for t in listed['result']['tools']], LISTED)


if __name__ == '__main__':
    unittest.main()
