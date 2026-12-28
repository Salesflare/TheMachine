"""Android notifications from The Machine's own app (machine/sources/phone_app.py): a phone's token is kept hashed and
ends on Remove; an upload needs it, stays within its limits, is sealed like the Gateway plugin's and comes in once;
one-time codes, the app's own and ongoing notifications never come in; the sync makes them events, and the OpenClaw
sync leaves them alone."""
import datetime as dt
import io
import json
from pathlib import Path
import tempfile
import threading
import time
import types
import unittest
from unittest import mock

from machine import names
from machine.app.phone_notifications import PhoneNotificationsApp
from machine.app.status import StatusApp
import machine.main as machine_main
from machine.owner_error import OwnerError
from machine.sources import connectors, phone_app
from machine.sources.android import sync_android_feed
from machine.web.handler import make_handler
from pinned import pinned

NOW = '2026-11-30T12:00:00+00:00'
AT_MS = 1_796_040_000_000  # 2026-11-30T11:20:00Z
ACCOUNT = {'id': 'phone', 'service': 'android', 'transport': phone_app.TRANSPORT, 'boundary': 'personal:phone'}
CONFIG = {'accounts': [ACCOUNT]}
APP = 'Mozilla/5.0 (Linux; Android 16; {}; wv) AppleWebKit/537.36 (KHTML, like Gecko) Version/4.0 Chrome/143.0.0.0 Mobile Safari/537.36 TheMachineApp/1'


def note(key='k1', title='Sam Lee', text='Lunch at noon?', package='com.example.chat', at=AT_MS, **extra):
    return {'key': key, 'package': package, 'posted_at_ms': at, 'change': 'posted', 'title': title, 'text': text, **extra}


def batch(*items):
    return json.dumps({'notifications': list(items)}).encode()


