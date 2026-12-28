"""Reply (and Follow up, on the owner's own message) on a message opened outside its to-do: a Graph timeline, Search,
Last check, an Inbox row. Reply opens a reply window right there (machine/app/message_reply.py): offered only where a
send fits (machine/reply_target.py), To and the subject of an email reply in its thread filled in, an empty box, and a
draft to edit only when asked for. Send keeps exactly what the window showed as a ready draft for the dashboard to
confirm (confirm_action); no to-do waits before that. No live calls or sends."""
import base64
import datetime as dt
import email
import json
import re
import tempfile
import threading
import unittest
from unittest import mock
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path
from types import SimpleNamespace
from zoneinfo import ZoneInfo

from machine.people import follow_ups
from machine.graph import core as graph
from machine.sources import imap_mail
from machine import mail_senders
import machine.main as machine_main
from machine.sources import ms_graph
import next_actions
from machine import locale_prefs, own_addresses
import timeutil
from machine import reply_target
from machine.app import message_reply
from machine.kinds import KINDS, SENDS
from machine.people import departures
from machine.owner_error import OwnerError
from machine.sources.gmail import message_event
from machine.store import message_view
from machine.web.handler import event_glance

ACCOUNTS = [{'id': 'w', 'service': 'gmail', 'boundary': 'work:Acme', 'email': 'owner@acme.example', 'transport': 'gog'},
            {'id': 'wa', 'service': 'whatsapp', 'boundary': 'personal:me'}]
SUPPORT = 'support@acme.example'
SUPPORT_FROM = f'Support Desk <{SUPPORT}>'
SUPPORT_BODY = 'Your support ticket was updated.'


def event(account, source_id, kind, when, title, body, **meta):
    return {'account_id': account, 'source_id': source_id, 'kind': kind, 'occurred_at': when, 'title': title, 'body': body,
            'metadata': meta, 'deleted': False}


def support_alias(store, account, at):
    with store.connect() as db:
        aliases = own_addresses.send_as_entries({'sendAs': [{'sendAsEmail': SUPPORT, 'treatAsAlias': True,
                                                              'verificationStatus': 'accepted'}]}, account['email'])
        own_addresses.save_fetched(db, account['id'], aliases, at)
        own_addresses.refresh(db, {'accounts': [account]}, [], [], at)
        own_addresses.choose(db, SUPPORT, 'confirm', at)


def support_mail(account, key, at, sender=SUPPORT_FROM, labels=('INBOX',), to=None, title='Support ticket update', body=SUPPORT_BODY):
    headers = {'From': sender, 'To': to or account['email'], 'Subject': title, 'Message-ID': f'<{key}@acme.example>'}
    return {'id': key, 'threadId': key, 'internalDate': str(int(dt.datetime.fromisoformat(at).timestamp() * 1000)),
            'labelIds': list(labels), 'snippet': body, 'payload': {'mimeType': 'text/plain',
                'headers': [{'name': name, 'value': value} for name, value in headers.items()],
                'body': {'data': base64.urlsafe_b64encode(body.encode()).decode().rstrip('=')}}}


