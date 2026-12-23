"""The sign-in service as a running part of the Machine (docs/credential-broker.md): its unit, the quiet moment it
waits for before it pauses OpenClaw, its health for Settings and ops, and the one-shot turns that take the ChatGPT
sign-in straight from it. Only made-up tokens, a fake OAuth server and a fake OpenClaw (tests/test_credential_broker.py):
nothing here reads a real sign-in, a real keyring or a real OpenClaw, and nothing starts or stops a real unit.

Covered: OpenClaw is never paused while a to-do run, a review or a chat turn runs (any time of day otherwise); a
rotation waits for a quiet moment unless urgent, and its copy waits even then; take-over and hand-back wait for a
quiet moment (or --now); the app's caller; health states; the Settings line, Needs you and the error feed; a turn
through the service, its fallback when the service is down, off, refusing or late, and no access token sent after
its end; the unit and its restart after an update."""
import contextlib
import datetime
import http.client
import io
import json
import os
import shutil
import sqlite3
import subprocess
import sys
import tempfile
import time
import unittest
import unittest.mock
import urllib.error
from pathlib import Path
from types import SimpleNamespace

from test_credential_broker import DAY, Base
import help_chat
import installer
import model_direct
import model_service
import service
import timeutil
from machine.app import status as app_status
from machine.credentials import APP_CALLER, APP_TOKEN, CHATGPT, handover, health, quiet
from machine.credentials import __main__ as cli
from machine.credentials import broker as broker_module
from machine.credentials.broker import Refused, runtime_socket, serve
from machine.credentials.openclaw_side import Busy, Side
from machine.credentials.vault import FileKey

ROOT = Path(__file__).resolve().parent.parent


def openclaw_db(path, heads=(), runs=()):
    """OpenClaw 2026.11's shared database, the two tables quiet.py reads (times in ms)."""
    path.parent.mkdir(parents=True, exist_ok=True)
    with contextlib.closing(sqlite3.connect(path)) as db:
        db.execute('CREATE TABLE IF NOT EXISTS session_state_heads(session_key TEXT PRIMARY KEY, updated_at INTEGER)')
        db.execute('CREATE TABLE IF NOT EXISTS task_runs(task_id TEXT PRIMARY KEY, status TEXT, created_at INTEGER, '
                   'started_at INTEGER, ended_at INTEGER, last_event_at INTEGER)')
        db.executemany('INSERT INTO session_state_heads VALUES (?,?)', heads)
        db.executemany('INSERT INTO task_runs VALUES (?,?,?,?,?,?)', runs)
        db.commit()
    return path


