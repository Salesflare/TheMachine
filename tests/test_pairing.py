"""One-click pairing (machine/fleet/pairing.py) and the address for AIs in Settings, Apps (machine.app.ai_access.ai_reach): the signed request and
pickup, the sealed token opened only for this request, the token file 0600 and the config like `cli.py fleet-pair`,
the Fleet starting live without a restart, and Unpair."""
import contextlib
import importlib.util
import io
import json
import logging
import stat
import tempfile
import threading
import types
import unittest
import urllib.error
import urllib.parse
from pathlib import Path
from unittest.mock import patch

from machine.fleet import core as fleet
from machine.fleet import network_crypto as nc
from machine.fleet import pairing
import machine.main as machine_main

spec = importlib.util.spec_from_file_location('pairing_cli', Path(__file__).parent.parent / 'cli.py')
cli = importlib.util.module_from_spec(spec)
spec.loader.exec_module(cli)


RID = 'R' * 22
PAGE = 'https://app.themachine.computer/pair/' + RID
V1_FIELDS = ('label', 'emails', 'sign', 'box', 'nonce', 'at')  # cloud/device_pair.py on the deployed account
# A v1 box produced by cloud/device_connect.seal_for for request RID and the test box key below.
V1_SEALED = {
    'v': 1, 'alg': 'x25519-hkdf-sha256-hmacctr-box',
    'eph': 'jO4CWP86tOwQEud8PJTb69h/RZKjTJIAgnizTutaMDg=', 'n': 'TVDtqfReVpiZ8DBArHQJTg==',
    'ct': ('fg7UiqIIfGZbU/n8xSMaL2MsRPz6NMNMtZTEXdlRWPtGlShbMiLwUXdRUlo4odiLz7mN778AurT'
           'MyKa5o39D2mzxMUCLI4snausLYFm7wCTwjcdWto+k'),
    'mac': 'Inl8iyrCcMOiUF1gz3jVkR0CJl2n+oC/ZnFet7IRcbU=',
}


def verify(body, fields):
    signed = {k: body[k] for k in fields}
    message = b'tm-device-pair/1\n' + json.dumps(signed, sort_keys=True, separators=(',', ':')).encode()
    return nc.ed25519_verify(nc.unb64(body['sign'], 32), message, nc.unb64(body['sig'], 64))


class Base(unittest.TestCase):
    def setUp(self):
        self.temp = tempfile.TemporaryDirectory()
        self.addCleanup(self.temp.cleanup)
        self.dir = Path(self.temp.name)
        self.config_path = self.dir / 'config.json'
        self.config = {'database': str(self.dir / 'events.sqlite'), 'accounts': [], 'credentials': {}}
        self.config_path.write_text(json.dumps(self.config))
        self.private = pairing.keys(self.config)
        self.public = nc.public_keys(self.private)
        self.posts = []

    def sealed(self, token='fd_' + 'x' * 40, rid=RID, hybrid=True):
        return nc.seal_box({'token': token, 'device': 'dev_1', 'label': 'Desk'}, nc.unb64(self.public['box'], 32),
                           {'p': 'pair', 'r': rid}, info=pairing.BOX_INFO,
                           to_kem=nc.unb64(self.public['kem']) if hybrid else None)

    def post(self, answers):
        def post(path, body):
            self.posts.append((path, body))
            found = answers[path]
            return found.pop(0) if isinstance(found, list) else found
        return post

    def account(self, answers):
        post = self.post(answers)

        def urlopen(req, timeout):
            url = req if isinstance(req, str) else req.full_url
            path = urllib.parse.urlsplit(url).path.removeprefix('/api/fleet')
            key = url if url in answers else path
            found = answers[key] if isinstance(req, str) else post(key, json.loads(req.data or b'null'))
            if isinstance(found, Exception):
                raise found
            response = io.BytesIO(json.dumps(found).encode())
            response.geturl = lambda: url
            return response

        return patch.object(pairing.urllib.request, 'urlopen', urlopen)


