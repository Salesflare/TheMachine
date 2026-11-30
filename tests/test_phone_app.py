"""Android notifications from The Machine's own app (machine/sources/phone_app.py): a phone's token is kept hashed and
ends on Remove; an upload needs it, stays within its limits, is sealed like the Gateway plugin's and comes in once;
one-time codes, the app's own and ongoing notifications never come in; the sync makes them events, and the OpenClaw
sync leaves them alone."""
import io
import json
from pathlib import Path
import tempfile
import types
import unittest

from machine.app.phone_notifications import PhoneNotificationsApp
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

    def test_a_phone_set_up_again_replaces_its_old_token_and_the_oldest_ends_beyond_the_cap(self):
        again, token = phone_app.register(self.store, 'Moto G', replaces=self.device)
        for n in range(phone_app.PHONES_MAX):
            phone_app.register(self.store, f'Phone {n}')
        with self.store.connect() as db:
            self.assertIsNone(phone_app.device_for(db, self.token))
            self.assertEqual(db.execute('SELECT id FROM phone_devices WHERE ended_why=?', ('replaced',)).fetchone()[0], self.device)
            self.assertIsNone(phone_app.device_for(db, token))  # the oldest of 11
            self.assertEqual(len(phone_app.phones(db)), phone_app.PHONES_MAX)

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
        self.assertNotIn('Lunch', json.dumps(rows))
        self.assertNotIn('k1', json.dumps(rows))  # the key only as its hash
        self.assertEqual(self.store.sealer.open_inbox(first['text']), 'Sam Lee - Lunch at noon?')
        self.assertEqual((first['device'], first['package_name'], first['change']), (self.device, 'com.example.chat', 'posted'))
        with self.store.connect() as db:
            phone = db.execute('SELECT last_seen,received FROM phone_devices WHERE id=?', (self.device,)).fetchone()
        self.assertEqual((phone['last_seen'], phone['received']), (NOW, 2))
        self.assertEqual(self.accept(batch()), {'accepted': 0, 'duplicates': 0})  # still there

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
        self.assertEqual(needs('2026-11-30T16:30:00+00:00'), {'error': 'android_offline', 'silent_since': NOW})
        with pinned('2026-11-30T16:40:00+00:00'):
            self.accept(json.dumps({'notifications': [], 'access': 'off'}).encode())
        self.assertIsNone(needs('2026-11-30T21:00:00+00:00'))  # access off: the card's own line, not both
        with self.store.connect() as db:
            self.assertTrue(phone_app.phones(db)[0]['access_off'])
        with pinned('2026-11-30T21:00:00+00:00'):
            self.accept(batch())
        self.assertIsNone(needs('2026-11-30T21:05:00+00:00'))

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
        with pinned('2026-11-30T14:00:00+00:00'):
            self.accept(batch())
        with self.store.connect() as db:
            [phone] = phone_app.phones(db)
            self.assertEqual((phone['access_off'], phone['last_seen']), (False, '2026-11-30T14:00:00+00:00'))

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


class Actions(unittest.TestCase):
    def setUp(self):
        temp = tempfile.TemporaryDirectory()
        self.addCleanup(temp.cleanup)
        folder = Path(temp.name)
        self.config_path = folder / 'config.json'
        self.config_path.write_text(json.dumps({'accounts': [{'id': 'phone', 'service': 'gmail'}]}))
        self.followed = []
        self.app = types.SimpleNamespace(store=machine_main.Store(folder / 'events.sqlite3'), config_path=self.config_path,
                                         accounts_follow_action=lambda name, args: self.followed.append(name))
        self.act = lambda name, args, dashboard=True: PhoneNotificationsApp.phone_notifications_action(self.app, name, args, dashboard)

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
        self.assertEqual(self.followed, ['accounts_follow'])
        with self.app.store.connect() as db:
            self.assertEqual([p['label'] for p in phone_app.phones(db)], ['Galaxy'])
        self.act('phone_notifications_remove', {'id': again['id']})
        with self.app.store.connect() as db:
            self.assertEqual(phone_app.phones(db), [])
        with self.assertRaises(ValueError):
            self.act('phone_notifications_remove', {'id': '../x'})

    def test_register_fails_visibly_when_the_running_app_cant_take_the_account(self):
        def fails(name, args):
            raise RuntimeError('busy')
        self.app.accounts_follow_action = fails
        with self.assertRaises(OwnerError):
            self.act('phone_notifications_register', {'label': 'Moto G'})
        self.assertEqual(json.loads(self.config_path.read_text())['accounts'], [{'id': 'phone', 'service': 'gmail'}])
        with self.app.store.connect() as db:
            self.assertEqual(phone_app.phones(db), [])  # no token that would only ever get 410


class Upload(unittest.TestCase):
    """POST /api/phone/notifications: the dashboard's own sign-in and the token, both."""

    def setUp(self):
        temp = tempfile.TemporaryDirectory()
        self.addCleanup(temp.cleanup)
        self.app = types.SimpleNamespace(store=machine_main.Store(Path(temp.name) / 'events.sqlite3', protect=True), config=CONFIG)
        _, self.token = phone_app.register(self.app.store, 'Moto G')
        phone_app.LIMITS.seen.clear()

    def post(self, body, owner=True, token=None, length=None, route=None, client='127.0.0.1'):
        got = []
        headers = {'Content-Length': str(len(body) if length is None else length), 'X-Phone-Token': token or self.token}
        request = types.SimpleNamespace(owner=lambda: owner, rfile=io.BytesIO(body), close_connection=False, client_address=(client, 1),
                                        headers={**headers, **({'X-Machine-Route': route} if route else {})},
                                        output=lambda status, data: got.append((status, data)))
        make_handler(self.app).phone_upload(request)
        return got[0] if got else None

    def test_the_route_needs_the_owner_and_the_token_and_says_why_it_refused(self):
        self.assertEqual(self.post(batch(note()), owner=False), (403, {'error': 'Unauthorized'}))
        self.assertEqual(self.post(batch(note()), token='tmph1_' + 'x' * 43), (401, {'error': 'unknown_phone'}))
        self.assertEqual(self.post(b'', length=0), (400, {'error': 'invalid_batch'}))
        self.assertEqual(self.post(b'{}', length=phone_app.BATCH_BYTES + 1), (413, {'error': 'too_big'}))
        self.assertEqual(self.post(batch(note())), (200, {'accepted': 1, 'duplicates': 0}))
        self.app.config = {}
        self.assertEqual(self.post(batch(note())), (410, {'error': 'turned_off'}))  # exactly these: the app reads them

    def test_on_a_hosted_machine_the_gates_phone_route_needs_only_the_token(self):
        self.assertEqual(self.post(batch(note()), owner=False, route='phone'), (403, {'error': 'Unauthorized'}))  # not hosted
        self.app.config = {**CONFIG, 'manage_url': 'https://themachine.computer'}
        self.assertEqual(self.post(batch(note()), owner=False, route='phone'), (200, {'accepted': 1, 'duplicates': 0}))
        self.assertEqual(self.post(batch(note()), owner=False, route='phone', token='tmph1_' + 'x' * 43), (401, {'error': 'unknown_phone'}))
        self.assertEqual(self.post(batch(note()), owner=False, route='phone', token='bad'), (403, {'error': 'Unauthorized'}))
        self.assertEqual(self.post(batch(note()), owner=False, route='ai'), (403, {'error': 'Unauthorized'}))
        self.assertEqual(self.post(batch(note()), owner=False, route='phone', client='100.64.0.9'), (403, {'error': 'Unauthorized'}))


if __name__ == '__main__':
    unittest.main()