class PhoneApp(unittest.TestCase):
    def setUp(self):
        temp = tempfile.TemporaryDirectory()
        self.addCleanup(temp.cleanup)
        self.folder = Path(temp.name)
        self.store = machine_main.Store(self.folder / 'events.sqlite3', protect=True)
        self.limits = phone_app.Limits()
        self.device, self.token = phone_app.register(self.store, 'Moto G')

    def accept(self, body, token=None, config=CONFIG):
        return phone_app.accept(self.store, config, self.token if token is None else token, body, self.limits)

    def refused(self, body, token=None, config=CONFIG):
        with self.assertRaises(phone_app.Refused) as caught:
            self.accept(body, token, config)
        return caught.exception.status, caught.exception.reason

    def inbox(self):
        with self.store.connect() as db:
            return [json.loads(r['payload']) for r in db.execute('SELECT payload FROM android_inbox ORDER BY rowid')]

    def test_only_the_tokens_hash_is_kept_and_remove_ends_it(self):
        self.assertRegex(self.token, phone_app.TOKEN)
        with self.store.connect() as db:
            row = dict(db.execute('SELECT * FROM phone_devices WHERE id=?', (self.device,)).fetchone())
            self.assertEqual(row['token_hash'], phone_app.token_hash(self.token))
            self.assertNotIn(self.token, json.dumps(row))
            self.assertEqual(phone_app.device_for(db, self.token)['id'], self.device)
            self.assertIsNone(phone_app.device_for(db, self.token[:-1] + ('A' if self.token[-1] != 'A' else 'B')))
        self.assertEqual(self.store.phone_revoke(self.device), 1)
        with self.store.connect() as db:
            self.assertIsNone(phone_app.device_for(db, self.token))
            self.assertEqual(db.execute('SELECT ended_why FROM phone_devices WHERE id=?', (self.device,)).fetchone()[0], 'removed')
        self.assertEqual(self.refused(batch(note())), (401, 'unknown_phone'))

    def test_a_batch_let_in_before_a_disconnect_keeps_nothing_after_it(self):
        # Its token was checked before Disconnect ended it, and its batch went into the inbox Disconnect had just
        # cleared: connecting the phone again brought those notifications in
        device = phone_app.admit(self.store, CONFIG, self.token, self.limits)
        self.store.phone_revoke(None, why='disconnected')
        with self.assertRaises(phone_app.Refused) as caught:
            phone_app.accept(self.store, CONFIG, self.token, batch(note()), self.limits, device=device)
        self.assertEqual((caught.exception.status, caught.exception.reason), (401, 'unknown_phone'))
        self.assertEqual(self.inbox(), [])
        with self.store.connect() as db:
            self.assertEqual(db.execute('SELECT received FROM phone_devices WHERE id=?', (self.device,)).fetchone()[0], 0)

    def test_a_phone_set_up_again_replaces_its_old_token_and_the_oldest_ends_beyond_the_cap(self):
        self.accept(batch(note()))  # sent before it was set up again: the same phone's, so it still comes in
        again, token = phone_app.register(self.store, 'Moto G', replaces=self.device)
        self.assertEqual([r['device'] for r in self.inbox()], [self.device])
        for n in range(phone_app.PHONES_MAX):
            phone_app.register(self.store, f'Phone {n}')
        with self.store.connect() as db:
            self.assertIsNone(phone_app.device_for(db, self.token))
            self.assertEqual(db.execute('SELECT id FROM phone_devices WHERE ended_why=?', ('replaced',)).fetchone()[0], self.device)
            self.assertIsNone(phone_app.device_for(db, token))  # the oldest of 11
            self.assertEqual(len(phone_app.phones(db)), phone_app.PHONES_MAX)

    def test_two_phones_with_the_same_notification_key_stay_two_notifications(self):
        """Android's keys ('0|com.example.chat|1|null|10123') repeat across phones: the key is hashed with the phone."""
        other, token = phone_app.register(self.store, 'Pixel')
        with pinned('2026-11-30T11:20:00+00:00'):
            self.accept(batch(note(text='On the Moto')))
            phone_app.accept(self.store, CONFIG, token, batch(note(text='On the Pixel')), self.limits)
        self.assertEqual(len({r['notification_key_hash'] for r in self.inbox()}), 2)
        with pinned(NOW):
            phone_app.sync_android_app(self.store, CONFIG, ACCOUNT)
        self.assertEqual(sorted(e['body'] for e in self.store.events([ACCOUNT['id']])), ['Sam Lee - On the Moto', 'Sam Lee - On the Pixel'])

    def test_messages_in_a_row_in_one_chat_all_come_in(self):
        """A chat app's notification says only its newest message: the ones before it stay until it is cleared."""
        said = lambda text, at, **more: note(title='Sam Lee', text=text, at=AT_MS + at, category='msg', subtext='sam@example.com', **more)
        bodies = lambda: [e['body'] for e in self.store.events([ACCOUNT['id']])]

        def sync(*items, at):
            with pinned(at):
                self.accept(batch(*items))
            with pinned((dt.datetime.fromisoformat(at) + dt.timedelta(minutes=2)).isoformat()):
                phone_app.sync_android_app(self.store, CONFIG, ACCOUNT)
        sync(said('Can you pick up Lee at five?', 0), said('Thanks!', 9000), at='2026-11-30T11:20:00+00:00')
        self.assertEqual(bodies(), ['Sam Lee - Can you pick up Lee at five?\nSam Lee - Thanks!\nsam@example.com'])
        sync(said('Thanks!', 20000), said('The side door', 30000), at='2026-11-30T11:30:00+00:00')  # shown again, then one more
        self.assertEqual(bodies(), ['Sam Lee - Can you pick up Lee at five?\nSam Lee - Thanks!\nSam Lee - The side door\nsam@example.com'])
        sync({**said('', 40000), 'change': 'removed'}, said('On my way', 50000), at='2026-11-30T11:40:00+00:00')  # read, then a new one
        self.assertEqual(sorted(bodies())[0], 'Sam Lee - Can you pick up Lee at five?\nSam Lee - Thanks!\nSam Lee - The side door\nsam@example.com')
        self.assertEqual(sorted(bodies())[1], 'Sam Lee - On my way\nsam@example.com')

    def test_an_upload_without_a_valid_token_or_with_android_off_is_refused(self):
        self.assertEqual(self.refused(batch(note()), token=''), (401, 'unknown_phone'))
        self.assertEqual(self.refused(batch(note()), token='tmph1_' + 'x' * 43), (401, 'unknown_phone'))
        self.assertEqual(self.refused(batch(note()), config={'accounts': []}), (410, 'turned_off'))
        self.assertEqual(self.inbox(), [])

    def test_malformed_too_big_and_too_many_are_refused_whole(self):
        for body in (b'not json', b'{}', json.dumps({'notifications': 'x'}).encode(), batch(note(key='')), batch(note(package='x y')),
                     batch(note(at='soon')), batch(note(change='edited')), batch({**note(), 'posted_at_ms': True})):
            with self.subTest(body=body[:40]):
                self.assertEqual(self.refused(body), (400, 'invalid_batch'))
        self.assertEqual(self.refused(batch(*[note(key=f'k{i}') for i in range(phone_app.BATCH_MAX + 1)])), (400, 'invalid_batch'))
        self.assertEqual(self.refused(b' ' * (phone_app.BATCH_BYTES + 1)), (413, 'too_big'))
        self.assertEqual(self.inbox(), [])

    def test_a_notification_is_sealed_like_the_gateways_and_comes_in_once(self):
        with pinned(NOW):
            self.assertEqual(self.accept(batch(note(), note(key='k2', title='Billing', text='Invoice paid'))), {'accepted': 2, 'duplicates': 0})
            self.assertEqual(self.accept(batch(note())), {'accepted': 0, 'duplicates': 1})  # a retried batch
        rows = self.inbox()
        self.assertEqual(len(rows), 2)
        first = rows[0]
        self.assertTrue(first['text'].startswith('mci1:'))
        plain = json.dumps([{k: v for k, v in row.items() if k != 'text'} for row in rows])  # sealed text is random base64
        self.assertNotIn('Lunch', plain)
        self.assertNotIn('k1', plain)  # the key only as its hash
        self.assertEqual(self.store.sealer.open_inbox(first['text']), 'Sam Lee - Lunch at noon?')
        self.assertEqual((first['device'], first['package_name'], first['change']), (self.device, 'com.example.chat', 'posted'))
        with self.store.connect() as db:
            phone = db.execute('SELECT last_seen,received FROM phone_devices WHERE id=?', (self.device,)).fetchone()
        self.assertEqual((phone['last_seen'], phone['received']), (NOW, 2))
        self.assertEqual(self.accept(batch()), {'accepted': 0, 'duplicates': 0})  # still there

    def test_a_messenger_notification_is_only_the_plain_one_whatever_an_older_app_sends(self):
        """App 35 could send a chat's whole message list and take a reply to it: neither is taken or offered any more."""
        chat = {'id': 't_1', 'name': 'Sam Lee', 'group': False, 'can_reply': True,
                'messages': [{'text': 'Said earlier', 'at_ms': AT_MS - 1000, 'sender': '', 'mine': True}]}
        for flag in ({}, {'phone_chats': True}):
            body = {'notifications': [note(f'k{len(flag)}', package='com.facebook.orca', chat=chat)], 'replies': 'on'}
            answer = self.accept(json.dumps(body).encode(), config={**CONFIG, **flag})
            self.assertEqual(answer, {'accepted': 1, 'duplicates': 0})
        self.assertEqual([('chat' in row, self.store.sealer.open_inbox(row['text'])) for row in self.inbox()], [(False, 'Sam Lee - Lunch at noon?')] * 2)

    def test_one_time_codes_the_apps_own_and_ongoing_notifications_stay_out(self):
        self.accept(batch(note(key='otp', title='Bank', text='Your verification code is 482913'),
                          note(key='own', package='computer.themachine.app'), note(key='claw', package='ai.openclaw.app'),
                          note(key='music', ongoing=True, text='Now playing')))
        rows = self.inbox()
        self.assertEqual(len(rows), 1)
        self.assertTrue(rows[0]['security_code_omitted'])
        self.assertEqual(self.store.sealer.open_inbox(rows[0]['text']), '[One-time security code omitted]')
        self.assertNotIn('482913', json.dumps(rows))

    def test_rate_and_inbox_limits_answer_with_when_to_try_again(self):
        clock = iter(range(10_000)).__next__
        for _ in range(phone_app.REQUESTS_PER_MINUTE):
            self.limits.take('ph_a', 1, clock=lambda: 0)
        with self.assertRaises(phone_app.Refused) as caught:
            self.limits.take('ph_a', 1, clock=lambda: 30)
        self.assertEqual((caught.exception.status, caught.exception.retry_after), (429, 60))
        self.limits.take('ph_a', 1, clock=lambda: 61)  # a minute on
        with self.assertRaises(phone_app.Refused) as caught:
            for _ in range(phone_app.PER_HOUR):
                self.limits.take('ph_b', phone_app.BATCH_MAX, clock=lambda: clock() * 3)
        self.assertEqual((caught.exception.status, caught.exception.reason), (429, 'too_many_notifications'))
        with self.store.connect() as db:
            db.executemany('INSERT INTO android_inbox VALUES(?,?,?)', [(f'x{i}', '{}', NOW) for i in range(phone_app.INBOX_MAX)])
        self.assertEqual(self.refused(batch(note())), (503, 'inbox_full'))

    def test_the_sync_makes_events_and_the_openclaw_sync_leaves_the_apps_rows(self):
        gateway = {'id': 'gw', 'at_ms': AT_MS, 'change': 'posted', 'package_name': 'com.example.mail',
                   'notification_key_hash': 'f' * 64, 'text': self.store.sealer.seal_inbox('Gateway - Hello')}
        with pinned('2026-11-30T11:20:00+00:00'):
            self.accept(batch(note()))
            with self.store.connect() as db:
                db.execute('INSERT INTO android_inbox VALUES(?,?,?)', ('gw', json.dumps(gateway), '2026-11-30T11:20:00+00:00'))
        with pinned(NOW):
            with self.store.connect() as db:  # the Gateway's feed answers
                db.execute('INSERT OR REPLACE INTO android_feed_health VALUES(1,?,NULL,NULL)', (NOW,))
            sync_android_feed(self.store, {}, {'id': 'claw', 'service': 'android', 'transport': 'openclaw-feed'})
            self.assertEqual([e['body'] for e in self.store.events(['claw'])], ['Gateway - Hello'])
            self.assertEqual(len(self.inbox()), 1)  # the app's row waits for its own sync
            result = phone_app.sync_android_app(self.store, CONFIG, ACCOUNT)
        self.assertEqual(result['events'], 1)
        event = self.store.events([ACCOUNT['id']])[0]
        self.assertEqual((event['body'], event['metadata']['transport']), ('Sam Lee - Lunch at noon?', 'machine_app'))
        self.assertEqual(self.inbox(), [])
        state = self.store.checkpoint(ACCOUNT['id'])
        self.assertEqual((state['transport'], state['phones'], state.get('reconciliation_error')), ('machine_app', 1, None))
        with pinned('2026-12-02T12:00:00+00:00'):  # two quiet days: the card says the phone is away
            phone_app.sync_android_app(self.store, CONFIG, ACCOUNT)
        self.assertEqual(self.store.checkpoint(ACCOUNT['id'])['reconciliation_error'], 'android_offline')

    def test_a_phone_silent_past_its_check_ins_needs_you_and_access_off_has_only_its_own_line(self):
        def needs(at):
            with pinned(at):
                phone_app.sync_android_app(self.store, CONFIG, ACCOUNT)
            with self.store.connect() as db:
                checkpoint = db.execute('SELECT * FROM checkpoints WHERE account_id=?', (ACCOUNT['id'],)).fetchone()
                return connectors.silent_failure(db, ACCOUNT, checkpoint, at=at)
        with pinned(NOW):
            self.accept(batch())  # a check-in
        self.assertIsNone(needs('2026-11-30T15:30:00+00:00'))  # 3.5 hours: recent enough
        self.assertIsNone(needs('2026-11-30T16:30:00+00:00'))  # no rhythm yet: one night never counts
        self.assertEqual(needs('2026-12-01T12:30:00+00:00'), {'error': 'android_offline', 'silent_since': NOW})
        with pinned('2026-11-30T16:40:00+00:00'):
            self.accept(json.dumps({'notifications': [], 'access': 'off'}).encode())
        self.assertIsNone(needs('2026-11-30T21:00:00+00:00'))  # access off: the card's own line, not both
        with self.store.connect() as db:
            self.assertTrue(phone_app.phones(db)[0]['access_off'])
        with pinned('2026-11-30T21:00:00+00:00'):
            self.accept(batch())
        self.assertIsNone(needs('2026-11-30T21:05:00+00:00'))

    def quiet_card(self):
        """The Android card two days after the phone's last check-in."""
        with pinned(NOW):
            self.accept(batch())
        with pinned('2026-12-02T12:00:00+00:00'):
            phone_app.sync_android_app(self.store, CONFIG, ACCOUNT)
            card = self.card()
        self.addCleanup(phone_app._OPEN.clear)
        phone_app._OPEN.clear()
        self.assertEqual(card['error'], 'android_offline')
        return card

    def test_a_phone_never_shows_its_id_as_its_name(self):
        self.assertEqual(self.quiet_card()['display_name'], 'Android phone')
        self.assertEqual(names.account_name({'id': 'phone-2', 'service': 'android'}, (), 'phone-2'), 'Android phone')

    def test_the_phone_the_app_is_open_on_is_not_called_not_connected(self):
        card, on, other = self.quiet_card(), APP.format('Moto G Build/X1'), APP.format('Pixel 9 Build/X1')
        see = lambda agent, at: phone_app.settle_open([card], agent, lambda: at)[0]
        desktop = 'Mozilla/5.0 (X11; Linux x86_64) AppleWebKit/537.36 Chrome/143.0.0.0 Safari/537.36'
        browser = on.replace(' TheMachineApp/1', '')  # the phone's own browser: not the app
        for agent in ('', desktop, browser, other):
            self.assertEqual(see(agent, 1000)['error'], 'android_offline', agent)
        opened = see(on, 1000)
        self.assertEqual((opened['error'], opened['silent_since'], opened['phone_waiting']), (None, None, True))
        self.assertIsNone(see(desktop, 1000 + phone_app.OPEN_SECONDS - 1)['error'])  # just seen: its check-in is on its way
        self.assertEqual(see(desktop, 1000 + phone_app.OPEN_SECONDS)['error'], 'android_offline')
        self.assertIsNone(see(on, 9000)['error'])  # still open there: never asked to open what is open
        self.assertIsNone(see(APP.format('K'), 90000)['error'])  # a model kept back: the only phone there is

    def test_with_several_phones_the_quiet_one_is_named_and_only_its_own_app_hides_it(self):
        with pinned(NOW):
            _, token = phone_app.register(self.store, 'Pixel 9')
            self.accept(batch(), token=token)
        card = self.quiet_card()
        see = lambda agent: phone_app.settle_open([card], agent, lambda: 1000)[0]
        self.assertEqual(see(APP.format('Moto G Build/X1'))['silent_phone'], 'Pixel 9')
        self.assertIsNone(see(APP.format('Pixel 9 Build/X1'))['error'])

    def test_the_status_knows_which_phone_asks(self):
        card, seen = self.quiet_card(), []
        app = types.SimpleNamespace(status_kept=lambda done: {}, status_fresh=lambda built, agent: seen.append(agent) or {})
        StatusApp.status_action(app, 'status', {'full': True, 'agent': APP.format('Moto G')})
        self.assertEqual(phone_app.settle_open([card], seen[0], lambda: 1000)[0]['error'], None)

    def test_a_notification_posted_then_removed_stays_one_version(self):
        with pinned('2026-11-30T11:20:00+00:00'):
            self.accept(batch(note()))
        with pinned(NOW):
            phone_app.sync_android_app(self.store, CONFIG, ACCOUNT)
            self.accept(batch(note(change='removed', at=AT_MS + 60_000)))
        with pinned('2026-11-30T12:30:00+00:00'):
            phone_app.sync_android_app(self.store, CONFIG, ACCOUNT)
        [event] = self.store.events([ACCOUNT['id']])
        self.assertEqual((event['version'], event['body']), (1, 'Sam Lee - Lunch at noon?'))
        self.assertFalse(event['metadata']['is_active'])  # its bookkeeping moved, its content did not

    def test_a_time_ahead_is_clamped_and_a_retry_is_still_one_row(self):
        ahead = int(phone_app.time.time() * 1000) + 30 * 86_400_000
        self.assertEqual(self.accept(batch(note(at=ahead)))['accepted'], 1)
        self.assertEqual(self.accept(batch(note(at=ahead)))['duplicates'], 1)
        [row] = self.inbox()
        self.assertLessEqual(row['at_ms'], int(phone_app.time.time() * 1000) + phone_app.AHEAD_MS)
        entry = phone_app.envelope(self.device, note(at=AT_MS), clock=lambda: AT_MS / 1000)
        self.assertEqual(entry['at_ms'], AT_MS)  # on time: as sent

    def test_remove_and_disconnect_drop_what_the_phone_sent_that_was_not_read(self):
        other, token = phone_app.register(self.store, 'Pixel')
        self.accept(batch(note()))
        phone_app.accept(self.store, CONFIG, token, batch(note(key='k2')), self.limits)
        gateway = {'id': 'gw', 'at_ms': AT_MS, 'change': 'posted', 'package_name': 'x', 'notification_key_hash': 'f' * 64}
        with self.store.connect() as db:
            db.execute('INSERT INTO android_inbox VALUES(?,?,?)', ('gw', json.dumps(gateway), NOW))
        self.store.phone_revoke(self.device)
        self.assertEqual([r.get('device') for r in self.inbox()], [other, None])  # the other phone's and the Gateway's stay
        self.store.phone_revoke(None)  # Disconnect: every phone
        self.assertEqual([r['id'] for r in self.inbox()], ['gw'])

    def test_access_off_is_kept_until_an_upload_and_is_not_a_sign_of_life(self):
        with pinned(NOW):
            self.accept(batch(note()))
        with pinned('2026-11-30T13:00:00+00:00'):
            self.assertEqual(self.accept(json.dumps({'notifications': [], 'access': 'off'}).encode()), {'accepted': 0, 'duplicates': 0})
        with self.store.connect() as db:
            [phone] = phone_app.phones(db)
            self.assertEqual((phone['access_off'], phone['last_seen']), (True, NOW))
        self.assertEqual(self.refused(json.dumps({'notifications': [], 'access': 'maybe'}).encode()), (400, 'invalid_batch'))
        self.assertEqual(self.refused(json.dumps({'notifications': [], 'access': 'none'}).encode()), (400, 'invalid_batch'))
        with pinned('2026-11-30T14:00:00+00:00'):
            self.accept(batch())
        with self.store.connect() as db:
            [phone] = phone_app.phones(db)
            self.assertEqual((phone['access_off'], phone['last_seen']), (False, '2026-11-30T14:00:00+00:00'))

    def test_a_calls_only_phone_is_heard_from_and_off_but_asked_only_once_its_notifications_were_on_and_went_off(self):
        needs = lambda db: phone_app.access_off_items([{'transport': 'app-feed', 'phones': phone_app.phones(db)}])
        with pinned(NOW):  # its calls' batch: no yes to its notifications on the phone
            self.accept(json.dumps({'notifications': [], 'calls': [], 'access': 'off', 'notes': 'declined'}).encode())
        with self.store.connect() as db:
            [phone] = phone_app.phones(db)
            self.assertEqual((phone['access_off'], phone['declined'], phone['last_seen']), (True, True, NOW))
            self.assertEqual(needs(db), [])
        with pinned('2026-11-30T14:00:00+00:00'):  # notifications said yes to: on
            self.accept(batch())
        with pinned('2026-11-30T15:00:00+00:00'):  # then Android's access turned off: now Needs you asks
            self.accept(json.dumps({'notifications': [], 'access': 'off'}).encode())
        with self.store.connect() as db:
            [phone] = phone_app.phones(db)
            self.assertEqual((phone['access_off'], phone['declined']), (True, False))
            self.assertEqual([i['id'] for i in needs(db)], ['phone-access-' + phone['id']])

    def test_a_calls_only_phone_gone_quiet_needs_you_like_any_phone(self):
        """Its declined notifications are no access-off line of their own, so its silence is what Needs you says."""
        declined = json.dumps({'notifications': [], 'calls': [], 'access': 'off', 'notes': 'declined'}).encode()

        def needs(at):
            with pinned(at):
                phone_app.sync_android_app(self.store, CONFIG, ACCOUNT)
            with self.store.connect() as db:
                checkpoint = db.execute('SELECT * FROM checkpoints WHERE account_id=?', (ACCOUNT['id'],)).fetchone()
                return connectors.silent_failure(db, ACCOUNT, checkpoint, at=at)
        with pinned(NOW):
            self.accept(declined)
        self.assertIsNone(needs('2026-11-30T15:30:00+00:00'))
        self.assertEqual(needs('2026-12-01T12:30:00+00:00'), {'error': 'android_offline', 'silent_since': NOW})
        with pinned('2026-12-02T12:00:00+00:00'):
            phone_app.sync_android_app(self.store, CONFIG, ACCOUNT)
        self.assertEqual(self.store.checkpoint(ACCOUNT['id'])['reconciliation_error'], 'android_offline')

    def test_declined_with_access_on_is_on_not_declined(self):
        """"declined" only means something with access off: a phone whose notifications are on is heard and on."""
        with pinned(NOW):
            self.accept(json.dumps({'notifications': [], 'calls': [], 'access': 'on', 'notes': 'declined'}).encode())
        with self.store.connect() as db:
            [phone] = phone_app.phones(db)
            self.assertEqual((phone['access_off'], phone['declined'], phone['last_seen']), (False, False, NOW))
            self.assertEqual(phone_app.access_off_items([{'transport': 'app-feed', 'phones': phone_app.phones(db)}]), [])

    def test_an_older_machines_phone_table_gets_the_declined_column(self):
        """A Machine from before calls-only phones: its phone rows stay, as not declined, and a declined batch is kept."""
        import sqlite3
        path = self.folder / 'old.sqlite3'
        with sqlite3.connect(path) as db:
            db.execute('CREATE TABLE phone_devices(id TEXT PRIMARY KEY,token_hash TEXT NOT NULL,label TEXT NOT NULL,'
                       'created_at TEXT NOT NULL,last_seen TEXT,received INTEGER NOT NULL DEFAULT 0,ended_at TEXT,'
                       'ended_why TEXT,access_off_at TEXT)')
            db.execute("INSERT INTO phone_devices(id,token_hash,label,created_at,access_off_at) VALUES('old','h','Pixel',?,?)", (NOW, NOW))
        db.close()
        store = machine_main.Store(path, protect=True)
        with store.connect() as db:
            columns = {r['name']: r for r in db.execute('PRAGMA table_info(phone_devices)')}
            self.assertEqual((columns['notes_declined']['notnull'], columns['notes_declined']['dflt_value']), (1, '0'))
            [phone] = phone_app.phones(db)
            self.assertEqual((phone['id'], phone['access_off'], phone['declined']), ('old', True, False))
        machine_main.Store(path, protect=True)  # opened again: the column is there once
        _, token = phone_app.register(store, 'Pixel 2')
        with pinned(NOW):
            phone_app.accept(store, CONFIG, token, json.dumps({'notifications': [], 'access': 'off', 'notes': 'declined'}).encode(), phone_app.Limits())
        with store.connect() as db:
            self.assertEqual(sorted((p['label'], p['declined']) for p in phone_app.phones(db)), [('Pixel', False), ('Pixel 2', True)])

    def test_the_account_line_is_tidied_capped_and_sealed(self):
        with pinned(NOW):
            self.accept(batch(note(subtext='  sam@example.com \n\t work '), note(key='k2', subtext='x' * 500), note(key='k3'),
                              note(key='k4', subtext='Your verification code is 482913')))
        rows = self.inbox()
        self.assertNotIn('sam@example.com', json.dumps(rows))
        opened = [self.store.sealer.open_inbox(r['sub_text']) if 'sub_text' in r else None for r in rows]
        self.assertEqual(opened, ['sam@example.com work', 'x' * phone_app.SUB_TEXT_MAX, None, None])
        self.assertTrue(rows[0]['sub_text'].startswith('mci1:'))
        self.assertEqual(self.refused(batch(note(subtext=7))), (400, 'invalid_batch'))
        with pinned('2026-11-30T12:30:00+00:00'):
            phone_app.sync_android_app(self.store, CONFIG, ACCOUNT)
        bodies = {e['body'] for e in self.store.events([ACCOUNT['id']])}
        self.assertIn('Sam Lee - Lunch at noon?\nsam@example.com work', bodies)  # the account line ends the body
        self.assertIn('Sam Lee - Lunch at noon?', bodies)  # none: the text alone


    def test_a_phone_off_overnight_as_every_night_is_no_failure_and_one_quiet_past_its_rhythm_is(self):
        """Two days of notifications from 08:00 to 22:00 (a 10-hour quiet each night), then the last check-in at 23:00."""
        days = [f'2026-11-2{d}T{h:02d}:00:00+00:00' for d in (7, 8) for h in range(8, 23)]
        for n, at in enumerate(days):
            self.limits = phone_app.Limits()  # each its own hour; the limiter's clock doesn't follow the pinned one
            with pinned(at):
                self.accept(batch(note(key=f'k{n}', at=int(phone_app.dt.datetime.fromisoformat(at).timestamp() * 1000))))
                phone_app.sync_android_app(self.store, CONFIG, ACCOUNT)
        with pinned('2026-11-28T23:00:00+00:00'):
            self.accept(batch())

        def needs(at):
            with pinned(at):
                phone_app.sync_android_app(self.store, CONFIG, ACCOUNT)
            with self.store.connect() as db:
                checkpoint = db.execute('SELECT * FROM checkpoints WHERE account_id=?', (ACCOUNT['id'],)).fetchone()
                return connectors.silent_failure(db, ACCOUNT, checkpoint, at=at)
        self.assertIsNone(needs('2026-11-29T07:30:00+00:00'))  # 8.5 hours in airplane mode: a usual night
        self.assertEqual(needs('2026-11-29T10:00:00+00:00'), {'error': 'android_offline', 'silent_since': '2026-11-28T23:00:00+00:00'})

    def test_the_calls_tile_calls_a_phone_away_only_when_needs_you_does(self):
        """A phone in deep Doze every night (a 6-hour gap each day for a week) that sends its calls: 5 hours quiet is a
        usual night, Connected on the calls tile with Needs you calm; past its rhythm both say it is away (one test,
        connectors.phone_out_of_rhythm), never the tile alone at a flat 4 hours."""
        days = [f'2026-11-{d}T{h:02d}:00:00+00:00' for d in range(21, 29) for h in (0, 6, 12, 18)]
        for n, at in enumerate(days):
            self.limits = phone_app.Limits()
            with pinned(at):
                self.accept(json.dumps({'notifications': [note(key=f'k{n}', at=int(phone_app.dt.datetime.fromisoformat(at).timestamp() * 1000))],
                                        'call_log': 'on'}).encode())
                phone_app.sync_android_app(self.store, CONFIG, ACCOUNT)

        def both(at):
            with pinned(at):
                phone_app.sync_android_app(self.store, CONFIG, ACCOUNT)
                with self.store.connect() as db:
                    checkpoint = db.execute('SELECT * FROM checkpoints WHERE account_id=?', (ACCOUNT['id'],)).fetchone()
                    [phone] = phone_app.phones(db, ACCOUNT['id'])
                    return phone['calls'], connectors.silent_failure(db, ACCOUNT, checkpoint, at=at) is not None
        self.assertEqual(both('2026-11-28T23:00:00+00:00'), (True, False))  # 5 hours: a usual night
        self.assertEqual(both('2026-11-29T01:00:00+00:00'), (False, True))  # 7 hours: past its rhythm

    def card(self):
        self.store.config = CONFIG
        return next(c for c in self.store.snapshot([ACCOUNT])['connectors'] if c['id'] == ACCOUNT['id'])

    def test_the_card_waits_for_the_phone_until_its_first_upload_and_needs_you_stays_quiet(self):
        """The owner's card read "Connected · 0 last 24h" over a phone row "Not heard from yet": a read that worked is
        not a phone that sent. Until one sends (its heartbeat is enough) the card waits, and Needs you asks nothing."""
        with pinned(NOW):
            phone_app.sync_android_app(self.store, CONFIG, ACCOUNT)
        card = self.card()
        self.assertTrue(card['last_success'])  # the read worked
        self.assertIs(card.get('phone_waiting'), True)
        self.assertEqual(phone_app.access_off_items([card]), [])
        with self.store.connect() as db:
            checkpoint = db.execute('SELECT * FROM checkpoints WHERE account_id=?', (ACCOUNT['id'],)).fetchone()
            self.assertIsNone(connectors.silent_failure(db, ACCOUNT, checkpoint, at=NOW))
        self.assertFalse(phone_app.notes_on(card['phones']))  # the + Add tile: not connected either
        with pinned('2026-11-30T12:05:00+00:00'):
            self.accept(batch())
        card = self.card()
        self.assertNotIn('phone_waiting', card)
        self.assertTrue(phone_app.notes_on(card['phones']))
        # removed again: nothing left to hear from, so it waits once more
        with self.store.connect() as db:
            db.execute("UPDATE phone_devices SET ended_at=?", (NOW,))
        self.assertIs(self.card().get('phone_waiting'), True)
        # the page reads the same flag
        shared = (Path(__file__).resolve().parent.parent / 'dashboard' / 'connections-shared.js').read_text(encoding='utf-8')
        self.assertIn("if(c.phone_waiting)return {tone:'muted',text:t('Waiting for the phone')}", shared)

    def test_a_read_that_finds_nothing_is_no_sync_on_the_card(self):
        """The phones push, so most reads find nothing: those are no Recent syncs row (the owner's card listed
        "Synced, 0 new or changed" every 15 seconds over the one real sync), and Last sync's count stays the last
        one that brought something. Empty rows a Machine from before kept go once, and never show."""
        with self.store.connect() as db:  # as a Machine from before kept them
            for n in range(20):
                db.execute("INSERT INTO sync_activity VALUES(?,?,?,'success',0,NULL,NULL)", (f'old{n}', ACCOUNT['id'], f'2026-11-30T11:{n:02d}:00+00:00'))
            db.execute("INSERT INTO sync_activity VALUES('fail',?,?,'failed',NULL,'busy',NULL)", (ACCOUNT['id'], '2026-11-30T11:30:00+00:00'))
            # another source's empty read, there before the cleanup: it stays
            db.execute("INSERT INTO sync_activity VALUES('mail0','mail','2026-11-30T11:40:00+00:00','success',0,NULL,NULL)")
        self.assertEqual(len(self.card()['sync_activity']), 1)  # shown: only the failed one, before any read
        with pinned(NOW):
            self.accept(batch(note()))
            phone_app.sync_android_app(self.store, CONFIG, ACCOUNT)
        for minute in range(10, 60, 10):
            with pinned(f'2026-11-30T12:{minute}:00+00:00'):
                phone_app.sync_android_app(self.store, CONFIG, ACCOUNT)
        card = self.card()
        self.assertEqual([(a['status'], a['signals']) for a in card['sync_activity']], [('success', 1), ('failed', None)])
        self.assertEqual((card['last_success'], card['last_sync_signals']), ('2026-11-30T12:50:00+00:00', 1))
        with self.store.connect() as db:
            self.assertEqual(db.execute("SELECT count(*) FROM sync_activity WHERE account_id=? AND signals=0", (ACCOUNT['id'],)).fetchone()[0], 0)
        # every other source keeps its empty reads, as before: the one from before the cleanup, and a new one
        other = {'id': 'mail', 'service': 'gmail', 'boundary': 'work'}
        self.store.commit_page(other['id'], {'mode': 'incremental'}, [])
        with self.store.connect() as db:
            self.assertEqual([r[0] for r in db.execute("SELECT id FROM sync_activity WHERE account_id='mail' AND signals=0 ORDER BY at")][0], 'mail0')
            self.assertEqual(db.execute("SELECT count(*) FROM sync_activity WHERE account_id='mail' AND signals=0").fetchone()[0], 2)

    def test_a_read_says_when_the_notifications_it_held_back_settle(self):
        """A notification is held 60 s after its last update (at most 5 minutes) to absorb progress updates: the read
        says when the first held one settles, so the collector reads then, not READ_SECONDS later."""
        with pinned('2026-11-30T11:59:50+00:00'):
            self.accept(batch(note('k1')))
        with pinned('2026-11-30T11:59:30+00:00'):
            self.accept(batch(note('k2', at=AT_MS + 1000)))
        with pinned(NOW):
            result = phone_app.sync_android_app(self.store, CONFIG, ACCOUNT)
        self.assertEqual((result['events'], result['settles_in']), (0, 30))  # k2 first: 30 s left
        with pinned('2026-11-30T12:00:31+00:00'):
            result = phone_app.sync_android_app(self.store, CONFIG, ACCOUNT)
        self.assertEqual((result['events'], result['settles_in']), (1, 19))
        with pinned('2026-11-30T12:00:51+00:00'):
            result = phone_app.sync_android_app(self.store, CONFIG, ACCOUNT)
        self.assertEqual(result['events'], 1)
        self.assertNotIn('settles_in', result)  # nothing held: the next read is READ_SECONDS away
        # one that keeps updating is read 5 minutes after its first row, however recent its last
        for second in range(0, 300, 30):
            with pinned(f'2026-11-30T12:0{2 + second // 60}:{second % 60:02d}+00:00'):
                self.accept(batch(note('k3', at=AT_MS + 10_000 + second * 1000)))
        with pinned('2026-11-30T12:06:50+00:00'):
            result = phone_app.sync_android_app(self.store, CONFIG, ACCOUNT)
        self.assertEqual((result['events'], result['settles_in']), (0, 10))

    def test_access_off_shows_on_the_card_through_the_snapshot_and_in_needs_you(self):
        with pinned(NOW):
            self.accept(json.dumps({'notifications': [], 'access': 'off'}).encode())
        self.store.config = CONFIG
        card = next(c for c in self.store.snapshot([ACCOUNT])['connectors'] if c['id'] == ACCOUNT['id'])
        self.assertEqual([(p['label'], p['access_off']) for p in card['phones']], [('Moto G', True)])
        [item] = phone_app.access_off_items([card])
        self.assertEqual(item['text'], 'Notification access is off on Moto G. Turn it on in The Machine app.')
        with pinned('2026-11-30T13:00:00+00:00'):
            self.accept(batch())
        card = next(c for c in self.store.snapshot([ACCOUNT])['connectors'] if c['id'] == ACCOUNT['id'])
        self.assertEqual(phone_app.access_off_items([card]), [])

    def test_the_account_line_is_its_own_sealed_metadata_for_the_overlap_rule(self):
        with pinned(NOW):
            self.accept(batch(note(subtext='sam@example.com'), note(key='k2')))
        with pinned('2026-11-30T12:30:00+00:00'):
            phone_app.sync_android_app(self.store, CONFIG, ACCOUNT)
        lines = sorted(str(e['metadata'].get('account_line')) for e in self.store.events([ACCOUNT['id']]))
        self.assertEqual(lines, ['None', 'sam@example.com'])
        from machine import message_seal
        self.assertNotIn('account_line', message_seal.PLAIN_METADATA)  # sealed at rest with the rest of the notification

    def test_androids_category_is_kept_when_it_is_one_of_androids_else_none(self):
        """The overlap rule (exclusions.COVERS) reads metadata `category`: Android's own words only, never what a phone
        makes up, and a wrong type is no error."""
        sent = {'k1': 'email', 'k2': 'msg', 'k3': None, 'k4': 'EMAIL', 'k5': 'msg; drop table', 'k6': ['msg'], 'k7': 7, 'k8': 'missed_call'}
        with pinned(NOW):
            self.assertEqual(self.accept(batch(*(note(key=k, category=c) for k, c in sent.items()), note(key='k9')))['accepted'], 9)
        with pinned('2026-11-30T12:30:00+00:00'):
            phone_app.sync_android_app(self.store, CONFIG, ACCOUNT)
        kept = sorted(str(e['metadata'].get('category')) for e in self.store.events([ACCOUNT['id']]))
        self.assertEqual(kept, sorted(['email', 'msg', 'missed_call'] + ['None'] * 6))
        self.assertTrue({'email', 'msg', 'call', 'event', 'reminder', 'social'} <= phone_app.CATEGORIES)

    def bot_cache(self, name='Atlas'):
        """OpenClaw's Telegram cache as the Gateway keeps it: the bot's own messages in the owner chat (OpenClaw labels
        its copies "(you)") and one the owner sent."""
        import sqlite3
        path = self.folder / 'openclaw.sqlite'
        with sqlite3.connect(path) as db:
            db.execute('CREATE TABLE plugin_state_entries(plugin_id,namespace,entry_key,value_json)')
            for mid, sender in ((7, {'id': 99, 'is_bot': True, 'first_name': name + ' (you)'}), (8, {'id': 99, 'is_bot': True, 'first_name': name}),
                                (9, {'id': 123, 'is_bot': False, 'first_name': 'Dana'})):
                db.execute('INSERT INTO plugin_state_entries VALUES(?,?,?,?)', ('telegram', 'telegram.message-cache', 'a' * 24 + f':default:123:{mid}',
                           json.dumps({'sourceMessage': {'message_id': mid, 'from': sender, 'chat': {'id': 123, 'type': 'private'}, 'date': 1796040000}})))
        return {**CONFIG, 'telegram_owner': '123', 'openclaw_state': str(path)}

    def test_the_machines_own_telegram_notices_on_the_phone_are_never_reviewed_nor_a_to_dos_evidence(self):
        """The owner's chat with The Machine's Telegram bot is one notification on the phone that keeps changing to the
        next notice. A review once took it as evidence of an unrelated support to-do, which then showed a phone message
        it was never about. Known by the bot's name from OpenClaw's cache, never by its words."""
        bot = lambda text, at=AT_MS: note(key='0|org.telegram.messenger|1|null|10123', package='org.telegram.messenger', title='Atlas', text=text, at=at)
        with pinned('2026-11-30T11:20:00+00:00'):  # before this rule: kept and reviewed like any message
            self.accept(batch(bot('Issue detector · 1 internal note posted: the listing shows an old logo')))
        with pinned(NOW):
            phone_app.sync_android_app(self.store, CONFIG, ACCOUNT)
            self.store.commit_page('support', None, [{'account_id': 'support', 'source_id': '9103', 'kind': 'intercom.conversation', 'occurred_at': NOW,
                                   'title': 'Our logo on your integrations page', 'body': 'Could you replace our old logo with the new one?', 'deleted': False,
                                   'metadata': {'from': 'Toby Lark <toby@lark.example>', 'contact_email': 'toby@lark.example', 'contact_name': 'Toby Lark'}}])
        with self.store.connect() as db:
            ids = {r['account_id']: r['id'] for r in db.execute('SELECT id,account_id FROM events')}
        sid = self.store.suggest('logo', 'Reply about the logo', 'Swap the logo and answer.', [ids['support'], ids['phone']])['id']
        self.store.config = config = self.bot_cache()
        with pinned('2026-11-30T12:10:00+00:00'):
            self.accept(batch(bot('Coaching reports · week of Nov 23', at=AT_MS + 3_000_000),
                              note(key='k2', package='org.telegram.messenger', title='Sam Lee', text='Lunch at noon?', at=AT_MS + 3_000_000)))
        with pinned('2026-11-30T12:30:00+00:00'):
            phone_app.sync_android_app(self.store, config, ACCOUNT)
        events = {e['body']: e for e in self.store.events([ACCOUNT['id']])}
        own, person = events['Atlas - Coaching reports · week of Nov 23'], events['Sam Lee - Lunch at noon?']
        self.assertIs(own['metadata'].get('machine_notice'), True)
        self.assertNotIn('machine_notice', person['metadata'])
        with self.store.connect() as db:
            reviewed = dict(db.execute('SELECT id,analyzed_version=version FROM events WHERE account_id=?', (ACCOUNT['id'],)).fetchall())
            card = db.execute('SELECT event_ids,account_ids,source_line FROM suggestions WHERE id=?', (sid,)).fetchone()
        self.assertEqual((reviewed[own['id']], reviewed[person['id']]), (1, 0))  # a person's chat is still read
        self.assertEqual((json.loads(card['event_ids']), json.loads(card['account_ids'])), ([ids['support']], ['support']))
        self.assertNotIn('more', card['source_line'])
        from machine.app.graph_actions import related_noise
        self.assertTrue(related_noise({'kind': own['kind'], 'title': own['title'], 'metadata': own['metadata']}))
        from machine.sources.android import own_bot_chat
        names = frozenset({'atlas'})
        self.assertTrue(own_bot_chat('org.telegram.messenger', 'Atlas', names))  # a snapshot keeps the title apart
        self.assertFalse(own_bot_chat('com.whatsapp', 'Atlas - Hi', names))  # only Telegram's chat with the bot
        self.assertFalse(own_bot_chat('org.telegram.messenger', 'Atlas Copco - Order shipped', names))
        self.assertFalse(own_bot_chat('org.telegram.messenger', 'Atlas - Hi', frozenset()))

    def test_an_app_phone_offline_says_to_open_the_machine_app_not_openclaw(self):
        import onboarding
        self.assertIn('The Machine app', onboarding.hint('android_offline', ACCOUNT))
        self.assertIn('OpenClaw', onboarding.hint('android_offline', {'service': 'android'}))
        problem = onboarding.setup_problem('android', 'android_offline', ACCOUNT)
        self.assertNotIn('OpenClaw', str(problem.args))


