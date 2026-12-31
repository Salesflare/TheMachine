"""Sign in with Intercom for a paired self-hosted Machine, started on its own dashboard: the Machine signs a start
request with its own key (machine/fleet/core.py connect_start), the control plane seals the token for this Machine's own key
(network_crypto.open_box), the Fleet picks it up once when the inbox says one waits (connects_round), and
onboarding.connect_delivered checks it (GET /me) before keeping it, turning replies on only for the owner's own
sign-in. No live calls: Intercom is the fake from test_intercom_replies, the relay a stub."""
import contextlib
import json
import logging
import sqlite3
import time
from pathlib import Path
import tempfile
import unittest
from unittest.mock import patch

from machine.bot import adding
from machine.fleet import core as fleet
from machine.fleet import network
from machine.fleet import network_crypto as nc
from machine.owner_error import OwnerError
import onboarding
from test_intercom_replies import Fake, REPLY
from test_connectors import FOR_ONBOARDING
import machine.main as machine_main

TOKEN = REPLY


def context(device, cid):
    return {'p': 'connect', 't': device, 'r': cid}


class Sealing(unittest.TestCase):
    def test_only_this_machine_opens_it_and_only_bound_to_this_connect(self):
        private = nc.new_keys()
        box = nc.unb64(nc.public_keys(private)['box'], 32)
        env = nc.seal_box({'command': 'connect'}, box, context('dev_1', 'dc_1'))
        self.assertEqual(nc.open_box(env, private, context('dev_1', 'dc_1')), {'command': 'connect'})
        for ctx in (context('dev_2', 'dc_1'), context('dev_1', 'dc_2')):
            with self.assertRaises(nc.SealError):
                nc.open_box(env, private, ctx)
        with self.assertRaises(nc.SealError):
            nc.open_box(env, nc.new_keys(), context('dev_1', 'dc_1'))  # another Machine's key
        with self.assertRaises(nc.SealError):
            nc.open_box({**env, 'alg': nc.ALG}, private, context('dev_1', 'dc_1'))  # never taken for a Machine's message
        changed = {**env, 'ct': nc.b64(bytes([nc.unb64(env['ct'])[0] ^ 1]) + nc.unb64(env['ct'])[1:])}
        with self.assertRaises(nc.SealError):
            nc.open_box(changed, private, context('dev_1', 'dc_1'))


class Relay:
    """The control plane's side, as seen by the Machine: connects waiting, handed out once, results recorded."""

    def __init__(self, private, items):
        self.private, self.items, self.calls = private, items, []
        self.start_url = 'https://app.themachine.computer/connect/start/' + 'A' * 32
        self.signins, self.refuse = None, ()  # GET /signins (None: a control plane from before), starts it refuses

    def call(self, method, path, body=None, timeout=40):
        self.calls.append((method, path, body))
        if (method, path) == ('GET', '/signins'):
            if self.signins is None:
                raise fleet.Off()
            return {'signins': self.signins}
        if (method, path) == ('POST', '/connect-start'):
            if body['source'] in self.refuse:
                raise ValueError(fleet.SIGNIN_REFUSED)  # as the control plane's 400 reaches fleet.NetworkClient.call
            return {'url': self.start_url}
        if (method, path) == ('GET', '/connects'):
            items, self.items = self.items, []
            return {'device': 'dev_1', 'connects': items}
        return {'ok': True}


def fleet_with(test, items, config=None):
    """A Fleet as on a paired self-hosted Machine, its relay a stub, its state in a temporary database."""
    temp = tempfile.TemporaryDirectory()
    test.addCleanup(temp.cleanup)
    f = fleet.Fleet.__new__(fleet.Fleet)

    @contextlib.contextmanager
    def connect():
        db = sqlite3.connect(Path(temp.name) / 'fleet.sqlite')
        try:
            with db:
                yield db
        finally:
            db.close()
    f.connect = connect
    with f.connect() as db:
        fleet.ensure(db)
    f.config = config or {'credentials': {'fleet': '/token'}, 'accounts': []}
    f.private = nc.new_keys()
    f.relay = Relay(f.private, items)
    f.connects_due, f.got = False, []
    f.connect_delivered = lambda body: f.got.append(body) or {'ok': True, 'name': 'Example Support', 'replies': True}
    return f