class Pairing(Base):
    def test_the_advertised_v2_request_is_signed_with_this_machines_key_and_carries_its_keys(self):
        with self.account({'/health': {'ok': True, 'pairing_version': 2},
                           '/pair-request': {'id': RID, 'url': PAGE, 'code': 'X', 'expires_in': 600}}):
            made = pairing.start(self.config, 'Desk')
        path, body = self.posts[0]
        self.assertEqual(path, '/pair-request')
        self.assertEqual((body['sign'], body['box'], body['keys_sig']), (self.public['sign'], self.public['box'], self.public['sig']))
        self.assertEqual((body['kem'], body['kem_sig']), (self.public['kem'], self.public['kem_sig']))
        fields = V1_FIELDS + ('kem', 'kem_sig')
        self.assertTrue(verify(body, fields))
        self.assertFalse(verify(body, V1_FIELDS))
        body['label'] = 'Other'
        self.assertFalse(verify(body, fields))
        self.assertEqual((made['id'], made['url'], made['version']), (RID, PAGE, 2))
        self.assertRegex(made['code'], r'^[A-Z2-7]{4}-[A-Z2-7]{4}$')

    def test_the_old_address_uses_its_own_advertisement_and_the_same_nonce(self):
        with self.account({fleet.NETWORK + '/api/fleet/health': {'ok': True, 'pairing_version': 2},
                           fleet.NETWORK + '/api/fleet/pair-request': urllib.error.URLError('unreachable'),
                           '/health': {'ok': True}, '/pair-request': {'id': RID, 'url': PAGE}}):
            made = pairing.start(self.config, 'Desk')
        (_, first), (_, second) = self.posts
        self.assertIn('kem', first)
        self.assertNotIn('kem', second)
        self.assertEqual(second['nonce'], first['nonce'])
        self.assertTrue(verify(second, V1_FIELDS))
        self.assertEqual(made['version'], 1)

    def test_only_the_accounts_own_pair_page_is_opened(self):
        for url in ('https://evil.example/pair/' + RID, 'http://app.themachine.computer/pair/' + RID,
                    'https://app.themachine.computer/pair/other', PAGE + '?x=1'):
            with self.account({'/health': {'ok': True}, '/pair-request': {'id': RID, 'url': url}}), self.assertRaises(ValueError):
                pairing.start(self.config, 'Desk')

    def test_pickup_is_signed_and_opens_the_token_only_for_this_request(self):
        post = self.post({'/pair-pickup': [{'state': 'waiting'}, {'state': 'paired', 'sealed': self.sealed()},
                                           {'state': 'paired', 'sealed': self.sealed(rid='O' * 22)}]})
        self.assertEqual(pairing.pickup(self.config, RID, post=post), {'state': 'waiting'})
        got = pairing.pickup(self.config, RID, post=post, version=2)
        self.assertEqual((got['state'], got['token'], got['device']), ('paired', 'fd_' + 'x' * 40, 'dev_1'))
        self.assertEqual(pairing.pickup(self.config, RID, post=post, version=2), {'state': 'gone'})  # for another request
        body = self.posts[0][1]
        message = pairing.PICKUP_PREFIX + json.dumps({k: body[k] for k in ('id', 'nonce', 'at')}, sort_keys=True, separators=(',', ':')).encode()
        self.assertTrue(nc.ed25519_verify(nc.unb64(self.public['sign'], 32), message, nc.unb64(body['sig'], 64)))

    def test_the_token_is_kept_0600_and_in_the_config_like_the_cli(self):
        path = pairing.keep(self.config, self.config_path, 'fd_secret')
        self.assertEqual(path, self.dir / 'fleet-token')
        self.assertEqual(stat.S_IMODE(path.stat().st_mode), 0o600)
        self.assertEqual(path.read_text().strip(), 'fd_secret')
        self.assertEqual(json.loads(self.config_path.read_text())['credentials']['fleet'], str(path))
        self.assertEqual(self.config['credentials']['fleet'], str(path))
        pairing.forget(self.config, self.config_path)
        self.assertFalse(path.exists())
        self.assertNotIn('fleet', json.loads(self.config_path.read_text())['credentials'])


class FakeRelay:
    def __init__(self, answer):
        self.answer, self.calls = answer, []

    def call(self, method, path, body=None, timeout=40):
        self.calls.append((method, path, body))
        return self.answer