class Actions(unittest.TestCase):
    def setUp(self):
        temp = tempfile.TemporaryDirectory()
        self.addCleanup(temp.cleanup)
        folder = Path(temp.name)
        self.config_path = folder / 'config.json'
        self.config_path.write_text(json.dumps({'accounts': [{'id': 'phone', 'service': 'gmail'}]}))
        # the real running app (App.accounts_follow_action, follow_config, adopt_accounts), not started: no collectors
        self.app = object.__new__(machine_main.App)
        self.app.config, self.app.config_path = {'accounts': [{'id': 'phone', 'service': 'gmail'}]}, self.config_path
        self.app.config_stamp = self.config_path.stat().st_mtime_ns
        self.app.store = machine_main.Store(folder / 'events.sqlite3')
        self.adopted = []
        real = self.app.adopt_accounts
        self.app.adopt_accounts = lambda accounts, keys, inside: (self.adopted.extend(a['id'] for a in accounts), real(accounts, keys, inside))
        self.act = lambda name, args, dashboard=True: self.app.phone_notifications_action(name, args, dashboard)

    def running(self):
        return [a['id'] for a in self.app.config['accounts']]

    def saved(self):
        return [a['id'] for a in json.loads(self.config_path.read_text())['accounts']]

    def phones(self):
        with self.app.store.connect() as db:
            return phone_app.phones(db)

    def test_register_makes_the_account_once_and_answers_the_apps_contract(self):
        with self.assertRaises(OwnerError):
            self.act('phone_notifications_register', {'label': 'Moto G'}, dashboard=False)
        first = self.act('phone_notifications_register', {'label': 'Moto G'})
        self.assertEqual(set(first), {'id', 'token', 'account', 'heartbeat_seconds', 'batch_max'})
        self.assertEqual(first['account'], 'phone-2')  # 'phone' was taken
        again = self.act('phone_notifications_register', {'label': 'Galaxy', 'replaces': first['id']})
        self.assertEqual(again['account'], 'phone-2')
        accounts = json.loads(self.config_path.read_text())['accounts']
        self.assertEqual([a['transport'] for a in accounts if a.get('service') == 'android'], [phone_app.TRANSPORT])
        self.assertEqual(self.adopted, ['phone-2'])  # taken once; accounts_follow never takes an Android account (LIVE_SKIP)
        self.assertEqual(self.running(), ['phone', 'phone-2'])
        with self.app.store.connect() as db:
            self.assertEqual([p['label'] for p in phone_app.phones(db)], ['Galaxy'])
        self.act('phone_notifications_remove', {'id': again['id']})
        with self.app.store.connect() as db:
            self.assertEqual(phone_app.phones(db), [])
        with self.assertRaises(ValueError):
            self.act('phone_notifications_remove', {'id': '../x'})

    def test_the_app_ends_the_old_token_as_replaced_only_after_it_kept_the_new_one(self):
        # the app registers without replaces, keeps the new token, then ends the old one: replaced keeps its unread rows
        old = self.act('phone_notifications_register', {'label': 'Moto G'})
        new = self.act('phone_notifications_register', {'label': 'Moto G', 'replaces': None})
        with self.app.store.connect() as db:
            self.assertEqual(len(phone_app.phones(db)), 2)  # both good until the app kept the new one
        with mock.patch.object(self.app.store, 'phone_revoke', wraps=self.app.store.phone_revoke) as revoke:
            self.act('phone_notifications_remove', {'id': old['id'], 'replaced': True})
            self.act('phone_notifications_remove', {'id': new['id'], 'replaced': 'yes'})  # only True counts
        self.assertEqual([c.kwargs['drop_unread'] for c in revoke.call_args_list if 'drop_unread' in c.kwargs], [False, True])
        with self.app.store.connect() as db:
            why = dict(db.execute('SELECT id, ended_why FROM phone_devices').fetchall())
        self.assertEqual([why[old['id']], why[new['id']]], ['replaced', 'removed'])

    def test_the_running_app_reads_the_account_before_a_token_goes_out(self):
        # uploads are checked against the running config: a token for an account only in config.json gets 410
        # turned_off, the app forgets it, and the Connections page never sees the phone. Also while something else in
        # the file differs from the running config (accounts_follow then takes nothing at all).
        self.config_path.write_text(json.dumps({'accounts': [{'id': 'phone', 'service': 'gmail'}], 'language': 'nl'}))
        first = self.act('phone_notifications_register', {'label': 'Moto G'})
        self.assertEqual(self.running(), ['phone', 'phone-2'])
        self.assertIsNotNone(phone_app.app_account(self.app.config))
        self.assertEqual(phone_app.accept(self.app.store, self.app.config, first['token'], b'{"notifications": []}')['accepted'], 0)  # not 410
        # saved before but never taken (an earlier Machine's register, then never restarted): the next register takes it
        self.app.config['accounts'] = [a for a in self.app.config['accounts'] if a['id'] != 'phone-2']
        self.act('phone_notifications_register', {'label': 'Moto G', 'replaces': first['id']})
        self.assertEqual(self.running(), ['phone', 'phone-2'])
        self.act('phone_notifications_register', {'label': 'Moto G'})
        self.assertEqual(self.adopted, ['phone-2', 'phone-2'])  # once each time it was missing, never twice
        self.assertEqual(self.saved(), ['phone', 'phone-2'])

    def test_register_fails_visibly_when_the_running_app_cant_take_the_account(self):
        def fails(accounts, keys, inside):
            raise RuntimeError('busy')
        self.app.adopt_accounts = fails
        # made just now: no token, and the account goes again
        with self.assertRaises(OwnerError):
            self.act('phone_notifications_register', {'label': 'Moto G'})
        self.assertEqual(self.saved(), ['phone'])
        self.assertEqual(self.phones(), [])  # no token that would only ever get 410
        # saved before but not running: also no token (it would get 410 the same way), and the saved account stays
        saved = json.loads(self.config_path.read_text())
        saved['accounts'].append(phone_app.new_account(saved))
        self.config_path.write_text(json.dumps(saved))
        with self.assertRaises(OwnerError):
            self.act('phone_notifications_register', {'label': 'Moto G'})
        self.assertEqual(self.saved(), ['phone', 'phone-2'])
        self.assertEqual((self.running(), self.phones()), (['phone'], []))

    def test_a_phone_set_up_for_its_calls_shows_its_notifications_off_but_never_asks_for_them(self):
        needs = lambda: phone_app.access_off_items([{'transport': 'app-feed', 'phones': self.phones()}])
        calls = self.act('phone_notifications_register', {'label': 'Moto G', 'notes': False})
        self.assertEqual([(p['access_off'], p['declined']) for p in self.phones()], [(True, True)])  # off on its card and tile
        self.assertEqual(needs(), [])  # its owner said no to notifications: Needs you never asks
        self.act('phone_notifications_register', {'label': 'Moto G', 'replaces': calls['id']})  # an older app: no notes
        self.assertEqual([(p['access_off'], p['declined']) for p in self.phones()], [(False, False)])


