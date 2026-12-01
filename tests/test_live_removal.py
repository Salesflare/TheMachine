"""Disconnect (connect_remove) stops a source in the running app, without restarting the service
(WorkersApp.retire_account): disconnecting the phone and connecting it again restarted the whole Machine, and its
dashboard said "Your Machine is restarting." Its collector ends and never reads again; the same id connected again is
a new collector. Sources a start sets up, and a connection a Fleet share rests behind, still restart."""
import json
import os
from pathlib import Path
import tempfile
import threading
import time
import unittest

import assistant
import machine.app.workers as machine_app_workers
import machine.main as machine_main
from machine.sources import phone_app
from seams import patch_everywhere

PHONE = {'id': 'phone', 'service': 'android', 'transport': phone_app.TRANSPORT, 'boundary': 'personal:phone', 'poll_seconds': 3600}
MAIL = {'id': 'work', 'service': 'gmail'}


class LiveRemoval(unittest.TestCase):
    def setUp(self):
        temp = tempfile.TemporaryDirectory()
        self.addCleanup(temp.cleanup)
        self.path = Path(temp.name) / 'config.json'
        self.path.write_text(json.dumps({'accounts': [MAIL, PHONE], 'database': str(Path(temp.name) / 'events.sqlite')}))
        self.app = app = object.__new__(assistant.App)
        app.config, app.config_path = json.loads(self.path.read_text()), self.path
        app.config_stamp = self.path.stat().st_mtime_ns
        app.store = machine_main.Store(Path(temp.name) / 'events.sqlite3', protect=True)
        app.store.accounts, app.store.exclusions, app.store.owner_user_ids = app.config['accounts'], {'phone': ['x'], 'work': ['y']}, set()
        app.stop = threading.Event()
        self.addCleanup(app.stop.set)
        app.collector_wakes, app.collector_reads, app.collector_resting = {}, {}, set()
        self.restarts = []
        restart = patch_everywhere(assistant, 'restart_self', side_effect=lambda delay=5: self.restarts.append(delay) or True)
        restart.start()
        self.addCleanup(restart.stop)

    def remove(self, account_id):
        return self.app.action('connect_remove', {'account': account_id}, owner_dashboard=True)

    def test_disconnecting_the_phone_stops_its_reads_without_a_restart(self):
        reads = []
        self.app.read_account = lambda account, source: reads.append(account['id']) or {'mode': 'incremental', 'events': 0}
        self.app.store.checkpoint = lambda account_id: {'mode': 'incremental'}
        phone = self.app.config['accounts'][1]
        collector = threading.Thread(target=self.app.collector, args=(phone,), daemon=True)
        collector.start()
        for _ in range(500):  # its first read, then its rest of an hour
            if 'phone' in self.app.collector_resting:
                break
            time.sleep(0.01)
        self.assertEqual(reads, ['phone'])
        self.assertEqual(self.remove('phone'), {'removed': 'phone', 'live': True, 'restarting': False})
        self.assertEqual(self.restarts, [])
        collector.join(5)
        self.assertFalse(collector.is_alive())  # it looked at once and ended, an hour before its next read
        self.assertEqual(reads, ['phone'])  # and never read again
        self.assertEqual([a['id'] for a in self.app.config['accounts']], ['work'])
        self.assertIs(self.app.store.accounts, self.app.config['accounts'])  # the store reads the same list
        self.assertEqual(self.app.store.exclusions, {'work': ['y']})
        self.assertEqual([a['id'] for a in json.loads(self.path.read_text())['accounts']], ['work'])

    def test_a_push_for_a_disconnected_phone_reads_nothing(self):
        # waiting out an error, a phone's collector wakes on its pushes (wait_for_retry): the removal's wake ends it
        reads = []
        self.app.read_account = lambda account, source: reads.append(account['id']) or {'mode': 'incremental', 'events': 0}
        with self.app.store.connect() as db:
            db.execute("INSERT INTO checkpoints(account_id,state,retry_at,error) VALUES('phone','{}','2999-01-01T00:00:00+00:00','network:x')")
        collector = threading.Thread(target=self.app.collector, args=(self.app.config['accounts'][1],), daemon=True)
        collector.start()
        time.sleep(0.2)
        self.remove('phone')
        collector.join(10)
        self.assertFalse(collector.is_alive())
        self.assertEqual(reads, [])

    def test_connected_again_it_reads_with_a_new_collector(self):
        begun = []
        self.app.collector = lambda account: begun.append(account)
        self.assertTrue(self.remove('work')['live'])
        saved = json.loads(self.path.read_text())
        self.path.write_text(json.dumps({**saved, 'accounts': [*saved['accounts'], dict(MAIL)]}))
        stamp = self.path.stat().st_mtime_ns + 1_000_000
        os.utime(self.path, ns=(stamp, stamp))
        self.assertEqual(self.app.action('accounts_follow', {}), {'accounts': ['phone', 'work'], 'taken': True})
        for _ in range(100):
            if begun:
                break
            time.sleep(0.01)
        self.assertEqual([a['id'] for a in begun], ['work'])
        self.assertFalse(self.app.collector_retired(begun[0]))  # the new one reads; only the old object is retired
        self.assertEqual(self.restarts, [])

    def test_sources_a_start_sets_up_still_restart(self):
        accounts = [{'id': 'chats', 'service': 'telegram'}, {'id': 'whatsapp', 'service': 'whatsapp'},
                    {'id': 'node', 'service': 'android', 'transport': 'openclaw-feed'},
                    {'id': 'own-intercom', 'service': 'intercom', 'workspace_id': 'w1'},
                    {'id': 'team-intercom', 'service': 'intercom', 'workspace_id': 'w1', 'shared': {'fleet_id': 'f1'}},
                    {'id': 'other-intercom', 'service': 'intercom', 'workspace_id': 'w2'}]
        live = {a['id']: machine_app_workers.live_removal(accounts, a) for a in accounts}
        # the owner's own Intercom a Fleet share rests behind: the share reads again, which a start sets up
        self.assertEqual(live, {'chats': False, 'whatsapp': False, 'node': False, 'own-intercom': False,
                                'team-intercom': True, 'other-intercom': True})
        self.assertTrue(machine_app_workers.live_removal(accounts, PHONE))
        self.app.config['accounts'].append({'id': 'node', 'service': 'android', 'transport': 'openclaw-feed'})
        self.assertEqual(self.app.retire_account('node'), False)
        self.assertIn('node', [a['id'] for a in self.app.config['accounts']])  # left to the restart


if __name__ == '__main__':
    unittest.main()
