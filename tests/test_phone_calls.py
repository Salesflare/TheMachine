"""The phone's calls from The Machine's own app (machine/sources/phone_calls.py): an upload's calls are checked, sealed
and come in once; the sync makes them android.call events with the number in E.164 (the call's own country, else the
owner's region), shown as notifications with their own mark; the Graph links them by number; a call a healthy phone
system brings in itself stays out; Remove drops calls not read yet. Fake numbers and names only."""
import datetime as dt
import json
from pathlib import Path
import tempfile
import unittest
from unittest import mock

from machine.people import crm_fixes
from machine.graph import core as graph
import machine.main as machine_main
from machine import kinds
from machine.services import SERVICES
from machine.sources import phone_app, phone_calls
from machine.store import message_view
from pinned import pinned

NOW = '2026-11-30T12:00:00+00:00'
AT_MS = 1_796_040_000_000  # 2026-11-30T11:20:00Z
ACCOUNT = {'id': 'phone', 'service': 'android', 'transport': phone_app.TRANSPORT, 'boundary': 'personal:phone'}
CONFIG = {'accounts': [ACCOUNT], 'locale': 'en-US'}


def call(id=1, direction='outgoing', duration=252, number='(555) 010-0123', name='Sam Lee', at=AT_MS, **extra):
    return {'id': id, 'at_ms': at, 'direction': direction, 'duration_s': duration, 'number': number, 'name': name,
            'presentation': 'allowed', **extra}


def batch(*calls, notes=()):
    return json.dumps({'notifications': list(notes), 'calls': list(calls)}).encode()


