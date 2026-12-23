"""The owner's routines in our own engine, through the app's own step (RoutinesApp.routines_step) with a scripted model."""
import json
import time
import unittest
from unittest.mock import patch

import test_own_loop
import test_routines
from machine import main
from machine.engine import finish, kinds
from test_own_loop import FakeModel, calls, says

T = test_routines.T


class Routines(test_own_loop.Base):
    def machine(self, fake, **config):
        given = self.app(fake, **{'own_loop_kinds': ['routine'], **config}).config
        app = object.__new__(main.App)
        app.store = main.Store(self.folder / 'events.sqlite')
        app.config = {**given, 'accounts': [dict(x) for x in test_routines.ACCOUNTS], 'timezone': 'Europe/Brussels', 'openclaw_state': str(self.folder / 'none.sqlite'),
                      'database': str(self.folder / 'events.sqlite'), 'engine': self.program}
        app.store.accounts = app.config['accounts']
        self.clock = T(2026, 11, 9, 6, 0)  # a Monday, early
        for name, value in (('routines_now', lambda s: self.clock), ('background_pause', lambda s, **k: None), ('background_spaced', lambda s: True),
                            ('background_started', lambda s: None), ('routine_spawn', lambda s, target, run_id: target(run_id))):
            p = patch.object(main.App, name, value)
            p.start()
            self.addCleanup(p.stop)
        self.addCleanup(lambda: app.own_loop() and app.own_loop().engine.close())
        app.action('routine_new', {'words': 'every Monday at 9, sum up my open deals'}, owner_dashboard=True)
        self.clock = T(2026, 11, 9, 9, 1)
        return app

    def follow(self, app):
        for _ in range(600):
            app.routines_step()
            run = self.rows(app, 'SELECT state,result,error FROM routine_runs')
            if run and run[0][0] not in ('running', 'waiting', 'started'):
                return run
            time.sleep(0.02)
        self.fail(f'still {run}')

    def rows(self, app, query):
        with app.store.connect() as db:
            return [tuple(row) for row in db.execute(query)]

    def test_a_due_routine_reads_and_its_report_ends_the_run(self):
        fake = FakeModel([calls('events', 1, query='deals', limit=5)], [calls('routine_result', 2, text='Two deals are open.', name='Open deals')])
        app = self.machine(fake)
        (state, result, error), = self.follow(app)
        self.assertEqual((result, error), ('Two deals are open.', None), state)
        for _ in range(200):
            if self.rows(app, 'SELECT kind,status FROM runtime_runs') == [('routine', 'ok')]:
                break
            time.sleep(0.02)
        self.assertEqual(self.rows(app, 'SELECT kind,status FROM runtime_runs'), [('routine', 'ok')])
        self.assertEqual(len(fake.asked), 2)  # no third call to hear "saved" back
        self.assertIn('one routine of the owner', fake.asked[0]['instructions'])
        self.assertIn('You are running a routine for the owner', json.dumps(fake.asked[0]['input']))
        self.assertEqual({tool['name'] for tool in fake.asked[0]['tools']}, set(kinds.KINDS['routine'].tools) - {'web_search'})  # no search service is set up here

    def test_a_run_that_reports_nothing_failed(self):
        app = self.machine(FakeModel([says('I looked and am done.')]))
        (state, result, error), = self.follow(app)
        self.assertEqual((state, result, error), ('failed', None, 'no_result'))

    def test_it_only_reads(self):
        """What the gate says to a routine's run is what the model gets back; nothing is done."""
        fake = FakeModel([calls('suggest', 1, title='A new to-do', body='x', event_ids=[])], [calls('routine_result', 2, nothing=True, why='Nothing new')])
        app = self.machine(fake)
        self.follow(app)
        self.assertEqual(self.rows(app, 'SELECT count(*) FROM suggestions'), [(0,)])
        self.assertIn('A routine reads but never posts', json.dumps(fake.asked[1]['input']))

    def test_which_saves_end_it(self):
        kind, asked = kinds.KINDS['routine'], json.dumps({'action': 'routine_result'})
        for answer, over in (({'saved': True, 'next': 'End'}, True), ({'saved': True, 'recipe': 'kept', 'next': 'End'}, True),
                             ({'saved': True, 'recipe': 'not kept: no steps', 'next': 'End'}, False), ({'saved': False, 'voice': {}, 'next': 'Again'}, False),
                             ({'error': 'too long'}, False)):
            self.assertEqual(finish.ends(kind, asked, json.dumps(answer)), over, answer)
        self.assertIsNone(finish.ends(kind, json.dumps({'action': 'events'}), '{"events": []}'))

    def test_only_when_named_and_never_with_gbrain_on(self):
        app = self.machine(FakeModel())
        start = {'kind': 'routine', 'action': 'start', 'background': True, 'job_id': '1' * 32, 'message': 'x'}
        self.assertTrue(app.own_loop().takes(start))
        app.config['gbrain'] = {'on': True}
        self.assertFalse(app.own_loop().takes(start))
        app.config.update(gbrain=None, own_loop_kinds=['review'])
        self.assertFalse(app.own_loop().takes(start))
        app.config['own_loop_kinds'] = None
        self.assertFalse(app.own_loop().takes(start))


if __name__ == '__main__':
    unittest.main()
