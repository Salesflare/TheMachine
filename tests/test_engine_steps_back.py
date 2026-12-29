"""A kind of work that keeps failing in our own engine goes to OpenClaw for a day (machine/engine/steps_back.py)."""
import datetime as dt
import sqlite3
import time
import types
import unittest
import uuid
from unittest import mock

import test_own_loop
from machine import feature_flags
from machine.app.preparation import PreparationApp
from machine.engine import runner, sessions, steps_back
from machine.store import runtime_items
from test_own_loop import FakeModel, says

NOW = dt.datetime(2026, 12, 28, 10, tzinfo=dt.timezone.utc)
REFUSED = (400, 'tools.3.schema: not understood')


class Rows(unittest.TestCase):
    """Which ends of runs count, from the rows alone."""

    def setUp(self):
        self.db = sqlite3.connect(':memory:')
        self.addCleanup(self.db.close)
        runtime_items.ensure(self.db)
        self.db.execute('CREATE TABLE milestones(name TEXT PRIMARY KEY,at TEXT,detail TEXT)')
        self.config = {'database': 'x', feature_flags.FIRST: True}
        self.at = NOW - dt.timedelta(hours=5)

    def ran(self, *ends, kind='review', todo=None):
        for status, error in ends:
            self.at += dt.timedelta(minutes=5)
            job = uuid.uuid4().hex
            runtime_items.open_run(self.db, job, job, kind, 'openai', 'gpt-fake', self.at.isoformat())
            runtime_items.mark(self.db, job, status=status, error=error)
            if todo:
                self.db.execute('INSERT INTO preparation_runs VALUES(?,?)', (job, todo))

    def back(self, now=NOW, kind='review'):
        return steps_back.until(self.db, self.config, kind, now) is not None

    def test_two_in_a_row(self):
        broken = ('error', 'refused')
        self.ran(broken)
        self.assertFalse(self.back())
        self.ran(('ok', None), broken)
        self.assertFalse(self.back())
        self.ran(broken)
        self.assertTrue(self.back())
        self.assertFalse(self.back(kind='routine'))  # each kind by itself
        self.ran(('ok', None))  # one that was still going ended well
        self.assertFalse(self.back())

    def test_one_bad_to_do_is_not_enough(self):
        self.db.execute('CREATE TABLE preparation_runs(job_id TEXT,suggestion_id TEXT)')
        broken, back = ('error', 'refused'), lambda: self.back(kind='preparation')
        self.ran(broken, broken, broken, kind='preparation', todo='a')  # tried again, and again
        self.assertFalse(back())
        self.ran(broken, kind='preparation', todo='b')
        self.assertTrue(back())
        self.ran(broken, kind='preparation', todo='b')  # and it stays so when that one is tried again
        self.assertTrue(back())
        self.ran(('ok', None), kind='preparation', todo='c')
        self.assertFalse(back())
        self.ran(('ok', steps_back.NOT_SAVED), broken, kind='preparation', todo='d')
        self.assertFalse(back())
        self.ran(broken, kind='preparation')  # a run whose to-do isn't known counts by itself
        self.assertTrue(back())

    def test_what_is_a_failure_of_ours(self):
        for end in (('error', 'refused'), ('error', 'context_overflow'), ('error', 'review_not_finished'), ('error', None), ('timed_out', None), ('lost', 'runtime_lost'), ('ok', steps_back.NOT_SAVED)):
            with self.subTest(end):
                self.ran(('ok', None), end, end)
                self.assertTrue(self.back())
        limits = [('error', error) for error in ('usage_limited', 'rate_limited', 'auth_failed', 'not_eligible', 'no_model', 'connection_error', 'provider_error', sessions.HANDED_OVER)]
        for end in (*limits, ('aborted', None), ('lost', 'cut_off'), ('lost', None), ('timed_out', 'connection_error')):
            with self.subTest(end):
                self.ran(('ok', None), end, end, end)
                self.assertFalse(self.back())
                self.ran(('error', 'refused'), end)
                self.assertFalse(self.back())
                self.ran(('error', 'refused'), end)  # such an end between two failures changes nothing
                self.assertTrue(self.back())

    def test_ours_again_after_a_day_and_with_a_new_version(self):
        self.ran(('error', 'refused'), ('error', 'refused'))
        self.assertTrue(self.back(self.at + dt.timedelta(hours=23)))
        tomorrow = self.at + dt.timedelta(hours=25)
        self.assertFalse(self.back(tomorrow))
        self.at = tomorrow
        self.ran(('error', 'refused'))  # once more is enough then
        self.assertTrue(self.back(self.at))
        self.at += dt.timedelta(minutes=1)
        self.db.execute("INSERT INTO milestones VALUES('preparation_version',?,'2.0')", (self.at.isoformat(),))
        self.assertFalse(self.back(self.at))
        self.ran(('error', 'refused'))
        self.assertFalse(self.back(self.at))
        self.ran(('error', 'refused'))
        self.assertTrue(self.back(self.at))

    def test_only_where_our_engine_is_the_default(self):
        self.ran(('error', 'refused'), ('error', 'refused'))
        for more in ({'own_loop': True}, {'own_loop': False}, {'manage_url': 'https://x.example/m'}, *([] if feature_flags.EVERYONE else [{feature_flags.FIRST: False}])):
            self.assertIsNone(steps_back.until(self.db, {**self.config, **more}, 'review', NOW), more)
        self.assertEqual(steps_back.shown(self.db, self.config, NOW), ['review'])
        self.ran(('error', 'refused'), ('error', 'refused'), kind='page')  # OpenClaw has no such work
        self.assertFalse(self.back(kind='page'))


