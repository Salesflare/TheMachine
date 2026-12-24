"""What the live reads left out is read afterwards (machine/sources/read_gaps.py, machine/app/history.py history_gaps):
after more than a week without a good read (a computer off for the holidays, a paused Machine, an expired sign-in) only
the last seven days came in and the rest was lost, and the day before a chat's or calendar's first import never came in.
Every source is made up; no network, no wacli, no model."""
import base64
import datetime as dt
import json
from pathlib import Path
import tempfile
import unittest
from unittest import mock

import machine.app.history as app_history
import machine.app.sync as app_sync
import machine.main as machine_main
import machine.sources.gmail as gmail
from machine.sources import signal_chats, telegram, whatsapp
from machine.store import history
from machine.chat_stores import signal_store
from machine.sources import reading as sources
from machine.chat_stores import telegram_store
import test_live_arrival

NOW = dt.datetime.now(dt.timezone.utc).replace(microsecond=0)
DAY = dt.timedelta(days=1)


def ago(days):
    return NOW - days * DAY


class Base(unittest.TestCase):
    account = None

    def setUp(self):
        temp = tempfile.TemporaryDirectory()
        self.addCleanup(temp.cleanup)
        self.folder = Path(temp.name)
        self.store = machine_main.Store(self.folder / 'events.sqlite')
        self.app = object.__new__(machine_main.App)
        self.app.store, self.app.config = self.store, {'accounts': [self.account], 'database': str(self.store.path), 'history_days': 0}
        self.app.collector_resting = {self.account['id']}
        for name in ('free_disk', 'free_memory'):
            patched = mock.patch.object(app_history, name, return_value=True)
            patched.start()
            self.addCleanup(patched.stop)
        with self.store.connect() as db:
            db.executemany('INSERT INTO milestones(name,at) VALUES(?,?)', [('first_dig_done', ago(300).isoformat()),
                                                                          ('first_import:' + self.account['id'], ago(300).isoformat())])

    def last_read(self, days, **state):
        """The last good read was this many days ago."""
        with self.store.connect() as db:
            db.execute('INSERT OR REPLACE INTO checkpoints(account_id,state,last_success) VALUES(?,?,?)',
                       (self.account['id'], json.dumps({'mode': 'incremental', **state}), ago(days).isoformat()))

    def walk(self, most=200):
        with mock.patch.object(self.app, 'history_bookings', return_value=False), mock.patch.object(app_history, 'HISTORY_YIELD', 0):
            for n in range(most):
                if not self.app.history_step():
                    return n
        self.fail('the walk never ended')

    def rows(self):
        """{source id: (history, waits for the review)}"""
        with self.store.connect() as db:
            return {r['source_id']: (r['history'], r['analyzed_version'] < r['version'])
                    for r in db.execute('SELECT source_id,history,analyzed_version,version FROM events')}