class MessageReply(unittest.TestCase):
    def setUp(self):
        self.temp = tempfile.TemporaryDirectory(); self.addCleanup(self.temp.cleanup)
        self.store = machine_main.Store(Path(self.temp.name) / 'e.sqlite')
        self.app = object.__new__(machine_main.App); self.app.store = self.store
        self.app.config = {'accounts': [dict(x) for x in ACCOUNTS], 'prepare_ahead': False}
        self.store.accounts = self.app.config['accounts']
        self.prompts = []
        self.app.ask_model = lambda config, text: (self.prompts.append(text), '{"body": "Thanks Sam, I will read it today."}')[1]
        self.store.commit_page('w', {}, [
            event('w', 'm1', 'gmail.message', '2026-10-20T09:00:00+00:00', 'Acme contract', 'Here is the contract.',
                  **{'from': 'Sam Lee <sam@client.example>', 'to': 'owner@acme.example', 'message-id': '<m1@client.example>'}),
            event('w', 'm2', 'gmail.message', '2026-10-21T09:00:00+00:00', 'Re: Acme contract', 'Any news on the contract?',
                  **{'from': 'Owner <owner@acme.example>', 'to': 'Sam Lee <sam@client.example>', 'from_me': True,
                     'message-id': '<m2@acme.example>', 'references': '<m1@client.example>'}),
            event('w', 'm3', 'gmail.message', '2026-10-21T10:00:00+00:00', 'Pilot plan', 'The plan is attached.',
                  **{'from': 'Sam Lee <sam@client.example>', 'to': 'owner@acme.example, Lee Park <lee@client.example>',
                     'cc': 'Theo Park <theo@north.example>, Owner <owner@acme.example>', 'message-id': '<m3@client.example>'}),
            event('w', 'cal', 'calendar.event', '2026-10-22T09:00:00+00:00', 'Contract call', 'Go through the contract.')])
        self.store.commit_page('wa', {}, [event('wa', 'wa1', 'whatsapp.message', '2026-10-18T09:00:00+00:00', 'Robin', 'Dinner Friday?',
                                                sender_display='Robin', chat_id='3161@s.whatsapp.net', message_id='M1')])
        with self.store.connect() as db:
            self.ids = {r['source_id']: r['id'] for r in db.execute('SELECT id,source_id FROM events')}

    def window(self, source_id, **args):
        return self.app.action('message_reply', {'event': self.ids[source_id], **args}, owner_dashboard=True)

    def send(self, source_id, **args):
        return self.app.action('message_reply_send', {'event': self.ids[source_id], **args}, owner_dashboard=True)

    def todos(self):
        with self.store.connect() as db:
            return [dict(r) for r in db.execute('SELECT * FROM suggestions')]

    def jobs(self):
        with self.store.connect() as db:
            return [(r['suggestion_id'], r['status']) for r in db.execute('SELECT * FROM action_jobs')]

    def test_reply_shows_only_where_a_send_fits(self):
        views = {v['event_id']: v for v in self.store.event_views(list(self.ids.values()))}
        said = {sid: views[i].get('reply') for sid, i in self.ids.items()}
        self.assertEqual(said, {'m1': 'reply', 'm2': 'follow_up', 'm3': 'reply', 'wa1': 'reply', 'cal': None})
        self.assertIsNone(KINDS['calendar.event']['send'])
        # an account no longer connected: nothing to answer from
        self.store.accounts = [a for a in self.app.config['accounts'] if a['id'] != 'wa']
        self.assertNotIn('reply', self.store.event_views([self.ids['wa1']])[0])
        # a message naming no one to answer (no sender address): no Reply either
        self.assertIsNone(reply_target.target('gmail.message', 'w', {'from': 'nobody'}, 'Hi', False, ACCOUNTS))

    def test_why_nothing_here_answers(self):
        """answer says why for the Inbox's read-only line, the same call that decides Reply (target is its first half)."""
        slack = [*ACCOUNTS, {'id': 'sl', 'service': 'slack', 'boundary': 'work:Acme'}, {'id': 'im', 'service': 'imap', 'boundary': 'work:Acme'}]
        own_post = {'channel_id': 'C0ROADMAP', 'channel_name': 'roadmap', 'user_id': 'U0OWNER001'}
        cases = {
            'the owner\'s own post in a Slack channel': (('slack.message', 'sl', own_post, '', True), 'channel'),
            'a Teams channel thread': (('teams.message', 'sl', {'chat_id': '19:x', 'chat_kind': 'channel'}, '', False), 'channel'),
            'the owner\'s own in a Slack DM with no one named': (('slack.message', 'sl', {'channel_name': 'DM ', 'user_id': 'U0OWNER001'}, '', True), 'nobody'),
            'an email from no address': (('gmail.message', 'w', {'from': 'nobody'}, 'Hi', False), 'nobody'),
            'a mailbox that only reads': (('imap.message', 'im', {'from': 'a@b.example'}, 'Hi', False), 'send'),
            'a connection that is gone': (('whatsapp.message', 'gone', {'chat_id': '1'}, '', False), 'send'),
        }
        for name, (args, why) in cases.items():
            with self.subTest(name):
                self.assertEqual(reply_target.answer(*args, slack), (None, why))
                self.assertIsNone(reply_target.target(*args, slack))
        found, why = reply_target.answer('whatsapp.message', 'wa', {'chat_id': '1', 'chat_name': 'Cleo'}, '', False, slack)
        self.assertEqual((found['kind'], why), ('whatsapp', ''))

    def test_inbox_row_says_why_it_cant_be_answered(self):
        with tempfile.TemporaryDirectory() as folder:
            rows = json.loads(dump_channels(folder, own_channel=True))['inbox']['items']
        own = next(r for r in rows if r['who'] == '#' + OWN_CHANNEL)
        # the row carries the line itself, in the owner's language
        self.assertEqual((own['reply'], own['why'], own['mine']), ('', reply_target.WHY['channel'], True))
        self.assertEqual(set(reply_target.WHY), {'send', 'channel', 'nobody'})
        self.assertTrue(all(r['reply'] and 'why' not in r for r in rows if r is not own), 'a row that can be answered has no why')

    def test_received_send_as_alias_is_not_the_owner(self):
        account, at = self.app.config['accounts'][0], '2026-10-24T10:00:00+00:00'
        self.app.config['inbox'] = True
        support_alias(self.store, account, at)
        self.assertIn(SUPPORT, self.app.owner_emails())
        raw = [
            support_mail(account, 'alias-in', at),
            support_mail(account, 'alias-out', at, labels=('SENT',), to='Sam <sam@client.example>',
                         title='Ticket follow-up', body='Thanks Sam, I checked the export.'),
            support_mail(account, 'primary-from', at, sender='Owner <OWNER@acme.example>',
                         to='Sam <sam@client.example>', title='Note from the primary address', body='The export looks good to me.'),
        ]
        events = [message_event(account, item) for item in raw]
        self.store.commit_page('w', {}, events)
        rows = {r['what']: r for r in self.app.inbox_page({})['items']}
        ids = [rows[e['title']]['id'] for e in events]
        self.assertEqual([rows[e['title']]['mine'] for e in events], [False, True, True])
        self.assertEqual(rows[events[0]['title']]['who'], 'Support Desk')
        views = self.store.event_views(ids)
        self.assertEqual([v['from'] for v in views], [SUPPORT_FROM, 'You', 'You'])
        self.assertEqual([v['reply'] for v in views], ['reply', 'follow_up', 'follow_up'])
        window = self.app.message_reply_action('message_reply', {'event': ids[0]}, owner_dashboard=True)
        self.assertEqual((window['to'], window['follow_up']), (SUPPORT_FROM, False))
        self.assertEqual([event_glance(e, self.store.accounts)['from_me'] for e in events], [False, True, True])
        with self.store.connect() as db:
            owner = graph.Owner(self.app.config, db)
        from machine.graph.identities import sent_to
        self.assertEqual([sent_to(e['kind'], e['metadata'], owner) for e in events],
                         [None, ('sam@client.example',), ('sam@client.example',)])
        self.assertEqual([self.app.follow_up_mine()(e) for e in events], [False, True, True])
        fresh = follow_ups.thread_since({'messages': raw}, {}, owner.mail_primaries)
        self.assertEqual([r['mine'] for r in fresh], [False, True, True])
        # A voice study requires at least five samples in the channel, spread across recipients.
        extra = [
            'I can meet after lunch on Thursday.',
            'The replacement file is in the shared folder.',
            'Could you bring a spare adapter to the office?',
            'I booked a table by the window.',
        ]
        self.store.commit_page('w', {}, [
            message_event(account, support_mail(account, f'sent-{i}', at, labels=('SENT',),
                                                to=f'peer-{i}@client.example', body=body))
            for i, body in enumerate(extra)
        ])
        for samples in (self.store.own_messages(), self.store.voice_sample()['messages']):
            texts = [item['text'] for item in samples]
            self.assertIn('Thanks Sam, I checked the export.', texts)
            self.assertNotIn(SUPPORT_BODY, texts)

    def test_outlook_and_imap_sent_folders_count_for_an_alias(self):
        at = '2026-10-24T10:00:00+00:00'
        known = {'inbox': 'folder-a', 'sentitems': 'folder-b'}
        for service, inbox_labels, sent_labels in (
                ('outlook', ms_graph.labels({'parentFolderId': 'folder-a', 'isRead': True}, known),
                 ms_graph.labels({'parentFolderId': 'folder-b', 'isRead': True}, known)),
                ('imap', imap_mail.labels('i', ['\\Seen']), imap_mail.labels('s', ['\\Seen']))):
            with self.subTest(service=service):
                account = {**self.store.accounts[0], 'service': service}
                incoming = message_event(account, support_mail(account, 'received', at, labels=inbox_labels))
                outgoing = message_event(account, support_mail(account, 'sent', at, labels=sent_labels))
                self.assertFalse(event_glance(incoming, [account])['from_me'])
                self.assertTrue(event_glance(outgoing, [account])['from_me'])

    def test_slack_reply_and_follow_up_go_where_the_viewer_says(self):
        # the viewer and the window read a Slack message the same way (slack_named): the owner's own in a DM is a
        # Follow up to the DM's other person, named as the DM is; theirs a Reply to them; the owner's own channel post
        # names no one, so neither offers it
        self.app.config['accounts'].append({'id': 'sl', 'service': 'slack', 'boundary': 'work:Acme'})
        self.store.owner_user_ids = {'U0OWNER001'}
        dm = dict(channel_id='D1', channel_name='DM U09RAEFENN', conversation_type='dm')
        self.store.commit_page('sl', {}, [
            event('sl', 's1', 'slack.message', '2026-10-23T09:00:00+00:00', 'DM', 'Sent it over', user_id='U0OWNER001', message_ts='1.0', **dm),
            event('sl', 's2', 'slack.message', '2026-10-23T09:05:00+00:00', 'DM', 'Got it', user_id='U09RAEFENN', message_ts='2.0', **dm),
            event('sl', 's3', 'slack.message', '2026-10-23T09:10:00+00:00', 'general', 'Shipped', user_id='U0OWNER001', message_ts='3.0',
                  channel_id='C1', channel_name='general')])
        with self.store.connect() as db:
            db.execute("INSERT INTO identity_names(identifier,name,checked_at) VALUES('slack:U09RAEFENN','Rae Fenn','2026-10-23')")
            self.ids.update({r['source_id']: r['id'] for r in db.execute("SELECT id,source_id FROM events WHERE account_id='sl'")})
        views = {v['event_id']: v.get('reply') for v in self.store.event_views([self.ids[s] for s in ('s1', 's2', 's3')])}
        self.assertEqual([views[self.ids[s]] for s in ('s1', 's2', 's3')], ['follow_up', 'reply', None])
        thread = self.window('s1')['reply_thread']
        self.assertRegex(thread, r'^[a-f0-9]{12}$')
        self.assertEqual(self.window('s1'), {'kind': 'slack', 'to': 'Rae Fenn', 'follow_up': True, 'reply_thread': thread})
        self.assertEqual(self.window('s2'), {'kind': 'slack', 'to': 'Rae Fenn', 'follow_up': False, 'reply_thread': thread})
        with self.assertRaisesRegex(OwnerError, 'can’t be answered from here'):
            self.window('s3')
        self.send('s1', body='Any news?')
        [todo] = self.todos()
        draft = json.loads(todo['next_action'])
        self.assertEqual((draft['kind'], draft['user_id']), ('slack', 'U09RAEFENN'))  # to them, never to the owner

    def test_the_head_names_whoever_the_inbox_row_names_on_every_channel(self):
        # one answer for both (inbox.who_with): wherever the window's head names someone, the Inbox row names the same
        # person, on every channel it sends on, groups and channels too (dump_channels: the real handlers)
        with tempfile.TemporaryDirectory() as folder:
            dumped = json.loads(dump_channels(folder))
        bare = lambda x: re.sub(r'\s*<[^>]+>', '', str(x or '')).strip()  # as the dashboard shows both (sender)
        rows = {str(r['id']): r for r in dumped['inbox']['items']}
        named = {i: (bare(w['to']), bare(rows[i]['who'])) for i, w in dumped['reply'].items() if i in rows and w.get('to')}
        self.assertGreaterEqual(len(named), len(CHANNELS) + 2)
        self.assertEqual({i: head for i, (head, _) in named.items()}, {i: row for i, (_, row) in named.items()})

    def test_an_intercom_conversation_the_team_opened_is_its_contacts_in_the_head_and_the_row(self):
        # real ones' shapes: a teammate's video message whose contact was named (contact_found), one whose contact the
        # sign-in couldn't read, and a payment notice to an email-only lead the owner answered with a note. The head and
        # the row name the same person, never the teammate who opened it (its from)
        from machine.app import inbox
        self.app.config['accounts'].append({'id': 'ic', 'service': 'intercom', 'boundary': 'work:Acme', 'admin_id': '42', 'workspace_id': 'w1'})
        team = dict(from_name='Yuri Vale', delivered_as='automated', author_roles={'Yuri Vale': 'team'}, admin_emails={'7': 'yuri@team.example'},
                    last_author_type='admin', last_admin_id='7', contact_ids=['6b1032aa8a78a9e0942b1026'], contact_name='', contact_email='')
        team['from'] = 'yuri@team.example'
        video = "Hey Fabiano! Here's a quick video I made for you\n1796832556 · Yuri Vale · close: "
        self.store.commit_page('ic', {}, [
            event('ic', 'v1', 'intercom.conversation', '2026-10-24T09:00:00+00:00', 'Welcome', video, conversation_id='1',
                  **{**team, 'contact_name': 'Fabiano Rocha', 'contact_email': 'fabiano@client.example', 'contact_found': 'recipient'}),
            event('ic', 'v2', 'intercom.conversation', '2026-10-24T09:01:00+00:00', 'Welcome', video, conversation_id='2', **team),
            event('ic', 'v3', 'intercom.conversation', '2026-10-24T09:02:00+00:00', 'Payment', "Your payment didn't go through.\n1796898562 · Owner Person · note: that was me",
                  conversation_id='3', **{**team, 'from': 'developer@team.example', 'from_name': 'Development Team', 'author_roles': {'Development Team': 'team', 'Owner Person': 'team'},
                                          'admin_emails': {'8': 'developer@team.example', '42': 'owner@acme.example'}, 'last_admin_id': '8',
                                          'contact_email': 'lead@client.example', 'contact_found': 'recipient'})])
        with self.store.connect() as db:
            self.ids.update({r['source_id']: r['id'] for r in db.execute("SELECT id,source_id FROM events WHERE account_id='ic'")})
            rows = {r['id']: r for r in inbox.page(db, self.app.config['accounts'], ['owner@acme.example'], owner_names=['Owner Person'])['items']}
        heads = {s: self.window(s)['to'] for s in ('v1', 'v2', 'v3')}
        self.assertEqual(heads, {'v1': 'Fabiano Rocha', 'v2': '', 'v3': 'lead@client.example'})  # v2: nothing names them
        self.assertEqual({s: rows[self.ids[s]]['who'] for s in heads}, heads)
        self.assertEqual((rows[self.ids['v3']]['what'], rows[self.ids['v3']]['mine']), ('that was me', True))  # "You: that was me"
        self.assertEqual(reply_target.target('intercom.conversation', 'ic', {**team, 'conversation_id': '2'}, 'Welcome', False,
                                             self.app.config['accounts'])['name'], '')  # the draft's too: never the teammate

    def test_unnamed_people_have_the_same_label_in_the_inbox_and_reply_window(self):
        from machine.app import inbox
        from machine.sources.connectors import load_connector
        address = 'info@example.com'
        at = '2026-10-24T09:00:00+00:00'
        account = {'id': 'ic', 'service': 'intercom', 'admin_id': '42', 'workspace_id': 'w1'}
        self.app.config['accounts'].append(account)
        lead = load_connector('intercom').event(account, {
            'id': '42', 'updated_at': int(dt.datetime.fromisoformat(at).timestamp()),
            'source': {'body': 'When do you open?', 'author': {'type': 'lead', 'id': '123', 'email': address}},
            'conversation_parts': {'conversation_parts': []},
        }, SimpleNamespace(SourceError=ValueError, iso=lambda stamp: dt.datetime.fromtimestamp(stamp, dt.timezone.utc).isoformat()))
        self.store.commit_page('ic', {}, [lead])
        self.store.commit_page('w', {}, [event('w', 'generic', 'gmail.message', at, 'Question', 'When do you open?',
            **{'from': f'info <{address}>', 'to': 'owner@acme.example', 'message-id': '<generic@example.com>'})])
        with self.store.connect() as db:
            self.ids.update({r['source_id']: r['id'] for r in db.execute("SELECT id,source_id FROM events")})
            # A previously built Graph may have kept the same placeholder as the connector.
            db.execute("INSERT INTO graph_nodes(id,kind,name,strength,signals,info) VALUES(?,'person','info',1,1,'{}')", ('email:' + address,))

        def check(name, mail):
            with self.store.connect() as db:
                rows = {r['id']: r['who'] for r in inbox.page(db, self.app.config['accounts'], ['owner@acme.example'])['items']}
            self.assertEqual([rows[self.ids[k]] for k in (lead['source_id'], 'generic')], [name, name])
            self.assertEqual(self.window(lead['source_id'])['to'], name)
            self.assertEqual(self.window('generic')['to'], mail)
            self.assertEqual([a for _, a in mail_senders.addresses(self.window('generic')['people']['to'])], [address])
            info = self.app.action('message_info', {'event': self.ids['generic']}, owner_dashboard=True)
            self.assertEqual([(p['name'], p['addr']) for p in info['people']], [(name, address)])

        check(address, address)
        with self.store.connect() as db:
            db.execute("UPDATE graph_nodes SET name='Information Desk' WHERE id=?", ('email:' + address,))
        check('Information Desk', f'Information Desk <{address}>')

    def test_the_window_opens_in_the_thread_with_an_empty_box(self):
        mail, chat = self.window('m1')['reply_thread'], self.window('wa1')['reply_thread']
        self.assertRegex(mail, r'^[a-f0-9]{12}$')
        self.assertRegex(chat, r'^[a-f0-9]{12}$')
        self.assertNotEqual(mail, chat)
        self.assertEqual(self.window('m1'), {'kind': 'email', 'to': 'Sam Lee <sam@client.example>', 'follow_up': False,
                                             'subject': 'Re: Acme contract', 'from': 'owner@acme.example',
                                             'people': {'to': ['Sam Lee <sam@client.example>'], 'cc': [], 'all': False},
                                             'senders': [{'account_id': 'w', 'from': 'owner@acme.example'}], 'signatures': {},
                                             'me': {'name': ''}, 'reply_thread': mail})
        self.assertEqual(self.window('m2')['subject'], 'Re: Acme contract')  # one Re:
        self.assertTrue(self.window('m2')['follow_up'])
        self.assertEqual(self.window('wa1'), {'kind': 'whatsapp', 'to': 'Robin', 'follow_up': False, 'reply_thread': chat})
        self.assertEqual((self.prompts, self.todos()), ([], []))  # opening it drafts nothing and makes no to-do

    def test_a_name_two_conversations_share_is_nobodys_alone(self):
        # what an older browser kept under a chat's name goes back only where it can't be another's (replyOld)
        self.assertEqual(self.window('wa1', named=True), {'alone': False}, 'no name to go by')
        later = '2026-10-19T09:00:00+00:00'
        self.store.commit_page('wa', {}, [
            event('wa', 'wa2', 'whatsapp.message', later, 'Robin', 'Still on?', sender_display='Robin', chat_id='3161@s.whatsapp.net', chat_name='Robin', message_id='M2'),
            event('wa', 'wa3', 'whatsapp.message', later, 'Kim', 'Hi', sender_display='Kim', chat_id='3162@s.whatsapp.net', chat_name='Kim', message_id='M3')])
        with self.store.connect() as db:
            self.ids.update({r['source_id']: r['id'] for r in db.execute('SELECT id,source_id FROM events')})
        self.assertEqual(self.window('wa2', named=True), {'alone': True}, 'one chat, however many messages')
        self.store.commit_page('wa', {}, [event('wa', 'wa4', 'whatsapp.message', later, 'Robin', 'Hello', sender_display='Robin',
                                                chat_id='3163@s.whatsapp.net', chat_name='Robin', message_id='M4')])
        self.assertEqual(self.window('wa2', named=True), {'alone': False})
        self.assertEqual(self.window('wa3', named=True), {'alone': True})

    def test_an_emails_window_has_the_owners_name_and_photo_for_their_own_messages(self):
        self.app.config['owner_name'] = 'Owner Lane'
        self.assertEqual(self.window('m1')['me'], {'name': 'Owner Lane'})  # no photo of them: their initials
        pic = 'api/person-photo?p=' + 'b' * 32
        with self.store.connect() as db:
            graph.ensure(db)
            db.execute("INSERT INTO graph_nodes(id,kind,name,strength,signals,info) VALUES('email:owner@acme.example','person','Owner Lane',1,1,?)",
                       (json.dumps({'identifiers': ['email:owner@acme.example'], 'profile': {'photo': pic}}),))
        self.assertEqual(self.window('m1')['me'], {'name': 'Owner Lane', 'pic': pic})
        self.assertNotIn('me', self.window('wa1'))  # a chat shows no photo of theirs

    def test_the_window_shows_the_photo_of_the_one_person_it_is_with(self):
        # the Graph's photo of the person, saved on this Machine, a chat's or an email's; none for a group, a guess or an
        # outside link
        pic = 'api/person-photo?p=' + 'a' * 32
        wa, mail = self.ids['wa1'], self.ids['m1']
        with self.store.connect() as db:
            graph.ensure(db)
            for node, info in (('p:robin', {'profile': {'photo': pic}}), ('p:sam', {'profile': {'photo': pic}}),
                               ('p:out', {'profile': {'photo': 'https://tracker.example/p.png'}})):
                db.execute("INSERT INTO graph_nodes(id,kind,name,strength,signals,info) VALUES(?,'person',?,1,1,?)", (node, node, json.dumps(info)))
            db.executemany('INSERT INTO graph_events(node_id,event_id,at,probable) VALUES(?,?,?,?)',
                           [('p:robin', wa, '', 0), ('p:out', wa, '', 1), ('p:sam', mail, '', 0)])
        self.assertEqual({k: self.window('wa1')[k] for k in ('pic', 'node')}, {'pic': pic, 'node': 'p:robin'})  # a tap opens their page
        self.assertEqual(self.window('m1')['pic'], pic)  # an email's head too
        with self.store.connect() as db:
            db.execute("UPDATE graph_events SET probable=0 WHERE node_id='p:out'")  # two people: a group, no one photo or page
        self.assertFalse({'pic', 'node'} & set(self.window('wa1')))
        with self.store.connect() as db:
            db.execute("DELETE FROM graph_events WHERE node_id='p:robin'")  # only a photo from outside: their page, no photo
        self.assertEqual(self.window('wa1')['node'], 'p:out')
        self.assertNotIn('pic', self.window('wa1'))

    def test_a_message_newer_than_the_graph_finds_its_person_by_their_identities(self):
        # the Graph links each message on its next build: till then the newest one in a chat (the one its Inbox row
        # opens) finds its person by who it is with (graph.touches, as the build reads it), never a guess; a Slack DM by
        # their member id, a channel message by its sender; a linked message keeps its links; no raw member id shows
        pic = 'api/person-photo?p=' + 'b' * 32
        self.app.config['accounts'].append({'id': 'sl', 'service': 'slack', 'boundary': 'work:Acme'})
        self.store.owner_user_ids = {'U0OWNER001'}
        dm = dict(channel_id='D1', channel_name='DM U09RAEFENN', conversation_type='dm')
        self.store.commit_page('sl', {}, [
            event('sl', 'd1', 'slack.message', '2026-10-23T09:00:00+00:00', 'DM', 'Got it', user_id='U09RAEFENN', message_ts='1.0', **dm),
            event('sl', 'd2', 'slack.message', '2026-10-23T09:05:00+00:00', 'DM', 'Sent', user_id='U0OWNER001', message_ts='2.0', **dm),
            event('sl', 'c1', 'slack.message', '2026-10-23T09:10:00+00:00', 'launch', 'Shipped', user_id='U09RAEFENN', message_ts='3.0',
                  channel_id='C1', channel_name='launch', conversation_type='channel'),
            event('sl', 'n1', 'slack.message', '2026-10-23T09:15:00+00:00', 'DM', 'Hi', user_id='U0NOBODY01', message_ts='4.0',
                  channel_id='D2', channel_name='DM U0NOBODY01', conversation_type='dm')])
        with self.store.connect() as db:
            self.ids = {r['source_id']: r['id'] for r in db.execute('SELECT id,source_id FROM events')}
            db.execute("INSERT INTO identity_names(identifier,name,checked_at) VALUES('slack:U09RAEFENN','Rae Fenn','2026-10-23')")
            graph.ensure(db)
            db.execute("INSERT INTO graph_nodes(id,kind,name,strength,signals,info) VALUES('email:rae@acme.example','person','Rae Fenn',1,1,?)",
                       (json.dumps({'identifiers': ['email:rae@acme.example', 'slack:U09RAEFENN'], 'profile': {'photo': pic}}),))
        for s in ('d1', 'd2'):  # theirs and the owner's own in the DM: the same person
            self.assertEqual({k: self.window(s).get(k) for k in ('node', 'pic')}, {'node': 'email:rae@acme.example', 'pic': pic}, s)
        info = self.app.action('message_info', {'event': self.ids['d1']}, owner_dashboard=True)
        self.assertEqual([p['id'] for p in info['people']], ['email:rae@acme.example'])  # its Profile
        with self.store.connect() as db:
            people = message_view.event_people(db, [self.ids['c1'], self.ids['n1']])
            # a channel's sender, with their photo; someone the Graph doesn't have yet: no page, nothing made up
            self.assertEqual(people, {self.ids['c1']: {'node': 'email:rae@acme.example', 'pic': pic}})
            # linked by the build: its links alone, to nobody too
            db.execute("INSERT INTO graph_events(node_id,event_id,at,probable) VALUES('email:rae@acme.example',?,'',1)", (self.ids['d1'],))
            self.assertEqual(message_view.event_people(db, [self.ids['d1']]), {})

    def test_a_new_message_takes_the_person_the_graph_linked_earlier_in_its_conversation(self):
        # first the person the build linked the conversation's latest earlier message to (one-to-one: any of its
        # messages; a channel: the same sender's), before any lookup by identity; a new conversation looks them up
        self.app.config['accounts'].append({'id': 'sl', 'service': 'slack', 'boundary': 'work:Acme'})
        self.store.owner_user_ids = {'U0OWNER001'}
        dm = dict(channel_id='D1', channel_name='DM U09RAEFENN', conversation_type='dm')
        channel = dict(channel_id='C1', channel_name='launch', conversation_type='channel')
        self.store.commit_page('sl', {}, [
            event('sl', 'd1', 'slack.message', '2026-10-23T09:00:00+00:00', 'DM', 'Got it', user_id='U0OWNER001', message_ts='1.0', **dm),
            event('sl', 'd2', 'slack.message', '2026-10-23T09:05:00+00:00', 'DM', 'Thanks', user_id='U09RAEFENN', message_ts='2.0', **dm),
            event('sl', 'c1', 'slack.message', '2026-10-23T09:00:00+00:00', 'launch', 'Shipped', user_id='U09RAEFENN', message_ts='3.0', **channel),
            event('sl', 'c2', 'slack.message', '2026-10-23T09:01:00+00:00', 'launch', 'Nice', user_id='U0KAIMORE1', message_ts='4.0', **channel),
            event('sl', 'c3', 'slack.message', '2026-10-23T09:10:00+00:00', 'launch', 'Again', user_id='U09RAEFENN', message_ts='5.0', **channel),
            event('sl', 'c4', 'slack.message', '2026-10-23T09:11:00+00:00', 'launch', 'Hm', user_id='U0NEWCOME1', message_ts='6.0', **channel),
            event('sl', 'n1', 'slack.message', '2026-10-23T09:15:00+00:00', 'DM', 'Hi', user_id='U0KAIMORE1', message_ts='7.0',
                  channel_id='D2', channel_name='DM U0KAIMORE1', conversation_type='dm')])
        with self.store.connect() as db:
            ids = {r['source_id']: r['id'] for r in db.execute('SELECT id,source_id FROM events')}
            graph.ensure(db)
            # Rae's person has no Slack identifier (a lookup by identity finds no one): only the earlier links find her
            for node, identifiers in (('p:rae', ['email:rae@acme.example']), ('p:kai', ['slack:U0KAIMORE1'])):
                db.execute("INSERT INTO graph_nodes(id,kind,name,strength,signals,info) VALUES(?,'person',?,1,1,?)",
                           (node, node, json.dumps({'identifiers': identifiers})))
            db.executemany("INSERT INTO graph_events(node_id,event_id,at,probable) VALUES(?,?,'',0)",
                           [('p:rae', ids['d1']), ('p:rae', ids['c1']), ('p:kai', ids['c2'])])
            read = []
            db.set_trace_callback(lambda sql: 'FROM events e WHERE' in sql and read.append(sql))
            people = message_view.event_people(db, [ids[s] for s in ('d2', 'c3', 'c4', 'n1')])
            db.set_trace_callback(None)
            # the DM's newest (theirs, after the owner's linked one) and Rae's next in the channel, never Kai's link
            # there; a newcomer with nothing linked and no identity known: no one; a new DM: by identity
            self.assertEqual({k: v['node'] for k, v in people.items()}, {ids['d2']: 'p:rae', ids['c3']: 'p:rae', ids['n1']: 'p:kai'})
            # each one read: the conversation's messages by its index, never a walk over the account's
            self.assertEqual(len(read), 4)
            for sql in read:
                plan = [r[3] for r in db.execute('EXPLAIN QUERY PLAN ' + sql) if r[3].startswith(('SEARCH e', 'SCAN e'))]
                self.assertEqual(plan, ['SEARCH e USING INDEX events_channel (<expr>=?)'], sql)

    def test_an_email_says_who_left_since_that_message(self):
        """machine/people/departures.py: only when their automatic reply came after it."""
        with self.store.connect() as db:
            day = db.execute('SELECT occurred_at FROM events WHERE id=?', (self.ids['m1'],)).fetchone()[0][:10]
        ask = lambda said_on: self.app.message_reply_action('message_reply', {'event': self.ids['m1']}, True)  # noqa: E731
        for said_on, shown in ((day, True), ('2020-01-01', False)):
            with mock.patch.object(departures, 'left', lambda db, addresses, on=said_on: {a: {'address': a, 'said_on': on} for a in addresses}):
                self.assertEqual(bool(ask(said_on).get('left')), shown)
        self.assertNotIn('left', ask(None))

    def test_an_emails_people_each_open_their_graph_page(self):
        # by address, as the Graph has them; someone it doesn't know, or an address two people share, opens no page
        pic = 'api/person-photo?p=' + 'a' * 32
        with self.store.connect() as db:
            graph.ensure(db)
            for node, ids, info in (('p:sam', ['email:sam@client.example'], {'profile': {'photo': pic}}),
                                    ('p:theo', ['email:theo@north.example'], {}),
                                    ('p:lee1', ['email:lee@client.example'], {}), ('p:lee2', ['email:lee@client.example'], {})):
                db.execute("INSERT INTO graph_nodes(id,kind,name,strength,signals,info) VALUES(?,'person',?,1,1,?)",
                           (node, node, json.dumps({**info, 'identifiers': ids})))
        self.assertEqual(self.window('m1')['nodes'], {'sam@client.example': {'node': 'p:sam', 'pic': pic}})
        self.assertEqual(self.window('m3')['nodes'], {'sam@client.example': {'node': 'p:sam', 'pic': pic},
                                                      'theo@north.example': {'node': 'p:theo'}})
        with self.store.connect() as db:
            db.execute('DELETE FROM graph_nodes')
        self.assertNotIn('nodes', self.window('m1'))  # no one known: no links

    def test_conversation_info_is_what_the_graph_links_the_thread_to(self):
        # people (role, organization), organizations, open projects and to-dos, from the whole thread's links; a guess
        # (probable) and a closed project show nowhere; each part only when it has something
        self.store.commit_page('w', {}, [  # a thread: the one asked about, and the message before it
            event('w', 't1', 'gmail.message', '2026-10-23T09:00:00+00:00', 'Pricing', 'Our pricing?', thread_id='th1',
                  **{'from': 'Sam Lee <sam@client.example>', 'to': 'owner@acme.example', 'message-id': '<t1@client.example>'}),
            event('w', 't2', 'gmail.message', '2026-10-23T10:00:00+00:00', 'Re: Pricing', 'Sent it.', thread_id='th1', from_me=True,
                  **{'from': 'Owner <owner@acme.example>', 'to': 'Sam Lee <sam@client.example>', 'message-id': '<t2@acme.example>'})])
        with self.store.connect() as db:
            self.ids.update({r['source_id']: r['id'] for r in db.execute('SELECT id,source_id FROM events')})
        m1, m2, m3 = self.ids['t1'], self.ids['t2'], self.ids['m3']
        # no Graph yet: only who it's with, by name and address, no page
        self.assertEqual(self.app.action('message_info', {'event': m2}, owner_dashboard=True),
                         {'people': [{'name': 'Sam Lee', 'addr': 'sam@client.example'}], 'head': {'line': 'sam@client.example'}})
        with self.store.connect() as db:
            graph.ensure(db)
            for node, kind, info in (('p:sam', 'person', {'role': 'buyer', 'org': 'o:client', 'identifiers': ['email:sam@client.example']}), ('o:client', 'org', {}),
                                     ('o:guess', 'org', {}), ('project:1', 'project', {}), ('project:2', 'project', {'closed_at': 'x'})):
                db.execute('INSERT INTO graph_nodes(id,kind,name,strength,signals,info) VALUES(?,?,?,1,1,?)',
                           (node, kind, node.split(':')[1].title(), json.dumps(info)))
            db.executemany('INSERT INTO graph_events(node_id,event_id,at,probable,direct) VALUES(?,?,?,?,1)',
                           [('p:sam', m1, 'x', 0), ('o:guess', m1, 'x', 1), ('project:1', m1, 'x', 0), ('project:2', m1, 'x', 0), ('p:sam', m3, 'x', 0)])
            for sid, status, ids, at in (('a' * 16, 'pending', [m1], '1'), ('b' * 16, 'pending', [m3], '2'), ('c' * 16, 'completed', [m1], '3'),
                                         ('d' * 16, 'rejected', [m1], '4')):
                db.execute('INSERT INTO suggestions(id,dedupe_key,title,body,event_ids,account_ids,status,created_at) VALUES(?,?,?,?,?,?,?,?)',
                           (sid, sid, 'To-do ' + sid[0], '', json.dumps(ids), '[]', status, at))
        info = self.app.action('message_info', {'event': m2}, owner_dashboard=True)
        # an email's people are the ones on it, with their address: Sam, the Graph's person for his
        self.assertEqual([(p['id'], p['role'], p['org']['id'], p['addr']) for p in info['people']], [('p:sam', 'buyer', 'o:client', 'sam@client.example')])
        self.assertEqual(info['orgs'], [{'id': 'o:client', 'name': 'Client'}])
        self.assertEqual(info['projects'], [{'id': 'project:1', 'name': '1'}])
        # on the thread, then on Sam's other message (theirs too), newest first; then the done one
        self.assertEqual(info['todos'], [{'id': 'b' * 16, 'title': 'To-do b'}, {'id': 'a' * 16, 'title': 'To-do a'},
                                         {'id': 'c' * 16, 'title': 'To-do c', 'done': True}])
        with self.assertRaises(OwnerError):
            self.app.action('message_info', {'event': m2}, owner_dashboard=False)

    def test_conversation_info_has_the_heads_person_and_opens_from_the_viewer_too(self):
        # the head opens the info now, so the one person it shows is always there, first, their page a tap away, even
        # when the info's own people leave them out (a link that isn't direct, a teammate); never twice
        pic = 'api/person-photo?p=' + 'b' * 32
        wa, cal = self.ids['wa1'], self.ids['cal']
        info = lambda i: self.app.action('message_info', {'event': i}, owner_dashboard=True)
        self.assertEqual(info(wa), {})  # no Graph yet: nothing, and no error
        with self.store.connect() as db:
            graph.ensure(db)
            for node, info_ in (('p:robin', {'role': 'Friend', 'profile': {'photo': pic}}), ('p:sam', {})):
                db.execute("INSERT INTO graph_nodes(id,kind,name,strength,signals,info) VALUES(?,'person',?,1,1,?)",
                           (node, node.split(':')[1].title(), json.dumps(info_)))
            db.execute("INSERT INTO graph_events(node_id,event_id,at,probable,direct) VALUES('p:robin',?,'x',0,0)", (wa,))
        self.assertEqual(info(wa), {'people': [{'id': 'p:robin', 'name': 'Robin', 'role': 'Friend', 'pic': pic}]})
        with self.store.connect() as db:
            db.execute("UPDATE graph_events SET direct=1 WHERE node_id='p:robin'")
        self.assertEqual([p['id'] for p in info(wa)['people']], ['p:robin'])
        # the message viewer's ⋮: a message that can't be answered here gets what the Graph links to it
        with self.store.connect() as db:
            db.execute("INSERT INTO graph_events(node_id,event_id,at,probable,direct) VALUES('p:sam',?,'x',0,1)", (cal,))
        self.assertEqual([p['id'] for p in info(cal)['people']], ['p:sam'])
        with self.store.connect() as db:
            db.execute('UPDATE events SET deleted=1 WHERE id=?', (cal,))
        for gone in (cal, 999999):  # a deleted message or none at all: refused
            with self.assertRaisesRegex(OwnerError, 'can’t be answered from here'):
                info(gone)
        with self.assertRaises(OwnerError):
            self.app.action('message_info', {'event': wa}, owner_dashboard=False)

    def test_conversation_info_tops_with_their_number_and_lists_media_links_files_and_every_org(self):
        # the line under the name at the top: a WhatsApp chat's number, else the Graph's address for them, an email's one
        # address; what the messages carry, newest first: photos, a chat's links (never an email's: its sender's tracking
        # and footer) and an email's files; every organization the Graph has for its people, the one named as the person
        # too (a personal domain), each with its domain, and one the Graph doesn't have never
        info = lambda i: self.app.action('message_info', {'event': i}, owner_dashboard=True)
        photo, chat = {'id': 'wp_' + '1' * 20, 'size': 10 ** 7, 'mime': 'image/jpeg'}, dict(sender_display='Kai Berg', chat_id='15550100123@s.whatsapp.net')
        self.store.commit_page('wa', {}, [
            event('wa', 'n1', 'whatsapp.message', '2026-10-20T09:00:00+00:00', 'Kai Berg', 'The lamp: https://shop.example/p/oak-desk-lamp/930.', message_id='N1', **chat),
            event('wa', 'n2', 'whatsapp.message', '2026-10-20T09:01:00+00:00', 'Kai Berg', 'Sent image', message_id='N2', photo=photo, **chat)])
        self.store.commit_page('w', {}, [event('w', 'f1', 'gmail.message', '2026-10-21T09:00:00+00:00', 'Plan', 'See https://track.example/x', thread_id='th9',
                                               attachments=[{'name': 'Plan.pdf', 'type': 'application/pdf'}, {'type': 'image/png'}],
                                               **{'from': 'Sam Lee <sam@client.example>', 'to': 'owner@acme.example', 'message-id': '<f1@client.example>'})])
        with self.store.connect() as db:
            self.ids.update({r['source_id']: r['id'] for r in db.execute('SELECT id,source_id FROM events')})
            graph.ensure(db)
            for node, kind, name, info_ in (('p:kai', 'person', 'Kai Berg', {'org': 'org:kaiberg.example', 'identifiers': ['wa:15550100123', 'email:kai@kaiberg.example']}),
                                            ('p:lu', 'person', 'Lu Chen', {'identifiers': ['wa:15550100999']}),
                                            ('org:kaiberg.example', 'org', 'Kai Berg', {'domain': 'kaiberg.example'}),
                                            ('org:north.example', 'org', 'North', {'domain': 'north.example'})):
                db.execute('INSERT INTO graph_nodes(id,kind,name,strength,signals,info) VALUES(?,?,?,1,1,?)', (node, kind, name, json.dumps(info_)))
            db.executemany("INSERT INTO graph_events(node_id,event_id,at,probable,direct) VALUES('p:kai',?,'x',0,1)", [(self.ids['n1'],), (self.ids['n2'],)])
            db.executemany("INSERT INTO graph_links(a,b,kind,strength) VALUES('p:kai',?,'member',1)", [('org:north.example',), ('org:gone.example',)])
        found = info(self.ids['n2'])
        self.assertEqual(found['head'], {'line': '+15550100123'})
        self.assertEqual((found['media'], found['links']), ([{'id': 'wp_' + '1' * 20, 'alt': ''}], ['https://shop.example/p/oak-desk-lamp/930']))
        self.assertNotIn('files', found)
        self.assertEqual(found['orgs'], [{'id': 'org:kaiberg.example', 'name': 'Kai Berg', 'domain': 'kaiberg.example'},
                                         {'id': 'org:north.example', 'name': 'North', 'domain': 'north.example'}])
        # the Graph's for them when the chat has no number: an address first, else a number; neither, no line
        with self.store.connect() as db:
            self.assertEqual([message_view.head_line(db, 'telegram.message', {}, n) for n in ('p:kai', 'p:lu', 'p:none', None)],
                             ['kai@kaiberg.example', '+15550100999', None, None])
        mail = info(self.ids['f1'])
        self.assertEqual((mail['head'], mail['files']), ({'line': 'sam@client.example'}, [{'name': 'Plan.pdf', 'type': 'application/pdf', 'event': self.ids['f1']}]))
        self.assertNotIn('links', mail)

    def test_a_group_shows_the_group_its_members_and_each_senders_photo(self):
        # a WhatsApp group: the head shows the group (no member's photo or page), Conversation info its members (everyone
        # seen writing, newest first, the owner never), and each sender's own photo beside their name in the thread
        pic = 'api/person-photo?p=' + 'c' * 32
        group = dict(chat_id='grp1@g.us', chat_name='Booth crew')
        self.store.commit_page('wa', {}, [
            event('wa', f'g{i}', 'whatsapp.message', f'2026-10-19T09:0{i}:00+00:00', 'Booth crew', text, message_id=f'G{i}',
                  sender_display=who, **group, **({'from_me': True} if who == 'You' else {}))
            for i, (who, text) in enumerate((('Mira Stone', 'Who brings the banner?'), ('Owen Hart', 'I can.'),
                                             ('Mira Stone', 'Great, thanks.'), ('You', 'See you there.')), 1)])
        with self.store.connect() as db:
            self.ids = {r['source_id']: r['id'] for r in db.execute('SELECT id,source_id FROM events')}
            graph.ensure(db)
            db.execute("INSERT INTO graph_nodes(id,kind,name,strength,signals,info) VALUES('p:mira','person','Mira Stone',1,1,?)",
                       (json.dumps({'role': 'Designer', 'profile': {'photo': pic}}),))
            for s in ('g1', 'g3'):  # a group message links its sender alone
                db.execute("INSERT INTO graph_events(node_id,event_id,at,probable,direct) VALUES('p:mira',?,'x',0,1)", (self.ids[s],))
        head = self.window('g3')
        self.assertEqual((head['to'], head.get('group')), ('Booth crew', True))
        self.assertNotIn('pic', head)
        self.assertNotIn('node', head)
        views = {v['event_id']: v for v in self.store.event_views([self.ids[s] for s in ('g1', 'g2', 'g4')])}
        self.assertEqual([views[self.ids[s]].get('pic') for s in ('g1', 'g2', 'g4')], [pic, None, None])
        people = self.app.action('message_info', {'event': self.ids['g3']}, owner_dashboard=True)['people']
        self.assertEqual([(p.get('id'), p['name'], p.get('role'), p.get('pic') or p.get('photo')) for p in people],  # card_people's: photo
                         [('p:mira', 'Mira Stone', 'Designer', pic), (None, 'Owen Hart', None, None)])
        # a one-to-one chat keeps its person's head; an email to several people shows the group
        self.assertNotIn('group', self.window('wa1'))
        self.assertEqual(self.window('m3').get('group'), ['Sam', 'Lee', 'Theo'])  # by first name, the owner never
        self.assertNotIn('group', self.window('m1'))
        # every chat source's groups and channels, and their one-to-one chats
        cases = [('slack.message', {'channel_id': 'C01'}, True), ('slack.message', {'channel_id': 'G01'}, True),
                 ('slack.message', {'channel_id': 'D01'}, False), ('telegram.message', {'chat_kind': 'group'}, True),
                 ('telegram.message', {'chat_kind': 'dm'}, False), ('signal.message', {'chat_kind': 'group'}, True),
                 ('teams.message', {'chat_kind': 'meeting'}, True), ('teams.message', {'chat_kind': 'oneOnOne'}, False),
                 ('whatsapp.message', {'chat_id': 'grp1@g.us'}, True), ('whatsapp.message', {'chat_id': '3161@s.whatsapp.net'}, False)]
        self.assertEqual([message_view.in_group(k, m) for k, m, _ in cases], [want for *_, want in cases])

    def test_a_slack_channel_is_titled_by_the_channel_never_by_who_wrote_last(self):
        # the reply window's head names the conversation as its Inbox row does (inbox.conversation_title): "#channel", a
        # group DM's members; the newest message's sender only says where the reply goes
        self.app.config['accounts'].append({'id': 'sl', 'service': 'slack', 'boundary': 'work:Acme'})
        self.store.owner_user_ids = {'U0OWNER001'}
        self.app.config['owner_name'] = 'Owner Lane'  # the group DM's slug names the owner too: never listed
        self.store.commit_page('sl', {}, [
            event('sl', 'c1', 'slack.message', '2026-10-23T09:00:00+00:00', 'launch', 'Notes are in', user_id='U0OWNER001', message_ts='1.0',
                  channel_id='C1', channel_name='launch'),
            event('sl', 'c2', 'slack.message', '2026-10-23T09:05:00+00:00', 'launch', 'Reading now', user_id='U09RAEFENN', message_ts='2.0',
                  channel_id='C1', channel_name='launch'),
            event('sl', 'g1', 'slack.message', '2026-10-23T09:10:00+00:00', 'mpdm', 'Lunch?', user_id='U09RAEFENN', message_ts='3.0',
                  channel_id='G1', channel_name='mpdm-owner--rae--noor-1')])
        with self.store.connect() as db:
            db.execute("INSERT INTO identity_names(identifier,name,checked_at) VALUES('slack:U09RAEFENN','Rae Fenn','2026-10-23')")
            self.ids = {r['source_id']: r['id'] for r in db.execute('SELECT id,source_id FROM events')}
        head = self.window('c2')
        self.assertEqual((head['to'], head.get('group')), ('#launch', True))
        self.assertNotIn('pic', head)
        self.assertEqual(self.window('g1')['to'], 'Rae, Noor')
        # the reply still answers who wrote it (reply_target), in its thread there
        self.send('c2', body='Thanks')
        [todo] = self.todos()
        draft = json.loads(todo['next_action'])
        self.assertEqual((draft['kind'], draft['user_id'], draft['to_name']), ('slack', 'U09RAEFENN', 'Rae Fenn'))

    def test_draft_it_for_me_fills_the_box_and_keeps_nothing(self):
        self.assertEqual(self.window('m1', draft=True)['body'], 'Thanks Sam, I will read it today.')
        self.assertIn('Here is the contract.', self.prompts[0])
        self.assertEqual(self.todos(), [])
        self.app.ask_model = lambda config, text: 'not json'
        with self.assertRaisesRegex(OwnerError, 'Couldn’t draft it'):
            self.window('m1', draft=True)

    def test_send_keeps_exactly_what_the_window_showed(self):
        sent = self.send('m1', subject='Re: Acme contract', body='Thanks, reading it now.')
        [todo] = self.todos()
        self.assertEqual(todo['id'], sent['suggestion_id'])
        self.assertEqual(todo['owner_words'], 'Reply to Sam Lee')
        self.assertEqual(json.loads(todo['account_ids']), ['w'])
        self.assertIn(self.ids['m1'], json.loads(todo['event_ids']))  # the message is its evidence
        draft = json.loads(todo['next_action'])
        self.assertEqual((draft['to'], draft['subject'], draft['body'], draft['in_reply_to'], draft['revision']),
                         (['sam@client.example'], 'Re: Acme contract', 'Thanks, reading it now.', '<m1@client.example>', sent['revision']))
        self.assertEqual(self.jobs(), [])  # nothing goes out until the window's Send is confirmed, as every draft's
        self.store.confirm_action(sent['suggestion_id'], sent['revision'], 'tap-1', 'dashboard')
        self.assertEqual(self.jobs(), [(sent['suggestion_id'], 'queued')])
        chat = self.send('wa1', body='Friday works.')
        [draft] = [json.loads(t['next_action']) for t in self.todos() if t['id'] == chat['suggestion_id']]
        self.assertEqual((draft['kind'], draft['chat_id'], draft['body']), ('whatsapp', '3161@s.whatsapp.net', 'Friday works.'))

    def queued_reply(self, hold=None, approval='tap-1'):
        reply = self.send('wa1', body='Friday works.')
        self.store.confirm_action(reply['suggestion_id'], reply['revision'], approval, 'dashboard', hold=hold)
        return reply

    def reply_state(self, reply):
        return self.app.action('message_reply_status', reply, owner_dashboard=True)

    def cancel_reply(self, key):
        return self.app.action('cancel_send', key, owner_dashboard=True)['status']

    def test_cancel_queued_reply_before_worker_wakes(self):
        reply = self.queued_reply(hold=90)
        key = self.reply_state(reply)['cancel_send']
        self.assertEqual(self.cancel_reply(key), 'cancelled')
        self.assertEqual(self.cancel_reply(key), 'cancelled')  # a response lost after the write
        self.assertIsNone(self.app.action_step(object()))  # no transport call, even preflight
        self.assertEqual(self.reply_state(reply), {'state': 'cancelled'})
        with self.store.connect() as db:
            job = db.execute('SELECT * FROM action_jobs WHERE id=?', (key['job_id'],)).fetchone()
            self.assertEqual((job['status'], job['retry_at'], job['message_id']), ('cancelled', None, None))
            self.assertEqual(json.loads(job['payload'])['body'], 'Friday works.')
            decisions = db.execute("SELECT actor,source FROM decisions WHERE choice='cancel_send'").fetchall()
            self.assertEqual([tuple(r) for r in decisions], [('owner', 'dashboard')])
        events = [i['text'] for i in self.app.card_chat(reply['suggestion_id'])['items'] if i['kind'] == 'event']
        self.assertEqual(events.count('Canceled'), 1)
        self.assertNotIn('Send canceled', events)
        self.store.confirm_action(reply['suggestion_id'], reply['revision'], 'tap-2', 'dashboard')
        self.assertEqual(self.cancel_reply(key), 'too_late')
        self.assertEqual(self.reply_state(reply)['cancel_send']['approval_id'], 'tap-2')

    def test_cancel_and_worker_admission_are_mutually_exclusive(self):
        for worker_first in (False, True):
            with self.subTest(worker_first=worker_first):
                reply = self.queued_reply(approval=f'tap-{worker_first}')
                key = self.reply_state(reply)['cancel_send']
                entered, unpause = threading.Event(), threading.Event()
                sent = []

                def barrier():
                    entered.set()
                    if not unpause.wait(10):
                        raise AssertionError('test did not release the worker')

                def preflight(action):
                    if not worker_first:
                        barrier()  # worker already read queued and is about to try to admit it

                def send(action, job):
                    sent.append(job['id'])
                    barrier()  # the worker committed sending before it called the transport
                    return {'message_id': 'whatsapp:fixture-receipt'}

                transport = SimpleNamespace(preflight=preflight, send=send)
                with ThreadPoolExecutor(1) as worker:
                    outcome = worker.submit(self.app.action_step, transport, replies='whatsapp')
                    try:
                        self.assertTrue(entered.wait(10))
                        state = self.reply_state(reply)
                        self.assertEqual('cancel_send' in state, not worker_first)
                        self.assertEqual(self.cancel_reply(key), 'too_late' if worker_first else 'cancelled')
                    finally:
                        unpause.set()
                    self.assertEqual(outcome.result(timeout=10), 'sent' if worker_first else 'skipped')
                self.assertEqual(sent, [key['job_id']] if worker_first else [])

    def test_fast_send_retry_can_be_cancelled_before_its_next_attempt(self):
        reply = self.queued_reply()
        key = self.reply_state(reply)['cancel_send']
        attempts = []

        def send(action, job):
            attempts.append(job['id'])
            return {'not_sent': True}  # the WhatsApp store was busy; the transport made no write

        transport = SimpleNamespace(preflight=lambda action: None, send=send)
        self.assertEqual(self.app.action_step(transport, replies='whatsapp'), 'waiting')
        self.assertEqual(self.reply_state(reply)['cancel_send'], key)
        self.assertEqual(self.cancel_reply(key), 'cancelled')
        self.assertIsNone(self.app.action_step(transport, replies='whatsapp'))
        self.assertEqual(attempts, [key['job_id']])

    def test_worker_cannot_admit_a_new_approval_with_its_old_preflight(self):
        reply = self.queued_reply()
        key = self.reply_state(reply)['cancel_send']

        def preflight(action):
            self.assertEqual(self.cancel_reply(key), 'cancelled')
            self.store.confirm_action(reply['suggestion_id'], reply['revision'], 'tap-2', 'dashboard')

        sent = []
        transport = SimpleNamespace(preflight=preflight, send=lambda *args: sent.append(args))
        self.assertEqual(self.app.action_step(transport), 'skipped')
        self.assertEqual(sent, [])
        self.assertEqual(self.reply_state(reply)['cancel_send'], {**key, 'approval_id': 'tap-2'})

    def test_only_pre_dispatch_message_jobs_offer_cancel(self):
        for status in ('local_preparation', 'paused', 'blocked', 'sending', 'uncertain', 'failed', 'sent'):
            with self.subTest(status=status):
                reply = self.queued_reply(approval='tap-' + status)
                key = self.reply_state(reply)['cancel_send']
                with self.store.connect() as db:
                    db.execute('UPDATE action_jobs SET status=? WHERE id=?', (status, key['job_id']))
                safe = status in ('local_preparation', 'paused', 'blocked')
                self.assertEqual('cancel_send' in self.reply_state(reply), safe)
                self.assertEqual(self.cancel_reply(key), 'cancelled' if safe else 'too_late')

    def test_whatsapp_composer_does_not_quote_an_earlier_message(self):
        for i, from_me in enumerate((True, False), start=2):
            with self.subTest(from_me=from_me):
                self.store.commit_page('wa', {}, [
                    event('wa', f'wa{i}', 'whatsapp.message', f'2026-10-18T09:0{i}:00+00:00', 'Robin', 'Another message.',
                          chat_id='3161@s.whatsapp.net', message_id=f'M{i}', from_me=from_me)])
                # Inbox and a to-do's conversation both send from this window. Its event locates the chat.
                chat = self.send('wa1', body='Friday works.')
                self.store.confirm_action(chat['suggestion_id'], chat['revision'], f'tap-{i}', 'dashboard')
                with self.store.connect() as db:
                    payload = db.execute('SELECT payload FROM action_jobs WHERE suggestion_id=?', (chat['suggestion_id'],)).fetchone()[0]
                self.assertNotIn('quote', json.loads(payload))

    def test_a_quotes_date_is_in_the_owners_language(self):
        view = {'occurred_at': '2026-12-08T13:00:00+00:00', 'from': 'Sam Lee <sam@client.example>', 'title': 'Plan', 'to': 'Ann <ann@acme.example>', 'body': 'Hi.'}
        self.addCleanup(locale_prefs.configure, {})
        with mock.patch.object(timeutil, 'local_tz', return_value=ZoneInfo('Europe/Brussels')):
            for config, date in (({}, 'Tue, Dec 8, 2026 at 14:00'), ({'language': 'nl', 'locale': 'nl-BE'}, 'di 8 dec 2026 om 14:00'),
                                 ({'language': 'fr', 'locale': 'fr-FR'}, 'mar. 8 déc. 2026 à 14:00')):
                locale_prefs.configure(config)
                self.assertIn(date, message_reply.quoted(view, 'me@acme.example')['wrote'])
                self.assertIn(date, message_reply.forwarded(view, 'me@acme.example')['forward'][1])

    def test_reply_all_and_the_recipients_the_window_shows_are_the_ones_it_sends_to(self):
        # Reply all, as a mail app's: everyone else it went to in Cc, never the owner; the window starts on it when the
        # message had a Cc of someone else
        people = self.window('m3')['people']
        self.assertEqual(people, {'to': ['Sam Lee <sam@client.example>'], 'cc': ['Lee Park <lee@client.example>', 'Theo Park <theo@north.example>'],
                                  'all': True})
        # Send takes the chips the window shows: To, Cc and a Bcc added, each an address, into the mail's headers
        sent = self.send('m3', subject='Re: Pilot plan', body='Looks good.', to=people['to'], cc=people['cc'][1:], bcc=['ops@acme.example'])
        [draft] = [json.loads(t['next_action']) for t in self.todos() if t['id'] == sent['suggestion_id']]
        self.assertEqual((draft['to'], draft['cc'], draft['bcc']), (['sam@client.example'], ['theo@north.example'], ['ops@acme.example']))
        mail = email.message_from_bytes(next_actions.mime_bytes(draft, {'rfc_message_id': '<id@x>'}))
        self.assertEqual((mail['To'], mail['Cc']), ('sam@client.example', 'theo@north.example'))
        # the message answered quoted under the reply, as Gmail quotes it: "On <date>, <name> wrote:" over it
        self.assertRegex(draft['quote']['wrote'], r'^On \w{3}, \w{3} \d{1,2}, \d{4} at \d\d:\d\d, Sam Lee <sam@client\.example> wrote:$')
        text, page = (part.get_payload(decode=True).decode().replace('\r\n', '\n') for part in mail.walk() if part.get_content_maintype() == 'text')
        said = [line for line in draft['quote']['text'].splitlines() if line.strip()]
        self.assertTrue(said)
        self.assertIn('Looks good.\n', text)
        self.assertIn(draft['quote']['wrote'] + '\n' + '\n'.join(('> ' + line).rstrip() for line in draft['quote']['text'].strip().splitlines()), text)
        self.assertIn('<blockquote class="gmail_quote"', page)
        self.assertLess(page.index('Looks good.'), page.index('gmail_quote'))
        # Reply: no Cc
        sent = self.send('m3', subject='Re: Pilot plan', body='Thanks.', to=people['to'], cc=[])
        [draft] = [json.loads(t['next_action']) for t in self.todos() if t['id'] == sent['suggestion_id']]
        self.assertEqual((draft['to'], draft.get('cc') or []), (['sam@client.example'], []))
        # every chip taken out of To, or none an address: refused, nothing kept
        for to in ([], ['not an address']):
            with self.assertRaisesRegex(OwnerError, 'Add who it goes to first'):
                self.send('m3', subject='Re: Pilot plan', body='Hi', to=to)
        self.assertEqual(len(self.todos()), 2)

    def test_reply_all_keeps_everyone_however_many(self):
        """35 people on a mail: the window, the draft to confirm and what goes out all name every one of them. Past what a
        mail service takes in one message it says so, with nothing kept to send."""
        crowd = [f'person{n}@club.example' for n in range(34)]
        self.store.commit_page('w', {}, [event('w', 'big', 'gmail.message', '2026-10-21T09:00:00+00:00', 'Summer party', 'Who can come?',
                                               **{'from': 'Sam Lee <sam@club.example>', 'to': 'owner@acme.example, ' + ', '.join(crowd[:4]),
                                                  'cc': ', '.join(crowd[4:]), 'message-id': '<big@club.example>', 'thread_id': 'tb'})])
        with self.store.connect() as db:
            self.ids['big'] = db.execute("SELECT id FROM events WHERE source_id='big'").fetchone()[0]
        people = self.window('big')['people']
        self.assertEqual((people['to'], people['cc'], people['all']), (['Sam Lee <sam@club.example>'], crowd, True))
        sent = self.send('big', subject='Re: Summer party', body='I can.', to=people['to'], cc=people['cc'], bcc=[])
        action = json.loads(next(r for r in self.todos() if r['id'] == sent['suggestion_id'])['next_action'])
        self.assertEqual((action['to'], action['cc']), (['sam@club.example'], crowd))
        self.assertIn(', '.join(crowd), next_actions.email_preview(action))
        self.assertEqual(next_actions.mime_bytes(action, {'rfc_message_id': '<x@acme.example>'}).replace(b'\r\n', b'').count(b'person'), 34)
        before = len(self.todos())
        with self.assertRaisesRegex(OwnerError, 'at most 500 people. This one has 501'):
            self.send('big', subject='Re: Summer party', body='I can.', to=people['to'], cc=[f'p{n}@club.example' for n in range(500)])
        self.assertEqual(len(self.todos()), before)

    def test_reply_all_never_goes_to_any_of_the_owners_own_addresses(self):
        # an alias Gmail sends as and an address found as the owner's are the owner's too: never in To or Cc
        self.app.config['owner_emails'] = ['me@acme.example', 'ann@home.example', 'sales@acme.example']
        with self.store.connect() as db:
            own_addresses.save_fetched(db, 'w', [{'address': 'owner@acme.example', 'primary': True, 'verified': True},
                                                 {'address': 'sales@acme.example', 'alias': True, 'verified': True}], '2026-10-20T00:00:00+00:00')
        self.store.commit_page('w', {}, [event('w', 'm4', 'gmail.message', '2026-10-22T10:00:00+00:00', 'Booth', 'Who brings the banner?',
            **{'from': 'Sam Lee <sam@client.example>', 'to': 'Sales <sales@acme.example>, Ann <ann@home.example>',
               'cc': 'Me <ME@acme.example>, Theo Park <theo@north.example>, Owner <owner@acme.example>', 'message-id': '<m4@client.example>'}),
            event('w', 'm5', 'gmail.message', '2026-10-22T11:00:00+00:00', 'Re: Booth', 'I can.',
            **{'from': 'Sales <sales@acme.example>', 'to': 'Sam Lee <sam@client.example>, ann@home.example',
               'cc': 'me@acme.example, Theo Park <theo@north.example>', 'labels': ['SENT'], 'message-id': '<m5@acme.example>'})])
        with self.store.connect() as db:
            self.ids.update({r['source_id']: r['id'] for r in db.execute('SELECT id,source_id FROM events')})
        self.assertEqual(self.window('m4')['people'], {'to': ['Sam Lee <sam@client.example>'], 'cc': ['Theo Park <theo@north.example>'], 'all': True})
        self.assertEqual(self.window('m5')['people']['to'], ['Sam Lee <sam@client.example>'])  # a follow-up on their own: them, not the owner
        self.assertNotIn('acme.example>', ' '.join(self.window('m5')['people']['cc']))
        # From: the mailbox, then the alias Gmail confirms
        self.assertEqual(self.window('m4')['senders'], [{'account_id': 'w', 'from': 'owner@acme.example'}, {'account_id': 'w', 'from': 'sales@acme.example'}])

    def test_the_subject_says_re_as_gmail_writes_it(self):
        for title, want in (('RE: Booth', 'Re: Booth'), ('re:Booth', 'Re: Booth'), ('Re: Booth', 'Re: Booth'), ('Booth', 'Re: Booth'),
                            ('AW: Stand', 'AW: Stand'), ('', 'Re:')):
            self.assertEqual(reply_target.reply_subject(title), want, title)

    def test_the_window_shows_each_mailboxs_signature_and_sends_from_the_one_picked(self):
        root = Path(self.temp.name)
        self.app.config['database'] = str(root / 'e.sqlite')
        (root / 'signatures.json').write_text(json.dumps({'w': {'html': '<p>Ann Owner<br>Acme</p>', 'source': 'owner', 'updated_at': '2026-10-20'}}))
        self.app.config['accounts'].append({'id': 'p', 'service': 'gmail', 'boundary': 'personal:me', 'email': 'ann@home.example', 'transport': 'gog'})
        got = self.window('m3')
        self.assertEqual(got['senders'], [{'account_id': 'w', 'from': 'owner@acme.example'}, {'account_id': 'p', 'from': 'ann@home.example'}])
        self.assertEqual(got['signatures'], {'w': 'Ann Owner\nAcme'})
        sent = self.send('m3', subject='Re: Pilot plan', body='Will do.', to=got['people']['to'], account_id='p')
        [draft] = [json.loads(t['next_action']) for t in self.todos() if t['id'] == sent['suggestion_id']]
        self.assertEqual((draft['account_id'], draft['in_reply_to']), ('p', '<m3@client.example>'))  # still in the thread
        with self.assertRaisesRegex(OwnerError, 'Pick a mailbox'):  # never from one that can't send
            self.send('m3', subject='Re: Pilot plan', body='Will do.', to=got['people']['to'], account_id='wa')

    def files_setup(self):
        root = Path(self.temp.name)
        self.app.config.update(database=str(root / 'e.sqlite'), attachment_dir=str(root / 'store'), open_attachment_dir=str(root / 'open'))

    def upload(self, key, name, data):
        import base64
        return self.app.action('chat_upload', {'draft': key, 'name': name, 'data': base64.b64encode(data).decode()}, owner_dashboard=True)['id']

    def test_files_go_with_a_whatsapp_reply_or_an_email_as_any_drafts_attachments(self):
        self.files_setup()
        key, pdf = '0123456789abcdef', b'%PDF-1.4\n% plan\n'
        # WhatsApp: one file, the words its caption; a file alone is enough
        sent = self.send('wa1', body='The plan', draft=key, files=[self.upload(key, 'plan.pdf', pdf)])
        [draft] = [json.loads(t['next_action']) for t in self.todos() if t['id'] == sent['suggestion_id']]
        self.assertEqual((draft['kind'], draft['body'], [a['name'] for a in draft['attachments']]), ('whatsapp', 'The plan', ['plan.pdf']))
        self.assertEqual(next_actions.attachment_bytes(draft['attachments'][0], self.app.config), pdf)
        with self.store.connect() as db:  # the draft keeps its own copy; the upload and the check's readable copy are gone
            self.assertEqual(db.execute('SELECT count(*) FROM chat_files').fetchone()[0], 0)
        self.assertEqual([p for p in (Path(self.temp.name) / 'open').rglob('*') if p.is_file()], [])
        sent = self.send('wa1', body='', draft=key, files=[self.upload(key, 'plan.pdf', pdf)])
        [draft] = [json.loads(t['next_action']) for t in self.todos() if t['id'] == sent['suggestion_id']]
        self.assertEqual((draft['body'], len(draft['attachments'])), ('', 1))
        with self.assertRaisesRegex(OwnerError, 'one file'):
            self.send('wa1', body='Two', draft=key, files=[self.upload(key, 'a.pdf', pdf), self.upload(key, 'b.pdf', pdf)])
        # an email: its files attached to the mail
        sent = self.send('m1', subject='Re: Acme contract', body='Signed.', to=['sam@client.example'], draft=key,
                         files=[self.upload(key, 'signed.pdf', pdf), self.upload(key, 'notes.txt', b'notes')])
        [draft] = [json.loads(t['next_action']) for t in self.todos() if t['id'] == sent['suggestion_id']]
        mail = email.message_from_bytes(next_actions.mime_bytes(draft, {'rfc_message_id': '<id@x>'}, config=self.app.config))
        self.assertEqual(sorted(p.get_filename() for p in mail.walk() if p.get_filename()), ['notes.txt', 'signed.pdf'])
        with self.assertRaisesRegex(OwnerError, 'Write the message first'):  # an email reply has words, as the window says
            self.send('m1', subject='Re: Acme contract', body='', to=['sam@client.example'], draft=key, files=[self.upload(key, 'a.pdf', pdf)])
        with self.assertRaisesRegex(OwnerError, 'A file is gone'):  # one that isn't this window's waiting upload
            self.send('wa1', body='Hi', draft='fedcba9876543210', files=['cf_' + '0' * 20])
        # more than its channel carries (SENDS files): refused before anything is read
        with self.assertRaisesRegex(OwnerError, 'up to 5 files'):
            self.send('m1', subject='Re: Acme contract', body='Six.', to=['sam@client.example'], draft=key, files=['cf_' + str(i) * 20 for i in range(6)])

    def test_files_only_where_the_send_path_carries_them(self):
        # The reply window shows its paperclip and camera where SENDS says files (events-reply-more.js). Every other
        # kind's draft refuses attachments in its own check (next_actions.validate), so a paperclip there would fail
        # on Send: the registry and the send paths agree.
        for kind, row in SENDS.items():
            if not row['files']:
                with self.subTest(kind=kind), self.assertRaisesRegex(Exception, 'Unsupported'):
                    next_actions.validate({'kind': kind, 'account_id': 'x', 'reply_to': '1', 'body': 'Hi', 'attachments': ['a.pdf']}, {'accounts': []}, set())
        # and the window refuses files on such a channel (a Slack DM), nothing kept
        self.files_setup()
        self.app.config['accounts'].append({'id': 'sl', 'service': 'slack', 'boundary': 'work:Acme'})
        self.store.commit_page('sl', {}, [event('sl', 's1', 'slack.message', '2026-10-23T09:05:00+00:00', 'DM', 'Got it', user_id='U09RAEFENN',
                                                message_ts='2.0', channel_id='D1', channel_name='DM U09RAEFENN', conversation_type='dm')])
        with self.store.connect() as db:
            db.execute("INSERT INTO identity_names(identifier,name,checked_at) VALUES('slack:U09RAEFENN','Rae Fenn','2026-10-23')")
            self.ids['s1'] = db.execute("SELECT id FROM events WHERE source_id='s1'").fetchone()[0]
        draft = 'd' * 16  # the window's draft id
        with self.assertRaisesRegex(OwnerError, 'Files go by WhatsApp, Intercom or email only'):
            self.send('s1', body='The plan', draft=draft, files=[self.upload(draft, 'plan.pdf', b'%PDF-1.4\n')])
        self.assertEqual(self.todos(), [])

    def test_forward_is_a_new_email_with_the_email_and_its_files_under_the_words(self):
        self.files_setup()
        files = {'p1': ('plan.pdf', b'%PDF-1.4\n% plan\n'), 'p2': ('logo.png', b'\x89PNG\r\n\x1a\nlogo')}
        self.app.share_files = lambda event_id, part=None: (
            [{'id': k, 'name': n, 'mime': 'application/octet-stream', 'size': len(d)} for k, (n, d) in files.items()] if part is None
            else files[part][1]) if event_id == self.ids['m3'] else ([] if part is None else None)
        window = self.window('m3', forward=True)
        self.assertEqual(window['files'], [{'id': 'p1', 'name': 'plan.pdf', 'size': 16}, {'id': 'p2', 'name': 'logo.png', 'size': 12}])
        self.assertEqual((window['quote']['wrote'], window['quote']['forward'][0], window['clipped']), ('---------- Forwarded message ---------', 'From: Sam Lee <sam@client.example>', False))
        # exactly the files the window still shows (keep): none listed, or one the email doesn't have, is refused
        for keep in (None, ['p9']):
            with self.assertRaises(OwnerError):
                self.send('m3', forward=True, subject='Fwd: Pilot plan', body='', to=['kim@north.example'], **({'keep': keep} if keep else {}))
        sent = self.send('m3', forward=True, subject='Re: Pilot plan', body='', to=['Kim <kim@north.example>'], cc=[], keep=['p1'])
        [draft] = [json.loads(t['next_action']) for t in self.todos() if t['id'] == sent['suggestion_id']]
        # not in the thread, even with a subject edited to Re:: none of the reply's headers, its own recipients, the files kept
        self.assertFalse({'in_reply_to', 'references', 'thread_id'} & set(draft))
        self.assertIsNone(next_actions.unlinked_reply(draft))
        self.assertEqual((draft['to'], draft['subject'], draft['body']), (['kim@north.example'], 'Re: Pilot plan', ''))
        self.assertEqual([a['name'] for a in draft['attachments']], ['plan.pdf'])
        mail = email.message_from_bytes(next_actions.mime_bytes(draft, {'rfc_message_id': '<id@x>'}, config=self.app.config))
        self.assertIsNone(mail['In-Reply-To'])
        text, page = (part.get_payload(decode=True).decode().replace('\r\n', '\n') for part in mail.walk() if part.get_content_maintype() == 'text')
        # as Gmail forwards: the line, From, Date, Subject and To, then what it said, not quoted
        self.assertRegex(text, r'---------- Forwarded message ---------\nFrom: Sam Lee <sam@client\.example>\nDate: \w{3}, \w{3} \d{1,2}, \d{4} at \d\d:\d\d\n'
                               r'Subject: Pilot plan\nTo: .*lee@client\.example.*\n\nThe plan is attached\.')
        self.assertNotIn('> The plan', text)
        self.assertIn('Forwarded message', page)
        self.assertNotIn('<blockquote', page)
        self.assertEqual([p.get_filename() for p in mail.walk() if p.get_filename()], ['plan.pdf'])
        with self.assertRaisesRegex(OwnerError, 'Add who it goes to first'):
            self.send('m3', forward=True, subject='Fwd: Pilot plan', body='FYI', to=[], keep=[])
        # what goes is what people read: never the review's quoted-history marker; a cut copy says so; the owner's own by address
        view = {'occurred_at': '2026-12-08T14:00:00+00:00', 'from': 'You', 'reply': 'follow_up', 'title': 'Pilot plan', 'to': 'Sam',
                'body': 'Here it is.\n\n[Quoted earlier messages: first 10 of 90 characters kept. Earlier messages in this thread are separate signals.]\n> older'}
        quote = message_reply.forwarded(view, 'owner@acme.example')
        self.assertEqual((quote['forward'][0], quote['text'], message_reply.said(view)[1]), ('From: owner@acme.example', 'Here it is.\n\n> older', True))
        self.assertFalse(message_reply.said({**view, 'body': 'Short.'})[1])
        with self.assertRaisesRegex(OwnerError, 'Only an email can be forwarded'):
            self.send('wa1', forward=True, body='FYI')

    def test_what_nothing_answers_is_refused(self):
        with self.assertRaisesRegex(OwnerError, 'can’t be answered from here'):
            self.window('cal')
        with self.assertRaisesRegex(OwnerError, 'can’t be answered from here'):
            self.app.action('message_reply', {'event': 999999}, owner_dashboard=True)
        with self.assertRaises(ValueError):
            self.app.action('message_reply', {'event': 'x'}, owner_dashboard=True)
        for name in ('message_reply', 'message_reply_send'):  # the owner's own, from their dashboard only
            with self.assertRaises(OwnerError):
                self.app.action(name, {'event': self.ids['m1'], 'body': 'Hi'}, owner_dashboard=False)
        with self.assertRaisesRegex(OwnerError, 'Write the message first'):
            self.send('m1', subject='Re: Acme contract', body='  ')
        with self.assertRaisesRegex(OwnerError, 'Add a subject first'):
            self.send('m1', subject='', body='Hi')
        self.assertEqual(self.todos(), [])