class Start(unittest.TestCase):
    """Only this Machine starts a sign-in for itself: the request is signed with its own sign key."""

    def test_signed_with_its_own_key_and_only_the_control_planes_start_link_is_opened(self):
        f = fleet_with(self, [])
        self.assertEqual(f.signin_state('intercom'), {'state': 'none'})
        with self.assertLogs(fleet.LOG, logging.INFO) as logs:
            self.assertEqual(f.connect_start('intercom'), f.relay.start_url)
        [(method, path, body)] = f.relay.calls
        self.assertEqual((method, path), ('POST', '/connect-start'))
        self.assertEqual(set(body), {'source', 'another', 'nonce', 'at', 'sig'})
        self.assertEqual((body['source'], body['another']), ('intercom', False))
        self.assertLess(abs(body['at'] - time.time()), 5)
        # as the control plane checks it (device_connect.start_message), with the sign key this Machine published
        message = fleet.START_PREFIX + json.dumps({k: body[k] for k in ('source', 'another', 'nonce', 'at')}, sort_keys=True, separators=(',', ':')).encode()
        sign = nc.unb64(nc.public_keys(f.private)['sign'], 32)
        self.assertTrue(nc.ed25519_verify(sign, message, nc.unb64(body['sig'], 64)))
        self.assertFalse(nc.ed25519_verify(sign, message.replace(b'"another":false', b'"another":true'), nc.unb64(body['sig'], 64)))
        self.assertNotIn(f.relay.start_url.rsplit('/', 1)[1], '\n'.join(logs.output))  # the link is not logged
        self.assertEqual(f.signin_state('intercom'), {'state': 'started'})
        self.assertEqual(f.signin_state('intercom', clock=lambda: time.time() + fleet.SIGNIN_EXPIRES + 1), {'state': 'stopped'})
        nonce = body['nonce']
        f.connect_start('intercom')
        self.assertNotEqual(f.relay.calls[-1][2]['nonce'], nonce)  # a new one each time

    def test_anything_but_the_start_page_of_its_own_control_plane_is_refused(self):
        for url in ('https://evil.example/connect/start/' + 'A' * 32, 'http://app.themachine.computer/connect/start/' + 'A' * 32,
                    'https://app.themachine.computer/login?next=x', 'https://app.themachine.computer/connect/start/' + 'A' * 32 + '?x=1', ''):
            f = fleet_with(self, [])
            f.relay.start_url = url
            with self.assertRaises(ValueError):
                f.connect_start('intercom')
            self.assertEqual(f.signin_state('intercom'), {'state': 'none'})

    def test_only_listed_sources_and_only_with_keys(self):
        f = fleet_with(self, [])
        with self.assertRaises(ValueError):
            f.connect_start('gmail')
        f.relay.private = None
        with self.assertRaises(ValueError):
            f.connect_start('intercom')
        self.assertEqual(f.relay.calls, [])


class AddToSlack(unittest.TestCase):
    """The Machine in Slack, added from Connections (machine/bot/adding.py)."""
    FLEET, PAGE = 'fl_0123456789abcdef', 'https://app.themachine.computer/slack/bot?fleet=fl_0123456789abcdef'

    def start(self, f, **how):
        config = {'slack_bot': True, 'manage_url': 'https://app.themachine.computer/setup'}
        return adding.start(f, config, self.FLEET, **how)['url']

    def test_the_fleet_and_the_desktop_app_are_signed_too_and_nothing_waits_here(self):
        f = fleet_with(self, [])
        self.assertEqual(self.start(f, files=True, desktop=True), f.relay.start_url)
        [(_, path, body)] = f.relay.calls
        self.assertEqual((path, body['source'], body['another'], body['fleet'], body['desktop']), ('/connect-start', 'slack_bot', True, self.FLEET, True))
        # as the control plane checks it (device_connect.start_message)
        message = fleet.START_PREFIX + json.dumps({k: v for k, v in body.items() if k != 'sig'}, sort_keys=True, separators=(',', ':')).encode()
        self.assertTrue(nc.ed25519_verify(nc.unb64(nc.public_keys(f.private)['sign'], 32), message, nc.unb64(body['sig'], 64)))
        self.assertEqual(f.signin_state('slack_bot'), {'state': 'none'})

    def test_a_cloud_that_cannot_start_it_or_no_keys_yet_opens_its_page(self):
        f = fleet_with(self, [])
        f.relay.refuse = ('slack_bot',)
        self.assertEqual(self.start(f), self.PAGE)
        self.assertEqual(self.start(f), self.PAGE)
        self.assertEqual(len(f.relay.calls), 2)  # asked each time: it may be there by then
        f.relay.private = None
        self.assertEqual(self.start(f), self.PAGE)

    def test_only_for_a_fleet_with_an_account_and_the_switch_on(self):
        f = fleet_with(self, [])
        for config, ref in (({'manage_url': 'https://app.themachine.computer/setup'}, self.FLEET), ({'slack_bot': True}, self.FLEET),
                            ({'slack_bot': True, 'manage_url': 'https://app.themachine.computer/setup'}, 'work&x=1')):
            with self.assertRaises(OwnerError):
                adding.start(f, config, ref)
        self.assertEqual(f.relay.calls, [])


