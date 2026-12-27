"""A model none of us checked is tried once by itself, at a quiet moment (machine/quiet_trial.py). The trial itself: test_engine_trial.py."""
import contextlib
import dataclasses
import datetime as dt
import json
import sqlite3
import sys
import types
from pathlib import Path
from unittest import mock

ROOT = Path(__file__).resolve().parent.parent
sys.path[:0] = [str(ROOT), str(ROOT / 'tests')]
import model_check  # noqa: E402
import timeutil  # noqa: E402
from machine import faults, feature_flags, notify, quiet_trial  # noqa: E402
from machine.app.model_pacing import ModelPacingApp  # noqa: E402
from machine.engine import claude_program, route as routes, trial  # noqa: E402
from test_engine_route import Settings  # noqa: E402

DAY = dt.timedelta(days=1)


class QuietTrial(Settings):
    def setUp(self):
        super().setUp()
        self.config |= {'database': str(self.folder / 'events.sqlite'), 'own_loop_first': True}
        with contextlib.closing(sqlite3.connect(self.config['database'])) as db:
            db.execute('CREATE TABLE preparations(status TEXT)')
            db.execute('CREATE TABLE milestones(name TEXT PRIMARY KEY,at TEXT,detail TEXT)')
            db.commit()
        self.openclaw('mistral/mistral-made-up', profiles={'mistral': ('mistral', 'api_key')})
        self.asked, self.codes, self.limits, self.release = [], [], [], 'release-20261227-1000'
        self.now = dt.datetime(2026, 12, 28, 14, 0, tzinfo=dt.timezone.utc)
        self.enterContext(mock.patch.object(timeutil, 'local_tz', return_value=dt.timezone.utc))
        self.enterContext(mock.patch.object(timeutil, 'now', side_effect=lambda: self.now.isoformat()))
        self.enterContext(mock.patch.object(faults, 'running_release', side_effect=lambda: self.release))
        self.run_it = mock.patch.object(trial, 'run', side_effect=self.run_trial)
        self.run_it.start()
        self.addCleanup(mock.patch.stopall)
        self.enterContext(mock.patch.object(notify, 'active', return_value=False))
        self.seen = self.enterContext(mock.patch.object(notify, 'last_seen', return_value=0))

    def run_trial(self, config, way, engine=None, by_itself=False):
        if by_itself:
            self.assertEqual(trial.row(config, way)['why'], 'stopped')  # written down before anything is asked
        self.limits.append(by_itself)
        self.asked.append(way.model)
        code = self.codes.pop(0) if self.codes else None
        if not code:
            trial.keep(config, way, {'ok': True, 'passed': [], 'window': 128_000})
        return code

    def step(self, after=dt.timedelta()):
        self.now += after
        return quiet_trial.step(self.config, lambda: contextlib.closing(sqlite3.connect(self.config['database'])), now=self.now)

    def view(self):
        return quiet_trial.view(self.config)

    def checked(self, **found):
        with contextlib.closing(sqlite3.connect(self.config['database'])) as db:
            db.execute("INSERT OR REPLACE INTO milestones(name,detail) VALUES(?,?)", (model_check.NAME, json.dumps({'at': self.now.isoformat(), **found})))
            db.commit()

    def test_the_plans_other_model_keeps_the_limit(self):
        way = dataclasses.replace(routes.untried(self.config, 'mistral', 'mistral-made-up'), api=claude_program.API)
        other, asked = dataclasses.replace(way, model='next'), []

        def server(which):
            asked.append(which.model)
            raise trial.Failed('no_model' if which is way else 'tools')
        self.run_it.stop()
        with mock.patch.object(trial, 'server', server), mock.patch.object(routes, 'on_claude', return_value=other), \
                mock.patch.object(trial, 'run', wraps=trial.run) as run:
            self.assertEqual(run(self.config, way, by_itself=True), 'tools')
        self.assertEqual(asked, ['mistral-made-up', 'next'])
        self.assertIs(run.call_args.args[-1], True)

    def test_nothing_is_tried_while_the_provider_is_down(self):
        self.checked(model='mistral/other', ok=False, error='The provider answered 503')
        self.assertIsNone(self.step())
        self.assertEqual((self.asked, self.view()[0]['state']), ([], 'waits'))  # and it isn't one of its two tries
        self.checked(model='openai/other', ok=False, error='The provider answered 503')  # another one is down
        self.assertEqual(self.step(), '')

    def test_it_is_tried_once_the_provider_answers_again(self):
        self.checked(model='mistral/other', ok=False, error='The provider answered 503')
        self.assertIsNone(self.step())
        self.checked(model='mistral/other', ok=True)
        self.assertEqual(self.step(), '')

    def test_once_and_never_again_after_a_pass(self):
        self.assertEqual(self.view(), [{'model': 'mistral/mistral-made-up', 'state': 'waits', 'uses': 'key'}])
        self.assertIsNone(routes.route(self.config))
        self.assertEqual(self.step(), '')
        self.assertIsNotNone(routes.route(self.config))
        self.release = 'release-20270103-1000'
        self.assertIsNone(self.step(30 * DAY))
        self.assertEqual(len(self.asked), 1)
        self.assertEqual(self.view(), [{'model': 'mistral/mistral-made-up', 'state': 'passed', 'uses': 'key', 'at': '2026-12-28T14:00:00+00:00'}])

    def test_only_where_our_engine_is_the_default_of_a_self_hosted_machine(self):
        here = dict(self.config)
        for change in ({'own_loop_first': False}, {'manage_url': 'https://x.example'}, {'own_loop': False}, {'openclaw_off': True}):
            self.config = {**here, **change}
            with mock.patch.object(feature_flags, 'EVERYONE', False):
                self.assertIsNone(self.step(), change)
                self.assertEqual(self.view(), [], change)
        self.assertEqual(self.asked, [])

    def test_a_model_we_checked_is_not_tried(self):
        with mock.patch.dict(routes.CHECKED, {'mistral': 'today'}):
            self.assertIsNone(self.step())
            self.assertEqual(self.view(), [])

    def test_a_failure_gets_one_more_try_with_a_new_release(self):
        self.codes = ['tools', 'tools', 'tools']
        self.assertEqual(self.step(), 'tools')
        self.assertEqual({k: self.view()[0][k] for k in ('state', 'why')}, {'state': 'failed', 'why': 'tools'})
        self.assertIsNone(self.step(9 * DAY))
        self.release = 'release-20270103-1000'
        self.assertEqual(self.step(), 'tools')
        self.release = 'release-20270104-1000'
        self.assertIsNone(self.step(9 * DAY))
        self.assertEqual(len(self.asked), 2)
        self.openclaw('mistral/mistral-another', profiles={'mistral': ('mistral', 'api_key')})
        self.assertEqual(self.step(), 'tools')  # another model starts anew

    def test_what_may_be_better_tomorrow_and_what_cost_nothing(self):
        self.codes = ['timed_out', 'timed_out']
        self.assertEqual(self.step(), 'timed_out')
        self.assertIsNone(self.step(DAY / 2))
        self.assertEqual(self.step(DAY / 2), 'timed_out')
        self.assertIsNone(self.step(9 * DAY))
        self.openclaw('mistral/mistral-another', profiles={'mistral': ('mistral', 'api_key')})
        self.codes = ['usage_limited', 'usage_limited', 'usage_limited']
        self.assertEqual(self.step(), 'usage_limited')
        self.assertEqual(self.view()[0]['state'], 'waits')
        self.assertIsNone(self.step(DAY / 48))
        self.assertEqual(self.step(DAY / 24), 'usage_limited')
        self.assertIsNone(self.step(DAY / 24))
        self.assertEqual(self.step(DAY), 'usage_limited')
        self.assertEqual(self.step(DAY), '')

    def test_an_app_that_is_stopped_in_the_middle_does_not_begin_over_and_over(self):
        with mock.patch.object(trial, 'run', side_effect=KeyboardInterrupt), self.assertRaises(KeyboardInterrupt):
            self.step()
        self.assertIsNone(self.step(DAY / 2))
        self.assertEqual(self.step(DAY / 2), '')

    def test_never_while_somebody_waits_works_or_sleeps(self):
        with mock.patch.object(notify, 'active', return_value=True):
            self.assertIsNone(self.step())
        self.seen.return_value = self.now.timestamp() - 60
        self.assertIsNone(self.step())
        self.seen.return_value = 0
        with contextlib.closing(sqlite3.connect(self.config['database'])) as db:
            db.execute("INSERT INTO preparations VALUES('running')")
            db.commit()
            self.assertIsNone(self.step())
            db.execute('DELETE FROM preparations')
            db.commit()
        self.now = self.now.replace(hour=4)  # the backup's hours
        self.assertIsNone(self.step())
        self.now = self.now.replace(hour=14)
        self.assertEqual(self.step(), '')

    def test_the_owners_press_runs_all_of_it_and_a_dear_one_waits_for_that(self):
        self.codes = ['dear']
        self.assertEqual(self.step(), 'dear')
        self.assertEqual(self.view()[0]['state'], 'dear')
        self.release = 'release-20270103-1000'
        self.assertIsNone(self.step(9 * DAY))
        app = types.SimpleNamespace(config=self.config)
        for name in ('model_trials', 'model_trial_run'):
            setattr(app, name, types.MethodType(getattr(ModelPacingApp, name), app))
        with self.assertRaises(Exception):
            ModelPacingApp.model_trial_action(app, 'model_trial', {'model': 'mistral/mistral-made-up'})
        with self.assertRaises(ValueError):
            ModelPacingApp.model_trial_action(app, 'model_trial', {'model': 'openai/another'}, True)
        self.codes = ['usage_limited']
        app.model_trial_run('mistral/mistral-made-up')
        self.assertEqual({k: app.model_trials()[0][k] for k in ('state', 'now')}, {'state': 'dear', 'now': 'usage_limited'})
        with mock.patch('threading.Thread') as thread:
            self.assertEqual(ModelPacingApp.model_trial_action(app, 'model_trial', {'model': 'mistral/mistral-made-up'}, True)['model_trials'][0]['state'], 'testing')
            self.assertEqual(thread.call_count, 1)
            ModelPacingApp.model_trial_action(app, 'model_trial', {'model': 'mistral/mistral-made-up'}, True)
            self.assertEqual(thread.call_count, 1)  # one at a time
        app.model_trial_run('mistral/mistral-made-up')
        self.assertEqual(app.model_trials()[0]['state'], 'passed')
        self.assertEqual(self.limits, [True, False, False])

    def test_settings_asks_at_most_once_a_minute(self):
        app = types.SimpleNamespace(config=self.config)
        with mock.patch.object(quiet_trial, 'view', return_value=[{'model': 'a/b'}]) as view:
            self.assertEqual(ModelPacingApp.model_trials(app), ModelPacingApp.model_trials(app))
            self.assertEqual(view.call_count, 1)
        self.assertEqual(ModelPacingApp.model_trials(types.SimpleNamespace(config={})), [])


del Settings  # its own tests run in its own file


if __name__ == '__main__':
    import unittest
    unittest.main()
