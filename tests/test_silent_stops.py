"""Things that stop by themselves and said nothing: told once, on a work day within the hours, and once more three working
days later (machine/app/silent_stops.py); a routine's last day is a line in the morning summary, and a phone whose
notifications stopped stays listed with how to get them back. No real sends."""
import datetime as dt
import json
import tempfile
import unittest
from pathlib import Path
from unittest.mock import Mock, patch

import assistant
from machine import notify
from machine.app import silent_stops, source_stopped
from machine.app.history import pace_after
from machine.delivery import push as pushes
from machine.people import linkedin_connections as connections
from machine.routines import core as routines
from machine.skills import core as skills
from machine.store import history
from pinned import pinned

TUESDAY = dt.datetime(2026, 12, 8, 9, 0, tzinfo=dt.timezone.utc)
DAY, HOUR = dt.timedelta(days=1), dt.timedelta(hours=1)
LINKEDIN = {'id': 'li', 'service': 'linkedin', 'transport': 'linkedin-inbox'}
PHONE = {'id': 'phone', 'service': 'android', 'transport': 'machine_app'}
MAC = {'id': 'mac', 'service': 'imessage', 'transport': 'desktop'}


class SilentStops(unittest.TestCase):
    def setUp(self):
        folder = tempfile.TemporaryDirectory()
        self.addCleanup(folder.cleanup)
        self.folder, self.app = folder.name, object.__new__(assistant.App)
        self.store = self.app.store = assistant.Store(Path(folder.name, 'machine.sqlite'))
        self.app.config = {'accounts': [LINKEDIN, PHONE, MAC], 'dashboard_host': 'machine.example'}
        self.app.notify_on, self.app.notify_mail_target = Mock(return_value=False), Mock(return_value=None)
        self.push, self.wake = Mock(return_value=[{'status': 201}]), Mock()
        for name, value in (('push_reach', Mock(return_value=([], 1))), ('app_wake', self.wake)):
            fake = patch.object(source_stopped, name, value)
            fake.start()
            self.addCleanup(fake.stop)
        for account in ('li', 'phone', 'mac'):
            self.checkpoint(account)
        with self.store.connect() as db:
            skills.ensure(db)

    def checkpoint(self, account, state=None, error=None, at=TUESDAY):
        with self.store.connect() as db:
            db.execute('INSERT OR REPLACE INTO checkpoints(account_id,state,last_success,error,failures) VALUES(?,?,?,?,0)',
                       (account, json.dumps(state or {}), at.isoformat(), error))

    def message(self, account, at):
        with self.store.connect() as db:
            db.execute("INSERT INTO events(account_id,source_id,kind,occurred_at,title,body,metadata,content_hash,ingested_at) "
                       "VALUES(?,?,'android.notification',?,'a','b','{}','h',?)", (account, account + at.isoformat(), at.isoformat(), at.isoformat()))

    def step(self, at):
        self.app.silent_looked_at, self.app.silent_awake_since = at - silent_stops.EVERY, at - DAY  # awake, the day's try made
        with pinned(at.isoformat()), patch.object(silent_stops, '_tried', return_value=True):
            return silent_stops.step(self.app, at, push=self.push, telegram=Mock(), mail=Mock())

    def said(self):
        payload = self.push.call_args.args[3]
        return payload['title'], payload['body'], payload['url']

    def fails(self, at, error='linkedin_odd_page', own=True):
        with self.store.connect() as db:
            state = connections.get_state(db, 'li')
            connections.after(state, at, failed=error, own=own)
            connections.put_state(db, 'li', state)

    def test_connections_off_for_more_than_two_days_are_told_once_and_once_more(self):
        self.fails(TUESDAY)
        self.assertEqual(self.step(TUESDAY + DAY), {})
        self.fails(TUESDAY + DAY)
        self.assertEqual(list(self.step(TUESDAY + 2 * DAY + HOUR).values()), [['push']])
        title, body, url = self.said()
        self.assertEqual(title, 'LinkedIn is only partly read')
        self.assertRegex(body, r'^LinkedIn connections haven’t been read since .*8.*New messages still come in\.')
        self.assertTrue(url.startswith('https://machine.example/#reconnect='))
        self.assertTrue(notify.APP_ID.fullmatch(self.push.call_args.args[3]['tag']))
        for days in (3, 6):
            self.assertEqual(self.step(TUESDAY + days * DAY + HOUR), {})  # Friday and Monday
        self.assertEqual(len(self.step(TUESDAY + 7 * DAY + HOUR)), 1)  # Thursday to Tuesday: three working days
        self.assertEqual(self.said()[0], 'Reminder: LinkedIn is only partly read')
        self.assertEqual(self.step(TUESDAY + 14 * DAY), {})
        self.fails(TUESDAY + 14 * DAY, error=None)
        self.step(TUESDAY + 14 * DAY + HOUR)
        self.assertEqual(self.wake.call_args.args[2], 'clear')
        with self.store.connect() as db:
            self.assertEqual(source_stopped.kept(db, silent_stops.NAME), {})

    def test_older_messages_and_connections_are_one_message(self):
        self.fails(TUESDAY)
        state = {}
        pace_after({'pause_minutes': (1, 2)}, state, TUESDAY, failed='linkedin_query_failed')
        with self.store.connect() as db:
            history.save(db, 'li', state, TUESDAY.isoformat())
        self.assertEqual(len(self.step(TUESDAY + 3 * DAY)), 1)
        self.assertIn('connections and older messages', self.said()[1])
        pace_after({'pause_minutes': (1, 2)}, state, TUESDAY + DAY, failed='linkedin_browser_busy')
        self.assertIn('failed_since', state)  # a busy browser says nothing either way
        pace_after({'pause_minutes': (1, 2)}, state, TUESDAY + DAY)
        self.assertNotIn('failed_since', state)

    def test_not_for_a_busy_browser_catch_up_or_a_source_that_is_told_already(self):
        self.fails(TUESDAY, 'linkedin_browser_busy')
        self.fails(TUESDAY, own=False)
        self.assertEqual(self.step(TUESDAY + 3 * DAY), {})
        self.fails(TUESDAY)
        self.checkpoint('li', error='linkedin_signed_out')
        self.assertEqual(self.step(TUESDAY + 3 * DAY), {})

    def test_a_read_that_fails_in_between_makes_no_second_first_message(self):
        self.fails(TUESDAY)
        self.message('mac', TUESDAY - HOUR)
        away = {'reconciliation_error': 'imessage_offline', 'mac_silent_since': (TUESDAY - DAY).isoformat()}
        self.checkpoint('mac', away)
        self.assertEqual(len(self.step(TUESDAY + 2 * DAY + HOUR)), 2)
        for account, state in (('li', None), ('mac', away)):
            self.checkpoint(account, state, error='timeout')
        self.assertEqual(self.step(TUESDAY + 2 * DAY + 2 * HOUR), {})
        self.wake.assert_not_called()  # its notification stays: it isn't solved
        for account, state in (('li', None), ('mac', away)):
            self.checkpoint(account, state)
        self.assertEqual(self.step(TUESDAY + 2 * DAY + 3 * HOUR), {})

    def test_a_laptop_that_just_woke_tries_first(self):
        self.message('mac', TUESDAY - HOUR)
        self.checkpoint('mac', {'reconciliation_error': 'imessage_offline', 'mac_silent_since': TUESDAY.isoformat()})
        with self.store.connect() as db:
            state = connections.get_state(db, 'li')
            connections.after(state, TUESDAY, failed='linkedin_odd_page')
            connections.put_state(db, 'li', state)
        woke = TUESDAY + 6 * DAY  # asleep since the first failed read
        self.app.silent_looked_at, look = TUESDAY, lambda at: silent_stops.step(self.app, at, push=self.push, telegram=Mock(), mail=Mock())
        with pinned(woke.isoformat()):
            self.assertEqual(look(woke), {})
            for minutes in range(5, 70, 5):
                self.assertEqual(look(woke + dt.timedelta(minutes=minutes)), {})
            self.assertEqual(len(look(woke + dt.timedelta(minutes=70))), 1)  # the Mac, still silent
            with self.store.connect() as db:
                state = connections.get_state(db, 'li')
                connections.after(state, woke + HOUR, failed='linkedin_odd_page')
                connections.put_state(db, 'li', state)
            self.assertEqual(len(look(woke + dt.timedelta(minutes=75))), 1)  # LinkedIn, tried again and still off

    def test_never_at_night_or_on_a_day_off(self):
        self.fails(TUESDAY)
        self.assertEqual(self.step(TUESDAY + 2 * DAY + 14 * HOUR), {})  # midnight
        self.assertEqual(self.step(TUESDAY + 4 * DAY), {})  # Saturday
        self.assertEqual(len(self.step(TUESDAY + 6 * DAY)), 1)

    def test_a_phone_that_brought_messages_and_went_silent(self):
        away = {'reconciliation_error': 'android_offline', 'transport': 'machine_app', 'phone_silent_since': TUESDAY.isoformat()}
        self.checkpoint('phone', away)
        self.assertEqual(self.step(TUESDAY + 6 * DAY), {})  # nothing came in the week before: not missed
        for hours in range(1, 40):
            self.message('phone', TUESDAY - hours * HOUR)
        self.assertEqual(self.step(TUESDAY + 2 * DAY), {})
        self.assertEqual(len(self.step(TUESDAY + 3 * DAY)), 1)
        title, body, _ = self.said()
        self.assertEqual(title, 'Your phone isn’t sending')
        self.assertRegex(body, r'^Nothing has come in from its apps since .*8.*notification access')

    def test_a_mac_that_brought_imessages(self):
        self.message('mac', TUESDAY - HOUR)
        self.checkpoint('mac', {'reconciliation_error': 'imessage_offline', 'mac_silent_since': TUESDAY.isoformat()})
        self.assertEqual(self.step(TUESDAY + 2 * DAY), {})
        self.assertEqual(len(self.step(TUESDAY + 3 * DAY)), 1)
        self.assertRegex(self.said()[1], r'^No iMessages have come in from it since .*8')

    def test_a_learned_skill_that_switched_itself_off(self):
        with self.store.connect() as db:
            db.execute("INSERT INTO skills(id,slug,name,description,body,status,origin,sha,created_at,updated_at) "
                       "VALUES('sk_1','file-expenses','File expenses','d','b','on','learned','x',?,?)", ((TUESDAY - 90 * DAY).isoformat(),) * 2)
        with pinned(TUESDAY.isoformat()):
            self.assertTrue(self.keeper().retire('sk_1', 3))
        self.assertEqual(len(self.step(TUESDAY + HOUR)), 1)
        title, body, url = self.said()
        self.assertEqual(title, 'Learned skill “File expenses” is off')
        self.assertIn('on 3 to-dos in a row', body)
        self.assertTrue(url.endswith('#learning=skills'))
        with pinned((TUESDAY + 2 * HOUR).isoformat()):
            self.keeper().toggle('sk_1', True)
            self.keeper().toggle('sk_1', False)  # the owner's own Off says nothing
        self.assertEqual(self.step(TUESDAY + 6 * DAY), {})

    def keeper(self):
        return skills.Skills(self.store.connect, Path(self.folder, 'workspace'))

    def test_a_skill_that_went_off_long_ago_is_no_news(self):
        with self.store.connect() as db:
            db.execute("INSERT INTO skills(id,slug,name,description,body,status,origin,sha,created_at,updated_at,note) "
                       "VALUES('sk_1','a','A','d','b','off','learned','x',?,?,'failed:3')", ((TUESDAY - 90 * DAY).isoformat(),) * 2)
        self.assertEqual(self.step(TUESDAY), {})


