"""Salesflare's team email as stored by the connector, shown in the Inbox and the read-only viewer."""
import json
from pathlib import Path
import tempfile
import unittest

import graph
import machine.main
from machine.sources.salesflare import salesflare_email_event
from machine.store.whats_new import ENTRIES
from test_message_context import asked
from test_message_reply import event

ASA = ('Asa Hollow', 'asa@team.example')
TESS = ('Tess Quartz', 'tess@team.example')
NIM = ('Nim Finch', 'nim@customer.example')
IVY = ('Ivy Moss', 'ivy@studio.example')
OWNER = ('Owner', 'owner@team.example')
PIC = 'api/person-photo?p=' + 'b' * 32
OTHER_PIC = 'api/person-photo?p=' + 'a' * 32


def fixture(folder):
    mail = {'id': 'mail', 'service': 'gmail', 'email': OWNER[1], 'boundary': 'work:Team', 'transport': 'gog'}
    crm = {'id': 'crm', 'service': 'salesflare', 'email': OWNER[1], 'user_id': 1, 'boundary': 'work:Team',
           'app_base': 'https://crm.example'}
    db_path = Path(folder) / 'events.sqlite'
    app = object.__new__(machine.main.App)
    app.store = store = machine.main.Store(db_path)
    app.config = {'accounts': [mail, crm], 'database': str(db_path), 'inbox': True}
    store.accounts = app.config['accounts']
    at = lambda minute: f'2026-12-11T09:{minute:02}:00+00:00'

    def copy(n, thread, minute, subject, text, sender, to, cc=(), contacts=()):
        named = lambda p: {'name': p[0], 'email': p[1]}
        info = {'id': 1, 'name': 'Paper Finch', 'domain': 'customer.example'}
        known = {i: {'id': i, **named(p)} for i, p in enumerate(contacts, 1)}
        return salesflare_email_event(crm, info, known, {'id': n, 'email': {
            'date': at(minute), 'subject': subject, 'user_id': 2, 'service_thread_id': thread,
            'addresses': {'from': named(sender), 'to': [named(p) for p in to], 'cc': [named(p) for p in cc]},
            'body': [{'content': text}],
        }})

    latest = copy(2, 'tour', 58, 'Studio tour',
                  '<p>I moved the tour to the afternoon. The side entrance will be open if you arrive early.</p>'
                  '<br>-- <br>Studio tour signature<blockquote>Earlier private wording</blockquote>',
                  ASA, (TESS, NIM), contacts=(NIM,))
    reply = copy(3, 'samples', 55, 'Samples',
                 '<p>The blue sample looks good. Could you send the dimensions?</p>',
                 IVY, (ASA,), contacts=(IVY,))
    reply['metadata']['labels'] = ['UNREAD']
    # Older imports or a message also present on a different mailbox can identify the owner.
    owner = event('crm', 'owner', 'salesflare.email', at(49), '(no subject)',
                  'From: Owner <owner@team.example>\nTo: Nim Finch <nim@customer.example>\n'
                  'Cc: owner@team.example\nBcc: Ivy Moss <ivy@studio.example>\nBcc: nim@customer.example\n\nFriday works.',
                  **{'from': OWNER[1], 'thread_id': 'owner', 'labels': ['SENT']})
    store.commit_page('crm', {}, [
        copy(1, 'tour', 47, 'Studio tour', '<p>Does Thursday work?</p>', NIM, (ASA,), contacts=(NIM,)),
        latest, reply, copy(4, 'internal', 51, 'Room booking', '<p>I booked the meeting room.</p>', TESS, (ASA,)),
        copy(5, 'new-contact', 44, 'Visitor list', '<p>Can we add two more places?</p>', ASA, (TESS,), cc=(IVY,)),
        owner,
    ])
    store.commit_page('mail', {}, [event('mail', 'gmail', 'gmail.message', at(54), 'Delivery window',
                                         'I can drop the boxes off any time before noon.',
                                         **{'from': 'River Pine <river@box.example>', 'to': OWNER[1]})])
    with store.connect() as db:
        graph.ensure(db)
        ids = dict(db.execute('SELECT source_id,id FROM events'))
        for person, pic in ((NIM, PIC), (ASA, OTHER_PIC)):
            name, address = person
            node = 'email:' + address
            db.execute("INSERT INTO graph_nodes(id,kind,name,strength,signals,info) VALUES(?,'person',?,1,1,?)",
                       (node, name, json.dumps({'identifiers': [node], 'profile': {'photo': pic}})))
            db.execute('INSERT INTO graph_events(node_id,event_id,at,probable) VALUES(?,?,?,0)', (node, ids['email:2'], at(58)))
        db.executemany("INSERT INTO suggestions(id,dedupe_key,title,body,account_ids,event_ids,status,created_at) "
                       "VALUES(?,?,?,'','[\"crm\"]',?,?,?)", [
                           ('a' * 16, 'tour', 'Confirm the entrance', json.dumps([ids['email:2']]), 'completed', at(58)),
                           ('b' * 16, 'samples', 'Send sample dimensions', json.dumps([ids['email:3']]), 'pending', at(55)),
                       ])
        db.execute("INSERT INTO suggestions(id,dedupe_key,title,body,account_ids,event_ids,status,created_at,outcome) "
                   "VALUES(?,'visitors','Confirm the visitor count','','[\"crm\"]',?,'prepared',?,?)",
                   ('c' * 16, json.dumps([ids['email:5']]), at(44), '{"state":"waiting"}'))
    return app, ids


