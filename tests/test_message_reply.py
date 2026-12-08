"""Reply (and Follow up, on the owner's own message) on a message opened outside its to-do: a Graph timeline, Search,
Last check, an Inbox row. Reply opens a reply window right there (machine/app/message_reply.py): offered only where a
send fits (machine/reply_target.py), To and the subject of an email reply in its thread filled in, an empty box, and a
draft to edit only when asked for. Send keeps exactly what the window showed as a ready draft for the dashboard to
confirm (confirm_action); no to-do waits before that. No live calls or sends."""
import json
import tempfile
import unittest
from pathlib import Path

import machine.main as machine_main
from machine import reply_target
from machine.kinds import KINDS
from machine.owner_error import OwnerError

ACCOUNTS = [{'id': 'w', 'service': 'gmail', 'boundary': 'work:Acme', 'email': 'owner@acme.example', 'transport': 'gog'},
            {'id': 'wa', 'service': 'whatsapp', 'boundary': 'personal:me'}]


def event(account, source_id, kind, when, title, body, **meta):
    return {'account_id': account, 'source_id': source_id, 'kind': kind, 'occurred_at': when, 'title': title, 'body': body,
            'metadata': meta, 'deleted': False}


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
        self.assertEqual(said, {'m1': 'reply', 'm2': 'follow_up', 'wa1': 'reply', 'cal': None})
        self.assertIsNone(KINDS['calendar.event']['send'])
        # an account no longer connected: nothing to answer from
        self.store.accounts = [a for a in self.app.config['accounts'] if a['id'] != 'wa']
        self.assertNotIn('reply', self.store.event_views([self.ids['wa1']])[0])
        # a message naming no one to answer (no sender address): no Reply either
        self.assertIsNone(reply_target.target('gmail.message', 'w', {'from': 'nobody'}, 'Hi', False, ACCOUNTS))

    def test_the_window_opens_in_the_thread_with_an_empty_box(self):
        self.assertEqual(self.window('m1'), {'kind': 'email', 'to': 'Sam Lee <sam@client.example>', 'follow_up': False,
                                             'subject': 'Re: Acme contract', 'from': 'owner@acme.example'})
        self.assertEqual(self.window('m2')['subject'], 'Re: Acme contract')  # one Re:
        self.assertTrue(self.window('m2')['follow_up'])
        self.assertEqual(self.window('wa1'), {'kind': 'whatsapp', 'to': 'Robin', 'follow_up': False})
        self.assertEqual((self.prompts, self.todos()), ([], []))  # opening it drafts nothing and makes no to-do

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


if __name__ == '__main__':
    unittest.main()
