"""The engine or the app killed (kill -9) at five points of a run: it goes on or it is lost, a save is never done twice, and
it never stays "running". Each point runs TIMES times (10 in the full check, REPEAT=10). And a chat that goes from one
runtime to the other. The model is a script; the app that is killed is this file, started as a program."""
import contextlib
import dataclasses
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
from unittest import mock

ROOT = Path(__file__).resolve().parent.parent
sys.path[:0] = [str(ROOT), str(ROOT / 'tests')]
from machine import chat_files  # noqa: E402
import machine.main as machine_main  # noqa: E402
from machine.runs import going, run_record  # noqa: E402
import timeutil  # noqa: E402
from machine.engine import host, runner, sessions  # noqa: E402
from machine.store import runtime_items  # noqa: E402
import test_own_loop  # noqa: E402
from test_own_loop import FakeModel, calls, says  # noqa: E402

TIMES = int(os.environ.get('REPEAT') or 1)
# Where it is killed: while the model thinks about its first, second or third answer, in a lookup, in a save
POINTS = ('model 0', 'events', 'model 1', 'prepare', 'model 2')


class App:
    """What the runner needs of the app, with every action written to a file as it begins."""

    def __init__(self, folder, slow=0.4, purpose=None):
        self.folder, self.slow, self.store, self.purpose = Path(folder), slow, self, purpose
        self.config = {'own_loop': True, 'own_loop_browser': True, 'openclaw_config': str(self.folder / 'openclaw.json'), 'openclaw_workspace': str(self.folder)}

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
        if name == 'run_purpose':
            return {'purpose': self.purpose}
        if name in ('events', 'prepare'):
            with open(self.folder / 'done', 'a') as file:
                file.write(name + '\n')
            time.sleep(self.slow)
        return {'ok': name}


def whole_app(folder, engine, slow=0.3):
    """The real app around a run (its store, its worker's step, its actions), each action written to a file."""
    app = object.__new__(machine_main.App)
    app.store = machine_main.Store(Path(folder) / 'events.sqlite')
    app.config = {'accounts': [{'id': 'work', 'kind': 'gmail'}], 'database': str(Path(folder) / 'events.sqlite'), 'own_loop': True, 'own_loop_browser': True, 'engine': engine,
                  'openclaw_config': str(Path(folder) / 'openclaw.json'), 'openclaw_workspace': str(folder)}
    (Path(folder) / 'skills-catalog.json').write_text('{"skills": []}')
    real = app.action

    def action(name, args, *more, **named):
        if name not in ('events', 'prepare', 'remember_fact'):
            return real(name, args, *more, **named)
        note(folder, name)
        time.sleep(slow)
        result = real(name, args, *more, **named)
        note(folder, name + '_done')
        time.sleep(slow)
        return result
    app.action = action
    return app


def note(folder, what):
    with open(Path(folder) / 'done', 'a') as file:
        file.write(what + '\n')


