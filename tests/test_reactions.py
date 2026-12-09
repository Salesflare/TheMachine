"""Reactions (machine/reactions.py): an emoji on a message is no message of its own. A connector marks one from the
source's own fields (wacli's ReactionToID and ReactionEmoji, Gmail's emoji reaction part, also as Outlook reads it);
the review never reads one, the Inbox and the follow-ups pass over it, and the viewer gets what it needs to put it on
its message. Every mail and chat kind says how its source keeps reactions. Every name is made up; nothing is sent."""
import base64
import datetime as dt
import email.message
import json
import tempfile
import unittest
from pathlib import Path

import follow_ups
import ms_graph
from machine import kinds, reactions
import machine.main as machine_main
from machine.app import inbox
from machine.sources import gmail, whatsapp
from machine.store import message_view

WA = {'id': 'home', 'service': 'whatsapp'}
MAIL = {'id': 'work', 'service': 'gmail', 'email': 'owner@lumen.example'}
OUTLOOK = {**MAIL, 'service': 'outlook'}
NOW = dt.datetime(2026, 11, 9, 15, 0, tzinfo=dt.timezone.utc)


def b64(text):
    return base64.urlsafe_b64encode(text.encode()).decode().rstrip('=')


def wa_raw(mid, minutes, text='', **more):
    at = (NOW - dt.timedelta(minutes=minutes)).isoformat().replace('+00:00', 'Z')
    return {'ChatJID': '12345@g.us', 'MsgID': mid, 'Timestamp': at, 'FromMe': False, 'SenderJID': '111@s.whatsapp.net',
            'SenderName': 'Ivo Lark', 'ChatName': 'Book club', 'Text': text, 'DisplayText': text, **more}


def gmail_reaction(emoji='👍', target='<orig-1@mail.example>'):
    """A Gmail emoji reaction as Gmail's API gives it: text and HTML fallbacks beside the reaction part."""
    payload = {'mimeType': 'multipart/alternative', 'headers': [
        {'name': 'From', 'value': 'Mila Under <mila@north.example>'}, {'name': 'To', 'value': 'owner@lumen.example'},
        {'name': 'Subject', 'value': 'Re: Pricing'}, {'name': 'Message-ID', 'value': '<react-1@mail.example>'},
        {'name': 'In-Reply-To', 'value': target}],
        'parts': [{'mimeType': 'text/plain', 'body': {'data': b64('Mila Under reacted via Gmail')}},
                  {'mimeType': gmail.REACTION_PART, 'body': {'data': b64(json.dumps({'emoji': emoji, 'version': 1}))}},
                  {'mimeType': 'text/html', 'body': {'data': b64('<p>Mila Under reacted via Gmail</p>')}}]}
    return {'id': 'r1', 'threadId': 't1', 'labelIds': ['INBOX'], 'internalDate': str(int(NOW.timestamp() * 1000)), 'snippet': '', 'payload': payload}