class PhoneCalls(unittest.TestCase):
    def setUp(self):
        temp = tempfile.TemporaryDirectory()
        self.addCleanup(temp.cleanup)
        self.store = machine_main.Store(Path(temp.name) / 'events.sqlite3', protect=True)
        self.store.config = CONFIG
        self.limits = phone_app.Limits()
        self.device, self.token = phone_app.register(self.store, 'Moto G')

    def accept(self, body, config=CONFIG):
        return phone_app.accept(self.store, config, self.token, body, self.limits)

    def inbox(self):
        with self.store.connect() as db:
            return [json.loads(r['payload']) for r in db.execute('SELECT payload FROM android_inbox ORDER BY rowid')]

    def sync(self, config=CONFIG):
        with pinned(NOW):
            return phone_app.sync_android_app(self.store, config, ACCOUNT)

    def test_a_call_is_checked_sealed_and_comes_in_once(self):
        with pinned(NOW):
            self.assertEqual(self.accept(batch(call(), call(id=2, direction='missed', duration=0))), {'accepted': 2, 'duplicates': 0})
            self.assertEqual(self.accept(batch(call())), {'accepted': 0, 'duplicates': 1})  # a retried batch
        rows = self.inbox()
        self.assertEqual([r['call_id'] for r in rows], [1, 2])
        self.assertNotIn('Sam Lee', json.dumps(rows))
        self.assertNotIn('010-0123', json.dumps(rows))
        self.assertEqual(self.store.sealer.open_inbox(rows[0]['name']), 'Sam Lee')
        for bad in (call(id='1'), call(direction='voicemail'), call(duration=-1), call(at='soon'), call(number='x' * 65),
                    call(presentation='hidden'), call(via='not a package'), call(country_iso='Belgium')):
            with self.subTest(bad=bad), self.assertRaises(phone_app.Refused) as caught:
                self.accept(batch(bad))
            self.assertEqual(caught.exception.status, 400)
        with self.assertRaises(phone_app.Refused):
            self.accept(batch(*[call(id=i) for i in range(phone_calls.CALLS_MAX + 1)]))

    def test_a_call_time_ahead_is_clamped_and_the_phones_time_kept(self):
        # the clamp reads the Machine's real clock (phone_app.accept passes time.time), which pinned() doesn't set: a
        # month ahead of it, never of a fixed date that today's date passes
        ahead = int(phone_app.time.time() * 1000) + 30 * 86_400_000
        with pinned(NOW):
            self.accept(batch(call(at=ahead)))
        row = self.inbox()[0]
        self.assertLessEqual(row['at_ms'], int(phone_app.time.time() * 1000) + phone_calls.AHEAD_MS)
        self.assertEqual(row['phone_at_ms'], ahead)

    def test_the_sync_makes_call_events_with_the_number_in_e164(self):
        with pinned(NOW):
            self.accept(batch(call(), call(id=2, direction='missed', duration=0, number='0470 12 34 56', name='', country_iso='BE'),
                              call(id=3, direction='incoming', duration=0, number='', name='', presentation='restricted')))
        self.assertEqual(self.sync()['events'], 3)
        events = {e['metadata']['call_id']: e for e in self.store.events([ACCOUNT['id']])}
        out, missed, hidden = events[1], events[2], events[3]
        self.assertEqual((out['kind'], out['title'], out['metadata']['number_e164']), ('android.call', 'Call to Sam Lee', '+15550100123'))
        self.assertEqual(out['metadata']['number'], '(555) 010-0123')  # the phone's own reading stays, to read again later
        self.assertTrue(out['metadata']['answered'])
        self.assertEqual((missed['title'], missed['metadata']['number_e164']), ('Missed call from +32470123456', '+32470123456'))
        self.assertNotIn('+', hidden['title'].replace('Call from', ''))  # a private number shows no digits
        self.assertEqual(self.inbox(), [])

    def test_the_owners_region_reads_a_local_number(self):
        self.assertEqual(crm_fixes.calling_code({'locale': 'nl-BE'}), '32')
        self.assertIsNone(crm_fixes.calling_code({}))
        raw = phone_calls.envelope(self.device, call(number='0470 12 34 56'), lambda: AT_MS / 1000)
        self.assertEqual(phone_calls.event('phone', raw, {'locale': 'nl-BE'})['metadata']['number_e164'], '+32470123456')

    def test_a_national_number_that_does_not_fit_its_country_gets_no_e164(self):
        read = lambda number, country='', config=CONFIG: phone_calls.e164(number, config, country)
        self.assertEqual(read('0470 12 34 56', 'BE'), '+32470123456')
        self.assertEqual(read('+90 532 123 45 67', 'TR'), '+905321234567')  # its own code: read as it is
        self.assertIsNone(read('0470 12 34', 'BE'))  # too short for Belgium
        self.assertIsNone(read('0470 12 34 56 78 9', 'BE'))  # too long
        self.assertIsNone(read('0532 123 45 67', 'TR'))  # a country with no code here: never the owner's region instead
        self.assertIsNone(read('010-0123'))  # a US local number without its area code
        self.assertEqual(read('(555) 010-0123'), '+15550100123')
        raw = phone_calls.envelope(self.device, call(number='0470 12 34', country_iso='be'), lambda: AT_MS / 1000)
        m = phone_calls.event('phone', raw, CONFIG)['metadata']
        self.assertEqual((m['number'], m['number_e164']), ('0470 12 34', None))  # kept as the phone had it
        self.assertEqual(phone_calls.touches(m, graph.WEIGHTS), [])  # never the raw number instead

    def test_a_call_shows_as_a_notification_with_its_own_mark(self):
        self.assertEqual(message_view.BUILT_IN['android.call'], 'notification')
        self.assertEqual(kinds.KINDS['android.call']['mark'], 'phone')
        self.assertTrue((Path(__file__).parents[1] / 'dashboard/logos/mono/phone.svg').exists())
        raw = phone_calls.envelope(self.device, call(), lambda: AT_MS / 1000)
        e = phone_calls.event('phone', raw, CONFIG)
        o = {'title': e['title'], 'body': e['body']}
        message_view.shape_notification(o, e['metadata'], e['title'])
        self.assertEqual((o['app_name'], o['title'], o['body'], o['sub']), ('Phone', 'Call to Sam Lee', '4 min 12 s', '+15550100123'))

    def test_the_graph_links_a_call_by_its_number(self):
        raw = phone_calls.envelope(self.device, call(direction='incoming'), lambda: AT_MS / 1000)
        m = phone_calls.event('phone', raw, CONFIG)['metadata']
        self.assertEqual(phone_calls.touches(m, graph.WEIGHTS)[0][:2], ('wa:15550100123', 'Sam Lee'))
        missed = phone_calls.event('phone', phone_calls.envelope(self.device, call(direction='missed', duration=0), lambda: AT_MS / 1000), CONFIG)
        self.assertEqual(phone_calls.touches(missed['metadata'], graph.WEIGHTS)[0][3], 'seen')
        self.assertEqual(phone_calls.touches({'number_e164': ''}, graph.WEIGHTS), [])

    def test_a_number_only_calls_show_is_marked_and_never_goes_to_discovery(self):
        with pinned(NOW):
            self.accept(batch(call(id=1, direction='outgoing'), call(id=2, direction='incoming', number='(555) 010-0177', name='Ana Ruiz')))
        self.sync()
        with self.store.connect() as db:
            graph.build(db, {**CONFIG, 'embeddings': {'enabled': False}}, NOW)
            nodes = {r['name']: json.loads(r['info']) for r in db.execute("SELECT name,info FROM graph_nodes WHERE kind='person'")}
        self.assertEqual(nodes['Sam Lee']['call_only'], ['wa:15550100123'])
        self.assertGreaterEqual(nodes['Sam Lee']['wrote'], 1)  # the owner called them: it counts as contact
        from machine.fleet import discovery
        finder = discovery.Discovery.__new__(discovery.Discovery)
        finder.config, finder.connect = {**CONFIG, 'country': 'US'}, self.store.connect
        with self.store.connect() as db:
            self.assertEqual(discovery.Discovery.network_numbers(finder, db), [])

    def test_a_call_a_healthy_phone_system_brings_in_stays_out(self):
        pbx = {'id': 'pbx', 'service': 'fakepbx'}
        config = {**CONFIG, 'accounts': [ACCOUNT, pbx]}
        self.store.config = config
        with mock.patch.dict(SERVICES, {'fakepbx': {**SERVICES['android'], 'android': (), 'calls': ('com.example.voip',)}}):
            def healthy(error=None, failures=0):
                with self.store.connect() as db:
                    db.execute('INSERT OR REPLACE INTO checkpoints(account_id,state,last_success,error,failures) VALUES(?,?,?,?,?)',
                               ('pbx', '{}', (dt.datetime.fromisoformat(NOW) - dt.timedelta(minutes=5)).isoformat(), error, failures))
            healthy()
            with pinned(NOW):
                self.accept(batch(call(id=1, via='com.example.voip'), call(id=2)))  # the second is a SIM call
            self.sync(config)
            self.assertEqual([e['metadata']['call_id'] for e in self.store.events(['phone'])], [2])
            healthy(error='pbx_signed_out', failures=9)  # broken: the phone's copy comes in
            with pinned(NOW):
                self.accept(batch(call(id=3, via='com.example.voip')))
            self.sync(config)
            self.assertEqual(sorted(e['metadata']['call_id'] for e in self.store.events(['phone'])), [2, 3])

    def test_every_call_comes_in_while_no_connection_brings_in_calls(self):
        """Calls have their own table (services `calls`), never the notifications' COVERS: a healthy Slack, whose chat
        notifications stay out, leaves a call through Slack's app alone."""
        slack = {'id': 'sl', 'service': 'slack', 'workspace_name': 'Acme'}
        config = {**CONFIG, 'accounts': [ACCOUNT, slack]}
        self.store.config = config
        with self.store.connect() as db:
            db.execute('INSERT OR REPLACE INTO checkpoints(account_id,state,last_success,error,failures) VALUES(?,?,?,?,?)',
                       ('sl', '{}', (dt.datetime.fromisoformat(NOW) - dt.timedelta(minutes=5)).isoformat(), None, 0))
        from machine.sources import exclusions
        self.assertEqual(exclusions.connected_apps(config, ACCOUNT, {'sl'}, field='calls'), {})
        self.assertIn('com.Slack', exclusions.connected_apps(config, ACCOUNT, {'sl'}))  # its notifications: COVERS
        with pinned(NOW):
            self.accept(batch(call(id=1, via='com.Slack'), call(id=2)))
        self.sync(config)
        self.assertEqual(sorted(e['metadata']['call_id'] for e in self.store.events(['phone'])), [1, 2])

    def test_the_phones_card_counts_its_calls_apart(self):
        # the calls come in on the phone's own account, so its card is theirs too: it counts them apart from the
        # notifications (the card's figures, the Android calls tile), and says nothing of calls before any came in
        def card():
            with self.store.connect() as db:
                return next(c for c in self.store.connector_views(db, [ACCOUNT]) if c['id'] == ACCOUNT['id'])
        with pinned(NOW):
            self.accept(batch(notes=[]))
            self.assertNotIn('calls', card())
            self.accept(batch(call(), call(id=2, direction='missed', duration=0)))
        self.sync()
        view = card()
        self.assertEqual((view['calls'], view['total']), (2, 2))
        with self.store.connect() as db:
            self.assertEqual(phone_calls.received(db, ACCOUNT['id']), 2)
            self.assertEqual(phone_calls.received(db, 'other-phone'), 0)
        with pinned(NOW):  # read when it was heard from: a phone quiet past SILENT_HOURS isn't sending
            self.assertEqual([p['calls'] for p in card()['phones']], [True])  # a batch with calls: on
        self.assertEqual([p['calls'] for p in view['phones']], [False])

    def test_what_a_phone_says_of_its_calls(self):
        self.assertEqual([phone_calls.state(b) for b in ({'notifications': []}, {'calls': [{}]}, {'call_log': 'off', 'calls': [{}]},
                                                          {'call_log': 'on'})], [None, 'on', 'off', 'on'])
        for bad in ('yes', 1, ''):
            with self.assertRaises(ValueError):
                phone_calls.state({'call_log': bad})

    def test_a_machine_with_calls_from_before_knows_its_one_phone_sends_them(self):
        # calls_state is new: calls kept before it came from the one live phone when it was set up before they came
        # in; with two live phones nobody can tell which, so neither says Connected until it says so itself
        with pinned(NOW):
            self.accept(batch(call()))
        self.sync()
        path = self.store.path
        # set up the day before the calls came in (the sync's clock is pinned); one set up after them, the day after,
        # never sent them (another phone's, since removed): no saying it does
        for phones, made, said in ((1, '2026-12-01T12:00:00+00:00', [None]), (1, '2026-11-29T12:00:00+00:00', ['on']),
                                   (2, '2026-11-29T12:00:00+00:00', [None, None])):
            with self.subTest(phones=phones, made=made):
                with self.store.connect() as db:
                    db.execute('UPDATE phone_devices SET created_at=? WHERE id=?', (made, self.device))
                    if phones == 2:
                        db.execute("INSERT INTO phone_devices(id,token_hash,label,created_at) VALUES('ph_00000000000000ff','h','Moto E','2026-01-01T00:00:00+00:00')")
                    db.execute('ALTER TABLE phone_devices DROP COLUMN calls_state')
                store = machine_main.Store(path, protect=True)
                with store.connect() as db:
                    self.assertEqual([p['calls_state'] for p in phone_app.phones(db)], said)

    def test_no_service_brings_in_calls_today(self):
        self.assertEqual({k: v['calls'] for k, v in SERVICES.items() if v.get('calls')}, {})

    def test_remove_drops_calls_not_read_yet(self):
        with pinned(NOW):
            self.accept(batch(call()))
        self.store.phone_revoke(self.device)
        self.assertEqual(self.inbox(), [])


if __name__ == '__main__':
    unittest.main()
