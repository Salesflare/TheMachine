"""machine/web/local_sign_in.py: the dashboard at http://127.0.0.1:<port>, by a link that works once, and nobody else's way in."""
import contextlib
import http.client
import io
import json
import os
import socket
import sys
import threading
import types
import unittest
from pathlib import Path
from unittest import mock

import browser_viewer
import cli
import models
from machine import browser_person
from machine.web import local_caller, local_sign_in
from seams import patch_everywhere
from test_owner_boundary import TOKEN, OwnerBoundary as Dashboard

OTHER = os.getuid() + 4321 if hasattr(os, 'getuid') else 4321


@unittest.skipIf(os.name == 'nt', 'accounts as on Linux and macOS')
class Local(Dashboard):
    def setUp(self):
        super().setUp()
        self.app.config['database'] = str(Path(self.temp.name) / 'events.sqlite')
        self.port = self.serve()
        self.here = f'127.0.0.1:{self.port}'

    def ask(self, method, path, body=None, **headers):
        conn = http.client.HTTPConnection('127.0.0.1', self.port, timeout=10)
        self.addCleanup(conn.close)
        conn.request(method, path, json.dumps(body) if body is not None else None, {'Host': self.here, **{k.replace('_', '-'): v for k, v in headers.items()}})
        response = conn.getresponse()
        return response.status, dict(response.getheaders()), response.read().decode()

    def link(self):
        status, _, body = self.ask('POST', '/local/link', {}, Authorization='Bearer ' + TOKEN)
        self.assertEqual(status, 200)
        return json.loads(body)['secret']

    def enter(self, secret, **headers):
        return self.ask('POST', '/open', {'secret': secret}, **{'Origin': 'http://' + self.here, 'Sec_Fetch_Site': 'same-origin', **headers})

    def signed_in(self):
        status, headers, _ = self.enter(self.link())
        self.assertEqual(status, 200)
        return headers['Set-Cookie'].split(';')[0]

    def test_the_desktop_app_on_this_computer_is_let_in_the_same_way(self):
        # desktop/src/here.rs: no browser, so no Sec-Fetch-Site; the link's secret, then its session on every request
        app = {'User_Agent': 'TheMachineDesktop/1.0 (linux)'}
        status, headers, _ = self.ask('POST', '/open', {'secret': self.link()}, Origin='http://' + self.here, **app)
        self.assertEqual(status, 200)
        session = headers['Set-Cookie'].split(';')[0]
        self.assertTrue(session.startswith('tm_local=') and len(session) > 20)
        status, _, body = self.ask('GET', '/manifest.webmanifest', Cookie=session, **app)
        self.assertEqual((status, json.loads(body)['name']), (200, 'The Machine'))
        status, _, body = self.ask('GET', '/api/session', Cookie=session, **app)
        self.assertEqual(status, 200)
        asks = {'Cookie': session, 'Origin': 'http://' + self.here, 'X_CSRF_Token': json.loads(body)['csrf'], **app}
        with patch_everywhere(models, 'model_ready', return_value=True):  # else it asks this computer's own OpenClaw
            self.assertEqual(self.ask('GET', '/api/status?look=1&desk=d&on=linux&none=0&up=0&got=', Cookie=session, **app)[0], 200)  # its look
        act = {'action': 'inbox_change', 'args': {'choice': 'done', 'event': 9999}}
        self.assertEqual(self.ask('POST', '/api/action', act, **asks)[0], 400)  # let in: there is no such message
        self.assertIn(self.ask('GET', '/api/session', **app)[0], (401, 403))  # without it: "notowner", which the app renews

    def test_a_link_signs_one_browser_in_once(self):
        secret = self.link()
        status, headers, _ = self.enter(secret)
        self.assertEqual(status, 200)
        for part in ('HttpOnly', 'SameSite=Strict', 'Path=/', 'Max-Age=2592000'):
            self.assertIn(part, headers['Set-Cookie'])
        session = headers['Set-Cookie'].split(';')[0]
        self.assertEqual(self.enter(secret)[0], 403)  # used
        self.assertEqual(self.enter('made-up')[0], 403)
        self.assertEqual(self.ask('GET', '/', Cookie=session)[0], 200)
        self.assertEqual(self.ask('GET', '/api/session')[0], 403)
        status, _, body = self.ask('GET', '/api/session', Cookie='theme=dark; ' + session)
        self.assertEqual(status, 200)
        # What the dashboard itself sends: its own origin and the CSRF token, as everywhere
        act = {'action': 'inbox_change', 'args': {'choice': 'done', 'event': 9999}}
        own = {'Cookie': session, 'Origin': 'http://' + self.here, 'X_CSRF_Token': json.loads(body)['csrf']}
        self.assertEqual(self.ask('POST', '/api/action', act, **own)[0], 400)  # let in: there is no such message
        self.assertEqual(self.ask('POST', '/api/action', act, **{**own, 'Origin': 'https://' + self.here})[0], 403)
        self.assertEqual(self.ask('POST', '/api/action', act, **{**own, 'X_CSRF_Token': 'x'})[0], 403)
        # Only digests are kept, for this account alone
        kept = Path(self.temp.name, 'local-sessions.json')
        self.assertNotIn(session.split('=', 1)[1], kept.read_text())
        self.assertEqual(kept.stat().st_mode & 0o777, 0o600)

    def test_the_link_file_only_goes_to_this_computer(self):
        self.assertIn('location.replace', local_sign_in.file_page('http://127.0.0.1:8080/open#secret'))
        for url in ('https://127.0.0.1:8080/open', 'http://evil.example/open', 'javascript:alert(1)'):
            with self.assertRaises(ValueError, msg=url):
                local_sign_in.file_page(url)

    def test_a_link_lasts_two_minutes(self):
        secret = self.link()
        now = local_sign_in.time.monotonic()
        with mock.patch.object(local_sign_in.time, 'monotonic', return_value=now + 121):
            self.assertEqual(self.enter(secret)[0], 403)

    def test_only_the_services_token_makes_a_link_or_signs_out(self):
        session = self.signed_in()
        for path in ('/local/link', '/local/sign-out'):
            self.assertEqual(self.ask('POST', path, {})[0], 403)
            self.assertEqual(self.ask('POST', path, {}, Cookie=session, Origin='http://' + self.here)[0], 403)
        self.assertEqual(self.ask('GET', '/api/session', Cookie=session)[0], 200)
        self.assertEqual(self.ask('POST', '/local/sign-out', {}, Authorization='Bearer ' + TOKEN)[0], 200)
        self.assertEqual(self.ask('GET', '/api/session', Cookie=session)[0], 403)

    def test_signing_out_ends_an_open_view_of_the_browser(self):
        session, left, screen = self.signed_in(), threading.Event(), self.local().screen

        def bridge(rfile, connection, target, headers, asks):
            self.assertTrue(asks('click') and browser_person.TURNS.theirs())  # a click there makes a run wait
            asks('gone')
            connection.sendall(b'HTTP/1.1 101 Switching Protocols\r\n\r\n')
            rfile.read(1)  # ends when the connection does

        @contextlib.contextmanager
        def watched(headers, connection):  # set once the view has let go of its screen, not when the bridge ends
            try:
                with screen(headers, connection):
                    yield
            finally:
                left.set()
        self.app.config['browser_vnc'] = '127.0.0.1:1'
        with mock.patch.object(browser_viewer, 'bridge', bridge), mock.patch.object(self.local(), 'screen', watched), \
                socket.create_connection(('127.0.0.1', self.port), timeout=10) as view:
            view.sendall((f'GET /browser/websockify HTTP/1.1\r\nHost: {self.here}\r\nCookie: {session}\r\nOrigin: http://{self.here}\r\n'
                          'Upgrade: websocket\r\nConnection: Upgrade\r\nSec-WebSocket-Version: 13\r\nSec-WebSocket-Key: eA==\r\n\r\n').encode())
            self.assertIn(b' 101 ', view.recv(100))
            self.assertFalse(left.is_set())
            self.assertEqual(len(self.local().screens), 1)
            self.assertEqual(self.ask('POST', '/local/sign-out', {}, Authorization='Bearer ' + TOKEN)[0], 200)
            self.assertTrue(left.wait(5))
            self.assertEqual(view.recv(100), b'')  # ended from this side too
        self.assertEqual(self.local().screens, set())
        # A view that opens after signing out is refused
        with mock.patch.object(browser_viewer, 'bridge', bridge), socket.create_connection(('127.0.0.1', self.port), timeout=10) as view:
            view.sendall((f'GET /browser/websockify HTTP/1.1\r\nHost: {self.here}\r\nCookie: {session}\r\nOrigin: http://{self.here}\r\n'
                          'Upgrade: websocket\r\nConnection: Upgrade\r\nSec-WebSocket-Version: 13\r\nSec-WebSocket-Key: eA==\r\n\r\n').encode())
            self.assertNotIn(b' 101 ', view.recv(100))
        self.assertEqual(self.local().screens, set())

    def test_a_session_counts_only_straight_from_a_browser_here(self):
        session = self.signed_in()
        for extra in ({'X_Forwarded_For': '127.0.0.1'}, {'Forwarded': 'for=1.2.3.4'}, {'Via': '1.1 proxy'}, {'X_Tailnet_Client': ''},
                      {'Tailscale_User_Login': 'owner@example.com'}, {'Sec_Fetch_Site': 'same-site'}, {'Sec_Fetch_Site': 'cross-site'},
                      {'Host': 'machine.example:8443'}, {'Host': f'localhost:{self.port}'}, {'Host': '127.0.0.1'}, {'Host': 'evil.example'},
                      {'Host': f'[::1]:{self.port}'}):
            self.assertEqual(self.ask('GET', '/api/session', **{'Cookie': session, **extra})[0], 403, extra)
            self.assertEqual(self.enter(self.link(), **extra)[0], 403, extra)
        self.assertEqual(self.enter(self.link(), Origin='http://127.0.0.1:1')[0], 403)
        # A Tailscale login means nothing at this address, and the one at the dashboard's own still works
        self.assertEqual(self.ask('GET', '/api/session', Tailscale_User_Login='owner@example.com')[0], 403)
        self.assertEqual(self.ask('GET', '/api/session', Host='machine.example:8443', Tailscale_User_Login='owner@example.com')[0], 200)

    def test_other_accounts_here_are_refused_where_that_can_be_told(self):
        session = self.signed_in()
        for uid, status in ((OTHER, 403), (local_caller.GONE, 403), (os.getuid(), 200), (0, 200), (None, 200)):
            secret = self.link()
            with mock.patch.object(local_caller, 'looks_up', return_value=True), mock.patch.object(local_caller, 'uid_of', return_value=uid):
                self.assertEqual(self.ask('GET', '/api/session', Cookie=session)[0], status, uid)
                self.assertEqual(self.enter(secret)[0], status, uid)

    def test_the_pages(self):
        status, headers, page = self.ask('GET', '/')
        self.assertEqual(status, 403)
        self.assertIn('assistant open', page)
        self.assertIn('data-go=""', page)
        self.assertIn("frame-ancestors 'none'", headers['Content-Security-Policy'])
        session = self.signed_in()
        self.assertIn('data-go="open"', self.ask('GET', '/', Sec_Fetch_Site='cross-site')[2])  # from a link elsewhere: no cookie yet
        self.assertIn('data-go="./"', self.ask('GET', '/open', Sec_Fetch_Site='same-origin', Cookie=session)[2])
        status, headers, _ = self.ask('GET', '/open', Host=f'localhost:{self.port}')
        self.assertEqual((status, headers['Location']), (302, f'http://{self.here}/open'))
        # No AI is let in here
        self.assertEqual(self.ask('GET', '/oauth/authorize?client_id=x', Cookie=session)[0], 404)
        self.assertEqual(self.ask('POST', '/oauth/authorize', {}, Cookie=session, Origin='http://' + self.here)[0], 404)
        # The rest of the world sees no such pages
        self.assertEqual(self.ask('GET', '/open', Host='machine.example:8443', Tailscale_User_Login='owner@example.com')[0], 404)

    def test_the_command(self):
        config = {**self.app.config, 'port': self.port}
        path = Path(self.temp.name, 'config.json')
        path.write_text(json.dumps(config))

        def run(*argv, opens=True, config=config):
            out, code = io.StringIO(), None
            with patch_everywhere(cli.assistant, 'credential', return_value=TOKEN), contextlib.redirect_stdout(out), \
                 mock.patch.object(cli.pairing, 'open_page', return_value=opens) as self.opened:
                try:
                    cli.cmd_open(config, types.SimpleNamespace(**{'json': False, 'link': '--link' in argv, 'sign_out': '--sign-out' in argv, 'if_browser': '--if-browser' in argv}))
                except cli.CliError as error:
                    code = str(error)
            return code, out.getvalue()
        _, out = run()
        self.assertNotIn('#', out)  # it opened: the secret stays out of the terminal
        opened = self.opened.call_args[0][0]
        if not opened.startswith('http'):  # through a file of this account's own
            self.assertEqual(Path(opened).stat().st_mode & 0o777, 0o600)
            opened = json.loads(Path(opened).read_text().split('replace(')[1].split(')')[0])
        self.assertTrue(opened.startswith(f'http://{self.here}/open#'))
        self.assertEqual(self.enter(opened.split('#')[1])[0], 200)
        for uid, windows in ((None, False), (os.getuid(), True)):  # macOS; WSL, where the browser is on Windows
            with mock.patch.object(local_caller, 'looks_up', return_value=uid is not None), mock.patch.object(local_caller, 'uid_of', return_value=uid), \
                 mock.patch.object(self.local(), 'windows_browser', windows):
                run()
                page = Path(self.opened.call_args[0][0])  # its name in two parts: this file doesn't read the dashboard's page
                self.assertEqual((page.stem, page.suffix), ('open-dashboard', '.html'))
        # The installer's: with a browser as any other open, without one nothing at all (no link in a server's terminal)
        with mock.patch.object(cli.pairing, 'opener', return_value='/usr/bin/xdg-open'):
            self.assertIn('opens in your browser', run('--if-browser')[1])
            self.opened.assert_called_once()
        with mock.patch.object(cli.pairing, 'opener', return_value=None):
            self.assertEqual(run('--if-browser', opens=False), (None, ''))
            self.opened.assert_not_called()
        _, out = run('--link')
        self.opened.assert_not_called()
        session = self.enter(out.split('#')[1].strip())[1]['Set-Cookie'].split(';')[0]
        self.assertIn('works once', run(opens=False)[1])
        self.assertIn('signed out', run('--sign-out')[1])
        self.assertEqual(self.ask('GET', '/api/session', Cookie=session)[0], 403)
        self.assertIn('account', run(config={**config, 'manage_url': 'https://app.themachine.computer/'})[0])
        self.assertIn('assistant service start', run(config={**config, 'port': 1})[0])

    def local(self):
        return self.app.local_sign_in


