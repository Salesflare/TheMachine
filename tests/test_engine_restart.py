"""The engine or the app killed (kill -9) at five points of a run: it goes on or it is lost, a save is never done twice, and
it never stays "running". Each point runs TIMES times (10 in the full check, REPEAT=10). And a chat that goes from one
runtime to the other. The model is a script; the app that is killed is this file, started as a program."""
import contextlib
import json
import os
import signal
import sqlite3
import subprocess
import sys
import threading
import time
import unittest
import uuid
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path[:0] = [str(ROOT), str(ROOT / 'tests')]
import run_record  # noqa: E402
from machine.engine import host, runner, sessions  # noqa: E402
from machine.store import runtime_items  # noqa: E402
import test_own_loop  # noqa: E402
from test_own_loop import FakeModel, calls, says  # noqa: E402

TIMES = int(os.environ.get('REPEAT') or 1)
# Where it is killed: while the model thinks about its first, second or third answer, in a lookup, in a save
POINTS = ('model 0', 'events', 'model 1', 'prepare', 'model 2')


class App:
    """What the runner needs of the app, with every action written to a file as it begins."""

    def __init__(self, folder, slow=0.4):
        self.folder, self.slow, self.store = Path(folder), slow, self
        self.config = {'own_loop': True, 'openclaw_config': str(self.folder / 'openclaw.json'), 'openclaw_workspace': str(self.folder)}

    def connect(self):
        @contextlib.contextmanager
        def opened():
            db = sqlite3.connect(self.folder / 'x.sqlite', timeout=20)
            try:
                with db:
                    yield db
            finally:
                db.close()
        return opened()

    def slack_named_out(self, result):
        return result

    def action(self, name, args):
        if name == 'preparation_tool_intent':
            return {'active': True}
        if name in ('events', 'prepare'):
            with open(self.folder / 'done', 'a') as file:
                file.write(name + '\n')
            time.sleep(self.slow)
        return {'ok': name}


def as_program(folder, engine, job, begin):
    """The app that is killed: starts the run, or asks how one is that it finds, until that has an answer."""
    runs = runner.Runner(App(folder), host.Host([engine]))
    if begin:
        runs.handle({'action': 'start', 'job_id': job, 'message': 'Do it'})
    while True:
        receipt = runs.handle({'action': 'status', 'job_id': job})
        if receipt['status'] != 'pending':
            print(json.dumps(receipt), flush=True)
            return
        time.sleep(0.02)


