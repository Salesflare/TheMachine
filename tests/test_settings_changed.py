"""The names of the settings that differ from their default (machine/app/settings_changed.py): names only, and nothing on a new Machine."""
import contextlib
import json
import sqlite3
import tempfile
import unittest
from pathlib import Path

import machine.main as a
import help_topics
from machine import error_feed, notify, security_levels
from machine.app import settings_changed
from machine.app.settings_actions import activity_report
from machine.learning import team_learnings
from machine.store import history
from machine.voice import voice_input
from timeutil import now


class SettingsChangedTests(unittest.TestCase):
    def setUp(self):
        temp = tempfile.TemporaryDirectory()
        self.addCleanup(temp.cleanup)
        self.path = Path(temp.name) / 'events.sqlite'
        self.store = a.Store(self.path)

    def names(self, config=None):
        with contextlib.closing(sqlite3.connect(self.path)) as db:
            db.execute('PRAGMA query_only=ON')  # it only reads
            return settings_changed.report(db, config)

    def test_a_new_machine_and_choices_equal_to_the_default_name_nothing(self):
        self.assertEqual(self.names(), [])
        self.assertEqual(self.names({}), [])
        with self.store.connect() as db:
            for kind, places in notify.DEFAULTS.items():
                for place, on in places.items():
                    notify.set_pref(db, kind, place, on)
            for key, values in security_levels.OWN.items():
                security_levels.set_pref(db, key, values[0])
            voice_input.set_prefs(db, {'engine': 'auto', 'language': ''}, False)
            error_feed.set_on(db, True)
        self.assertEqual(self.names({'work_hours': {'days': 'mon-fri', 'start': '08:00'}, 'digest_at': '08:30', 'clock': 'auto', 'evening_at': None,
                                     'weekly_recap': {'enabled': False}, 'agents': {'codex': {}}}), [])  # that recap was never a choice
        self.assertEqual(self.names({'digest_at': '09:35', 'work_hours': {'morning': '09:30'}}), ['snooze_time'])  # the digest followed by itself

    def test_each_place_names_what_differs(self):
        config = {'work_hours': {'days': [1, 2], 'start': '09:00', 'end': '18:00', 'morning': '09:00'}, 'digest_at': '10:15', 'evening_at': '17:00',
                  'clock': '24h', 'chat_model': {'model': 'secret-model'}, 'chat_fast': True, 'agents': {'codex': {'env': 'secret-env'}, 'claude': {'session': 'secret'}},
                  'weekly_recap': {'enabled': False, 'chosen': True, 'weekday': 1, 'at': '07:00'}}
        self.assertEqual(self.names(config), ['work_days', 'work_from', 'work_until', 'snooze_time', 'digest_time', 'evening_time', 'recap', 'recap_time', 'time_format',
                                              'chat_model', 'chat_fast', 'codex_place', 'claude_place'])
        with self.store.connect() as db:
            notify.set_pref(db, 'digest', 'email', False)
            notify.set_pref(db, 'evening', 'telegram', True)
            help_topics.set_on(db, False)
            security_levels.set_pref(db, 'meet_asks', 'off')
            team_learnings.set_pref(db, 'vote', 'ask')
            team_learnings.set_pref(db, 'auto', 'off')
            error_feed.set_on(db, False)
            voice_input.set_prefs(db, {'language': 'nl', 'talk_voice': 'marin'}, False)
        self.assertEqual(self.names(), ['notify_digest_email', 'notify_evening_telegram', 'voice_language', 'talk_voice', 'meet_asks', 'help_topics',
                                        'learnings_auto', 'learnings_vote', 'error_reports'])

    def test_the_level_is_named_only_at_careful_and_automatic_not_when_it_went_along(self):
        with self.store.connect() as db:
            security_levels.set_pref(db, 'learnings', 'off')
        self.assertEqual(self.names(), ['learnings'])
        with self.store.connect() as db:
            security_levels.apply(db, 'careful')
        self.assertEqual(self.names(), ['security_level', *settings_changed.SECURITY])

    def test_a_connections_history_is_named_once_and_never_which(self):
        with self.store.connect() as db:
            for account in ('work-secret', 'other-secret'):
                history.choose(db, account, 'all', now())
        self.assertEqual(self.names(), ['history'])

    def test_only_names_from_the_list_and_a_broken_part_names_nothing(self):
        found = self.names({'work_hours': 'broken', 'clock': 'private words', 'digest_at': 'private', 'chat_model': 'private'})
        self.assertEqual(found, ['chat_model'])
        self.assertLessEqual(set(found), set(settings_changed.NAMES))
        self.assertEqual(len(set(settings_changed.NAMES)), len(settings_changed.NAMES))
        with contextlib.closing(sqlite3.connect(':memory:')) as db:
            self.assertEqual(settings_changed.report(db, {}), [])  # no tables at all
        with contextlib.closing(sqlite3.connect(self.path)) as db:  # nothing that is sent already carries it
            self.assertNotIn('settings', json.dumps(activity_report(db, 'UTC', now())))


if __name__ == '__main__':
    unittest.main()
