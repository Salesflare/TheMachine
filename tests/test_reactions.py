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
from unittest.mock import Mock, patch

from machine.people import follow_ups
from machine.sources import ms_graph
import next_actions
from machine.sending import signal_send
from machine import kinds, reaction_send, reactions
import machine.main as machine_main
from machine.app import inbox
from machine.sources import gmail, whatsapp
from machine.store import judged_words, message_view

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
    rendered = {k: {'event_id': ev, 'originals': app.originals('', ev), 'around': app.message_context_quiet('', ev)} for k, ev in opened.items()}
    # Browser tests use production rendering with fake provider capability and sends.
    group = rendered['group']
    for m in [*group['originals'], *group['around']['before'], *group['around']['after']]:
        if not m.get('react') and m['from'] == 'Milo Grant':
            m['reactMode'] = 'replace'
    rendered['slack'] = {'event_id': 9001, 'originals': [{'event_id': 9001, 'kind': 'slack', 'view': 'chat', 'chat': '#studio',
        'body': 'The draft designs are ready for review.', 'from': 'Avery Stone', 'occurred_at': NOW.isoformat(), 'reactMode': 'multiple',
        'rxCounts': [['🎉', 2, False]]}], 'around': {'before': [], 'after': []}}
    mail = {**rendered['email']['originals'][0], 'event_id': 9002, 'reactMode': 'mail'}
    rendered['mail_send'] = {'event_id': 9002, 'originals': [mail], 'around': {'before': [], 'after': []}}
    return json.dumps(rendered)


class Registry(unittest.TestCase):
    def test_every_mail_and_chat_kind_says_how_its_source_keeps_reactions(self):
        # a new connector's kind has to say: stored as a marked row, kept on the message, skipped, or a teammate's copy
        conversation = set(kinds.of(family=kinds.MAIL)) | set(kinds.of(family=kinds.CHAT))
        self.assertEqual(sorted(k for k in conversation if kinds.KINDS[k]['reactions'] not in reactions.WAYS), [],
                         "give the kind its 'reactions' in machine/kinds.py")
        self.assertEqual({k for k, row in kinds.KINDS.items() if row['reactions'] == 'stored'},
                         {'whatsapp.message', 'gmail.message', 'outlook.message', 'ms_graph.message', 'imap.message', 'signal.message', 'imessage.message'})
        self.assertEqual({k for k in conversation if kinds.KINDS[k].get('react') not in reactions.MODES}, set())
        self.assertEqual({k for k in conversation if kinds.KINDS[k]['react'] != 'none'},
                         {'gmail.message', 'linkedin.message', 'slack.message', 'signal.message', 'telegram.message', 'teams.message', 'whatsapp.message'})