def fixture(folder):
    """A WhatsApp group with reactions (two on one message, one changed, one taken back, one on a message not shown) and
    an email thread with a Gmail reaction, stored as the connectors store them. Returns the app and the event each
    opens on (tests/test_reactions_dashboard.mjs)."""
    store = machine_main.Store(Path(folder) / 'events.sqlite')
    base = dt.datetime(2026, 11, 5, 8, 0, tzinfo=dt.timezone.utc)

    def wa(mid, minute, who, text, to='', emoji='', jid='111'):
        raw = {'ChatJID': '1203@g.us', 'MsgID': mid, 'Timestamp': (base + dt.timedelta(minutes=minute)).isoformat(), 'FromMe': who == 'You',
               'SenderJID': f'{jid}@s.whatsapp.net', 'SenderName': who, 'ChatName': 'Climbing crew', 'Text': '' if to else text,
               'DisplayText': text, **({'ReactionToID': to, 'ReactionEmoji': emoji} if to else {})}
        return whatsapp.whatsapp_event({'id': 'home-wa'}, raw)

    store.commit_page('home-wa', {}, [
        wa('W1', 2, 'Sasha Brook', 'Who is in for Saturday?', jid='201'),
        wa('W2', 5, 'Milo Grant', 'Me! 10:00 at the usual wall?', jid='202'),
        wa('R0', 6, 'Kit Navarro', 'Reacted 🎉 to Booked the wall for the whole group on Saturday morning, see you all there', 'W0', '🎉', jid='203'),
        wa('W3', 7, 'You', 'Count me in'),
        wa('R1', 8, 'Sasha Brook', 'Reacted 👍 to Me! 10:00 at the usual wall?', 'W2', '👍', jid='201'),
        wa('R2', 9, 'Kit Navarro', 'Reacted ❤️ to Me! 10:00 at the usual wall?', 'W2', '❤️', jid='203'),
        wa('R3', 10, 'Sasha Brook', 'Reacted 😂 to Me! 10:00 at the usual wall?', 'W2', '😂', jid='201'),
        wa('R4', 11, 'Kit Navarro', 'Reacted 👍 to Count me in', 'W3', '👍', jid='203'),
        wa('R5', 12, 'Kit Navarro', 'Reacted to Count me in', 'W3', '', jid='203'),
        wa('R6', 13, 'Milo Grant', 'Reacted 🙌 to Count me in', 'W3', '🙌', jid='202'),
        wa('W4', 20, 'Milo Grant', 'I can drive', jid='202')], None)
    quote = {'id': 'q1', 'threadId': 't1', 'labelIds': ['INBOX'], 'internalDate': str(int((base + dt.timedelta(hours=1)).timestamp() * 1000)), 'snippet': '',
             'payload': {'mimeType': 'text/plain', 'headers': [{'name': 'From', 'value': 'Avery Stone <avery@booths.example>'},
                                                               {'name': 'To', 'value': 'owner@lumen.example'}, {'name': 'Subject', 'value': 'Quote for the booth'},
                                                               {'name': 'Message-ID', 'value': '<q1@booths.example>'}],
                         'body': {'data': b64('Hi,\n\nHere is the quote for the fair booth.\n\nBest,\nAvery')}}}
    liked = gmail_reaction('👍', '<q1@booths.example>')
    liked.update(threadId='t1', internalDate=str(int((base + dt.timedelta(hours=2)).timestamp() * 1000)))
    liked['payload']['headers'][0]['value'] = 'Owner <owner@lumen.example>'
    liked['labelIds'] = ['SENT']
    store.commit_page('work', {}, [gmail.message_event(MAIL, quote), gmail.message_event(MAIL, liked)], None)
    with store.connect() as db:
        ids = {r['source_id']: r['id'] for r in db.execute('SELECT id,source_id FROM events')}
    app = object.__new__(machine_main.App)
    app.store = store
    app.config = {'accounts': [{**MAIL, 'transport': 'gog'}, {'id': 'home-wa', 'service': 'whatsapp'}], 'database': str(Path(folder) / 'events.sqlite')}
    newest = whatsapp.whatsapp_event({'id': 'home-wa'}, {'ChatJID': '1203@g.us', 'MsgID': 'W4', 'Timestamp': base.isoformat(), 'FromMe': False})['source_id']
    return app, {'group': ids[newest], 'email': ids['q1']}


def dump(folder):
    """What api/originals answers for each opened message, as JSON, for the dashboard test."""
    app, opened = fixture(folder)
    return json.dumps({k: {'event_id': ev, 'originals': app.originals('', ev), 'around': app.message_context_quiet('', ev)} for k, ev in opened.items()})


class Registry(unittest.TestCase):
    def test_every_mail_and_chat_kind_says_how_its_source_keeps_reactions(self):
        # a new connector's kind has to say: stored as a marked row, kept on the message, skipped, or a teammate's copy
        conversation = set(kinds.of(family=kinds.MAIL)) | set(kinds.of(family=kinds.CHAT))
        self.assertEqual(sorted(k for k in conversation if kinds.KINDS[k]['reactions'] not in reactions.WAYS), [],
                         "give the kind its 'reactions' in machine/kinds.py")
        self.assertEqual({k for k, row in kinds.KINDS.items() if row['reactions'] == 'stored'},
                         {'whatsapp.message', 'gmail.message', 'outlook.message', 'ms_graph.message', 'imap.message'})