CHANNELS = [  # (account, service, kind, metadata of the conversation, [(minutes ago, from the owner, text)])
    ('w', 'gmail', 'gmail.message', {'thread_id': 'T1', 'cc': 'Theo Park <theo@north.example>'}, [(90, False, 'Could you send the quote for the booth?'), (60, True, 'Sent it this morning, see the attachment.')]),
    ('wa', 'whatsapp', 'whatsapp.message', {'chat_id': '3161@s.whatsapp.net', 'chat_name': 'Cleo Ortiz'},
     [(80, False, 'Did you think about the garden layout?'), (70, True, 'ha yes, I thought about that')]),
    ('li', 'linkedin', 'linkedin.message', {'conversation_id': 'li-1', 'chat_name': 'Sam Lee'},
     [(120, True, 'Thanks for connecting, Sam.'), (50, False, 'Happy to talk next week about the pilot.')]),
    ('tg', 'telegram', 'telegram.message', {'chat_id': '7001', 'chat_kind': 'private', 'chat_name': 'Ivo Lark'},
     # a long chat: the window shows what is around the last message, and older ones as it's scrolled up
     [(75 - i, i % 3 == 0, f'Planning note {i + 1}') for i in range(28)] + [(45, False, 'Are we still on for Friday?'), (44, False, 'I can bring the projector')]),
    ('sg', 'signal', 'signal.message', {'chat_id': 'sig-1', 'chat_kind': 'private', 'chat_name': 'Nell Ortiz'},
     [(40, False, 'The keys are under the mat'), (39, True, 'Perfect, thanks!')]),
    ('tm', 'teams', 'teams.message', {'chat_id': '19:abc@thread.v2', 'chat_kind': 'oneOnOne', 'chat_name': 'Kai Moreno'},
     [(35, True, 'Can you review the deck?'), (30, False, 'Reviewed, two small notes in the doc.')]),
    ('sl', 'slack', 'slack.message', {'channel_id': 'D1', 'channel_name': 'DM U09RAEFENN', 'conversation_type': 'dm'},
     [(25, False, 'Is the build out?'), (20, True, 'Yes, it went out an hour ago')]),
]
GROUP = 'Booth crew'
GROUP_SAID = [('Mira Stone', 'Who brings the banner?'), ('Owen Hart', 'I can, it is in my van.'), ('Mira Stone', 'Great, see you at eight.'),
              (None, 'I will bring coffee.')]  # None: the owner
