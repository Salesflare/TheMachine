"""WhatsApp calls (machine/sources/whatsapp.call_events): wacli's call rows as one event per call, in its chat's thread
(machine/store/conversation.py COMPANION), never a to-do; a call's own message row is no message. Synthetic rows only,
shaped like wacli's `calls list` and `messages list`."""
import datetime as dt
import hashlib
import json
from pathlib import Path
import tempfile
import unittest
from unittest.mock import patch

import machine.main as machine_main
import machine.sources.whatsapp as wa
from machine.sources.reading import SourceError

account = {'id': 'personal-whatsapp', 'identity_sha256': hashlib.sha256(b'123@s.whatsapp.net').hexdigest()}
CHAT = '32470000001@s.whatsapp.net'
NOW = dt.datetime(2026, 12, 9, 12, 0, tzinfo=dt.timezone.utc)


def call(**changes):
    raw = {'chat_jid': CHAT, 'chat_name': 'Sam Lee', 'sender_jid': CHAT, 'call_id': 'CALL-1', 'event_type': 'call_log',
           'direction': 'inbound', 'media': 'audio', 'outcome': 'connected', 'duration_secs': 19, 'timestamp': '2026-12-09T10:00:00Z'}
    raw.update(changes)
    return {k: v for k, v in raw.items() if v is not None}


def message(**changes):
    raw = {'ChatJID': CHAT, 'MsgID': 'MSG-1', 'Timestamp': '2026-12-09T09:00:00Z', 'FromMe': False, 'SenderJID': CHAT,
           'Text': 'See you at the booth', 'ChatName': 'Sam Lee'}
    raw.update(changes)
    return raw


def said(events):
    return [(e['metadata']['outcome'], e['metadata']['direction'], e['metadata']['duration_s'], e['body']) for e in events]


def dump(folder):
    """A 1:1 chat with an answered call, a missed one and one the owner made that went unanswered, as api/originals
    answers it opened on its last message, and its reply window (message_reply); tests/test_whatsapp_calls_dashboard.mjs."""
    store = machine_main.Store(Path(folder) / 'events.sqlite')
    home = {'id': 'home-wa'}
    store.commit_page('home-wa', {}, [wa.whatsapp_event(home, message()),
                                      wa.whatsapp_event(home, message(MsgID='MSG-2', FromMe=True, Text='Call you in 5', Timestamp='2026-12-09T09:55:00Z')),
                                      *wa.call_events(home, [call(), call(call_id='CALL-2', outcome='missed', duration_secs=None, timestamp='2026-12-09T10:10:00Z'),
                                                             call(call_id='CALL-3', direction='outbound', outcome='missed', duration_secs=None, timestamp='2026-12-09T10:20:00Z')], NOW),
                                      wa.whatsapp_event(home, message(MsgID='MSG-3', Text='Sorry, missed you', Timestamp='2026-12-09T10:30:00Z'))], None)
    with store.connect() as db:
        last = db.execute("SELECT id FROM events WHERE body='Sorry, missed you'").fetchone()[0]
    app = object.__new__(machine_main.App)
    app.store = store
    app.config = {'accounts': [{'id': 'home-wa', 'service': 'whatsapp', 'boundary': 'personal'}], 'database': str(Path(folder) / 'events.sqlite')}
    store.accounts = app.config['accounts']
    return json.dumps({'event_id': last, 'originals': app.originals('', last), 'around': app.message_context_quiet('', last),
                       'reply': app.action('message_reply', {'event': last}, owner_dashboard=True)})


