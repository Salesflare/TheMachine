"""Signed in again with more permissions (Allow emojis on a Slack connection): what an access token from before may do no
longer counts, in the running app and without a restart, for every sign-in kept here (machine/sources/mail_grants.py mark).
Found 2027-01: a new Slack permission only counted after a restart. Slack gives the same refresh token back when the owner
allows one more thing, and a refresh under way could pass the old permissions off as the new sign-in's. Made up; only the
network is stood in for."""
import io
import json
import tempfile
import threading
import unittest
from pathlib import Path
from unittest.mock import patch

import assistant
import onboarding
import machine.main as machine_main
from machine.app import emoji_ask, sync
from machine.app.connect import ConnectApp
from machine.app.fleet import FleetApp
from machine.app.sync import SyncApp
from machine.app.workers import WorkersApp
from machine.fleet import core as fleet
from machine.owner_error import OwnerError
from machine.sources import google_api, mail_grants, ms_graph, slack_api, slack_emoji
from machine.sources.connectors import CONNECTOR_HELPERS, load_connector
from machine.sources.slack import Slack

KEY = 't0acme0001:u0owner001'
ACCOUNT = {'id': 'slack', 'service': 'slack', 'transport': 'broker', 'boundary': 'work:acme', 'team_id': 'T0ACME0001', 'user_id': 'U0OWNER001',
           'email': 'pat@acme.example', 'display_name': 'Acme Slack', 'slack_host': 'acme.slack.com'}
BASE = ['channels:read', 'channels:history', 'users:read']
SUS = 'https://emoji.slack-edge.com/T0ACME0001/sus/a1.png'


class Answer(io.BytesIO):
    status, headers = 200, {}

    def __enter__(self):
        return self

    def __exit__(self, *_):
        return False


class Case(unittest.TestCase):
    def setUp(self):
        folder = tempfile.TemporaryDirectory()
        self.addCleanup(folder.cleanup)
        self.root = Path(folder.name)
        (self.root / 'device').write_text('made-up\n')
        url = fleet.NETWORK + '/api/fleet/'
        brokers = ('google', 'microsoft', 'zoom', 'stripe', 'slack', 'salesforce')
        self.config = {'database': str(self.root / 'events.sqlite'), 'accounts': [dict(ACCOUNT)],
                       'credentials': {'fleet': str(self.root / 'device'), **{b + '-broker': str(self.root / 'device') for b in brokers}},
                       **{b + '_broker': {'url': f'{url}{b}-token'} for b in brokers}}
        self.path = self.root / 'config.json'
        self.path.write_text(json.dumps(self.config))
        self.scopes, self.asked, self.during, self.rolls = list(BASE), [], None, False
        for cache in (slack_api._tokens, slack_api._about, google_api._tokens, ms_graph._tokens, slack_emoji._lists, slack_emoji._wanted,
                      *(load_connector(c)._tokens for c in ('zoom', 'stripe', 'salesforce'))):
            cache.clear()
            self.addCleanup(cache.clear)
        for stand in (patch('urllib.request.urlopen', self.network), patch.object(Slack, 'pace', lambda *a: None)):
            stand.start()
            self.addCleanup(stand.stop)

    def network(self, request, timeout=None):
        url = request.full_url
        if url.endswith('-token'):
            sent, scopes = json.loads(request.data).get('refresh_token'), list(self.scopes)
            self.asked.append(('broker', sent))
            if self.during:
                then, self.during = self.during, None
                then()
            return Answer(json.dumps({'access_token': f'access-{len(self.asked)}', 'expires_in': 43200, 'scopes': scopes, 'instance_url': 'https://acme.my.salesforce.com',
                                      'refresh_token': f'rolled-{len(self.asked)}' if self.rolls else sent,
                                      **({} if slack_emoji.SCOPE in scopes else {'can_add': [slack_emoji.SCOPE]})}).encode())
        method = url.split('/api/')[1].split('?')[0]
        self.asked.append((method, request.headers['Authorization'][7:]))
        said = {'auth.test': {'team_id': 'T0ACME0001', 'user_id': 'U0OWNER001', 'team': 'Acme', 'url': 'https://acme.slack.com/'},
                'users.info': {'user': {'id': 'U0OWNER001', 'profile': {'email': 'pat@acme.example'}}}, 'users.conversations': {'channels': []},
                'emoji.list': {'emoji': {'sus': SUS}}}.get(method, {})
        return Answer(json.dumps({'ok': True, **said}).encode())


