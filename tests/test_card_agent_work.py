"""A Claude Code or Codex job's result is part of its card's state: the card's chat turn, its preparation and the
review's status read it as the latest truth of what was done, so the next step never repeats finished work."""
import datetime as dt
import json
from pathlib import Path
import tempfile
import unittest
from unittest.mock import Mock

from machine.agents import jobs as agent_jobs
from machine.chat import AGENT_DO_IT_NOTE
import machine.app.status as machine_app_status
import machine.main as machine_main
import machine.prompts.review as machine_prompts_review
import timeutil


DONE = 'The acme.example link is now live across all 14 languages, keeping the existing wording.'
STALE = 'Next, edit the agency article: link the existing words to acme.example and publish.'


class CardAgentWork(unittest.TestCase):
    def setUp(self):
        self.temp = tempfile.TemporaryDirectory()
        self.addCleanup(self.temp.cleanup)
        self.store = machine_main.Store(Path(self.temp.name) / 'events.sqlite')
        self.store.commit_page('work', {}, [{'account_id': 'work', 'source_id': 'one', 'kind': 'gmail.message', 'occurred_at': timeutil.now(),
                                             'title': 'Final entry', 'body': 'Pat sent the final entry.', 'metadata': {}, 'deleted': False}], None)
        self.sid = self.store.suggest('task', 'Acme sent the final entry', STALE, [1])['id']
        self.app = object.__new__(machine_main.App)
        self.app.store = self.store
        self.app.config = {'accounts': [], 'database': str(Path(self.temp.name) / 'events.sqlite')}
        with self.store.connect() as db:
            db.executescript(agent_jobs.SCHEMA)

    def job(self, status='result', summary=DONE, progress=None, id='aj_00000000000000a1'):
        with self.store.connect() as db:
            db.execute("INSERT INTO agent_jobs(id,suggestion_id,tool,place,status,brief,asks,summary,progress,files,created_at,updated_at,started_at,finished_at) "
                       "VALUES(?,?,'codex','local',?,'b',?,?,?,'[]','2026-10-23T09:17:00+00:00','2026-10-23T09:45:00+00:00','2026-10-23T09:31:00+00:00',?)",
                       (id, self.sid, status, json.dumps([{'at': '2026-10-23T09:30:00+00:00', 'text': 'Add the link in every language'}]),
                        summary if status == 'result' else None, progress, '2026-10-23T09:45:00+00:00' if status == 'result' else None))

    def chat_turn(self):
        """A first run, then the owner asks in the card's chat: the short follow-up turn's message."""
        self.store.decide(self.sid, 'accept', '', 'click', 'dashboard')
        self.app.preparation_step(lambda r: {'status': 'admitted'})
        with self.store.connect() as db:
            db.execute("UPDATE preparation_runs SET status='ok',finished_at=?", (timeutil.now(),))
            db.execute("UPDATE preparations SET status='done'")
            db.execute("UPDATE suggestions SET status='prepared'")
        self.store.decide(self.sid, 'other', 'Alright, and what is the next step?', 'chat-' + 'b' * 36, 'dashboard')
        calls = []
        self.app.preparation_step(lambda r: calls.append(r) or {'status': 'admitted'})
        return next(c['message'] for c in calls if c.get('message'))

    def test_the_chat_turn_knows_what_the_finished_job_did(self):
        self.job()
        message = self.chat_turn()
        self.assertIn('wrote to you in the chat', message)
        self.assertIn('Codex finished', message)
        self.assertIn(DONE, message)
        self.assertIn('Add the link in every language', message)
        self.assertIn('what it reports done is done', message)
        # The stale next step is not what the turn is told about the work: the job's result comes after it, as the newer truth.
        self.assertNotIn(STALE, message)

    def test_a_full_preparation_knows_it_too(self):
        self.job()
        self.store.decide(self.sid, 'accept', '', 'click', 'dashboard')
        calls = []
        self.app.preparation_step(lambda r: calls.append(r) or {'status': 'admitted'})
        message = next(c['message'] for c in calls if c.get('message'))
        self.assertIn('the owner tapped Do it', message)
        self.assertIn(DONE, message)

    def test_the_chat_turn_knows_where_its_files_are_and_may_run_them(self):
        # "push it live" in the to-do's chat: the turn is told the job's folder and that the ask is the owner's approval.
        self.job(id='aj_2ec3c49846bb402e')
        work = Path(self.temp.name) / 'agent-jobs' / 'aj_2ec3c49846bb402e' / 'work'
        work.mkdir(parents=True)
        message = self.chat_turn()
        self.assertIn(f'its folder: {work}', message)
        self.assertIn('run, publish or deploy what it prepared, that is their approval', message)
        self.assertIn('open the job in Codex and run it there', message)

    def do_it_message(self, choice='accept', source='dashboard'):
        """The owner's tap on the card after the job finished: the message its preparation starts with."""
        self.store.decide(self.sid, choice, '' if choice == 'accept' else 'who approves this?', 'click' if choice == 'accept' else 'chat-' + 'c' * 36, source)
        calls = []
        self.app.preparation_step(lambda r: calls.append(r) or {'status': 'admitted'})
        return next(c['message'] for c in calls if c.get('message'))

    def test_do_it_after_a_job_left_the_publish_step_runs_that_step(self):
        # A Codex job prepared and built a site update, then stopped under its own limits: "Remaining for you: run
        # ./publish.sh to push and deploy, then send the prepared reply." The owner's Do it is the approval for that step.
        self.job(summary='The update is committed and the production build passed. Remaining for you under this job\'s limits: '
                         'run ./publish.sh to push and deploy, then send the prepared reply to Pat.')
        message = self.do_it_message()
        self.assertIn('the owner tapped Do it', message)
        self.assertIn('./publish.sh to push and deploy', message)
        self.assertIn(AGENT_DO_IT_NOTE, message)
        self.assertIn('Never offer it back as a Confirm or Publish button', message)
        # Sending stays separate: the prepared reply is a draft the owner reads and sends.
        self.assertIn('save it as a draft on the to-do for the owner to read and send, and never send it in this turn', message)

    def test_a_chat_question_or_a_closed_job_is_not_that_approval(self):
        self.job()
        self.assertNotIn(AGENT_DO_IT_NOTE, self.chat_turn())  # "what is the next step?" asks, it doesn't tap Do it
        with self.store.connect() as db:
            db.execute("UPDATE agent_jobs SET outcome='set_aside'")
        self.assertNotIn(AGENT_DO_IT_NOTE, self.app.agent_work(self.sid, {'decision_id': 'click', 'suggestion_id': self.sid}))

    def test_a_tap_before_the_job_finished_or_a_run_prepared_ahead_is_not_either(self):
        self.job()
        with self.store.connect() as db:
            db.execute("INSERT INTO decisions(id,suggestion_id,choice,feedback,source,created_at) VALUES('early',?,'accept','','dashboard','2026-10-23T09:00:00+00:00')", (self.sid,))
            db.execute("INSERT INTO decisions(id,suggestion_id,choice,feedback,source,created_at) VALUES('late',?,'accept','','dashboard','2026-10-23T10:00:00+00:00')", (self.sid,))
            db.execute("INSERT INTO decisions(id,suggestion_id,choice,feedback,source,created_at) VALUES('bot',?,'accept','','assistant','2026-10-23T10:00:00+00:00')", (self.sid,))
        work = lambda **job: self.app.agent_work(self.sid, {'suggestion_id': self.sid, **job})
        self.assertIn(AGENT_DO_IT_NOTE, work(decision_id='late'))
        self.assertNotIn(AGENT_DO_IT_NOTE, work(decision_id='early'))
        self.assertNotIn(AGENT_DO_IT_NOTE, work(decision_id='bot'))
        self.assertNotIn(AGENT_DO_IT_NOTE, work(decision_id='late', ahead=True))
        self.assertNotIn(AGENT_DO_IT_NOTE, work(decision_id='late', finish={'kind': 'finish'}))
        self.assertNotIn(AGENT_DO_IT_NOTE, self.app.agent_work(self.sid))

    def test_do_it_from_a_notification_never_runs_the_step_a_job_left(self):
        # The phone's Do it button (decision id notify-…): the owner hasn't seen the job's result, so the tap is refused
        # before anything starts, and even a decision that got in is never the approval for that step.
        self.job(summary='Remaining for you under this job\'s limits: run ./publish.sh to push and deploy.')
        tap = lambda choice, suffix: self.app.action('decide', {'suggestion_id': self.sid, 'choice': choice, 'feedback': '',
                                                               'decision_id': 'notify-' + suffix}, owner_dashboard=True)
        with self.assertRaisesRegex(ValueError, 'Open the to-do to do this.'):
            tap('accept', 'a' * 36)
        with self.store.connect() as db:
            self.assertIsNone(db.execute("SELECT 1 FROM decisions WHERE id LIKE 'notify-%'").fetchone())
            db.execute("INSERT INTO decisions(id,suggestion_id,choice,feedback,source,created_at) VALUES(?,?,'accept','','dashboard','2026-10-23T10:00:00+00:00')",
                       ('notify-' + 'b' * 36, self.sid))
        self.assertNotIn(AGENT_DO_IT_NOTE, self.app.agent_work(self.sid, {'suggestion_id': self.sid, 'decision_id': 'notify-' + 'b' * 36}))
        # Snooze and Mark done stay fine from a notification; nothing else comes from one
        with self.assertRaisesRegex(ValueError, 'Open the to-do to do this.'):
            tap('send', 'c' * 36)
        self.assertEqual(tap('snooze', 'd' * 36)['status'], 'snoozed')

    def test_a_press_sent_again_counts_once_and_is_no_refusal(self):
        # The phone sends a press again with the same key when the Machine's answer got lost. The first one counted, so the
        # second is the same answer: not "Open the to-do to do this.", though the to-do is started by now.
        tap = lambda choice, key: self.app.action('decide', {'suggestion_id': self.sid, 'choice': choice, 'feedback': '',
                                                            'decision_id': key}, owner_dashboard=True)
        with self.store.connect() as db:
            db.execute("UPDATE suggestions SET status='pending' WHERE id=?", (self.sid,))
        key = 'notify-' + 'a' * 36
        tap('accept', key)
        self.assertTrue(tap('accept', key)['duplicate'])
        with self.store.connect() as db:
            self.assertEqual(db.execute('SELECT count(*) FROM decisions WHERE id=?', (key,)).fetchone()[0], 1)
            self.assertNotEqual(db.execute('SELECT status FROM suggestions WHERE id=?', (self.sid,)).fetchone()[0], 'pending')
        for choice, other in (('accept', 'notify-' + 'b' * 36), ('send', key)):  # another press, or that key for something else
            with self.assertRaisesRegex(ValueError, 'Open the to-do to do this.'):
                tap(choice, other)

    def test_every_notification_button_counts_once_however_often_it_comes(self):
        # Do it, Snooze (2 hours, until tomorrow) and Mark done, as the iPhone and Android apps send them: the same key again,
        # right away or late (a 2 hour snooze then says when it ends), changes nothing, also once the to-do moved on.
        late = (dt.datetime.now(dt.timezone.utc) + dt.timedelta(minutes=50)).replace(microsecond=0)
        presses = [('accept', {}, {}), ('complete', {}, {}), ('snooze', {'snooze_option': 'tomorrow'}, {'snooze_option': 'tomorrow'}),
                   ('snooze', {'snooze_option': '2h'}, {'snoozed_until': late.strftime('%Y-%m-%dT%H:%M:%SZ')}),       # iPhone
                   ('snooze', {'snooze_option': '2h'}, {'snoozed_until': late.strftime('%Y-%m-%dT%H:%M:%S+00:00')})]  # Android
        self.app.task_pages = Mock()
        for n, (choice, first, again) in enumerate(presses):
            with self.subTest(n=n, choice=choice):
                sid = self.store.suggest(f'press:{n}', f'Acme asks for number {n}', STALE, [1])['id']
                key = 'notify-' + f'{n:036d}'
                tap = lambda more: self.app.action('decide', {'suggestion_id': sid, 'choice': choice, 'feedback': '', 'decision_id': key, **more}, owner_dashboard=True)
                def row(sid=sid):
                    with self.store.connect() as db:
                        return tuple(db.execute('SELECT status,snoozed_until FROM suggestions WHERE id=?', (sid,)).fetchone())
                self.assertNotIn('duplicate', tap(first))
                stands = row()
                self.assertTrue(tap(again)['duplicate'])
                self.assertEqual(row(), stands)
                if choice in ('complete', 'snooze'):  # reopened or back since: the late press doesn't close or snooze it again
                    if choice == 'complete':
                        self.app.action('decide', {'suggestion_id': sid, 'choice': 'reopen', 'feedback': '', 'decision_id': f'back-{n}'}, owner_dashboard=True)
                    else:  # its time came
                        with self.store.connect() as db:
                            db.execute("UPDATE suggestions SET status='pending',snoozed_until=NULL WHERE id=?", (sid,))
                    back = row()
                    self.assertNotEqual(back, stands)
                    self.app.task_pages.reset_mock()
                    self.assertTrue(tap(again)['duplicate'])
                    self.assertEqual(row(), back)
                    self.app.task_pages.card_closed.assert_not_called()
                with self.store.connect() as db:
                    self.assertEqual(db.execute('SELECT count(*) FROM decisions WHERE id=?', (key,)).fetchone()[0], 1)
        # Not counted yet, only late: the snooze ends when it says
        sid = self.store.suggest('press:late', 'Acme asks for the last one', STALE, [1])['id']
        done = self.app.action('decide', {'suggestion_id': sid, 'choice': 'snooze', 'feedback': '', 'decision_id': 'notify-' + 'f' * 36,
                                          'snoozed_until': late.strftime('%Y-%m-%dT%H:%M:%SZ')}, owner_dashboard=True)
        self.assertEqual(dt.datetime.fromisoformat(done['snoozed_until']), late)

    def test_do_it_from_a_notification_only_starts_a_to_do_not_started_yet(self):
        tap = lambda suffix: self.app.action('decide', {'suggestion_id': self.sid, 'choice': 'accept', 'feedback': '',
                                                       'decision_id': 'notify-' + suffix}, owner_dashboard=True)
        with self.store.connect() as db:
            db.execute("UPDATE suggestions SET status='prepared' WHERE id=?", (self.sid,))
        with self.assertRaisesRegex(ValueError, 'Open the to-do to do this.'):
            tap('e' * 36)  # an old notification tapped after the draft got ready: Do it on a draft is never a button
        with self.store.connect() as db:
            db.execute("UPDATE suggestions SET status='pending' WHERE id=?", (self.sid,))
        self.assertEqual(tap('f' * 36)['status'], 'accepted')  # the old Prepare: the preparation starts

    def test_a_running_job_shows_its_progress(self):
        self.job(status='running', progress='Editing the German page')
        message = self.chat_turn()
        self.assertIn('Codex is still working on it', message)
        self.assertIn('Editing the German page', message)

    def test_the_review_status_carries_the_result(self):
        self.job()
        self.app.agents = agent_jobs.AgentJobs(self.store.connect, {'agents': {}}, Path(self.temp.name) / 'agent-jobs')
        snapshot = self.store.snapshot([])
        with self.store.connect() as db:
            self.app.agents.annotate(db, snapshot['suggestions'])
        snapshot.update(analyses=[], decisions=snapshot.get('decisions', []))
        card = next(s for s in machine_app_status.compact_status(snapshot)['suggestions'] if s['id'] == self.sid)
        self.assertEqual((card['agent_work']['tool'], card['agent_work']['status'], card['agent_work']['result']), ('Codex', 'result', DONE))
        self.assertEqual(card['agent_work']['at'], '2026-10-23T09:45:00+00:00')
        self.assertIn('agent_work', machine_prompts_review.review_prompt('run', ['work']))

    def test_no_jobs_add_nothing(self):
        self.assertEqual(self.app.agent_work(self.sid), '')
        self.assertNotIn('Claude Code or Codex on this card', self.chat_turn())


if __name__ == '__main__':
    unittest.main()