class CallEvents(unittest.TestCase):
    def test_a_log_says_how_the_call_went(self):
        events = wa.call_events(account, [
            call(),
            call(call_id='CALL-2', outcome='missed', duration_secs=None, timestamp='2026-12-09T10:10:00Z'),
            call(call_id='CALL-3', direction='outbound', outcome='missed', duration_secs=None, timestamp='2026-12-09T10:20:00Z'),
            call(call_id='CALL-4', media='video', outcome='accepted_elsewhere', duration_secs=250, timestamp='2026-12-09T10:30:00Z'),
        ], NOW)
        self.assertEqual(said(events), [('answered', 'inbound', 19, 'Voice call, 19 s'), ('missed', 'inbound', 0, 'Missed voice call'),
                                        ('no_answer', 'outbound', 0, 'Voice call, no answer'), ('answered', 'inbound', 250, 'Video call, 4 min 10 s')])
        first = events[0]
        self.assertEqual((first['kind'], first['reviewed'], first['deleted'], first['title']), ('whatsapp.call', True, False, 'Sam Lee'))
        self.assertEqual((first['metadata']['from'], first['metadata']['chat_id'], first['metadata']['from_me']), ('Sam Lee', CHAT, False))
        self.assertEqual(events[2]['metadata']['from'], 'You')
        self.assertEqual(len({e['source_id'] for e in events}), 4)

    def test_a_call_still_going_waits(self):
        self.assertEqual(wa.call_events(account, [call(outcome='ongoing', duration_secs=None)], NOW), [])
        live = [call(call_id='L', event_type='offer', outcome=None, duration_secs=None, timestamp='2026-12-09T11:55:00Z')]
        self.assertEqual(wa.call_events(account, live, NOW), [], 'live events only: over once CALL_SETTLED has passed')

    def test_live_events_alone_read_once_settled(self):
        rows = [call(call_id='L1', event_type='offer', outcome=None, duration_secs=None, timestamp='2026-12-09T10:00:00Z'),
                call(call_id='L1', event_type='accept', direction='unknown', outcome=None, duration_secs=None, timestamp='2026-12-09T10:00:05Z'),
                call(call_id='L1', event_type='terminate', direction='unknown', outcome=None, duration_secs=None, timestamp='2026-12-09T10:01:05Z'),
                call(call_id='L2', event_type='offer', outcome=None, duration_secs=None, timestamp='2026-12-09T10:30:00Z'),
                call(call_id='L2', event_type='terminate', direction='unknown', outcome=None, duration_secs=None, timestamp='2026-12-09T10:30:20Z'),
                call(call_id='L3', event_type='terminate', direction='unknown', outcome=None, duration_secs=None, timestamp='2026-12-09T10:40:00Z')]
        self.assertEqual(said(wa.call_events(account, rows, NOW)), [('answered', 'inbound', 60, 'Voice call, 1 min'), ('missed', 'inbound', 0, 'Missed voice call')])

    def test_a_calls_log_message_and_its_live_events_are_one_call(self):
        rows = [call(call_id='LIVE-9', event_type='offer', outcome=None, duration_secs=None, timestamp='2026-12-09T10:00:00Z'),
                call(call_id='MSG-9', msg_id='MSG-9', outcome='missed', duration_secs=None, timestamp='2026-12-09T10:00:40Z')]
        events = wa.call_events(account, rows, NOW)
        self.assertEqual(said(events), [('missed', 'inbound', 0, 'Missed voice call')])
        self.assertEqual(events[0]['metadata']['call_id'], 'LIVE-9', 'the live call id: the same event whichever came first')
        alone = wa.call_events(account, rows[:1], NOW)
        self.assertEqual(alone[0]['source_id'], events[0]['source_id'])

    def test_rows_it_cant_read_are_left_out(self):
        rows = [call(chat_jid='status@broadcast'), call(chat_jid='1@newsletter'), call(call_id=''), call(timestamp='2026-12-09T10:00:00'),
                call(timestamp='later'), call(call_id='U', direction='unknown'), 'not a row', call(call_id='S', duration_secs='19')]
        self.assertEqual(said(wa.call_events(account, rows, NOW)), [('answered', 'inbound', 0, 'Voice call')])

    def test_a_calls_own_message_row_is_no_message(self):
        for text in ('WhatsApp audio call missed (12s)', 'WhatsApp video call connected (4m05s)', 'WhatsApp call', 'WhatsApp audio call offer'):
            with self.subTest(text):
                event = wa.whatsapp_event(account, message(Text='', DisplayText=text))
                self.assertTrue(event['deleted'])
        self.assertFalse(wa.whatsapp_event(account, message(Text='WhatsApp call missed (12s)'))['deleted'], 'typed by a person')