def dump(folder):
    app, ids = fixture(folder)
    inbox = app.inbox_page({})
    data = {'inbox': inbox, 'event': ids['email:2'],
                       'me': app.inbox_page({'show': 'me'}), 'them': app.inbox_page({'show': 'them'}),
                       'readOnly': ids['owner'], 'news': next(e for e in ENTRIES if e['id'] == 'salesflare-email-previews'),
                       'people': {i: p[0] for i, p in [('email:' + NIM[1], NIM), ('email:' + ASA[1], ASA)]},
                       'originals': {r['id']: asked(app, f"event={r['id']}")[1] for r in inbox['items']},
                       'reply': {r['id']: app.message_reply_action('message_reply', {'event': r['id']}, owner_dashboard=True)
                                 for r in inbox['items'] if r['reply']},
                       'info': {r['id']: app.message_info_action('message_info', {'event': r['id']}, owner_dashboard=True)
                                for r in inbox['items']}}
    # Also exercise an incoming message where the CRM is connected but no mailbox can reply.
    app.config['accounts'] = app.store.accounts = [app.config['accounts'][1]]
    incoming = data['readOnlyIncoming'] = ids['email:3']
    i = next(i for i, row in enumerate(inbox['items']) if row['id'] == incoming)
    inbox['items'][i] = app.inbox_page({'event': incoming})['row']
    data['originals'][incoming] = asked(app, f'event={incoming}')[1]
    return json.dumps(data)


class SalesflareInbox(unittest.TestCase):
    def setUp(self):
        folder = tempfile.TemporaryDirectory()
        self.addCleanup(folder.cleanup)
        self.app, self.ids = fixture(folder.name)
        self.rows = {r['id']: r for r in self.app.inbox_page({})['items']}

    def test_customer_and_author_are_separate_on_existing_mail(self):
        expected = {
            'email:2': ('Nim Finch', 'Studio tour', 'Asa: I moved the tour to the afternoon. The side entrance will be open if you arrive early.'),
            'email:3': ('Ivy Moss', 'Samples', 'The blue sample looks good. Could you send the dimensions?'),
            'email:4': ('Tess Quartz', 'Room booking', 'I booked the meeting room.'),
            'owner': ('Nim Finch', None, 'Friday works.'),
            'email:5': ('Ivy Moss', 'Visitor list', 'Asa: Can we add two more places?'),
            'gmail': ('River Pine', None, 'Delivery window'),
        }
        self.assertEqual(list(self.rows), [self.ids[key] for key in ('email:2', 'email:3', 'gmail', 'email:4', 'owner', 'email:5')])
        for key, (name, subject, words) in expected.items():
            with self.subTest(key=key):
                row = self.rows[self.ids[key]]
                self.assertEqual((row['who'], row.get('prefix'), row['what'], row['mine']),
                                 (name, subject + ' – ' if subject else None, words, key == 'owner'))
        self.assertEqual(self.rows[self.ids['email:2']]['pic'], PIC)
        self.assertNotIn('pic', self.rows[self.ids['email:3']])
        self.assertEqual(self.app.inbox_page({'event': self.ids['email:1']})['row'], self.rows[self.ids['email:2']])

    def test_header_and_info_match_the_row_without_changing_the_reply_to(self):
        event_id = self.ids['email:2']
        view, = self.app.store.event_views([event_id])
        head = {'name': NIM[0], 'line': NIM[1], 'node': 'email:' + NIM[1], 'pic': PIC}
        self.assertEqual(view['conversation_person'], head)
        self.assertIn(ASA[1], view['from'])
        info = self.app.message_info_action('message_info', {'event': event_id}, owner_dashboard=True)
        self.assertEqual(info['head'], head)
        self.assertEqual([p['addr'] for p in info['people']], [ASA[1], TESS[1], NIM[1]])
        reply = self.app.message_reply_action('message_reply', {'event': event_id}, owner_dashboard=True)
        self.assertEqual(reply['person'], {**head, 'kind': 'salesflare.email'})
        self.assertEqual(reply['people']['to'], [ASA[1]])
        self.assertEqual(reply['subject'], 'Studio tour')
        # The same head shows when a CRM copy can't be answered from here.
        self.app.config['accounts'] = self.app.store.accounts = [self.app.config['accounts'][1]]
        self.assertNotIn('reply', self.app.store.event_views([event_id])[0])
        read_only = self.app.message_info_action('message_info', {'event': event_id}, owner_dashboard=True)
        self.assertEqual(read_only['head'], head)
        self.assertEqual(read_only['people'], info['people'])

    def test_info_uses_cc_and_bcc_without_the_owner_or_repeated_addresses(self):
        def people(key):
            return [p['addr'] for p in self.app.message_info_action(
                'message_info', {'event': self.ids[key]}, owner_dashboard=True)['people']]

        self.assertEqual(people('email:5'), [ASA[1], TESS[1], IVY[1]])
        self.assertEqual(people('owner'), [NIM[1], IVY[1]])

    def test_the_same_rows_appear_in_waiting_filters_and_keep_mail_state(self):
        for show, key in (('me', 'email:3'), ('them', 'email:5')):
            self.assertEqual(self.app.inbox_page({'show': show})['items'], [self.rows[self.ids[key]]])
        self.assertEqual(self.rows[self.ids['email:2']]['state'], 'done')
        unread, = self.app.store.event_views([self.ids['email:3']])
        self.assertTrue(unread['unread'])


if __name__ == '__main__':
    unittest.main()
