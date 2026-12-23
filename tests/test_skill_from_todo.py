"""A to-do that asks for a skill: its run proposes one (skills-propose --job), the card shows what is in it and offers
Create skill (or Update skill), and only the owner's tap installs it. A corrected proposal from the same to-do replaces
the earlier one, the to-do is done once the skill is created, and the summary never ends on a pointer to a stripped path.
All local; nothing is sent."""
import json
from pathlib import Path
import tempfile
import unittest
from unittest.mock import patch

from machine.skills import core as skills
from test_voices import mail
import machine.delivery.push as machine_delivery_push
import machine.main as machine_main

BODY = '1. Open the payroll site.\n2. Enter the vacation days.\n3. Import, then submit.'


class SkillFromTodo(unittest.TestCase):
    def setUp(self):
        self.temp = tempfile.TemporaryDirectory()
        self.addCleanup(self.temp.cleanup)
        self.store = machine_main.Store(Path(self.temp.name) / 'events.sqlite')
        self.store.accounts = [{'id': 'work', 'service': 'gmail', 'email': 'owner@example.com'}]
        self.app = object.__new__(machine_main.App)
        self.app.store = self.store
        self.app.config = {'accounts': self.store.accounts}
        self.workspace = Path(self.temp.name) / 'workspace'
        self.app.skills = skills.Skills(self.store.connect, self.workspace)
        self.store.commit_page('work', {}, [mail('in1', '2026-10-01T09:00:00+00:00', 'Make a payroll skill.')])
        self.sid = self.store.suggest('payroll', 'Create a payroll skill', 'Capture the payroll steps.', [1])['id']
        self.start_run('job1')

    def start_run(self, job):
        stamp = '2026-10-30T09:00:00+00:00'
        with self.store.connect() as db:
            db.execute('DELETE FROM preparations WHERE suggestion_id=?', (self.sid,))
            db.execute("INSERT INTO preparations(suggestion_id,decision_id,job_id,status,created_at,updated_at) VALUES(?,?,?,'running',?,?)",
                       (self.sid, 'd-' + job, job, stamp, stamp))

    def finish_run(self, body):
        with self.store.connect() as db:
            db.execute("UPDATE preparations SET status='done' WHERE suggestion_id=?", (self.sid,))
            db.execute("UPDATE suggestions SET status='prepared',body=? WHERE id=?", (body, self.sid))

    def propose(self, name, job='job1', **more):
        return self.app.action('skill_propose', {'name': name, 'description': 'Monthly payroll', 'body': BODY, 'job_id': job, **more})

    def card(self):
        return next(c for c in self.store.snapshot([])['suggestions'] if c['id'] == self.sid)

    def test_the_card_shows_the_proposed_skill_and_nothing_is_installed_before_create_skill(self):
        out = self.propose('Payroll')
        self.finish_run('Your payroll skill is ready for approval. The draft is at memory/assistant/261030-payroll.md.')
        shown = self.card()['proposed_skill']
        self.assertEqual((shown['id'], shown['name'], shown['description'], shown['body']), (out['id'], 'Payroll', 'Monthly payroll', BODY))
        self.assertNotIn('update', shown)
        self.assertEqual([(s['status'], s['todo']) for s in self.app.skills.view()['skills']],  # its window links to the to-do
                         [('proposed', {'id': self.sid, 'title': 'Create a payroll skill'})])
        self.assertFalse((self.workspace / 'skills' / skills.FOLDER / 'payroll').exists())
        # Create skill: the owner's own Approve installs it and finishes the to-do
        self.app.action('skill_decide', {'id': out['id'], 'choice': 'approve'}, owner_dashboard=True)
        self.assertEqual([(s['name'], s['status']) for s in self.app.skills.view()['skills']], [('Payroll', 'on')])
        card = self.card()
        self.assertEqual(card['status'], 'completed')
        self.assertEqual(card['proposed_skill'], {'created': True, 'name': 'Payroll'})

    def test_a_corrected_proposal_from_the_same_todo_replaces_the_earlier_one(self):
        first = self.propose('Sales rep payroll')
        self.start_run('job2')
        second = self.propose('Company payroll', job='job2')
        self.finish_run('Corrected.')
        self.assertEqual([s['name'] for s in self.app.skills.view()['skills']], ['Company payroll'])
        self.assertEqual(self.card()['proposed_skill']['id'], second['id'])
        with self.assertRaisesRegex(ValueError, 'gone'):
            self.app.action('skill_decide', {'id': first['id'], 'choice': 'approve'}, owner_dashboard=True)

    def test_a_dismissed_proposal_leaves_the_todo_open_and_says_so(self):
        out = self.propose('Payroll')
        self.finish_run('Your payroll skill is ready. The draft is at memory/assistant/261030-payroll.md.')
        self.app.action('skill_decide', {'id': out['id'], 'choice': 'dismiss'}, owner_dashboard=True)
        card = self.card()
        self.assertEqual(card['proposed_skill'], {'dismissed': True, 'name': 'Payroll'})
        self.assertEqual(card['status'], 'prepared')  # closing it is the owner's call
        self.assertEqual(self.app.skills.view()['skills'], [])
        # A new proposal from the same to-do offers it again
        self.start_run('job2')
        again = self.propose('Payroll', job='job2')
        self.finish_run('Ready again.')
        self.assertEqual(self.card()['proposed_skill']['id'], again['id'])

    def test_a_proposal_names_its_todo_only_from_that_todos_running_preparation(self):
        with self.assertRaisesRegex(ValueError, 'running preparation'):
            self.propose('Payroll', job='not-a-run')
        with self.assertRaisesRegex(ValueError, 'job_id'):
            self.propose('Payroll', job='bad job!')
        # Without a job it is the plain proposal it always was: Learning, Skills, no to-do
        out = self.app.action('skill_propose', {'name': 'Payroll', 'description': 'Monthly payroll', 'body': BODY})
        self.finish_run('Done.')
        self.assertTrue(out['id'])
        self.assertNotIn('todo', self.app.skills.view()['skills'][0])
        self.assertNotIn('proposed_skill', self.card())

    def test_an_update_from_a_todo_shows_the_before_and_after(self):
        mine = self.app.skills.save('', 'Payroll', 'Monthly payroll', '1. Open the payroll site.\n2. Submit it.')
        mine = next(s for s in mine['skills'] if s['name'] == 'Payroll')
        asked = self.propose('', update='Payroll', description='')
        out = self.propose('', update='Payroll', description='', base=asked['base'])
        self.finish_run('Updated.')
        shown = self.card()['proposed_skill']
        self.assertEqual(shown['update']['before'], '1. Open the payroll site.\n2. Submit it.')
        self.assertEqual(shown['update']['after'], BODY)
        self.app.action('skill_decide', {'id': out['id'], 'choice': 'approve', 'reviewed': shown['update']['review']}, owner_dashboard=True)
        self.assertEqual([(s['id'], s['status']) for s in self.app.skills.view()['skills']], [(mine['id'], 'on')])
        self.assertEqual((self.card()['status'], self.card()['proposed_skill']), ('completed', {'created': True, 'name': 'Payroll'}))

    def approve(self, **row):
        """Create skill on a prepared to-do that also has what `row` says: the to-do's status after it."""
        self.start_run('job1')
        out = self.propose('Payroll')
        self.finish_run('Here it is.')
        with self.store.connect() as db:
            for key, value in {'next_action': None, 'outcome': None, 'done_when': None, 'owner_step': 0, **row}.items():
                db.execute({'next_action': 'UPDATE suggestions SET next_action=? WHERE id=?', 'outcome': 'UPDATE suggestions SET outcome=? WHERE id=?',
                            'done_when': 'UPDATE suggestions SET done_when=? WHERE id=?',
                            'owner_step': 'UPDATE suggestions SET owner_step=? WHERE id=?'}[key],
                           (json.dumps(value) if isinstance(value, dict) else value, self.sid))
        self.app.action('skill_decide', {'id': out['id'], 'choice': 'approve'}, owner_dashboard=True)
        self.assertEqual([s['status'] for s in self.app.skills.view()['skills']], ['on'])  # saved either way
        self.assertEqual(self.card()['proposed_skill'], {'created': True, 'name': 'Payroll'})
        return self.card()['status']

    def step(self, status):
        with self.store.connect() as db:
            db.execute("INSERT INTO action_jobs(id,suggestion_id,revision,payload,status,created_at,updated_at,approval_id,source,rfc_message_id) "
                       "VALUES('step1',?,'abcabcabcabc','{}',?,?,?,'approval1','dashboard','<step1@example.com>')",
                       (self.sid, status, '2026-10-30T09:00:00+00:00', '2026-10-30T09:00:00+00:00'))

    DRAFT = {'kind': 'email', 'label': 'Send reply', 'to': ['sam@example.com'], 'subject': 'Hello', 'body': 'Hi Sam,', 'revision': 'abcabcabcabc'}

    def test_an_unsent_message_keeps_the_todo_open(self):
        self.assertEqual(self.approve(next_action=self.DRAFT, outcome={'state': 'needs_you', 'needs': 'send the reply'}), 'prepared')
        self.assertEqual([a['revision'] for a in self.card()['next_actions']], ['abcabcabcabc'])  # still there to send

    def test_a_message_that_went_out_does_not(self):
        self.step('sent')
        self.assertEqual(self.approve(next_action=self.DRAFT), 'completed')

    def test_a_final_step_that_was_never_confirmed_keeps_it_open(self):
        self.step('finish_uncertain')
        self.assertEqual(self.approve(), 'prepared')

    def test_a_question_a_wait_or_a_date_keeps_it_open(self):
        for left in ({'outcome': {'state': 'needs_you', 'needs': 'Which month first?'}},
                     {'outcome': {'state': 'needs_you', 'needs': 'sign the form', 'owner_step': True}},
                     {'outcome': {'state': 'waiting', 'waiting_on': 'the accountant'}},
                     {'outcome': {'state': 'snoozed', 'until': '2026-11-02T09:00:00+00:00'}},
                     {'owner_step': 1},
                     {'done_when': 'the accountant confirmed'}):
            with self.subTest(left=left):
                self.assertEqual(self.approve(**left), 'prepared')
                self.app.action('skill_delete', {'id': self.app.skills.view()['skills'][0]['id']}, owner_dashboard=True)

    def test_when_only_the_skill_was_left_the_close_is_not_the_owners_mark_done(self):
        self.assertEqual(self.approve(outcome={'state': 'needs_you', 'needs': 'approve the skill'}), 'completed')
        with self.store.connect() as db:
            row = db.execute("SELECT source,feedback FROM decisions WHERE choice='complete'").fetchone()
        self.assertEqual(tuple(row), ('assistant', 'Done, now that the skill is saved'))
        with patch.object(self.app, 'card_chat_gateway', return_value={'messages': []}):
            items = self.app.card_chat(self.sid)['items']
        said = [(i['text'], i.get('mine')) for i in items if i['kind'] == 'event']
        self.assertEqual(said, [('Done, now that the skill is saved', None)])

    def test_a_sentence_that_only_pointed_at_a_stripped_path_goes_too(self):
        self.assertEqual(machine_delivery_push.strip_result_links('Proposed for approval, replacing the earlier version. The draft is at memory/assistant/x.md.'),
                         'Proposed for approval, replacing the earlier version.')
        self.assertEqual(machine_delivery_push.strip_result_links('Saved [the notes](memory/assistant/x.md) for you.\nNext line.'), 'Saved the notes for you.\nNext line.')


if __name__ == '__main__':
    unittest.main()