@unittest.skipIf(os.name == 'nt', 'accounts as on Linux and macOS')
class Sessions(Dashboard):
    def made(self, **more):
        return local_sign_in.LocalSignIn({'database': str(Path(self.temp.name) / 'events.sqlite'), **more})

    def test_a_session_outlives_a_restart_and_lasts_30_days_from_its_last_use(self):
        local = self.made()
        token = local.enter(local.link())
        headers, start = {'Cookie': 'tm_local=' + token}, local_sign_in.time.time()
        again = self.made()
        self.assertEqual(again.session(headers), token)
        with mock.patch.object(local_sign_in.time, 'time') as clock:
            clock.return_value = start + 3600
            self.assertFalse(again.renew(token))
            clock.return_value = start + 29 * 86400
            self.assertTrue(again.renew(token))
            clock.return_value = start + 50 * 86400
            self.assertEqual(self.made().session(headers), token)
            clock.return_value = start + 60 * 86400
            self.assertIsNone(self.made().session(headers))

    def test_a_broken_file_only_means_signing_in_again(self):
        for text in ('{', '[]', '{"a": "b"}'):
            Path(self.temp.name, 'local-sessions.json').write_text(text)
            self.assertIsNone(self.made().session({'Cookie': 'tm_local=a'}))

    def test_a_hosted_machine_has_none(self):
        self.assertFalse(self.made(manage_url='https://app.themachine.computer/').on)

    def test_on_wsl_the_browser_is_on_windows(self):
        local = self.made()
        local.windows_browser = True
        self.assertTrue(local.from_here({}, OTHER))


def load_tests(loader, tests, pattern):
    """They borrow the dashboard's setup, not its tests."""
    return unittest.TestSuite(kind(name) for kind in (Local, Sessions) for name in vars(kind) if name.startswith('test_'))


if __name__ == '__main__':
    sys.exit(unittest.main())