class QuietTest(unittest.TestCase):
    def setUp(self):
        self.tmp = Path(tempfile.mkdtemp(prefix='quiet-test-'))
        self.addCleanup(shutil.rmtree, self.tmp, True)
        self.now = 1_800_000_000.0
        self.ms = int(self.now * 1000)

    def config(self, **extra):
        return {'openclaw_state': str(self.tmp / 'state' / 'openclaw.sqlite'), **extra}

    def test_a_chat_turn_or_a_task_run_holds_the_pause_back(self):
        config = self.config()
        path = Path(config['openclaw_state'])
        openclaw_db(path, heads=[('old', self.ms - 3600_000)])
        self.assertIsNone(quiet.openclaw_busy(config, lambda: self.now))
        openclaw_db(path, heads=[('telegram', self.ms - 20_000)])  # the owner's chat answered 20 s ago
        self.assertEqual(quiet.openclaw_busy(config, lambda: self.now), 'chat_turn')
        self.assertIsNone(quiet.openclaw_busy(config, lambda: self.now + quiet.SESSION_QUIET + 30))

    def test_a_task_run_counts_until_it_ends_or_goes_stale(self):
        config = self.config()
        path = openclaw_db(Path(config['openclaw_state']),
                           runs=[('done', 'succeeded', self.ms - 60_000, self.ms - 60_000, self.ms - 1000, self.ms - 1000)])
        self.assertIsNone(quiet.openclaw_busy(config, lambda: self.now))
        openclaw_db(path, runs=[('job', 'running', self.ms - 600_000, self.ms - 600_000, None, self.ms - 120_000)])
        self.assertEqual(quiet.openclaw_busy(config, lambda: self.now), 'task_run')
        later = self.now + quiet.TASK_STALE + 60  # a run whose process died without ending it no longer holds it back
        self.assertIsNone(quiet.openclaw_busy(config, lambda: later))

    def test_unreadable_database_fails_closed_and_session_files_still_count(self):
        config = self.config()
        Path(config['openclaw_state']).parent.mkdir(parents=True)
        Path(config['openclaw_state']).write_bytes(b'not a database' * 100)
        self.assertEqual(quiet.openclaw_busy(config, lambda: self.now), 'unknown')
        files = {'openclaw_state': ''}  # an OpenClaw that keeps sessions as files
        with unittest.mock.patch.dict(os.environ, {'OPENCLAW_STATE_DIR': str(self.tmp / 'files')}):
            transcript = self.tmp / 'files' / 'agents' / 'main' / 'sessions' / 's.jsonl'
            transcript.parent.mkdir(parents=True)
            transcript.write_text('{}\n')
            self.assertEqual(quiet.openclaw_busy(files, time.time), 'chat_turn')
            self.assertIsNone(quiet.openclaw_busy(files, lambda: time.time() + quiet.SESSION_QUIET + 30))
        with unittest.mock.patch.dict(os.environ, {'OPENCLAW_STATE_DIR': str(self.tmp / 'nowhere')}):
            self.assertEqual(quiet.openclaw_busy(files, time.time), 'unknown')  # no OpenClaw seen: never quiet

    def app_db(self):
        """The app's database with its real timestamps (timeutil.now: ISO with microseconds and +00:00)."""
        path = self.tmp / 'assistant.db'
        with contextlib.closing(sqlite3.connect(path)) as db:
            db.execute('CREATE TABLE review_runs(run_id TEXT, status TEXT, started_at TEXT, updated_at TEXT)')
            for table, key in quiet.APP_TABLES:
                db.execute(f'CREATE TABLE {table}({key} TEXT, status TEXT, updated_at TEXT)')
            db.commit()
        return path

    def stamp(self, hours_ago=0):
        return (timeutil.clock() - datetime.timedelta(hours=hours_ago)).isoformat()

    def test_a_running_review_holds_it_back(self):
        path = self.app_db()
        self.assertRegex(self.stamp(), r'^\d{4}-\d\d-\d\dT\d\d:\d\d:\d\d\.\d{6}\+00:00$')
        with contextlib.closing(sqlite3.connect(path)) as db:
            db.execute("INSERT INTO review_runs VALUES ('a', 'done', ?, ?)", (self.stamp(), self.stamp()))
            db.commit()
        self.assertIsNone(quiet.review_busy({'database': str(path)}))
        with contextlib.closing(sqlite3.connect(path)) as db:
            db.execute("INSERT INTO review_runs VALUES ('b', 'running', ?, ?)", (self.stamp(3), self.stamp(3)))  # stale
            db.commit()
        self.assertIsNone(quiet.review_busy({'database': str(path)}))
        with contextlib.closing(sqlite3.connect(path)) as db:
            db.execute("INSERT INTO review_runs VALUES ('c', 'running', ?, ?)", (self.stamp(1), self.stamp(0.01)))
            db.commit()
        self.assertEqual(quiet.review_busy({'database': str(path)}), 'review_running')
        empty = self.tmp / 'empty.db'
        sqlite3.connect(empty).close()
        self.assertIsNone(quiet.review_busy({'database': str(empty)}))  # no reviews table yet

    def test_the_apps_own_work_from_its_busy_check_failing_closed(self):
        calls = []

        def run(code, out=''):
            def answer(command, **kwargs):
                calls.append(command)
                if code is None:
                    raise subprocess.TimeoutExpired(command, 60)
                return SimpleNamespace(returncode=code, stdout=out)
            return answer
        listed = json.dumps({'busy': 1, 'agent_jobs': [], 'action_jobs': [], 'preparations': [{'id': 'p1'}]})
        self.assertIsNone(quiet.app_busy({}, run(0)))
        self.assertEqual(quiet.app_busy({}, run(3, listed)), 'work_running')  # no database to tell its age: busy
        self.assertEqual(quiet.app_busy({}, run(3, 'not json')), 'work_running')
        self.assertEqual(quiet.app_busy({}, run(1)), 'unknown')
        self.assertEqual(quiet.app_busy({}, run(None)), 'unknown')
        self.assertEqual(quiet.app_busy({'_config_path': '/x/config.json'}, run(0)), None)
        self.assertEqual(calls[-1][1:], [str(ROOT / 'cli.py'), '--config', '/x/config.json', 'busy', '--json'])

    def test_the_apps_own_busy_rows_age_out(self):
        path = self.app_db()
        config = {'database': str(path)}
        listed = json.dumps({'busy': 1, 'agent_jobs': [], 'action_jobs': [], 'preparations': [{'id': 'p1'}]})
        run = lambda *a, **k: SimpleNamespace(returncode=3, stdout=listed)  # noqa: E731
        with contextlib.closing(sqlite3.connect(path)) as db:
            db.execute("INSERT INTO preparations VALUES ('p1', 'running', ?)", (self.stamp(4),))  # left by a dead run
            db.commit()
        self.assertIsNone(quiet.app_busy(config, run))
        other = json.dumps({'busy': 1, 'agent_jobs': [], 'new_kind': [{'id': 'n1'}]})
        self.assertEqual(quiet.app_busy(config, lambda *a, **k: SimpleNamespace(returncode=3, stdout=other)),
                         'work_running')  # a kind of work this doesn't know yet: never aged out
        with contextlib.closing(sqlite3.connect(path)) as db:
            db.execute("UPDATE preparations SET updated_at=?", (self.stamp(0.1),))  # one that moved lately
            db.commit()
        self.assertEqual(quiet.app_busy(config, run), 'work_running')

    def test_an_agent_job_counts_by_its_heartbeat_not_its_rows_age(self):
        """A turn may run up to RUN_MAX (6 h) with its row untouched: its liveness is the heartbeat (agent_jobs.working,
        which `assistant busy` already applies), so an old row with a fresh heartbeat holds the pause back."""
        import agent_jobs
        path = self.app_db()
        job = 'aj_' + '0' * 16
        with contextlib.closing(sqlite3.connect(path)) as db:
            db.execute('CREATE TABLE agent_jobs(id TEXT, place TEXT, status TEXT, updated_at TEXT)')
            db.execute("INSERT INTO agent_jobs VALUES (?, 'local', 'running', ?)", (job, self.stamp(5)))
            db.commit()
            heartbeat = self.tmp / 'agent-jobs' / job / agent_jobs.HEARTBEAT_FILE
            heartbeat.parent.mkdir(parents=True)
            heartbeat.write_text('')
            rows = [{'id': job, 'suggestion_id': 's1', 'status': 'running'}]
            self.assertEqual(agent_jobs.working(db, rows), rows)  # the worker is alive: listed
            stale = time.time() - agent_jobs.STALE - 60
            os.utime(heartbeat, (stale, stale))
            self.assertEqual(agent_jobs.working(db, rows), [])  # its worker is gone: never listed
        listed = json.dumps({'busy': 1, 'agent_jobs': rows, 'action_jobs': [], 'preparations': []})
        self.assertEqual(quiet.app_busy({'database': str(path)}, lambda *a, **k: SimpleNamespace(returncode=3, stdout=listed)),
                         'work_running')  # listed, so alive: never aged out by its row

    def test_the_slow_check_first_openclaw_right_before_the_stop(self):
        order = []
        with unittest.mock.patch.object(quiet, 'app_busy', lambda *a: order.append('app')), \
                unittest.mock.patch.object(quiet, 'review_busy', lambda *a: order.append('review')), \
                unittest.mock.patch.object(quiet, 'openclaw_busy', lambda *a: order.append('openclaw')):
            quiet.busy({})
        self.assertEqual(order, ['app', 'review', 'openclaw'])

    def test_busy_is_a_quiet_moment_at_any_hour(self):
        config = self.config()
        openclaw_db(Path(config['openclaw_state']))
        for hour in (3, 11, 15, 22):  # no window: the hour never matters, only work running
            self.assertTrue(cli.in_window({}, datetime.datetime(2026, 11, 30, hour, 0)))
        self.assertIsNone(quiet.busy(config, lambda *a, **k: SimpleNamespace(returncode=0, stdout=''), lambda: self.now))
        self.assertEqual(quiet.busy(config, lambda *a, **k: SimpleNamespace(returncode=3, stdout=''), lambda: self.now),
                         'work_running')


