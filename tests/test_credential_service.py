"""The sign-in service as a running part of the Machine (docs/credential-broker.md): its unit, the quiet moment it
waits for before it pauses OpenClaw and its health for Settings and ops. Only made-up tokens, a fake OAuth server and a fake OpenClaw (tests/test_credential_broker.py):
nothing here reads a real sign-in, a real keyring or a real OpenClaw, and nothing starts or stops a real unit.

Covered: OpenClaw is never paused while a to-do run, a review or a chat turn runs (any time of day otherwise); a
rotation waits for a quiet moment unless urgent, and its copy waits even then; take-over and hand-back wait for a
quiet moment (or --now); health states; the Settings line, Needs you and the error feed; the unit and its restart after an update."""
import contextlib
import datetime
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
from pathlib import Path
from types import SimpleNamespace

from test_credential_broker import DAY, Base
import installer
from machine.setup import service
import timeutil
from machine.app import status as app_status
from machine.credentials import CHATGPT, handover, health, quiet
from machine.credentials import __main__ as cli
from machine.credentials import broker as broker_module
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
        from machine.agents import jobs as agent_jobs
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
                     'review_live', 'started_at', 'heartbeat_health', 'presses_shown', 'included_over', 'shown_model_status', 'tool_sign_ins_view', 'own_ai_view', 'ai_test_view', 'model_trials', 'stepped_back_view', 'trip_line_view'):
            setattr(app, name, unittest.mock.Mock(return_value=None))
        views = {'state': 'down'}
        with unittest.mock.patch.object(app_status.credentials_health, 'report', lambda config: dict(views)), \
                unittest.mock.patch.object(app_status, 'main_model', lambda *x: None), \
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