class Mail(Base):
    account = {'id': 'work', 'service': 'gmail', 'email': 'owner@example.com', 'boundary': 'work:Example'}

    def setUp(self):
        super().setUp()
        self.mail = {f'm{days}': ago(days) for days in (1, 6, 8, 15, 19, 21, 40, 88, 95)}
        self.reads, test = [], self

        class Fake:
            def __init__(self, config, account): pass

            def profile(self):
                return {'emailAddress': 'owner@example.com', 'historyId': '900'}

            def get(self, resource, params=None):
                test.reads.append((resource, dict(params or {})))
                if resource == 'history':
                    if params['startHistoryId'] != '900':
                        raise sources.SourceError('gmail', 404)
                    return {'historyId': '900'}
                if resource != 'messages':
                    key = resource.split('/')[1]
                    return {'id': key, 'threadId': key, 'internalDate': str(int(test.mail[key].timestamp() * 1000)), 'labelIds': ['INBOX'],
                            'payload': {'mimeType': 'text/plain', 'headers': [{'name': 'Subject', 'value': key}, {'name': 'From', 'value': 'sam@example.org'}],
                                        'body': {'data': base64.urlsafe_b64encode(b'Can you send it?').decode()}}}
                bounds = dict(part.split(':') for part in params['q'].split())
                found = sorted((k for k, at in test.mail.items() if int(bounds['after']) <= at.timestamp() < int(bounds.get('before', 1e12))),
                               key=test.mail.get, reverse=True)
                start = int(params.get('pageToken') or 0)
                return {'messages': [{'id': k} for k in found[start:start + 2]], **({'nextPageToken': str(start + 2)} if start + 2 < len(found) else {})}
        self.app.HISTORY_SOURCES = {**self.app.HISTORY_SOURCES, 'mail': (Fake, gmail.message_event)}
        patched = mock.patch.object(gmail, 'Gmail', Fake)
        patched.start()
        self.addCleanup(patched.stop)

    def sync(self):
        for _ in range(20):
            if gmail.sync_gmail(self.store, self.app.config, self.account)['mode'] == 'incremental':
                return

    def test_three_weeks_away_all_comes_in_the_last_week_first(self):
        self.last_read(20, history_id='1', after=int(ago(300).timestamp()))
        self.sync()
        self.assertEqual(set(self.rows()), {'m1', 'm6'})  # the live window, as before, holds nothing else up
        self.assertTrue(self.app.history_step())
        self.assertIn('m8', self.rows())  # then newest first
        self.walk()
        self.assertEqual(self.rows(), {k: (0, True) for k in ('m1', 'm6', 'm8', 'm15', 'm19')})  # new to the owner: reviewed
        self.assertEqual(len([r for r, _ in self.reads if r == 'messages/m1']), 1)
        reads = len(self.reads)
        self.sync()
        self.assertFalse(self.app.history_step())  # once
        self.assertEqual(len(self.reads) - reads, 1)

    def test_months_away_stop_at_ninety_days_and_what_is_over_a_month_old_is_history(self):
        self.last_read(200, history_id='1', after=int(ago(300).timestamp()))
        self.sync()
        self.walk()
        self.assertEqual({k: v for k, v in self.rows().items() if v[0]}, {'m40': (1, False), 'm88': (1, False)})
        self.assertNotIn('m95', self.rows())

    def test_an_expired_cursor_without_an_outage_reads_the_week_again_and_nothing_more(self):
        self.last_read(1, history_id='1', after=int(ago(300).timestamp()))
        self.sync()
        self.assertEqual(self.walk(), 0)
        self.assertEqual(set(self.rows()), {'m1', 'm6'})

    def test_it_waits_for_live_reads_reviews_and_a_rate_limit_and_goes_on_from_its_page(self):
        self.last_read(20, history_id='1', after=int(ago(300).timestamp()))
        self.sync()
        self.app.collector_resting = set()  # its sync reads now
        self.assertFalse(self.app.history_step())
        self.app.collector_resting = {'work'}
        with mock.patch.object(app_history.check_now, 'reviewing', return_value=True):
            self.assertFalse(self.app.history_step())
        self.assertTrue(self.app.history_step())
        fake = self.app.HISTORY_SOURCES['mail'][0]
        with mock.patch.object(fake, 'get', side_effect=sources.SourceError('gmail', 429)):
            self.assertFalse(self.app.history_step())
        self.assertEqual(self.app.history_hold(), 'rate_limit')
        self.app.history_rested = 0.0
        self.assertFalse(self.app.history_step())  # and an hour's rest for this one
        with mock.patch.object(app_history, 'ERROR_WAIT_DAYS', -1):
            self.assertTrue(self.app.history_step())
        self.assertEqual(self.reads[-2][1].get('pageToken'), '2')