class Restart(test_own_loop.Base):
    def setUp(self):
        super().setUp()
        self.at, self.thinking = None, threading.Event()

    def model(self):
        """Looks, then saves, then says so: by what the session holds, so it goes on where it was."""
        def answer(handler, body):
            had = [i['name'] and json.loads(i['arguments'])['action'] for i in body['input'] if i['type'] == 'function_call']
            answered = len([i for i in body['input'] if i['type'] == 'function_call_output'])
            if self.at == f'model {answered}':
                self.at = None
                self.thinking.set()
                time.sleep(0.4)
            return [says('Saved.')] if 'prepare' in had else [calls('prepare', 2, body='x')] if 'events' in had else [calls('events', 1, event_ids=[1])]
        fake = FakeModel(*[answer] * 30)
        self.app(fake)
        return fake

    def actions(self):
        with contextlib.suppress(FileNotFoundError):
            return (self.folder / 'done').read_text().split()
        return []

    def reach(self, point):
        until = time.monotonic() + 20
        while time.monotonic() < until:
            if self.thinking.is_set() if point.startswith('model') else point in self.actions():
                return time.sleep(0.05)
            time.sleep(0.005)
        self.fail('never came to ' + point)

    def fresh(self, point):
        self.job, self.at = uuid.uuid4().hex, point if point.startswith('model') else None
        self.thinking.clear()
        (self.folder / 'done').unlink(missing_ok=True)

    def test_the_engine_is_killed(self):
        self.model()
        for point in POINTS * TIMES:
            with self.subTest(point):
                self.fresh(point)
                engine = host.Host([self.program])
                runs = runner.Runner(App(self.folder), engine)
                runs.handle({'action': 'start', 'job_id': self.job, 'message': 'Do it'})
                self.reach(point)
                engine.proc.kill()
                self.assertEqual(self.wait(runs)['status'], 'ok')
                self.assertEqual(self.actions(), ['events', 'prepare'])
                engine.close()

    def test_the_app_is_killed(self):
        self.model()
        for point in POINTS * TIMES:
            with self.subTest(point):
                self.fresh(point)
                self.program_app(True)
                self.reach(point)
                self.child.send_signal(signal.SIGKILL)
                self.child.communicate()
                self.program_app(False)
                receipt = json.loads(self.child.communicate(timeout=30)[0])
                done = self.actions()
                self.assertEqual(done.count('prepare'), 1)
                if point == 'prepare':  # it may have been done: nobody knows, so it isn't done again
                    self.assertEqual((receipt['status'], receipt['error']), ('lost', 'runtime_lost'))
                    again = runner.Runner(App(self.folder), self.engine)
                    self.assertEqual(again.handle({'action': 'start', 'job_id': self.job, 'message': 'Do it'})['status'], 'admitted')
                    self.assertEqual(again.handle({'action': 'status', 'job_id': self.job})['status'], 'lost')
                    self.assertEqual(self.actions().count('prepare'), 1)
                else:
                    self.assertEqual(receipt['status'], 'ok')

    def program_app(self, begin):
        self.child = subprocess.Popen([sys.executable, __file__, 'app', str(self.folder), self.program, self.job, str(int(begin))], stdout=subprocess.PIPE, text=True)
        self.addCleanup(self.child.stdout.close)
        self.addCleanup(self.child.kill)

    def test_once_only_and_not_after_a_stop_or_long_ago(self):
        def cut(*items, **row):
            job = uuid.uuid4().hex
            with self.connect() as db:
                runtime_items.open_run(db, job, job, 'preparation', None, None, '2026-12-22T10:00:00+00:00')
                runtime_items.mark(db, job, **row)
            runtime_items.Record(self.connect, job, job, lambda: row.get('at') or runs.now().isoformat()).add([{'type': 'message', 'role': 'user', 'text': 'Do it'}, *items])
            return job
        fake = self.model()
        runs = runner.Runner(App(self.folder, 0), self.engine)
        said = {'type': 'message', 'role': 'assistant', 'text': 'Saved.'}
        for job, status in ((cut(resumed=1), 'lost'), (cut(status='aborted'), 'aborted'), (cut(status='timed_out'), 'timed_out'), (cut(said), 'ok')):
            self.assertEqual(runs.handle({'action': 'status', 'job_id': job})['status'], status)
        job = cut()
        self.assertEqual(runs.handle({'action': 'stop', 'job_id': job})['status'], 'aborted')
        old = cut()
        with self.connect() as db:
            db.execute("UPDATE runtime_items SET at='2026-01-01T00:00:00+00:00' WHERE run_id=?", (old,))
        self.assertEqual(runs.handle({'action': 'status', 'job_id': old})['status'], 'lost')
        self.assertEqual(fake.asked, [])

    def test_an_engine_that_cannot_start_leaves_the_run_to_openclaw(self):
        self.model()
        runs = runner.Runner(App(self.folder), host.Host([str(self.folder / 'none')]))
        self.assertIsNone(runs.handle({'action': 'start', 'job_id': self.job, 'message': 'Do it'}))
        self.assertFalse(runs.takes({'action': 'status', 'job_id': self.job}))  # and OpenClaw is asked about it