class Available(unittest.TestCase):
    """Only the sign-ins the control plane has an app for are offered (GET /signins, kept a few minutes); one it
    refuses anyway is SigninUnavailable, so the dashboard opens the other way instead of a tab."""

    def test_the_list_is_asked_once_kept_and_asked_again_later(self):
        f = fleet_with(self, [])
        f.relay.signins = ['intercom', 'google', 'not-a-source']
        self.assertEqual(f.signins(clock=lambda: 1000), frozenset({'intercom', 'google'}))
        f.relay.signins = ['intercom']
        self.assertEqual(f.signins(clock=lambda: 1000 + fleet.SIGNINS_FRESH - 1), frozenset({'intercom', 'google'}))
        self.assertEqual(len(f.relay.calls), 1)
        self.assertEqual(f.signins(clock=lambda: 1000 + fleet.SIGNINS_FRESH + 1), frozenset({'intercom'}))
        self.assertEqual(f.relay.calls, [('GET', '/signins', None)] * 2)

    def test_a_control_plane_that_cannot_say_offers_each(self):
        f = fleet_with(self, [])  # GET /signins: 404 there
        self.assertIsNone(f.signins())
        self.assertEqual(f.connect_start('stripe'), f.relay.start_url)

    def test_a_refused_start_is_unavailable_and_not_asked_again(self):
        f = fleet_with(self, [])
        f.relay.refuse = ('stripe',)
        with self.assertRaises(fleet.SigninUnavailable):
            f.connect_start('stripe')
        self.assertEqual(f.signin_state('stripe'), {'state': 'none'})
        self.assertNotIn('stripe', f.signins())  # kept as refused, no list asked for
        calls = len(f.relay.calls)
        with self.assertRaises(fleet.SigninUnavailable):
            f.connect_start('stripe')
        self.assertEqual(len(f.relay.calls), calls)  # known now: no request that is refused anyway
        self.assertEqual(f.connect_start('intercom'), f.relay.start_url)

    def test_one_not_in_the_list_is_not_started(self):
        f = fleet_with(self, [])
        f.relay.signins = ['intercom']
        f.signins()
        with self.assertRaises(fleet.SigninUnavailable):
            f.connect_start('stripe')
        self.assertNotIn('/connect-start', [c[1] for c in f.relay.calls])

    def test_other_refusals_stay_as_they_are(self):
        f = fleet_with(self, [])
        f.relay.call = lambda *a, **k: (_ for _ in ()).throw(ValueError('That Machine is not paired.'))
        with self.assertRaisesRegex(ValueError, 'not paired') as caught:
            f.connect_start('intercom')
        self.assertNotIsInstance(caught.exception, fleet.SigninUnavailable)


