"""Wear OS companion app on the Machine (machine/app/wear.py): owner-only boundary, semantic Talk routing
(Chat vs new to-do without keyword lists), 'For you' to-do snapshot, and chunked meeting recording transcription
into meeting_notes + meeting_writer (matched to a calendar event when there is one). No live calls."""
import base64
from concurrent.futures import ThreadPoolExecutor
import datetime as dt
import http.client
import importlib.util
import json
import os
from pathlib import Path
import subprocess
import tempfile
import threading
import time
import unittest
from unittest.mock import patch

ROOT = Path(__file__).parent.parent
spec = importlib.util.spec_from_file_location('wear_assistant', ROOT / 'assistant.py')
a = importlib.util.module_from_spec(spec)
spec.loader.exec_module(a)

from machine.app import wear  # noqa: E402
from machine.credentials import quiet  # noqa: E402
from machine.graph import core as graph  # noqa: E402
from machine.meetings import meeting_notes  # noqa: E402
import served  # noqa: E402
import timeutil  # noqa: E402
from machine.voice import voice_input  # noqa: E402
from machine import actions  # noqa: E402
from machine.store import decision_rows  # noqa: E402
from pinned import pinned  # noqa: E402
from seams import patch_everywhere  # noqa: E402

NOW = dt.datetime(2026, 12, 7, 14, 30, tzinfo=dt.timezone.utc)
MAIL = {'id': 'mail', 'boundary': 'work:acme.example', 'service': 'gmail', 'transport': 'gog', 'email': 'owner@acme.example'}
CAL = {'id': 'cal', 'boundary': 'work:acme.example', 'service': 'calendar', 'email': 'owner@acme.example'}
NOTES = '## Summary\n\nReviewed Q1 hiring.\n\n## Decisions\n\n- Open two backend roles\n\n## Action items\n\n- **Sam**: publish the job post by Friday'


def wav_b64(seconds=2.0):
    frames = b'\x00\x01' * int(voice_input.RATE * seconds)
    return base64.b64encode(voice_input.wav_bytes(frames)).decode('ascii')


# The dashboard's own For you rule (dashboard/todos-for-you.js), run by itself on a status payload at the pinned time,
# with the few names it asks of a page (as tests/test_for_you_rules_dashboard.mjs gives them)
FOR_YOU_JS = '''const vm=require('vm'),fs=require('fs');const [file,now,status]=process.argv.slice(1);
const N=Date.parse(now),R=Date,D=class extends R{constructor(...a){a.length?super(...a):super(N)}static now(){return N}};
const c=vm.createContext({Date:D});vm.runInContext(`class SafeHTML{constructor(t){this.title=t}}
const TODO={CLOSED:['completed','rejected'],OPEN_NOT_SNOOZED:['pending','accepted','prepared','instructions']},SENDS=['email','whatsapp'];
const t=(k,...a)=>Array.isArray(k)?k[1]:k;const fuGroupCard=(g,all)=>new SafeHTML(g);let state={};`,c);
vm.runInContext(fs.readFileSync(file,'utf8'),c);
console.log(vm.runInContext(`(s=>{state=s;wakeDue(state.suggestions);return todoLists(state.suggestions,[],null).fuv.foryou.map(x=>x.id)})(${status})`,c).join(','))'''


def dashboard_for_you(status):
    """The ids For you shows on the dashboard (and the phone app, which is the dashboard) for this status."""
    out = subprocess.run(['node', '-e', FOR_YOU_JS, str(ROOT / 'dashboard' / 'todos-for-you.js'), NOW.isoformat(), json.dumps(status, default=str)],
                         capture_output=True, text=True, check=True, env={**os.environ, 'TZ': 'UTC'}).stdout.strip()
    return out.split(',') if out else []


def raw_event(source_id, title, start, end, **extra):
    return {'id': source_id, 'summary': title, 'start': {'dateTime': start}, 'end': {'dateTime': end}, 'status': 'confirmed', **extra}


