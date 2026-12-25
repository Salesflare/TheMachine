"""Google's page in a setup with the owner's own Google app (machine/sources/google_step.py): a browser on this computer finishes
by itself, and closing Google's page, coming back late or a wrong address asks again with a link that works. No live calls."""
import base64
import http.client
import json
import os
import socket
import stat
import subprocess
import sys
import tempfile
import threading
import time
import unittest
import urllib.parse
from pathlib import Path
from unittest.mock import patch

sys.path[:0] = [str(Path(__file__).resolve().parents[1])]
import onboarding  # noqa: E402
from machine.sources import google_step  # noqa: E402

STATE = 'abcdefghijklmnopqrstuvwxyz0123456789_-'


def free():
    with socket.socket() as s:
        s.bind(('127.0.0.1', 0))
        return s.getsockname()[1]


def link(back, state=STATE):
    return 'https://accounts.google.com/o/oauth2/auth?' + urllib.parse.urlencode({'client_id': 'x', 'redirect_uri': back, 'state': state})


class Setup(unittest.TestCase):
    def setUp(self):
        self.port = free()
        self.back = f'http://127.0.0.1:{self.port}/oauth2/callback'
        self.links, self.landed, self.answers, self.error = [], [], [], None

    def begin(self, url=None, wait=google_step.LASTS):
        self.ui = onboarding.WebUI()

        def start():
            self.links.append(url or link(self.back))
            return self.links[-1]

        def finish(landed):
            self.landed.append(landed)
            return self.answers.pop(0) if self.answers else ''

        def run():
            try:
                with patch.object(google_step, 'LASTS', wait):
                    google_step.sign_in(onboarding, self.ui, 'sam@acme.example', False, start, finish)
            except onboarding.SetupError as error:
                self.error = error
        self.thread = threading.Thread(target=run, daemon=True)
        self.thread.start()
        self.addCleanup(self.ui.cancel)
        return self.question()

    def question(self, after=0):
        until = time.monotonic() + 5
        while time.monotonic() < until:
            q = self.ui.view()['question']
            if q and q['id'] > after:
                return q
            time.sleep(0.01)
        self.fail('no question')

    def ended(self):
        self.thread.join(5)
        self.assertFalse(self.thread.is_alive())

    def get(self, path, host=None, method='GET'):
        conn = http.client.HTTPConnection('127.0.0.1', self.port, timeout=5)
        self.addCleanup(conn.close)
        conn.request(method, path, headers={'Host': host or f'127.0.0.1:{self.port}'})
        answer = conn.getresponse()
        return answer.status, answer.read().decode()


class ComesBackHereTest(Setup):
    def test_a_browser_on_this_computer_finishes_by_itself(self):
        self.assertTrue(self.begin()['google']['here'])
        status, page = self.get(f'/oauth2/callback?state={STATE}&code=made-up')
        self.ended()
        self.assertEqual((status, self.landed), (200, [f'{self.back}?state={STATE}&code=made-up']))
        self.assertIn('Go back to The Machine', page)
        self.assertNotIn('made-up', page)
        with self.assertRaises(OSError):  # nothing listens any more
            socket.create_connection(('127.0.0.1', self.port), timeout=1)

    def test_only_this_links_own_answer_counts_and_only_once(self):
        self.begin()
        good = f'/oauth2/callback?state={STATE}&code=x'
        for path, host, method in ((f'/oauth2/callback?state={STATE}x&code=x', None, 'GET'), ('/oauth2/callback?code=x', None, 'GET'),
                                   (f'{good}&state=y', None, 'GET'), (f'/other?state={STATE}&code=x', None, 'GET'),
                                   (good, 'evil.example', 'GET'), (good, f'localhost:{self.port}', 'GET')):
            self.assertEqual(self.get(path, host, method), (404, ''), (path, host))
        self.assertEqual(self.get(good, method='POST')[0], 501)
        self.assertEqual(self.landed, [])
        self.assertEqual(self.get(good)[0], 200)
        self.ended()
        self.assertEqual(len(self.landed), 1)

    def test_nothing_with_the_code_is_logged(self):
        with patch.object(sys, 'stderr') as err:
            self.begin()
            self.get(f'/oauth2/callback?state={STATE}&code=made-up')
            self.ended()
        err.write.assert_not_called()

    def test_a_port_that_is_taken_leaves_the_pasted_address(self):
        with socket.socket() as other:
            other.bind(('127.0.0.1', self.port))
            other.listen()
            q = self.begin()
            self.assertFalse(q['google']['here'])
            self.ui.answer(q['id'], f'{self.back}?state={STATE}&code=c')
            self.ended()
        self.assertEqual(len(self.landed), 1)

    def test_it_listens_only_for_a_link_that_comes_back_here(self):
        for url in (link('http://127.0.0.1:80/oauth2/callback'), link('http://0.0.0.0:23456/oauth2/callback'), link('https://example.com/oauth2/callback'),
                    link('http://localhost:23456/oauth2/callback'), link(self.back, 'short'), 'https://accounts.google.com/o/oauth2/auth?client_id=x'):
            with google_step.Back(url, None) as back:
                self.assertFalse(back.on, url)