class EveryProvider(Case):
    def ways(self):
        credential = lambda config, name: 'made-up'  # noqa: E731
        mail = {'id': 'mail', 'email': 'pat@acme.example', 'transport': 'broker'}
        yield 'slack', KEY, lambda: slack_api.broker_token(self.config, ACCOUNT)[0]
        yield 'google', mail['email'], lambda: google_api.token(self.config, credential, {**mail, 'service': 'gmail'}, 'gmail')
        yield 'google_meet', mail['email'], lambda: google_api.token({**self.config, 'google_meet_broker': self.config['google_broker'],
                                                                     'credentials': {**self.config['credentials'], 'google_meet-broker': 'x'}},
                                                                    credential, mail, 'meet', provider='google_meet')
        yield 'microsoft', mail['email'], lambda: ms_graph.token(self.config, credential, {**mail, 'service': 'outlook'}, 'Mail.Read')
        for name, account, key in (('zoom', mail, mail['email']), ('salesforce', mail, mail['email']), ('stripe', {'stripe_account': 'acct_1acme01'}, 'acct_1acme01')):
            yield name, key, lambda name=name, account=account: load_connector(name).broker_token(self.config, account, CONNECTOR_HELPERS)[0 if name != 'zoom' else slice(None)]

    def test_a_token_counts_for_its_own_sign_in_only(self):
        for provider, key, token in self.ways():
            with self.subTest(provider):
                self.rolls = False
                mail_grants.put(self.config, provider, key, 'refresh-the-same')
                first = token()
                self.assertEqual(token(), first)  # kept
                mail_grants.put(self.config, provider, key, 'refresh-the-same')  # allowed more: the provider gave the same one back
                second = token()
                self.assertNotEqual(second, first)
                self.assertEqual(token(), second)
                self.rolls = True  # a new one each time, and a refresh under way as the owner signs in again
                mail_grants.put(self.config, provider, key, 'refresh-before')
                self.during = lambda: mail_grants.put(self.config, provider, key, 'refresh-after')
                token()
                del self.asked[:]
                last = token()
                self.assertEqual(self.asked, [('broker', 'refresh-after')])
                self.assertEqual(token(), last)  # rolled meanwhile: the same sign-in
                self.assertEqual(len(self.asked), 1)

    def test_a_sign_in_that_cannot_be_read_now_keeps_the_token(self):
        mail_grants.put(self.config, 'slack', KEY, 'refresh-one')
        before = slack_api.broker_token(self.config, ACCOUNT)[0]
        mail_grants.put(self.config, 'slack', KEY, 'refresh-two')
        with patch.object(mail_grants, '_record', side_effect=mail_grants.GrantError('the message key is not here yet')):
            self.assertEqual(slack_api.broker_token(self.config, ACCOUNT)[0], before)
        self.assertNotEqual(slack_api.broker_token(self.config, ACCOUNT)[0], before)


class App(ConnectApp, FleetApp, WorkersApp, SyncApp):
    """The running app around a delivered sign-in, without its collectors."""

    def __init__(self, case):
        self.config, self.config_path = json.loads(case.path.read_text()), case.path
        self.store = machine_main.Store(Path(self.config['database']), self.config['accounts'])
        self.config_stamp, self.stop, self.collector_wakes, self.reads = case.path.stat().st_mtime_ns, threading.Event(), {}, []
        self.fleet = None

    def read_now(self, account_id, wake=True):
        self.reads.append(account_id)


class Running(Case):
    def setUp(self):
        super().setUp()
        self.app = App(self)
        mail_grants.put(self.app.config, 'slack', KEY, 'refresh-slack-1')
        self.account = self.app.config['accounts'][0]
        restart = patch('machine.app.workers.restart_self', side_effect=AssertionError('no restart'))
        restart.start()
        self.addCleanup(restart.stop)

    def round(self):
        source = self.app.slack_source(self.account)
        sync.sync_slack(self.app.store, self.app.config, self.account, source)

    def deliver(self, refresh):
        grant = {'provider': 'slack', 'email': KEY, 'refresh_token': refresh, 'scopes': self.scopes}
        result = self.app.fleet_connect_delivered({'command': 'connect', 'args': {'source': 'slack', 'grant': grant}})
        for thread in threading.enumerate():
            if thread.name == 'slack-emoji':
                thread.join(10)
        return result


class Slacks(Running):
    def test_the_emojis_are_there_at_once_after_allow(self):
        self.round()
        self.assertTrue(slack_emoji.ask(self.account))
        self.scopes.append(slack_emoji.SCOPE)
        for refresh in ('refresh-slack-1', 'refresh-slack-2'):  # the same one back, or another
            with self.subTest(refresh):
                del self.asked[:]
                self.assertEqual(self.deliver(refresh), {'ok': True, 'name': 'acme.slack.com', 'restarting': False})
                self.assertEqual(self.asked[0], ('broker', refresh))  # the check while connecting reads with the new sign-in
                self.assertEqual((slack_emoji.allowed(self.account), slack_emoji.ask(self.account)), (True, False))
                self.assertIn('sus', slack_emoji.used(self.app.config, 'T0ACME0001', ':sus:'))  # no sync round needed
        self.assertEqual(self.app.reads, ['slack', 'slack'])
        self.round()
        self.round()
        self.assertTrue(slack_emoji.allowed(self.account))

    def test_signed_in_while_the_old_one_is_refreshed(self):
        self.round()
        self.rolls = True
        self.during = lambda: (self.scopes.append(slack_emoji.SCOPE), self.deliver('refresh-slack-2')) and None
        with patch.object(slack_api, '_lock', threading.RLock()):  # the delivery comes in its own thread; here inside the refresh itself
            slack_api.broker_token(self.app.config, self.account, fresh=True)
        self.round()
        self.assertEqual((slack_emoji.allowed(self.account), slack_emoji.ask(self.account)), (True, False))

    def test_kept_by_another_process_as_on_a_hosted_machine(self):
        self.round()
        self.scopes.append(slack_emoji.SCOPE)
        mail_grants.put(json.loads(self.path.read_text()), 'slack', KEY, 'refresh-slack-1', handoff='h1')
        self.assertTrue(self.app.accounts_follow_action('accounts_follow', {'signed_in': ['slack']})['taken'])
        for thread in threading.enumerate():
            if thread.name == 'slack-emoji':
                thread.join(10)
        self.assertIn('sus', slack_emoji.used(self.app.config, 'T0ACME0001', ':sus:'))


