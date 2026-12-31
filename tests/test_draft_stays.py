"""A ready draft stays on a to-do through its chat (2026-12). A save that didn't repeat the draft wiped it: a snooze, a
routine or a plain question lost it, sometimes while the answer said it was ready. Synthetic data only."""
import datetime as dt
import json
import unittest

import machine.app.preparation as preparation
from machine.app.card_actions import draft_stays
from test_chat_save_applied import ChatSaves

DRAFT = {'kind': 'email', 'label': 'Send', 'account_id': 'work', 'to': ['sam@example.com'], 'subject': 'Your receipt',
         'body': 'Hi Sam,\n\nHere is the receipt.\n\nBest,\n\nAlex'}


class DraftStays(ChatSaves):
    def setUp(self):
        super().setUp()
        self.save(self.turn('Write the reply', 'chat-0'), next_actions=[DRAFT], needs='check the draft and send it', body='The reply is ready.')
        self.assertEqual(self.drafts(), [DRAFT['body']])

    def drafts(self):
        with self.store.connect() as db:
            value = json.loads(db.execute('SELECT next_action FROM suggestions WHERE id=?', (self.sid,)).fetchone()[0] or 'null')
        return [a['body'] for a in preparation.next_actions.actions(value) if a['kind'] == 'email']

    def itself(self, key):
        """A run nobody asked for in words, as after a new message."""
        job = self.turn('A new message came in', key)
        with self.store.connect() as db:
            db.execute("UPDATE decisions SET choice='prepare_ahead',source='assistant',feedback='' WHERE id=(SELECT decision_id FROM preparations WHERE job_id=?)", (job,))
        return job

    def later(self):
        return (dt.datetime.now(dt.timezone.utc) + dt.timedelta(days=7)).isoformat()

    def test_an_answer_a_snooze_or_a_routine_keeps_it(self):
        for n, more in enumerate(({'outcome': 'answered'}, {'outcome': 'answered', 'next_actions': []},
                                  {'outcome': 'snoozed', 'snooze_until': self.later()},
                                  {'outcome': 'snoozed', 'snooze_until': self.later(), 'next_actions': []}, {'needs': 'say which date'})):
            with self.subTest(more):
                self.save(self.turn('A message', f'chat-{n + 1}'), body='', reply='Done.', **more)
                self.assertEqual(self.drafts(), [DRAFT['body']])

    def test_prepared_again_by_itself_it_says_whether_the_draft_still_holds(self):
        """A message came in after the draft was made: the run finds it still right and saves only its words."""
        for n, (more, left) in enumerate((({'drop_draft': False}, [DRAFT['body']]), ({'next_actions': [{**DRAFT, 'body': 'Hi Sam, shorter.\n\nAlex'}]}, ['Hi Sam, shorter.\n\nAlex']),
                                          ({'drop_draft': True, 'body': 'Sam has it already.', 'needs': 'say whether Kim needs one'}, []))):
            with self.subTest(more):
                job = self.itself(f'ahead-{n}')
                with self.assertRaisesRegex(ValueError, 'still has: email to sam@example.com.*drop_draft:false'):
                    self.save(job, body='The reply is ready.', needs='check the draft and send it')
                self.save(job, **{'body': 'The reply is ready.', 'needs': 'check the draft and send it', **more})
                self.assertEqual(self.drafts(), left)

    def test_a_blocker_keeps_it_through_the_next_answer(self):
        job = self.turn('Add Kim in Cc', 'chat-1')
        self.store.preparation_blocked(self.sid, job, 'No address for Kim')
        self.assertEqual(self.drafts(), [DRAFT['body']])
        self.save(self.turn('Never mind Kim', 'chat-2'), outcome='answered', reply='Fine.')
        self.assertEqual(self.drafts(), [DRAFT['body']])

    def test_gone_when_the_owner_drops_it_or_it_is_over(self):
        for n, more in enumerate(({'outcome': 'answered', 'drop_draft': True}, {'outcome': 'already_done'}, {'outcome': 'done'})):
            with self.subTest(more):
                self.save(self.turn('Write it', f'write-{n}'), next_actions=[DRAFT], needs='check the draft and send it', body='The reply is ready.')
                self.save(self.turn('I called Sam', f'chat-{n + 1}'), body='Handled by phone.', needs=None, **more)
                self.assertEqual(self.drafts(), [])

    def test_a_new_draft_replaces_it(self):
        self.save(self.turn('Shorter', 'chat-1'), next_actions=[{**DRAFT, 'body': 'Hi Sam, the receipt.\n\nAlex'}], needs='check the draft and send it')
        self.assertEqual(self.drafts(), ['Hi Sam, the receipt.\n\nAlex'])

    def test_one_of_two_rewritten_asks_about_the_other_and_never_loses_it(self):
        kim = {**DRAFT, 'label': 'Send to Kim', 'to': ['kim@example.com'], 'subject': 'The receipt', 'body': 'Hi Kim,\n\nCan you check it?\n\nAlex'}
        same = {**kim, 'label': 'Send the second', 'to': ['sam@example.com']}  # the same person, another subject
        for n, (other, change) in enumerate(((kim, {'body': 'Hi Sam, shorter.\n\nAlex'}), (same, {'body': 'Hi Sam, shorter.\n\nAlex'}),
                                             (kim, {'body': 'Hi Sam, shorter.\n\nAlex', 'subject': 'Another subject'}),
                                             (kim, {'body': 'Hi Sam, shorter.\n\nAlex', 'to': ['sam.lee@example.com']}))):
            with self.subTest(n):
                self.save(self.turn('Write both', f'write-{n}'), next_actions=[DRAFT, other], needs='check the drafts and send them', drop_draft=True)
                self.assertEqual(len(self.drafts()), 2)
                job, both = self.turn('Shorter for Sam', f'chat-{n}'), {'next_actions': [{**DRAFT, **change}], 'needs': 'check the drafts and send them'}
                with self.assertRaisesRegex(ValueError, other['to'][0] + '.*drop_draft:false'):
                    self.save(job, **both)
                self.assertEqual(len(self.drafts()), 2)
                self.save(job, drop_draft=False, **both)
                self.assertEqual(sorted(self.drafts()), sorted([other['body'], change['body']]))
                self.save(self.turn('Skip the other one', f'skip-{n}'), drop_draft=True, **both)
                self.assertEqual(self.drafts(), [change['body']])

    def test_dropping_without_saying_which_never_takes_both(self):
        kim = {**DRAFT, 'label': 'Send to Kim', 'to': ['kim@example.com'], 'subject': 'The receipt', 'body': 'Hi Kim,\n\nCan you check it?\n\nAlex'}
        self.save(self.turn('Also write Kim', 'chat-1'), next_actions=[DRAFT, kim], needs='check the drafts and send them')
        job = self.turn('Skip the one to Kim', 'chat-2')
        for more in ({}, {'next_actions': []}):
            with self.assertRaisesRegex(ValueError, 'email to sam@example.com "Your receipt"; email to kim@example.com "The receipt".*drop_draft:\\['):
                self.save(job, outcome='answered', drop_draft=True, **more)
        for wrong in ('email', 'email to lee@example.com', ['email to kim@example.com', 'x']):
            with self.assertRaisesRegex(ValueError, 'names no single one'):
                self.save(job, outcome='answered', drop_draft=wrong)
        self.assertEqual(len(self.drafts()), 2)
        self.save(self.turn('Skip the one to Kim', 'chat-2b'), outcome='answered', drop_draft=['email to Kim@example.com "The receipt"'])
        self.assertEqual(self.drafts(), [DRAFT['body']])
        self.save(self.turn('Write both again', 'chat-3'), next_actions=[DRAFT, kim], needs='check the drafts and send them')
        self.save(self.turn('Skip both', 'chat-4'), outcome='answered', drop_draft=['sam@example.com', 'kim@example.com'])
        self.assertEqual(self.drafts(), [])

    def test_a_draft_for_someone_else_only_is_asked_about(self):
        job = self.turn('Also write Kim', 'chat-1')
        kim = {**DRAFT, 'label': 'Send to Kim', 'to': ['kim@example.com'], 'subject': 'The receipt', 'body': 'Hi Kim,\n\nCan you check it?\n\nAlex'}
        with self.assertRaisesRegex(ValueError, 'sam@example.com.*drop_draft:false'):
            self.save(job, next_actions=[kim])
        self.save(job, next_actions=[kim], drop_draft=False)
        self.assertEqual(sorted(self.drafts()), sorted([DRAFT['body'], kim['body']]))

    def test_where_it_can_mean_either_the_run_says_which(self):
        for n, more in enumerate(({'next_actions': []}, {'outcome': 'waiting', 'waiting_on': 'Kim to approve it'})):
            for drop in (False, True):
                with self.subTest(more, drop=drop):
                    self.save(self.turn('Write it', f'write-{n}-{drop}'), next_actions=[DRAFT], needs='check the draft and send it', body='The reply is ready.')
                    job = self.turn('A message', f'chat-{n}-{drop}')
                    with self.assertRaisesRegex(ValueError, 'drop_draft:false.*drop_draft:true'):
                        self.save(job, **more)
                    self.assertEqual(self.drafts(), [DRAFT['body']])
                    self.save(job, drop_draft=drop, **more)
                    self.assertEqual(self.drafts(), [] if drop else [DRAFT['body']])

    def test_a_sent_one_never_comes_back(self):
        for status, kept in (('sent', []), ('done', []), ('queued', [DRAFT['body']]), ('failed', [DRAFT['body']])):
            with self.subTest(status):
                self.save(self.turn('Write it', f'write-{status}'), next_actions=[DRAFT], needs='check the draft and send it', body='The reply is ready.')
                with self.store.connect() as db:
                    action = json.loads(db.execute('SELECT next_action FROM suggestions WHERE id=?', (self.sid,)).fetchone()[0])
                revision = preparation.next_actions.actions(action)[0]['revision']
                self.store.confirm_action(self.sid, revision, 'tap-' + status, 'dashboard')
                with self.store.connect() as db:
                    db.execute('UPDATE action_jobs SET status=? WHERE suggestion_id=?', (status, self.sid))
                self.save(self.turn('What did they ask?', f'ask-{status}'), outcome='answered', reply='A receipt.')
                self.assertEqual(self.drafts(), kept)
                with self.store.connect() as db:
                    db.execute('DELETE FROM action_jobs')

    def test_a_run_nobody_wrote_to_replaces_the_result_as_before(self):
        ready = [{'kind': 'email', 'label': 'Send'}]
        self.assertIsNone(draft_stays([], {}, {'state': 'answered'}, None))  # save_prepared gives it no steps then
        self.assertEqual(draft_stays(ready, {}, {'state': 'answered'}, None)['actions'], ready)

    def test_the_chat_message_says_what_is_ready(self):
        job = {'job_id': 'j', 'suggestion_id': self.sid}
        self.assertIn('leaves next_actions out keeps the drafts', preparation.chat_prompt(job))
        self.assertIn(self.app.ready_line(job), '\n\nReady on this to-do now: email to sam@example.com "Your receipt".')
        self.save(self.turn('I called', 'chat-1'), outcome='answered', reply='Fine.', drop_draft=True)
        self.assertEqual(self.app.ready_line(job), '\n\nReady on this to-do now: no draft or step.')

if __name__ == '__main__':
    unittest.main()