class QuietMomentTest(Base):
    """The service with OpenClaw at work: never paused then; the pause comes at the next quiet moment."""

    def setUp(self):
        super().setUp()
        self.why = [None]
        self.openclaw.side.quiet = lambda: self.why[0]

    def stops(self):
        return sum(1 for command in self.openclaw.commands if command[0] == 'pause')

    def test_pause_refused_while_work_runs(self):
        for why in ('chat_turn', 'task_run', 'work_running', 'review_running', 'unknown'):
            self.why[0] = why
            with self.assertRaises(Busy):
                self.openclaw.side.pause()
        self.assertEqual(self.stops(), 0)
        self.assertTrue(self.openclaw.running)
        self.openclaw.side.quiet = lambda: 1 / 0  # a check that breaks counts as busy
        with self.assertRaises(Busy):
            self.openclaw.side.pause()
        self.openclaw.side.force = True  # --now
        self.openclaw.side.pause()
        self.assertEqual(self.stops(), 1)
        self.openclaw.side.resume()

    def test_take_over_waits_for_a_quiet_moment_with_nothing_changed(self):
        self.why[0] = 'task_run'
        with self.assertRaises(handover.HandoverError) as raised:
            handover.take_over(self.broker, self.openclaw.side, self.prove, now=lambda: self.clock[0])
        self.assertTrue(raised.exception.busy)
        self.assertEqual([c[0] for c in self.openclaw.commands if c[0] in ('pause', 'resume')], [])  # no stop, no start
        self.assertTrue(self.openclaw.running)
        self.assertEqual([e['kind'] for e in self.doc().get('events', []) if e['kind'].startswith('handover')], [])
        self.assertEqual(handover.owner(self.broker), 'openclaw')
        self.assertFalse((self.broker.vault.base / handover.PAUSED_MARK).exists())
        self.assert_signed_in()
        self.why[0] = None
        self.take_over()
        self.assertEqual(self.stops(), 1)

    def main(self, *argv):
        config = {**self.openclaw.config, 'credential_broker': True, 'credential_broker_dir': str(self.tmp / 'vault')}
        out = io.StringIO()
        with contextlib.redirect_stdout(out), contextlib.redirect_stderr(io.StringIO()):
            code = cli.main(list(argv), config=config, side=self.openclaw.side, key_source=FileKey(self.key_path),
                            prove=self.prove)
        return code, out.getvalue()

    def test_commands_wait_then_give_up_or_go_now(self):
        self.why[0] = 'chat_turn'
        self.assertEqual(self.main('take-over', '--wait', '0'), (1, ''))
        self.assertEqual(self.stops(), 0)
        self.assertEqual(self.main('take-over', '--now'), (0, 'take-over: done\n'))
        self.assertEqual(self.stops(), 1)
        self.openclaw.side.force = False
        self.assertEqual(self.main('hand-back', '--wait', '0'), (1, ''))
        self.assertEqual(self.stops(), 1)
        self.why[0] = None
        self.assertEqual(self.main('hand-back'), (0, 'hand-back: done\n'))
        self.assert_signed_in()

    def test_when_quiet_tries_again_until_the_deadline(self):
        clock, slept, tries = [0.0], [], []

        def sleep(seconds):
            slept.append(seconds)
            clock[0] += seconds

        def move():
            tries.append(1)
            if len(tries) < 3:
                error = handover.HandoverError('busy')
                error.busy = True
                raise error
            return 'done'
        self.assertEqual(cli.when_quiet(move, 60, self.lines.append, sleep, lambda: clock[0]), 'done')
        self.assertEqual(slept, [cli.MOVE_POLL] * 2)
        always = handover.HandoverError('busy')
        always.busy = True
        busy_move, note, said = unittest.mock.Mock(side_effect=always), unittest.mock.Mock(), []
        with self.assertRaises(handover.HandoverError):  # still busy at the deadline: gives up, nothing changed
            cli.when_quiet(busy_move, 50, said.append, sleep, lambda: clock[0], note=note)
        self.assertEqual(busy_move.call_count, 4)
        self.assertEqual((len(said), note.call_count), (1, 1))  # one line and one event per wait, not per try
        failed = handover.HandoverError('failed')  # a real failure is never tried again
        with self.assertRaises(handover.HandoverError):
            cli.when_quiet(unittest.mock.Mock(side_effect=failed), 600, self.lines.append, sleep, lambda: clock[0])

    def test_renewal_at_any_hour_but_never_during_a_run(self):
        self.take_over()
        side = self.openclaw.side
        gated = self.make(gate=lambda name, record: cli.rotation_gate({}, side))
        self.clock[0] += 6 * DAY  # due: early, so there are days of quiet moments left
        self.why[0] = 'task_run'
        self.assertEqual(gated.refresh(CHATGPT), 'waiting')
        self.assertEqual(self.stops(), 1)  # only the take-over
        self.why[0] = None
        self.assertEqual(gated.refresh(CHATGPT), 'rotated')  # a quiet moment, whatever the hour
        self.assertEqual(self.stops(), 2)
        self.assert_signed_in()

    def test_urgent_renewal_goes_but_its_copy_waits_for_a_quiet_moment(self):
        self.take_over()
        side = self.openclaw.side
        gated = self.make(gate=lambda name, record: cli.rotation_gate({}, side))
        self.clock[0] += 9.5 * DAY  # less than a day left: renewed even while work runs
        self.why[0] = 'chat_turn'
        self.assertEqual(gated.refresh(CHATGPT), 'rotated')
        self.assertEqual(self.stops(), 1)  # OpenClaw was not paused for the copy
        record = self.record(gated)
        self.assertTrue(record['openclaw_behind'])
        self.assertTrue(record['waiting_since'])
        self.assertFalse(gated.hand_on(CHATGPT))  # still busy: one event for the whole wait
        events = [e['kind'] for e in self.doc()['events']]
        self.assertEqual(events.count('hand_on_waiting'), 1)
        self.assertNotIn('hand_on_failed', events)
        self.assertTrue(any('waits' in line for line in self.lines))
        self.why[0] = None
        self.assertTrue(gated.hand_on(CHATGPT))
        self.assertEqual(self.stops(), 2)
        self.assertIsNone(self.record(gated)['openclaw_behind'])
        self.assertNotIn('waiting_since', self.record(gated))
        self.assert_signed_in()

    def test_a_copy_about_to_end_waits_a_little_then_goes_and_ops_hears(self):
        self.take_over()
        side = self.openclaw.side
        gated = self.make(gate=lambda name, record: cli.rotation_gate({}, side))
        self.clock[0] += 9.5 * DAY
        self.why[0] = 'unknown'  # a check that can't tell, for as long as it lasts
        self.assertEqual(gated.refresh(CHATGPT), 'rotated')
        self.assertEqual(gated._tick_one(CHATGPT), 300)  # hours left on OpenClaw's copy: still waiting
        self.assertEqual(self.stops(), 1)
        fake, slept = [0.0], []
        side.clock, side.sleep = (lambda: fake[0]), (lambda s: (slept.append(s), fake.__setitem__(0, fake[0] + s)))
        # its copy now within COPY_FORCE of its end (the fake server keeps real time, so the line moves, not the clock)
        with unittest.mock.patch.object(broker_module, 'COPY_FORCE', 20 * DAY):
            gated._tick_one(CHATGPT)
        self.assertEqual(sum(slept), handover.COPY_FORCE_WAIT)  # the run under way got its bounded wait
        self.assertEqual(self.stops(), 2)
        self.assertIsNone(self.record(gated)['openclaw_behind'])
        self.assertIn('openclaw_paused_busy', [a['kind'] for a in gated.alerts])
        self.assertIn('openclaw_paused_busy', health.KINDS)
        self.assert_signed_in()

    def test_a_gateway_stopped_by_someone_else_during_the_wait_is_never_started(self):
        self.take_over()
        side = self.openclaw.side
        gated = self.make(gate=lambda name, record: cli.rotation_gate({}, side))
        self.clock[0] += 9.5 * DAY
        self.why[0] = 'task_run'
        gated.refresh(CHATGPT)
        self.openclaw.commands.clear()
        fake = [0.0]
        side.clock = lambda: fake[0]

        def sleep(seconds):  # an update stops it while the copy waits for the run
            fake[0] += seconds
            self.openclaw.running = False
        side.sleep = sleep
        with unittest.mock.patch.object(broker_module, 'COPY_FORCE', 20 * DAY):
            gated._tick_one(CHATGPT)
        self.assertEqual([c[0] for c in self.openclaw.commands if c[0] in ('pause', 'resume')], [])  # no stop, no start
        self.assertFalse(self.openclaw.running)  # the update's own stop stands
        self.assertEqual(self.openclaw.chatgpt()['refresh'], self.record(gated)['refresh_token'])  # written meanwhile
        self.assertIsNone(self.record(gated)['openclaw_behind'])
        self.assertFalse((self.tmp / 'vault' / handover.PAUSED_MARK).exists())
        handover.recover_if_abandoned(gated, side)
        self.assertFalse(self.openclaw.running)
        self.assertNotIn('openclaw_paused_busy', [a['kind'] for a in gated.alerts])
        self.openclaw.running = True
        self.assert_signed_in()

    def test_a_copy_about_to_end_goes_as_soon_as_the_run_ends(self):
        self.take_over()
        gated = self.make(gate=lambda name, record: cli.rotation_gate({}, self.openclaw.side))
        self.clock[0] += 9.5 * DAY
        self.why[0] = 'task_run'
        gated.refresh(CHATGPT)
        looks = iter(['task_run', 'task_run', None])
        self.openclaw.side.quiet = lambda: next(looks)
        self.openclaw.side.sleep = lambda s: None
        with unittest.mock.patch.object(broker_module, 'COPY_FORCE', 20 * DAY):
            gated._tick_one(CHATGPT)
        self.assertEqual(self.stops(), 2)
        self.assertNotIn('openclaw_paused_busy', [a['kind'] for a in gated.alerts])  # it ended in time: no forcing
        self.assert_signed_in()

    def test_a_gateway_someone_else_stopped_is_left_alone(self):
        self.take_over()
        self.clock[0] += 6 * DAY
        self.openclaw.running = False  # stopped by the owner, an update, systemd
        self.openclaw.commands.clear()
        self.assertEqual(self.broker.refresh(CHATGPT), 'rotated')
        self.assertEqual([c[0] for c in self.openclaw.commands if c[0] in ('pause', 'resume')], [])
        self.assertFalse(self.openclaw.running)  # still stopped: never started by the service
        self.assertEqual(self.openclaw.chatgpt()['refresh'], self.record()['refresh_token'])  # its copy is current
        self.assertFalse((self.tmp / 'vault' / handover.PAUSED_MARK).exists())
        handover.recover(self.broker, self.openclaw.side)  # nor by a later rollback
        self.assertFalse(self.openclaw.running)
        self.openclaw.running = True
        self.assert_signed_in()

    def test_a_gateway_in_between_is_not_touched(self):
        answer = unittest.mock.Mock(stdout='activating\n', returncode=3)
        side = Side(self.openclaw.config, run=lambda command, **k: answer if command == ['is-active'] else 1 / 0)
        with self.assertRaises(handover.Untouched):
            side.pause()

    def test_a_start_that_fails_keeps_the_mark_is_tried_again_and_ops_hears_once(self):
        self.take_over()
        self.clock[0] += 6 * DAY
        real = self.openclaw.run

        def run(command, **kwargs):
            if command[0] == 'resume':
                self.openclaw.commands.append(list(command))
                return unittest.mock.Mock(stdout='', returncode=1)
            return real(command, **kwargs)
        self.openclaw.side.run = run
        self.openclaw.commands.clear()
        with unittest.mock.patch.object(handover, 'RESUME_GAP', 0):
            self.broker.refresh(CHATGPT)
            self.assertEqual([c[0] for c in self.openclaw.commands].count('resume'), handover.RESUME_TRIES)
            self.assertTrue((self.tmp / 'vault' / handover.PAUSED_MARK).exists())
            handover.recover_if_abandoned(self.broker, self.openclaw.side)  # the next tick tries again
        self.assertEqual([a['kind'] for a in self.broker.alerts].count('openclaw_not_started'), 1)
        self.openclaw.side.run = real
        handover.recover_if_abandoned(self.broker, self.openclaw.side)
        self.assertTrue(self.openclaw.running)
        self.assertFalse((self.tmp / 'vault' / handover.PAUSED_MARK).exists())
        self.assert_signed_in()

    def test_the_apps_caller_is_made_once_and_again_when_lost(self):
        base = self.tmp / 'vault'
        path = cli.ensure_app_caller(self.broker, base)
        self.assertEqual(path, base / APP_TOKEN)
        self.assertEqual(os.stat(path).st_mode & 0o777, 0o600)
        first = path.read_text()
        cli.ensure_app_caller(self.broker, base)
        self.assertEqual(path.read_text(), first)
        self.assertEqual(self.broker.caller_for(first)[1]['scopes'], [CHATGPT])
        self.broker.remove_caller(APP_CALLER)
        cli.ensure_app_caller(self.broker, base)
        self.assertNotEqual(path.read_text(), first)


