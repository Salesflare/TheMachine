"""Reply (and Follow up, on the owner's own message) in the message viewer, for a message opened outside its to-do: a
Graph timeline, Search, Last check. The viewer offers it only where a to-do can answer (the kind's send in
machine/kinds.py, from an account still connected); the action makes the to-do New to-do would make with that message
attached, or names the one that already has it. Nothing is drafted or sent here. No live calls or sends."""
import json
import tempfile
import unittest
from pathlib import Path

import machine.main as machine_main
from machine.kinds import KINDS
from machine.owner_error import OwnerError

ACCOUNTS = [{'id': 'w', 'service': 'gmail', 'boundary': 'work:Acme', 'email': 'owner@acme.example'},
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
        self.store.commit_page('w', {}, [
            event('w', 'm1', 'gmail.message', '2026-10-20T09:00:00+00:00', 'Acme contract', 'Here is the contract.',
                  **{'from': 'Sam Lee <sam@client.example>', 'to': 'owner@acme.example'}),
            event('w', 'm2', 'gmail.message', '2026-10-21T09:00:00+00:00', 'Re: Acme contract', 'Any news on the contract?',
                  **{'from': 'Owner <owner@acme.example>', 'to': 'Sam Lee <sam@client.example>', 'from_me': True}),
            event('w', 'cal', 'calendar.event', '2026-10-22T09:00:00+00:00', 'Contract call', 'Go through the contract.')])
        self.store.commit_page('wa', {}, [event('wa', 'wa1', 'whatsapp.message', '2026-10-18T09:00:00+00:00', 'Robin', 'Dinner Friday?',
                                                sender_display='Robin', chat_id='3161@s.whatsapp.net', message_id='M1')])
        with self.store.connect() as db:
            self.ids = {r['source_id']: r['id'] for r in db.execute('SELECT id,source_id FROM events')}

    def reply(self, source_id):
        return self.app.action('card_reply', {'event': self.ids[source_id]}, owner_dashboard=True)

    def row(self, sid):
        with self.store.connect() as db:
            return dict(db.execute('SELECT * FROM suggestions WHERE id=?', (sid,)).fetchone())

    def test_the_viewer_offers_it_where_a_to_do_can_answer(self):
        views = {v['event_id']: v for v in self.store.event_views(list(self.ids.values()))}
        said = {sid: views[i].get('reply') for sid, i in self.ids.items()}
        self.assertEqual(said, {'m1': 'reply', 'm2': 'follow_up', 'wa1': 'reply', 'cal': None})
        # the one decision: a kind offers it exactly when it has a send kind (machine/kinds.py)
        self.assertIsNone(KINDS['calendar.event']['send'])
        self.assertEqual(KINDS['whatsapp.message']['send'], 'whatsapp')
        # an account no longer connected: nothing to answer from
        self.store.accounts = [a for a in self.app.config['accounts'] if a['id'] != 'wa']
        self.assertNotIn('reply', self.store.event_views([self.ids['wa1']])[0])

    def test_reply_makes_the_to_do_new_to_do_would_make_once(self):
        made = self.reply('m1')
        self.assertFalse(made['existing'])
        card = self.row(made['id'])
        self.assertEqual(card['owner_words'], 'Reply to Sam Lee')
        self.assertEqual(json.loads(card['account_ids']), ['w'])  # the message's account: Work
        self.assertEqual(json.loads(card['event_ids']), [made['event_id'], self.ids['m1']])
        self.assertEqual(card['status'], 'pending')  # nothing drafted or sent by the tap itself
        # a second tap, or a to-do that already had the message: that one, never a second to-do
        again = self.reply('m1')
        self.assertEqual((again['id'], again['existing']), (made['id'], True))
        with self.store.connect() as db:
            self.assertEqual(db.execute("SELECT count(*) FROM suggestions WHERE origin='owner'").fetchone()[0], 1)

    def test_follow_up_on_the_owners_own_message_and_a_chat_in_personal(self):
        self.assertEqual(self.row(self.reply('m2')['id'])['owner_words'], 'Follow up with Sam Lee')
        chat = self.row(self.reply('wa1')['id'])
        self.assertEqual((chat['owner_words'], json.loads(chat['account_ids'])), ('Reply to Robin', ['wa']))

    def test_what_nothing_answers_is_refused(self):
        with self.assertRaisesRegex(OwnerError, 'can’t be answered from here'):
            self.reply('cal')
        with self.assertRaisesRegex(OwnerError, 'can’t be answered from here'):
            self.app.action('card_reply', {'event': 999999}, owner_dashboard=True)
        with self.assertRaises(ValueError):
            self.app.action('card_reply', {'event': 'x'}, owner_dashboard=True)
        with self.assertRaises(OwnerError):  # the owner's own, from their dashboard only
            self.app.action('card_reply', {'event': self.ids['m1']}, owner_dashboard=False)
        with self.store.connect() as db:
            self.assertEqual(db.execute('SELECT count(*) FROM suggestions').fetchone()[0], 0)


if __name__ == '__main__':
    unittest.main()