class Disconnect(unittest.TestCase):
    def test_disconnecting_the_phone_account_ends_every_phones_token(self):
        """Connections, Android, Disconnect (connect_remove): the phones' tokens end with the account, so an old token
        gets 401 and nothing it sent that wasn't read stays."""
        import assistant
        from seams import patch_everywhere
        temp = tempfile.TemporaryDirectory()
        self.addCleanup(temp.cleanup)
        path = Path(temp.name) / 'config.json'
        path.write_text(json.dumps({'accounts': [ACCOUNT], 'database': str(Path(temp.name) / 'events.sqlite')}))
        app = object.__new__(assistant.App)
        app.config, app.config_path = json.loads(path.read_text()), path
        app.store = machine_main.Store(Path(temp.name) / 'events.sqlite3', protect=True)
        limits = phone_app.Limits()
        tokens = [phone_app.register(app.store, label)[1] for label in ('Moto G', 'Pixel')]
        phone_app.accept(app.store, CONFIG, tokens[0], batch(note()), limits)
        with patch_everywhere(assistant, 'restart_self', return_value=True):
            self.assertEqual(app.action('connect_remove', {'account': 'phone'}, owner_dashboard=True)['removed'], 'phone')
        with app.store.connect() as db:
            self.assertEqual(phone_app.phones(db), [])
            self.assertEqual({r[0] for r in db.execute('SELECT ended_why FROM phone_devices')}, {'disconnected'})
            self.assertEqual(db.execute('SELECT count(*) FROM android_inbox').fetchone()[0], 0)
        for token in tokens:
            with self.assertRaises(phone_app.Refused) as caught:
                phone_app.accept(app.store, CONFIG, token, batch(note(key='k2')), limits)
            self.assertEqual((caught.exception.status, caught.exception.reason), (401, 'unknown_phone'))