def as_program(folder, engine):
    """The app that is killed: its worker's steps, until the to-do's work is over."""
    app = whole_app(folder, engine)
    while True:
        app.preparation_step(app.preparation_gateway)
        with app.store.connect() as db:
            if db.execute("SELECT 1 FROM preparations WHERE status NOT IN ('queued','starting','running') OR retry_at IS NOT NULL").fetchone():
                return time.sleep(1)  # what is still under way writes its last line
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
        fake = FakeModel(*[answer] * 30 * TIMES)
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

    def test_the_service_is_stopped(self):
        """systemd ends the engine and the app at the same moment: the app that is on its way out leaves the run alone, and the next one ends it."""
        self.model()
        for point in (p for p in POINTS if p != 'prepare'):  # in a save: what is written down of it decides (AppKilled, the real app)
            with self.subTest(point):
                self.fresh(point)
                app, engine = App(self.folder), host.Host([self.program])
                app.stop = threading.Event()
                runs = runner.Runner(app, engine)
                runs.handle({'action': 'start', 'job_id': self.job, 'message': 'Do it'})
                self.reach(point)
                engine.proc.terminate()
                time.sleep(0.05)  # the app may hear of the engine's end before of its own
                app.stop.set()
                time.sleep(1.2)
                with self.connect() as db:
                    self.assertEqual(db.execute('SELECT resumed,status FROM runtime_runs WHERE id=?', (self.job,)).fetchone(), (0, None))
                engine.close()
                after = host.Host([self.program])
                self.assertEqual(self.wait(runner.Runner(App(self.folder), after))['status'], 'ok')
                self.assertEqual(self.actions().count('prepare'), 1)
                after.close()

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
        tried, busy = cut(resumed=1), []
        for _ in range(2):  # told once that it is lost, `assistant busy` counts it no longer
            with self.connect() as db:
                busy.append(tried in [r['id'] for r in going.engine(db, now=runs.now())])
            self.assertEqual(runs.handle({'action': 'status', 'job_id': tried})['status'], 'lost')
        self.assertEqual(busy, [True, False])
        self.assertEqual(fake.asked, [])

    def test_what_cannot_be_kept_ends_the_run(self):
        self.model()
        runs = runner.Runner(App(self.folder), self.engine)
        with mock.patch.object(runtime_items.Record, 'add', side_effect=sqlite3.OperationalError('disk is full')):
            runs.handle({'action': 'start', 'job_id': self.job, 'message': 'Do it'})
            self.assertEqual(self.wait(runs)['status'], 'lost')
        self.assertEqual(self.actions(), [])

    def test_a_locked_database_is_waited_for(self):
        """Held right before each thing a run must keep: its question to a tool, the tool's answer and how it ended."""
        class Hasty(App):
            def connect(self):
                @contextlib.contextmanager
                def opened():
                    with contextlib.closing(sqlite3.connect(self.folder / 'x.sqlite', timeout=0.1)) as db, db:  # 20 seconds in the app
                        yield db
                return opened()

        for held in ('add', 'end'):
            with self.subTest(held=held):
                self.model()
                (self.folder / 'done').unlink(missing_ok=True)
                job, runs, times = uuid.uuid4().hex, runner.Runner(Hasty(self.folder, slow=0), self.engine), []
                add, keep_end = runtime_items.Record.add, runner.Runner.keep_end

                def hold():
                    """Somebody else writes for a second, from before this write on."""
                    locked = threading.Event()

                    def write():
                        with contextlib.closing(sqlite3.connect(self.folder / 'x.sqlite', timeout=20, isolation_level=None)) as db:
                            db.execute('BEGIN IMMEDIATE')
                            locked.set()
                            time.sleep(1)
                            db.execute('ROLLBACK')
                    times.append(threading.Thread(target=write))
                    times[-1].start()
                    self.assertTrue(locked.wait(20))

                def adds(record, items):
                    if held == 'add' and len(times) < 2 and items and items[0]['type'] != 'message' and items is not adds.items:
                        adds.items = items
                        hold()
                    return add(record, items)
                adds.items = None

                def ends(self_, run, said):
                    if held == 'end' and not times:
                        hold()
                    return keep_end(self_, run, said)
                with mock.patch.object(runtime_items.Record, 'add', adds), mock.patch.object(runner.Runner, 'keep_end', ends):
                    runs.handle({'action': 'start', 'job_id': job, 'message': 'Do it'})
                    ended = self.wait(runs, job)
                for thread in times:
                    thread.join()
                self.assertEqual(ended['status'], 'ok')
                self.assertEqual((self.actions(), len(times)), (['events', 'prepare'], 2 if held == 'add' else 1))
                with self.connect() as db:
                    self.assertEqual(runtime_items.run(db, job)['status'], 'ok')

    def test_another_model_is_kept_when_the_engine_is_killed(self):
        """The first model refuses, the second answers: the run goes on with the second, for the owner who asked for it."""
        self.model()
        self.fresh('events')
        engine, seen = host.Host([self.program]), []
        runs = runner.Runner(App(self.folder), engine)
        good = runs.route({})
        bad = dataclasses.replace(good, base_url='http://127.0.0.1:9/v1', model='first')

        def after(config, tried, error, background, asked):
            seen.append(([way.model for way in tried], background, asked))
            return good
        with mock.patch.object(runner, 'route', lambda *args: bad), mock.patch.object(runner, 'after', after):
            runs.handle({'action': 'start', 'job_id': self.job, 'message': 'Do it', 'background': False, 'thinking': 'low'})
            self.reach('events')
            engine.proc.kill()
            self.assertEqual(self.wait(runs)['status'], 'ok')
        self.assertEqual((seen, self.actions()), ([(['first'], False, 'low')], ['events', 'prepare']))
        with self.connect() as db:
            kept = runtime_items.run(db, self.job)  # what the app goes by when it starts again itself
        self.assertEqual((kept['background'], kept['thinking']), (False, 'low'))
        engine.close()

    def test_included_ai_hears_what_a_run_is_for(self):
        """At its start as the request says; taken up by a new app what that one works out, or nothing: never a guess."""
        def cut():
            job = uuid.uuid4().hex
            with self.connect() as db:
                runtime_items.open_run(db, job, job, 'preparation', None, None, timeutil.now())
            runtime_items.Record(self.connect, job, job, timeutil.now).add([{'type': 'message', 'role': 'user', 'text': 'Do it'}])
            return job
        heard, fake = [], FakeModel(*[lambda handler, body: heard.append(handler.headers.get('X-Machine-Purpose')) or [says('Saved.')]] * 6)
        self.app(fake)
        self.job = uuid.uuid4().hex
        for request in ({'purpose': 'change'}, {}, {'purpose': 'Words of theirs'}):
            runs = runner.Runner(App(self.folder), self.engine)
            runs.handle({'action': 'start', 'job_id': self.job, 'message': 'Do it', **request})
            self.wait(runs)
            self.job = uuid.uuid4().hex
        for app in (App(self.folder, purpose='draft'), App(self.folder)):
            self.assertEqual(self.wait(runner.Runner(app, self.engine), cut())['status'], 'ok')
        broken = App(self.folder)
        broken.action = mock.Mock(side_effect=OSError('away'))
        self.assertEqual(self.wait(runner.Runner(broken, self.engine), cut())['status'], 'ok')
        self.assertEqual(heard, ['change', None, None, 'draft', None, None])

    def test_no_other_provider_hears_it_and_included_ai_does_after_one(self):
        heard = {'own': [], 'included': []}
        note_it = lambda name, then: lambda handler, body: heard[name].append(handler.headers.get('X-Machine-Purpose')) or then  # noqa: E731
        own, included = FakeModel(note_it('own', (401, 'no'))), FakeModel(note_it('included', [says('Saved.')]))
        self.app(own)
        self.addCleanup(included.close)
        runs = runner.Runner(App(self.folder), self.engine)
        with mock.patch.object(runner, 'route', lambda *args: dataclasses.replace(own.route, provider='mine')), \
                mock.patch.object(runner, 'after', lambda *args: included.route):
            runs.handle({'action': 'start', 'job_id': self.job, 'message': 'Do it', 'purpose': 'do_it'})
            self.assertEqual(self.wait(runs)['status'], 'ok')
        self.assertEqual(heard, {'own': [None], 'included': ['do_it']})

    def test_an_engine_that_cannot_start_leaves_the_run_to_openclaw(self):
        self.model()
        runs = runner.Runner(App(self.folder), host.Host([str(self.folder / 'none')]))
        self.assertIsNone(runs.handle({'action': 'start', 'job_id': self.job, 'message': 'Do it'}))
        self.assertFalse(runs.takes({'action': 'status', 'job_id': self.job}))  # and OpenClaw is asked about it


