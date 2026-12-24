"""An account from before connections named their service (no `service` key in config.json) has always meant Gmail, or
its transport's service (names.account_service). google_api.upgrade names it on every load of config.json, in the file
too at the service's start, so the features that read `service` straight off an account see it as the Gmail it is."""
import json
import sqlite3
import tempfile
import unittest
from pathlib import Path
from unittest import mock

from machine.sources import google_api
from machine.setup import google_pair
import machine.main
import onboarding
from machine import own_addresses
from machine.app import setup_nudge
from machine.app.workers import live_changes

OLD_GMAIL = {'id': 'work-gmail', 'transport': 'gog', 'email': 'sam@acme.example', 'boundary': 'work:Acme'}
BARE = {'id': 'mail', 'email': 'sam@home.example', 'boundary': 'personal:home'}  # neither service nor transport
OLD_WHATSAPP = {'id': 'phone', 'transport': 'wacli', 'boundary': 'personal:home'}
SLACK = {'id': 'work-slack', 'service': 'slack', 'transport': 'broker', 'boundary': 'work:Acme'}


class ServiceLessAccounts(unittest.TestCase):
    def setUp(self):
        self.temp = tempfile.TemporaryDirectory()
        self.addCleanup(self.temp.cleanup)
        self.path = Path(self.temp.name) / 'config.json'
        self.raw = {'gog': 'gog', 'owner_emails': ['sam@acme.example'], 'accounts': [dict(OLD_GMAIL), dict(BARE), dict(OLD_WHATSAPP), dict(SLACK)]}
        self.path.write_text(json.dumps(self.raw))

    def test_every_load_names_the_service_it_always_meant(self):
        services = [a['service'] for a in onboarding.load(self.path)['accounts']]
        self.assertEqual(services, ['gmail', 'gmail', 'whatsapp', 'slack'])
        config = json.loads(self.path.read_text())
        self.assertEqual([a['service'] for a in google_api.upgrade(config)['accounts']], services)  # follow_config's form
        self.assertEqual(google_api.upgrade(['not', 'a', 'config']), ['not', 'a', 'config'])  # a broken file changes nothing

    def test_the_service_s_start_writes_it_into_config_json_once(self):
        config = json.loads(self.path.read_text())
        machine.main.upgrade_accounts(config, self.path)
        saved = json.loads(self.path.read_text())
        self.assertEqual(saved['accounts'], config['accounts'])
        self.assertEqual([a.get('service') for a in saved['accounts']], ['gmail', 'gmail', 'whatsapp', 'slack'])
        self.assertEqual({k: v for k, v in saved['accounts'][0].items() if k != 'service'}, OLD_GMAIL)  # nothing else moves
        stamp = self.path.stat().st_mtime_ns
        with mock.patch.object(onboarding, 'save') as save:
            machine.main.upgrade_accounts(json.loads(self.path.read_text()), self.path)
        save.assert_not_called()
        self.assertEqual(self.path.stat().st_mtime_ns, stamp)

    def test_a_running_config_and_a_file_it_was_never_saved_to_agree(self):
        """The start could not save (a read-only file): following config.json then sees no account changed."""
        running = google_api.upgrade(json.loads(self.path.read_text()))
        found = live_changes(running, google_api.upgrade(json.loads(self.path.read_text())))
        self.assertEqual(found[:3], ([], [], []))

    def test_features_that_read_service_directly_see_the_gmail(self):
        config = onboarding.load(self.path)
        gmail = config['accounts'][0]
        # finding a Google sign-in again (reconnect, Disconnect, Work or Personal)
        self.assertIs(google_api.signed_in(config['accounts'], 'gmail', 'SAM@acme.example'), gmail)
        # connecting Google Calendar on the same sign-in pairs its Gmail, never a second Gmail for the same address;
        # connecting that Gmail again offers its Calendar
        ob = mock.Mock(run=mock.Mock(side_effect=AssertionError('asked gog for a sibling that is already connected')))
        calendar = {'id': 'work-calendar', 'service': 'calendar', 'transport': 'gog', 'email': 'sam@acme.example'}
        self.assertIsNone(google_pair.also(ob, config, calendar, ui=None))
        ob.run = mock.Mock(return_value=mock.Mock(stdout='{"accounts": []}'))
        self.assertIsNone(google_pair.also(ob, config, gmail, ui=None))
        ob.run.assert_called_once()  # it looked for the Calendar this Gmail's sign-in holds
        # the setup nudge for an own address no mailbox brings in: this one comes in
        with sqlite3.connect(':memory:') as db:
            own_addresses.ensure(db)  # seen as the owner's own sign-in on a calendar, never as mail coming in
            db.execute("INSERT INTO own_addresses VALUES('sam@acme.example','[\"calendar\"]','yours',NULL,'2026-12-01T09:00:00')")
            self.assertTrue(setup_nudge.other_address(db, self.raw))  # as it read before
            self.assertFalse(setup_nudge.other_address(db, config))


if __name__ == '__main__':
    unittest.main()
