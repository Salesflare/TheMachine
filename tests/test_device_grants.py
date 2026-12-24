"""Sign in with Google, Microsoft or Zoom for a paired self-hosted Machine, started on its own dashboard as Sign in with
Intercom is (test_device_connect.py). The control plane seals the refresh token for this Machine's own key; here
onboarding.connect_grant checks each account with a real read as the address it signed in as before keeping it, keeps the
token only here (machine/sources/mail_grants.py), and gets access tokens from the control plane it is paired with, over its own device
token, sending the refresh token along each time. Disconnecting the last account on a sign-in forgets it, here and
there. No live calls: the reads are stubbed and the control plane is a fake."""
import io
import json
import logging
import tempfile
import unittest
from pathlib import Path
from unittest.mock import patch

import assistant
from machine.fleet import core as fleet
from machine.sources import google_api
import machine.app.fleet as assistant_fleet
from machine.sources import mail_grants
from machine.fleet import network_crypto as nc
import onboarding
from test_connectors import a
from test_device_connect import context, fleet_with
from seams import patch_everywhere  # noqa: E402

REFRESH = 'fixture-refresh-token-1'
DEVICE = 'fixture-device-token'


class ConnectGrant(unittest.TestCase):
    def setUp(self):
        temp = tempfile.TemporaryDirectory()
        self.addCleanup(temp.cleanup)
        self.root = Path(temp.name)
        (self.root / 'fleet.token').write_text(DEVICE + '\n')
        self.path = self.root / 'config.json'
        self.save({'database': str(self.root / 'events.sqlite'), 'credentials': {'fleet': str(self.root / 'fleet.token')}, 'accounts': []})
        self.checked, self.answer = [], None
        patch.object(onboarding, 'assistant', return_value=a).start()
        patch.object(onboarding, 'check', side_effect=lambda config, account: self.checked.append((config, dict(account))) or self.answer).start()
        self.addCleanup(patch.stopall)

    def save(self, config):
        self.path.write_text(json.dumps(config))

    def config(self):
        return json.loads(self.path.read_text())

    def args(self, provider='google', **change):
        grant = {'provider': provider, 'email': 'Dee@Acme.example', 'refresh_token': REFRESH, 'scopes': ['openid'], **change}
        return {'source': provider, 'grant': grant}

    def test_google_adds_gmail_and_calendar_kept_here_and_refreshed_at_the_paired_control_plane(self):
        self.assertEqual(onboarding.connect_delivered(self.path, self.args()), {'ok': True, 'name': 'dee@acme.example'})
        config = self.config()
        self.assertEqual(sorted((x['service'], x['email'], x['transport']) for x in config['accounts']),
                         [('calendar', 'dee@acme.example', 'broker'), ('gmail', 'dee@acme.example', 'broker')])
        # its own domain alone says nothing for sure, and nobody can be asked here: Personal, a guess its mail is checked against
        self.assertEqual({(x['boundary'], x['boundary_by'], x.get('scope_check')) for x in config['accounts']}, {('personal:me', 'guess', True)})
        self.assertEqual(config['google_broker'], {'url': fleet.NETWORK + '/api/fleet/google-token'})
        self.assertEqual(config['credentials']['google-broker'], config['credentials']['fleet'])  # its own device token
        self.assertNotIn(REFRESH, self.path.read_text())
        self.assertEqual(mail_grants.get(config, 'google', 'dee@acme.example'), REFRESH)  # kept here only, sealed
        self.assertEqual([x[1]['service'] for x in self.checked], ['gmail', 'calendar'])  # each read as that address first

    def test_microsoft_adds_outlook_mail_and_calendar_and_zoom_one_work_account(self):
        onboarding.connect_delivered(self.path, self.args('microsoft'))
        onboarding.connect_delivered(self.path, self.args('zoom', email='dee@gmail.com'))
        config = self.config()
        self.assertEqual(sorted(x['service'] for x in config['accounts']), ['outlook', 'outlook_calendar', 'zoom'])
        self.assertTrue(all(x.get('connected_at') for x in config['accounts'] if x['service'].startswith('outlook')))
        [zoom] = [x for x in config['accounts'] if x['service'] == 'zoom']
        self.assertTrue(zoom['boundary'].startswith('work'))
        self.assertEqual((config['microsoft_broker']['url'], config['zoom_broker']['url']),
                         (fleet.NETWORK + '/api/fleet/microsoft-token', fleet.NETWORK + '/api/fleet/zoom-token'))

    def test_zoom_switches_the_same_legacy_account_only_after_a_good_read(self):
        config = self.config()
        legacy = {'id': 'meeting-notes', 'service': 'zoom', 'transport': 'maton',
                  'boundary': 'work:Example', 'boundary_by': 'owner', 'bootstrap_days': 14,
                  'connection_id': 'legacy-zoom', 'credential': 'maton-env', 'credential_variable': 'MATON_ZOOM_KEY'}
        config['accounts'] = [legacy]
        self.save(config)
        zoom = a.load_connector('zoom')
        store = assistant.Store(Path(config['database']))
        cursor = {'mode': 'incremental', 'seen': '2026-12-01T10:00:00Z'}
        store.commit_page(legacy['id'], cursor, [])
        with patch.object(zoom.Source, 'me', return_value={'id': 'owner', 'email': 'Dee@Acme.example'}):
            self.answer = 'zoom_http:HTTP_403'
            with self.assertRaises(onboarding.SetupError):
                onboarding.connect_delivered(self.path, self.args('zoom'))
            self.assertEqual(self.config()['accounts'], [legacy])
            self.answer = None
            onboarding.connect_delivered(self.path, self.args('zoom'))
        self.assertEqual(self.config()['accounts'], [
            {'id': 'meeting-notes', 'service': 'zoom', 'transport': 'broker', 'email': 'dee@acme.example',
             'boundary': 'work:Example', 'boundary_by': 'owner', 'bootstrap_days': 14}])
        self.assertEqual(mail_grants.get(self.config(), 'zoom', 'dee@acme.example'), REFRESH)
        self.assertEqual(store.checkpoint(legacy['id']), cursor)

    def test_work_or_personal_follows_a_teammates_domain_or_the_consumer_tenant_never_the_domain_alone(self):
        onboarding.connect_delivered(self.path, self.args(), {'acme.example'})  # a Work Fleet teammate's domain: Work
        onboarding.connect_delivered(self.path, self.args('microsoft', email='kai@kai-home.dev', tid=onboarding.CONSUMER_TENANT.upper()))
        onboarding.connect_delivered(self.path, self.args('microsoft', email='robin@robin-studio.dev', tid='0a0b0c0d-1111-2222-3333-444455556666'))
        got = {(x['email'], x['service']): (x['boundary'], x.get('scope_check'), x.get('tenant_id')) for x in self.config()['accounts']}
        self.assertEqual(got[('dee@acme.example', 'gmail')], ('work:Acme', None, None))
        self.assertEqual(got[('kai@kai-home.dev', 'outlook')], ('personal:me', None, onboarding.CONSUMER_TENANT))
        self.assertEqual(got[('robin@robin-studio.dev', 'outlook')], ('personal:me', True, '0a0b0c0d-1111-2222-3333-444455556666'))

    def test_an_account_that_does_not_check_out_leaves_nothing(self):
        self.answer = 'account_identity_mismatch'
        with self.assertRaisesRegex(onboarding.SetupError, 'did not check out'):
            onboarding.connect_delivered(self.path, self.args())
        config = self.config()
        self.assertEqual((config['accounts'], 'google_broker' in config), ([], False))
        self.assertIsNone(mail_grants.get(config, 'google', 'dee@acme.example'))

    def test_microsoft_signed_in_again_while_graph_is_down_for_that_mailbox_is_kept(self):
        """Graph answering 5xx for the mailbox says nothing against the new sign-in: it is kept (new scopes and all), and
        its sync retries by itself. A refusal still leaves the sign-in before, and Google's 5xx isn't let through."""
        onboarding.connect_delivered(self.path, self.args('microsoft'))
        self.answer = 'outlook:HTTP_502'
        self.assertEqual(onboarding.connect_delivered(self.path, self.args('microsoft', refresh_token='fixture-refresh-token-2', scopes=['Contacts.Read'])),
                         {'ok': True, 'name': 'dee@acme.example'})
        self.assertEqual(mail_grants.get(self.config(), 'microsoft', 'dee@acme.example'), 'fixture-refresh-token-2')
        self.answer = 'outlook:HTTP_403'
        with self.assertRaises(onboarding.SetupError):
            onboarding.connect_delivered(self.path, self.args('microsoft', refresh_token='fixture-refresh-token-3'))
        self.assertEqual(mail_grants.get(self.config(), 'microsoft', 'dee@acme.example'), 'fixture-refresh-token-2')
        self.answer = 'gmail:HTTP_502'
        with self.assertRaises(onboarding.SetupError):
            onboarding.connect_delivered(self.path, self.args())

    def test_signing_in_again_keeps_the_accounts_and_a_failed_one_keeps_the_sign_in_before(self):
        onboarding.connect_delivered(self.path, self.args())
        before = self.config()['accounts']
        onboarding.connect_delivered(self.path, self.args(refresh_token='fixture-refresh-token-2'))
        self.assertEqual([x['id'] for x in self.config()['accounts']], [x['id'] for x in before])  # the same accounts, no copies
        self.answer = 'google_broker'
        with self.assertRaises(onboarding.SetupError):
            onboarding.connect_delivered(self.path, self.args(refresh_token='fixture-refresh-token-3'))
        self.assertEqual(mail_grants.get(self.config(), 'google', 'dee@acme.example'), 'fixture-refresh-token-2')

    def test_signing_in_again_finds_an_account_that_took_its_gmail_address_by_its_sign_in(self):
        """A connect that took Gmail's own address (google_api.adopt: email is Gmail's, signin the sign-in's): signing in
        again finds the same accounts by the sign-in, keeping their ids, area, rules and address. No copies."""
        def adopting(config, account):
            self.checked.append((config, dict(account)))
            if not account.get('signin'):
                account['signin'], account['email'] = account['email'], 'dee.new@gmail.com'
        onboarding.check.side_effect = adopting
        onboarding.connect_delivered(self.path, self.args())
        config = self.config()
        for x in config['accounts']:
            x.update(boundary='work:Acme', boundary_by='owner', exclusions={'senders': ['news@acme.example']})
        self.save(config)
        onboarding.connect_delivered(self.path, self.args(refresh_token='fixture-refresh-token-2'))
        self.assertEqual(self.config()['accounts'], config['accounts'])  # the same ids, area, rules and adopted address
        self.assertEqual({(x['email'], x['signin']) for x in config['accounts']}, {('dee.new@gmail.com', 'dee@acme.example')})
        self.assertEqual(mail_grants.get(self.config(), 'google', 'dee@acme.example'), 'fixture-refresh-token-2')

    def test_a_config_save_failure_restores_the_previous_sign_in_or_removes_the_uncommitted_one(self):
        for reconnect in (False, True):
            self.save({'database': str(self.root / 'events.sqlite'), 'credentials': {'fleet': str(self.root / 'fleet.token')}, 'accounts': []})
            mail_grants.forget(self.config(), 'google', 'dee@acme.example', revoke=False)
            if reconnect:
                onboarding.connect_delivered(self.path, self.args())
            before = self.path.read_bytes()
            with patch.object(onboarding, 'save', side_effect=OSError('disposable config write failure')):
                with self.assertRaises(OSError):
                    onboarding.connect_delivered(self.path, self.args(refresh_token='fixture-refresh-token-uncommitted'))
            self.assertEqual(self.path.read_bytes(), before)
            self.assertEqual(mail_grants.get(self.config(), 'google', 'dee@acme.example'), REFRESH if reconnect else None)

    def test_microsoft_docs_keeps_the_new_sign_in_and_adds_docs_with_the_mail_boundary(self):
        docs = {'source': 'microsoft_docs', 'grant': {'provider': 'microsoft', 'email': 'dee@acme.example',
                                                      'refresh_token': 'fixture-refresh-token-docs', 'scopes': ['Files.Read.All']}}
        onboarding.connect_delivered(self.path, self.args('microsoft'))
        self.checked.clear()
        self.answer = 'docs_not_connected'  # Microsoft did not let it read files after all: the mail sign-in stays as it was
        with self.assertRaisesRegex(onboarding.SetupError, "didn't check out"):
            onboarding.connect_delivered(self.path, docs)
        self.assertEqual(mail_grants.get(self.config(), 'microsoft', 'dee@acme.example'), REFRESH)
        self.assertNotIn('docs', [x['service'] for x in self.config()['accounts']])
        self.answer = None
        self.assertEqual(onboarding.connect_delivered(self.path, docs), {'ok': True, 'name': 'dee@acme.example'})
        config = self.config()
        [outlook] = [x for x in config['accounts'] if x['service'] == 'outlook']
        [account] = [x for x in config['accounts'] if x['service'] == 'docs']
        self.assertEqual((account['email'], account['transport'], account['provider'], account['boundary']),
                         ('dee@acme.example', 'broker', 'microsoft', outlook['boundary']))
        self.assertEqual(mail_grants.get(config, 'microsoft', 'dee@acme.example'), 'fixture-refresh-token-docs')  # mail reads with it too
        self.assertNotIn('fixture-refresh-token-docs', self.path.read_text())
        self.assertEqual(self.checked[-1][1]['service'], 'docs')  # checked with a real read before it is kept
        onboarding.connect_delivered(self.path, docs)
        self.assertEqual(len([x for x in self.config()['accounts'] if x['service'] == 'docs']), 1)  # again: the same one

    def test_microsoft_docs_alone_signs_in_on_its_own_without_outlook(self):
        docs = {'source': 'microsoft_docs', 'grant': {'provider': 'microsoft', 'email': 'dee@hotmail.example',
                                                      'refresh_token': 'fixture-refresh-token-docs', 'scopes': ['Files.ReadWrite.All', 'User.Read']}}
        self.answer = 'docs_not_connected'  # it doesn't check out: nothing stays behind
        with self.assertRaisesRegex(onboarding.SetupError, "didn't check out"):
            onboarding.connect_delivered(self.path, docs)
        config = self.config()
        self.assertEqual((config['accounts'], 'microsoft_broker' in config), ([], False))
        self.assertIsNone(mail_grants.get(config, 'microsoft', 'dee@hotmail.example'))
        self.answer = None
        self.assertEqual(onboarding.connect_delivered(self.path, docs), {'ok': True, 'name': 'dee@hotmail.example'})
        config = self.config()
        [account] = config['accounts']  # Docs only: no Outlook mail or calendar comes with it
        self.assertEqual((account['service'], account['provider'], account['transport'], account['own_grant']),
                         ('docs', 'microsoft', 'broker', True))
        self.assertTrue(account['boundary'])
        self.assertEqual(config['microsoft_broker'], {'url': fleet.NETWORK + '/api/fleet/microsoft-token'})
        self.assertEqual(config['credentials']['microsoft-broker'], config['credentials']['fleet'])
        self.assertEqual(mail_grants.get(config, 'microsoft', 'dee@hotmail.example'), 'fixture-refresh-token-docs')
        self.assertNotIn('fixture-refresh-token-docs', self.path.read_text())
        # Outlook signed in later for that address: Docs reads with that sign-in from then on
        onboarding.connect_delivered(self.path, self.args('microsoft', email='dee@hotmail.example'))
        onboarding.connect_delivered(self.path, docs)
        [account] = [x for x in self.config()['accounts'] if x['service'] == 'docs']
        self.assertNotIn('own_grant', account)

    def test_microsoft_docs_alone_keeps_another_microsoft_broker(self):
        self.save({**self.config(), 'microsoft_broker': {'url': 'https://elsewhere.example/microsoft-token'}})
        docs = {'source': 'microsoft_docs', 'grant': {'provider': 'microsoft', 'email': 'dee@acme.example',
                                                      'refresh_token': 'fixture-refresh-token-docs', 'scopes': ['Files.ReadWrite.All']}}
        with self.assertRaisesRegex(onboarding.SetupError, 'another place'):
            onboarding.connect_delivered(self.path, docs)
        self.assertEqual(self.config()['microsoft_broker']['url'], 'https://elsewhere.example/microsoft-token')

    def test_allow_edits_without_files_readwrite_all_is_an_honest_failure(self):
        onboarding.connect_delivered(self.path, self.args('microsoft'))
        read = {'source': 'microsoft_docs', 'grant': {'provider': 'microsoft', 'email': 'dee@acme.example',
                                                      'refresh_token': 'fixture-refresh-token-read', 'scopes': ['Files.Read.All']}}
        onboarding.connect_delivered(self.path, read)
        write = {'source': 'microsoft_docs_write', 'grant': {**read['grant'], 'refresh_token': 'fixture-refresh-token-write'}}
        with self.assertRaisesRegex(onboarding.SetupError, "Microsoft didn't allow edits"):
            onboarding.connect_delivered(self.path, write)
        self.assertEqual(mail_grants.get(self.config(), 'microsoft', 'dee@acme.example'), 'fixture-refresh-token-read')
        write['grant']['scopes'] = ['Files.Read.All', 'Files.ReadWrite.All']
        self.assertEqual(onboarding.connect_delivered(self.path, write), {'ok': True, 'name': 'dee@acme.example'})

    def test_only_a_whole_grant_for_a_paired_self_hosted_machine(self):
        for args in (self.args(provider='microsoft') | {'source': 'google'}, self.args(email='not an address'),
                     self.args(refresh_token='short'), self.args(refresh_token=None), {'source': 'google'}):
            with self.assertRaises(onboarding.SetupError):
                onboarding.connect_delivered(self.path, args)
        config = {'database': str(self.root / 'events.sqlite'), 'credentials': {}, 'accounts': []}
        for changed in ({}, {'credentials': {'fleet': str(self.root / 'fleet.token')}, 'manage_url': 'https://app.example.org/account'},
                        {'credentials': {'fleet': str(self.root / 'fleet.token')}, 'google_broker': {'url': 'https://elsewhere.example/api/google/token'}}):
            self.save({**config, **changed})
            with self.assertRaises(onboarding.SetupError):
                onboarding.connect_delivered(self.path, self.args())
        self.assertEqual(self.checked, [])

    def test_an_access_token_comes_from_the_paired_control_plane_with_the_refresh_token_sent_along(self):
        onboarding.connect_delivered(self.path, self.args())
        config = self.config()
        asked = []

        class Answer(io.BytesIO):
            def __enter__(self):
                return self

            def __exit__(self, *exc):
                return False

        def urlopen(request, timeout=None):
            asked.append((request.full_url, request.headers.get('Authorization'), json.loads(request.data)))
            return Answer(json.dumps({'access_token': 'fixture-access', 'expires_in': 3600}).encode())
        credential = lambda config, name: Path(config['credentials'][name]).read_text().strip()
        account = next(x for x in config['accounts'] if x['service'] == 'gmail')
        with patch('urllib.request.urlopen', urlopen):
            self.assertEqual(google_api.token(config, credential, account, 'https://www.googleapis.com/auth/gmail.readonly', fresh=True), 'fixture-access')
        self.assertEqual(asked, [(fleet.NETWORK + '/api/fleet/google-token', 'Bearer ' + DEVICE,
                                  {'email': 'dee@acme.example', 'scope': 'https://www.googleapis.com/auth/gmail.readonly', 'refresh_token': REFRESH})])