class Round(unittest.TestCase):
    def fleet_with(self, items):
        return fleet_with(self, items)

    def sealed(self, f, cid, body):
        keys = nc.check_keys(nc.public_keys(f.private))
        return {'id': cid, 'sealed': nc.seal_box(body, keys['box'], context('dev_1', cid), to_kem=keys['kem'])}

    def test_picked_up_when_the_inbox_says_so_opened_connected_and_reported(self):
        f = self.fleet_with([])
        body = {'command': 'connect', 'args': {'source': 'intercom', 'secrets': {'Intercom access token': TOKEN}, 'replies': True}}
        f.relay.items = [self.sealed(f, 'dc_1', body)]
        self.assertEqual(f.connects_round(), [])  # nothing said one waits: no call at all
        self.assertEqual(f.relay.calls, [])
        f.connects_due = True
        with self.assertLogs(fleet.LOG, logging.DEBUG) as logs:
            fleet.LOG.debug('start')
            self.assertEqual(f.connects_round(), ['dc_1'])
        self.assertEqual(f.got, [body])
        self.assertEqual(f.relay.calls[-1], ('POST', '/connects', {'id': 'dc_1', 'result': {'ok': True, 'name': 'Example Support', 'replies': True}}))
        self.assertNotIn(TOKEN, '\n'.join(logs.output))
        self.assertFalse(f.connects_due)
        # what the dashboard shows
        self.assertEqual(f.signin_state('intercom'), {'state': 'done', 'name': 'Example Support', 'replies': True})

    def test_one_it_cannot_open_is_reported_and_never_connected(self):
        f = self.fleet_with([])
        other = nc.new_keys()
        env = nc.seal_box({'command': 'connect'}, nc.unb64(nc.public_keys(other)['box'], 32), context('dev_1', 'dc_9'))
        f.relay.items, f.connects_due = [{'id': 'dc_9', 'sealed': env}], True
        f.connect_start('intercom')
        f.connects_round()
        self.assertEqual(f.got, [])
        self.assertEqual(f.signin_state('intercom')['state'], 'failed')  # the dashboard says so
        method, path, body = f.relay.calls[-1]
        self.assertEqual((method, path, body['result']['ok']), ('POST', '/connects', False))

    def test_the_inbox_hint_sets_it_due(self):
        source = Path(fleet.__file__).read_text()
        self.assertIn("if found.get('connects'):\n            self.connects_due = True", source)


class ConnectDelivered(unittest.TestCase):
    def setUp(self):
        self.temp = tempfile.TemporaryDirectory()
        self.addCleanup(self.temp.cleanup)
        root = Path(self.temp.name)
        self.path = root / 'config.json'
        self.path.write_text(json.dumps({'database': str(root / 'events.sqlite'), 'credentials': {}, 'accounts': []}))
        self.fake = Fake(self)
        patch('urllib.request.OpenerDirector.open', side_effect=self.fake.respond).start()
        patch.object(onboarding, 'assistant', return_value=FOR_ONBOARDING).start()
        self.addCleanup(patch.stopall)

    def args(self, **change):
        return {'source': 'intercom', 'answers': {}, 'secrets': {'Intercom access token': TOKEN}, **change}

    def test_checked_then_kept_and_replies_only_from_the_owners_own_sign_in(self):
        self.assertEqual(onboarding.connect_delivered(self.path, self.args(replies=True)), {'ok': True, 'name': 'Example Support', 'replies': True})
        config = json.loads(self.path.read_text())
        [account] = config['accounts']
        self.assertEqual((account['workspace_id'], account['admin_id'], account['reply_admin_id']), ('abc123', '42', '42'))
        self.assertNotIn(TOKEN, self.path.read_text())
        self.assertEqual(self.fake.requests[0][:2], ('GET', '/me'))  # checked before it is kept
        self.assertEqual(self.fake.writes(), [])  # nothing sent to check it

    def test_without_the_replies_flag_it_only_reads(self):
        self.assertEqual(onboarding.connect_delivered(self.path, self.args()), {'ok': True, 'name': 'Example Support'})
        [account] = json.loads(self.path.read_text())['accounts']
        self.assertNotIn('reply_credential', account)
        self.assertTrue(account['intercom_oauth'])  # still a sign-in: a Fleet share asks for the read-only one

    def test_a_sign_in_never_writes_over_one_from_a_fleet_grant(self):
        config = json.loads(self.path.read_text())
        shared = Path(self.temp.name) / 'shared.env'
        shared.write_text('fixture-shared-token\n')
        config['credentials']['intercom'] = str(shared)
        config['accounts'].append({'id': 'intercom', 'service': 'intercom', 'transport': 'api', 'boundary': 'work:Acme', 'credential': 'intercom',
                                   'workspace_id': 'abc123', 'shared': {'fleet': 'fl_1', 'grant': 'g' * 32, 'by': 'fm_2'}})
        self.path.write_text(json.dumps(config))
        onboarding.connect_delivered(self.path, self.args())
        self.assertEqual(shared.read_text().strip(), 'fixture-shared-token')
        accounts = json.loads(self.path.read_text())['accounts']
        self.assertEqual(len(accounts), 2)
        self.assertNotIn('intercom_oauth', accounts[0])

    def test_a_token_intercom_turns_down_is_not_kept(self):
        self.fake.me['app']['id_code'] = 'bad code!'  # not a profile that checks out
        with self.assertRaises(onboarding.SetupError):
            onboarding.connect_delivered(self.path, self.args(replies=True))
        self.assertEqual(json.loads(self.path.read_text())['accounts'], [])

    def test_only_listed_sources_and_only_the_key_they_ask_for(self):
        for args in (self.args(source='gmail'), self.args(source='github'), self.args(secrets={}),
                     self.args(secrets={'Intercom access token': TOKEN, 'Other': 'x' * 10}),
                     self.args(secrets={'Intercom access token': 'has space in it'}), 'not a dict'):
            with self.assertRaises(onboarding.SetupError):
                onboarding.connect_delivered(self.path, args)
        self.assertEqual(self.fake.requests, [])