class HealthTest(Base):
    def config(self):
        return {'credential_broker': True, 'credential_broker_dir': str(self.tmp / 'vault')}

    def test_states_never_a_value(self):
        self.assertIsNone(health.report({}))
        config = self.config()
        self.assertEqual(health.report(config, alive=lambda: False)['state'], 'down')
        self.broker.write_status()
        self.assertEqual(health.report(config, alive=lambda: True)['state'], 'ready')
        self.take_over()
        self.broker.write_status()
        view = health.report(config, alive=lambda: True)
        self.assertEqual((view['state'], view['owner'], view['signed_in']), ('kept', 'broker', True))
        # The cloud's agent sends this dict as is and the cloud stores it as is (its ops alerts read it): a new key needs
        # a review that it carries no secret before it goes in this set.
        self.assertEqual(set(view), {'state', 'owner', 'signed_in', 'failures', 'expires_at', 'behind', 'alerts'})
        secrets =[v for v in json.dumps(self.doc()).split('"') if v.startswith(('rt_fake_', 'eyJ'))]
        self.assertTrue(secrets)
        self.assertFalse([s for s in secrets if s in json.dumps(view)])
        with self.broker.memory:
            self.broker.doc['credentials'][CHATGPT]['failures'] = health.FAILING
        self.broker.write_status()
        self.assertEqual(health.report(config, alive=lambda: True)['state'], 'failing')
        with self.broker.memory:
            self.broker.doc['credentials'][CHATGPT]['state'] = 'revoked'
        self.broker.alerts.append({'kind': 'signed_out', 'at': int(time.time())})
        self.broker.alerts.append({'kind': 'signed_out_old', 'at': int(time.time())})
        self.broker.write_status()
        view = health.report(config, alive=lambda: True)
        self.assertEqual((view['state'], view['alerts']), ('signed_out', ['signed_out']))


