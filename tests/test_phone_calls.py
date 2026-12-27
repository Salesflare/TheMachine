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
from machine.app import joined_calls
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

    def device_again(self, label='Moto G'):
        """The app installed again, or another phone: a new device with a token of its own."""
        self.device, self.token = phone_app.register(self.store, label)

    def test_one_call_is_one_event_whatever_phone_or_id_it_comes_with(self):
        log = [call(), call(id=2, direction='missed', duration=0, number='0470 12 34 56', name='', country_iso='BE', at=AT_MS + 1000),
               call(id=3, direction='incoming', duration=9, number='', name='', presentation='restricted', at=AT_MS + 2000)]
        with pinned(NOW):
            self.accept(batch(*log))
        self.sync()
        self.device_again()  # installed again: the same log from a new device
        with pinned(NOW):
            self.assertEqual(self.accept(batch(*log))['accepted'], 3)
        self.assertEqual(self.sync()['events'], 0)
        self.device_again('Pixel')  # a new phone with the log restored: other ids, the numbers written another way
        with pinned(NOW):
            self.accept(batch(call(id=71, number='+1 555 010 0123'), {**log[1], 'id': 72, 'number': '+32470123456', 'country_iso': ''}, {**log[2], 'id': 73}))
        self.assertEqual(self.sync()['events'], 0)
        self.assertEqual(self.inbox(), [])
        with self.store.connect() as db:
            self.assertEqual(phone_calls.received(db, 'phone'), 3)

    def test_calls_that_differ_stay_apart(self):
        hidden = {'number': '', 'name': '', 'presentation': 'restricted', 'direction': 'missed', 'duration': 0}
        with pinned(NOW):
            self.accept(batch(call(id=1), call(id=2, number='(555) 010-0177'), call(id=3, direction='incoming'), call(id=4, duration=253),
                              call(id=5, **hidden), call(id=6, **{**hidden, 'presentation': 'unknown'}),
                              call(id=7, at=AT_MS + 400, **hidden)))  # the same second, another call
            self.accept(batch(call(id=8, number='1234', at=AT_MS + 9), call(id=9, number='91234', at=AT_MS + 9)))  # short numbers: the whole of them
        self.assertEqual(self.sync()['events'], 9)
        ids = [e['source_id'] for e in self.store.events(['phone'])]
        self.assertEqual(len(set(ids)), 9)
        self.device_again()
        with pinned(NOW):
            self.accept(batch(call(id=31, number='(555) 010-0177')))
        self.assertEqual(self.sync()['events'], 0)

    def test_a_calls_id_says_only_when_it_was(self):
        def ids(number):
            store = machine_main.Store(Path(self.enterContext(tempfile.TemporaryDirectory())) / 'e.sqlite3', protect=True)
            device, token = phone_app.register(store, 'Moto G')
            with pinned(NOW):
                phone_app.accept(store, CONFIG, token, batch(call(number=number)), phone_app.Limits())
                phone_app.sync_android_app(store, CONFIG, ACCOUNT)
            return [e['source_id'] for e in store.events(['phone'])]
        self.assertEqual(ids('(555) 010-0123'), ids('(555) 010-0177'))

    def doubled(self, moments=130):
        """A Machine from before the fix: the same calls from four devices, three in one day and one six days later."""
        made = {}
        for n, stamp in enumerate(('2026-12-01T08:00:00+00:00', '2026-12-01T09:00:00+00:00', '2026-12-01T18:00:00+00:00', '2026-12-07T08:00:00+00:00')):
            events = []
            for i in range(moments):
                if n == 3 and i % 10 == 0:
                    continue  # past the 30 days by then
                kind = i % 4
                raw = phone_calls.envelope(f'device-{n}', call(id=1000 * n + i, at=AT_MS + i * 60_000, direction=phone_calls.DIRECTIONS[kind],
                                           duration=30 + i if kind < 2 else 0, number='' if i % 13 == 0 else f'(555) 010-{i:04d}', name='',
                                           presentation='restricted' if i % 13 == 0 else 'allowed'), lambda: AT_MS / 1000 + 10 ** 6)
                events.append(phone_calls.event('phone', raw, CONFIG))
            with pinned(stamp):
                self.store.commit_page('phone', {}, events)
        with self.store.connect() as db:
            for r in db.execute('SELECT id,occurred_at FROM events ORDER BY id'):
                made.setdefault(r[1], []).append(r[0])
        return made

    def test_doubled_calls_become_the_first_one_kept(self):
        made = self.doubled()
        first, double = made[min(made)][:2]
        a_missed = sorted(made)[2]
        with self.store.connect() as db:
            db.execute('UPDATE events SET analyzed_version=0')
            db.execute('UPDATE events SET analyzed_version=version WHERE id=?', (double,))
            db.execute("INSERT INTO suggestions(id,dedupe_key,title,body,status,created_at,event_ids,account_ids) VALUES('s1','s1','Call back','','suggested',?,?,'[\"phone\"]')",
                       (NOW, json.dumps([double, first, made[a_missed][3]])))
            both = [made[a_missed][3], made[a_missed][0]]
            for event_id in both:
                db.execute("INSERT INTO proposal_evidence VALUES('p1','s1',1,?,1)", (event_id,))
            db.execute("INSERT INTO proposal_revisions(id,suggestion_id,revision,state,made_by,said_by,logged_at,title) VALUES('p1','s1',1,'made','review','review',?,'Call back')", (NOW,))
            db.execute("INSERT INTO promises(direction,who,what,check_at,event_id,account_id,status,created_at,updated_at) VALUES('mine','x','Call back',?,?,'phone','open',?,?)", (NOW, both[0], NOW, NOW))
            db.execute("INSERT INTO learning_signals(kind,ref,at,status,updated_at) VALUES('miss',?,?,'new',?)", (str(both[0]), NOW, NOW))
            db.execute("INSERT INTO analyses(id,started_at,status,items) VALUES('a1',?,'ok',?)", (NOW, json.dumps([{'id': double, 'version': 1}, {'id': first, 'version': 1}])))
        total = sum(map(len, made.values()))
        went = joined_calls.join_doubled(self.store, moments=20)
        self.assertEqual((sum(went.values()), set(went)), (total - len(made), set(phone_calls.DIRECTIONS)))
        with self.store.connect() as db:
            rows = {r['id']: r for r in db.execute("SELECT * FROM events WHERE kind='android.call'")}
            self.assertEqual(sorted(rows), sorted(ids[0] for ids in made.values()))
            self.assertEqual(json.loads(db.execute("SELECT event_ids FROM suggestions WHERE id='s1'").fetchone()[0]), [first, made[a_missed][0]])
            self.assertEqual([i['id'] for i in json.loads(db.execute("SELECT items FROM analyses WHERE id='a1'").fetchone()[0])], [first])
            one = made[a_missed][0]
            self.assertEqual([r[0] for r in db.execute('SELECT event_id FROM proposal_evidence')], [one])
            self.assertEqual(db.execute('SELECT title FROM proposal_revisions').fetchone()[0], 'Call back')  # its words stay
            self.assertEqual(db.execute('SELECT event_id FROM promises').fetchone()[0], one)
            self.assertEqual(db.execute("SELECT ref FROM learning_signals WHERE kind='miss'").fetchone()[0], str(one))
            self.assertEqual(rows[first]['analyzed_version'], rows[first]['version'])  # read once: never again
            self.assertEqual(rows[made[a_missed][0]]['analyzed_version'], 0)
            gone = json.loads(rows[first]['metadata'])['joined']  # what went, whole
            self.assertEqual([g['id'] for g in gone], made[min(made)][1:])
            self.assertEqual(gone[0]['metadata']['device'], 'device-1')
        self.assertEqual(joined_calls.join_doubled(self.store), {})  # once
        with pinned(NOW):
            self.accept(batch(call(id=9001, at=AT_MS + 5 * 60_000, direction='outgoing', duration=35, number='(555) 010-0005', name='')))
        self.assertEqual(self.sync()['events'], 0)  # and the log sent once more brings nothing

    def test_without_doubled_calls_no_table_is_searched_for_them(self):
        with pinned(NOW):  # two calls of one moment, to two people: not one kept twice
            self.accept(batch(*(call(id=i, at=AT_MS, direction='outgoing', duration=30, number=f'(555) 010-000{i}', name='') for i in (1, 2))))
            self.assertEqual(self.sync()['events'], 2)
        with mock.patch.object(joined_calls, 'follow') as follow:
            self.assertEqual(joined_calls.join_doubled(self.store), {})
        follow.assert_not_called()
        with mock.patch.object(self.store, 'connect', wraps=self.store.connect) as connect:
            self.assertEqual(joined_calls.join_doubled(self.store), {})
        self.assertEqual(connect.call_count, 1)  # over: whether it was done, and nothing else

    def test_a_clean_up_that_stops_halfway_goes_on(self):
        made = self.doubled(moments=30)
        real, calls = joined_calls._join, []

        def stops(*args):
            calls.append(1)
            if len(calls) == 3:
                raise RuntimeError('power cut')
            return real(*args)
        with mock.patch.object(joined_calls, '_join', stops), self.assertRaises(RuntimeError):
            joined_calls.join_doubled(self.store, moments=5)
        with self.store.connect() as db:
            left = db.execute("SELECT count(*) FROM events WHERE kind='android.call'").fetchone()[0]
        self.assertGreater(left, 30)
        self.assertEqual(sum(joined_calls.join_doubled(self.store, moments=5).values()), left - 30)
        with self.store.connect() as db:
            self.assertEqual(sum(len(json.loads(r[0]).get('joined', ())) for r in db.execute('SELECT metadata FROM events')), sum(map(len, made.values())) - 30)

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
                self.accept(batch(call(id=1, via='com.example.voip'), call(id=2, at=AT_MS + 60_000)))  # the second is a SIM call
            self.sync(config)
            self.assertEqual([e['metadata']['call_id'] for e in self.store.events(['phone'])], [2])
            healthy(error='pbx_signed_out', failures=9)  # broken: the phone's copy comes in
            with pinned(NOW):
                self.accept(batch(call(id=3, via='com.example.voip', at=AT_MS + 120_000)))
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
            self.accept(batch(call(id=1, via='com.Slack'), call(id=2, at=AT_MS + 60_000)))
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