# a Slack channel whose newest message is a member's (None: the owner): titled by the channel, never by who wrote last
CHANNEL = 'launch'
CHANNEL_SAID = [(None, 'The launch notes are in the doc.'), ('U09RAEFENN', 'Thanks, reading them now.'), ('U0NOORVALE', 'Looks good to me.')]
NAMES = {'w': 'Mila Under', 'wa': 'Cleo Ortiz', 'li': 'Sam Lee', 'tg': 'Ivo Lark', 'sg': 'Nell Ortiz', 'tm': 'Kai Moreno', 'sl': 'Rae Fenn'}
# a Slack channel whose newest message is the owner's own: nothing here can answer it (a Slack reply goes to a person)
OWN_CHANNEL = 'roadmap'
OWN_CHANNEL_SAID = [('U09RAEFENN', 'Did anyone find the partner pricing?'), (None, 'Not yet, but I found the email with it.')]


def send_reply(app, account, words, when, message_id=None):
    """Reply to `account`'s newest message as the reply window does (message_reply_send, confirm_action), and the outbox
    sends it at `when` through a stand-in transport that answers as the channel's does: nothing goes out."""
    import timeutil

    class Sent:
        def preflight(self, action): return None
        def send(self, action, job): return {'message_id': message_id or f'{action["kind"]}:{account}-sent'}
        def reconcile(self, action, job): return {}
    with app.store.connect() as db:
        newest = db.execute('SELECT id FROM events WHERE account_id=? ORDER BY occurred_at DESC LIMIT 1', (account,)).fetchone()[0]
    reply = app.action('message_reply_send', {'event': newest, 'body': words}, owner_dashboard=True)
    app.store.confirm_action(reply['suggestion_id'], reply['revision'], 'tap-1', 'dashboard')
    timeutil.pin(when)
    try:
        app.action_step(Sent())
    finally:
        timeutil.pin(None)
    return newest