class Terminal(Base):
    """`assistant pair`: the same flow from a terminal, and what it prints."""
    TOKEN = 'fd_' + 'x' * 40
    HEALTH = {'/health': {'ok': True, 'pairing_version': 2}, '/pair-request': {'id': RID, 'url': PAGE, 'expires_in': 600}}

    def pair(self, answers, *argv, opens=True, running=False):
        """(exit message or None, everything printed and logged)."""
        out, log = io.StringIO(), io.StringIO()
        handler, root, code = logging.StreamHandler(log), logging.getLogger(), None
        root.addHandler(handler)
        self.addCleanup(root.removeHandler, handler)
        with self.account({**self.HEALTH, **answers}), patch.object(pairing, 'open_page', return_value=opens) as self.opened, \
                patch.object(pairing.time, 'sleep'), patch.object(cli.onboarding, 'service_active', return_value=running), \
                patch.object(cli.onboarding, 'healthy', return_value=True), patch.object(cli.service, 'restart') as self.restart, \
                contextlib.redirect_stdout(out):
            self.restart.return_value.returncode = 0
            try:
                cli.main(['--config', str(self.config_path), 'pair', *argv])
            except SystemExit as error:
                code = str(error)
        self.assertNotIn(self.TOKEN, out.getvalue() + log.getvalue() + str(code))
        return code, out.getvalue()

    def saved(self):
        return json.loads(self.config_path.read_text())['credentials'].get('fleet')

    def test_it_opens_the_page_shows_the_code_and_pairs(self):
        code, out = self.pair({'/pair-pickup': [{'state': 'waiting'}, {'state': 'paired', 'sealed': self.sealed(self.TOKEN)}],
                               '/ai-reach': {'username': 'pat'}}, running=True)
        self.assertIsNone(code)
        self.opened.assert_called_once_with(PAGE)
        self.assertIn(PAGE, out)
        self.assertIn(pairing.code(nc.unb64(self.public['sign'], 32)), out)
        self.assertIn('https://pat.mcp.themachine.computer/mcp', out)
        self.assertEqual(Path(self.saved()).read_text().strip(), self.TOKEN)
        self.restart.assert_called_once()

    def test_without_a_browser_it_says_to_open_the_page_on_any_device(self):
        code, out = self.pair({'/pair-pickup': {'state': 'gone'}}, opens=False)
        self.assertIn('Open this page, on any device:\n  ' + PAGE, out)
        self.assertIn('assistant pair again', code)

    def test_canceled_or_out_of_time_changes_nothing(self):
        self.assertIn('nothing changed', self.pair({'/pair-pickup': {'state': 'gone'}})[0])
        times = iter([1000, 1000, 1000, 1001, 1700])  # the request's own, its end, two looks, and past the end
        with patch.object(pairing.time, 'time', side_effect=lambda: next(times, 1700)):
            made = {'id': RID, 'version': 1, 'until': 1600}
            with self.account({'/pair-pickup': {'state': 'waiting'}}):
                self.assertEqual(pairing.wait(self.config, made, sleep=lambda s: None, clock=pairing.time.time), {'state': 'gone'})
        self.assertIsNone(self.saved())
        self.restart.assert_not_called()

    def test_an_account_that_is_away_for_a_moment_is_asked_again(self):
        answers = {'/pair-pickup': [{'state': 'waiting'}, {'state': 'paired', 'sealed': self.sealed(self.TOKEN)}], '/ai-reach': {}}
        with patch.object(pairing, 'pickup', side_effect=[OSError('away'), ValueError('busy'), {'state': 'paired', 'token': self.TOKEN}]):
            self.assertIsNone(self.pair(answers)[0])
        self.assertTrue(self.saved())

    def test_already_paired_says_so_and_changes_nothing(self):
        path = pairing.keep(self.config, self.config_path, self.TOKEN)
        before = self.config_path.read_text()
        code, out = self.pair({'/ai-reach': {'username': 'pat'}})
        self.assertIsNone(code)
        self.assertIn('paired with your account already', out)
        self.assertEqual((self.config_path.read_text(), path.read_text().strip()), (before, self.TOKEN))
        self.opened.assert_not_called()
        self.assertIsNone(self.pair({'/ai-reach': urllib.error.URLError('away')})[0])  # can't ask now: it stays paired
        self.opened.assert_not_called()

    def test_a_pairing_the_account_dropped_is_made_again(self):
        pairing.keep(self.config, self.config_path, 'fd_old_fixture')
        unknown = urllib.error.HTTPError(PAGE, 401, 'no', {}, io.BytesIO(b'{"error": "unknown machine"}'))
        with patch.object(pairing, 'account', side_effect=[None, {}]):
            self.assertIsNone(self.pair({'/pair-pickup': {'state': 'paired', 'sealed': self.sealed(self.TOKEN)}})[0])
        self.assertEqual(Path(self.saved()).read_text().strip(), self.TOKEN)
        with patch.object(fleet.urllib.request, 'urlopen', side_effect=unknown):
            self.assertIsNone(pairing.account(json.loads(self.config_path.read_text()), lambda: 'fd_old_fixture'))

    def test_json_gives_one_line_per_state(self):
        _, out = self.pair({'/pair-pickup': {'state': 'paired', 'sealed': self.sealed(self.TOKEN)}, '/ai-reach': {'username': 'pat'}}, '--json')
        waiting, paired = map(json.loads, out.splitlines())
        self.assertEqual((waiting['state'], waiting['url'], waiting['opened']), ('waiting', PAGE, True))
        self.assertRegex(waiting['code'], r'^[A-Z2-7]{4}-[A-Z2-7]{4}$')
        self.assertEqual(paired, {'state': 'paired', 'address': 'https://pat.mcp.themachine.computer/mcp'})

    def unpair(self, answer, *argv, running=False):
        out, code = io.StringIO(), None
        with self.account({'/ai-reach': answer}), patch.object(cli.onboarding, 'service_active', return_value=running), \
                patch.object(cli.onboarding, 'healthy', return_value=True), patch.object(cli.service, 'restart') as self.restart, \
                patch.object(cli.ai_reach, 'drop') as self.dropped, contextlib.redirect_stdout(out):
            self.restart.return_value.returncode = 0
            try:
                cli.main(['--config', str(self.config_path), 'unpair', *argv])
            except SystemExit as error:
                code = str(error)
        self.assertNotIn(self.TOKEN, out.getvalue() + str(code))
        return code, out.getvalue()

    def test_unpair_lets_go_here_and_on_the_account(self):
        path = pairing.keep(self.config, self.config_path, self.TOKEN)
        with patch.object(cli.sys.stdin, 'isatty', return_value=False):
            self.assertIn('Nothing changed', self.unpair({'paired': False})[0])  # no one to ask, and no --yes
        with patch.object(cli.sys.stdin, 'isatty', return_value=True), patch('builtins.input', return_value=''):
            self.assertIn('Nothing changed', self.unpair({'paired': False})[1])
        self.assertTrue(self.saved() and path.exists())
        code, out = self.unpair({'paired': False}, '--yes', running=True)
        self.assertIsNone(code)
        self.assertIn('Unpaired. To pair it again', out)
        self.assertEqual((self.saved(), path.exists()), (None, False))
        self.dropped.assert_called_once()
        self.restart.assert_called_once()
        self.assertEqual(json.loads(self.unpair({}, '--yes', '--json')[1]), {'state': 'not-paired'})

    def test_unpair_with_the_account_away_says_to_finish_there(self):
        for away in (urllib.error.URLError('away'), urllib.error.HTTPError('x', 503, 'away', {}, None)):
            pairing.keep(self.config, self.config_path, self.TOKEN)
            code, out = self.unpair(away, '--yes')
            self.assertIsNone(code)
            self.assertIn('press Unpair there too', out)
            self.assertIn('https://app.themachine.computer/account', out)
            self.assertIsNone(self.saved())

    def test_the_page_opens_only_where_a_browser_can(self):
        here = lambda program: '/usr/bin/' + program
        with patch.object(pairing.subprocess, 'Popen') as started, patch.object(pairing.shutil, 'which', side_effect=here), \
                patch.object(pairing.sys, 'platform', 'linux'), patch.object(pairing.service, 'wsl', return_value=False):
            with patch.dict(pairing.os.environ, {'DISPLAY': '', 'WAYLAND_DISPLAY': ''}):
                self.assertFalse(pairing.open_page(PAGE))
            started.assert_not_called()
            with patch.dict(pairing.os.environ, {'DISPLAY': ':0'}):
                self.assertTrue(pairing.open_page(PAGE))
            self.assertEqual(started.call_args.args[0], ['/usr/bin/xdg-open', PAGE])
        # WSL without wslview: Windows gets a file by its own name for it
        only = lambda program: None if program == 'wslview' else here(program)
        with patch.object(pairing.subprocess, 'Popen') as started, patch.object(pairing.shutil, 'which', side_effect=only), \
                patch.object(pairing.sys, 'platform', 'linux'), patch.object(pairing.service, 'wsl', return_value=True), \
                patch.object(pairing.subprocess, 'run', return_value=types.SimpleNamespace(stdout='W:\\open.html\n')) as named:
            self.assertTrue(pairing.open_page(PAGE))
            named.assert_not_called()
            self.assertEqual(started.call_args.args[0], ['/usr/bin/explorer.exe', PAGE])
            self.assertTrue(pairing.open_page('/home/open.html'))
            self.assertEqual(named.call_args.args[0], ['wslpath', '-w', '/home/open.html'])
            self.assertEqual(started.call_args.args[0], ['/usr/bin/explorer.exe', 'W:\\open.html'])


