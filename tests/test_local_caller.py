"""machine/web/local_caller.py: the login Tailscale Serve sends counts from Serve, and everything unclear counts as before."""
import http.client
import os
import socket
import sys
import tempfile
import threading
import types
import unittest
from pathlib import Path
from unittest import mock

from machine.web import local_caller
from test_owner_boundary import OwnerBoundary as Dashboard, a, patch_everywhere

HOST = 'machine.example:8443'
OTHER = os.getuid() + 4321 if hasattr(os, 'getuid') else 4321
SERVE = {'Web': {HOST: {'Handlers': {'/': {'Proxy': 'http://127.0.0.1:8787'}}}}}
CONFIG = {'dashboard_host': HOST, 'port': 8787}


@unittest.skipIf(os.name == 'nt', 'accounts as on Linux and macOS')
class Rule(unittest.TestCase):
    def counts(self, uid, config=CONFIG, host=HOST, found=SERVE, daemon=0):
        local_caller._SERVE.clear()
        self.addCleanup(local_caller._SERVE.clear)
        with mock.patch.object(local_caller.serve_heal, 'status', return_value=found), \
             mock.patch.object(local_caller, 'daemon_uid', return_value=daemon):
            return local_caller.may_send_login(config, host, uid)

    def test_serve_root_and_the_machines_own_account_count(self):
        self.assertTrue(self.counts(0))
        self.assertTrue(self.counts(os.getuid()))
        self.assertTrue(self.counts(OTHER, daemon=OTHER))  # a tailscaled that doesn't run as root

    def test_another_account_does_not_where_serve_answers_the_address(self):
        self.assertFalse(self.counts(OTHER))
        self.assertFalse(self.counts(OTHER, daemon=OTHER + 1))
        self.assertFalse(self.counts(local_caller.GONE))

    def test_what_cannot_be_told_counts_as_before(self):
        self.assertTrue(self.counts(None))  # macOS, or a table that says nothing
        self.assertTrue(self.counts(OTHER, daemon=None))
        self.assertTrue(self.counts(OTHER, found=None))
        self.assertTrue(self.counts(OTHER, found={}))  # another proxy that sends the same header
        self.assertTrue(self.counts(OTHER, host='other.example'))
        elsewhere = {'Web': {HOST: {'Handlers': {'/': {'Proxy': 'http://127.0.0.1:9000'}}}}}
        self.assertTrue(self.counts(OTHER, found=elsewhere))  # Serve in front of another proxy

    def test_hosted_machines_and_other_systems_look_nothing_up(self):
        for platform, config, looks in (('linux', CONFIG, True), ('darwin', CONFIG, False), ('win32', CONFIG, False),
                                        ('linux', {**CONFIG, 'manage_url': 'https://app.themachine.computer/'}, False)):
            with mock.patch.object(local_caller.sys, 'platform', platform):
                self.assertIs(local_caller.looks_up(config), looks)
        with mock.patch.object(local_caller, '_serve', side_effect=AssertionError('asked')):
            self.assertFalse(local_caller.serve_answers({**CONFIG, 'manage_url': 'https://app.themachine.computer/'}, HOST))