def dump_channels(folder, now='2026-12-08T15:00:00+00:00', alias_mail=False, own_channel=False, sent=None, clickable=False):
    """A conversation on every channel The Machine sends on, as the dashboard reads it for Reply and Follow up: the
    Inbox page (api/inbox), each row's message opened (api/originals?event=) and its reply window (message_reply), all
    from the real handlers. test_reply_channels_dashboard.mjs reads it. All names and messages are made up.
    own_channel: also a Slack channel the owner wrote last in, kept without a usable channel id (as older rows can
    be), a row nothing here can answer (no reply window); test_slack_channel_reply.py has the channel composer.
    sent=(account, words): that reply sent first from the reply window, as the outbox sends it (a stand-in transport,
    nothing goes out), a minute after `now` (test_reply_sent_dashboard.mjs)."""
    import datetime as dt
    from test_message_context import asked
    at = lambda m: (dt.datetime.fromisoformat(now) - dt.timedelta(minutes=m)).isoformat()
    owner = 'owner@acme.example'
    store = machine_main.Store(Path(folder) / 'e.sqlite')
    app = object.__new__(machine_main.App)
    app.store = store
    app.config = {'accounts': [{'id': x, 'service': s, 'boundary': 'work:Acme', **({'email': owner, 'transport': 'gog'} if s == 'gmail' else {})}
                               for x, s, *_ in CHANNELS] + [{'id': 'ic', 'service': 'intercom', 'boundary': 'work:Acme'}],
                  'inbox': True, 'database': str(Path(folder) / 'e.sqlite')}
    store.accounts = app.config['accounts']
    store.owner_user_ids = {'U0OWNER001'}
    for account, _, kind, base, said in CHANNELS:
        name = NAMES[account]
        rows = []
        for i, (ago, me, text) in enumerate(said):
            if kind == 'gmail.message':
                meta = {**base, 'from': f'Owner <{owner}>' if me else f'{name} <mila@north.example>', 'to': f'{name} <mila@north.example>' if me else owner,
                        'labels': ['SENT'] if me else ['INBOX'], 'message-id': f'<{account}{i}@x.example>'}
                title = ('Re: ' if i else '') + 'Booth quote'
            elif kind == 'slack.message':
                meta = {**base, 'user_id': 'U0OWNER001' if me else 'U09RAEFENN', 'message_ts': f'{i + 1}.0'}
                title = 'DM'
            else:
                meta = {**base, 'from_me': me, 'sender_display': '' if me else name, 'message_id': f'{account}{i}'}
                title = name
            rows.append(event(account, f'{account}{i}', kind, at(ago), title, text, **meta))
        store.commit_page(account, {}, rows)
    if alias_mail:
        account = next(a for a in store.accounts if a['service'] == 'gmail')
        support_alias(store, account, at(220))
        store.commit_page(account['id'], {}, [message_event(account, support_mail(account, 'alias-in', at(220)))])
    store.commit_page('ic', {}, [event('ic', 'ic0', 'intercom.conversation', at(15), 'Billing question', 'Dana Fox: Can I change my plan mid-month?',
                                       conversation_id='ic-1', contact_name='Dana Fox', from_name='Dana Fox', last_author_type='user')])
    # a WhatsApp group: its head the group's, its members in Conversation info, the one the Graph has with her photo
    store.commit_page('wa', {}, [event('wa', f'grp{i}', 'whatsapp.message', at(200 - i), GROUP, text, chat_id='grp1@g.us', chat_name=GROUP,
                                       from_me=who is None, sender_display=who or '', message_id=f'grp{i}',
                                       **({'sender_id': '15550100200@s.whatsapp.net' if who == 'Owen Hart' else '15550100300@s.whatsapp.net'}
                                          if clickable and who else {}))
                                 for i, (who, text) in enumerate(GROUP_SAID)])
    if clickable:
        store.commit_page('wa', {}, [event('wa', 'one', 'whatsapp.message', at(110), 'Owen Hart', 'I have the banner.',
                                           chat_id='15550100200@s.whatsapp.net', chat_name='Owen Hart', sender_display='Owen Hart',
                                           sender_id='15550100200@s.whatsapp.net', message_id='one')])
        store.commit_page('w', {}, [event('w', 'mail-people', 'gmail.message', at(140), 'Spring fair logistics', 'The booth opens at nine.',
                                           thread_id='fair', **{'from': 'Mila Under <mila@north.example>', 'to': [owner, 'Theo Park <theo@north.example>'],
                                                               'cc': 'Ann Other <ann@else.example>', 'labels': ['INBOX']})])
    store.commit_page('sl', {}, [event('sl', f'ch{i}', 'slack.message', at(260 - i), CHANNEL, text, channel_id='C0LAUNCH1', channel_name=CHANNEL,
                                       user_id=who or 'U0OWNER001', message_ts=f'{100 + i}.0')
                                 for i, (who, text) in enumerate(CHANNEL_SAID)])
    if clickable:
        store.commit_page('sl', {}, [event('sl', 'ch3', 'slack.message', at(100), CHANNEL,
                                           'Ask <@U09RAEFENN> and <@U0OWNER001>. Example: `<@U09RAEFENN>`.',
                                           channel_id='C0LAUNCH1', channel_name=CHANNEL, user_id='U0NOORVALE', message_ts='103.0')])
    if own_channel:
        store.commit_page('sl', {}, [event('sl', f'own{i}', 'slack.message', at(240 - i), OWN_CHANNEL, text, channel_id='C1',
                                           channel_name=OWN_CHANNEL, user_id=who or 'U0OWNER001', message_ts=f'{200 + i}.0')
                                     for i, (who, text) in enumerate(OWN_CHANNEL_SAID)])
    with store.connect() as db:
        db.execute("INSERT INTO identity_names(identifier,name,checked_at) VALUES('slack:U09RAEFENN','Rae Fenn','2026-12-08')")
        db.execute("INSERT INTO identity_names(identifier,name,checked_at) VALUES('slack:U0NOORVALE','Noor Vale','2026-12-08')")
        graph.ensure(db)
        db.execute("INSERT INTO graph_nodes(id,kind,name,strength,signals,info) VALUES('p:mira','person','Mira Stone',1,1,?)",
                   (json.dumps({'role': 'Designer', 'profile': {'photo': 'api/person-photo?p=' + 'd' * 32}}),))
        db.execute("INSERT INTO graph_events(node_id,event_id,at,probable,direct) SELECT 'p:mira',id,occurred_at,0,1 FROM events "
                   "WHERE json_extract(metadata,'$.sender_display')='Mira Stone'")
        if clickable:
            for label, identifier in [('Mila Under', 'email:mila@north.example'), ('Theo Park', 'email:theo@north.example'),
                                      ('Rae Fenn', 'slack:U09RAEFENN')]:
                db.execute("INSERT INTO graph_nodes(id,kind,name,strength,signals,info) VALUES(?,'person',?,1,1,?)",
                           (identifier, label, json.dumps({'identifiers': [identifier]})))
        # the channel's message before its newest one, its row's newest until the next one came in
        earlier = db.execute("SELECT id FROM events WHERE source_id=?", (f'ch{len(CHANNEL_SAID) - 2}',)).fetchone()[0]
    replied = [send_reply(app, *sent, at(-1))] if sent else []  # the window stays on it, so it is still asked for
    inbox_page =json.loads(json.dumps(app.inbox_page({})))
    ids = [r['id'] for r in inbox_page['items']] + [earlier] + replied
    found = {f'event={i}': asked(app, f'event={i}')[1] for i in ids}
    for i in ids:  # scrolled up: older ones, page by page, as the window asks for them
        query, around = f'event={i}', found[f'event={i}']['around']
        while around and around.get('earlier'):
            query = f'event={i}&before={next(o["event_id"] for o in around["before"] if o.get("event_id") is not None)}'
            found[query] = asked(app, query)[1]
            around = found[query]['around']
    answered = [i for i in ids if i == earlier or i in replied or next(r for r in inbox_page['items'] if r['id'] == i)['reply']]
    direct = {}
    if clickable:
        group = next(r['id'] for r in inbox_page['items'] if r['who'] == GROUP)
        direct = {addr: app.action('message_person', {'event': group, 'key': addr}, owner_dashboard=True)
                  for addr in ('15550100200@s.whatsapp.net', '15550100300@s.whatsapp.net')}
    return json.dumps({'inbox': inbox_page, 'originals': found, 'channel_earlier': earlier,
                       'direct': direct,
                       'reply': {i: app.action('message_reply', {'event': i}, owner_dashboard=True) for i in answered},
                       'info': {i: app.action('message_info', {'event': i}, owner_dashboard=True) for i in ids}})


if __name__ == '__main__':
    unittest.main()
