"""Quoted replies (machine/quotes.py): each chat source marks the message a reply quotes from its own field, the Store
keeps that beside the message (a reread adds it to one stored before, never a new version), and the conversation view
gets who said the quoted message and its first line, only when that message is kept in the same chat. All names and
messages are made up."""
import datetime as dt
import json
import tempfile
import unittest
from pathlib import Path

import machine.main as machine_main
from machine import quotes
from machine.sources import imessage as im
from machine.sources.signal_chats import signal_event
from machine.sources.whatsapp import whatsapp_event

WA = {'id': 'home-wa', 'name': 'personal-whatsapp'}
CHAT = '3247@s.whatsapp.net'
PERSON = '11111111-1111-4111-8111-111111111111'
OWNER = '22222222-2222-4222-8222-222222222222'


def wa(msg_id, at, text, me=False, quoted=None):
    return {'ChatJID': CHAT, 'MsgID': msg_id, 'Timestamp': f'2026-12-21T{at}:00Z', 'FromMe': me, 'SenderJID': CHAT,
            'SenderName': '' if me else 'Robin Hale', 'Text': text, 'ChatName': 'Robin Hale',
            **({'quoted_msg_id': quoted, 'quoted_sender_jid': CHAT} if quoted else {})}


class Connectors(unittest.TestCase):
    def test_whatsapp_keeps_the_message_a_reply_quotes(self):
        self.assertEqual(whatsapp_event(WA, wa('B2', '09:54', 'Yes, see you then', me=True, quoted='A1'))['metadata'][quotes.KEY], {'to': 'A1'})
        self.assertNotIn(quotes.KEY, whatsapp_event(WA, wa('A1', '09:03', 'Lunch on Friday?'))['metadata'])

    def test_signal_keeps_the_quote_by_its_author_and_time(self):
        raw = {'chat_id': PERSON, 'author': 'me', 'sent_at': 1700000005000, 'from_me': 1, 'text': 'Sure',
               'occurred_at': '2026-12-21T09:54:00+00:00', 'quote_author': PERSON, 'quote_sent_at': 1700000000000}
        self.assertEqual(signal_event({'id': 'sig'}, raw)['metadata'][quotes.KEY], {'to': f'{PERSON}:1700000000000'})
        self.assertNotIn(quotes.KEY, signal_event({'id': 'sig'}, {**raw, 'quote_author': None, 'quote_sent_at': None})['metadata'])

    def test_imessage_keeps_an_inline_replys_message(self):
        row = {'rowid': 11, 'guid': 'G-REPLY', 'text': 'On my way', 'from_me': 1, 'date': im.apple_ns(dt.datetime(2026, 12, 21, 9, 54, tzinfo=dt.timezone.utc)),
               'handle': '+15555550101', 'chat_guid': 'iMessage;-;+15555550101', 'chat_style': 45, 'members': '+15555550101',
               'service': 'iMessage', 'reply_guid': 'G-FIRST'}
        self.assertEqual(im.event_of({'id': 'imessage'}, row, {})['metadata'][quotes.KEY], {'to': 'G-FIRST'})
        self.assertNotIn(quotes.KEY, im.event_of({'id': 'imessage'}, {**row, 'reply_guid': None}, {})['metadata'])

    def test_telegram_reads_its_reply_to(self):
        self.assertEqual(quotes.of('telegram.message', {'reply_to': 42}), '42')
        self.assertTrue(quotes.same('telegram.message', '42', quotes.of('telegram.message', {'reply_to': 42})))

    def test_signal_matches_a_quote_of_the_owners_own_message_by_its_time(self):
        self.assertTrue(quotes.same('signal.message', 'me:1700000000000', f'{OWNER}:1700000000000'))
        self.assertFalse(quotes.same('signal.message', 'me:1700000000001', f'{OWNER}:1700000000000'))

    def test_its_line_is_the_first_one_cut_short(self):
        self.assertEqual(quotes.line('\n  Lunch on Friday?\nor Saturday'), 'Lunch on Friday?')
        self.assertEqual(len(quotes.line('x' * 200)), quotes.SAID)


class Stored(unittest.TestCase):
    def setUp(self):
        temp = tempfile.TemporaryDirectory()
        self.addCleanup(temp.cleanup)
        self.store = machine_main.Store(Path(temp.name) / 'events.sqlite')

    def commit(self, *raws):
        self.store.commit_page(WA['id'], {}, [whatsapp_event(WA, r) for r in raws], None)
        with self.store.connect() as db:
            return {r['source_id']: dict(r) for r in db.execute('SELECT id,source_id,version,metadata FROM events')}

    def test_a_reread_adds_the_quote_without_a_new_version_and_the_view_shows_it(self):
        first, reply = wa('A1', '09:03', 'Lunch on Friday?\nAt noon'), wa('B2', '09:54', 'Yes, see you then', me=True, quoted='A1')
        before = self.commit(first, {k: v for k, v in reply.items() if not k.startswith('quoted')})  # read before quotes were kept
        after = self.commit(first, reply)
        key = next(k for k, r in after.items() if json.loads(r['metadata'])['message_id'] == 'B2')
        self.assertEqual(after[key]['version'], before[key]['version'])
        self.assertEqual(json.loads(after[key]['metadata'])[quotes.KEY], {'to': 'A1'})
        quoted = next(r['id'] for r in after.values() if json.loads(r['metadata'])['message_id'] == 'A1')
        views = {v['event_id']: v for v in self.store.event_views([r['id'] for r in after.values()])}
        self.assertEqual(views[after[key]['id']]['quote'], {'to': 'A1', 'from': 'Robin Hale', 'said': 'Lunch on Friday?', 'event_id': quoted})
        self.assertNotIn('quote', views[quoted])

    def test_a_quote_of_a_message_not_kept_here_shows_nothing(self):
        kept = self.commit(wa('B2', '09:54', 'Yes', me=True, quoted='GONE'))
        self.assertNotIn('quote', self.store.event_views([r['id'] for r in kept.values()])[0])

    def test_a_quote_never_reaches_into_another_chat(self):
        other = {**wa('A1', '09:03', 'Lunch on Friday?'), 'ChatJID': '9999@s.whatsapp.net', 'SenderJID': '9999@s.whatsapp.net'}
        kept = self.commit(other, wa('B2', '09:54', 'Yes', me=True, quoted='A1'))
        reply = next(r['id'] for r in kept.values() if json.loads(r['metadata'])['message_id'] == 'B2')
        self.assertNotIn('quote', self.store.event_views([reply])[0])


if __name__ == '__main__':
    unittest.main()