class StatusTest(unittest.TestCase):
    def setUp(self):
        app_status._service.update(at=0.0, view=None, recorded={})
        self.addCleanup(app_status._service.update, at=0.0, view=None, recorded={})

    def test_down_reaches_the_error_feed_through_the_dashboards_status(self):
        """status_fresh reads Needs you (no store) before its own read: that read never hides the change."""
        app = object.__new__(app_status.StatusApp)
        app.config, app.store = {'accounts': []}, unittest.mock.Mock()
        for name in ('chatgpt_own_view', 'chat_model_view', 'model_pause', 'review_pause', 'reset_nudge', 'check_view', 'mail_check_view',
                     'review_live', 'started_at', 'heartbeat_health', 'presses_shown'):
            setattr(app, name, unittest.mock.Mock(return_value=None))
        views = {'state': 'down'}
        with unittest.mock.patch.object(app_status.credentials_health, 'report', lambda config: dict(views)), \
                unittest.mock.patch.object(app_status, 'main_model', lambda: None), \
                unittest.mock.patch.object(app_status, 'browser_link', lambda config: None):
            result = app.status_fresh({'review_health': {}})
            app.status_fresh({'review_health': {}})  # the same state again: counted once
            views['state'] = 'kept'
            app_status._service.update(at=0.0)
            app.status_fresh({'review_health': {}})
            views['state'] = 'failing'
            app_status._service.update(at=0.0)
            app.status_fresh({'review_health': {}})
        self.assertEqual(result['sign_in_service'], {'state': 'down'})
        self.assertEqual([c.args[2] for c in app.store.record_error.call_args_list],
                         ['sign-in service down', 'sign-in service failing'])

    def test_settings_line_needs_you_and_the_error_feed(self):
        store = unittest.mock.Mock()
        clock = [1000.0]
        views = iter([{'state': 'down'}, {'state': 'down'}, {'state': 'kept'}, {'state': 'failing'}])
        with unittest.mock.patch.object(app_status.credentials_health, 'report', lambda config: next(views)):
            self.assertEqual(app_status.sign_in_service({}, store, lambda: clock[0])['state'], 'down')
            self.assertEqual(app_status.sign_in_service({}, store, lambda: clock[0] + 5)['state'], 'down')  # cached
            for step in (1, 2, 3):
                app_status.sign_in_service({}, store, lambda: clock[0] + step * app_status.SERVICE_EVERY)
        self.assertEqual([c.args[2] for c in store.record_error.call_args_list],
                         ['sign-in service down', 'sign-in service failing'])  # once per change, a code only
        with unittest.mock.patch.object(app_status.credentials_health, 'report', lambda config: None):
            app_status._service.update(at=0.0)
            self.assertIsNone(app_status.chatgpt_signin_item({}, ''))
        with unittest.mock.patch.object(app_status.credentials_health, 'report', lambda config: {'state': 'signed_out'}):
            app_status._service.update(at=0.0)
            item = app_status.chatgpt_signin_item({}, 'https://example.invalid/manage')
        self.assertEqual((item['id'], item['url'], item['stay']), ('chatgpt-signed-out', 'https://example.invalid/manage?step=model#model', True))

    def test_a_broken_report_never_breaks_the_dashboard(self):
        with unittest.mock.patch.object(app_status.credentials_health, 'report', unittest.mock.Mock(side_effect=OSError)):
            self.assertIsNone(app_status.sign_in_service({}, None))

    def test_settings_shows_the_line_from_status(self):
        source = (ROOT / 'dashboard' / 'settings-notify.js').read_text()
        self.assertIn("state.sign_in_service?.state", source)
        strings = json.loads((ROOT / 'i18n' / 'en.json').read_text())
        for text in ('Kept signed in by The Machine', 'Sign-in service not running', 'Renewing the sign-in keeps failing',
                     'ChatGPT is signed out, so nothing new gets checked or prepared.'):
            self.assertIn(text, strings)
            self.assertLessEqual(len(text), 70)  # short copy


def sse(*events):
    return io.BytesIO(b''.join(b'data: ' + json.dumps(e).encode() + b'\n\n' for e in events))


