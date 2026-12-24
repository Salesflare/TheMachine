"""Real @-mentions when sending to a WhatsApp group: the reply window and a to-do's draft get the group's members to
pick from (chat_groups.mentionable), and Send turns each "@Name" of a member into the "@<number or LID>" text and the
tag WhatsApp shows as a blue name (whatsapp_send.mention_wire, wacli `send text --mention`). wacli is a stand-in: no
WhatsApp is reached and nothing is sent. All people and numbers are made up."""
import hashlib
import json
import subprocess
import tempfile
import unittest
from pathlib import Path
from unittest.mock import patch

from machine.sources import chat_groups
from machine.graph import core as graph
import machine.main as machine_main
from machine.owner_error import OwnerError
from machine.sending.whatsapp_send import WhatsAppTransport, mention_wire

NOW = '2026-12-09T10:00:00+00:00'
GROUP = '120363000000000001@g.us'
OWNER_JID = '32470000001@s.whatsapp.net'
ACCOUNT = {'id': 'wa', 'service': 'whatsapp', 'store': '/nowhere', 'boundary': 'personal:me',
           'identity_sha256': hashlib.sha256(OWNER_JID.encode()).hexdigest()}


def event(source_id, when, body, chat=GROUP, **meta):
    return {'account_id': 'wa', 'source_id': source_id, 'kind': 'whatsapp.message', 'occurred_at': when, 'title': 'Booth crew',
            'body': body, 'metadata': {'chat_id': chat, 'chat_name': 'Booth crew', 'message_id': source_id.upper(), **meta}, 'deleted': False}