class SlackGap(Base):
    account = {'id': 'slack', 'service': 'slack', 'transport': 'broker', 'team_id': 'T0ACME0001', 'user_id': 'U0OWNER01',
               'email': 'owner@example.com', 'slack_host': 'acme-example.slack.com', 'boundary': 'work:Example'}

    def test_each_conversation_from_its_own_last_read_in_the_slow_lane(self):
        said = {'C0BUSY0001': [2, 8, 11, 13], 'C0QUIET001': [9, 12.5, 14]}
        reads = []

        class Fake:
            account = self.account

            def profile(self): pass
            def limited_wait(self): return 0
            def limited_gap(self): return 65

            def get(self, method, params):
                if method != 'conversations.history':
                    return {}
                reads.append(params)
                return {'messages': [{'ts': f'{ago(d).timestamp():.6f}', 'user': 'U0SAM00001', 'text': f'{d} days ago'} for d in said[params['channel']]
                                     if float(params['oldest']) <= ago(d).timestamp() <= float(params['latest'])]}
        channels = [{'id': key, 'name': key.lower(), 'type': 'channel', 'threads': [], 'last_scan': f'{ago(days).timestamp():.6f}', 'last_activity': 1.0}
                    for key, days in (('C0BUSY0001', 12), ('C0QUIET001', 13))]
        self.last_read(12, phase='scan', index=0, after=f'{ago(300).timestamp():.6f}', channels=channels, next_discovery=NOW.timestamp() + 9e5, titles_named=True)
        self.app.slack_sources, self.app.collector_rest_until = {'slack': Fake()}, {'slack': app_history.time.monotonic() + 9000}
        for _ in range(4):
            app_sync.sync_slack(self.store, self.app.config, self.account, Fake())
        kept = lambda: sorted(float(self.body(i).split()[0]) for i in self.rows())
        self.assertEqual(kept(), [2])
        live = len(reads)
        with mock.patch.object(app_history, 'SLACK_GAP_SECONDS', 0):
            self.walk()
        self.assertEqual(kept(), [2, 8, 9, 11, 12.5])  # each back to where it was read, not further
        self.assertEqual(len(reads) - live, 2)
        self.assertEqual(set(self.rows().values()), {(0, True)})

    def body(self, source_id):
        with self.store.connect() as db:
            return db.execute('SELECT body FROM events WHERE source_id=?', (source_id,)).fetchone()[0]


class WhatsAppGap(Base):
    account = {'id': 'wa', 'service': 'whatsapp', 'store': '/nowhere', 'identity_sha256': 'x', 'boundary': 'personal:whatsapp'}

    def setUp(self):
        super().setUp()
        self.messages, self.changes, test = [], [], self

        class Fake:
            def __init__(self, *args): pass
            def profile(self): return {}

            def read(self, command):
                option = lambda name: command[command.index(name) + 1]
                if command[:2] == ['messages', 'changes']:
                    return {'changes': test.changes if '--since' in command else [], 'next_checkpoint': 'c'}
                if command[0] == 'calls':
                    return {'calls': None}
                return {'messages': [m for m in test.messages if option('--after') <= m['Timestamp'] < option('--before')]}
        self.fake = Fake
        self.app.HISTORY_SOURCES = {**self.app.HISTORY_SOURCES, 'whatsapp': (Fake, whatsapp.whatsapp_event)}

    def say(self, *days):
        rows = [{'ChatJID': '3200000000@s.whatsapp.net', 'MsgID': f'M{d}', 'Timestamp': ago(d).isoformat(), 'FromMe': False,
                 'SenderJID': '3200000000@s.whatsapp.net', 'Text': f'{d} days ago', 'ChatName': 'Sample chat'} for d in days]
        self.messages += rows
        return [{'chat_jid': r['ChatJID'], 'msg_id': r['MsgID'], 'message_time': r['Timestamp']} for r in rows]

    def sync(self):
        whatsapp.sync_whatsapp(self.store, self.app.config, self.account, self.fake())

    def said(self):
        with self.store.connect() as db:
            return sorted(float(r[0].split()[0]) for r in db.execute('SELECT body FROM events'))

    def test_the_phones_backlog_after_weeks_off_also_when_it_arrives_later(self):
        self.last_read(20, changes='c')
        self.say(2, 9)
        self.sync()
        self.assertEqual(self.said(), [2])
        self.walk()
        self.assertEqual(self.said(), [2, 9])
        self.changes = self.say(12, 18, 30)  # the phone hands over the rest only now; 30 days: before it stopped
        self.sync()
        self.changes = []
        self.walk()
        self.assertEqual(self.said(), [2, 9, 12, 18])
        self.sync()
        self.assertEqual(self.walk(), 0)

    def test_older_messages_arriving_without_an_outage_stay_out(self):
        self.last_read(0.01, changes='c')
        self.changes = self.say(12)  # a history sync on the phone, say
        self.sync()
        self.assertEqual((self.walk(), self.said()), (0, []))

    def test_no_day_is_missing_between_the_first_import_and_history(self):
        self.app.config['history_days'] = 30
        hours = [n / 8 for n in range(1, 160)]  # a message every three hours for 20 days
        self.say(*hours)
        with self.store.connect() as db:
            db.execute("UPDATE milestones SET at=? WHERE name='first_import:wa'", (NOW.isoformat(),))
        self.sync()
        self.walk()
        self.assertEqual(self.said(), hours)

    def test_a_machine_from_before_gets_its_missing_day_once(self):
        self.app.config['history_days'] = 30
        hours = [40 + n / 8 for n in range(1, 160)]
        self.say(*hours)
        first, began = ago(40), ago(40) + dt.timedelta(hours=2)  # the first import, and history two hours after it
        missing = [h for h in hours if first - 7 * DAY > ago(h) >= began - 8 * DAY]
        self.assertTrue(missing)
        with self.store.connect() as db:
            db.execute("UPDATE milestones SET at=? WHERE name='first_import:wa'", (first.isoformat(),))
            state = {'upper': (began - 8 * DAY).isoformat(), 'target': (began - 30 * DAY).isoformat(), 'cursor': (began - 30 * DAY).isoformat()}
            history.save(db, 'wa', state, began.isoformat(), 5, ago(60).isoformat(), True, 30)
        self.last_read(0)
        self.walk()
        self.assertTrue(set(missing) <= set(self.said()))
        self.assertLess(len(self.said()), 20)  # that day, not the walk again
        self.assertEqual(set(self.rows().values()), {(1, False)})  # history: never a to-do
        with self.store.connect() as db:
            found = history.get(db, 'wa')
        self.assertEqual((found['kept'], found['state']['upper'], bool(found['done_at'])), (5, state['upper'], True))  # its own walk as it was
        self.app.missing_days_noted = False  # a restart
        self.assertEqual(self.walk(), 0)


