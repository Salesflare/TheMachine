"""A to-do can hold a private chat and a group chat with the same name. Its draft may go to either, and the Send sheet's
To line used to read the same for both, so a private message could go to the group after the owner checked To. Now the
draft keeps whether its chat is a group and how many are in it (card_actions.group_sizes), and every line that names
where it goes says so (step_labels.to_shown; the Send sheet's to_line from next_actions.validate). Made-up data; offline: nothing is sent."""
import json
import tempfile
import unittest
from pathlib import Path

from machine.sources import chat_groups
import machine.main as machine_main
import next_actions
from machine.step_labels import to_shown

ACCOUNTS = [{'id': 'home-chat', 'service': 'whatsapp', 'boundary': 'personal:whatsapp'}]
DM, GROUP = '32470000001@s.whatsapp.net', '120363000000000001@g.us'


def message(source_id, chat_id, text):
    return {'account_id': 'home-chat', 'source_id': source_id, 'kind': 'whatsapp.message', 'occurred_at': '2026-11-06T09:00:00+00:00',
            'title': 'Team', 'body': text, 'metadata': {'from': 'Sam', 'chat_id': chat_id, 'chat_name': 'Team'}, 'deleted': False}


class GroupSendTo(unittest.TestCase):
    def setUp(self):
        self.temp = tempfile.TemporaryDirectory(); self.addCleanup(self.temp.cleanup)
        self.store = machine_main.Store(Path(self.temp.name) / 'e.sqlite')
        self.store.accounts = ACCOUNTS
        self.app = object.__new__(machine_main.App); self.app.store = self.store
        self.app.config = {'accounts': ACCOUNTS, 'prepare_ahead': False, 'database': str(Path(self.temp.name) / 'e.sqlite')}
        self.store.config = self.app.config
        self.store.commit_page('home-chat', {}, [message('w1', DM, 'Between us: the budget is tight.'),
                                                  message('w2', GROUP, 'Who brings the slides on Friday?')])
        with self.store.connect() as db:
            chat_groups.save(db, 'home-chat', GROUP, '2026-11-06T09:00:00+00:00',
                             [{'name': n, 'identifier': f'wa:3247000000{i}'} for i, n in enumerate(['Sam', 'Ana', 'Ben', 'Kim'], 2)])
        self.sid = self.app.action('suggest', {'dedupe_key': 'chat:slides', 'title': 'Answer about the slides',
                                               'body': 'Two chats named Team.', 'event_ids': [1, 2]})['id']

    def drafts(self):
        with self.store.connect() as db:
            row = dict(db.execute('SELECT * FROM suggestions WHERE id=?', (self.sid,)).fetchone())
        step = lambda chat, body: {'kind': 'whatsapp', 'label': 'Send ' + body.split()[0].lower(), 'account_id': 'home-chat', 'chat_id': chat, 'body': body}
        _, action, _ = self.app.draft_checked(row, {'suggestion_id': self.sid, 'next_actions': [step(DM, 'Private note'), step(GROUP, 'Group note')]})
        return {a['chat_id']: a for a in action['actions']}

    def test_a_private_chat_and_a_group_of_the_same_name_read_differently(self):
        found = self.drafts()
        dm, group = found[DM], found[GROUP]
        self.assertEqual((dm['to_name'], group['to_name']), ('Team', 'Team'))  # the same name at the source
        self.assertNotIn('group', dm)
        self.assertEqual((group['group'], group['group_size']), (True, 5))  # four members and the owner
        self.assertEqual(to_shown(dm), 'Team')
        self.assertEqual(to_shown(group), 'the group Team (5 people)')
        # the Send sheet's To line (todos-send.js shows to_line, else to_name)
        self.assertNotIn('to_line', dm)
        self.assertEqual(group['to_line'], 'WhatsApp group · Team · 5 people')
        self.assertNotEqual(next_actions.preview(dm).split('\n')[0], next_actions.preview(group).split('\n')[0])
        # what is sent goes where the line says: the group's draft keeps the group's chat, the private one the person's
        self.assertEqual((group['chat_id'], dm['chat_id']), (GROUP, DM))
        self.assertTrue(next_actions.preview(group).startswith('WhatsApp message to the group Team (5 people)\n\nGroup note'))

    def test_a_group_without_kept_members_still_says_group(self):
        with self.store.connect() as db:
            db.execute('DELETE FROM chat_groups')
        group = self.drafts()[GROUP]
        self.assertTrue(group['group'])
        self.assertNotIn('group_size', group)
        self.assertEqual(to_shown(group), 'the group Team')
        self.assertEqual(group['to_line'], 'WhatsApp group · Team')

    def test_every_chat_kind_with_groups_carries_the_mark(self):
        chat = {'account_id': 'a', 'name': 'Team', 'group': True, 'group_size': 3}
        for kind in ('telegram', 'signal', 'teams'):
            step = {'kind': kind, 'account_id': 'a', 'chat_id': 'c1', 'body': 'Hi'}
            config = {'accounts': [{'id': 'a', 'service': kind}]}
            result = next_actions.validate(step, config, ['a'], telegram_chats={'c1': chat}, signal_chats={'c1': chat}, teams_chats={'c1': chat})
            self.assertEqual((result['group'], result['group_size']), (True, 3), kind)
            self.assertIn('to the group Team (3 people)', next_actions.preview(result), kind)
            self.assertEqual(result['to_line'], {'telegram': 'Telegram', 'signal': 'Signal', 'teams': 'Teams'}[kind] + ' group · Team · 3 people')
        linkedin = next_actions.validate({'kind': 'linkedin', 'account_id': 'li', 'conversation_id': 'c1', 'body': 'Hi'},
                                         {'accounts': [{'id': 'li', 'service': 'linkedin'}]}, ['li'], linkedin_threads={'c1': {**chat, 'account_id': 'li'}})
        self.assertIn('to the group Team (3 people)', next_actions.preview(linkedin))
        x = next_actions.validate({'kind': 'x', 'account_id': 'x', 'conversation_id': 'c1', 'body': 'Hi'},
                                  {'accounts': [{'id': 'x', 'service': 'x', 'handle': 'me'}]}, ['x'], x_threads={'dms': {'c1': {**chat, 'account_id': 'x'}}})
        self.assertIn('to the group Team (3 people)', next_actions.preview(x))
        self.assertEqual((linkedin['to_line'], x['to_line']), ('LinkedIn group · Team · 3 people', 'X group · Team · 3 people'))


if __name__ == '__main__':
    unittest.main()