def one_run(folder, engine, job, session):
    """The app that is killed while a long chat is shortened: the runner around one run, whose end it writes down."""
    runs = runner.Runner(SavingApp(folder), host.Host([engine]))
    if not runs.takes({'action': 'status', 'job_id': job}):
        runs.handle({'action': 'start', 'job_id': job, 'session_job_id': session, 'message': 'Make it shorter'})
    while (said := runs.handle({'action': 'status', 'job_id': job}))['status'] == 'pending':
        time.sleep(0.02)
    note(folder, 'end:' + said['status'])


class SavingApp(App):
    """Its save answers as the app's does, so it ends the run."""

    def action(self, name, args):
        said = super().action(name, args)
        return {'status': 'prepared'} if name == 'prepare' else said


class Shortened(Restart):
    """The second run of a chat that is too long: killed while its notes are written ('fold'), and just after they are kept
    ('folded'). The run before ended in a save, and that save is never taken for this run's."""
    test_the_engine_is_killed = test_the_service_is_stopped = test_once_only_and_not_after_a_stop_or_long_ago = None
    test_what_cannot_be_kept_ends_the_run = test_an_engine_that_cannot_start_leaves_the_run_to_openclaw = test_another_model_is_kept_when_the_engine_is_killed = None
    test_included_ai_hears_what_a_run_is_for = test_no_other_provider_hears_it_and_included_ai_does_after_one = None

    def begin(self, point):
        self.fresh(point)
        self.at = None  # set once the first run is over
        (self.folder / 'x.sqlite').unlink(missing_ok=True)
        with self.connect() as db:
            runtime_items.ensure(db)
            db.execute('CREATE TABLE chat_stops(job_id)')
        self.numbers, self.folds, first = iter(range(1, 99)), 0, uuid.uuid4().hex

        def answer(handler, body):
            text, folded = json.dumps(body['input']), any('Your notes of the work so far' in json.dumps(i) for i in body['input'])
            if 'Make it shorter' not in text:  # the first run
                return [calls('prepare' if 'events' in self.actions() else 'events', next(self.numbers))]
            fold = body.get('tool_choice') == 'none'
            if self.at == ('fold' if fold else 'folded' if folded else ''):
                self.at = None
                self.thinking.set()
                time.sleep(0.4)
            if fold:
                self.folds += 1
                return [says('Fourteen chairs for Dana, saved once.')]
            return [calls('prepare', next(self.numbers), body='shorter')] if folded else (400, '{"error":{"code":"context_length_exceeded"}}')
        self.app(FakeModel(*[answer] * 30))
        runs = runner.Runner(SavingApp(self.folder, 0), self.engine)
        runs.handle({'action': 'start', 'job_id': first, 'message': 'Do it'})
        self.assertEqual((self.wait(runs, first)['status'], self.actions()), ('ok', ['events', 'prepare']))
        self.at = point
        return first

    def test_the_engine_is_killed_there(self):
        for point in ('fold', 'folded') * TIMES:
            with self.subTest(point):
                first, engine = self.begin(point), host.Host([self.program])
                runs = runner.Runner(SavingApp(self.folder), engine)
                runs.handle({'action': 'start', 'job_id': self.job, 'session_job_id': first, 'message': 'Make it shorter'})
                self.assertTrue(self.thinking.wait(20))
                time.sleep(0.05)
                engine.proc.kill()
                self.assertEqual(self.wait(runs)['status'], 'ok')
                self.assertEqual(self.actions(), ['events', 'prepare', 'prepare'])  # its own save, once
                self.assertGreater(self.folds, 0)
                engine.close()

    def test_the_app_is_killed_there(self):
        for point in ('fold', 'folded') * TIMES:
            with self.subTest(point):
                first = self.begin(point)
                command = [sys.executable, __file__, 'run', str(self.folder), self.program, self.job, first]
                child = subprocess.Popen(command, stderr=subprocess.DEVNULL)
                self.addCleanup(child.kill)
                self.assertTrue(self.thinking.wait(20))
                time.sleep(0.05)
                child.kill()
                child.wait()
                self.assertEqual(self.actions(), ['events', 'prepare'])
                subprocess.run(command, stderr=subprocess.DEVNULL, timeout=40, check=True)
                self.assertEqual(self.actions(), ['events', 'prepare', 'prepare', 'end:ok'])
                self.assertGreater(self.folds, 0)