class InTheSummaryAndSettings(unittest.TestCase):
    setUp = SilentStops.setUp
    checkpoint = SilentStops.checkpoint

    def test_a_routine_past_its_last_day_is_one_line_never_a_summary_of_its_own(self):
        due = [{'title': 'Answer the school'}]
        self.assertIn('Routine “Price watch” reached its last day and is off now.', notify.compose([], due, [], ended=['Price watch'])['text'])
        self.assertIn('2 routines reached their last day', notify.compose([], due, [], ended=['A', 'B'])['text'])
        self.assertNotIn('Price watch', notify.compose([], due, [], show_text=False, ended=['Price watch'])['text'])
        self.assertIsNone(notify.compose([], [], [], ended=['Price watch']))

    def test_only_routines_that_ended_since_the_last_summary(self):
        with self.store.connect() as db:
            routines.ensure(db) if hasattr(routines, 'ensure') else None
            columns = [r[1] for r in db.execute('PRAGMA table_info(routines)')]
            for i, (state, until, at) in enumerate((('paused', '2026-12-07', TUESDAY), ('paused', '2026-12-01', TUESDAY - 6 * DAY), ('paused', None, TUESDAY),
                                                    ('on', '2026-12-31', TUESDAY))):
                row = {c: '' for c in columns} | {'id': f'r{i}', 'name': f'Routine {i}', 'state': state, 'until': until, 'updated_at': at.isoformat()}
                db.execute(f"INSERT INTO routines({','.join(row)}) VALUES({','.join('?' * len(row))})", tuple(row.values()))
        self.assertEqual(self.app.routines_ended_lately(TUESDAY + HOUR), ['Routine 0'])

    def test_a_phone_that_stopped_stays_listed_until_it_is_back(self):
        with self.store.connect() as db:
            notify.app_device_add(db, 'a' * 16, 'fcm', 'Pixel', TUESDAY.isoformat())
        answer = {'sent': 0, 'removed': ['a' * 16]}
        with patch.object(pushes, 'cloud_target', return_value=('https://x.example', 't')), patch.object(notify, 'app_push', return_value=answer):
            pushes.app_wake(self.store, {}, 'test', 'push-test')
        with self.store.connect() as db:
            self.assertEqual((notify.app_devices(db), [g['label'] for g in notify.app_devices_gone(db)]), ([], ['Pixel']))
            notify.app_device_add(db, 'b' * 16, 'fcm', 'Pixel', TUESDAY.isoformat())
            self.assertEqual((len(notify.app_devices(db)), notify.app_devices_gone(db)), (1, []))

    def test_a_phones_browser_whose_push_expired(self):
        with self.store.connect() as db:
            for name, computer in (('phone', 'other'), ('desk', 'linux')):
                db.execute("INSERT INTO push_subscriptions(endpoint,p256dh,auth,created_at,computer) VALUES(?,'k','a',?,?)", ('https://push.example/' + name, TUESDAY.isoformat(), computer))
            rows = [dict(r) for r in db.execute('SELECT endpoint,p256dh,auth FROM push_subscriptions')]
        gone = lambda request: {'results': [{'endpoint': r['endpoint'], 'status': 410} for r in rows]}  # noqa: E731
        with patch.object(pushes, 'shown_key', return_value=''):
            pushes.web_send(self.store, {}, rows, {}, 'x', sender=gone)
        with self.store.connect() as db:
            [line] = notify.app_devices_gone(db)
            self.assertEqual((line['platform'], db.execute('SELECT count(*) FROM push_subscriptions').fetchone()[0]), ('web', 0))
        self.app.push_subscribe_action('push_subscribe', {'endpoint': 'https://push.example/new', 'keys': {'p256dh': 'k' * 40, 'auth': 'a' * 20}, 'computer': 'other'}, owner_dashboard=True)
        with self.store.connect() as db:
            self.assertEqual(notify.app_devices_gone(db), [])


if __name__ == '__main__':
    unittest.main()