class Ingest(unittest.TestCase):
    def test_whatsapp_marks_a_reaction_by_wacli_fields(self):
        event = whatsapp.whatsapp_event(WA, wa_raw('R1', 1, 'Reacted 👍 to See you at 6', ReactionToID='M1', ReactionEmoji='👍'))
        self.assertEqual(event['metadata']['reaction'], {'to': 'M1', 'emoji': '👍'})
        self.assertEqual(event['body'], 'Reacted 👍 to See you at 6')  # the source's words stay for the rest
        gone = whatsapp.whatsapp_event(WA, wa_raw('R2', 1, 'Reacted to See you at 6', ReactionToID='M1'))
        self.assertEqual(gone['metadata']['reaction'], {'to': 'M1', 'emoji': ''})  # taken back
        self.assertNotIn('reaction', whatsapp.whatsapp_event(WA, wa_raw('M2', 1, 'Reacted badly to the news'))['metadata'])

    def test_gmail_and_outlook_read_the_reaction_part_not_its_words(self):
        event = gmail.message_event(MAIL, gmail_reaction())
        self.assertEqual(event['metadata']['reaction'], {'to': 'orig-1@mail.example', 'emoji': '👍'})
        plain = gmail_reaction()
        plain['payload']['parts'] = plain['payload']['parts'][:1]  # the same words without the part: a mail
        self.assertNotIn('reaction', gmail.message_event(MAIL, plain)['metadata'])
        bad = gmail_reaction()
        bad['payload']['parts'][1]['body']['data'] = b64('{"emoji": ""}')
        self.assertNotIn('reaction', gmail.message_event(MAIL, bad)['metadata'])
        # Outlook reads the MIME message (ms_graph.payload): the same part, the same mark
        mime = email.message.EmailMessage()
        mime['From'], mime['To'], mime['Subject'] = 'Mila Under <mila@north.example>', 'owner@lumen.example', 'Re: Pricing'
        mime['In-Reply-To'] = '<orig-2@mail.example>'
        mime.set_content('Mila Under reacted via Gmail')
        mime.add_alternative(json.dumps({'emoji': '❤️', 'version': 1}).encode(), maintype='text', subtype='vnd.google.email-reaction+json')
        raw = {'id': 'o1', 'threadId': 'c1', 'labelIds': ['INBOX'], 'internalDate': '1792483200000', 'snippet': '',
               'webLink': 'https://outlook.office.com/mail/o1', 'payload': ms_graph.payload(mime.as_bytes())}
        self.assertEqual(gmail.message_event(OUTLOOK, raw)['metadata']['reaction'], {'to': 'orig-2@mail.example', 'emoji': '❤️'})

    def test_an_older_whatsapp_row_is_known_by_wacli_fixed_text(self):
        self.assertEqual(reactions.of('whatsapp.message', {}, 'Reacted 😂 to Sent image'), {'to': '', 'emoji': '😂'})
        self.assertIsNone(reactions.of('whatsapp.message', {}, 'Reacted badly to it'))
        self.assertIsNone(reactions.of('slack.message', {}, 'Reacted 😂 to it'))
        self.assertIsNone(reactions.of('whatsapp.message', {'media_type': 'image'}, 'Reacted 😂 to it'))


