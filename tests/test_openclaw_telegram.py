"""The two settings OpenClaw gets for Telegram: only while The Machine's messages go through its bot, once, and never over the owner's own."""
import json
import os
import subprocess
import tempfile
import unittest
from pathlib import Path
from unittest import mock

from machine.delivery import openclaw_telegram as settings, telegram_bot

BOT = {'channels': {'telegram': {'botToken': 'fixture'}}}
HEALTH = [{'id': 'gateway', 'service': 'gateway'}]


class Settings(unittest.TestCase):
    def setUp(self):
        folder = tempfile.TemporaryDirectory()
        self.addCleanup(folder.cleanup)
        self.folder, self.calls, self.said = Path(folder.name), [], []
        self.theirs, self.config = self.folder / 'openclaw.json', {'telegram_owner': '1000001', 'accounts': HEALTH, 'database': str(self.folder / 'events.sqlite')}
        self.enterContext(mock.patch.dict(os.environ, {'OPENCLAW_CONFIG_PATH': str(self.theirs)}))
        self.enterContext(mock.patch.object(settings.openclaw_gateway, 'wait', return_value=0))

    def run_(self, command, **_):
        self.calls.append(command[3])
        return subprocess.CompletedProcess(command, 0, '', '')

    def given(self, theirs=BOT, version='2026.11.33', openclaw='openclaw', **config):
        self.calls.clear()
        self.theirs.write_text(json.dumps(theirs))
        (self.folder / 'config.json').write_text(json.dumps({**self.config, **config}))
        found = settings.apply(self.folder / 'config.json', openclaw, version, self.run_, self.said.append)
        self.assertEqual(found, self.calls)
        return found

    def test_once_and_said(self):
        self.assertEqual(self.given(), [settings.PREVIEWS, settings.AUDIT])
        self.assertEqual(self.said, [settings.SAID[settings.PREVIEWS], settings.SAID[settings.AUDIT]])
        self.assertEqual(self.given(), [])  # taken out or set back by the owner: theirs

    def test_not_where_the_messages_dont_go_through_it(self):
        self.assertEqual(self.given(telegram_owner=''), [])
        self.assertEqual(self.given(openclaw=None), [])
        self.assertEqual(self.given(openclaw_off=True), [])
        self.assertEqual(self.given({'channels': {}}), [])  # never a half-made channel
        self.assertEqual(self.given({'channels': {'telegram': {'enabled': False, 'botToken': 'x'}}}), [])
        with mock.patch.object(telegram_bot, 'direct', return_value=True):  # a bot of The Machine's own
            self.assertEqual(self.given(), [])
        with mock.patch.object(settings.openclaw_gateway, 'wait', return_value=None):  # still starting: the next update
            self.assertEqual(self.given(), [])
        self.assertEqual(self.given(), [settings.PREVIEWS, settings.AUDIT])  # none of that counted as done

    def test_the_owners_own_stay(self):
        self.assertEqual(self.given({'channels': {'telegram': {'botToken': 'x', 'linkPreview': True}}, 'logging': {'audit': {'messages': 'off'}}}), [])

    def test_a_disabled_audit_stays_off(self):
        self.assertEqual(self.given({**BOT, 'logging': {'audit': {'enabled': False}}}), [settings.PREVIEWS])

    def test_the_audit_only_for_machine_health_and_an_openclaw_that_has_it(self):
        self.assertEqual(self.given(accounts=[]), [settings.PREVIEWS])
        self.assertEqual(self.given(version='2026.11.5'), [])
        self.assertEqual(self.given(), [settings.AUDIT])  # connected later


if __name__ == '__main__':
    unittest.main()