class DirectTest(Base):
    """One-shot turns on the ChatGPT sign-in straight from the service, and OpenClaw's path whenever it can't be sure."""

    def setUp(self):
        super().setUp()
        openclaw_json = self.tmp / 'openclaw.json'  # OpenClaw's main model on the ChatGPT sign-in
        openclaw_json.write_text(json.dumps({'agents': {'defaults': {'model': {'primary': 'openai/gpt-fake'}}}}))
        self.openclaw_json = openclaw_json
        self.config = {'credential_broker': True, 'credential_broker_dir': str(self.tmp / 'vault'),
                       'openclaw_config': str(openclaw_json)}
        self.sent = []
        self.addCleanup(self.close_clients)

    def close_clients(self):
        for client in model_direct._clients.values():
            client.close()
        model_direct._clients.clear()

    def serving(self):
        self.take_over()
        cli.ensure_app_caller(self.broker, self.tmp / 'vault')
        self.assertLess(len(os.fsencode(runtime_socket())), 104, 'the socket path fits macOS (104 bytes)')
        server, _ = serve(self.broker, runtime_socket())
        self.addCleanup(lambda: (self.broker.stop.set(), self.broker.wake.set(), server.shutdown(), server.server_close()))

    def opener(self, *events, error=None):
        def open_(request, timeout):
            token = request.get_header('Authorization').removeprefix('Bearer ')
            self.sent.append({'live': token in self.oauth.valid_access, 'account': request.get_header('Chatgpt-account-id'),
                              'body': json.loads(request.data), 'headers': dict(request.header_items())})
            if error:
                raise error
            return events[0] if len(events) == 1 and not isinstance(events[0], dict) else sse(*events)
        return open_

    def test_the_same_call_openclaw_makes(self):
        """What OpenClaw 2026.11.10 sends for `openclaw infer model run --gateway` on the ChatGPT route
        (openai-chatgpt-responses over SSE), built from its source: the body and headers here must be that call."""
        with unittest.mock.patch.object(model_direct.uuid, 'uuid4', lambda: 'session-fake'), \
                unittest.mock.patch.object(model_direct.platform, 'release', lambda: '7.0-fake'), \
                unittest.mock.patch.object(model_direct.platform, 'machine', lambda: 'x86_64'), \
                unittest.mock.patch.object(model_direct.sys, 'platform', 'linux'):
            body, headers = model_direct.request(self.config, 'Say hi', None, None)
        self.assertEqual(body, {
            'model': 'gpt-fake', 'store': False, 'stream': True,
            'instructions': 'You are a personal assistant running inside OpenClaw.\nCurrent model identity: openai/gpt-fake. '
                            'If asked what model you are, answer with this value for the current run.',
            'input': [{'type': 'message', 'role': 'user', 'content': [{'type': 'input_text', 'text': 'Say hi'}]}],
            'text': {'verbosity': 'low'}, 'include': ['reasoning.encrypted_content'],
            'reasoning': {'effort': 'medium', 'summary': 'auto'},  # no level anywhere: OpenClaw's medium
            'prompt_cache_key': 'session-fake'})
        self.assertEqual(headers, {
            'content-type': 'application/json', 'accept': 'text/event-stream', 'originator': 'openclaw',
            'User-Agent': 'openclaw (linux 7.0-fake; x64)', 'OpenAI-Beta': 'responses=experimental',
            'session_id': 'session-fake', 'x-client-request-id': 'session-fake'})
        efforts = {'off': {'effort': 'none'}, 'minimal': {'effort': 'low', 'summary': 'auto'},
                   'low': {'effort': 'low', 'summary': 'auto'}, 'medium': {'effort': 'medium', 'summary': 'auto'},
                   'high': {'effort': 'high', 'summary': 'auto'}, 'xhigh': {'effort': 'xhigh', 'summary': 'auto'},
                   'adaptive': {'effort': 'medium', 'summary': 'auto'}, 'ultrathink': {'effort': 'high', 'summary': 'auto'}}
        for chosen, reasoning in efforts.items():
            self.assertEqual(model_direct.request(self.config, 'x', None, chosen)[0]['reasoning'], reasoning, chosen)
        self.assertNotIn('reasoning', model_direct.request(self.config, 'x', 'openai/gpt-fake-codex', 'off')[0])
        for level in ('max', 'ultra'):  # their effort depends on the model: OpenClaw's to decide
            with self.assertRaisesRegex(model_direct.Down, 'level'):
                model_direct.request(self.config, 'x', None, level)

    def test_the_installed_openclaw_still_sends_these_fields(self):
        """Drift guard: with OpenClaw installed (read only), its ChatGPT transport and system prompt still hold every
        field and text this call copies. Skipped where OpenClaw is not installed."""
        package = installer.openclaw_package_dir(shutil.which('openclaw'))
        found = sorted((package / 'node_modules' / '@openclaw' / 'ai' / 'dist').glob('openai-chatgpt-responses-*.mjs')) \
            if package else []
        if not found:
            if os.environ.get('GITHUB_ACTIONS') or os.environ.get('CI'):  # CI installs OpenClaw: never a silent skip there
                self.fail('CI installs OpenClaw: this drift guard must run there')
            self.skipTest('OpenClaw is not installed here')
        transport = '\n'.join(path.read_text(errors='replace') for path in found)
        # The system prompt's chunks: 2026.12 moved the model identity line from system-prompt-*.mjs to prompt-surface-*.mjs
        prompts = '\n'.join(path.read_text(errors='replace') for pattern in ('system-prompt-*.mjs', 'prompt-surface-*.mjs')
                             for path in (package / 'dist').glob(pattern))
        body, headers = model_direct.request(self.config, 'x')
        for field in ('store: false', 'stream: true', 'verbosity: options?.textVerbosity || "low"',
                      'include: ["reasoning.encrypted_content"]', 'prompt_cache_key', 'transport || "auto"',
                      '"OpenAI-Beta", "responses=experimental"', '"accept", "text/event-stream"', '"session_id", sessionId',
                      '"x-client-request-id", sessionId', 'originator',
                      'options?.promptCacheKey ?? options?.sessionId'):  # a cache key apart from the session (cache_key)
            self.assertIn(field, transport, field)
        self.assertEqual(set(body), {'model', 'store', 'stream', 'instructions', 'input', 'text', 'include', 'reasoning',
                                     'prompt_cache_key'})
        self.assertTrue({'OpenAI-Beta', 'accept', 'session_id', 'x-client-request-id', 'originator'} <= set(headers))
        first, _, rest = model_direct.INSTRUCTIONS.partition('\n')
        self.assertIn(first, prompts)
        self.assertIn('Current model identity:', prompts)
        self.assertIn(rest.removeprefix('Current model identity: {ref}'), prompts)

    def test_openclaws_thinking_default_and_the_routes_it_leaves_to_openclaw(self):
        def settings(**defaults):
            self.openclaw_json.write_text(json.dumps({'agents': {'defaults': {'model': {'primary': 'openai/gpt-fake'},
                                                                              **defaults}}}))
        settings(thinkingDefault='high')
        self.assertEqual(model_direct.request(self.config, 'x')[0]['reasoning']['effort'], 'high')
        self.assertEqual(model_direct.request(self.config, 'x', None, 'low')[0]['reasoning']['effort'], 'low')  # the turn's own first
        settings(thinkingDefault='high', models={'openai/gpt-fake': {'params': {'thinking': 'off'}}})
        self.assertEqual(model_direct.request(self.config, 'x')[0]['reasoning'], {'effort': 'none'})  # the model's own next
        self.openclaw_json.write_text(json.dumps({'agents': {'defaults': {'thinkingDefault': 'low'},
                                                            'list': [{'id': 'main', 'default': True, 'thinkingDefault': 'xhigh'}]}}))
        self.assertEqual(model_direct.request(self.config, 'x', 'openai/gpt-fake')[0]['reasoning']['effort'], 'xhigh')
        with self.assertRaisesRegex(model_direct.Down, 'legacy_provider'):
            model_direct.request(self.config, 'x', 'openai-codex/gpt-fake')
        settings(models={'openai/gpt-fake': {'authRequirement': 'api-key'}})
        with self.assertRaisesRegex(model_direct.Down, 'api_key_route'):  # an OpenAI API key: never the ChatGPT route
            model_direct.request(self.config, 'x')
        self.openclaw_json.write_text(json.dumps({'models': {'providers': {'openai': {'api': 'openai-responses'}}}}))
        with self.assertRaisesRegex(model_direct.Down, 'api_key_route'):
            model_direct.request(self.config, 'x', 'openai/gpt-fake')
        self.openclaw_json.write_text(json.dumps({'models': {'providers': {'openai': {'baseUrl': 'https://api.openai.com/v1'}}}}))
        with self.assertRaisesRegex(model_direct.Down, 'api_key_route'):
            model_direct.request(self.config, 'x', 'openai/gpt-fake')
        self.assertEqual(self.sent, [])

    def test_part_of_an_answer_is_never_an_answer(self):
        self.serving()
        cut = ({'type': 'response.output_text.delta', 'delta': 'Half an'},)  # the stream closed before completed
        with self.assertRaises(help_chat.Unavailable):
            model_direct.run(self.config, 'x', timeout=5, opener=self.opener(*cut))
        with self.assertRaises(help_chat.Unavailable):
            model_direct.run(self.config, 'x', timeout=5, opener=self.opener(*cut, {'type': 'response.incomplete'}))
        with self.assertRaises(model_direct.Down):  # nothing of it came: OpenClaw's path takes it
            model_direct.run(self.config, 'x', timeout=5, opener=self.opener({'type': 'response.incomplete'}))

        class Broken(io.BytesIO):
            def __iter__(self):
                yield b'data: ' + json.dumps({'type': 'response.output_text.delta', 'delta': 'Half'}).encode() + b'\n'
                raise http.client.IncompleteRead(b'', 10)
        with self.assertRaises(help_chat.Unavailable):  # a raw IncompleteRead never gets past
            model_direct.run(self.config, 'x', timeout=5, opener=self.opener(Broken()))
        done = model_direct.run(self.config, 'x', timeout=5, opener=self.opener(
            {'type': 'response.output_text.delta', 'delta': 'Whole'}, {'type': 'response.done', 'response': {}}))
        self.assertEqual(done, 'Whole')  # response.done ends a turn as OpenClaw takes it

    def test_a_caller_that_asks_gets_what_the_turn_used(self):
        self.serving()
        used = []
        completed = {'type': 'response.completed', 'response': {'usage': {
            'input_tokens': 9500, 'input_tokens_details': {'cached_tokens': 8000}, 'output_tokens': 120}}}
        self.assertEqual(model_direct.run(self.config, 'x', 'openai/gpt-fake', timeout=5, usage=used, opener=self.opener(
            {'type': 'response.output_text.delta', 'delta': 'Whole'}, completed)), 'Whole')
        # as OpenClaw counts it for a review's session: input without the cached part
        self.assertEqual(used, [{'provider': 'openai', 'model': 'gpt-fake', 'input': 1500, 'cached': 8000, 'output': 120}])
        model_direct.run(self.config, 'x', 'openai/gpt-fake', timeout=5, usage=used, opener=self.opener(
            {'type': 'response.output_text.delta', 'delta': 'Whole'}, {'type': 'response.completed', 'response': {}}))
        self.assertEqual(len(used), 1)  # said nothing: nothing added
        with self.assertRaises(help_chat.Unavailable):  # part of an answer: no answer, nothing counted
            model_direct.run(self.config, 'x', 'openai/gpt-fake', timeout=5, usage=used, opener=self.opener(
                {'type': 'response.output_text.delta', 'delta': 'Half'}))
        self.assertEqual(len(used), 1)

    def test_one_cache_key_per_purpose_on_this_machine_and_a_new_session_every_turn(self):
        """A review's chunks and follow-ups (and each pass's next call) share their prompt_cache_key, so their common
        prefix is cached; each turn is still a session of its own (session_id, x-client-request-id), as OpenClaw's
        isolated cron jobs send it. Another purpose or another Machine never shares the key, and it holds nothing of
        the owner: no token, no name, no address, only a hash."""
        self.serving()
        done = {'type': 'response.completed', 'response': {'output': [{'content': [{'type': 'output_text', 'text': 'ok'}]}]}}
        config = {**self.config, 'owner_name': 'Robin Example', 'accounts': [{'id': 'work', 'email': 'robin@example.org'}]}
        for purpose in ('batch_review', 'batch_review', 'batch_review', 'first_pass', 'person_summary', 'handled_step', None):
            model_direct.run(config, 'Chunk', 'openai/gpt-fake', timeout=5, opener=self.opener(done), purpose=purpose)
        keys = [s['body']['prompt_cache_key'] for s in self.sent]
        sessions = [s['headers']['Session_id'] for s in self.sent]
        self.assertEqual(len(set(keys[:3])), 1)  # one claim's calls: one key
        self.assertEqual(len(set(keys[2:])), 5)  # each purpose its own; no purpose: the one-shot key
        self.assertEqual(len(set(sessions)), len(sessions))  # never a session used again
        self.assertEqual(len(set(s['headers']['X-client-request-id'] for s in self.sent)), len(self.sent))
        token = (self.tmp / 'vault' / APP_TOKEN).read_text().strip()
        for key in keys:
            self.assertRegex(key, r'^the-machine-[0-9a-f]{32}$')
            self.assertLessEqual(len(key), 64)  # OpenAI's limit (OpenClaw's OPENAI_PROMPT_CACHE_KEY_MAX_LENGTH)
            for private in (token, 'Robin', 'robin@example.org', 'example', 'work'):
                self.assertNotIn(private, key)
        self.assertNotIn(keys[0], sessions)
        # another Machine (another caller token), same purpose and model: another key
        self.assertNotEqual(model_direct.cache_key('other-machines-token', 'batch_review', 'openai/gpt-fake'), keys[0])
        self.assertEqual(model_direct.cache_key(token, 'batch_review', 'openai/gpt-fake'), keys[0])
        self.assertNotEqual(model_direct.cache_key(token, 'batch_review', 'openai/gpt-other'), keys[0])
        # through model_service as batch_review calls it: the purpose reaches the turn
        with unittest.mock.patch.object(model_direct, 'run', return_value='ok') as direct:
            model_service.run(self.config, 'x', 'openai/gpt-fake', timeout=30, purpose='batch_review')
        self.assertEqual(direct.call_args.kwargs['purpose'], 'batch_review')

    def test_failed_or_error_before_any_answer_goes_openclaws_way(self):
        self.serving()
        for kind in ('response.failed', 'error'):
            with self.assertRaisesRegex(model_direct.Down, 'refused_'):
                model_direct.run(self.config, 'x', timeout=5, opener=self.opener({'type': kind}))
            with self.assertRaises(help_chat.Unavailable):  # after part of an answer: never again
                model_direct.run(self.config, 'x', timeout=5, opener=self.opener(
                    {'type': 'response.output_text.delta', 'delta': 'Hi'}, {'type': kind}))
        fallback = unittest.mock.Mock(return_value='from OpenClaw')
        with unittest.mock.patch.object(help_chat, 'openclaw_model_run', fallback), \
                unittest.mock.patch.object(model_service, 'takes', lambda *a: False), \
                unittest.mock.patch.object(model_direct, 'run', side_effect=model_direct.Down('refused_response.failed')):
            self.assertEqual(model_service.run(self.config, 'x', timeout=30), 'from OpenClaw')

    def test_a_turn_goes_straight_through_the_service(self):
        self.serving()
        answer = model_direct.run(self.config, 'Say hi', None, 'low', timeout=10, opener=self.opener(
            {'type': 'response.output_text.delta', 'delta': 'Hi'}, {'type': 'response.output_text.delta', 'delta': ' there'},
            {'type': 'response.completed', 'response': {}}))
        self.assertEqual(answer, 'Hi there')
        self.assertEqual(len(self.sent), 1)
        sent = self.sent[0]
        self.assertEqual((sent['live'], sent['account']), (True, 'acct-fake'))
        self.assertEqual((sent['body']['model'], sent['body']['reasoning'], sent['body']['stream']), ('gpt-fake', {'effort': 'low', 'summary': 'auto'}, True))
        completed = model_direct.run(self.config, 'Again', timeout=10, opener=self.opener(
            {'type': 'response.completed', 'response': {'output': [{'content': [{'type': 'output_text', 'text': 'Done'}]}]}}))
        self.assertEqual(completed, 'Done')

    def test_service_down_off_or_refusing_falls_back_with_nothing_sent(self):
        with self.assertRaises(model_direct.Down):  # no caller token yet
            model_direct.run(self.config, 'x', timeout=5, opener=self.opener())
        (self.tmp / 'vault').mkdir(exist_ok=True)
        (self.tmp / 'vault' / APP_TOKEN).write_text('made-up-caller-token')
        with self.assertRaises(model_direct.Down) as down:  # the service does not answer
            model_direct.run(self.config, 'x', timeout=5, opener=self.opener())
        self.assertEqual(str(down.exception), 'unavailable')
        self.serving()
        self.broker.remove_caller(APP_CALLER)
        (self.tmp / 'vault' / APP_TOKEN).write_text('made-up-caller-token')
        with self.assertRaisesRegex(model_direct.Down, 'unauthorized'):
            model_direct.run(self.config, 'x', timeout=5, opener=self.opener())
        self.assertEqual(self.sent, [])
        self.assertFalse(model_direct.takes({**self.config, 'credential_broker': False}))
        self.assertFalse(model_direct.takes(self.config, 'anthropic/claude-fake'))
        self.assertTrue(model_direct.takes(self.config, 'openai/gpt-fake'))

    def test_never_an_access_token_after_or_near_its_end(self):
        self.serving()
        ends = self.broker.get(self.broker.add_caller('look', [CHATGPT]), CHATGPT)['expires_at']
        for late in (ends - model_direct.MARGIN + 1, ends, ends + DAY):
            with self.assertRaisesRegex(model_direct.Down, 'ending'):
                model_direct.run(self.config, 'x', timeout=5, opener=self.opener(), now=lambda: late)
        self.assertEqual(self.sent, [])

    def test_an_error_before_any_answer_falls_back_but_a_started_answer_is_never_sent_again(self):
        self.serving()
        limit = urllib.error.HTTPError('https://example.invalid', 429, 'limit', {}, io.BytesIO(b'{}'))
        with self.assertRaisesRegex(model_direct.Down, 'http_429'):
            model_direct.run(self.config, 'x', timeout=5, opener=self.opener(error=limit))
        with self.assertRaises(model_direct.Down):
            model_direct.run(self.config, 'x', timeout=5, opener=self.opener(error=urllib.error.URLError(OSError('no route'))))
        with self.assertRaises(help_chat.Unavailable):  # it may be answering: never again
            model_direct.run(self.config, 'x', timeout=5, opener=self.opener(error=TimeoutError()))

    def test_model_service_falls_back_to_openclaws_path(self):
        fallback = unittest.mock.Mock(return_value='from OpenClaw')
        with unittest.mock.patch.object(model_service, 'takes', lambda *a: False), \
                unittest.mock.patch.object(help_chat, 'openclaw_model_run', fallback):
            self.assertEqual(model_service.run(self.config, 'x', timeout=30), 'from OpenClaw')  # the service is down
            self.assertEqual(model_service.run({**self.config, 'credential_broker': False}, 'x', timeout=30), 'from OpenClaw')
            self.assertEqual(fallback.call_count, 2)
            self.assertLess(fallback.call_args_list[0].kwargs['timeout'], 30.01)
            with unittest.mock.patch.object(model_direct, 'run', return_value='direct'):
                self.assertEqual(model_service.run(self.config, 'x', timeout=30), 'direct')
            self.assertEqual(fallback.call_count, 2)
            with unittest.mock.patch.object(model_direct, 'run', side_effect=help_chat.Unavailable('sent')):
                with self.assertRaises(help_chat.Unavailable):  # sent already: never a second time on OpenClaw
                    model_service.run(self.config, 'x', timeout=30)
            self.assertEqual(fallback.call_count, 2)

    def test_refused_is_a_code_never_a_value(self):
        self.serving()
        token = (self.tmp / 'vault' / APP_TOKEN).read_text()
        with unittest.mock.patch.object(model_direct.Client, 'get', side_effect=Refused('signed_out')):
            with self.assertRaises(model_direct.Down) as down:
                model_direct.credential(self.config)
        self.assertNotIn(token, str(down.exception))