class Upload(unittest.TestCase):
    """POST /api/phone/notifications: the dashboard's own sign-in and the token, both."""

    def setUp(self):
        temp = tempfile.TemporaryDirectory()
        self.addCleanup(temp.cleanup)
        self.woken = []
        self.app = types.SimpleNamespace(store=machine_main.Store(Path(temp.name) / 'events.sqlite3', protect=True), config=CONFIG,
                                         collector_wake=self.woken.append)
        _, self.token = phone_app.register(self.app.store, 'Moto G')
        phone_app.LIMITS.seen.clear()

    def post(self, body, owner=True, token=None, length=None, route=None, client='127.0.0.1', rfile=None):
        got = []
        headers = {'Content-Length': str(len(body) if length is None else length), 'X-Phone-Token': token or self.token}
        request = types.SimpleNamespace(owner=lambda: owner, rfile=rfile or io.BytesIO(body), close_connection=False, client_address=(client, 1),
                                        connection=types.SimpleNamespace(settimeout=lambda seconds: None),
                                        headers={**headers, **({'X-Machine-Route': route} if route else {})},
                                        output=lambda status, data: got.append((status, data)))
        make_handler(self.app).phone_upload(request)
        self.closed = request.close_connection
        return got[0] if got else None

    def test_the_route_needs_the_owner_and_the_token_and_says_why_it_refused(self):
        self.assertEqual(self.post(batch(note()), owner=False), (403, {'error': 'Unauthorized'}))
        self.assertEqual(self.post(batch(note()), token='tmph1_' + 'x' * 43), (401, {'error': 'unknown_phone'}))
        self.assertEqual(self.post(b'', length=0), (400, {'error': 'invalid_batch'}))
        self.assertEqual(self.post(b'{}', length=phone_app.BATCH_BYTES + 1), (413, {'error': 'too_big'}))
        self.assertEqual(self.post(batch(note())), (200, {'accepted': 1, 'duplicates': 0}))
        self.assertEqual(self.woken, ['phone'])  # each upload reads at once: the phone pushes
        self.assertEqual(self.post(batch(note())), (200, {'accepted': 0, 'duplicates': 1}))
        self.assertEqual(self.woken, ['phone', 'phone'])  # a heartbeat or a repeat too: a phone back from quiet clears at once
        self.app.config = {}
        self.assertEqual(self.post(batch(note())), (410, {'error': 'turned_off'}))  # exactly these: the app reads them
        self.assertEqual(self.woken, ['phone', 'phone'])

    def test_on_a_hosted_machine_the_gates_phone_route_needs_only_the_token(self):
        self.assertEqual(self.post(batch(note()), owner=False, route='phone'), (403, {'error': 'Unauthorized'}))  # not hosted
        self.app.config = {**CONFIG, 'manage_url': 'https://themachine.computer'}
        self.assertEqual(self.post(batch(note()), owner=False, route='phone'), (200, {'accepted': 1, 'duplicates': 0}))
        self.assertEqual(self.post(batch(note()), owner=False, route='phone', token='tmph1_' + 'x' * 43), (401, {'error': 'unknown_phone'}))
        self.assertEqual(self.post(batch(note()), owner=False, route='phone', token='bad'), (403, {'error': 'Unauthorized'}))
        self.assertEqual(self.post(batch(note()), owner=False, route='ai'), (403, {'error': 'Unauthorized'}))
        self.assertEqual(self.post(batch(note()), owner=False, route='phone', client='100.64.0.9'), (403, {'error': 'Unauthorized'}))


    def test_an_unknown_token_is_answered_before_its_body_is_read_under_its_own_limit(self):
        class Unread(io.BytesIO):
            def read(self, *a):
                raise AssertionError('the body was read')
            read1 = read
        phone_app.UNKNOWN.seen.clear()
        self.addCleanup(phone_app.UNKNOWN.seen.clear)
        stranger = 'tmph1_' + 'y' * 43
        for _ in range(phone_app.UNKNOWN_PER_MINUTE):
            self.assertEqual(self.post(batch(note()), token=stranger, rfile=Unread()), (401, {'error': 'unknown_phone'}))
            self.assertTrue(self.closed)
        self.assertEqual(self.post(batch(note()), token=stranger, rfile=Unread()),
                         (429, {'error': 'too_many_requests', 'retry_after': 60}))
        self.assertEqual(self.post(batch(note())), (200, {'accepted': 1, 'duplicates': 0}))  # the real phone's allowance is its own
        self.assertEqual(phone_app.LIMITS.seen[next(iter(phone_app.LIMITS.seen))][0].__len__(), 1)  # counted once

    def test_a_body_that_trickles_past_the_deadline_ends_the_connection_unread(self):
        class Slow(io.BytesIO):
            def read1(self, n):
                return super().read1(1)
        ticks = iter(range(0, 1000, 5))
        self.assertIsNone(phone_app.read_body(types.SimpleNamespace(settimeout=lambda s: None), Slow(b'x' * 10), 10,
                                              clock=lambda: next(ticks)))
        self.assertEqual(phone_app.read_body(types.SimpleNamespace(settimeout=lambda s: None), io.BytesIO(b'x' * 10), 10), b'x' * 10)

        class Stalled(io.BytesIO):
            def read1(self, n):
                raise TimeoutError
        self.assertIsNone(self.post(batch(note()), rfile=Stalled()))
        self.assertTrue(self.closed)
        self.assertIsNone(self.post(batch(note()), length=len(batch(note())) + 5))  # ends early: no answer, closed
        self.assertTrue(self.closed)


