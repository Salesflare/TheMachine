"""The owner's routines in our own engine, through the app's own step (RoutinesApp.routines_step) with a scripted model."""
import json
import os
import signal
import subprocess
import sys
import threading
import time
import unittest
from pathlib import Path
from unittest.mock import patch

sys.path[:0] = [str(Path(__file__).resolve().parent.parent), str(Path(__file__).resolve().parent)]

import test_own_loop
import test_routines
from machine import main
from machine.engine import finish, kinds
from machine.routines import core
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

    def test_one_that_was_cut_off_and_then_says_nothing_is_tried_again(self):
        def cut(handler, body):
            app.own_loop().engine.proc.kill()
            time.sleep(0.2)
        app = self.machine(FakeModel(cut, [says('Done.')], [calls('routine_result', 1, text='Two deals are open.')]))
        with patch.object(core, 'AGAIN', (0, 0, 0, 0)):
            (state, result, error), = self.follow(app)
        self.assertEqual((state, result, error), ('ready', 'Two deals are open.', None))
        self.assertEqual(self.rows(app, 'SELECT tries FROM routine_runs'), [('1',)])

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

    def test_the_app_is_killed_again_and_again_and_the_routine_is_done_once(self):
        """kill -9 at five points, once (the run goes on) and twice (it is lost, and tried again): one run of its date, one result."""
        for at, times in (('0', (2,)), ('1', (1,)), ('2', (2,)), ('events', (2,)), ('result', (1,))) if TIMES == 1 else [(p, (1, 2)) for p in ('0', '1', '2', 'events', 'result')] * TIMES:
            for kills in times:
                with self.subTest(at=at, kills=kills):
                    self.setUp()
                    self.killed(at, kills)
                    self.doCleanups()

    def killed(self, at, kills):
        left, thinking, gone = [kills], threading.Event(), threading.Event()

        def answer(handler, body):
            had = [json.loads(i['arguments'])['action'] for i in body['input'] if i['type'] == 'function_call']
            if at == str(len(had)) and left[0]:
                thinking.set()
                gone.wait(30)  # an answer that got through before the kill would lose nothing
            return [calls('events', 1, query='deals', limit=5)] if not had else [calls('events', 2, query='chairs', limit=5)] if len(had) == 1 else \
                [calls('routine_result', 3, text=f'Two deals, answer {len(fake.asked)}', name='Open deals')]
        fake = FakeModel(*[answer] * 40)
        app = self.machine(fake)
        app.config['own_loop_kinds'] = ['routine']
        (self.folder / 'app.json').write_text(json.dumps(app.config))
        marks, results = self.folder / 'marks', []
        while True:
            thinking.clear()
            gone.clear()
            marks.unlink(missing_ok=True)
            program = subprocess.Popen([sys.executable, '-W', 'ignore', __file__, 'app', str(self.folder)], env={**os.environ, 'ASSISTANT_CONFIG': str(self.folder / 'app.json')})
            until = time.monotonic() + 30
            while time.monotonic() < until and program.poll() is None:
                if left[0] and (thinking.is_set() or marks.exists() and at in marks.read_text().split()):
                    # A kill before the run's first item is on disk finds nothing begun: the run starts afresh and no try is counted.
                    # Nothing a routine does can come before that item. So the first kill waits for it, the second for "went on once".
                    if at.isdigit() and not self.rows(app, 'SELECT 1 FROM runtime_runs r JOIN runtime_items i ON i.run_id=r.id WHERE r.status IS NULL AND r.resumed=%d' % (kills - left[0])):
                        time.sleep(0.005)
                        continue
                    left[0] -= 1
                    if not at.isdigit():
                        time.sleep(0.05)  # somewhere in the lookup or the save
                    program.send_signal(signal.SIGKILL)
                    program.wait(30)
                    gone.set()
                    break
                time.sleep(0.005)
            program.wait(30)
            results += [r[0] for r in self.rows(app, "SELECT result FROM routine_runs WHERE state='ready'")]
            if program.returncode == 0:
                break
            self.assertEqual(program.returncode, -signal.SIGKILL)
        self.assertEqual(self.rows(app, 'SELECT period,state,error FROM routine_runs'), [('2026-11-09', 'ready', None)])
        self.assertEqual(len(set(results)), 1, results)
        if at.isdigit():  # in a lookup or a save it depends on what was written down of it
            self.assertEqual(self.rows(app, 'SELECT tries FROM routine_runs')[0][0], '1' if kills == 2 else None)


TIMES = int(os.environ.get('REPEAT') or 1)


def as_program(folder):
    """The app that is killed: its routines' steps until the run is over. What was tried again goes at once here, not after a minute."""
    app = object.__new__(main.App)
    app.store = main.Store(Path(folder) / 'events.sqlite')
    app.config = json.loads((Path(folder) / 'app.json').read_text())
    app.store.accounts = app.config['accounts']
    real = app.action

    def action(name, args, *more, **named):
        said = real(name, args, *more, **named)
        if name in ('events', 'routine_result'):
            with open(Path(folder) / 'marks', 'a') as file:
                file.write(name.removeprefix('routine_') + '\n')
            time.sleep(0.3)
        return said
    app.action = action
    with patch.multiple(main.App, routines_now=lambda s: T(2026, 11, 9, 9, 1), background_pause=lambda s, **k: None, background_spaced=lambda s: True,
                        background_started=lambda s: None), patch.object(core, 'AGAIN', (0, 0, 0, 0)):
        while True:
            app.routines_step()
            with app.store.connect() as db:
                if db.execute("SELECT count(*) FROM routine_runs WHERE state!='running'").fetchone()[0]:
                    return app.own_loop().engine.close()
            time.sleep(0.02)


if __name__ == '__main__':
    if sys.argv[1:2] == ['app']:
        as_program(sys.argv[2])
    else:
        unittest.main()