class AskedOnce(Running):
    """The one line under a message (machine/app/emoji_ask.py)."""

    def setUp(self):
        super().setUp()
        rows = [{'account_id': account, 'source_id': f'C0TEAM:{n}', 'kind': kind, 'occurred_at': '2027-01-01T08:00:00+00:00', 'title': '#studio', 'body': body,
                 'metadata': {'channel': 'C0TEAM', 'user': 'U0MATE'}, 'deleted': False}
                for n, (account, kind, body) in enumerate((('slack', 'slack.message', 'Looks :sus: to me'), ('slack', 'slack.message', 'And :party-blob: here'),
                                                           ('slack', 'slack.message', 'At 10:30:45'), ('wa', 'whatsapp.message', 'a :sus: one')))]
        self.app.store.commit_page('slack', {}, rows[:3], None)
        self.app.store.commit_page('wa', {}, rows[3:], None)
        with self.app.store.connect() as db:
            self.ids = [r[0] for r in db.execute('SELECT id FROM events ORDER BY source_id')]
            self.bodies = {i: rows[n]['body'] for n, i in enumerate(self.ids)}
        self.round()

    def asks(self):
        messages = [{'event_id': i, 'body': self.bodies[i]} for i in self.ids]
        found = emoji_ask.mark(self.app, {'originals': messages[:1], 'around': {'before': messages[1:3], 'after': messages[3:]}})
        return [m['event_id'] for m in (*found['originals'], *found['around']['before'], *found['around']['after']) if m.get('emoji_ask')]

    def act(self, **args):
        return self.app.connect_owner_action('connect_emoji', args, owner_dashboard=True)

    def test_at_one_message_and_gone_after_no(self):
        self.assertEqual(self.asks(), self.ids[:2])  # the page picks one, and says which
        self.act(do='shown', event=self.ids[1])
        self.act(do='shown', event=self.ids[0])
        self.assertEqual(self.asks(), [self.ids[1]])
        self.act(do='no')
        self.assertEqual(self.asks(), [])
        self.assertTrue(slack_emoji.ask(self.account))  # the line on Slack's card stays

    def test_never_where_slack_was_asked_already(self):
        self.scopes.append('asked:emoji')
        with patch.object(slack_api, 'cached_offers', return_value=()):
            self.assertEqual(self.asks(), [])

    def test_allow_goes_to_slack_and_comes_back_to_the_message_once(self):
        with self.assertRaises(OwnerError):
            self.act(do='allow', event=self.ids[0])  # not paired
        self.assertEqual(self.asks(), self.ids[:2])  # nothing started: still offered
        self.app.fleet = type('Fleet', (), {'connect_start': lambda self, source: 'https://cloud.example/connect/start/' + source})()
        self.assertEqual(self.act(do='allow', event=self.ids[0]), {'url': 'https://cloud.example/connect/start/slack'})
        self.assertEqual(self.asks(), [])  # also when it is refused at Slack
        self.assertEqual([self.act(do='back')['event'] for _ in range(2)], [self.ids[0], None])
        self.assertEqual(self.act(do='state', names=[':sus:']), {'emoji': {}})
        self.scopes.append(slack_emoji.SCOPE)
        self.deliver('refresh-slack-1')
        self.assertEqual(list(self.act(do='state', names=[':sus:', ':nobody:', 7])['emoji']), ['sus'])
        self.act(do='allow')  # on Slack's card: no message to go back to
        self.assertIsNone(self.act(do='back')['event'])

    def test_a_hosted_machine_uses_its_own_way_and_only_the_owner_asks(self):
        self.app.config['manage_url'] = 'https://cloud.example/manage'
        self.assertEqual(self.act(do='allow', event=self.ids[0]), {'hosted': True})
        with self.assertRaises(OwnerError):
            self.act(do='else')
        with self.assertRaises(OwnerError):
            self.app.connect_owner_action('connect_emoji', {'do': 'no'})


if __name__ == '__main__':
    unittest.main()