class TrelloDelivered(unittest.TestCase):
    """Sign in with Trello on a paired self-hosted Machine: the app's key and the read-only token, with the board picked
    on the way back, checked with a real read of that board before they are kept (no live calls)."""

    def setUp(self):
        self.temp = tempfile.TemporaryDirectory()
        self.addCleanup(self.temp.cleanup)
        root = Path(self.temp.name)
        self.path = root / 'config.json'
        self.path.write_text(json.dumps({'database': str(root / 'events.sqlite'), 'credentials': {}, 'accounts': []}))
        self.seen = []
        patch('urllib.request.urlopen', side_effect=self.respond).start()
        patch.object(onboarding, 'assistant', return_value=FOR_ONBOARDING).start()
        self.addCleanup(patch.stopall)
        self.credential = json.dumps({'key': 'f' * 32, 'token': 'ATTA' + 'b' * 60}, separators=(',', ':'))

    def respond(self, request, timeout=None):
        import io
        self.seen.append((request.get_method(), request.full_url, request.get_header('Authorization')))
        if '/actions' in request.full_url:
            return io.BytesIO(b'[]')
        return io.BytesIO(json.dumps({'id': 'b' * 24, 'shortLink': 'Board001', 'name': 'Example board'}).encode())

    def args(self, **change):
        return {'source': 'trello', 'answers': {'Trello board': 'https://trello.com/b/Board001'},
                'secrets': {'Trello token': self.credential}, **change}

    def test_checked_with_a_read_of_the_board_then_kept_out_of_the_config(self):
        self.assertEqual(onboarding.connect_delivered(self.path, self.args()), {'ok': True, 'name': 'Trello'})
        config = json.loads(self.path.read_text())
        [account] = config['accounts']
        self.assertEqual((account['service'], account['board']), ('trello', 'https://trello.com/b/Board001'))
        self.assertNotIn('ATTA', self.path.read_text())
        self.assertNotIn('api_key', account)
        self.assertEqual(json.loads(Path(config['credentials'][account['credential']]).read_text()),
                         json.loads(self.credential))
        self.assertTrue(self.seen and all(m == 'GET' and u.startswith('https://api.trello.com/1/boards/Board001') for m, u, _ in self.seen))
        self.assertTrue(all('ATTA' not in u and 'ATTA' in h for _, u, h in self.seen))  # the token in the header, never the address

    def test_only_the_trello_token_it_asks_for(self):
        for args in (self.args(secrets={}), self.args(secrets={'Trello token': self.credential, 'API key': 'x' * 10}),
                     self.args(secrets={'Trello token': 'has space in it'})):
            with self.assertRaises(onboarding.SetupError):
                onboarding.connect_delivered(self.path, args)
        self.assertEqual(self.seen, [])


