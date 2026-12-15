"""machine/web/local_caller.py: the login Tailscale Serve sends counts from Serve, and everything unclear counts as before."""
import http.client
import os
import socket
import sys
import tempfile
import types
import unittest
from pathlib import Path
from unittest import mock

from machine.web import local_caller
from test_owner_boundary import OwnerBoundary as Dashboard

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
        self.assertTrue(self.counts(OTHER, config={**CONFIG, 'manage_url': 'https://app.themachine.computer/'}))


@unittest.skipIf(os.name == 'nt', 'accounts as on Linux and macOS')
class Doctor(unittest.TestCase):
    def lines(self, others=True, platform='linux', found=SERVE, daemon=0, **config):
        people = [types.SimpleNamespace(pw_uid=uid, pw_dir='/', pw_shell=shell) for uid, shell in
                  [(os.getuid(), '/bin/sh'), (0, '/bin/sh'), (33, '/bin/sh'), (2000, '/usr/sbin/nologin')] + [(2001, '/bin/zsh')] * others]
        with mock.patch('pwd.getpwall', return_value=people), mock.patch.object(local_caller.sys, 'platform', platform), \
             mock.patch.object(local_caller, 'daemon_uid', return_value=daemon):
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
            with mock.patch.object(local_caller, 'uid_of', return_value=uid), \
                 mock.patch.object(local_caller, '_serve', return_value=(SERVE, 0)), \
                 mock.patch.object(local_caller.serving, 'serve_holds', return_value=True):
                conn = http.client.HTTPConnection('127.0.0.1', port, timeout=10)
                self.addCleanup(conn.close)
                conn.request('GET', '/api/session', headers={'Host': HOST, 'Tailscale-User-Login': 'owner@example.com'})
                return conn.getresponse().status
        self.assertEqual([status(uid) for uid in (0, None, OTHER)], [200, 200, 403])


def load_tests(loader, tests, pattern):
    """Served borrows the dashboard's setup, not its tests."""
    return unittest.TestSuite([*map(loader.loadTestsFromTestCase, (Rule, Doctor, Lookup)), Served('test_the_dashboard_asks_it')])


if __name__ == '__main__':
    unittest.main()
