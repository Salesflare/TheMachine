"""A Do it in our own engine that stops without saving anything ("Saved.", and nothing was): it is told so once, in the same run.
What it still doesn't save then is the app's to judge, as before: its retry a minute later. The model is a script."""
import dataclasses
import json
import unittest
from unittest import mock

from machine.runs import preparation_state
import test_engine_slack_wait
from machine import main
from machine.engine import kinds, runner
from machine.engine.kinds import rules
from machine.store import runtime_items
from test_engine_fallback import FULL
from test_own_loop import ROOT, FakeModel, calls, says


class ToldToSave(test_engine_slack_wait.SlackWait):
    test_it_waits_and_goes_on_once = None

    def todo(self, *script):
        self.fake = FakeModel(*script)
        app = self.machine(self.fake)
        with app.store.connect() as db:
            event = db.execute("SELECT id FROM events WHERE source_id='m1'").fetchone()['id']
        self.sid = app.action('suggest', {'dedupe_key': 'price', 'title': 'Send Jonas the price', 'body': 'He asks.', 'event_ids': [event]})['id']
        app.store.decide(self.sid, 'accept', '', 'click-' + self.sid, 'dashboard')
        self.on = app
        return app

    def saves(self, handler, body):
        return [calls('prepare', 3, suggestion_id=self.sid, job_id=self.row(self.on, self.sid)['job_id'], body='We agreed on **900 euro**.', outcome='answered')]

    def told(self):
        """How often each request to the model held the words."""
        return [json.dumps(asked['input'], ensure_ascii=False).count(kinds.UNSAVED) for asked in self.fake.asked]

    def over(self, app):
        self.steps(app, lambda: self.ran(app) and self.ran(app)[0] != (None,) and self.now(app)[0] not in ('starting', 'running'))
        return dict(zip(('status', 'error', 'auto_retries', 'retries_spent'), self.now(app)))

    def now(self, app):
        with app.store.connect() as db:  # not row(): a retry's run isn't on record before it starts
            return tuple(db.execute('SELECT status,error,auto_retries,retries_spent FROM preparations WHERE suggestion_id=?', (self.sid,)).fetchone())

    def test_told_once_and_then_it_saves(self):
        app = self.todo([says('Saved.')], self.saves)
        row = self.over(app)
        self.assertEqual((row['status'], row['retries_spent'], self.ran(app), self.told()), ('done', 0, [('ok',)], [0, 1]))

    def test_its_own_words_are_no_evidence(self):
        """The reminder brings the run's first answer back as part of its session: an address it made up there is still made up."""
        app = self.todo([says('I would write to dana@guessed.example.')], self.saves)
        given = []
        real = runner.checks.given
        with mock.patch.object(runner.checks, 'given', side_effect=lambda told: given.append(real(told)[0][1]) or real(told)):
            self.over(app)
        self.assertEqual(len(given), 2)
        self.assertNotIn('guessed.example', given[1])
        self.assertIn(kinds.UNSAVED, given[1])

    def test_told_once_and_then_as_before(self):
        app = self.todo([says('Saved.')], [says('Saved.')])
        row = self.over(app)
        self.assertEqual((row['status'], row['error'], row['auto_retries'], self.ran(app), self.told()),
                         ('queued', 'run_ended_without_preparation', 1, [('ok',)], [0, 1]))

    def test_after_a_limit_a_save_with_the_ended_runs_id_is_saved(self):
        """The message of the run that ended on the limit is in the session too, and the model may take its id from there."""
        for action, more, end in (('prepare', {'body': 'We agreed on **900 euro**.', 'outcome': 'answered'}, 'done'),
                                  ('preparation_blocked', {'reason': 'Which price?', 'details': 'No price anywhere.'}, 'blocked')):
            with self.subTest(action):
                self.tearDown()
                self.setUp()
                ids = []
                app = self.todo(FULL, lambda handler, body: [calls(action, 3, suggestion_id=self.sid, job_id=ids[0], **more)])
                self.steps(app, lambda: self.now(app)[:2] == ('queued', 'usage_limited'))
                with app.store.connect() as db:
                    ids.append(db.execute('SELECT job_id FROM preparation_runs').fetchone()[0])
                    db.execute('UPDATE preparations SET retry_at=NULL')  # there is room again
                app.usage_limit = None
                self.assertEqual(self.over(app), {'status': end, 'error': None, 'auto_retries': 0, 'retries_spent': 0})
                self.assertNotEqual(self.row(app, self.sid)['job_id'], ids[0])
                self.assertEqual(len(self.fake.asked), 2)

    def test_not_when_it_saved_or_is_stuck(self):
        blocked = lambda handler, body: [calls('preparation_blocked', 3, suggestion_id=self.sid, job_id=self.row(self.on, self.sid)['job_id'], reason='Which price?', details='No price anywhere.')]  # noqa: E731
        for end, status in ((self.saves, 'done'), (blocked, 'blocked')):
            with self.subTest(status):
                self.tearDown()
                self.setUp()
                app = self.todo(end, [says('Saved.')])
                self.assertEqual(self.over(app)['status'], status)
                self.assertEqual(sum(self.told()), 0)

    def test_not_when_the_owner_moved_on(self):
        def dismissed(handler, body):
            self.on.store.decide(self.sid, 'reject', '', 'no-' + self.sid, 'dashboard')
            return [says('Saved.')]
        app = self.todo(dismissed)
        self.steps(app, lambda: self.ran(app) and self.ran(app)[0] != (None,))
        self.assertEqual(self.told(), [0])

    def test_closed_while_its_start_is_written_down_it_stays_closed(self):
        app = self.todo(self.saves)
        with app.store.connect() as db:  # the owner's click lands between the app's look and its write
            db.execute("CREATE TRIGGER click AFTER UPDATE OF status ON preparation_runs WHEN new.status='running' "
                       "BEGIN UPDATE preparations SET status='cancelled' WHERE job_id=new.job_id; END")
        with mock.patch.object(app, 'preparation_gateway', return_value={'status': 'admitted'}):
            app.preparation_step(app.preparation_gateway)
        self.assertEqual(self.now(app)[0], 'cancelled')

    def test_not_when_there_is_no_step_left(self):
        short = dataclasses.replace(kinds.KINDS['preparation'], rounds=1)
        with mock.patch.dict(kinds.KINDS, preparation=short):
            app = self.todo([says('Saved.')])
            self.assertEqual(self.over(app)['error'], 'run_ended_without_preparation')
        self.assertEqual(self.told(), [0])

    def test_over_a_restart_it_counts_as_told(self):
        for told in (False, True):
            with self.subTest(told=told):
                self.tearDown()
                self.setUp()
                app = self.todo(self.saves)
                with mock.patch.object(app, 'preparation_gateway', return_value={'status': 'admitted'}):
                    app.preparation_step(app.preparation_gateway)
                job = self.row(app, self.sid)['job_id']
                with app.store.connect() as db:
                    runtime_items.ensure(db)
                    runtime_items.open_run(db, job, job, 'preparation', None, None, main.now(), True)
                say = lambda role, text: {'type': 'message', 'role': role, 'text': text}  # noqa: E731
                runtime_items.Record(app.store.connect, job, job, main.now).add(
                    [say('user', 'Do it'), say('assistant', 'Saved.'), *([say('user', kinds.UNSAVED), say('assistant', 'Saved.')] if told else [])])
                row = self.over(app)
                self.assertEqual((row['status'], len(self.fake.asked)), ('queued', 0) if told else ('done', 1))

    def test_a_look_that_fails_ends_the_run_as_before(self):
        with mock.patch.object(runner.finish, 'left_open', side_effect=runner.sqlite3.OperationalError('locked')):
            app = self.todo([says('Saved.')])
            self.assertEqual(self.over(app)['error'], 'run_ended_without_preparation')

    def test_what_waits_for_a_result(self):
        app = self.todo(self.saves)
        with mock.patch.object(app, 'preparation_gateway', return_value={'status': 'admitted'}):
            app.preparation_step(app.preparation_gateway)
        job = self.row(app, self.sid)['job_id']
        with app.store.connect() as db:
            waits = lambda: preparation_state.waits_for_result(db, job)  # noqa: E731
            self.assertTrue(waits())
            self.assertFalse(preparation_state.waits_for_result(db, 'another'))
            for column, value in (('held', '{}'), ('slack_resume_at', main.now())):
                db.execute(f'UPDATE preparation_runs SET {column}=? WHERE job_id=?', (value, job))
                self.assertFalse(waits(), column)
                db.execute(f'UPDATE preparation_runs SET {column}=NULL WHERE job_id=?', (job,))
            for status in ('queued', 'done', 'blocked', 'stopped', 'snoozed'):
                db.execute('UPDATE preparations SET status=? WHERE job_id=?', (status, job))
                self.assertFalse(waits(), status)

    def test_the_words_that_invite_it_are_only_openclaws(self):
        text = (ROOT / 'PREPARATION.md').read_text(encoding='utf-8')
        for words in rules.NOT_HERE:
            self.assertEqual(text.count(words), 1)  # still there word for word, or it would no longer be left out
            self.assertNotIn(words, rules.fitting(text, {'assistant_signals', 'read', 'exec', 'browser'}))
        self.assertIn('- Save last: the run ends with its saved result or blocker.', rules.fitting(text, set()))
        for there, here in rules.OTHERWISE:  # each is still in the file, so what we say instead is told
            self.assertEqual((text.count(there), rules.fitting(text, {'browser'}).count(here)), (1, 1))


if __name__ == '__main__':
    unittest.main()