class Dashboard(unittest.TestCase):
    """Connections, + Add on a self-hosted Machine: Sign in with Intercom once paired, else pair first."""

    def app(self, paired=True, manage=None):
        temp = tempfile.TemporaryDirectory()
        self.addCleanup(temp.cleanup)
        path = Path(temp.name) / 'config.json'
        config = {'accounts': [], 'database': str(Path(temp.name) / 'events.sqlite'), **({'manage_url': manage} if manage else {})}
        path.write_text(json.dumps(config))
        app = object.__new__(machine_main.App)
        app.config, app.config_path = config, path
        app.fleet = fleet_with(self, []) if paired else None
        return app

    def test_paired_it_signs_in_and_follows_how_it_goes(self):
        app = self.app()
        found = app.action('connect_sources', {}, owner_dashboard=True)
        [intercom] = [x for x in found['sources'] if x['service'] == 'intercom']
        self.assertTrue(intercom['signin'])
        [trello] = [x for x in found['sources'] if x['service'] == 'trello']
        self.assertEqual(trello['signin'], 'trello')  # Sign in with Trello too, through the control plane
        self.assertEqual((found['paired'], found['pair_url']), (True, fleet.PAIR_PAGE))
        with self.assertRaises(ValueError):
            app.action('connect_signin', {'name': 'intercom'})  # only from the owner's dashboard
        self.assertEqual(app.action('connect_signin', {'name': 'intercom'}, owner_dashboard=True),
                         {'url': app.fleet.relay.start_url, 'state': 'started'})
        self.assertEqual(app.action('connect_signin_state', {'name': 'intercom'}, owner_dashboard=True), {'state': 'started'})
        for name in ('github', 'whatsapp', ''):  # Gmail signs in with Google: test_device_grants.py; Slack: where the control plane opens it
            with self.assertRaises(ValueError):
                app.action('connect_signin', {'name': name}, owner_dashboard=True)

    def test_google_meet_shows_only_where_the_control_plane_opens_it(self):
        # It has no other way to connect: while its Google app is in Testing, the control plane opens it for some owners only
        def offered(app):
            return 'google_meet' in [x['service'] for x in app.action('connect_sources', {}, owner_dashboard=True)['sources']]
        app = self.app()
        app.fleet.relay.signins = ['google', 'google_meet']
        self.assertTrue(offered(app))
        app = self.app()
        app.fleet.relay.signins = ['google']  # not open for this owner
        self.assertFalse(offered(app))
        self.assertFalse(offered(self.app()))  # a control plane that can't say
        self.assertFalse(offered(self.app(paired=False)))  # not paired: nothing to sign in through

    def test_one_the_control_plane_has_no_app_for_shows_the_other_way(self):
        app = self.app()
        app.fleet.relay.signins = ['intercom', 'google', 'microsoft', 'microsoft_docs', 'zoom']  # no Stripe app there
        found = app.action('connect_sources', {}, owner_dashboard=True)
        marks = {x['service']: (x.get('signin'), bool(x.get('signin_off'))) for x in found['sources'] if x.get('signin')}
        self.assertEqual(marks['stripe'], ('stripe', True))
        self.assertEqual(marks['intercom'], ('intercom', False))
        self.assertEqual(marks['gmail'], ('google', False))
        self.assertEqual(app.action('connect_signin', {'name': 'stripe'}, owner_dashboard=True), {'state': 'unavailable'})
        self.assertNotIn('/connect-start', [c[1] for c in app.fleet.relay.calls])

    def test_a_start_refused_anyway_is_unavailable_not_an_error(self):
        app = self.app()  # a control plane from before: no list, so each is offered
        app.fleet.relay.refuse = ('stripe',)
        found = app.action('connect_sources', {}, owner_dashboard=True)
        self.assertFalse(any(x.get('signin_off') for x in found['sources']))
        self.assertEqual(app.action('connect_signin', {'name': 'stripe'}, owner_dashboard=True), {'state': 'unavailable'})
        [stripe] = [x for x in app.action('connect_sources', {}, owner_dashboard=True)['sources'] if x['service'] == 'stripe']
        self.assertTrue(stripe['signin_off'])

    def test_not_paired_it_says_pair_first(self):
        app = self.app(paired=False)
        found = app.action('connect_sources', {}, owner_dashboard=True)
        self.assertFalse(found['paired'])
        with self.assertRaisesRegex(ValueError, 'Pair this Machine first'):
            app.action('connect_signin', {'name': 'intercom'}, owner_dashboard=True)

    def test_a_hosted_machine_keeps_its_setup_page(self):
        app = self.app(manage='https://app.example.org/setup')
        found = app.action('connect_sources', {}, owner_dashboard=True)
        self.assertNotIn('paired', found)
        self.assertFalse(any(x.get('signin') for x in found['sources']))
        # Google, Microsoft, Zoom, Stripe and Intercom sign in from + Add, by the control plane's own flow (POST /_machine/connect)
        signins = {x['service']: x['hosted_signin'] for x in found['sources'] if x.get('hosted_signin')}
        self.assertEqual({k: signins.get(k) for k in ('gmail', 'calendar', 'outlook', 'outlook_calendar', 'zoom', 'stripe', 'intercom', 'trello')},
                         {'gmail': 'google', 'calendar': 'google', 'outlook': 'microsoft', 'outlook_calendar': 'microsoft', 'zoom': 'zoom',
                          'stripe': 'stripe', 'intercom': 'intercom', 'trello': 'trello'})
        self.assertNotIn('docs', signins)  # Docs keeps its own consent on the account page
        with self.assertRaises(ValueError):
            app.action('connect_signin', {'name': 'intercom'}, owner_dashboard=True)


if __name__ == '__main__':
    unittest.main()