class Collector(unittest.TestCase):
    """The app phone's read in App.collector on the real clock: an upload wakes it (also one that lands mid-read, or
    while a failed read waits to retry), a notification held to settle is read when it settles, and on its own it reads
    only every READ_SECONDS."""
    POLLED = {**ACCOUNT, 'poll_seconds': 15}

    def setUp(self):
        temp = tempfile.TemporaryDirectory()
        self.addCleanup(temp.cleanup)
        self.store = machine_main.Store(Path(temp.name) / 'events.sqlite3', protect=True)
        self.device, self.token = phone_app.register(self.store, 'Moto G')
        self.limits = phone_app.Limits()
        app = self.app = object.__new__(machine_main.App)
        app.config, app.store, app.stop = {'accounts': [self.POLLED]}, self.store, threading.Event()
        app.check, app.collector_wakes, app.collector_reads, app.collector_resting = None, {}, {}, set()
        self.rests, real_rest = [], app.collector_rest
        app.collector_rest = lambda a, s: (self.rests.append(s), real_rest(a, s))
        self.thread = threading.Thread(target=app.collector, args=(self.POLLED,), daemon=True)
        # stopped and ended before its folder goes: a read still under way writes the store's files while it is removed
        self.addCleanup(lambda: self.thread.is_alive() and self.thread.join(10))
        self.addCleanup(app.stop.set)

    def upload(self, key):
        phone_app.accept(self.store, self.app.config, self.token, batch(note(key, at=int(time.time() * 1000))), self.limits)
        self.app.collector_wake(self.POLLED['id'])  # what the upload route does (handler.py)

    def until(self, check, seconds):
        end = time.monotonic() + seconds
        while not check():
            if time.monotonic() > end:
                return False
            self.app.stop.wait(0.05)
        return True

    def events(self):
        with self.store.connect() as db:
            return db.execute('SELECT count(*) FROM events').fetchone()[0]

    def test_on_its_own_it_reads_every_ten_minutes_and_an_upload_wakes_it(self):
        self.assertEqual(phone_app.READ_SECONDS, 600)
        self.assertLess(phone_app.READ_SECONDS, phone_app.SILENT_HOURS * 3600)  # the quiet check still runs in time
        self.thread.start()
        self.assertTrue(self.until(lambda: 'phone' in self.app.collector_resting, 5))
        self.assertEqual(self.rests, [600])  # not the account's 15 s poll
        self.upload('k1')
        self.assertTrue(self.until(lambda: len(self.rests) == 2, 5))  # woken: read now, the row held 60 s to settle
        self.assertTrue(55 <= self.rests[1] <= 60, self.rests)

    def test_a_held_notification_is_read_when_it_settles(self):
        with pinned((dt.datetime.now(dt.timezone.utc) - dt.timedelta(seconds=57)).isoformat()):
            phone_app.accept(self.store, self.app.config, self.token, batch(note('k1', at=int(time.time() * 1000))), self.limits)
        self.thread.start()
        self.assertTrue(self.until(lambda: self.events() == 1, 15))  # before: 600 s later
        self.assertLessEqual(self.rests[0], 4)

    def test_an_upload_that_lands_mid_read_is_read_right_after(self):
        real, uploads = self.store.android_feed_batch, []

        def feed(*a, **k):
            out = real(*a, **k)
            if not uploads:  # the second upload lands after the read's SELECT
                uploads.append(1)
                self.upload('k2')
            return out
        self.store.android_feed_batch = feed
        self.thread.start()
        self.assertTrue(self.until(lambda: len(self.rests) >= 2, 5), self.rests)  # read again at once, not in 600 s
        with self.store.connect() as db:
            self.assertEqual(db.execute('SELECT count(*) FROM android_inbox').fetchone()[0], 1)  # k2, now settling
        self.assertTrue(55 <= self.rests[-1] <= 60, self.rests)

    def test_a_failed_read_retries_soon_and_an_upload_wakes_it(self):
        from machine.sources.reading import SourceError
        real, failing = self.app.read_account, [True]

        def read(account, source):
            if failing[0]:
                raise SourceError('HTTP_503')
            return real(account, source)
        self.app.read_account = read
        waiting, real_wait = threading.Event(), self.app.wait_for_retry
        self.app.wait_for_retry = lambda *a: (waiting.set(), real_wait(*a))[1]
        self.thread.start()
        self.assertTrue(self.until(lambda: 'phone' in self.app.collector_resting, 5))
        with self.store.connect() as db:
            row = db.execute('SELECT retry_at,error FROM checkpoints WHERE account_id=?', ('phone',)).fetchone()
        left = (dt.datetime.fromisoformat(row['retry_at']) - dt.datetime.now(dt.timezone.utc)).total_seconds()
        self.assertLess(left, 60)  # the short poll's backoff, not READ_SECONDS
        self.assertLess(self.rests[0], 60)
        self.app.collector_wakes['phone'].set()  # through the rest: the next round now waits out retry_at
        self.assertTrue(waiting.wait(5))
        self.assertFalse(self.until(lambda: len(self.rests) >= 2, 0.5))  # it waits there
        failing[0] = False
        self.upload('k1')  # wakes the retry wait at once, not at its next look
        self.assertTrue(self.until(lambda: len(self.rests) >= 2, 2), self.rests)
        with self.store.connect() as db:
            self.assertIsNone(db.execute('SELECT error FROM checkpoints WHERE account_id=?', ('phone',)).fetchone()[0])


if __name__ == '__main__':
    unittest.main()