class MirrorGap(Base):
    account = {'id': 'tg', 'service': 'telegram', 'transport': 'telegram_mirror', 'boundary': 'personal:telegram'}

    def test_telegram_weeks_off_and_the_backlog_the_mirror_takes_later(self):
        folder = str(self.folder / 'tg')
        db, seal = test_live_arrival.mirror(folder)
        self.addCleanup(db.close)
        self.account = self.app.config['accounts'][0] = {**self.account, 'store': folder, 'identity_sha256': telegram_store.identity(4242)}
        self.last_read(20)
        for mid, days in ((1, 25), (2, 15), (3, 3)):
            test_live_arrival.arrive(db, seal, mid, ago(days).isoformat())
        sync = lambda: telegram.sync_telegram(self.store, self.app.config, self.account)
        sync()
        self.assertEqual(len(self.rows()), 1)
        self.walk()
        self.assertEqual(len(self.rows()), 2)
        test_live_arrival.arrive(db, seal, 4, ago(10).isoformat())
        test_live_arrival.arrive(db, seal, 5)  # and a new one
        sync()
        self.walk()
        self.assertEqual(len(self.rows()), 4)
        self.assertEqual(set(self.rows().values()), {(0, True)})
        sync()
        self.assertEqual(self.walk(), 0)

    def test_signal_reads_a_stretch_of_its_store_and_says_what_arrived(self):
        folder = self.folder / 'signal'
        seal = signal_store.sealer(folder)
        db = signal_store.connect(folder)
        self.addCleanup(db.close)

        def arrive(n, days):
            db.execute('INSERT INTO signal_messages(chat_id,author,sent_at,from_me,sender_name,text,occurred_at) VALUES(?,?,?,0,?,?,?)',
                       ('0' * 8 + '-0000-0000-0000-' + '0' * 12, 'a', n, seal.seal('Sam'), seal.seal(f'Line {n}'), ago(days).isoformat()))
            db.commit()
        arrive(1, 15)
        arrive(2, 3)
        source = signal_chats.Signal({}, {'id': 'sig', 'store': str(folder)})
        row, none = source.arrived(None)
        self.assertIsNone(none)
        arrive(3, 10)
        self.assertEqual(source.arrived(row)[1], ago(10).isoformat())
        self.assertEqual([m['text'] for m in source.messages(ago(20).isoformat(), ago(7).isoformat())], ['Line 1', 'Line 3'])
        self.assertEqual([m['text'] for m in source.messages(ago(7).isoformat())], ['Line 2'])


if __name__ == '__main__':
    unittest.main()