class App(Base):
    def setUp(self):
        super().setUp()
        self.app = object.__new__(machine_main.App)
        self.app.store = machine_main.Store(self.config['database'])
        self.app.config, self.app.config_path, self.app.stop = self.config, self.config_path, threading.Event()
        self.started = []

    def thread(self, target=None, name=None, **kw):
        started = self.started

        class Fake:
            def start(self):
                started.append(name)
        return Fake()

    def test_hosted_shows_its_name_on_the_mcp_host(self):
        self.config.update(manage_url='https://app.themachine.computer/setup', dashboard_host='pat.app.themachine.computer')
        reach = self.app.ai_reach()
        self.assertEqual(reach['address'], 'https://pat.mcp.themachine.computer/mcp')
        self.assertTrue(reach['hosted'])

    def test_get_your_address_pairs_with_the_v1_account_and_starts_the_fleet_live(self):
        self.app.fleet = None
        private = dict(self.private, box=nc.b64(bytes([17]) * 32))
        (self.dir / 'network-keys.json').write_text(json.dumps(private))
        self.assertEqual(self.app.ai_reach(), {'hosted': False, 'paired': False, 'name': None, 'address': None, 'shared': None, 'pairing': None})
        with self.account({'/health': {'ok': True}, '/pair-request': {'id': RID, 'url': PAGE, 'expires_in': 600},
                           '/pair-pickup': [{'state': 'waiting'}, {'state': 'paired', 'sealed': V1_SEALED}]}), \
                patch.object(threading, 'Thread', self.thread):
            out = self.app.action('ai_pair_start', {}, owner_dashboard=True)
            self.assertEqual((out['url'], out['state']), (PAGE, 'waiting'))
            path, body = self.posts[0]
            self.assertEqual(path, '/pair-request')
            self.assertEqual(set(body), {*V1_FIELDS, 'sig', 'keys_sig'})
            self.assertTrue(verify(body, V1_FIELDS))
            self.assertEqual(self.app.action('ai_pair_state', {}, owner_dashboard=True)['state'], 'waiting')
            guard = threading.Lock()
            guard.acquire()
            self.app.ai_pair_watch(guard, wait=lambda s: None)
        self.assertIsNotNone(self.app.fleet)  # live, no restart
        self.assertEqual(self.started[:3], ['pair-watch', 'fleet', 'bug-queue'])  # and mcp-reach with cryptography (test_ai_reach)
        token = self.dir / 'fleet-token'
        self.assertEqual(stat.S_IMODE(token.stat().st_mode), 0o600)
        self.assertEqual(token.read_text().strip(), 'fd_' + 'x' * 40)
        self.assertEqual(json.loads(self.config_path.read_text())['credentials']['fleet'], str(self.dir / 'fleet-token'))
        self.app.fleet.relay = FakeRelay({'username': 'pat', 'hosted': False})
        state = self.app.action('ai_pair_state', {'fresh': True}, owner_dashboard=True)
        self.assertEqual((state['state'], state['reach']['address']), ('paired', 'https://pat.mcp.themachine.computer/mcp'))

    def test_an_advertised_v2_request_refuses_a_v1_reply(self):
        self.app.fleet = None
        with self.account({'/health': {'ok': True, 'pairing_version': 2}, '/pair-request': {'id': RID, 'url': PAGE},
                           '/pair-pickup': {'state': 'paired', 'sealed': self.sealed(hybrid=False)}}), \
                patch.object(threading, 'Thread', self.thread):
            self.app.action('ai_pair_start', {}, owner_dashboard=True)
            self.app.ai_pair_watch(self.app.ai_pair_lock, wait=lambda s: None)
        self.assertEqual(self.app.ai_reach()['pairing']['state'], 'gone')
        self.assertFalse((self.dir / 'fleet-token').exists())

    def test_pair_again_keeps_the_old_token_until_pickup_and_starts_a_new_loop(self):
        token = pairing.keep(self.config, self.config_path, 'fd_old_fixture')
        self.app.fleet = old = fleet.Fleet(self.app.store.connect, self.config, lambda: token.read_text().strip())
        old.off = old.pair_again = True
        self.app.fleet_stop = old_stop = threading.Event()
        next_token = 'fd_' + 'b' * 40
        with self.account({'/health': {'ok': True, 'pairing_version': 2}, '/pair-request': {'id': RID, 'url': PAGE},
                           '/pair-pickup': {'state': 'paired', 'sealed': self.sealed(token=next_token)}}), \
                patch.object(threading, 'Thread', self.thread):
            self.assertEqual(self.app.action('ai_pair_start', {}, owner_dashboard=True)['state'], 'waiting')
            pending = self.app.action('ai_pair_state', {'fresh': True}, owner_dashboard=True)
            self.assertEqual((pending['state'], pending['reach']['paired']), ('waiting', False))
            self.assertEqual(token.read_text().strip(), 'fd_old_fixture')
            self.assertFalse(old_stop.is_set())
            self.app.ai_pair_watch(self.app.ai_pair_lock, wait=lambda s: None)
        self.assertTrue(old_stop.is_set())
        self.assertIsNot(self.app.fleet, old)
        self.assertFalse(self.app.fleet.pair_again)
        self.assertEqual(token.read_text().strip(), next_token)
        self.assertEqual(self.started[:3], ['pair-watch', 'fleet', 'bug-queue'])

    def test_a_page_nobody_confirmed_ends(self):
        self.app.fleet = None
        with self.account({'/health': {'ok': True}, '/pair-request': {'id': RID, 'url': PAGE}, '/pair-pickup': {'state': 'gone'}}), \
                patch.object(threading, 'Thread', self.thread):
            self.app.action('ai_pair_start', {}, owner_dashboard=True)
            guard = threading.Lock()
            guard.acquire()
            self.app.ai_pair_watch(guard, wait=lambda s: None)
        self.assertIsNone(self.app.fleet)
        self.assertEqual(self.app.ai_reach()['pairing']['state'], 'gone')
        self.assertFalse((self.dir / 'fleet-token').exists())

    def test_paired_without_a_name_goes_to_the_account_and_unpair_drops_the_token(self):
        pairing.keep(self.config, self.config_path, 'fd_secret')
        self.app.fleet = object.__new__(fleet.Fleet)
        self.app.fleet.relay = relay = FakeRelay({'username': None})
        reach = self.app.ai_reach()
        self.assertEqual((reach['paired'], reach['address']), (True, None))
        self.assertEqual(self.app.action('ai_pair_start', {}, owner_dashboard=True)['state'], 'name')
        with self.assertRaises(ValueError):
            self.app.action('ai_pair_start', {}, owner_dashboard=False)  # the owner's own, from the dashboard
        view = self.app.action('ai_unpair', {}, owner_dashboard=True)
        self.assertIn(('POST', '/ai-reach', {'on': False}), relay.calls)
        self.assertIsNone(self.app.fleet)
        self.assertFalse(view['reach']['paired'])
        self.assertFalse((self.dir / 'fleet-token').exists())
        self.assertNotIn('fleet', json.loads(self.config_path.read_text())['credentials'])

    def test_the_account_away_says_so(self):
        self.app.fleet = object.__new__(fleet.Fleet)

        class Away:
            def call(self, *args, **kwargs):
                raise fleet.Unavailable('away')
        self.app.fleet.relay = Away()
        self.assertTrue(self.app.ai_reach()['away'])


if __name__ == '__main__':
    unittest.main()