class Reading(unittest.TestCase):
    """Serve's status, read once for every request and never waited for longer than WAIT."""
    def setUp(self):
        local_caller._SERVE.clear()
        self.addCleanup(local_caller._SERVE.clear)
        self.now, self.found, self.reads, self.go = 100.0, SERVE, 0, threading.Event()
        self.go.set()

        def status():
            self.reads += 1
            self.go.wait(10)
            return self.found
        for patcher in (mock.patch.object(local_caller.serve_heal, 'status', status), mock.patch.object(local_caller, 'daemon_uid', return_value=0),
                        mock.patch.object(local_caller.time, 'monotonic', lambda: self.now)):
            patcher.start()
            self.addCleanup(patcher.stop)

    def settled(self):
        if busy := local_caller._SERVE.get('busy'):
            self.assertTrue(busy.wait(10))

    def test_serve_off_or_unreadable_holds_a_few_seconds_only(self):
        for found in (None, {}):
            local_caller._SERVE.clear()
            self.found = found
            self.assertEqual(local_caller._serve()[0], found)
            self.found, self.now = SERVE, self.now + local_caller.FRESH + 1
            self.assertEqual(local_caller._serve()[0], SERVE)  # this request already knows

    def test_a_known_serve_is_renewed_on_the_side(self):
        self.assertEqual(local_caller._serve(), (SERVE, 0))
        self.found, self.now = {}, self.now + local_caller.FRESH + 1
        self.go.clear()
        with mock.patch.object(local_caller, 'WAIT', 10):
            self.assertEqual(local_caller._serve(), (SERVE, 0))  # no wait: the new reading can't end yet
            self.assertEqual(local_caller._serve(), (SERVE, 0))
            self.go.set()
            self.settled()
        self.assertEqual((local_caller._serve(), self.reads), (({}, 0), 2))  # both shared one reading

    def test_a_slow_status_holds_a_request_up_briefly_and_is_read_once(self):
        self.go.clear()
        with mock.patch.object(local_caller, 'WAIT', 0.01):
            self.assertEqual([local_caller._serve() for _ in range(3)], [(None, None)] * 3)
        self.go.set()
        self.settled()
        self.assertEqual((local_caller._serve(), self.reads), ((SERVE, 0), 1))


@unittest.skipIf(os.name == 'nt', 'accounts as on Linux and macOS')
class Doctor(unittest.TestCase):
    def lines(self, others=True, platform='linux', found=SERVE, daemon=0, service=True, **config):
        people = [types.SimpleNamespace(pw_uid=uid, pw_dir='/', pw_shell=shell) for uid, shell in
                  [(os.getuid(), '/bin/sh'), (0, '/bin/sh'), (33, '/bin/sh'), (2000, '/usr/sbin/nologin')] + [(2001, '/bin/zsh')] * others]
        with mock.patch('pwd.getpwall', return_value=people), mock.patch.object(local_caller.sys, 'platform', platform), \
             mock.patch.object(local_caller, 'daemon_uid', return_value=daemon), \
             mock.patch.object(local_caller, 'service_looks_up', return_value=service):
            return list(local_caller.doctor({**CONFIG, **config}, found))

    def test_it_speaks_up_only_where_the_login_cannot_be_traced_and_others_are_here(self):
        self.assertEqual(self.lines(), [])
        self.assertEqual(self.lines(others=False, platform='darwin'), [])
        self.assertEqual(self.lines(dashboard_host=''), [])
        mark, text, fix = self.lines(dashboard_aliases=['own.example'])[0]
        self.assertEqual((mark, text.split(':')[0]), ('!', 'own.example'))
        self.assertIn('tailscale serve', fix)
        for line in (self.lines(platform='darwin', daemon=None), self.lines(daemon=None)):
            self.assertIn(HOST, line[0][1])
            self.assertIn('only you have an account', line[0][2])

    def test_it_names_a_service_that_cannot_read_the_connections(self):
        mark, text, fix = self.lines(service=False)[0]
        self.assertEqual((mark, text.split(': ')[0]), ('!', HOST))
        self.assertIn('/proc/net/tcp', fix)
        self.assertEqual(self.lines(service=None), [])  # not running: the doctor says that on its own line


@unittest.skipUnless(sys.platform.startswith('linux'), 'reads /proc')
class Lookup(unittest.TestCase):
    def pair(self, family=socket.AF_INET, address='127.0.0.1'):
        listener = socket.create_server(('127.0.0.1', 0))
        self.addCleanup(listener.close)
        client = socket.socket(family)
        self.addCleanup(client.close)
        client.connect((address, listener.getsockname()[1]))
        server, peer = listener.accept()
        self.addCleanup(server.close)
        return client, peer[:2], server.getsockname()[:2]

    def test_it_finds_the_account_also_over_an_ipv6_socket(self):
        _, peer, here = self.pair()
        self.assertEqual(local_caller.uid_of(peer, here), os.getuid())
        if socket.has_ipv6:
            _, peer, here = self.pair(socket.AF_INET6, '::ffff:127.0.0.1')
            self.assertEqual(local_caller.uid_of(peer, here), os.getuid())

    def test_a_caller_that_closed_is_gone_not_unknown(self):
        client, peer, here = self.pair()
        client.close()
        self.assertEqual(local_caller.uid_of(peer, here), local_caller.GONE)

    def test_a_table_without_our_own_end_says_nothing(self):
        _, peer, here = self.pair()
        with tempfile.TemporaryDirectory() as tmp:
            table = Path(tmp) / 'tcp'
            table.write_text('  sl  local_address rem_address\n')
            with mock.patch.object(local_caller, 'TABLES', (str(table), str(table))):
                self.assertIsNone(local_caller.uid_of(peer, here))
            with mock.patch.object(local_caller, 'TABLES', (tmp + '/none', tmp + '/none')):
                self.assertIsNone(local_caller.uid_of(peer, here))


