"""The browser LinkedIn and X are read and written in while OpenClaw is off: started when it isn't there, closed after, never
closed under somebody else; and used as it runs while OpenClaw is on. No browser and no site: stand-ins."""
import subprocess
import sys
import unittest
from pathlib import Path
from types import SimpleNamespace
from unittest import mock

ROOT = Path(__file__).resolve().parent.parent
sys.path[:0] = [str(ROOT), str(ROOT / 'tests')]
import linkedin_sequences  # noqa: E402
import next_actions  # noqa: E402
from connectors import linkedin, x  # noqa: E402
from machine import reader_browser  # noqa: E402
from machine.engine.tools import browser_start  # noqa: E402
from machine.sources import connectors  # noqa: E402

BASE = 'http://127.0.0.1:18800'


class Readers(unittest.TestCase):
    def setUp(self):
        self.config = {'openclaw_off': True, 'accounts': [{'id': 'l', 'service': 'linkedin'}, {'id': 'x', 'service': 'x', 'handle': 'someone'}]}
        self.enterContext(mock.patch.object(browser_start, 'place', return_value=browser_start.Place(BASE, Path('/nowhere'))))
        self.ready = self.enterContext(mock.patch.object(browser_start, 'ready', return_value=True))
        self.busy = self.enterContext(mock.patch.object(browser_start, 'busy', return_value=False))
        self.stop = self.enterContext(mock.patch.object(browser_start, 'stop'))

    def given(self, given=None):
        with reader_browser.env(self.config, {}, 'X_INBOX', given) as env:
            self.stop.assert_not_called()
            return env

    def test_started_and_closed_after(self):
        env = self.given(given={'A': '1'})
        self.assertEqual(env, {'A': '1', 'X_INBOX_BROWSER_CDP': BASE})
        self.stop.assert_called_once()

    def test_closed_after_a_reader_that_failed(self):
        with self.assertRaises(ZeroDivisionError), reader_browser.env(self.config, {}, 'X_INBOX'):
            raise ZeroDivisionError
        self.stop.assert_called_once()

    def test_never_closed_under_somebody_else(self):
        self.ready.return_value = False  # it ran already
        self.given()
        self.ready.return_value, self.busy.return_value = True, True  # somebody opened a page since
        self.given()
        self.stop.assert_not_called()

    def test_with_openclaw_or_a_browser_of_its_own_nothing_changes(self):
        on = {'accounts': []}
        for config, account in ((on, {}), (on, {'browser_profile': 'second'}), (self.config, {'browser_cdp': 'http://127.0.0.1:9300'})):
            with self.subTest(account=account), reader_browser.env(config, account, 'X_INBOX') as env:
                self.assertIsNone(env)
        self.ready.assert_not_called()

    def test_with_openclaw_on_the_running_browser_is_used_directly(self):
        self.config = {'own_loop': True, 'accounts': self.config['accounts']}
        with mock.patch.object(browser_start, 'answers', return_value=True) as answers:
            self.assertEqual(self.given({'A': '1'}), {'A': '1', 'X_INBOX_BROWSER_CDP': BASE})
            for account in ({'browser_profile': 'second'}, {'browser_cdp': 'http://127.0.0.1:9300'}):
                with reader_browser.env(self.config, account, 'X_INBOX') as env:
                    self.assertIsNone(env)
            for given in ({'policy': {'blockedHostnames': ['a.example']}}, {'scripts': False}):  # OpenClaw keeps those rules, so it opens the page
                with mock.patch.object(browser_start, 'place', return_value=browser_start.Place(BASE, Path('/nowhere'), **given)):
                    self.assertIsNone(self.given())
            with reader_browser.sending(self.config, {'account_id': 'l'}, 'LINKEDIN_INBOX', next_actions.LinkedInBusy) as env:
                self.assertIsNone(env)  # a reply finds it by itself
            with reader_browser.sending(self.config, {'account_id': 'x'}, 'X_INBOX', next_actions.XBusy) as env:
                self.assertEqual(env['X_INBOX_BROWSER_CDP'], BASE)
            answers.return_value = False  # it doesn't run: OpenClaw starts it
            self.assertIsNone(self.given())
        self.ready.assert_not_called()  # never started or closed by us
        self.stop.assert_not_called()

    def test_a_browser_that_only_openclaw_can_open_is_away(self):
        with self.assertRaises(reader_browser.Away), reader_browser.env(self.config, {'browser_profile': 'second'}, 'X_INBOX'):
            self.fail('read')

    def test_every_reader_and_sender_uses_it(self):
        action = {'account_id': 'l', 'kind': 'linkedin'}
        calls = {'LINKEDIN_INBOX_BROWSER_CDP': [lambda: linkedin.Source(self.config, self.config['accounts'][0], connectors.CONNECTOR_HELPERS).run(['sync']),
                                                lambda: next_actions.LinkedInTransport(self.config).run(action, ['send']),
                                                lambda: linkedin_sequences.Reader(self.config, self.config['accounts'][0])('sync')],
                 'X_INBOX_BROWSER_CDP': [lambda: x.Source(self.config, self.config['accounts'][1], connectors.CONNECTOR_HELPERS).read('sync', 0, {}),
                                         lambda: next_actions.XTransport(self.config).run({'account_id': 'x', 'kind': 'x'}, ['send'])]}
        for name, each in calls.items():
            for call in each:
                with self.subTest(name), mock.patch.object(subprocess, 'run', return_value=SimpleNamespace(returncode=0, stdout='{"mentions":[],"dms":[],"state":{}}', stderr='')) as run:
                    call()
                    self.assertEqual(run.call_args.kwargs['env'][name], BASE)

    def test_no_browser_to_be_had_sends_nothing(self):
        self.ready.side_effect = browser_start.Unsure('no')
        with mock.patch.object(subprocess, 'run') as run:
            self.assertRaises(connectors.SourceError, linkedin.Source(self.config, self.config['accounts'][0], connectors.CONNECTOR_HELPERS).run, ['sync'])
            self.assertRaises(connectors.SourceError, x.Source(self.config, self.config['accounts'][1], connectors.CONNECTOR_HELPERS).read, 'sync', 0, {})
            self.assertRaises(next_actions.LinkedInBusy, next_actions.LinkedInTransport(self.config).run, {'account_id': 'l'}, ['send'])
            self.assertRaises(next_actions.XBusy, next_actions.XTransport(self.config).run, {'account_id': 'x'}, ['send'])
            self.assertEqual(linkedin_sequences.Reader(self.config, self.config['accounts'][0])('sync')[0], 2)
            run.assert_not_called()


if __name__ == '__main__':
    unittest.main()