class StepsBack(test_own_loop.Base):
    """Through the runner, with the real engine and a scripted model."""

    def setUp(self):
        super().setUp()
        self.now = dt.datetime.now(dt.timezone.utc)
        with self.connect() as db:
            db.executescript('''CREATE TABLE milestones(name TEXT PRIMARY KEY,at TEXT,detail TEXT);
                CREATE TABLE preparation_calls(job_id TEXT,call_id TEXT,tool TEXT,params TEXT,result TEXT,error TEXT,finished_at TEXT);''')
        there = mock.patch('machine.engine.tools.owner_settings.shutil', types.SimpleNamespace(which=lambda name: '/x/openclaw' if self.openclaw else None))
        there.start()
        self.addCleanup(there.stop)
        self.openclaw = True
        (self.folder / 'skills-catalog.json').write_text('{"skills": []}')  # OpenClaw's list, as on a Machine that has it

    def app(self, fake, **config):
        made = super().app(fake, **{'database': str(self.folder / 'x.sqlite'), feature_flags.FIRST: True, **config})
        if 'own_loop' not in config:
            del made.config['own_loop']
        return made

    def runs(self, fake, **config):
        """The runner as a (re)started app has it."""
        return runner.Runner(self.app(fake, **config), self.engine, lambda: self.now)

    def start(self, kind='preparation', job=None):
        return {'action': 'start', 'kind': kind, 'job_id': job or uuid.uuid4().hex, 'message': 'Do it'}

    def one(self, runs, **more):
        start = self.start(**more)
        self.assertTrue(runs.takes(start))
        runs.handle(start)
        return self.wait(runs, start['job_id'])

    def test_after_two_it_is_openclaws_also_after_a_restart(self):
        fake = FakeModel(REFUSED, REFUSED)
        runs = self.runs(fake)
        with self.assertLogs('personal-assistant', 'INFO') as log:
            self.assertEqual(self.one(runs)['error'], 'refused')
            runs = self.runs(fake)  # between the two as well
            self.assertEqual(self.one(runs)['error'], 'refused')
        self.assertEqual(['goes to OpenClaw' in line for line in log.output].count(True), 1)
        self.assertIn('kind=preparation goes to OpenClaw for a day', '\n'.join(log.output))
        for again in (runs, self.runs(fake)):
            self.assertFalse(again.takes(self.start()))
            self.assertTrue(again.takes(self.start('routine')))
        self.assertTrue(runs.takes({'action': 'status', 'job_id': next(iter(runs.runs))}))  # what began here is still asked here
        self.now += dt.timedelta(hours=25)
        self.assertEqual(self.one(self.runs(fake))['status'], 'ok')
        self.assertTrue(self.runs(fake).takes(self.start()))

    def test_how_a_run_ended_is_kept_before_anyone_hears_it(self):
        """With a disk that takes its time: the start right after the second failure is not ours."""
        runs, mark = self.runs(FakeModel(REFUSED, REFUSED)), runtime_items.mark

        def slow(*args, **values):
            time.sleep(0.3)
            mark(*args, **values)
        with mock.patch.object(runtime_items, 'mark', slow):
            self.one(runs), self.one(runs)
            self.assertFalse(runs.takes(self.start()))

    def test_nobody_to_go_to_or_the_owner_chose(self):
        fake = FakeModel(REFUSED, REFUSED)
        runs = self.runs(fake)
        self.one(runs), self.one(runs)
        self.assertFalse(runs.takes(self.start()))
        for config in ({'own_loop': True}, {'openclaw_off': True}, {'openclaw_off': 'unused'}):
            self.assertTrue(self.runs(fake, **config).takes(self.start()), config)
        self.openclaw = False
        self.assertTrue(runs.takes(self.start()))

    def test_a_restart_in_the_middle(self):
        """The app ends during a run: it goes on in the next one, and what is cut off in a step nobody knows the end of is no failure of ours."""
        fake = FakeModel(REFUSED, [says('Done.')])
        self.one(self.runs(fake))
        job = uuid.uuid4().hex
        with self.connect() as db:
            runtime_items.open_run(db, job, job, 'preparation', None, None, self.now.isoformat())
        runtime_items.Record(self.connect, job, job, lambda: self.now.isoformat()).add([{'type': 'message', 'role': 'user', 'text': 'Do it'}])
        runs = self.runs(fake)
        self.assertEqual(self.wait(runs, job)['status'], 'ok')
        self.assertTrue(runs.takes(self.start()))
        for _ in range(2):
            job = uuid.uuid4().hex
            with self.connect() as db:
                runtime_items.open_run(db, job, job, 'preparation', None, None, self.now.isoformat())
                db.execute("INSERT INTO preparation_calls(job_id,call_id,tool) VALUES(?,'call_1','browser')", (job,))
            runtime_items.Record(self.connect, job, job, lambda: self.now.isoformat()).add(
                [{'type': 'message', 'role': 'user', 'text': 'Do it'}, calls_kept('browser')])
            runs = self.runs(fake)
            self.assertEqual(self.wait(runs, job)['status'], 'lost')
            with self.connect() as db:
                self.assertTrue(sessions.unsure(db, job))  # so the app never starts it again by itself, here or in OpenClaw
        self.assertTrue(self.runs(fake).takes(self.start()))

    def test_a_stop_and_a_limit_are_no_failures(self):
        fake = FakeModel(lambda handler, body: time.sleep(1), (429, 'insufficient_quota'), lambda handler, body: time.sleep(1), 401)
        runs = self.runs(fake)
        for ends in ('aborted', 'error', 'aborted', 'error'):
            start = self.start()
            runs.handle(start)
            if ends == 'aborted':
                time.sleep(0.2)
                runs.handle({'action': 'stop', 'job_id': start['job_id']})
            self.assertEqual(self.wait(runs, start['job_id'])['status'], ends)
        self.assertTrue(runs.takes(self.start()))

    def test_a_run_given_up_counts_and_its_open_step_is_the_owners_to_look_at(self):
        for busy, error in ((False, 'runtime_lost'), (True, 'cut_off')):
            job, runs = uuid.uuid4().hex, self.runs(FakeModel())
            with self.connect() as db:
                runtime_items.open_run(db, job, job, 'preparation', None, None, self.now.isoformat())
                if busy:
                    db.execute("INSERT INTO preparation_calls(job_id,call_id,tool) VALUES(?,'c1','browser')", (job,))
            run = runs.run(job, job, runner.kinds.KINDS['preparation'])
            run.ways.append(runs.route({}))
            with mock.patch.object(runs, 'lines', side_effect=sqlite3.OperationalError('locked')), self.assertLogs('personal-assistant', 'ERROR'):
                runs.follow(run)
            with self.connect() as db:
                row = runtime_items.run(db, job)
            self.assertEqual((row['status'], row['error'], run.done['status']), ('lost', error, 'lost'))

    def test_a_to_do_left_without_a_result(self):
        fake = FakeModel([says('Done.')])
        runs = self.runs(fake)
        with mock.patch.object(runner.Runner, 'left_open', return_value='Save it.'), mock.patch.object(runner.Runner, 'told_open', return_value=9):
            for _ in range(2):
                self.assertEqual(self.one(runs)['status'], 'ok')  # its receipt is as before: the app sees that nothing was saved
        self.assertFalse(runs.takes(self.start()))

    def test_what_settings_shows(self):
        runs = self.runs(FakeModel(REFUSED, REFUSED))
        app = runs.app
        self.assertEqual(PreparationApp.stepped_back_view(app), [])
        self.one(runs), self.one(runs)
        for there in ('/x/openclaw', None):
            with mock.patch('machine.app.preparation.shutil', types.SimpleNamespace(which=lambda name, at=there: at)):
                self.assertEqual(PreparationApp.stepped_back_view(app), ['preparation'] if there else [])
        app.config['openclaw_off'] = True
        self.assertEqual(PreparationApp.stepped_back_view(app), [])


def calls_kept(name):
    return {'type': 'call', 'id': 'call_1', 'name': name, 'arguments': '{"action":"act","kind":"click","ref":"e1"}'}


if __name__ == '__main__':
    unittest.main()
