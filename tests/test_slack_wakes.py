"""Slack wakes: the control plane passes on Slack's notice of a new message as a content-free wake (its cloud/wakes.py,
`wakes` in the Network inbox); the Machine reads that conversation first at the next read Slack allows, instead of at
its own pace (a quiet channel rests up to a day). Made-up workspace, nothing reaches Slack or the Network."""
import threading
import time
import unittest
from unittest.mock import patch

import machine.app.sync as machine_app_sync
import machine.main as machine_main
from machine.sources import slack as slack_source
import test_device_connect
import test_slack_read_now as base

DAY = 86400
TEAM = {**base.SLACK, 'team_id': 'T0STUDIO1'}
KEY = 't0studio1:u0riley01'


class Woken(base.Base):
    accounts = [TEAM]

    def setUp(self):
        super().setUp()
        now = time.time()
        self.store.commit_page('work-slack', {
            'mode': 'incremental', 'phase': 'scan', 'index': 0, 'after': f'{now - 7 * DAY:.6f}', 'next_discovery': now + DAY,
            'titles_named': True, 'channels': [
                {'id': 'C0HALVORS1', 'name': 'proj-halvorsen', 'type': 'channel', 'threads': [], 'last_scan': f'{now - 60:.6f}',
                 'due': now + DAY, 'next_full': now + DAY}]}, [])
        self.slack = base.Fake({'C0HALVORS1': [{'type': 'message', 'ts': f'{now - 30:.6f}', 'user': 'U0LEO0002', 'text': 'Made up.'}]})

    def wake(self, *items):
        self.app.fleet_woken(list(items))

    def test_a_wake_reads_that_conversation_first_at_the_next_read(self):
        machine_app_sync.sync_slack(self.store, {}, TEAM, self.slack)
        self.assertEqual(self.slack.calls, [])  # a quiet channel: the new message would wait until tomorrow
        resting = threading.Event()
        self.app.collector_wakes, self.app.collector_resting = {'work-slack': resting}, {'work-slack'}
        self.wake({'source': 'slack', 'account': KEY, 'conversation': 'C0HALVORS1'})
        self.assertTrue(resting.is_set())  # the collector stops resting for it
        machine_app_sync.sync_slack(self.store, {}, TEAM, self.slack)
        self.assertEqual([(m, p['channel']) for m, p in self.slack.calls], [('conversations.history', 'C0HALVORS1')])
        machine_app_sync.sync_slack(self.store, {}, TEAM, self.slack)
        self.assertEqual(len(self.slack.calls), 1)  # once read, it rests as before

    def test_another_sign_in_an_unknown_conversation_or_a_bad_wake_reads_nothing(self):
        self.wake({'source': 'slack', 'account': 't0other01:u0riley01', 'conversation': 'C0HALVORS1'},
                  {'source': 'slack', 'account': KEY, 'conversation': 'C0NOTHERE1'},
                  {'source': 'slack', 'account': '', 'conversation': 'C0HALVORS1'},
                  {'source': 'nope', 'account': KEY, 'conversation': 'C0HALVORS1'}, 'junk', None)
        self.assertEqual(slack_source.READ_NOW, {})
        machine_app_sync.sync_slack(self.store, {}, TEAM, self.slack)
        self.assertEqual(self.slack.calls, [])


class Inbox(unittest.TestCase):
    def step(self, woken):
        f = test_device_connect.fleet_with(self, [])
        f.woken = woken
        wakes = [{'source': 'slack', 'account': KEY, 'conversation': 'C0HALVORS1'}]
        f.last, f.directory, f.untold = {'shared': time.monotonic()}, lambda *a, **k: {}, lambda db: False
        f.relay.call = lambda method, path, *a, **k: {'wakes': wakes} if path.startswith('/inbox') else {}
        with patch.object(f, 'set_meta', lambda *a: None), patch.object(f, 'meta', lambda *a: None):
            try:
                f.step(wait=1)
            except (AttributeError, KeyError, TypeError):  # the rest of a step needs a whole Fleet; the wake is handed on before it
                pass
        return wakes

    def test_the_inbox_s_wakes_go_to_the_app_and_a_failing_one_is_only_logged(self):
        got = []
        wakes = self.step(got.append)
        self.assertEqual(got, [wakes])
        app = object.__new__(machine_main.App)
        app.slack_woken = lambda item: {}['missing']
        with self.assertLogs(level='ERROR') as logged:
            self.step(app.fleet_woken)
        self.assertIn('wake source=slack error=KeyError', '\n'.join(logged.output))


if __name__ == '__main__':
    unittest.main()