class AppKilled(Restart):
    """The real app, killed while the model thinks, in a lookup, and just before and just after its save is there."""
    test_the_engine_is_killed = test_the_service_is_stopped = test_once_only_and_not_after_a_stop_or_long_ago = None
    test_what_cannot_be_kept_ends_the_run = test_an_engine_that_cannot_start_leaves_the_run_to_openclaw = test_another_model_is_kept_when_the_engine_is_killed = None
    test_included_ai_hears_what_a_run_is_for = test_no_other_provider_hears_it_and_included_ai_does_after_one = None

    def begin(self, point):
        self.fresh(point)
        for name in ('events.sqlite', 'events.sqlite-wal', 'events.sqlite-shm'):
            (self.folder / name).unlink(missing_ok=True)
        store = machine_main.Store(self.folder / 'events.sqlite')
        store.commit_page('work', {}, [{'account_id': 'work', 'source_id': 'one', 'kind': 'gmail.message', 'occurred_at': timeutil.now(),
                                        'title': 'Chairs', 'body': 'Dana asks for fourteen chairs', 'metadata': {}, 'deleted': False}])
        self.sid = store.suggest('task:chairs', 'Order the chairs', 'I can draft this.', [1])['id']
        store.decide(self.sid, 'accept', '', 'click', 'dashboard')
        return store

    def brain(self, middle=None):
        """Looks, saves (again when told it wasn't done) and says so."""
        def answer(handler, body):
            outputs = {i['call_id']: i['output'] for i in body['input'] if i['type'] == 'function_call_output'}
            asked = [(json.loads(i['arguments'])['action'], outputs.get(i['call_id'], '')) for i in body['input'] if i['type'] == 'function_call']
            if self.at == f'model {len(outputs)}':
                self.at = None
                self.thinking.set()
                time.sleep(0.4)
            had = [action for action, output in asked if 'Not done' not in output]
            n = len(asked) + 1
            if 'events' not in had:
                return [calls('events', n, event_ids=[1], account_ids=['work'])]
            if middle and middle not in had:
                return [calls(middle, n, text='Dana likes walnut', kind='fact')]
            return [says('Saved.')] if 'prepare' in had else [calls('prepare', n, suggestion_id=self.sid, job_id=self.running(), body='Fourteen walnut chairs, ordered by Friday.', outcome='answered')]
        fake = FakeModel(*[answer] * 40 * TIMES)
        self.app(fake)

    def running(self):
        with contextlib.closing(sqlite3.connect(self.folder / 'events.sqlite')) as db:
            return db.execute('SELECT job_id FROM preparations').fetchone()[0]

    def child(self):
        child = subprocess.Popen([sys.executable, __file__, 'app', str(self.folder), self.program], stderr=subprocess.PIPE, text=True)
        self.addCleanup(child.stderr.close)
        self.addCleanup(child.kill)
        return child

    def killed(self, point):
        """Killed there and started again: the to-do as the owner finds it."""
        store = self.begin(point)
        child = self.child()
        self.reach(point)
        if point == 'model 0':  # killed before its start was kept, nothing was done yet and the to-do begins again by itself: another case
            with contextlib.closing(sqlite3.connect(self.folder / 'events.sqlite')) as db:
                end = time.monotonic() + 10
                while not db.execute('SELECT 1 FROM runtime_items').fetchone() and time.monotonic() < end:
                    time.sleep(0.01)
        child.send_signal(signal.SIGKILL)
        child.communicate()
        self.child().communicate(timeout=40)
        with store.connect() as db:
            return dict(db.execute('SELECT p.status,p.reason,p.retry_at,s.status card,s.body FROM preparations p JOIN suggestions s ON s.id=p.suggestion_id').fetchone())

    def test_the_app_is_killed(self):
        self.brain()
        for point in (*POINTS[:4], 'prepare_done') * TIMES:  # a clean save ends the run: no third answer to wait for
            with self.subTest(point):
                found = self.killed(point)
                self.assertEqual((found['status'], found['card']), ('done', 'prepared'), found)
                self.assertIn('Fourteen walnut chairs', found['body'])
                self.assertEqual(self.actions().count('prepare_done'), 1)

    def test_a_step_nobody_knows_the_end_of(self):
        """Not tried again by itself, and the owner is told what to look at."""
        self.brain('remember_fact')
        for _ in range(TIMES):
            found = self.killed('remember_fact')
            self.assertEqual((found['status'], found['retry_at']), ('blocked', None), found)
            self.assertIn('Check it before you tap Try again', found['reason'])
            self.assertEqual(self.actions(), ['events', 'events_done', 'remember_fact'])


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

    def test_pictures_of_before_are_told_as_not_shown(self):
        with self.connect() as db:
            chat_files.initialize(db)
            add = lambda decision, mime: db.execute("INSERT INTO chat_files VALUES(?,'todo',?,'a',?,1,'')", (uuid.uuid4().hex, decision, mime))  # noqa: E731
            for decision, mime in ((None, 'image/png'), ('card:todo', 'image/png'), ('d1', 'application/pdf')):
                add(decision, mime)
            self.assertNotIn(sessions.PICTURES, sessions.elsewhere(db, 'run_1', 'new', True))  # not sent, the to-do's own, or no picture
            add('d1', 'image/png')
            self.assertIn(sessions.PICTURES, sessions.elsewhere(db, 'run_1', 'new', True))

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
        as_program(*sys.argv[2:4])
    elif sys.argv[1:2] == ['run']:
        one_run(*sys.argv[2:6])
    else:
        unittest.main()