class Round(unittest.TestCase):
    def test_a_google_sign_in_is_opened_connected_and_shown_without_its_token_in_the_log(self):
        f = fleet_with(self, [])
        body = {'command': 'connect', 'args': {'source': 'google', 'grant': {'provider': 'google', 'email': 'dee@acme.example', 'refresh_token': REFRESH}}}
        f.relay.items = [{'id': 'dc_1', 'sealed': nc.seal_box(body, nc.unb64(nc.public_keys(f.private)['box'], 32), context('dev_1', 'dc_1'))}]
        f.connect_delivered = lambda got: f.got.append(got) or {'ok': True, 'name': 'dee@acme.example'}
        f.connects_due = True
        with self.assertLogs(fleet.LOG, logging.DEBUG) as logs:
            fleet.LOG.debug('start')
            f.connects_round()
        self.assertEqual(f.got, [body])
        self.assertEqual(f.signin_state('google'), {'state': 'done', 'name': 'dee@acme.example'})
        self.assertNotIn(REFRESH, '\n'.join(logs.output))


class Dashboard(unittest.TestCase):
    def app(self, accounts=(), paired=True):
        temp = tempfile.TemporaryDirectory()
        self.addCleanup(temp.cleanup)
        path = Path(temp.name) / 'config.json'
        config = {'accounts': list(accounts), 'database': str(Path(temp.name) / 'events.sqlite')}
        path.write_text(json.dumps(config))
        app = object.__new__(assistant.App)
        app.config, app.config_path = config, path
        app.fleet = fleet_with(self, []) if paired else None
        return app

    def test_gmail_calendar_outlook_and_zoom_sign_in_with_their_provider(self):
        app = self.app()
        found = {x['service']: x.get('signin') for x in app.action('connect_sources', {}, owner_dashboard=True)['sources']}
        self.assertEqual({k: found.get(k) for k in ('gmail', 'calendar', 'outlook', 'outlook_calendar', 'zoom', 'intercom')},
                         {'gmail': 'google', 'calendar': 'google', 'outlook': 'microsoft', 'outlook_calendar': 'microsoft', 'zoom': 'zoom', 'intercom': 'intercom'})
        app.action('connect_signin', {'name': 'calendar'}, owner_dashboard=True)
        body = app.fleet.relay.calls[-1][2]
        self.assertEqual((app.fleet.relay.calls[-1][1], body['source']), ('/connect-start', 'google'))
        self.assertEqual(app.action('connect_signin_state', {'name': 'gmail'}, owner_dashboard=True), {'state': 'started'})
        with self.assertRaisesRegex(ValueError, 'Pair this Machine first'):
            self.app(paired=False).action('connect_signin', {'name': 'gmail'}, owner_dashboard=True)

    def test_docs_signs_in_with_microsoft_through_the_control_plane(self):
        app = self.app()
        found = {x['service']: x.get('signin') for x in app.action('connect_sources', {}, owner_dashboard=True)['sources']}
        self.assertEqual(found['docs'], 'microsoft_docs')
        app.action('connect_signin', {'name': 'docs'}, owner_dashboard=True)
        self.assertEqual((app.fleet.relay.calls[-1][1], app.fleet.relay.calls[-1][2]['source']), ('/connect-start', 'microsoft_docs'))
        self.assertEqual(app.action('connect_signin_state', {'name': 'docs'}, owner_dashboard=True), {'state': 'started'})

    def test_docs_on_a_microsoft_address_keeps_its_sign_in_until_the_last_of_them_goes(self):
        outlook = {'id': 'acme-outlook', 'service': 'outlook', 'email': 'dee@acme.example', 'transport': 'broker', 'boundary': 'work:Acme'}
        docs = {**outlook, 'id': 'acme-docs', 'service': 'docs', 'provider': 'microsoft'}
        app = self.app([outlook, docs])
        mail_grants.put(app.config, 'microsoft', 'dee@acme.example', REFRESH)
        with patch_everywhere(assistant, 'restart_self', return_value=False):
            app.action('connect_remove', {'account': 'acme-outlook'}, owner_dashboard=True)
            self.assertEqual(mail_grants.get(app.config, 'microsoft', 'dee@acme.example'), REFRESH)  # Docs still reads with it
            app.config['accounts'] = [docs]
            app.action('connect_remove', {'account': 'acme-docs'}, owner_dashboard=True)
        self.assertIsNone(mail_grants.get(app.config, 'microsoft', 'dee@acme.example'))
        self.assertIn(('POST', '/grant-forget', {'provider': 'microsoft', 'email': 'dee@acme.example'}), app.fleet.relay.calls)

    def test_the_last_account_on_a_sign_in_forgets_it_here_and_there(self):
        gmail = {'id': 'acme-gmail', 'service': 'gmail', 'email': 'dee@acme.example', 'transport': 'broker', 'boundary': 'work:Acme'}
        calendar = {**gmail, 'id': 'acme-calendar', 'service': 'calendar'}
        app = self.app([gmail, calendar])
        mail_grants.put(app.config, 'google', 'dee@acme.example', REFRESH)
        with patch('urllib.request.urlopen', side_effect=AssertionError('no call to Google')), patch_everywhere(assistant, 'restart_self', return_value=False):
            app.action('connect_remove', {'account': 'acme-gmail'}, owner_dashboard=True)
            self.assertEqual(mail_grants.get(app.config, 'google', 'dee@acme.example'), REFRESH)  # Calendar still reads with it
            app.config['accounts'] = [calendar]
            app.action('connect_remove', {'account': 'acme-calendar'}, owner_dashboard=True)
        self.assertIsNone(mail_grants.get(app.config, 'google', 'dee@acme.example'))  # forgotten here, never revoked at Google
        self.assertIn(('POST', '/grant-forget', {'provider': 'google', 'email': 'dee@acme.example'}), app.fleet.relay.calls)

    def test_disconnecting_an_account_that_took_its_gmail_address_forgets_its_sign_in(self):
        gmail = {'id': 'acme-gmail', 'service': 'gmail', 'email': 'dee.new@gmail.com', 'signin': 'dee@acme.example', 'transport': 'broker',
                 'boundary': 'work:Acme'}
        calendar = {**gmail, 'id': 'acme-calendar', 'service': 'calendar'}
        app = self.app([gmail, calendar])
        mail_grants.put(app.config, 'google', 'dee@acme.example', REFRESH)
        with patch('urllib.request.urlopen', side_effect=AssertionError('no call to Google')), patch_everywhere(assistant, 'restart_self', return_value=False):
            app.action('connect_remove', {'account': 'acme-gmail'}, owner_dashboard=True)
            self.assertEqual(mail_grants.get(app.config, 'google', 'dee@acme.example'), REFRESH)  # Calendar still reads with it
            app.config['accounts'] = [calendar]
            app.action('connect_remove', {'account': 'acme-calendar'}, owner_dashboard=True)
        self.assertIsNone(mail_grants.get(app.config, 'google', 'dee@acme.example'))
        self.assertIn(('POST', '/grant-forget', {'provider': 'google', 'email': 'dee@acme.example'}), app.fleet.relay.calls)

    def cached(self):
        """Access tokens kept in memory for the fixture address: Gmail's and Calendar's sign-in, and Meet's own."""
        self.addCleanup(google_api._tokens.clear)
        google_api._tokens.clear()
        google_api._tokens.update({('google', 'dee@acme.example', 'gmail'): ('mail', 9e9), ('google', 'dee@acme.example', 'calendar'): ('cal', 9e9),
                                   ('google_meet', 'dee@acme.example', 'meet'): ('meet', 9e9)})

    def test_disconnecting_gmail_keeps_the_access_token_calendar_reads_with(self):
        gmail = {'id': 'acme-gmail', 'service': 'gmail', 'email': 'dee@acme.example', 'transport': 'broker', 'boundary': 'work:Acme'}
        app = self.app([gmail, {**gmail, 'id': 'acme-calendar', 'service': 'calendar'}])
        self.cached()
        with patch_everywhere(assistant, 'restart_self', return_value=False):
            app.action('connect_remove', {'account': 'acme-gmail'}, owner_dashboard=True)
        self.assertEqual(len(google_api._tokens), 3)  # the same sign-in: Calendar still reads with it

    def test_disconnecting_meet_keeps_gmails_access_tokens_for_the_same_address(self):
        gmail = {'id': 'acme-gmail', 'service': 'gmail', 'email': 'dee@acme.example', 'transport': 'broker', 'boundary': 'work:Acme'}
        app = self.app([gmail, {**gmail, 'id': 'acme-meet', 'service': 'google_meet'}])
        self.cached()
        with patch_everywhere(assistant, 'restart_self', return_value=False):
            app.action('connect_remove', {'account': 'acme-meet'}, owner_dashboard=True)
        self.assertEqual(sorted(k[0] for k in google_api._tokens), ['google', 'google'])  # only Meet's own went

    def kept_long_ago(self, app, provider, email):
        with patch.object(mail_grants.time, 'time', return_value=mail_grants.time.time() - 2 * assistant_fleet.GRANT_SWEEP_GRACE):
            mail_grants.put(app.config, provider, email, REFRESH)

    def test_a_sign_in_left_by_a_stop_mid_disconnect_is_forgotten_after_the_start(self):
        # Disconnect saves config.json, then forgets the sign-in: a stop between the two kept it for good
        gmail = {'id': 'acme-gmail', 'service': 'gmail', 'email': 'dee@acme.example', 'transport': 'broker', 'boundary': 'work:Acme'}
        app = self.app([gmail])
        self.kept_long_ago(app, 'google', 'dee@acme.example')  # Gmail's, still used
        self.kept_long_ago(app, 'zoom', 'gone@acme.example')  # its Zoom was disconnected, the stop came before the forget
        self.assertEqual(app.grant_sweep(), 1)
        self.assertEqual(mail_grants.held(app.config), [('google', 'dee@acme.example')])
        self.assertIn(('POST', '/grant-forget', {'provider': 'zoom', 'email': 'gone@acme.example'}), app.fleet.relay.calls)
        self.assertEqual(app.grant_sweep(), 0)  # a second run finds nothing

    def test_the_sweep_never_forgets_a_sign_in_a_setup_may_still_be_adding(self):
        app = self.app([])
        mail_grants.put(app.config, 'google', 'new@acme.example', REFRESH)  # a terminal's setup kept it, its account not saved yet
        self.kept_long_ago(app, 'microsoft', 'saved@acme.example')
        # saved in config.json, not yet taken by the running app
        app.config_path.write_text(json.dumps({**app.config, 'accounts': [{'id': 'o', 'service': 'outlook', 'email': 'saved@acme.example'}]}))
        self.kept_long_ago(app, 'zoom', 'gone@acme.example')
        app.connect_sessions = {'k': {'state': 'running'}}  # a setup on the dashboard
        self.assertEqual(app.grant_sweep(), 0)
        app.connect_sessions = {}
        self.assertEqual(app.grant_sweep(), 1)
        self.assertEqual(mail_grants.held(app.config), [('google', 'new@acme.example'), ('microsoft', 'saved@acme.example')])

    def test_a_google_docs_connection_keeps_the_google_sign_in_it_reads_with(self):
        # Docs reads with its address's Google sign-in when no Outlook is on it (connectors/docs.provider), not Microsoft's
        for docs in ({'id': 'acme-docs', 'service': 'docs', 'email': 'dee@acme.example', 'transport': 'broker', 'provider': 'google'},
                     {'id': 'acme-docs', 'service': 'docs', 'email': 'dee@acme.example', 'transport': 'broker'}):
            with self.subTest(provider=docs.get('provider')):
                app = self.app([docs])
                self.kept_long_ago(app, 'google', 'dee@acme.example')
                self.assertEqual(app.grant_sweep(), 0)
                self.assertEqual(mail_grants.held(app.config), [('google', 'dee@acme.example')])
                mail_grants.forget(app.config, 'google', 'dee@acme.example')

    def test_disconnecting_gmail_keeps_the_sign_in_its_google_docs_reads_with(self):
        gmail = {'id': 'acme-gmail', 'service': 'gmail', 'email': 'dee@acme.example', 'transport': 'broker', 'boundary': 'work:Acme'}
        docs = {'id': 'acme-docs', 'service': 'docs', 'email': 'dee@acme.example', 'transport': 'broker'}
        app = self.app([gmail, docs])
        mail_grants.put(app.config, 'google', 'dee@acme.example', REFRESH)
        app.config['accounts'] = [docs]  # Gmail removed, as connect_remove saves it before forgetting
        app.forget_device_grant(gmail)
        self.assertEqual(mail_grants.held(app.config), [('google', 'dee@acme.example')])

    def test_the_sweep_leaves_a_hosted_machines_sign_ins_to_its_control_plane(self):
        app = self.app([])
        app.config['manage_url'] = 'https://app.example/manage'
        self.kept_long_ago(app, 'google', 'gone@acme.example')
        self.assertEqual(app.grant_sweep(), 0)
        self.assertEqual(mail_grants.held(app.config), [('google', 'gone@acme.example')])


class TokenForget(unittest.TestCase):
    def test_a_refresh_already_asking_never_keeps_its_token_after_a_disconnect(self):
        # the refresh holds the connector's lock while it asks and keeps its answer: a forget that didn't wait for it
        # ran first, and the token came back after the Disconnect
        import threading
        from machine.sources.connectors import load_connector
        for name, key in (('zoom', 'owner@acme.example'), ('stripe', 'acct_1abc'), ('salesforce', 'owner@acme.example')):
            with self.subTest(name):
                module = load_connector(name)
                module._lock.acquire()  # the refresh, asking
                forgetting = threading.Thread(target=module.forget_token, args=(key,), daemon=True)
                forgetting.start()
                forgetting.join(0.2)
                module._tokens[key] = ('fresh', 9e9)  # its answer, kept
                module._lock.release()
                forgetting.join(5)
                self.assertNotIn(key, module._tokens)


if __name__ == '__main__':
    unittest.main()
