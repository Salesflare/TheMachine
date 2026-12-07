"""Wear OS companion app on the Machine (machine/app/wear.py): owner-only boundary, semantic Talk routing
(Chat vs new to-do without keyword lists), 'For you' to-do snapshot, and chunked meeting recording transcription
into meeting_notes + meeting_writer (matched to a calendar event when there is one). No live calls."""
import base64
import datetime as dt
import http.client
import importlib.util
import json
from pathlib import Path
import tempfile
import threading
import unittest
from unittest.mock import patch

ROOT = Path(__file__).parent.parent
spec = importlib.util.spec_from_file_location('wear_assistant', ROOT / 'assistant.py')
a = importlib.util.module_from_spec(spec)
spec.loader.exec_module(a)

import meeting_notes  # noqa: E402
import served  # noqa: E402
import timeutil  # noqa: E402
import voice_input  # noqa: E402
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

    def test_wear_talk_routes_question_to_chat_and_action_to_todo_by_meaning(self):
        self.store.commit_page('mail', {}, [{
            'account_id': 'mail', 'source_id': 'm1', 'kind': 'gmail.message',
            'occurred_at': '2026-12-07T10:00:00+00:00', 'title': 'Contract status',
            'body': 'Sam confirmed the contract is signed and sent.', 'deleted': False,
            'metadata': {'from': 'Sam <sam@acme.example>', 'thread_id': 't1'},
        }])
        prompts = []

        def model(config, prompt):
            prompts.append(prompt)
            if 'reply with one JSON object only' in prompt:
                if 'contract' in prompt.lower():
                    return json.dumps({'question': True, 'person': None, 'said_by': 'both', 'from': None, 'to': None, 'ago': None, 'about': 'contract', 'where': None, 'connections': []})
                return json.dumps({'question': False, 'person': None, 'said_by': 'both', 'from': None, 'to': None, 'ago': None, 'about': '', 'where': None, 'connections': []})
            return 'Sam confirmed the contract is signed. [1]'

        self.app.ask_model = model
        # Question -> Chat answer, using a single plan turn + one answer turn
        chat = self.act('wear_talk', {'text': 'Did Sam sign the contract?'})
        self.assertEqual(chat['kind'], 'chat')
        self.assertIn('Sam confirmed', chat['reply'])
        self.assertEqual(len(prompts), 2)
        with self.store.connect() as db:
            self.assertEqual(db.execute('SELECT COUNT(*) FROM suggestions').fetchone()[0], 0)

        # Action -> New to-do with via='wear', using only the plan turn
        prompts.clear()
        todo = self.act('wear_talk', {'text': 'Call the dentist tomorrow morning'})
        self.assertEqual(todo['kind'], 'todo')
        self.assertEqual(todo['reply'], f"Added: {todo['title']}")
        self.assertEqual(len(prompts), 1)
        with self.store.connect() as db:
            meta = json.loads(db.execute("SELECT metadata FROM events WHERE kind='owner.card'").fetchone()[0])
        self.assertEqual(meta.get('via'), 'wear')

        # Unanswered question stays chat (never silently turned into a to-do)
        def unanswered_model(config, prompt):
            if 'reply with one JSON object only' in prompt:
                return json.dumps({'question': True, 'person': None, 'said_by': 'both', 'from': None, 'to': None, 'ago': None, 'about': 'jupiter', 'where': None, 'connections': []})
            return 'NONE'

        self.app.ask_model = unanswered_model
        miss = self.act('wear_talk', {'text': 'Did anyone write about Jupiter?'})
        self.assertEqual(miss['kind'], 'chat')
        self.assertIn('found nothing', miss['reply'].lower())
        with self.store.connect() as db:
            self.assertEqual(db.execute('SELECT COUNT(*) FROM suggestions').fetchone()[0], 1)

        with self.assertRaises(ValueError):
            self.act('wear_talk', {'text': '   '})

    def test_wear_todos_returns_for_you_count_order_and_summary_without_send_or_do_it(self):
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
            self.assertEqual(set(t) - {'id', 'title', 'summary', 'due'}, set())

        # Watch decide action records surface 'wear'
        self.act('decide', {'suggestion_id': 'a' * 16, 'choice': 'complete', 'feedback': '', 'decision_id': 'wear-12345678'})
        with self.store.connect() as db:
            dec = db.execute("SELECT actor,surface FROM decisions WHERE id='wear-12345678'").fetchone()
        self.assertEqual((dec['actor'], dec['surface']), (decision_rows.OWNER, 'wear'))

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
        self.assertEqual(found['notes']['text'], NOTES)
        self.assertEqual((found['notes']['by'], found['notes']['written_from']), ('machine', 'transcript'))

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