class UnitTest(unittest.TestCase):
    def setUp(self):
        self.tmp = Path(tempfile.mkdtemp(prefix='unit-test-'))
        self.addCleanup(shutil.rmtree, self.tmp, True)
        self.paths = SimpleNamespace(config=self.tmp / 'config.json', unit=self.tmp / 'systemd' / 'the-machine.service',
                                     home=self.tmp)

    def test_unit_runs_this_checkout_so_an_update_restarts_it(self):
        text = installer.credentials_unit_text({'python': '/usr/bin/python3'}, self.paths)
        self.assertIn(f'ExecStart=/usr/bin/python3 {ROOT}/machine/credentials/__main__.py serve', text)
        self.assertIn('Before=openclaw-gateway.service', text)
        self.assertIn('Restart=on-failure', text)
        self.assertIn(f'ASSISTANT_CONFIG={self.paths.config}', text)
        with unittest.mock.patch.object(installer.onboarding, 'openclaw_dir', lambda: Path('/fake/.openclaw')):
            self.assertIn('Environment="OPENCLAW_STATE_DIR=/fake/.openclaw"',  # its quiet check sees OpenClaw's files
                          installer.credentials_unit_text({'python': '/usr/bin/python3'}, self.paths))
        path = self.tmp / installer.CREDENTIALS_UNIT
        path.write_text(text)
        self.assertTrue(service.runs_checkout(service.unit_program(path), ROOT))

    def test_install_enables_it_and_starts_it_only_with_the_flag(self):
        for config, start, expect in (({}, True, ['enable', installer.CREDENTIALS_UNIT]),
                                      ({'credential_broker': True}, True, ['enable', '--now', installer.CREDENTIALS_UNIT]),
                                      ({'credential_broker': True}, False, None)):
            runs = []
            with unittest.mock.patch.object(installer.service, 'manager', return_value='systemd'), \
                    unittest.mock.patch.object(installer, 'run', lambda c, **k: runs.append(c) or SimpleNamespace(returncode=0, stdout='', stderr='')), \
                    unittest.mock.patch.object(installer, 'say', lambda *a, **k: None):
                self.assertTrue(installer.install_credentials(config, {'systemctl': '/bin/systemctl'}, self.paths, start))
            self.assertTrue((self.paths.unit.parent / installer.CREDENTIALS_UNIT).exists())
            self.assertEqual(runs[-1][2:] if runs else None, expect)
        with unittest.mock.patch.object(installer.service, 'manager', return_value='launchd'):
            self.assertIsNone(installer.install_credentials({}, {'systemctl': None}, self.paths, True))

    def test_the_file_runs_by_its_path_and_ends_cleanly_with_the_flag_off(self):
        env = {'HOME': str(self.tmp), 'PATH': os.environ.get('PATH', ''), 'XDG_RUNTIME_DIR': str(self.tmp / 'xdg')}
        config = self.tmp / 'config.json'
        config.write_text('{}')
        for command in ('status', 'serve'):
            result = subprocess.run([sys.executable, str(ROOT / 'machine' / 'credentials' / '__main__.py'), '--config',
                                     str(config), command], cwd=self.tmp, env=env, capture_output=True, text=True, timeout=60)
            self.assertEqual(result.returncode, 0, result.stderr)
        self.assertEqual(json.loads(subprocess.run(
            [sys.executable, str(ROOT / 'machine' / 'credentials' / '__main__.py'), '--config', str(config), 'status'],
            cwd=self.tmp, env=env, capture_output=True, text=True, timeout=60).stdout)['owner'], 'openclaw')


if __name__ == '__main__':
    unittest.main()