class BetweenRuntimes(test_own_loop.Base):
    """run_1 to run_3 in one chat; `ours` ran in our engine."""

    def setUp(self):
        super().setUp()
        with self.connect() as db:
            db.executescript('CREATE TABLE preparation_runs(job_id TEXT,suggestion_id TEXT,session_job_id TEXT,started_at TEXT)')
            run_record.ensure(db)
            for n in (1, 2, 3):
                at = f'2026-11-0{n}T10:00:00+00:00'
                db.execute("INSERT INTO preparation_runs VALUES(?,'todo',?,?)", (f'run_{n}', None if n == 1 else 'run_1', at))
                run_record.open_run(db, f'run_{n}', 'preparation', at, suggestion_id='todo')
                run_record.add_turn(db, f'run_{n}', 'owner', f'Question {n}', at, 'q', suggestion_id='todo')
                run_record.add_turn(db, f'run_{n}', 'reply', f'Answer {n}', at, 'a', suggestion_id='todo')

    def ours(self, *runs):
        with self.connect() as db:
            for run in runs:
                runtime_items.open_run(db, run, 'run_1', 'preparation', None, None, '')

    def test_what_the_other_one_said(self):
        with self.connect() as db:
            said = sessions.elsewhere(db, 'run_1', 'new', True)
            self.assertEqual([part for part in said.split('\n\n')[1:]], [line for n in (1, 2, 3) for line in (f'The owner: Question {n}', f'You: Answer {n}')])
            self.assertEqual(sessions.elsewhere(db, 'run_1', 'new', False), '')
        self.ours('run_2')
        with self.connect() as db:
            self.assertNotIn('Answer 2', sessions.elsewhere(db, 'run_1', 'new', True))
            self.assertIn('Answer 3', sessions.elsewhere(db, 'run_1', 'new', True))
            self.assertEqual(sessions.elsewhere(db, 'run_1', 'new', False), '')  # OpenClaw had the last one
        self.ours('run_3')
        with self.connect() as db:
            self.assertEqual(sessions.elsewhere(db, 'run_1', 'new', True), '')
            said = sessions.elsewhere(db, 'run_1', 'new', False)
        self.assertIn('Answer 2', said)
        self.assertNotIn('Answer 1', said)

    def test_a_chat_from_openclaw_goes_on_here(self):
        fake = FakeModel([says('Fourteen.')])
        self.assertEqual(self.go_in('run_1', fake), 'ok')
        text = json.dumps(fake.asked[0]['input'])
        self.assertIn('Answer 3', text)
        self.assertLess(text.index('Answer 3'), text.index('And how many?'))

    def go_in(self, session, fake):
        runs = runner.Runner(self.app(fake), self.engine)
        runs.handle({'action': 'start', 'job_id': self.job, 'session_job_id': session, 'message': 'And how many?'})
        return self.wait(runs)['status']

    def test_back_to_openclaw(self):
        start = {'action': 'start', 'job_id': 'new', 'session_job_id': 'run_1', 'message': 'And how many?'}
        self.assertIs(sessions.back(self.connect, start, 60_000), start)  # our engine never had it
        self.ours('run_3')
        sent = sessions.back(self.connect, start, 60_000)
        self.assertIn('Answer 3', sent['message'])
        self.assertTrue(sent['message'].endswith('And how many?'))
        self.assertIs(sessions.back(self.connect, start, 50), start)
        for other in ({**start, 'action': 'status'}, {**start, 'kind': 'review'}, {**start, 'job_id': 'run_1'}):
            self.assertIs(sessions.back(self.connect, other, 60_000), other)

    def test_only_the_newest_part_of_a_long_one(self):
        with self.connect() as db:
            run_record.add_turn(db, 'run_3', 'reply', 'x' * 40_000 + ' the end', '2026-11-04T10:00:00+00:00', 'b', suggestion_id='todo')
            said = sessions.elsewhere(db, 'run_1', 'new', True)
        self.assertLess(len(said), sessions.LIMIT + 300)
        self.assertTrue(said.endswith('the end'))


if __name__ == '__main__':
    if sys.argv[1:2] == ['app']:
        as_program(*sys.argv[2:5], sys.argv[5] == '1')
    else:
        unittest.main()