class Send(unittest.TestCase):
    def test_dashboard_sender_rechecks_target_and_keeps_result(self):
        with tempfile.TemporaryDirectory() as folder:
            app, opened = fixture(folder)
            wa = app.config['accounts'][1]
            wa.update(store=folder, identity_sha256='fake')
            args = {'event': opened['group'], 'emoji': '👍', 'account_id': 'other', 'chat_id': 'another@chat.example'}
            with patch.object(reaction_send, 'dispatch', return_value={'message_id': 'mock-r1'}) as send:
                with self.assertRaisesRegex(ValueError, 'Only the owner'):
                    app.action('message_react', args)
                with self.assertRaisesRegex(ValueError, 'available'):
                    app.action('message_react', {**args, 'event': opened['email']}, owner_dashboard=True)
                send.assert_not_called()
                app.action('message_react', args, owner_dashboard=True)
                action = send.call_args.args[3]
                self.assertEqual((action['account_id'], action['chat_id'], action['message_id']), ('home-wa', '1203@g.us', 'W4'))
            with app.store.connect() as db:
                fact, = reaction_send.history(db, 'home-wa', opened['group'])
            self.assertEqual((fact['emoji'], fact['outcome'], fact['receipt']), ('👍', 'sent', 'mock-r1'))

    def test_slack_reactions_use_only_the_granted_owner_token_and_exact_message(self):
        account = {'id': 'slack', 'service': 'slack', 'transport': 'broker', 'user_id': 'U0123456', 'team_id': 'T0123456'}
        self.assertEqual(reaction_send.mode(account, 'slack.message'), 'none')
        with patch('machine.sources.slack_api.cached_scopes', return_value={'reactions:write'}):
            self.assertEqual(reaction_send.mode(account, 'slack.message'), 'multiple')
        sender = next_actions.SlackTransport({'accounts': [account]}, Mock())
        action = {'account_id': 'slack', 'channel_id': 'D0123456', 'message_id': '12345678.123456'}
        with patch.object(sender, 'call', side_effect=[{'ok': True, **account}, {'ok': True}]) as call:
            self.assertEqual(sender.react(action, '', '👍'), {'message_id': action['message_id']})
            self.assertEqual(call.call_args.args, ({**action, 'scope': 'reactions:write'}, 'reactions.remove',
                 {'channel': 'D0123456', 'timestamp': '12345678.123456', 'name': '+1'}))
        with patch.object(sender, 'call', return_value={'ok': True, **account, 'bot_id': 'B0123456'}) as call:
            self.assertIn('rejected', sender.react(action, '👍', ''))
            call.assert_called_once()
        for own, name in ((':fixture_wave:', 'fixture_wave'), ('👋🏼', 'wave::skin-tone-3'), ('⭐', 'star')):
            with patch.object(sender, 'call', side_effect=[{'ok': True, **account}, {'ok': True}]) as call:
                sender.react(action, '', own)
                self.assertEqual(call.call_args.args[2]['name'], name)

    def test_an_older_slack_sign_in_has_no_react_button_and_its_card_asks_to_reconnect(self):
        account = {'id': 'slack', 'service': 'slack', 'transport': 'broker', 'user_id': 'U0123456', 'team_id': 'T0123456'}
        self.assertFalse(reaction_send.slack_reconnect(account))  # scopes not known yet: nothing said
        with patch('machine.sources.slack_api.cached_scopes', return_value={'chat:write', 'im:write'}):
            self.assertEqual(reaction_send.mode(account, 'slack.message'), 'none')
            self.assertTrue(reaction_send.slack_reconnect(account))
            self.assertFalse(reaction_send.slack_reconnect({**account, 'transport': 'maton'}))
            with patch.object(reaction_send, 'received', return_value=True):  # someone else's sign-in, shared with a Fleet
                self.assertFalse(reaction_send.slack_reconnect(account))
        with patch('machine.sources.slack_api.cached_scopes', return_value={'chat:write', 'reactions:write'}):
            self.assertFalse(reaction_send.slack_reconnect(account))

    def test_teams_reacts_only_to_a_chat_message_with_the_existing_grant(self):
        account = {'id': 'demo-teams', 'service': 'teams'}
        row = {'kind': 'teams.message', 'body': 'The agenda is ready.'}
        meta = {'chat_id': '19:mock@thread.v2', 'message_id': '1234', 'chat_kind': 'group'}
        action = reaction_send.target(row, meta, account)
        self.assertIsNone(reaction_send.target(row, {**meta, 'chat_kind': 'channel'}, account))
        with patch.object(reaction_send, 'teams_transport') as transport:
            sender = transport.return_value.sender.return_value
            sender.source.granted.return_value = {'Chat.Read', 'ChatMessage.Send'}
            self.assertTrue(reaction_send.allowed({'database': ':teams-reactions:'}, account))
            reaction_send.dispatch({}, row, account, action, {}, '❤️', '')
            sender.react.assert_called_once_with(meta['chat_id'], meta['message_id'], '❤️', '')

    def test_mirrors_get_existing_outbox_operations_and_whatsapp_uses_pinned_cli(self):
        import subprocess
        from machine.sending.whatsapp_send import WhatsAppTransport
        wa = WhatsAppTransport({})
        with patch.object(wa, 'run', return_value=subprocess.CompletedProcess([], 0, '{"success":true,"data":{"sent":true,"id":"R1"}}', '')) as run:
            wa.react({'chat_id': '1203@g.us', 'message_id': 'W2', 'sender_id': '202@s.whatsapp.net', 'own': False}, {}, '', '👍')
            args = run.call_args.args[1]
            self.assertEqual(args[4:], ['send', 'react', '--to', '1203@g.us', '--id', 'W2', '--reaction', '', '--sender', '202@s.whatsapp.net'])
            self.assertTrue(run.call_args.kwargs['write'])
        signal = signal_send.SignalTransport({})
        telegram = next_actions.TelegramTransport({})
        with patch.object(signal, '_queue') as queue:
            signal.react({'quote': {'author': 'me', 'sent_at': 123}}, {}, '', '👍')
            self.assertEqual(queue.call_args.args[2:], ('unreact', '👍'))
        with patch.object(telegram, '_queue') as queue:
            telegram.react({'message_id': '123'}, {}, '', '👍')
            self.assertEqual(queue.call_args.args[2], 'react')
            self.assertEqual(json.loads(queue.call_args.args[3]), {'message': 123, 'emoji': ''})

    def test_gmail_reply_mime_and_private_recipient_gate(self):
        from email import policy
        from email.parser import BytesParser
        account = {'id': 'mail', 'service': 'gmail', 'email': 'owner@gmail.com', 'transport': 'broker'}
        raw = gmail_reaction()
        raw['payload']['headers'][:2] = [{'name': 'From', 'value': 'demo.sender@gmail.com'},
                                       {'name': 'To', 'value': account['email']}]
        raw['payload']['parts'] = raw['payload']['parts'][:1]
        event = gmail.message_event(account, raw)
        action = reaction_send.target(event, event['metadata'], account)
        self.assertIsNotNone(action)
        mime = BytesParser(policy=policy.default).parsebytes(
            reaction_send.mail_bytes(action, {'rfc_message_id': '<reaction@machine.example>'}, '🎉'))
        self.assertEqual(mime['In-Reply-To'], event['metadata']['message-id'])
        self.assertEqual(mime['To'], 'demo.sender@gmail.com')
        self.assertEqual([p.get_content_type() for p in mime.iter_parts()], ['text/plain', gmail.REACTION_PART, 'text/html'])
        part, = (p for p in mime.walk() if p.get_content_type() == gmail.REACTION_PART)
        self.assertEqual(json.loads(part.get_content()), {'version': 1, 'emoji': '🎉'})
        for blocked in ({'cc': 'another@gmail.com'}, {'bcc': 'hidden@gmail.com'}, {'list_id': 'list'},
                        {'reaction_protected': True}, {'to': 'somebodyelse@gmail.com'}):
            self.assertIsNone(reaction_send.target(event, {**event['metadata'], **blocked}, account))
        job = {'rfc_message_id': '<reaction@machine.example>'}
        with patch.object(next_actions, 'EmailTransport') as transport, patch.object(reaction_send, 'gog_read') as read:
            read.side_effect = [raw, {'messages': [{**gmail_reaction(target=event['metadata']['message-id']), 'labelIds': ['SENT']}]}]
            with self.assertRaisesRegex(ValueError, 'available'):
                reaction_send.gmail_send({}, event, account, action, job, '🎉')
            transport.return_value.gmail_raw.assert_not_called()
            read.side_effect = [raw, {'messages': [raw]}]
            reaction_send.gmail_send({}, event, account, action, job, '🎉')
            transport.return_value.gmail_raw.assert_called_once_with(account, unittest.mock.ANY, raw['threadId'])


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

    def test_a_model_reads_a_reaction_as_one_and_never_as_their_words(self):
        meta = {'reaction': {'to': 'm1', 'emoji': '👎'}}
        self.assertEqual(reactions.said_as('whatsapp.message', meta, 'Reacted 👎 to See you at 6'), 'put 👎 on “See you at 6”')
        self.assertEqual(reactions.said_as('whatsapp.message', {'reaction': {'to': 'm1', 'emoji': ''}}, 'Reacted to See you at 6'), 'took back a reaction on “See you at 6”')
        self.assertEqual(reactions.said_as('signal.message', meta, ''), 'put 👎 on a message')
        self.assertIsNone(reactions.said_as('whatsapp.message', {}, 'See you at 6'))
        self.assertEqual(judged_words.words('whatsapp.message', meta, 'Kim', 'Reacted 👎 to See you at 6'), 'Kim — (put 👎 on “See you at 6”)')

    def test_an_older_whatsapp_row_is_known_by_wacli_fixed_text(self):
        self.assertEqual(reactions.of('whatsapp.message', {}, 'Reacted 😂 to Sent image'), {'to': '', 'emoji': '😂'})
        self.assertEqual(reactions.of('whatsapp.message', {}, 'Reacted to Sent image'), {'to': '', 'emoji': ''})  # taken back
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

    def test_an_older_whatsapp_reaction_finds_its_message_by_its_words(self):
        # stored before reactions were marked: wacli's words only. It goes on the latest earlier message of its chat
        # that starts with them, however long ago, never on the same words in another chat; spacing, case, quotes,
        # emoji and a cut-off's … don't stand in the way
        said = whatsapp.whatsapp_event(WA, wa_raw('M1', 60 * 24 * 40, 'thanks a lot!! see you at 6'))
        other = whatsapp.whatsapp_event(WA, {**wa_raw('M2', 8, 'thanks a lot!! see you at 6'), 'ChatJID': '999@g.us'})
        liked = whatsapp.whatsapp_event(WA, wa_raw('R1', 5, 'Reacted 👍 to thanks a lot!! see you at 6'))
        quoted = whatsapp.whatsapp_event(WA, wa_raw('M3', 60 * 24 * 10, '“Great news” 🎉  —  see   you SOON'))
        loose = whatsapp.whatsapp_event(WA, wa_raw('R3', 3, 'Reacted ❤️ to great news — see you soon…'))
        lone = whatsapp.whatsapp_event(WA, wa_raw('R2', 4, 'Reacted ❤️ to something not here'))
        self.assertNotIn('reaction', liked['metadata'])
        rows = self.add('home', said, other, liked, quoted, loose, lone)
        views = {v['event_id']: v for v in self.store.event_views([rows[e['source_id']]['id'] for e in (said, other, liked, quoted, loose, lone)])}
        view = lambda e: views[rows[e['source_id']]['id']]
        self.assertEqual(view(liked)['react']['to'], view(said)['key'])
        self.assertEqual(view(loose)['react']['to'], view(quoted)['key'])
        self.assertEqual(view(lone)['react']['to'], '')  # its message isn't kept: the viewer shows nothing for it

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
        self.assertEqual(set(liked['react']), {'to', 'emoji'})  # never the message's words again: it shows only as a badge
        mail = message_view.shape('gmail.message', {'body': 'Hi', 'title': 'Pricing'}, {'message-id': '<orig-1@mail.example>'})
        self.assertEqual(mail['key'], 'orig-1@mail.example')  # as In-Reply-To names it


if __name__ == '__main__':
    unittest.main()
