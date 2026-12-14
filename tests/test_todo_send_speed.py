"""A to-do's ready draft sends as fast as a reply from its conversation: the owner's Send goes straight to the outbox's
quick lane, no preparation run. No real provider calls."""
import json
import tempfile
import unittest

from machine.app import action_runs
from machine.kinds import SEND
from test_linkedin_reply_speed import CONVERSATION, jobs, setup


def preparations(app):
    with app.store.connect() as db:
        return [dict(row) for row in db.execute('SELECT suggestion_id,job_id,status FROM preparations ORDER BY suggestion_id')]


class Transport:
    """Only the quick reply may run: a preview or a slow send fails the test."""

    def __init__(self, case):
        self.case, self.sent = case, []

    def preflight(self, action):
        self.case.fail('the to-do draft went through the preview')

    def send(self, action, job):
        self.case.fail('the to-do draft went through the slow send')

    def reply_sender(self, action):
        def quick(action, job):
            self.sent.append(action['body'])
            return {'message_id': 'urn:li:msg_message:' + job['id']}
        return quick


class TodoDraft(unittest.TestCase):
    def todo(self, app, event, **draft):
        sid = app.store.suggest('li-todo', 'Reply in the fixture conversation', 'They ask a question.', [event])['id']
        app.store.decide(sid, 'accept', '', 'fixture-accept', 'dashboard')
        action = {'kind': 'linkedin', 'label': 'Send reply', 'account_id': 'li', 'conversation_id': CONVERSATION,
                  'body': 'Friday works.', **draft}
        action = {k: v for k, v in action.items() if v is not None}
        app.action('prepare', {'suggestion_id': sid, 'body': 'Reply ready.', 'next_action': action})
        return sid

    def revision(self, app, sid):
        with app.store.connect() as db:
            return json.loads(db.execute('SELECT next_action FROM suggestions WHERE id=?', (sid,)).fetchone()[0])['revision']

    def send(self, app, sid, revision, transport):
        before = preparations(app)
        app.action('confirm_action', {'suggestion_id': sid, 'revision': revision, 'approval_id': 'fixture-send'}, owner_dashboard=True)
        self.assertEqual(app.action_step(transport, replies=True), 'sent')
        self.assertEqual(preparations(app), before, 'Send started a preparation')

    def test_ready_draft_sends_through_the_quick_reply_without_a_run(self):
        with tempfile.TemporaryDirectory() as folder:
            app, event = setup(folder)
            sid = self.todo(app, event)
            transport = Transport(self)
            self.send(app, sid, self.revision(app, sid), transport)
            self.assertEqual(transport.sent, ['Friday works.'])
            self.assertEqual([(j['status'], j['source']) for j in jobs(app)], [('sent', 'dashboard')])

    def test_edited_text_is_what_goes(self):
        with tempfile.TemporaryDirectory() as folder:
            app, event = setup(folder)
            sid = self.todo(app, event)
            revised = app.action('revise_draft', {'suggestion_id': sid, 'revision': self.revision(app, sid),
                                                  'body': 'Friday at ten works.'}, owner_dashboard=True)
            transport = Transport(self)
            self.send(app, sid, revised['revision'], transport)
            self.assertEqual(transport.sent, ['Friday at ten works.'])

    def test_without_text_the_todo_still_prepares(self):
        with tempfile.TemporaryDirectory() as folder:
            app, event = setup(folder)
            sid = app.store.suggest('li-todo', 'Reply in the fixture conversation', 'They ask a question.', [event])['id']
            app.store.decide(sid, 'accept', '', 'fixture-accept', 'dashboard')
            self.assertEqual([p['status'] for p in preparations(app)], ['queued'])
            self.assertEqual(jobs(app), [])

    def test_a_new_message_to_a_profile_keeps_its_preview(self):
        with tempfile.TemporaryDirectory() as folder:
            app, event = setup(folder)
            sid = self.todo(app, event, conversation_id=None, profile='fixture-contact', to_name='Fixture contact')
            seen = []

            class Preview(Transport):
                def preflight(self, action):
                    seen.append('preview')

                def send(self, action, job):
                    seen.append('send')
                    return {'message_id': 'urn:li:msg_message:' + job['id']}

                def reply_sender(self, action):
                    raise AssertionError('a profile message took the quick reply')

            app.action('confirm_action', {'suggestion_id': sid, 'revision': self.revision(app, sid), 'approval_id': 'fixture-send'},
                       owner_dashboard=True)
            self.assertEqual(app.action_step(Preview(self), replies=True), 'sent')
            self.assertEqual(seen, ['preview', 'send'])

    def test_every_channel_a_todo_sends_on_starts_at_once(self):
        # The quick lanes take an owner-approved to-do send by its kind, as they take a reply window's
        for kind in SEND:
            job = {'scheduled': 0, 'source': 'dashboard', 'payload': json.dumps({'kind': kind})}
            self.assertIsNotNone(action_runs.immediate_reply(job), kind)
            self.assertIsNone(action_runs.immediate_reply({**job, 'source': 'auto:fixture'}), kind)


if __name__ == '__main__':
    unittest.main()