class Store(unittest.TestCase):
    def setUp(self):
        self.temp = tempfile.TemporaryDirectory(); self.addCleanup(self.temp.cleanup)
        self.store = machine_main.Store(Path(self.temp.name) / 'a.sqlite')

    def add(self, account, *events):
        self.store.commit_page(account, {}, list(events))
        with self.store.connect() as db:
            return {r['source_id']: r for r in db.execute('SELECT id,source_id,version,analyzed_version FROM events')}

    def test_a_reaction_is_never_reviewed_so_it_makes_no_todo(self):
        said = whatsapp.whatsapp_event(WA, wa_raw('M1', 5, 'See you at 6'))
        liked = whatsapp.whatsapp_event(WA, wa_raw('R1', 1, 'Reacted 👍 to See you at 6', ReactionToID='M1', ReactionEmoji='👍'))
        rows = self.add('home', said, liked)
        self.assertLess(rows[said['source_id']]['analyzed_version'], rows[said['source_id']]['version'])  # waits for a review
        self.assertEqual(rows[liked['source_id']]['analyzed_version'], rows[liked['source_id']]['version'])
        mail = self.add('work', gmail.message_event(MAIL, gmail_reaction()))['r1']
        self.assertEqual(mail['analyzed_version'], mail['version'])

    def test_the_inbox_passes_over_a_reaction(self):
        accounts = [{**WA, 'boundary': 'personal'}]
        theirs = whatsapp.whatsapp_event(WA, wa_raw('M1', 30, 'Can you bring the book?'))
        mine = whatsapp.whatsapp_event(WA, {**wa_raw('R1', 5, 'Reacted 👍 to Can you bring the book?', ReactionToID='M1', ReactionEmoji='👍'), 'FromMe': True})
        later = whatsapp.whatsapp_event(WA, wa_raw('R2', 1, 'Reacted ❤️ to Can you bring the book?', ReactionToID='M1', ReactionEmoji='❤️'))
        self.add('home', theirs, mine, later)
        with self.store.connect() as db:
            rows = inbox.page(db, accounts, [], current=NOW)['items']
        self.assertEqual(len(rows), 1)
        self.assertTrue(rows[0]['what'].endswith('Can you bring the book?'), rows[0]['what'])  # never "Reacted ..." as its text
        self.assertFalse(rows[0]['mine'])  # the owner's 👍 is no answer: it still waits on them
        self.assertEqual(rows[0]['state'], 'unchecked')

    def test_follow_ups_never_take_a_reaction_as_a_reply(self):
        self.assertTrue(follow_ups.automated({'reaction': {'to': 'M1', 'emoji': '👍'}}))
        self.assertFalse(follow_ups.automated({'from': 'Mila Under <mila@north.example>'}))
        rows = [wa_raw('M2', 3, 'Thanks!'), wa_raw('R1', 1, 'Reacted 👍 to Thanks!', ReactionToID='M2', ReactionEmoji='👍')]
        found = follow_ups.chat_since(rows, {'at': (NOW - dt.timedelta(minutes=10)).isoformat()})
        self.assertEqual([m['id'] for m in found], ['M2'])


class Viewer(unittest.TestCase):
    def test_the_viewer_gets_the_message_key_and_what_a_reaction_is_on(self):
        said = message_view.shape('whatsapp.message', {'body': 'See you at 6', 'title': 'Book club'}, {'message_id': 'M1'})
        self.assertEqual(said['key'], 'M1')
        self.assertNotIn('react', said)
        long_text = 'A very long message that goes on and on about the plans for the weekend trip to the coast'
        liked = message_view.shape('whatsapp.message', {'body': 'Reacted 👍 to ' + long_text, 'title': 'Book club'},
                                   {'message_id': 'R1', 'reaction': {'to': 'M1', 'emoji': '👍'}})
        self.assertEqual(liked['react']['to'], 'M1')
        self.assertEqual(liked['react']['emoji'], '👍')
        self.assertLessEqual(len(liked['react']['said']), reactions.SAID)
        self.assertTrue(liked['react']['said'].endswith('…'))
        mail = message_view.shape('gmail.message', {'body': 'Hi', 'title': 'Pricing'}, {'message-id': '<orig-1@mail.example>'})
        self.assertEqual(mail['key'], 'orig-1@mail.example')  # as In-Reply-To names it


if __name__ == '__main__':
    unittest.main()