class AsksAgainTest(Setup):
    def test_a_wrong_address_or_account_or_an_old_link_keeps_the_setup_open(self):
        q = self.begin()
        self.answers = ['other', 'failed', '']
        good = f'{self.back}?state={STATE}&code=c'
        for value, why in (('nonsense', 'address'), (link(self.back), 'address'), (f'https://evil.example/oauth2/callback?state={STATE}&code=c', 'address'),
                           (f'{self.back}?state={"y" * 43}&code=c', 'failed'), (f'{self.back}?state={STATE}&error=access_denied', 'denied'),
                           (good, 'other'), (good, 'failed')):
            self.ui.answer(q['id'], value)
            q = self.question(q['id'])
            self.assertEqual(q['google']['why'], why, value)
            self.assertTrue(q['google']['url'].startswith('https://accounts.google.com/'))
        self.assertEqual(len(self.landed), 2)  # gog hears only of what fits this link
        self.ui.answer(q['id'], good.removeprefix('http://'))  # copied without its http://
        self.ended()
        self.assertEqual((self.landed[-1], self.error), (good, None))

    def test_coming_back_late_finds_the_same_step_with_a_new_link(self):
        q = self.begin(wait=0.15)
        later = self.question(q['id'])
        self.assertEqual(later['google']['why'], '')
        self.assertGreaterEqual(len(self.links), 2)
        self.ended()  # nobody comes at all: it ends by itself
        self.assertEqual((self.error.message, len(self.links), self.landed), ('No answer in time', google_step.QUIET, []))

    def test_cancel_ends_it_and_the_listener(self):
        self.begin()
        self.ui.cancel()
        self.ended()
        self.assertEqual(self.error.message, 'Stopped')
        with self.assertRaises(OSError):
            socket.create_connection(('127.0.0.1', self.port), timeout=1)

    def test_a_terminal_is_asked_once_and_told_why(self):
        ui = onboarding.UI(interactive=False)
        with patch.object(ui, 'say') as say, self.assertRaisesRegex(onboarding.SetupError, 'not the address'):
            google_step.sign_in(onboarding, ui, 'sam@acme.example', False, lambda: link(self.back), lambda landed: '')
        self.assertIn('allow read-only access', say.call_args[0][0])


class KeepsWhatWorkedTest(unittest.TestCase):
    """gog writes a new sign-in over the old one at once. When the setup then fails, Gmail and Calendar get the old one back."""

    def setUp(self):
        folder = tempfile.TemporaryDirectory()
        self.addCleanup(folder.cleanup)
        self.ring = Path(folder.name) / 'keyring'
        self.ring.mkdir()
        listed = json.dumps({'clients': [{'client': 'work', 'path': str(Path(folder.name) / 'credentials-work.json')}]})
        run = patch.object(onboarding, 'run', lambda args, **more: subprocess.CompletedProcess(args, 0, listed, ''))
        run.start()
        self.addCleanup(run.stop)
        self.config, self.account = {'gog': '/fake/gog'}, {'id': 'g', 'service': 'gmail', 'transport': 'gog', 'email': 'Sam@acme.example', 'client': 'work'}
        for key in ('token:work:sam@acme.example', 'token-sub:work:123', 'token:work:kim@acme.example', 'client/work/client-secret'):
            self.file(key).write_text('old')

    def file(self, key):
        return self.ring / ('_gogcli_key_v1_' + base64.urlsafe_b64encode(key.encode()).decode().rstrip('='))

    def setup_that(self, fails, *writes):
        with google_step.keeping(self.config, self.account):
            for key in writes:
                self.file(key).write_text('new')
            if fails:
                raise fails

    def test_a_failed_setup_puts_the_old_sign_in_back(self):
        for service in ('gmail', 'calendar'):
            self.account['service'] = service
            for error in (onboarding.SetupError('Stopped'), subprocess.TimeoutExpired('gog', 1)):
                with self.assertRaises(type(error)):
                    self.setup_that(error, 'token:work:sam@acme.example', 'token-sub:work:123')
                for key in ('token:work:sam@acme.example', 'token-sub:work:123'):
                    self.assertEqual(self.file(key).read_text(), 'old')
                    if os.name != 'nt':
                        self.assertEqual(stat.S_IMODE(self.file(key).stat().st_mode), 0o600)
                self.assertEqual(len(list(self.ring.iterdir())), 4)

    def test_one_that_works_stays(self):
        self.setup_that(None, 'token:work:sam@acme.example')
        self.assertEqual(self.file('token:work:sam@acme.example').read_text(), 'new')

    def test_another_address_that_signed_in_meanwhile_is_left_alone(self):
        with self.assertRaises(onboarding.SetupError):
            self.setup_that(onboarding.SetupError('Stopped'), 'token:work:kim@acme.example')
        self.assertEqual(self.file('token:work:kim@acme.example').read_text(), 'new')
        with self.assertRaises(onboarding.SetupError):  # also when this one's goes back
            self.setup_that(onboarding.SetupError('Stopped'), 'token:work:sam@acme.example', 'client/work/client-secret')
        self.assertEqual([self.file(k).read_text() for k in ('token:work:sam@acme.example', 'token:work:kim@acme.example', 'client/work/client-secret')], ['old', 'new', 'new'])


if __name__ == '__main__':
    unittest.main()
