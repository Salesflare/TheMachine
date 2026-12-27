"""A source that stopped until the owner signs in again reaches them once, and once more after 3 days
(machine/app/source_stopped.py). No real sends."""
import datetime as dt
import json
import tempfile
import unittest
from pathlib import Path
from unittest.mock import Mock, patch

import assistant
from machine import connection_state, notify
from machine.app import source_stopped as ss
from pinned import pinned

MAIL = {'id': 'acme-gmail', 'service': 'gmail', 'transport': 'broker', 'email': 'sam@acme.example', 'boundary': 'work:Acme'}
CALENDAR = {**MAIL, 'id': 'acme-calendar', 'service': 'calendar', 'calendar_id': 'primary'}
SLACK = {'id': 'acme-slack', 'service': 'slack', 'display_name': 'Acme', 'boundary': 'work:Acme'}
START = dt.datetime(2026, 11, 10, 10, 0, tzinfo=dt.timezone.utc)
READ = '2026-11-10T09:10:00+00:00'
ENDED = 'gmail:google_signin_expired'


class SourceStopped(unittest.TestCase):
    def setUp(self):
        folder = tempfile.TemporaryDirectory()
        self.addCleanup(folder.cleanup)
        self.app = object.__new__(assistant.App)
        self.app.store = assistant.Store(Path(folder.name, 'machine.sqlite'))
        self.app.config = {'accounts': [MAIL, CALENDAR, SLACK], 'telegram_owner': '1', 'manage_url': 'https://app.example.test/setup',
                           'dashboard_host': 'machine.example'}
        self.app.notify_mail_target = Mock(return_value=('https://app.example.test/mail', 'fake'))
        self.app.notify_on = Mock(return_value=True)
        self.push, self.telegram, self.mail, self.wake = Mock(return_value=[{'status': 201}]), Mock(return_value={'messageId': '77'}), Mock(return_value=True), Mock()
        for name, value in (('push_reach', Mock(return_value=([], 1))), ('telegram_on', Mock(return_value=True)), ('app_wake', self.wake),
                            ('local_tz', lambda: dt.timezone.utc)):
            fake = patch.object(ss, name, value)
            fake.start()
            self.addCleanup(fake.stop)
        for account in (MAIL, CALENDAR, SLACK):
            self.message(account['id'], '2026-11-09T09:00:00+00:00')
            self.reads(account['id'])

    def message(self, account, at):
        with self.app.store.connect() as db:
            db.execute("INSERT INTO events(account_id,source_id,kind,occurred_at,title,body,metadata,content_hash,ingested_at) "
                       "VALUES(?,?,'gmail.message',?,'a','b','{}','h',?)", (account, account + at, at, at))

    def checkpoint(self, account, error, read=READ):
        with self.app.store.connect() as db:
            db.execute("INSERT OR REPLACE INTO checkpoints(account_id,state,last_success,error,error_at,failures) VALUES(?,'{}',?,?,?,?)",
                       (account, read, error, READ if error else None, 9 if error else 0))

    def reads(self, account):
        self.checkpoint(account, None)

    def step(self, **after):
        at = START + dt.timedelta(**after)
        with pinned(at.isoformat()), patch.object(connection_state, 'now', at.isoformat):
            self.app.sources_looked_at = None
            return ss.step(self.app, at, push=self.push, telegram=self.telegram, mail=self.mail)

    def told(self):
        return self.push.call_count, self.telegram.call_count, self.mail.call_count

    def test_said_once_after_an_hour_then_once_more_after_three_days(self):
        self.checkpoint('acme-gmail', ENDED)
        self.assertEqual(self.step(), {})
        self.assertEqual(self.step(minutes=55), {})
        self.assertEqual(list(self.step(minutes=61).values()), [['push', 'telegram', 'email']])
        payload = self.push.call_args.args[3]
        self.assertEqual(payload['title'], 'Gmail (sam@acme.example) needs you to sign in again')
        self.assertRegex(payload['body'], r'^New mail hasn’t come in since .*Nov 10.*9:10|New mail hasn’t come in since .*10 Nov.*09:10')
        key = ss.ref(MAIL, ENDED)
        self.assertEqual((payload['tag'], payload['url']), ('source-' + key, 'https://machine.example/#reconnect=' + key))
        self.assertTrue(notify.APP_ID.fullmatch(payload['tag']))
        self.assertNotIn('sam', payload['tag'])
        self.assertIn('https://app.example.test/open#reconnect=' + key, self.mail.call_args.args[3])
        for hours in (3, 24, 71):
            self.step(hours=hours)
        self.assertEqual(self.told(), (1, 1, 1))
        self.step(hours=74)
        self.assertEqual(self.told(), (2, 2, 2))
        self.assertEqual(self.push.call_args.args[3]['title'], 'Gmail (sam@acme.example) still needs you to sign in again')
        for days in (4, 7, 30):
            self.step(days=days)
        self.assertEqual(self.told(), (2, 2, 2))

    def test_one_sign_in_is_one_message_named_after_the_mailbox(self):
        self.checkpoint('acme-calendar', 'calendar:google_signin_expired')
        self.checkpoint('acme-gmail', ENDED)
        self.step()
        self.assertEqual(len(self.step(hours=2)), 1)
        self.assertEqual(self.told(), (1, 1, 1))
        self.assertIn('Gmail', self.push.call_args.args[3]['title'])

    def test_it_goes_away_when_it_reads_again(self):
        self.checkpoint('acme-gmail', ENDED)
        self.step()
        self.step(hours=2)
        self.reads('acme-gmail')
        self.step(hours=3)
        self.assertEqual(self.wake.call_args.args[2:], ('clear', 'source-' + ss.ref(MAIL, ENDED)))
        self.assertEqual(self.telegram.call_args.kwargs, {'message_id': '77'})
        self.assertEqual(self.push.call_count, 1)
        self.checkpoint('acme-gmail', ENDED)  # and stops again the same day: the same stop, nothing new said
        self.step(hours=5)
        self.step(hours=7)
        self.assertEqual(self.push.call_count, 1)
        self.reads('acme-gmail')
        self.step(hours=8)
        self.step(hours=40)
        with self.app.store.connect() as db:
            self.assertEqual(ss.kept(db), {})
        self.checkpoint('acme-gmail', ENDED)  # days later: a new stop
        self.step(days=5)
        self.step(days=5, hours=2)
        self.assertEqual(self.push.call_count, 2)

    def test_trouble_that_is_not_theirs_says_nothing(self):
        for error in ('google_broker_unreachable', 'gmail_http:HTTP_503', 'slack_http:HTTP_429', 'network_error', 'x:userRateLimitExceeded:HTTP_403',
                      'connector_code', 'signal_outdated', 'gmail:not_set_up', 'imessage_offline', 'android_offline'):
            self.checkpoint('acme-slack', error)
            self.step()
            self.assertEqual(self.step(days=2), {}, error)
        self.assertEqual(self.told(), (0, 0, 0))

    def test_access_taken_away_and_an_organization_that_blocks(self):
        self.checkpoint('acme-slack', 'slack_http:HTTP_403')
        self.checkpoint('acme-gmail', 'microsoft_signin_blocked')
        self.step()
        self.assertEqual(len(self.step(hours=2)), 2)
        said = sorted(c.args[3]['title'] for c in self.push.call_args_list)
        self.assertEqual(said, ['Slack (Acme) needs your help', 'Your organization blocks Gmail (sam@acme.example)'])

    def test_a_network_failure_in_between_is_the_same_stop(self):
        self.checkpoint('acme-gmail', ENDED)
        self.step()
        self.step(hours=2)
        self.checkpoint('acme-gmail', 'network_error')
        self.step(hours=30)
        self.checkpoint('acme-gmail', ENDED)
        self.step(hours=60)
        self.assertEqual(self.push.call_count, 1)

    def test_never_at_night_or_outside_the_hours(self):
        self.checkpoint('acme-gmail', ENDED)
        self.step()
        with patch.object(ss, 'in_hours', return_value=True):  # hours round the clock
            self.assertEqual(self.step(hours=16), {})  # 02:00
        self.assertEqual(self.step(hours=13), {})  # 23:00
        self.assertEqual(len(self.step(hours=24)), 1)

    def test_hardly_used_paused_shared_or_never_working_is_not_told(self):
        with self.app.store.connect() as db:
            db.execute("UPDATE events SET ingested_at='2026-08-01T09:00:00+00:00' WHERE account_id='acme-slack'")
        self.checkpoint('acme-slack', 'slack_http:HTTP_401')
        self.step()
        self.assertEqual(self.step(hours=2), {})
        self.app.config['accounts'] = [{**MAIL, 'signals': False}]
        self.checkpoint('acme-gmail', ENDED)
        self.step(hours=3)
        self.assertEqual(self.step(hours=5), {})
        self.app.config['accounts'] = [{**MAIL, 'shared': {'fleet_name': 'Acme'}}]
        self.step(hours=6)
        self.assertEqual(self.step(hours=8), {})
        self.app.config['accounts'] = [MAIL]
        self.checkpoint('acme-gmail', ENDED, read=None)
        self.step(hours=9)
        self.assertEqual(self.step(hours=11), {})

    def test_text_in_notifications_off_names_no_mailbox(self):
        self.checkpoint('acme-gmail', ENDED)
        self.step()
        with patch.object(ss, 'notify_text', return_value=False):
            self.step(hours=2)
        self.assertNotIn('sam@', json.dumps([self.push.call_args.args[3], self.telegram.call_args.args[1], self.mail.call_args.args[3]]))

    def test_looks_every_five_minutes_and_keeps_no_name(self):
        self.checkpoint('acme-gmail', ENDED)
        self.step()
        with patch.object(ss, 'standing') as standing:
            ss.step(self.app, START + dt.timedelta(minutes=2))
        standing.assert_not_called()
        with self.app.store.connect() as db:
            self.assertNotIn('sam', json.dumps(ss.kept(db)))


if __name__ == '__main__':
    unittest.main()