class MentionSend(unittest.TestCase):
    def setUp(self):
        temp = tempfile.TemporaryDirectory(); self.addCleanup(temp.cleanup)
        self.store = machine_main.Store(Path(temp.name) / 'e.sqlite')
        self.app = object.__new__(machine_main.App); self.app.store = self.store
        self.app.config = {'accounts': [dict(ACCOUNT)], 'prepare_ahead': False, 'inbox': True}
        self.store.accounts = self.app.config['accounts']
        self.store.commit_page('wa', {}, [
            event('g1', '2026-12-08T09:01:00+00:00', 'Who brings the banner?', sender_id='32470000002@s.whatsapp.net', **{'from': 'Mira'}),
            event('g2', '2026-12-08T09:02:00+00:00', 'I can.', sender_id='32470000003@s.whatsapp.net', **{'from': 'Owen Hart'}),
            event('g3', '2026-12-08T09:03:00+00:00', 'Me too.', sender_id='98765432101234@lid', **{'from': 'Owen'}),
            event('g4', '2026-12-08T09:04:00+00:00', 'Same.', sender_id='32470000005@s.whatsapp.net', **{'from': 'Sam Lee'}),
            event('g5', '2026-12-08T09:05:00+00:00', 'Same here.', sender_id='32470000006@s.whatsapp.net', **{'from': 'Sam Lee'}),
            event('g6', '2026-12-08T09:06:00+00:00', 'Hi.', sender_id='32470000007@s.whatsapp.net', **{'from': '+32 470 00 00 07'}),
            event('d1', '2026-12-08T09:07:00+00:00', 'Dinner Friday?', chat='32470000009@s.whatsapp.net',
                  sender_id='32470000009@s.whatsapp.net', **{'from': 'Robin Vale'})])
        members = [{'name': None, 'identifier': 'wa:32470000001', 'handle': '+32470000001'},  # the owner: never listed
                   *({'name': n, 'identifier': 'wa:' + d, 'handle': None if lid else '+' + d} for n, d, lid in (
                       ('Mira', '32470000002', False), ('Owen Hart', '32470000003', False), ('Owen', '98765432101234', True),
                       ('Sam Lee', '32470000005', False), ('Sam Lee', '32470000006', False), ('+32 470 00 00 07', '32470000007', False)))]
        with self.store.connect() as db:
            self.ids = {r['source_id']: r['id'] for r in db.execute('SELECT id,source_id FROM events')}
            graph.ensure(db)  # the Graph names Mira in full: that is the name the owner sees and picks
            db.execute("INSERT INTO graph_nodes(id,kind,name,strength,signals,info) VALUES('p:mira','person','Mira Stone',1,1,'{}')")
            db.execute("INSERT INTO graph_identifiers(identifier,node_id) VALUES('wa:32470000002','p:mira')")
            chat_groups.save(db, 'wa', GROUP, NOW, members=members)

    def people(self, chat=GROUP):
        with self.store.connect() as db:
            return chat_groups.mentionable(db, self.app.config, 'wa', chat)

    def test_members_to_pick_by_the_name_the_owner_sees_never_the_owner_a_shared_name_or_a_number(self):
        self.assertEqual(self.people(), [{'name': 'Mira Stone', 'jid': '32470000002@s.whatsapp.net'},
                                         {'name': 'Owen', 'jid': '98765432101234@lid'},
                                         {'name': 'Owen Hart', 'jid': '32470000003@s.whatsapp.net'}])
        self.assertEqual(self.people('32470000009@s.whatsapp.net'), [])  # a one-to-one chat has nobody to pick

    def test_the_reply_window_and_a_drafts_send_sheet_get_the_names_only(self):
        window = lambda s: self.app.action('message_reply', {'event': self.ids[s]}, owner_dashboard=True)
        self.assertEqual(window('g1')['mention'], ['Mira Stone', 'Owen', 'Owen Hart'])
        self.assertNotIn('mention', window('d1'))
        asked = lambda **a: self.app.action('message_mentions', a, owner_dashboard=True)
        self.assertEqual(asked(account_id='wa', chat_id=GROUP), {'names': ['Mira Stone', 'Owen', 'Owen Hart']})
        self.assertEqual(asked(account_id='other', chat_id=GROUP), {'names': []})
        with self.assertRaises(OwnerError):
            self.app.action('message_mentions', {'account_id': 'wa', 'chat_id': GROUP}, owner_dashboard=False)

    def test_each_members_name_goes_as_whatsapp_writes_a_mention_the_rest_as_typed(self):
        text, jids = mention_wire('@Owen Hart and @Owen, ask @Mira Stone. @Sam Lee? mail owen@example.com, @Owenx @Mira',
                                  self.people())
        self.assertEqual(text, '@32470000003 and @98765432101234, ask @32470000002. @Sam Lee? mail owen@example.com, @Owenx @Mira')
        self.assertEqual(jids, ['32470000003@s.whatsapp.net', '98765432101234@lid', '32470000002@s.whatsapp.net'])
        self.assertEqual(mention_wire('@Owen again, @Owen', self.people()), ('@98765432101234 again, @98765432101234', ['98765432101234@lid']))
        self.assertEqual(mention_wire('No one here', self.people()), ('No one here', []))

    def transport(self):
        t = WhatsAppTransport(self.app.config, self.store)
        t.linked = lambda action: OWNER_JID
        return t

    def test_send_tags_them_and_the_check_afterwards_looks_for_that_text(self):
        t = self.transport()
        action = {'kind': 'whatsapp', 'account_id': 'wa', 'chat_id': GROUP, 'body': 'Thanks @Owen Hart and @Mira Stone!'}
        t.preflight(action)
        self.assertEqual(action['proof']['whatsapp_text'], 'Thanks @32470000003 and @32470000002!')
        self.assertEqual(action['proof']['whatsapp_mentions'], ['32470000003@s.whatsapp.net', '32470000002@s.whatsapp.net'])
        done = subprocess.CompletedProcess([], 0, json.dumps({'success': True, 'data': {'sent': True, 'id': 'NEW1'}}), '')
        with patch.object(t, 'run', return_value=done) as run, patch.object(t, 'mirror_listening', return_value=False):
            self.assertEqual(t.send(action, {'id': 'J1'}), {'message_id': 'whatsapp:NEW1'})
        args = run.call_args[0][1]
        self.assertEqual(args[args.index('--message') + 1], 'Thanks @32470000003 and @32470000002!')
        self.assertEqual([args[i + 1] for i, a in enumerate(args) if a == '--mention'],
                         ['32470000003@s.whatsapp.net', '32470000002@s.whatsapp.net'])
        action['proof']['whatsapp_dispatched_at'] = '2026-12-09T10:00:00+00:00'
        sent = {'messages': [{'MsgID': 'NEW1', 'FromMe': True, 'Timestamp': '2026-12-09T10:00:05Z', 'Text': 'Thanks @32470000003 and @32470000002!'}]}
        with patch.object(t, 'read', return_value=sent):
            self.assertEqual(t.reconcile(action, {'id': 'J1'}), {'message_id': 'whatsapp:NEW1'})

    def test_no_tags_for_a_caption_a_one_to_one_chat_or_a_name_nobody_has(self):
        t = self.transport()
        for action in ({'kind': 'whatsapp', 'account_id': 'wa', 'chat_id': GROUP, 'body': '@Owen see file', 'attachments': [{}]},
                       {'kind': 'whatsapp', 'account_id': 'wa', 'chat_id': '32470000009@s.whatsapp.net', 'body': '@Owen hi'},
                       {'kind': 'whatsapp', 'account_id': 'wa', 'chat_id': GROUP, 'body': '@Sam Lee hi'}):
            self.assertEqual(t.mentions(action), {})
        done = subprocess.CompletedProcess([], 0, json.dumps({'success': True, 'data': {'sent': True, 'id': 'N2'}}), '')
        action = {'kind': 'whatsapp', 'account_id': 'wa', 'chat_id': GROUP, 'body': '@Sam Lee hi', 'proof': {}}
        with patch.object(t, 'run', return_value=done) as run, patch.object(t, 'mirror_listening', return_value=False):
            t.send(action, {'id': 'J2'})
        args = run.call_args[0][1]
        self.assertNotIn('--mention', args)
        self.assertEqual(args[args.index('--message') + 1], '@Sam Lee hi')


if __name__ == '__main__':
    unittest.main()
