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

    def later(self):
        return (dt.datetime.now(dt.timezone.utc) + dt.timedelta(days=7)).isoformat()

    def test_an_answer_a_snooze_or_a_routine_keeps_it(self):
        for n, more in enumerate(({'outcome': 'answered'}, {'outcome': 'answered', 'next_actions': []},
                                  {'outcome': 'snoozed', 'snooze_until': self.later()},
                                  {'outcome': 'snoozed', 'snooze_until': self.later(), 'next_actions': []}, {'needs': 'say which date'})):
            with self.subTest(more):
                self.save(self.turn('A message', f'chat-{n + 1}'), body='', reply='Done.', **more)
                self.assertEqual(self.drafts(), [DRAFT['body']])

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
        self.assertIn(self.app.ready_line(job), '\n\nReady on this to-do now: email.')
        self.save(self.turn('I called', 'chat-1'), outcome='answered', reply='Fine.', drop_draft=True)
        self.assertEqual(self.app.ready_line(job), '\n\nReady on this to-do now: no draft or step.')

if __name__ == '__main__':
    unittest.main()