class WearBackendTest(unittest.TestCase):
    def setUp(self):
        self.temp = tempfile.TemporaryDirectory()
        self.addCleanup(self.temp.cleanup)
        self.store = a.Store(Path(self.temp.name) / 'events.sqlite')
        self.app = object.__new__(a.App)
        self.app.store = self.store
        self.app.token = 'test-token'
        self.app.owner_token = 'owner-key'
        self.app.stop = threading.Event()
        self.app.graph_dirty = threading.Event()
        self.app.config = {'accounts': [dict(MAIL), dict(CAL)], 'tailscale_owner': 'owner@acme.example',
                           'database': str(Path(self.temp.name) / 'events.sqlite'),
                           'dashboard_host': 'machine.example:8443', 'port': 0, 'http_timeout': 1}
        self.app.background_pause = lambda **k: None
        tz = patch_everywhere(a, 'local_tz', return_value=dt.timezone.utc)
        tz.start()
        self.addCleanup(tz.stop)
        self.enterContext(pinned(NOW))

    def act(self, name, args):
        return self.app.action(name, args, owner_dashboard=True)

    def test_only_owner_from_dashboard_sign_in(self):
        for name in actions.WEAR_ACTIONS:
            self.assertIn(name, actions.OWNER_ACTIONS)
            self.assertIn(name, actions.DASHBOARD_ACTIONS)
            with self.assertRaisesRegex(ValueError, 'Only the owner'):
                self.app.action(name, {}, owner_dashboard=False)

    def test_add_by_voice_makes_one_owner_to_do_per_watch_id_and_undo_takes_it_back(self):
        made = self.act('wear_add', {'id': 'wear-add-1234abcd', 'text': '  Call the  plumber about the leak '})
        self.assertEqual(made['title'], 'Call the plumber about the leak')
        again = self.act('wear_add', {'id': 'wear-add-1234abcd', 'text': 'Call the plumber about the leak'})  # the answer got lost
        self.assertEqual(again, made)
        with self.store.connect() as db:
            rows = db.execute("SELECT id,origin,status,deliver_after FROM suggestions").fetchall()
        self.assertEqual([(r['id'], r['origin'], r['status'], r['deliver_after']) for r in rows], [(made['id'], 'owner', 'pending', None)])
        self.assertIn(made['id'], [t['id'] for t in self.act('wear_todos', {})['todos']])
        for bad in ({'id': 'wear-add-1234abcd', 'text': '  '}, {'id': 'nope', 'text': 'x'}):
            with self.assertRaises(ValueError):
                self.act('wear_add', bad)

        with self.store.connect() as db:
            graph.build(db, self.app.config, NOW.isoformat())  # a Graph build read it in the meantime
        self.assertEqual(self.act('wear_undo_add', {'id': 'wear-add-1234abcd'}), {'ok': True})
        self.assertEqual(self.act('wear_undo_add', {'id': 'wear-add-1234abcd'}), {'ok': True})  # asked twice: still gone
        self.assertEqual(self.left_of(made['id'], 'plumber'), [])  # as if never added: no Not needed, no history, no event
        self.assertNotIn(made['id'], [t['id'] for t in self.act('wear_todos', {})['todos']])

        late = self.act('wear_add', {'id': 'wear-add-late5678', 'text': 'Book the dentist'})
        with pinned(NOW + dt.timedelta(minutes=11)), self.assertRaisesRegex(ValueError, 'Too late to undo'):
            self.act('wear_undo_add', {'id': 'wear-add-late5678'})
        touched = self.act('wear_add', {'id': 'wear-add-note9012', 'text': 'Renew the parking permit'})
        self.store.decide(touched['id'], 'snooze', '', 'owner-snooze-1', 'dashboard')  # the owner did something with it since
        with self.assertRaisesRegex(ValueError, 'Too late to undo'):
            self.act('wear_undo_add', {'id': 'wear-add-note9012'})
        with self.store.connect() as db:
            self.assertEqual(db.execute('SELECT status FROM suggestions WHERE id=?', (late['id'],)).fetchone()[0], 'pending')
            self.assertEqual(db.execute('SELECT count(*) FROM suggestions').fetchone()[0], 2)

    def test_undo_after_the_review_filled_it_in_still_removes_it(self):
        made = self.act('wear_add', {'id': 'wear-add-fill3456', 'text': 'Ask the landlord about the heating'})
        with self.store.connect() as db:
            card = db.execute('SELECT * FROM suggestions WHERE id=?', (made['id'],)).fetchone()
            ids = json.loads(card['event_ids'])
            evidence = db.execute(f"SELECT * FROM events WHERE id IN ({','.join('?' * len(ids))})", ids).fetchall()
            self.store.fill_owner_card(db, card, 'Heating repair with the landlord', 'Email them to book a visit', ids, ['mail'],
                                       evidence, None, False, None, ids)
            self.assertEqual(db.execute('SELECT choice,surface FROM decisions WHERE suggestion_id=?', (made['id'],)).fetchall()[0][:], ('update', 'automatic'))
        self.assertEqual(self.act('wear_undo_add', {'id': 'wear-add-fill3456'}), {'ok': True})
        self.assertEqual(self.left_of(made['id'], 'landlord'), [])

    def left_of(self, card, words):
        """Every table and column that still holds this to-do's id or its words."""
        found = []
        with self.store.connect() as db:
            tables = [r[0] for r in db.execute("SELECT name FROM sqlite_master WHERE type='table' AND name NOT LIKE 'sqlite_%'")]
            for table in tables:
                columns = [r[1] for r in db.execute(f'PRAGMA table_info("{table}")')]
                for column in columns:
                    if db.execute(f'SELECT 1 FROM "{table}" WHERE CAST("{column}" AS TEXT) LIKE ? OR CAST("{column}" AS TEXT) LIKE ? LIMIT 1',
                                  (f'%{card}%', f'%{words}%')).fetchone():
                        found.append((table, column))
        return found

    def test_talk_is_the_dashboards_own_talk_live_with_no_one_shot_path(self):
        self.assertNotIn('wear_talk', actions.OWNER_ACTIONS)
        self.assertFalse(hasattr(self.app, 'wear_talk'))

    def test_meeting_clips_use_voice_inputs_own_engine_choice(self):
        calls = []
        self.app.voice_transcribe = lambda frames, secs, prefs, away: (calls.append(prefs['language']), ({'text': ' Hello there. ', 'language': 'nl'}, 'local'))[1]
        heard = self.app._wear_transcribe(b'\x00\x01' * voice_input.RATE, 1.0, 'nl')
        self.assertEqual(heard, {'text': 'Hello there.', 'language': 'nl'})
        self.assertEqual(calls, ['nl'])
        self.app.voice_transcribe = lambda frames, secs, prefs, away: (None, None)   # this Machine's own engine still getting ready
        self.assertEqual(self.app._wear_transcribe(b'\x00\x01' * voice_input.RATE, 1.0), {'pending': True})

    def test_a_recording_is_only_matched_to_a_meeting_it_overlaps_alone(self):
        self.store.commit_page('cal', {}, [
            a.calendar_event(CAL, raw_event('client', 'Client call', '2026-12-07T10:15:00+00:00', '2026-12-07T11:00:00+00:00'), 'UTC'),
            a.calendar_event(CAL, raw_event('one', 'Planning', '2026-12-07T12:00:00+00:00', '2026-12-07T13:00:00+00:00'), 'UTC'),
            a.calendar_event(CAL, raw_event('two', 'Review', '2026-12-07T12:30:00+00:00', '2026-12-07T13:30:00+00:00'), 'UTC'),
            a.calendar_event(CAL, raw_event('block', 'Focus', '2026-12-07T14:00:00+00:00', '2026-12-07T15:00:00+00:00',
                                            organizer={'email': 'owner@acme.example', 'self': True}), 'UTC'),
            a.calendar_event(CAL, raw_event('guest', 'Intro call', '2026-12-07T14:00:00+00:00', '2026-12-07T14:30:00+00:00',
                                            organizer={'email': 'sam@other.example'},
                                            attendees=[{'email': 'owner@acme.example', 'self': True, 'responseStatus': 'accepted'},
                                                       {'email': 'sam@other.example', 'responseStatus': 'accepted'}]), 'UTC'),
            a.calendar_event(CAL, raw_event('room', 'Team lunch', '2026-12-07T16:00:00+00:00', '2026-12-07T17:00:00+00:00',
                                            attendees=[{'email': 'owner@acme.example', 'self': True}, {'email': 'kim@acme.example'}]), 'UTC'),
            a.calendar_event(CAL, raw_event('zoom', 'Partner call', '2026-12-07T16:00:00+00:00', '2026-12-07T16:30:00+00:00',
                                            location='https://us02web.zoom.us/j/8412?pwd=a',
                                            attendees=[{'email': 'owner@acme.example', 'self': True}, {'email': 'lee@other.example'}]), 'UTC'),
        ])
        self.app.notes_model = None
        segments = [{'seq': 0, 'text': 'A private chat.', 'seconds': 30.0}]
        # Ends at 10:02, the client call starts at 10:15: no overlap, so it is its own notes (the old 20-minute rule matched it)
        alone = self.act('wear_meeting_finish', {'session_id': 'sess_private1', 'started_at': '2026-12-07T09:55:00+00:00',
                                                 'ended_at': '2026-12-07T10:02:00+00:00', 'segments': segments})
        self.assertFalse(alone['matched'])
        with self.store.connect() as db:
            self.assertIsNotNone(db.execute("SELECT 1 FROM events WHERE source_id='wear:sess_private1:transcript'").fetchone())
            client = db.execute("SELECT * FROM events WHERE source_id='client'").fetchone()
            self.assertIsNone(meeting_notes.added(db, client, meeting_notes.TRANSCRIPT))
            # Other notes keep the old rule: a start near the meeting's still counts there
            probe = {'occurred_at': '2026-12-07T09:55:00+00:00', 'metadata': {'start_at': '2026-12-07T09:55:00+00:00', 'end_at': '2026-12-07T10:02:00+00:00'}}
            self.assertEqual(meeting_notes.match(db, probe)['source_id'], 'client')
        # Two meetings overlap it: no guess
        both = self.act('wear_meeting_finish', {'session_id': 'sess_overlap2', 'started_at': '2026-12-07T12:20:00+00:00',
                                                'ended_at': '2026-12-07T12:50:00+00:00', 'segments': segments})
        self.assertFalse(both['matched'])
        # Exactly one overlaps: that meeting
        one = self.act('wear_meeting_finish', {'session_id': 'sess_overlap1', 'started_at': '2026-12-07T10:20:00+00:00',
                                               'ended_at': '2026-12-07T10:40:00+00:00', 'segments': segments})
        self.assertTrue(one['matched'])
        self.assertEqual(one['title'], 'Client call')
        # A block the owner has alone at the same time never makes a meeting with someone else ambiguous
        call = self.act('wear_meeting_finish', {'session_id': 'sess_guest1', 'started_at': '2026-12-07T14:01:00+00:00',
                                                'ended_at': '2026-12-07T14:35:00+00:00', 'segments': segments})
        self.assertTrue(call['matched'])
        self.assertEqual(call['title'], 'Intro call')
        # Of two with others, the one with a call link
        linked = self.act('wear_meeting_finish', {'session_id': 'sess_zoom1', 'started_at': '2026-12-07T16:01:00+00:00',
                                                  'ended_at': '2026-12-07T16:35:00+00:00', 'segments': segments, 'via': 'desktop'})
        self.assertTrue(linked['matched'])
        self.assertEqual(linked['title'], 'Partner call')

    def test_wear_todos_returns_for_you_count_order_and_summary(self):
        with self.store.connect() as db:
            rows = [
                ('a' * 16, 'Normal recent', 'Check the invoice from North.', 'pending', '2026-12-07T12:00:00+00:00', None, None, None, None),
                ('b' * 16, 'Due tomorrow', 'Confirm attendance before noon.', 'pending', '2026-12-06T09:00:00+00:00', '2026-12-08', None, None, None),
                ('c' * 16, 'Prepared draft', 'Ready to send.', 'prepared', '2026-12-07T13:00:00+00:00', None, None, None,
                 json.dumps({'kind': 'email', 'label': 'Send', 'to': ['Sam <sam@acme.example>'], 'body': 'Hi Sam,\nTuesday works for me.'})),
                ('d' * 16, 'Snoozed item', 'Later.', 'snoozed', '2026-12-07T13:30:00+00:00', None, None, None, None),
                ('e' * 16, 'Done item', 'Finished.', 'completed', '2026-12-07T13:30:00+00:00', None, None, None, None),
                ('f' * 16, 'Waiting on Sam', 'Waiting.', 'prepared', '2026-12-07T13:30:00+00:00', None, None, json.dumps({'state': 'waiting'}), None),
                ('1' * 16, 'Looks done', 'Done.', 'pending', '2026-12-07T13:30:00+00:00', None, 'Sam replied', None, None),
            ]
            for sid, title, body, status, created, due, hint, outcome, next_act in rows:
                db.execute('INSERT INTO suggestions(id,dedupe_key,title,body,event_ids,account_ids,status,created_at,due,handled_hint,outcome,next_action) '
                           "VALUES(?,?,?,?,'[]',?,?,?,?,?,?,?)",
                           (sid, 'k:' + sid, title, body, json.dumps(['mail']), status, created, due, hint, outcome, next_act))

        out = self.act('wear_todos', {})
        self.assertEqual(out['count'], 3)
        self.assertEqual([t['id'] for t in out['todos']], ['b' * 16, 'c' * 16, 'a' * 16])
        self.assertEqual(out['todos'][0]['due'], '2026-12-08')
        self.assertIn('Send to Sam', out['todos'][1]['summary'])
        for t in out['todos']:
            self.assertEqual(set(t) - {'id', 'title', 'summary', 'due', 'lead', 'writes'}, set())
        self.assertEqual([t.get('lead') for t in out['todos']], ['Do it', None, 'Do it'])  # a ready draft: wear_todo says
        self.assertEqual(out['preparing'], 0)

        # The robot on the watch works along while a run for Do it is going, not once it waits, is stuck or hangs
        with self.store.connect() as db:
            db.execute("UPDATE suggestions SET status='accepted' WHERE id=?", ('a' * 16,))
        self.assertEqual(self.act('wear_todos', {})['preparing'], 0)  # not started yet
        at = dt.datetime.fromisoformat(out['updated_at'])
        for status, minutes, working in (('running', 3, 1), ('starting', 0, 1), ('running', 9, 1), ('running', 11, 0), ('running', 82, 0),
                                         ('queued', None, 0), ('blocked', 3, 0), ('done', 3, 0)):
            started = None if minutes is None else (at - dt.timedelta(minutes=minutes)).isoformat()
            with self.store.connect() as db:
                db.execute('DELETE FROM preparations')
                db.execute("INSERT INTO preparations(suggestion_id,decision_id,job_id,status,created_at,updated_at,started_at) VALUES(?,'d1','j1',?,?,?,?)",
                           ('a' * 16, status, out['updated_at'], out['updated_at'], started))
            with patch.dict(self.app.config, {'robot_at_work': False}):
                told = self.act('wear_todos', {})
            self.assertEqual(told['preparing'], working, (status, minutes))
            self.assertFalse(any('look' in t or 'step' in t for t in told['todos']))
            told = {t['id']: t for t in self.act('wear_todos', {})['todos']}  # on for everyone
            # What he does and the step in words, only on the to-do that runs
            self.assertEqual({i for i, t in told.items() if 'look' in t}, {'a' * 16} if working else set(), (status, minutes))
            if working:
                self.assertIn(told['a' * 16]['look'], ('read', 'type', 'think'))
        with self.store.connect() as db:
            db.execute("DELETE FROM preparations")
            db.execute("UPDATE suggestions SET status='pending' WHERE id=?", ('a' * 16,))

        # Watch decide action records surface 'wear'
        self.act('decide', {'suggestion_id': 'a' * 16, 'choice': 'complete', 'feedback': '', 'decision_id': 'wear-12345678'})
        with self.store.connect() as db:
            dec = db.execute("SELECT actor,surface FROM decisions WHERE id='wear-12345678'").fetchone()
        self.assertEqual((dec['actor'], dec['surface']), (decision_rows.OWNER, 'wear'))

    def test_the_phone_hears_at_once_that_a_run_started_or_ended(self):
        """A run that ends without a notification (a dashboard is open, or that notice is off) told the phone nothing: the
        watch heard it only at the phone's 15-minute round. Now one silent wakeup per change, and none without a watch."""
        def run(status, minutes=1):
            started = (dt.datetime.fromisoformat(timeutil.now()) - dt.timedelta(minutes=minutes)).isoformat()
            with self.store.connect() as db:
                db.execute('INSERT OR REPLACE INTO preparations(suggestion_id,decision_id,job_id,status,created_at,updated_at,started_at) '
                           "VALUES(?,'d1','j1',?,?,?,?)", ('a' * 16, status, started, started, started))
        with self.store.connect() as db:
            db.execute("INSERT INTO suggestions(id,dedupe_key,title,body,event_ids,account_ids,status,created_at) "
                       "VALUES(?,'k','Send the plan','Body','[]','[]','accepted',?)", ('a' * 16, timeutil.now()))
        woken = []
        with patch('machine.app.wear.app_wake', lambda store, config, kind, tag: woken.append((kind, tag))):
            run('running')
            self.app.wear_wake_step()
            self.assertEqual(woken, [])  # no watch ever asked
            self.assertEqual(self.act('wear_todos', {})['preparing'], 1)
            self.app.wear_wake_step()
            self.assertEqual(woken, [])  # it knows this one
            run('done')
            self.app.wear_wake_step()
            self.app.wear_wake_step()
            self.assertEqual(woken, [('clear', 'watch-todos')])  # ended: once
            run('running')
            self.app.wear_wake_step()
            self.assertEqual(len(woken), 1)  # within a minute of the last wakeup: it waits
            self.app._wear_woken -= 61
            self.app.wear_wake_step()
            self.assertEqual(len(woken), 2)  # the next one started
            self.app._wear_woken -= 61
            run('running', minutes=11)
            self.app.wear_wake_step()
            self.assertEqual(len(woken), 3)  # it hangs: no longer busy
            self.app._wear_woken -= 61
            run('running')
            self.app._wear_told = (self.app._wear_told[0] - 2 * 24 * 3600, self.app._wear_told[1])
            self.app.wear_wake_step()
            self.assertEqual(len(woken), 3)  # no watch asked for two days
        with self.store.connect() as db:  # no notification of a to-do has that tag, so the phone takes none away
            self.assertIsNone(db.execute("SELECT 1 FROM suggestions WHERE id='watch-todos'").fetchone())

    def test_on_the_owners_birthday_the_phone_hears_only_that_he_wears_his_hat(self):
        self.assertNotIn('hat', self.act('wear_todos', {}))
        today = dt.datetime.fromisoformat(a.now()).date()
        self.act('graph_birthday', {'node_id': 'me', 'month': today.month, 'day': today.day, 'year': 1984})
        out = self.act('wear_todos', {})
        self.assertIs(out['hat'], True)
        self.assertNotIn('1984', json.dumps(out))
        self.assertNotIn('birthday', json.dumps(out).lower())
        self.act('graph_birthday', {'node_id': 'me', 'remove': True})
        self.assertNotIn('hat', self.act('wear_todos', {}))

    def test_wear_todos_carries_the_next_meetings_for_the_watchs_own_answers(self):
        self.store.commit_page('cal', {}, [
            a.calendar_event(CAL, raw_event('past', 'Standup', '2026-12-07T09:00:00+00:00', '2026-12-07T09:15:00+00:00'), 'UTC'),
            a.calendar_event(CAL, raw_event('now', 'Planning', '2026-12-07T14:00:00+00:00', '2026-12-07T15:00:00+00:00'), 'UTC'),
            a.calendar_event(CAL, raw_event('next', 'Client   call', '2026-12-07T16:00:00+00:00', '2026-12-07T16:30:00+00:00'), 'UTC'),
            a.calendar_event(CAL, raw_event('off', 'Canceled sync', '2026-12-07T17:00:00+00:00', '2026-12-07T17:30:00+00:00', status='cancelled'), 'UTC'),
            a.calendar_event(CAL, raw_event('far', 'Next week', '2026-12-14T10:00:00+00:00', '2026-12-14T11:00:00+00:00'), 'UTC'),
        ])
        out = self.act('wear_todos', {})
        self.assertEqual([m['title'] for m in out['meetings']], ['Planning', 'Client call'])
        self.assertEqual(out['meetings'][1]['at'], '2026-12-07T16:00:00+00:00')
        self.assertEqual(out['meetings'][1]['end'], '2026-12-07T16:30:00+00:00')

    def test_watch_shows_code_values_without_delimiters(self):
        with self.store.connect() as db:
            db.execute("INSERT INTO suggestions(id,dedupe_key,title,body,event_ids,account_ids,status,created_at) "
                       "VALUES(?,?,?,?,'[]','[]','pending',?)",
                       ('a' * 16, 'test-code', 'Check ```DEMO_TAG```', '```text\nDEMO_REF_42', NOW.isoformat()))
        [item] = self.act('wear_todos', {})['todos']
        self.assertEqual((item['title'], item['summary']), ('Check DEMO_TAG', 'DEMO_REF_42'))

    def test_watch_count_is_the_dashboards_for_you_count(self):
        """The watch's number is the phone app's For you number: the same to-dos, by the dashboard's own rule, on rows
        stored as the Machine stores them. One prepared ahead for later (deliver_after) is in For you already, with its
        time chip; the watch left those out, so it said fewer than the phone."""
        at = lambda days: (NOW + dt.timedelta(days=days)).isoformat()
        later = (NOW + dt.timedelta(hours=3)).isoformat()
        rows = [  # id, status, created, due, handled_hint, outcome, deliver_after, snoozed_until
            ('a' * 16, 'pending', at(-0.1), None, None, None, None, None),
            ('b' * 16, 'pending', at(-0.2), None, None, None, later, None),  # prepared ahead, for the morning
            ('c' * 16, 'prepared', at(-0.3), None, None, None, later, None),  # prepared ahead, and ready
            ('d' * 16, 'accepted', at(-0.4), None, None, None, later, None),  # still being prepared ahead
            ('e' * 16, 'pending', at(-3), at(1)[:10], None, None, None, None),  # due tomorrow
            ('f' * 16, 'pending', at(-20), None, None, None, None, None),  # older: in Older, not For you
            ('1' * 16, 'pending', at(-20), at(0)[:10], None, None, None, None),  # older but due today: For you
            ('2' * 16, 'prepared', at(-1), None, None, json.dumps({'state': 'waiting'}), None, None),  # Waiting on others
            ('3' * 16, 'pending', at(-1), None, 'Sam replied', None, None, None),  # looks done
            ('4' * 16, 'snoozed', at(-1), None, None, None, None, at(2)),
            ('6' * 16, 'completed', at(-1), None, None, None, None, None),
        ]
        with self.store.connect() as db:
            for sid, status, created, due, hint, outcome, deliver_after, snoozed in rows:
                db.execute('INSERT INTO suggestions(id,dedupe_key,title,body,event_ids,account_ids,status,created_at,due,handled_hint,outcome,deliver_after,snoozed_until,resume_status) '
                           "VALUES(?,?,?,?,'[]',?,?,?,?,?,?,?,?,?)",
                           (sid, 'k:' + sid, 'To-do ' + sid[0], 'Why.', json.dumps(['mail']), status, created, due, hint, outcome, deliver_after, snoozed,
                            'pending' if snoozed else None))
        shown = dashboard_for_you(self.store.snapshot(self.app.config['accounts']))
        self.assertEqual(sorted(shown), sorted(['a' * 16, 'b' * 16, 'c' * 16, 'd' * 16, 'e' * 16, '1' * 16]))  # the rule as the dashboard has it
        out = self.act('wear_todos', {})
        self.assertEqual(out['count'], len(shown))
        self.assertEqual({t['id'] for t in out['todos']}, set(shown))

        # The Fleet's asks count in For you as in the To-dos badge (fleet.summary)
        self.app.fleet = type('Fleet', (), {'summary': lambda self: {'on': True, 'waiting': 2}})()
        self.addCleanup(lambda: delattr(self.app, 'fleet'))
        self.assertEqual(self.act('wear_todos', {})['count'], len(shown) + 2)
        # ...and Slack, Telegram and Siri say that same number, with the rest apart
        from machine import owner_tools
        said = owner_tools.call(self.app, 'slack', 'list_todos', {}, {'list_todos'})
        self.assertEqual((said['for_you'], {t['id'] for t in said['todos']}), (len(shown) + 2, set(shown)))
        self.assertFalse({'4' * 16, '6' * 16} & {t['id'] for t in [*said['todos'], *said['older'], *said['waiting_on_others']]})

    def test_watch_lists_every_for_you_to_do_in_the_dashboards_order(self):
        """A long For you list reaches the watch whole: it used to stop at the first ten while the count said more."""
        at = lambda days: (NOW + dt.timedelta(days=days)).isoformat()
        with self.store.connect() as db:
            for n in range(35):
                sid = f'{n:016x}'
                due = at(n % 3 - 1)[:10] if n % 4 == 0 else None  # some overdue, due today or tomorrow, sorted first
                db.execute('INSERT INTO suggestions(id,dedupe_key,title,body,event_ids,account_ids,status,created_at,due) '
                           "VALUES(?,?,?,?,'[]',?,?,?,?)",
                           (sid, 'k:' + sid, f'To-do {n}', 'Why.', json.dumps(['mail']), 'pending', at(-n / 10), due))
        shown = dashboard_for_you(self.store.snapshot(self.app.config['accounts']))
        self.assertEqual(len(shown), 35)
        out = self.act('wear_todos', {})
        self.assertEqual(out['count'], 35)
        self.assertEqual([t['id'] for t in out['todos']], shown)

        # Bounded: past the limit the list stops there, the count still says all
        with patch('machine.app.wear.TODOS_LIMIT', 20):
            out = self.act('wear_todos', {})
        self.assertEqual((out['count'], [t['id'] for t in out['todos']]), (35, shown[:20]))

    def test_a_recording_counts_as_busy_until_it_ends_and_listen_all_day_never_does(self):
        self.app.wear_transcriber = lambda frames, secs, lang: {'text': 'Words.', 'language': 'en'}
        piece = lambda sid: self.act('wear_meeting_chunk', {'session_id': sid, 'seq': 0, 'data': wav_b64(2.0), 'started_at': '2026-12-07T14:02:00+00:00'})
        config = self.app.config
        self.assertIsNone(quiet.recording_busy(config))
        piece('sess_12345678'), piece('sess_87654321')
        self.assertEqual(quiet.recording_busy(config), 'recording')
        self.assertIsNone(quiet.recording_busy(config, lambda: time.time() + quiet.RECORDING_QUIET + 60))  # one that never ended
        self.act('wear_meeting_finish', {'session_id': 'sess_12345678'})
        self.assertEqual(quiet.recording_busy(config), 'recording')  # the other goes on
        self.act('wear_meeting_finish', {'session_id': 'sess_87654321'})
        self.assertIsNone(quiet.recording_busy(config))
        with patch.object(self.app, '_wear_check_listen'):
            piece('listen_12345678')
        self.assertIsNone(quiet.recording_busy(config))
        self.assertIsNone(quiet.recording_busy({}))

    def test_meeting_recording_matches_calendar_saves_transcript_and_writes_notes(self):
        guests = [{'email': 'owner@acme.example', 'self': True}, {'email': 'sam@acme.example', 'displayName': 'Sam Lee'}]
        self.store.commit_page('cal', {}, [
            a.calendar_event(CAL, raw_event('ev1', 'Hiring sync', '2026-12-07T14:00:00+00:00', '2026-12-07T15:00:00+00:00', attendees=guests), 'UTC'),
            a.calendar_event(CAL, raw_event('ev2', 'Morning standup', '2026-12-07T09:00:00+00:00', '2026-12-07T09:30:00+00:00'), 'UTC'),
        ])
        with self.store.connect() as db:
            hiring_id = db.execute("SELECT id FROM events WHERE source_id='ev1'").fetchone()['id']

        seen = []
        self.app.wear_transcriber = lambda frames, secs, lang: (seen.append(len(frames)), {'text': f'Segment {len(seen)} about hiring.', 'language': 'en'})[1]
        self.app.notes_model = lambda config, prompt: NOTES

        c0 = self.act('wear_meeting_chunk', {'session_id': 'sess_12345678', 'seq': 0, 'data': wav_b64(2.0), 'started_at': '2026-12-07T14:02:00+00:00'})
        c1 = self.act('wear_meeting_chunk', {'session_id': 'sess_12345678', 'seq': 1, 'data': wav_b64(2.0), 'started_at': '2026-12-07T14:02:00+00:00'})
        dup = self.act('wear_meeting_chunk', {'session_id': 'sess_12345678', 'seq': 0, 'data': wav_b64(2.0)})
        self.assertTrue(c0['ok'] and c1['ok'] and dup['duplicate'])
        self.assertEqual(len(seen), 2)

        done = self.act('wear_meeting_finish', {'session_id': 'sess_12345678', 'started_at': '2026-12-07T14:02:00+00:00', 'ended_at': '2026-12-07T14:45:00+00:00'})
        self.assertTrue(done['ok'])
        self.assertTrue(done['matched'])
        self.assertEqual(done['event_id'], hiring_id)
        self.assertEqual(done['title'], 'Hiring sync')
        self.assertTrue(done['writing_notes'])

        thread = getattr(self.app, '_meeting_write_thread', None)
        if thread:
            thread.join(10)

        with self.store.connect() as db:
            found = meeting_notes.read(db, hiring_id, 0, meeting_notes.MAX_CHARS)
        self.assertIn('[00:00] Segment 1 about hiring.', found['transcript']['text'])
        self.assertIn('[00:02] Segment 2 about hiring.', found['transcript']['text'])
        self.assertEqual(found['machine']['notes']['text'], NOTES)
        self.assertEqual((found['machine']['notes']['by'], found['machine']['notes']['written_from']), ('machine', 'transcript'))

    def test_a_repeat_of_a_piece_being_transcribed_waits_for_its_text(self):
        calls, started, go = [], threading.Event(), threading.Event()
        def slow(frames, secs, lang):
            calls.append(1)
            started.set()
            self.assertTrue(go.wait(20))
            if len(calls) == 1:
                raise RuntimeError('speech service gone')
            return {'text': 'Words.', 'language': 'en'}
        self.app.wear_transcriber = slow
        send = lambda seq=0: self.act('wear_meeting_chunk', {'session_id': 'sess_12345678', 'seq': seq, 'data': wav_b64(2.0)})
        def twice():
            started.clear(), go.clear()
            repeat_waits, result = threading.Event(), wear.Future.result
            def waits(future, timeout=None):
                repeat_waits.set()
                return result(future, timeout)
            with patch.object(wear.Future, 'result', waits), ThreadPoolExecutor(2) as pool:
                first = pool.submit(send)
                self.assertTrue(started.wait(20))
                again = pool.submit(send)
                self.assertTrue(repeat_waits.wait(20))
                self.assertFalse(self.app._wear_lock.locked())  # another piece isn't held up meanwhile
                go.set()
                return [f.exception(20) or result(f) for f in (first, again)]
        first, again = twice()  # both hear the error, and nothing of it stays
        self.assertEqual((str(first), str(again), len(calls)), ('speech service gone',) * 2 + (1,))
        self.assertEqual(self.app._wear_hearing, {})
        first, again = twice()
        self.assertEqual((first['text'], again['text'], again['duplicate'], len(calls)), ('Words.', 'Words.', True, 2))
        self.assertNotIn('duplicate', first)
        self.assertTrue(send()['duplicate'])
        self.assertEqual((len(calls), self.app._wear_hearing), (2, {}))

    def test_unmatched_meeting_recording_and_restart_segments_still_save_notes_and_transcript(self):
        self.app.notes_model = lambda config, prompt: NOTES
        # Simulate a service restart before finish: phone passes back confirmed segments
        done = self.act('wear_meeting_finish', {
            'session_id': 'sess_unmatched1',
            'started_at': '2026-12-07T16:00:00+00:00',
            'ended_at': '2026-12-07T16:20:00+00:00',
            'segments': [{'seq': 0, 'text': 'Ad hoc chat about Q1 launch.', 'seconds': 30.0}],
        })
        self.assertTrue(done['ok'])
        self.assertFalse(done['matched'])
        self.assertTrue(done['writing_notes'])
        thread = getattr(self.app, '_wear_notes_thread', None)
        if thread:
            thread.join(10)
        with self.store.connect() as db:
            tr = db.execute("SELECT kind,body,version,analyzed_version FROM events WHERE source_id='wear:sess_unmatched1:transcript'").fetchone()
            nt = db.execute("SELECT kind,body,version,analyzed_version FROM events WHERE source_id='wear:sess_unmatched1:notes'").fetchone()
        self.assertEqual(tr['kind'], meeting_notes.TRANSCRIPT)
        self.assertIn('Ad hoc chat about Q1 launch.', tr['body'])
        self.assertLess(tr['analyzed_version'], tr['version'])
        self.assertEqual(nt['kind'], meeting_notes.NOTES)
        self.assertEqual(nt['body'], NOTES)
        self.assertLess(nt['analyzed_version'], nt['version'])

    def test_unmatched_recording_notes_get_a_to_do_that_opens_them_and_say_notes_ready(self):
        """The owner recorded it: a step nobody took on is theirs, by name, in the shared notes prompt. Once the notes
        are written a to-do points to them (its source is the notes), on the list now; its phone notification, which the
        watch shows too, says Notes ready with the recording's title. The review still reads the notes for follow-ups."""
        self.app.config['owner_name'] = 'Alex Kim'
        prompts = []
        self.app.notes_model = lambda config, prompt: (prompts.append(prompt), NOTES)[1]
        self.act('wear_meeting_finish', {'session_id': 'sess_ready123', 'started_at': '2026-12-07T16:00:00+00:00',
                                         'ended_at': '2026-12-07T16:20:00+00:00',
                                         'segments': [{'seq': 0, 'text': 'I will research it. You should do that.', 'seconds': 30.0}]})
        self.app._wear_notes_thread.join(10)
        self.assertIn('Alex Kim recorded this meeting and was in it', prompts[0])
        self.assertIn('"Alex Kim" as its who, never "Unassigned"', prompts[0])
        with self.store.connect() as db:
            notes = db.execute("SELECT id,version,analyzed_version FROM events WHERE source_id='wear:sess_ready123:notes'").fetchone()
            card = db.execute('SELECT * FROM suggestions').fetchone()
        self.assertEqual(card['title'], 'Notes from your 16:00 recording')
        self.assertEqual(json.loads(card['event_ids']), [notes['id']])
        self.assertEqual(card['body'], 'Reviewed Q1 hiring.')
        self.assertEqual((card['status'], card['owner_step'], card['deliver_after']), ('pending', 1, None))
        self.assertEqual(card['source_line'], 'Source: meeting notes · Mon, Dec 7')  # it opens the notes
        self.assertLess(notes['analyzed_version'], notes['version'])  # the review makes the follow-ups from them
        self.assertIn(card['id'], [t['id'] for t in self.act('wear_todos', {})['todos']])
        from machine.delivery import push
        notice = push.app_notice(self.store, self.app.config, card['id'], 'new', version=2)
        self.assertEqual((notice['title'], notice['body']), ('Notes ready: Recorded meeting (Dec 07, 16:00)', 'Reviewed Q1 hiring.'))
        # Written again (the same session asked twice): still one to-do
        self.app.wear_notes_ready(notes['id'], 'Notes from your 16:00 recording')
        with self.store.connect() as db:
            self.assertEqual(db.execute('SELECT COUNT(*) FROM suggestions').fetchone()[0], 1)

    def test_matched_recording_notes_join_the_meetings_open_to_do_or_get_their_own(self):
        guests = [{'email': 'owner@acme.example', 'self': True}, {'email': 'sam@acme.example', 'displayName': 'Sam Lee'}]
        self.store.commit_page('cal', {}, [
            a.calendar_event(CAL, raw_event('ev1', 'Hiring sync', '2026-12-07T14:00:00+00:00', '2026-12-07T15:00:00+00:00', attendees=guests), 'UTC'),
            a.calendar_event(CAL, raw_event('ev2', 'Pricing review', '2026-12-07T11:00:00+00:00', '2026-12-07T12:00:00+00:00', attendees=guests), 'UTC')])
        # Hiring sync already has a to-do from Zoom's transcript of it
        self.store.commit_page('cal', {}, [
            {'account_id': 'cal', 'source_id': 'transcript:1', 'kind': 'zoom.transcript', 'occurred_at': '2026-12-07T14:01:00+00:00',
             'title': 'Hiring sync', 'body': 'Sam: I will post the job.',
             'metadata': {'start_at': '2026-12-07T14:01:00+00:00', 'end_at': '2026-12-07T14:58:00+00:00'}, 'deleted': False}])
        with self.store.connect() as db:
            ids = {r['source_id']: r['id'] for r in db.execute('SELECT id,source_id FROM events')}
        early = self.store.suggest('k:post', 'Post the backend job', 'Agreed in the hiring sync.', [ids['transcript:1']], match=True)
        prompts = []
        self.app.notes_model = lambda config, prompt: (prompts.append(prompt), NOTES)[1]
        self.app.config['owner_name'] = 'Alex Kim'
        segments = [{'seq': 0, 'text': 'Who posts the job?', 'seconds': 30.0}]
        for sid, start, end in (('sess_hiring12', '2026-12-07T14:05:00+00:00', '2026-12-07T14:40:00+00:00'),
                                ('sess_pricing1', '2026-12-07T11:05:00+00:00', '2026-12-07T11:40:00+00:00')):
            self.assertTrue(self.act('wear_meeting_finish', {'session_id': sid, 'started_at': start, 'ended_at': end, 'segments': segments})['matched'])
            self.app._meeting_write_thread and self.app._meeting_write_thread.join(10)
        self.assertTrue(all('"Alex Kim" as its who' in p for p in prompts) and len(prompts) == 2)
        with self.store.connect() as db:
            notes = {r['source_id']: r['id'] for r in db.execute("SELECT id,source_id FROM events WHERE kind='meeting.notes'")}
            cards = {r['id']: r for r in db.execute('SELECT * FROM suggestions')}
            via = meeting_notes.read(db, ids['ev1'], 0, 100)['transcript']['via']
        self.assertEqual(via, 'wear')
        self.assertEqual(len(cards), 2)
        # Hiring sync's notes joined its open to-do quietly, as the same meeting's record
        self.assertIn(notes[f"machine-notes:{ids['ev1']}"], json.loads(cards[early['id']]['event_ids']))
        self.assertEqual(cards[early['id']]['title'], 'Post the backend job')
        # Pricing review had none: a to-do of its own that opens them
        own = next(c for i, c in cards.items() if i != early['id'])
        self.assertEqual((own['title'], json.loads(own['event_ids'])), ('Notes from Pricing review', [notes[f"machine-notes:{ids['ev2']}"]]))

    def test_a_desktop_recording_lands_as_a_watch_one_on_the_meeting_it_was_offered_for(self):
        self.store.commit_page('cal', {}, [
            a.calendar_event(CAL, raw_event('one', 'Planning', '2026-12-07T12:00:00+00:00', '2026-12-07T13:00:00+00:00'), 'UTC'),
            a.calendar_event(CAL, raw_event('two', 'Review', '2026-12-07T12:30:00+00:00', '2026-12-07T13:30:00+00:00'), 'UTC')])
        with self.store.connect() as db:
            ids = {r['source_id']: r['id'] for r in db.execute('SELECT id,source_id FROM events')}
        prompts = []
        self.app.notes_model = None
        self.app.config['owner_name'] = 'Alex Kim'
        segments = [{'seq': 0, 'text': 'Who posts the job?', 'seconds': 30.0}]
        both ={'started_at': '2026-12-07T12:35:00+00:00', 'ended_at': '2026-12-07T12:55:00+00:00', 'segments': segments}
        # Two meetings overlap it: time alone doesn't say which, the meeting the desktop app offered it for does
        self.assertFalse(self.act('wear_meeting_finish', {'session_id': 'sess_watch01', **both})['matched'])
        far = {**both, 'started_at': '2026-12-07T15:00:00+00:00', 'ended_at': '2026-12-07T15:20:00+00:00'}
        self.assertFalse(self.act('wear_meeting_finish', {'session_id': 'sess_late001', 'event_id': ids['two'], 'via': 'phone', **far})['matched'])  # an offer kept past its meeting
        for bad in ('7', True, None, 99999):  # not a meeting's id: time alone, as before
            self.assertFalse(self.act('wear_meeting_finish', {'session_id': 'sess_bad0001', 'event_id': bad, 'via': 'desktop', **both})['matched'])
        self.app.notes_model = lambda config, prompt: (prompts.append(prompt), NOTES)[1]
        done =self.act('wear_meeting_finish', {'session_id': 'sess_desk001', 'event_id': ids['two'], 'via': 'desktop', **both})
        self.assertEqual((done['matched'], done['event_id'], done['title']), (True, ids['two'], 'Review'))
        self.app._meeting_write_thread and self.app._meeting_write_thread.join(10)
        with self.store.connect() as db:
            found = meeting_notes.read(db, ids['two'], 0, meeting_notes.MAX_CHARS)
            card = db.execute('SELECT title FROM suggestions').fetchone()
            unmatched = db.execute("SELECT metadata FROM events WHERE source_id='desktop:sess_bad0001:transcript'").fetchone()
        self.assertEqual((found['transcript']['via'], found['machine']['notes']['text']), ('desktop', NOTES))
        self.assertTrue(any('"Alex Kim" as its who' in p for p in prompts))  # the owner recorded it: a step nobody took is theirs
        self.assertEqual(card['title'], 'Notes from Review')
        self.assertEqual(json.loads(unmatched['metadata'])['via'], 'desktop')
        # The phone app's recording is kept as the phone's; anything else in via is the watch, as before
        self.app.notes_model = None
        for session, via in (('sess_phone01', 'phone'), ('sess_other01', 'pager')):
            self.act('wear_meeting_finish', {'session_id': session, 'via': via, 'started_at': '2026-12-07T18:00:00+00:00',
                                             'ended_at': '2026-12-07T18:10:00+00:00', 'segments': segments})
        with self.store.connect() as db:
            self.assertIsNotNone(db.execute("SELECT 1 FROM events WHERE source_id='phone:sess_phone01:transcript'").fetchone())
            self.assertIsNotNone(db.execute("SELECT 1 FROM events WHERE source_id='wear:sess_other01:transcript'").fetchone())

    def test_a_finish_sent_again_after_a_lost_answer_adds_nothing(self):
        """The phone, the watch and the desktop app send the same finish again when its answer got lost: one transcript,
        one set of notes and one to-do for it, on a meeting or on its own."""
        self.store.commit_page('cal', {}, [
            a.calendar_event(CAL, raw_event('ev1', 'Hiring sync', '2026-12-07T14:00:00+00:00', '2026-12-07T15:00:00+00:00'), 'UTC')])
        runs = []
        self.app.notes_model = lambda config, prompt: (runs.append(prompt), NOTES)[1]

        def finish(session, text, hour, **more):
            done = self.act('wear_meeting_finish', {'session_id': session, 'started_at': f'2026-12-07T{hour}:05:00+00:00', 'ended_at': f'2026-12-07T{hour}:20:00+00:00',
                                                    'segments': [{'seq': 0, 'text': text, 'seconds': 30.0}], **more})
            for name in ('_meeting_write_thread', '_wear_notes_thread'):
                thread = getattr(self.app, name, None)
                thread and thread.join(10)
            return done

        def bodies():
            with self.store.connect() as db:
                return [(r['body'], r['version']) for r in db.execute("SELECT body,version FROM events WHERE kind='meeting.transcript' ORDER BY id")]
        for via in ('phone', 'wear', 'desktop'):
            with self.subTest(via=via, on='its meeting'):
                before = len(runs)
                first = finish(f'sess_{via}_on1', f'Said on the {via}.', 14, via=via)
                self.assertTrue(first['matched'])
                kept = bodies()
                for _ in range(2):
                    self.assertEqual(finish(f'sess_{via}_on1', f'Said on the {via}.', 14, via=via)['event_id'], first['event_id'])
                self.assertEqual(bodies(), kept)
                self.assertEqual(kept[0][0].count(f'Said on the {via}.'), 1)
                self.assertEqual(len(runs), before + 1)
        # a second recording of the same meeting is still added, also when it says the same
        finish('sess_second_1', 'Said on the phone.', 14, via='phone')
        self.assertEqual(bodies()[0][0].count('Said on the phone.'), 2)
        for via in ('phone', 'wear', 'desktop'):
            with self.subTest(via=via, on='its own'):
                before = len(runs)
                self.assertFalse(finish(f'sess_{via}_own', 'Hallway talk.', 17, via=via)['matched'])
                kept = bodies()
                self.assertEqual(kept[-1][1], 1)
                finish(f'sess_{via}_own', 'Hallway talk.', 17, via=via)
                self.assertEqual(bodies(), kept)
                self.assertEqual(len(runs), before + 1)
        # its meeting reached the calendar between the two asks: still the one recording
        self.store.commit_page('cal', {}, [
            a.calendar_event(CAL, raw_event('ev2', 'Late sync', '2026-12-07T17:00:00+00:00', '2026-12-07T17:30:00+00:00'), 'UTC')])
        kept = bodies()
        finish('sess_phone_own', 'Hallway talk.', 17, via='phone')
        self.assertEqual(bodies(), kept)

    def test_a_finish_sent_again_writes_the_notes_a_restart_cut_off(self):
        self.app.notes_model = lambda config, prompt: ''
        again = {'session_id': 'sess_cutoff01', 'started_at': '2026-12-07T17:05:00+00:00', 'ended_at': '2026-12-07T17:20:00+00:00',
                 'segments': [{'seq': 0, 'text': 'Hallway talk.', 'seconds': 30.0}]}
        self.act('wear_meeting_finish', again)
        self.app._wear_notes_thread.join(10)
        self.app.notes_model = lambda config, prompt: NOTES
        self.act('wear_meeting_finish', again)
        self.app._wear_notes_thread.join(10)
        with self.store.connect() as db:
            self.assertEqual(db.execute("SELECT body FROM events WHERE source_id='wear:sess_cutoff01:notes'").fetchone()['body'], NOTES)

    def test_notes_a_usage_limit_or_a_failed_turn_cut_off_are_written_later(self):
        def off(config, prompt):
            raise OSError
        paused = {'on': True}
        self.app.background_pause = lambda **k: {'until': time.time() + 60} if paused['on'] else None
        self.app.notes_model = off
        self.act('wear_meeting_finish', {'session_id': 'sess_limit001', 'started_at': '2026-12-07T13:05:00+00:00', 'ended_at': '2026-12-07T13:20:00+00:00',
                                         'segments': [{'seq': 0, 'text': 'Hallway talk.', 'seconds': 30.0}]})
        self.app._wear_notes_thread.join(10)
        self.app.meeting_notes_step(every=0)         # the limit still holds
        with self.store.connect() as db:
            self.assertEqual(db.execute("SELECT COUNT(*) FROM meeting_writes WHERE status='left'").fetchone()[0], 0)
        paused['on'], runs = False, []
        self.app.notes_model = lambda config, prompt: (runs.append(prompt), NOTES)[1]
        for _ in range(2):                           # written once
            self.app.meeting_notes_step(every=0)
            self.app._wear_notes_thread.join(10)
        self.assertEqual(len(runs), 1)
        self.assertIn('Hallway talk.', runs[0])
        with self.store.connect() as db:
            self.assertEqual(db.execute("SELECT body FROM events WHERE source_id='wear:sess_limit001:notes'").fetchone()['body'], NOTES)
            self.assertEqual([r['title'] for r in db.execute('SELECT title FROM suggestions')], ['Notes from your 13:05 recording'])

    def test_a_recording_with_nothing_to_note_or_that_keeps_failing_is_left_alone(self):
        for session, reply in (('sess_nothing1', ''), ('sess_failing1', OSError())):
            with self.subTest(session):
                runs = []

                def model(config, prompt):
                    runs.append(prompt)
                    if reply:
                        raise reply
                    return reply
                self.app.notes_model = model
                self.act('wear_meeting_finish', {'session_id': session, 'started_at': '2026-12-07T13:05:00+00:00', 'ended_at': '2026-12-07T13:20:00+00:00',
                                                 'segments': [{'seq': 0, 'text': 'Hm.', 'seconds': 3.0}]})
                for _ in range(5):
                    self.app._wear_notes_thread.join(10)
                    self.app.meeting_notes_step(every=0)
                self.app._wear_notes_thread.join(10)
                self.assertEqual(len(runs), 1 if reply == '' else wear.NOTES_TRIES)

    def test_a_listen_conversations_notes_are_written_later_too(self):
        self.app.config['wear_listen_all_day'] = True
        first, works, prompts = 'listen_1111111111111111', {'on': False}, []

        def model(config, prompt):
            if not works['on']:
                raise OSError
            prompts.append(prompt)
            return NOTES
        self.app.notes_model = model
        scan = lambda: (self.app.meeting_notes_step(every=0), self.app._wear_notes_thread.join(10))
        self.listen_piece(first, 'First part of the talk.', '2026-12-07T12:01:00+00:00', '2026-12-07T12:11:00+00:00')
        works['on'] = True
        scan(), scan()
        self.assertEqual(len(prompts), 1)
        works['on'] = False                          # the conversation went on, and the turn for all of it failed
        self.listen_piece('listen_2222222222222222', 'Second part of the talk.', '2026-12-07T12:12:00+00:00', '2026-12-07T12:22:00+00:00')
        works['on'] = True
        self.app.background_pause = lambda **k: None if k.get('owner') else {'until': time.time() + 60}
        scan()
        self.assertEqual(len(prompts), 1)            # the budget holds what was heard in passing
        self.app.background_pause = lambda **k: None
        scan(), scan()
        self.assertEqual(len(prompts), 2)
        self.assertIn('Second part of the talk.', prompts[1])
        with self.store.connect() as db:
            notes = db.execute("SELECT metadata FROM events WHERE source_id=?", (f'wear:{first}:notes',)).fetchone()
            self.assertEqual(json.loads(notes['metadata'])['end_at'], '2026-12-07T12:22:00+00:00')
            self.assertEqual(db.execute('SELECT COUNT(*) FROM suggestions').fetchone()[0], 0)

    def test_notes_from_anywhere_else_keep_unassigned(self):
        from machine.briefings import writer as meeting_writer
        plain = meeting_writer.notes_prompt({'title': 'Sync', 'start': '2026-12-07', 'attendees': []}, 30, 'text', 'en')
        self.assertNotIn('recorded this meeting', plain)
        self.assertIn('"Unassigned" when nobody took it', plain)
        nameless = meeting_writer.part_prompt({'title': 'Sync', 'start': '2026-12-07', 'recorded_by': ''}, 30, 'text', 1, 2, 'en')
        self.assertIn('The owner recorded this meeting and was in it', nameless)
        self.assertIn('"Me" as its who', nameless)
        self.assertEqual(meeting_writer.summary('## Summary\nWe met.\n\n## Decisions\n- None'), 'We met.')

    def test_listen_all_day_is_the_owners_own_experiment_off_by_default(self):
        """Only config.json turns it on; then the watch hears of it, and its pieces go the meeting recordings' way."""
        self.app.wear_transcriber = lambda f, s, l: {'text': 'Lunch talk about the Q1 launch.', 'language': 'en'}
        self.assertNotIn('listen', self.act('wear_todos', {}))
        piece = {'session_id': 'listen_0123456789abcdef', 'seq': 0, 'data': wav_b64(2.0)}
        with self.assertRaisesRegex(ValueError, 'off on this Machine'):
            self.act('wear_meeting_chunk', piece)
        with self.assertRaisesRegex(ValueError, 'off on this Machine'):
            self.act('wear_meeting_finish', {'session_id': piece['session_id']})
        self.app.config['wear_listen_all_day'] = 'yes'  # only true itself turns it on
        self.assertNotIn('listen', self.act('wear_todos', {}))
        self.app.config['wear_listen_all_day'] = True
        self.assertIs(self.act('wear_todos', {})['listen'], True)
        self.assertTrue(self.act('wear_meeting_chunk', piece)['ok'])
        self.app.notes_model = lambda config, prompt: NOTES
        done = self.act('wear_meeting_finish', {'session_id': piece['session_id'], 'started_at': '2026-12-07T12:00:00+00:00',
                                                'ended_at': '2026-12-07T12:05:00+00:00'})
        self.assertTrue(done['ok'] and done['writing_notes'])
        thread = getattr(self.app, '_wear_notes_thread', None)
        if thread:
            thread.join(10)
        with self.store.connect() as db:
            tr = db.execute(f"SELECT body FROM events WHERE source_id='wear:{piece['session_id']}:transcript'").fetchone()
        self.assertIn('Lunch talk about the Q1 launch.', tr['body'])

    def listen_piece(self, session_id, text, start, end):
        done = self.act('wear_meeting_finish', {'session_id': session_id, 'started_at': start, 'ended_at': end,
                                                'segments': [{'seq': 0, 'text': text, 'seconds': 30.0}]})
        thread = getattr(self.app, '_wear_notes_thread', None)
        thread and thread.join(10)
        return done

    def test_a_listen_piece_is_kept_quietly_with_no_to_do_of_its_own(self):
        """Listen all day hears in passing; it isn't a recording the owner chose: its transcript and notes are kept as
        signals for the review, Graph and search, but no "Notes from your recording" to-do points to them."""
        self.app.config['wear_listen_all_day'] = True
        self.app.notes_model = lambda config, prompt: NOTES
        done = self.listen_piece('listen_aaaaaaaaaaaaaaaa', 'Chat about a warm place for a trip.', '2026-12-07T12:00:00+00:00', '2026-12-07T12:10:00+00:00')
        self.assertTrue(done['ok'] and done['writing_notes'])
        self.assertEqual(done['title'], 'Conversation (Dec 07, 12:00)')
        with self.store.connect() as db:
            rows = db.execute("SELECT kind,version,analyzed_version FROM events WHERE source_id LIKE 'wear:listen_aaaaaaaaaaaaaaaa:%'").fetchall()
            self.assertEqual(db.execute('SELECT COUNT(*) FROM suggestions').fetchone()[0], 0)
        self.assertEqual(sorted(r['kind'] for r in rows), [meeting_notes.NOTES, meeting_notes.TRANSCRIPT])
        self.assertTrue(all(r['analyzed_version'] < r['version'] for r in rows))  # the review still reads them

    def test_richer_listen_notes_name_a_conversation_by_what_it_was_about(self):
        """listen_richer_notes: a conversation with no meeting gets a short title from its notes in place of
        "Conversation (...)", keeping the time; off, or with no title in the answer, the plain title stays."""
        self.app.config.update(wear_listen_all_day=True, listen_richer_notes=True)
        prompts, answer = [], '{"summary": "Talked about a trip.", "title": "Winter trip plans"}'
        self.app.notes_model = lambda config, prompt: (prompts.append(prompt), answer)[1]
        self.listen_piece('listen_cccccccccccccccc', 'Chat about a warm place for a trip.', '2026-12-07T12:00:00+00:00', '2026-12-07T12:10:00+00:00')
        self.assertIn('"title": what the conversation was about', prompts[-1])
        self.app.config['listen_richer_notes'] = False
        self.listen_piece('listen_dddddddddddddddd', 'Chat about dinner.', '2026-12-07T14:00:00+00:00', '2026-12-07T14:10:00+00:00')
        self.assertNotIn('"title"', prompts[-1])
        with self.store.connect() as db:
            titles = dict(db.execute("SELECT source_id,title FROM events WHERE source_id LIKE 'wear:listen_%:notes'").fetchall())
        self.assertEqual(titles, {'wear:listen_cccccccccccccccc:notes': 'Winter trip plans (Dec 07, 12:00)',
                                  'wear:listen_dddddddddddddddd:notes': 'Conversation (Dec 07, 14:00)'})

    def test_back_to_back_listen_pieces_are_one_conversation(self):
        """The watch cuts a piece at its 10 minutes: one that starts within a few minutes of the last one's end joins
        its conversation (one transcript, one note, the time running on); a later one starts its own."""
        self.app.config['wear_listen_all_day'] = True
        prompts = []
        self.app.notes_model = lambda config, prompt: (prompts.append(prompt), NOTES)[1]
        first = 'listen_1111111111111111'
        self.listen_piece(first, 'First part of the talk.', '2026-12-07T15:01:00+00:00', '2026-12-07T15:11:00+00:00')
        joined = self.listen_piece('listen_2222222222222222', 'Second part of the talk.', '2026-12-07T15:12:00+00:00', '2026-12-07T15:22:00+00:00')
        self.assertEqual(joined['title'], 'Conversation (Dec 07, 15:01)')
        # The phone asking again after a lost answer adds nothing twice
        self.listen_piece('listen_2222222222222222', 'Second part of the talk.', '2026-12-07T15:12:00+00:00', '2026-12-07T15:22:00+00:00')
        self.listen_piece('listen_3333333333333333', 'Another talk later.', '2026-12-07T15:40:00+00:00', '2026-12-07T15:45:00+00:00')
        with self.store.connect() as db:
            rows = {r['source_id']: r for r in db.execute("SELECT source_id,body,metadata FROM events WHERE source_id LIKE 'wear:listen%'")}
            self.assertEqual(db.execute('SELECT COUNT(*) FROM suggestions').fetchone()[0], 0)
        self.assertEqual(sorted(rows), [f'wear:{first}:notes', f'wear:{first}:transcript',
                                        'wear:listen_3333333333333333:notes', 'wear:listen_3333333333333333:transcript'])
        talk = rows[f'wear:{first}:transcript']
        self.assertEqual(talk['body'], '[00:00] First part of the talk.\n\n[11:00] Second part of the talk.')
        meta = json.loads(talk['metadata'])
        self.assertEqual((meta['start_at'], meta['end_at'], meta['duration_seconds']), ('2026-12-07T15:01:00+00:00', '2026-12-07T15:22:00+00:00', 60))
        self.assertIn('Second part of the talk.', prompts[1])  # its note is written again from the whole conversation
        self.assertIn('First part of the talk.', prompts[1])

    def test_a_promise_in_a_listen_conversation_becomes_one_normal_to_do_with_it_as_evidence(self):
        """Only a real follow-up becomes a to-do, the way any signal's does: the review reads the conversation (still
        unreviewed) and makes it, with the conversation as its evidence; no summary to-do comes next to it."""
        self.app.config['wear_listen_all_day'] = True
        self.app.notes_model = lambda config, prompt: '## Summary\n\nTalked about the deck.\n\n## Action items\n\n- **Me**: send Sam the deck tomorrow'
        self.listen_piece('listen_4444444444444444', 'I will send you the deck tomorrow, Sam.', '2026-12-07T13:00:00+00:00', '2026-12-07T13:05:00+00:00')
        with self.store.connect() as db:
            notes = db.execute("SELECT id,version,analyzed_version FROM events WHERE source_id='wear:listen_4444444444444444:notes'").fetchone()
        self.assertLess(notes['analyzed_version'], notes['version'])
        made = self.store.suggest('promise:deck', 'Send Sam the deck', 'Promised in a conversation.', [notes['id']], match=True)  # the review's
        with self.store.connect() as db:
            cards = db.execute('SELECT id,title,event_ids,owner_step FROM suggestions').fetchall()
        self.assertEqual([(c['id'], c['title'], json.loads(c['event_ids'])) for c in cards], [(made['id'], 'Send Sam the deck', [notes['id']])])

    def test_a_listen_conversation_gives_the_owner_only_steps_they_clearly_took(self):
        """Heard in passing, not a recording the owner chose: a step nobody took on stays Unassigned in its notes (so the
        review makes no weak to-do of it); only one the owner clearly took or was clearly asked is theirs. A recording
        they chose keeps "a step nobody took is theirs"."""
        self.app.config['wear_listen_all_day'] = True
        self.app.config['owner_name'] = 'Alex Kim'
        prompts = []
        self.app.notes_model = lambda config, prompt: (prompts.append(prompt), NOTES)[1]
        talk = 'Someone should fix the gate one day. Alex, can you send me the photos tonight? Sure, I will.'
        for session in ('listen_5555555555555555', 'sess_chosen01'):
            self.act('wear_meeting_finish', {'session_id': session, 'started_at': '2026-12-07T19:00:00+00:00', 'ended_at': '2026-12-07T19:05:00+00:00',
                                             'segments': [{'seq': 0, 'text': talk, 'seconds': 30.0}]})
            self.app._wear_notes_thread.join(10)
        heard, chosen = prompts
        self.assertIn(talk, heard)
        self.assertIn('only when they clearly took it on or were clearly asked to do it', heard)
        self.assertIn('One nobody took on is "Unassigned"', heard)
        self.assertNotIn('never "Unassigned"', heard)
        self.assertIn('Alex Kim recorded this meeting and was in it', chosen)
        self.assertIn('"Alex Kim" as its who, never "Unassigned"', chosen)

    def test_richer_listen_notes_join_only_meetings_the_owner_is_going_to_and_wait_for_the_meeting_app(self):
        """listen_richer_notes: a piece joins a meeting only when the owner is going to it (never a declined one, a
        colleague's on a shared calendar, or a focus block, which also no longer make the real one ambiguous); the
        meeting app's own transcript is what its notes are written from; the notes wait for the meeting's end; the
        pieces' times run from the meeting's start and a piece sent twice is kept once."""
        self.app.config.update(wear_listen_all_day=True, listen_richer_notes=True)
        me, sam = {'email': 'owner@acme.example', 'self': True}, {'email': 'sam@acme.example', 'displayName': 'Sam Lee'}
        shared = {'id': 'team', 'boundary': 'work:acme.example', 'service': 'calendar', 'email': 'owner@acme.example', 'calendar_id': 'kim@acme.example'}
        meet = {'id': 'google-meet', 'service': 'google_meet', 'boundary': 'work:acme.example'}
        self.app.config['accounts'] += [shared, meet]
        ev = lambda acc, sid, title, s, e, **x: a.calendar_event(acc, raw_event(sid, title, f'2026-12-07T{s}:00+00:00', f'2026-12-07T{e}:00+00:00', **x), 'UTC')
        self.store.commit_page('cal', {}, [
            ev(CAL, 'skipped', 'All-hands', '09:00', '10:30', attendees=[{**me, 'responseStatus': 'declined'}, sam]),
            ev(CAL, 'roadmap', 'Roadmap', '10:00', '10:30', attendees=[me, sam]),
            ev(CAL, 'client', 'Client call', '14:00', '15:00', attendees=[me, sam]),
            ev(CAL, 'focus', 'Focus time', '16:00', '18:00', eventType='focusTime')])
        self.store.commit_page('team', {}, [ev(shared, 'colleague', 'Lunch meeting', '11:00', '12:00', attendees=[{'email': 'kim@acme.example', 'self': True}])])
        starts = []
        self.app.notes_model = lambda config, prompt: NOTES
        with patch.object(a.meeting_writer, 'start', side_effect=lambda *x, **k: starts.append(x[1])):
            kitchen = self.listen_piece('listen_b000000000000001', 'Coffee in the kitchen.', '2026-12-07T09:10:00+00:00', '2026-12-07T09:14:00+00:00')
            roadmap = self.listen_piece('listen_b000000000000002', 'The roadmap.', '2026-12-07T10:05:00+00:00', '2026-12-07T10:15:00+00:00')
            lunch = self.listen_piece('listen_b000000000000003', 'A neighbor at lunch.', '2026-12-07T11:20:00+00:00', '2026-12-07T11:25:00+00:00')
            for _ in range(2):  # the phone asking again after a lost answer
                client = self.listen_piece('listen_b000000000000004', 'Pricing first.', '2026-12-07T14:05:00+00:00', '2026-12-07T14:15:00+00:00')
            focus = self.listen_piece('listen_b000000000000006', 'A call home.', '2026-12-07T16:30:00+00:00', '2026-12-07T16:35:00+00:00')
        self.assertEqual([kitchen['matched'], roadmap['title'], lunch['matched'], client['title'], focus['matched']],
                         [False, 'Roadmap', False, 'Client call', False])
        self.assertEqual(starts, [])  # the notes scan writes them once the meeting is over (meeting_writer.due)
        span = {'start_at': '2026-12-07T14:00:00+00:00', 'end_at': '2026-12-07T15:00:00+00:00', 'truncated': False}
        self.store.commit_page('google-meet', {}, [{'account_id': 'google-meet', 'source_id': 'b' * 64, 'kind': 'google_meet.transcript',
                                                    'occurred_at': '2026-12-07T14:00:00+00:00', 'title': 'Meeting transcript',
                                                    'body': '[00:01] Sam Lee: Shall we start?', 'metadata': span, 'deleted': False}])
        with self.store.connect() as db:
            heard = meeting_notes.added(db, meeting_notes.meeting(db, client['event_id']), meeting_notes.TRANSCRIPT)
            self.assertEqual(heard['body'], '[05:00] Pricing first.')
            self.assertEqual(a.meeting_writer.source(db, client['event_id'])[1], '[00:01] Sam Lee: Shall we start?')
            self.assertEqual(a.meeting_writer.source(db, roadmap['event_id'])[0].get('heard'), True)  # its steps: only ones clearly taken
            self.assertEqual(a.meeting_writer.due(db, dt.datetime(2026, 12, 7, 15, 30, tzinfo=dt.timezone.utc), ['cal']),
                             [client['event_id'], roadmap['event_id']])
        self.assertIsNone(getattr(self.app, '_meeting_write_thread', None))  # nothing to write yet: no writer started
        self.app.config['listen_richer_notes'] = False  # off: as before, the declined meeting takes it
        self.assertTrue(self.listen_piece('listen_b000000000000005', 'Coffee again.', '2026-12-07T09:15:00+00:00', '2026-12-07T09:18:00+00:00')['matched'])
        thread = getattr(self.app, '_meeting_write_thread', None)
        thread and thread.join(10)

    def test_meeting_chunk_validation_and_http_upload_headers(self):
        with self.assertRaises(ValueError):
            self.act('wear_meeting_chunk', {'session_id': 'bad', 'seq': 0, 'data': wav_b64(1.0)})
        with self.assertRaisesRegex(ValueError, '2 hours'):
            self.act('wear_meeting_chunk', {'session_id': 'sess_limit123', 'seq': 300, 'data': wav_b64(1.0)})
        with self.assertRaisesRegex(ValueError, 'couldn’t be read'):
            self.act('wear_meeting_chunk', {'session_id': 'sess_badwav12', 'seq': 0, 'data': base64.b64encode(b'not a wav').decode()})

        # Trailing micro-chunk (< 0.3s) succeeds cleanly without calling transcriber
        called = []
        self.app.wear_transcriber = lambda f, s, l: (called.append(1), {'text': 'x'})[1]
        tiny = self.act('wear_meeting_chunk', {'session_id': 'sess_tiny1234', 'seq': 0, 'data': wav_b64(0.1)})
        self.assertTrue(tiny['ok'])
        self.assertEqual(tiny['text'], '')
        self.assertEqual(called, [])

        # HTTP POST /api/action with X-Upload: voice accepts wear_meeting_chunk
        port = served.serve(self)
        headers = {'Host': 'machine.example:8443', 'Tailscale-User-Login': 'owner@acme.example',
                   'Origin': 'https://machine.example:8443'}
        conn = http.client.HTTPConnection('127.0.0.1', port, timeout=10)
        conn.request('GET', '/api/session', headers=headers)
        csrf = json.loads(conn.getresponse().read())['csrf']
        body = json.dumps({'action': 'wear_meeting_chunk', 'args': {'session_id': 'sess_http1234', 'seq': 0, 'data': wav_b64(2.0)}})
        conn.request('POST', '/api/action', body, {**headers, 'Content-Type': 'application/json', 'X-CSRF-Token': csrf, 'X-Upload': 'voice'})
        resp = conn.getresponse()
        data = json.loads(resp.read())
        conn.close()
        self.assertEqual(resp.status, 200)
        self.assertTrue(data['ok'])


if __name__ == '__main__':
    unittest.main()