class Sync(unittest.TestCase):
    def setUp(self):
        tmp = tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        self.store = machine_main.Store(Path(tmp.name) / 'a.sqlite')

    def sync(self, messages, calls):
        src = wa.WhatsApp({}, account)
        asked = []

        def read(command):
            asked.append(command[:2])
            if command[:2] == ['calls', 'list']:
                if isinstance(calls, Exception):
                    raise calls
                return {'calls': calls}
            return {'messages': messages}
        with patch.object(src, 'profile', return_value={}), patch.object(src, 'read', side_effect=read), \
                patch('machine.sources.whatsapp.now', return_value=NOW.isoformat()):
            result = wa.sync_whatsapp(self.store, {}, account, src)
        self.assertIn(['calls', 'list'], asked)
        return result

    def rows(self):
        with self.store.connect() as db:
            return [dict(r) for r in db.execute('SELECT kind,body,deleted,analyzed_version FROM events ORDER BY occurred_at')]

    def test_calls_come_in_with_the_chat_never_as_news(self):
        self.sync([message(), message(MsgID='MSG-2', Text='', DisplayText='WhatsApp audio call missed', Timestamp='2026-12-09T10:10:00Z')],
                  [call(), call(call_id='MSG-2', msg_id='MSG-2', outcome='missed', duration_secs=None, timestamp='2026-12-09T10:10:00Z')])
        rows = self.rows()
        self.assertEqual([(r['kind'], r['body']) for r in rows if not r['deleted']],
                         [('whatsapp.message', 'See you at the booth'), ('whatsapp.call', 'Voice call, 19 s'), ('whatsapp.call', 'Missed voice call')])
        self.assertTrue(all(r['analyzed_version'] for r in rows if r['kind'] == 'whatsapp.call'), 'reviewed: never a to-do')
        self.sync([message()], [call()])  # read again: the same call
        self.assertEqual(sum(r['kind'] == 'whatsapp.call' for r in self.rows()), 2)

    def test_a_wacli_without_calls_still_brings_messages(self):
        self.sync([message()], SourceError('whatsapp_source_unavailable'))
        self.assertEqual([r['kind'] for r in self.rows()], ['whatsapp.message'])

    def test_five_minute_polls_revisit_calls_after_they_settle(self):
        began = NOW + dt.timedelta(seconds=10)
        rows = [call(event_type=kind, outcome=None, duration_secs=None, timestamp=(began + dt.timedelta(seconds=sec)).isoformat())
                for kind, sec in [('offer', 0), ('accept', 5), ('terminate', 24)]]
        src = wa.WhatsApp({}, account)
        windows = {}

        def read(command):
            if command[:2] == ['messages', 'changes']:
                return {}  # a wacli without the change feed
            start, stop = (dt.datetime.fromisoformat(command[command.index(flag) + 1]) for flag in ('--after', '--before'))
            windows[command[0]] = start
            if command[0] == 'calls':
                return {'calls': [r for r in rows if start <= dt.datetime.fromisoformat(r['timestamp']) < stop]}
            return {'messages': []}

        with patch.object(src, 'profile', return_value={}), patch.object(src, 'read', side_effect=read):
            for minutes in (0, 5, 10, 15, 20):
                at = NOW + dt.timedelta(minutes=minutes)
                with patch.object(wa, 'now', return_value=at.isoformat()):
                    wa.sync_whatsapp(self.store, {'poll_seconds': 300}, account, src)
                if minutes:
                    self.assertEqual(windows['messages'], at - dt.timedelta(minutes=6))
                if minutes == 15:
                    self.assertLessEqual(windows['calls'], began)
                saved = [(r['kind'], r['body']) for r in self.rows()]
                self.assertEqual(saved, [] if minutes < 15 else [('whatsapp.call', 'Voice call, 19 s')])

    def test_a_call_shows_in_its_chats_thread_and_never_opens_alone(self):
        self.sync([message(), message(MsgID='MSG-3', Text='Thanks for calling', Timestamp='2026-12-09T11:00:00Z')], [call()])
        with self.store.connect() as db:
            ids = {r['body']: r['id'] for r in db.execute('SELECT id,body FROM events')}
        around = self.store.message_context(None, event=ids['See you at the booth'])
        self.assertEqual([o.get('call') for o in around['after']], [{'media': 'audio', 'outcome': 'answered', 'secs': 19}, None])
        self.assertEqual(around['after'][0]['kind'], 'WhatsApp')
        self.assertNotIn('reply', around['after'][0], 'no call back from here')
        self.assertIsNone(self.store.message_context(None, event=ids['Voice call, 19 s']))
        later = self.store.message_context(None, event=ids['Thanks for calling'], before=ids['Voice call, 19 s'])
        self.assertEqual([o['body'] for o in later['before']], ['See you at the booth'], 'Show earlier pages from a call too')


if __name__ == '__main__':
    unittest.main()