@unittest.skipIf(os.name == 'nt', 'accounts as on Linux and macOS')
class Served(Dashboard):
    def test_the_dashboard_asks_it(self):
        port = self.serve()

        def status(uid):
            # a computer that looks callers up (Linux; macOS has no /proc and keeps counting the login as before)
            with mock.patch.object(local_caller, 'looks_up', return_value=True), \
                 mock.patch.object(local_caller, 'uid_of', return_value=uid), \
                 mock.patch.object(local_caller, '_serve', return_value=(SERVE, 0)), \
                 mock.patch.object(local_caller.serving, 'serve_holds', return_value=True):
                conn = http.client.HTTPConnection('127.0.0.1', port, timeout=10)
                self.addCleanup(conn.close)
                conn.request('GET', '/api/session', headers={'Host': HOST, 'Tailscale-User-Login': 'owner@example.com'})
                return conn.getresponse().status
        self.assertEqual([status(uid) for uid in (0, None, OTHER)], [200, 200, 403])

    def test_a_caddy_without_its_key_has_no_say_where_serve_answers(self):
        port, own = self.serve(), 'own.example'
        self.app.config['dashboard_aliases'] = [own]
        serve = {'Web': {HOST: {'Handlers': {'/': {'Proxy': f"http://127.0.0.1:{self.app.config.get('port', 8787)}"}}}}}

        def status(host, key='', found=serve, **extra):
            with patch_everywhere(a, 'tailnet_login', side_effect={'100.1.1.1': 'owner@example.com'}.get), \
                 mock.patch.object(local_caller.serving, 'proxy_key', return_value=key), \
                 mock.patch.object(local_caller, '_serve', return_value=(found, 0)):
                conn = http.client.HTTPConnection('127.0.0.1', port, timeout=10)
                self.addCleanup(conn.close)
                conn.request('GET', '/api/session', headers={'Host': host, 'X-Forwarded-For': '100.1.1.1', **extra})
                return conn.getresponse().status
        for peer in ('100.1.1.1', ''):
            client = {'X-Tailnet-Client': peer}
            self.assertEqual(status(HOST, **client), 403)
            self.assertEqual(status(own, **client), 200)  # its own address
            self.assertEqual(status(HOST, found={}, **client), 200)
            self.assertEqual(status(HOST, found=None, **client), 200)  # can't tell: as before
            self.assertEqual(status(HOST, 'caddy-key', **client, **{'X-Tailnet-Proxy': 'caddy-key'}), 200)
            self.assertEqual(status(HOST, 'caddy-key', **client), 403)

    @unittest.skipUnless(sys.platform.startswith('linux'), 'looked up on Linux')
    def test_the_service_tells_the_doctor_whether_it_can_look_callers_up(self):
        config = {**self.app.config, 'port': self.serve()}
        with mock.patch('machine.sources.reading.credential', return_value=self.app.token):
            self.assertIs(local_caller.service_looks_up(config), True)
            with mock.patch.object(local_caller, 'TABLES', ('/nonexistent', '/nonexistent')):
                self.assertIs(local_caller.service_looks_up(config), False)
        with mock.patch('machine.sources.reading.credential', return_value='wrong'):
            self.assertIsNone(local_caller.service_looks_up(config))  # only the service's own token is told


def load_tests(loader, tests, pattern):
    """Served borrows the dashboard's setup, not its tests."""
    return unittest.TestSuite([*map(loader.loadTestsFromTestCase, (Rule, Reading, Doctor, Lookup)),
                               *(Served(name) for name in vars(Served) if name.startswith('test_'))])


if __name__ == '__main__':
    unittest.main()
