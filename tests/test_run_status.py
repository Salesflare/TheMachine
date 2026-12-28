"""run_status: the running service checks on its Machine turns (preparations, reviews, profiles, skills, routines)
through one long-running helper (preparation-status-service.mjs) instead of a new `node preparation-run.mjs` per check,
and every outcome stays exactly what the program says: a run that finishes, is stopped, times out, is lost in a Gateway
restart or waits out a Gateway outage; a helper that crashes, hangs, goes stale or retires; checks at once; Claude,
ChatGPT and API-key sign-ins. Real Node processes against a stand-in OpenClaw package and Gateway (no network)."""
import datetime as dt
import json
import logging
import os
from pathlib import Path
import shutil
import tempfile
import threading
import time
import unittest
from unittest.mock import patch

import machine.main as machine_main
from machine import run_status
import timeutil

NODE = shutil.which('node')
JOB, OTHER = 'a' * 32, 'b' * 32

# The Gateway, from a state file the test writes; every load of OpenClaw and every call is logged, with which program
# made it. The helper (only) can be made to crash mid-call or to fail as a stale process would.
GATEWAY = r"""
import {readFileSync, appendFileSync, existsSync, writeFileSync} from 'node:fs';
import {basename} from 'node:path';
const DIR = process.env.FAKE_GATEWAY_DIR;
const who = basename(process.argv[1] || '');
const log = value => appendFileSync(DIR + '/log', JSON.stringify({who, pid: process.pid, ...value}) + '\n');
log({load: true, flags: process.execArgv});
export async function callGatewayFromCli(method, options, params, scope) {
  const state = JSON.parse(readFileSync(DIR + '/state.json', 'utf8'));
  log({method, params});
  const helper = who === 'preparation-status-service.mjs';
  if (helper && state.crash) process.exit(3);
  if (helper && state.stale) throw Object.assign(new Error('unauthorized: gateway token mismatch'), {name: 'GatewayClientRequestError'});
  if (state.offline) throw new Error('connect ECONNREFUSED 127.0.0.1:18789');
  if (method === 'agent') {
    // As the Gateway does: a key it has, admitted or still being admitted, answers with its run and starts nothing.
    const file = DIR + '/run-' + params.idempotencyKey;
    if (existsSync(file)) return {runId: params.idempotencyKey, status: 'in_flight'};
    if (helper && state.dies === 'before') process.exit(3);
    writeFileSync(file, params.message);
    log({ran: params.idempotencyKey});
    if (helper && state.dies === 'after') process.exit(3);  // taken, and no answer ever comes
    if (helper && state.dies === 'silent') await new Promise(done => setTimeout(done, 60000));
    if (helper && state.dies === 'timeout') throw new Error('gateway request timeout for agent');
    return {runId: params.idempotencyKey};
  }
  if (method === 'agent.wait') return (state.runs || {})[params.runId] ?? {status: 'timeout'};
  if (method === 'sessions.describe') return state.describe ?? {session: {activeRunIds: [params.key.slice(-32)]}};
  if (method === 'sessions.abort') return params.runId ? (state.abort ?? {ok: true, status: 'aborted', abortedRunId: params.runId}) : {ok: true};
  if (method === 'sessions.patch') return {ok: true};
  throw new Error('unknown method');
}
"""

# What the Gateway says of a run, and what its receipt must be: the program's own words, kept the same by the helper
SIGNED_OUT = {'status': 'error', 'endedAt': 1, 'error': 'Failed to authenticate: OAuth session expired and could not be refreshed'}
SILENT_END = {'status': 'error', 'endedAt': 1, 'error': 'CLI backend returned an empty response.'}
USAGE_LIMIT = {'status': 'error', 'endedAt': 1, 'error': 'You have hit your ChatGPT usage limit|1795975200'}
OUTCOMES = {
    'running': ({}, {'status': 'pending'}),
    'finished': ({'runs': {JOB: {'status': 'ok', 'endedAt': 1}}}, {'status': 'ok'}),
    'aborted': ({'runs': {JOB: {'status': 'aborted', 'endedAt': 1}}}, {'status': 'aborted', 'error': 'runtime_aborted', 'error_phase': 'runtime'}),
    'timed out': ({'runs': {JOB: {'status': 'timeout', 'endedAt': 1}}}, {'status': 'timed_out', 'error': 'runtime_timeout', 'error_phase': 'runtime'}),
    'claude signed out': ({'runs': {JOB: SIGNED_OUT}}, {'status': 'error', 'error': 'runtime_error', 'error_phase': 'runtime', 'reason': 'auth_failed'}),
    'claude silent end': ({'runs': {JOB: SILENT_END}}, {'status': 'error', 'error': 'runtime_error', 'error_phase': 'runtime', 'silent_end': True}),
    'chatgpt usage limit': ({'runs': {JOB: USAGE_LIMIT}}, {'status': 'error', 'error': 'usage_limited', 'error_phase': 'model', 'retry_at': 1795975200}),
    'gateway down': ({'offline': True}, {'status': 'unavailable', 'reason': 'offline'}),
}


def requested(kind, probe=False):
    return {'action': 'status', 'kind': kind, 'job_id': JOB, **({'probe': True} if probe else {})}


@unittest.skipUnless(NODE, 'needs node')
class Rig(unittest.TestCase):
    def setUp(self):
        self.temp = Path(tempfile.mkdtemp())
        self.addCleanup(shutil.rmtree, self.temp, True)
        sdk = self.temp / 'openclaw' / 'dist' / 'plugin-sdk'
        sdk.mkdir(parents=True)
        (sdk / 'gateway-runtime.js').write_text(GATEWAY)
        (self.temp / 'openclaw' / 'package.json').write_text('{"version": "1"}')
        self.gateway({})
        env = patch.dict(os.environ, {'FAKE_GATEWAY_DIR': str(self.temp)})
        env.start()
        self.addCleanup(env.stop)
        helpers = patch.dict(run_status._helpers, clear=True)
        helpers.start()
        self.addCleanup(helpers.stop)
        self.addCleanup(self.stop_helpers)
        self.store = machine_main.Store(self.temp / 'events.sqlite')
        self.app = object.__new__(machine_main.App)
        self.app.batch_review_on = lambda: False  # the agent turn (batched runs: test_review_batch_calls.py)
        self.app.store = self.store
        self.app.config = self.config()
        self.app.status_helper = True  # as App.serve sets it

    def config(self, **more):
        return {'accounts': [], 'node': NODE, 'openclaw_package_dir': str(self.temp / 'openclaw'),
                'openclaw_config': str(self.temp / 'openclaw.json'), **more}

    def stop_helpers(self):
        for helper in run_status._helpers.values():
            proc = helper.service.proc
            if proc and proc.poll() is None:
                proc.stdin.close()
                proc.wait(10)

    def gateway(self, state):
        (self.temp / 'state.json').write_text(json.dumps(state))

    def log(self):
        path = self.temp / 'log'
        return [json.loads(line) for line in path.read_text().splitlines()] if path.exists() else []

    def loads(self, who):
        return [entry['pid'] for entry in self.log() if entry.get('load') and entry['who'] == who]

    def check(self, request, config=None):
        """The receipt through App.preparation_gateway, as every worker calls it."""
        if config:
            self.app.config = config
        return self.app.preparation_gateway(dict(request))

    def program(self, request):
        """The same call through the program alone (an App outside the service)."""
        self.app.status_helper = False
        try:
            return self.app.preparation_gateway(dict(request))
        finally:
            self.app.status_helper = True


class SameReceipts(Rig):
    def test_every_outcome_reads_the_same_through_the_helper_as_through_the_program(self):
        for kind in ('preparation', 'review', 'profile', 'skills', 'routine'):
            for name, (state, wanted) in OUTCOMES.items():
                with self.subTest(kind=kind, outcome=name):
                    self.gateway(state)
                    helped = self.check(requested(kind))
                    self.assertEqual(helped, self.program(requested(kind)))
                    self.assertEqual({k: v for k, v in helped.items() if k != 'run_id'}, wanted)
        self.assertEqual(len(self.loads('preparation-status-service.mjs')), 1, 'one helper answered all of them')

    def test_a_run_lost_in_a_gateway_restart_reads_the_same(self):
        gone = {'describe': {'session': {'activeRunIds': [OTHER]}}}
        for kind, state, wanted in (('preparation', gone, 'lost'), ('review', gone, 'pending'),  # recovery carries a review on
                                    ('review', {'describe': {'session': {'activeRunIds': []}}}, 'absent'),
                                    ('preparation', {'describe': {'session': {}}}, 'pending')):  # unknown proves nothing
            with self.subTest(kind=kind, state=state):
                self.gateway(state)
                helped = self.check(requested(kind, probe=True))
                self.assertEqual(helped, self.program(requested(kind, probe=True)))
                self.assertEqual(helped['status'], wanted)


class Lifecycle(Rig):
    def test_a_preparation_started_checked_and_finished_loads_openclaw_once(self):
        start = {'action': 'start', 'kind': 'preparation', 'job_id': JOB, 'session_job_id': JOB, 'message': 'Draft the reply.'}
        self.assertEqual(self.check(start)['status'], 'admitted')
        for _ in range(6):
            self.assertEqual(self.check(requested('preparation'))['status'], 'pending')
        self.gateway({'runs': {JOB: {'status': 'ok', 'endedAt': 1}}})
        self.assertEqual(self.check(requested('preparation'))['status'], 'ok')
        self.assertEqual(self.loads('preparation-run.mjs'), [], 'the start too, by the helper')
        self.assertEqual(len(self.loads('preparation-status-service.mjs')), 1)
        self.assertEqual([e['method'] for e in self.log() if e.get('method')], ['agent'] + ['agent.wait'] * 7)

    def test_a_review_starts_in_a_program_that_keeps_little_room_for_new_objects(self):
        """With Node's own room it needs 106 MB for its second of work, with this 66."""
        self.check({'action': 'start', 'kind': 'review', 'job_id': JOB, 'message': 'Read these.'})
        flags = [e['flags'] for e in self.log() if e.get('load') and e['who'] == 'preparation-run.mjs']
        self.assertEqual(flags, [['--max-semi-space-size=2']])

    def test_a_stop_goes_through_the_program_and_the_run_then_reads_aborted(self):
        self.assertEqual(self.check(requested('review'))['status'], 'pending')
        self.gateway({'runs': {JOB: {'status': 'timeout', 'endedAt': 1}}})
        stopped = self.check({'action': 'stop', 'kind': 'review', 'job_id': JOB})
        self.assertEqual(stopped['status'], 'timed_out')
        stopped = self.check({'action': 'stop', 'kind': 'preparation', 'job_id': JOB})
        self.assertEqual(stopped['status'], 'aborted')
        self.assertEqual(len(self.loads('preparation-run.mjs')), 2)
        self.assertEqual(len(self.loads('preparation-status-service.mjs')), 1)

    def test_a_gateway_restart_mid_run_is_waited_out_by_the_same_helper(self):
        self.assertEqual(self.check(requested('review'))['status'], 'pending')
        self.gateway({'offline': True})
        down = self.check(requested('review'))
        self.assertEqual(down, {'run_id': JOB, 'status': 'unavailable', 'reason': 'offline'})
        self.gateway({'runs': {JOB: {'status': 'ok', 'endedAt': 1}}})
        self.assertEqual(self.check(requested('review'))['status'], 'ok')
        helpers = self.loads('preparation-status-service.mjs')
        self.assertEqual(len(helpers), 1, 'each call connects anew: the helper outlives the restart')
        # only a fresh process's word counts for "unavailable": the program checked it too, and agreed
        self.assertEqual(len(self.loads('preparation-run.mjs')), 1)

    def test_a_helper_that_crashes_mid_check_leaves_that_check_to_the_program_and_starts_again(self):
        self.assertEqual(self.check(requested('preparation'))['status'], 'pending')
        self.gateway({'crash': True, 'runs': {JOB: {'status': 'ok', 'endedAt': 1}}})
        with self.assertLogs(run_status.LOG, 'WARNING'):
            self.assertEqual(self.check(requested('preparation'))['status'], 'ok')
        self.assertEqual(len(self.loads('preparation-run.mjs')), 1)
        self.gateway({'runs': {JOB: {'status': 'ok', 'endedAt': 1}}})
        self.assertEqual(self.check(requested('preparation'))['status'], 'ok')
        self.assertEqual(len(self.loads('preparation-status-service.mjs')), 2)

    def test_a_helper_killed_between_checks_is_started_again(self):
        self.assertEqual(self.check(requested('review'))['status'], 'pending')
        helper = run_status._helpers[next(iter(run_status._helpers))].service
        helper.proc.kill()
        helper.proc.wait(5)
        self.assertEqual(self.check(requested('review'))['status'], 'pending')
        self.assertEqual(len(self.loads('preparation-status-service.mjs')), 2)

    def test_a_stale_helper_that_a_fresh_process_contradicts_is_replaced(self):
        self.assertEqual(self.check(requested('review'))['status'], 'pending')
        self.gateway({'stale': True})
        with self.assertLogs(run_status.LOG, 'WARNING') as logs:
            self.assertEqual(self.check(requested('review'))['status'], 'pending')  # the program's word
        self.assertIn('contradicted reason=refused', '\n'.join(logs.output))
        self.gateway({})
        self.assertEqual(self.check(requested('review'))['status'], 'pending')
        self.assertEqual(len(self.loads('preparation-status-service.mjs')), 2)

    def test_an_openclaw_update_retires_the_helper(self):
        self.assertEqual(self.check(requested('review'))['status'], 'pending')
        package = self.temp / 'openclaw' / 'package.json'
        package.unlink()
        package.write_text('{"version": "2"}')
        self.assertEqual(self.check(requested('review'))['status'], 'pending')  # by the program, while it leaves
        self.assertEqual(len(self.loads('preparation-run.mjs')), 1)
        self.assertEqual(self.check(requested('review'))['status'], 'pending')
        self.assertEqual(len(self.loads('preparation-status-service.mjs')), 2)

    def test_a_helper_that_never_gets_ready_is_stopped_and_then_left_alone(self):
        hang, pids = self.temp / 'hang.cjs', self.temp / 'hung'
        hang.write_text('require("fs").appendFileSync(process.argv[2], process.pid + "\\n"); setInterval(() => {}, 1000);\n')
        helper = run_status.Helper([NODE, str(hang), str(pids)], {})
        with patch.object(run_status, 'HELPER_SECONDS', 0.5), patch.object(run_status, 'helper', lambda config: helper), \
                self.assertLogs(run_status.LOG, 'WARNING') as logs:
            for _ in range(run_status.FAILS_BEFORE_PAUSE + 2):
                self.assertEqual(self.check(requested('review'))['status'], 'pending')
        hung = [int(p) for p in pids.read_text().split()]
        self.assertEqual(len(hung), run_status.FAILS_BEFORE_PAUSE)
        for pid in hung:  # each one stopped
            with self.assertRaises(ProcessLookupError):
                os.kill(pid, 0)
        self.assertIn('paused=', logs.output[-1])
        self.assertEqual(len(self.loads('preparation-run.mjs')), run_status.FAILS_BEFORE_PAUSE + 2)
        self.assertEqual(len(logs.output), run_status.FAILS_BEFORE_PAUSE, 'paused: no more tries')

    def stand_in(self, script):
        """A Helper on a stand-in script that says it's ready, logs its pid, then does `script` with each request."""
        path, pids = self.temp / 'stand_in.cjs', self.temp / 'pids'
        path.write_text('require("fs").appendFileSync(process.argv[2], process.pid + "\\n");\n'
                        'process.stdout.write(JSON.stringify({ready: true}) + "\\n");\n'
                        'require("readline").createInterface({input: process.stdin}).on("line", line => {' + script + '});\n')
        helper = run_status.Helper([NODE, str(path), str(pids)], {})
        self.addCleanup(self.stop, helper)
        return helper, pids

    def stop(self, helper):
        proc = helper.service.proc
        if proc and proc.poll() is None:
            proc.kill()
            proc.wait(5)

    def test_a_helper_that_hangs_is_stopped_at_once_and_the_program_gets_the_rest_of_the_30_seconds(self):
        helper, pids = self.stand_in('')  # never answers
        given = []

        def program(timeout):
            pid = int(pids.read_text().split()[0])
            with self.assertRaises(ProcessLookupError, msg='stopped before the program runs'):
                os.kill(pid, 0)
            given.append(timeout)
            return {'status': 'pending'}
        with patch.object(run_status, 'HELPER_SECONDS', 0.5), self.assertLogs(run_status.LOG, 'WARNING') as logs:
            began = time.monotonic()
            self.assertEqual(helper.check(requested('review'), program), {'status': 'pending'})
            spent = time.monotonic() - began
        self.assertIn('status helper hung', '\n'.join(logs.output))
        self.assertLess(spent, 5)
        self.assertLessEqual(given[0], run_status.BUDGET_SECONDS - 0.5)  # one budget: what the helper took is gone
        self.assertGreater(given[0], run_status.BUDGET_SECONDS - 3)

    def test_a_helper_that_never_gets_ready_leaves_the_program_the_rest_of_the_budget(self):
        hang = self.temp / 'hang.cjs'
        hang.write_text('setInterval(() => {}, 1000);\n')
        helper, given = run_status.Helper([NODE, str(hang)], {}), []
        with patch.object(run_status, 'HELPER_SECONDS', 0.5), self.assertLogs(run_status.LOG, 'WARNING'):
            helper.check(requested('review'), lambda timeout: given.append(timeout) or {'status': 'pending'})
        self.assertLessEqual(given[0], run_status.BUDGET_SECONDS - 0.5)
        self.assertGreater(given[0], run_status.BUDGET_SECONDS - 3)

    def test_the_checks_a_hung_helper_held_count_as_one_failure(self):
        helper, pids = self.stand_in('')
        out = []
        with patch.object(run_status, 'HELPER_SECONDS', 1), self.assertLogs(run_status.LOG, 'WARNING') as logs:
            helper.service.start()[1].wait(10)  # loaded, so all four reach it
            threads = [threading.Thread(target=lambda: out.append(helper.check(requested('review'), lambda timeout: {'status': 'pending'})))
                       for _ in range(4)]
            for thread in threads:
                thread.start()
            for thread in threads:
                thread.join(30)
        self.assertEqual(out, [{'status': 'pending'}] * 4)
        self.assertEqual(len(logs.output), 1, logs.output)
        self.assertEqual(helper.fails, 1)
        self.assertEqual(helper.paused_until, 0.0)

    def test_a_helper_that_leaves_as_planned_is_no_failure_even_with_checks_in_hand(self):
        helper, pids = self.stand_in('process.stdout.write(JSON.stringify({bye: true}) + "\\n"); process.exit(0);')
        for _ in range(run_status.FAILS_BEFORE_PAUSE + 1):
            out = []
            helper.service.start()[1].wait(10)
            threads = [threading.Thread(target=lambda: out.append(helper.check(requested('review'), lambda timeout: {'status': 'pending'})))
                       for _ in range(3)]
            for thread in threads:
                thread.start()
            for thread in threads:
                thread.join(30)
            self.assertEqual(out, [{'status': 'pending'}] * 3)
        self.assertEqual(helper.fails, 0)
        self.assertEqual(helper.paused_until, 0.0, 'never rested')
        self.assertGreater(len(pids.read_text().split()), run_status.FAILS_BEFORE_PAUSE)  # each next check started one again

    def test_a_helper_that_crashes_with_checks_in_hand_counts_once(self):
        helper, pids = self.stand_in('setTimeout(() => process.exit(3), 50);')
        out = []
        with self.assertLogs(run_status.LOG, 'WARNING') as logs:
            helper.service.start()[1].wait(10)
            threads = [threading.Thread(target=lambda: out.append(helper.check(requested('review'), lambda timeout: {'status': 'pending'})))
                       for _ in range(3)]
            for thread in threads:
                thread.start()
            for thread in threads:
                thread.join(30)
        self.assertEqual(out, [{'status': 'pending'}] * 3)
        self.assertEqual((helper.fails, len(logs.output)), (1, 1), logs.output)

    def test_the_helper_runs_with_a_small_heap(self):
        self.check(requested('review'))
        command = next(iter(run_status._helpers))
        self.assertEqual(command[1:-1], run_status.NODE_FLAGS)
        self.assertTrue(command[-1].endswith('preparation-status-service.mjs'))

    def test_checks_on_runs_at_once_each_get_their_own_receipt(self):
        jobs = {format(n, 'x') * 32: s for n, s in zip(range(1, 9), ['ok', 'error', 'aborted', 'timeout'] * 2)}
        self.gateway({'runs': {job: {'status': status, 'endedAt': 1} for job, status in jobs.items()}})
        out = {}
        threads = [threading.Thread(target=lambda j=j, k=k: out.__setitem__(j, self.check({'action': 'status', 'kind': k, 'job_id': j})))
                   for j, k in zip(jobs, ['review', 'preparation'] * 4)]
        for thread in threads:
            thread.start()
        for thread in threads:
            thread.join(30)
        self.assertEqual({j: r['status'] for j, r in out.items()},
                         {j: {'timeout': 'timed_out'}.get(s, s) for j, s in jobs.items()})
        self.assertEqual({j: r['run_id'] for j, r in out.items()}, {j: j for j in jobs})
        self.assertEqual(len(self.loads('preparation-status-service.mjs')), 1)
        self.assertEqual(self.loads('preparation-run.mjs'), [])

    def test_off_in_config_and_outside_the_service_the_program_takes_every_check(self):
        self.check(requested('review'), self.config(status_service=False))
        self.app.config = self.config()
        self.program(requested('review'))
        self.assertEqual(len(self.loads('preparation-run.mjs')), 2)
        self.assertEqual(self.loads('preparation-status-service.mjs'), [])


class OneRun(Rig):
    """A Do it's start through the helper: whatever happens to the helper, the Gateway runs it exactly once."""
    START = {'action': 'start', 'kind': 'preparation', 'job_id': JOB, 'session_job_id': JOB, 'message': 'Draft the reply.'}

    def ran(self):
        return [e['ran'] for e in self.log() if e.get('ran')]

    def sent(self):
        return [(e['who'], e['params']) for e in self.log() if e.get('method') == 'agent']

    def test_it_sends_what_the_program_sends_and_reads_the_same(self):
        full = {**self.START, 'thinking': 'low', 'provider': 'openai', 'model': 'gpt-5.5', 'background': True, 'fast': False, 'browsing_context': 'Pages read'}
        by_helper = self.check(full)
        by_program = self.program({**full, 'job_id': OTHER, 'session_job_id': OTHER})
        self.assertEqual({**by_helper, 'run_id': ''}, {**by_program, 'run_id': ''})
        (one, sent), (two, again) = self.sent()
        self.assertEqual((one, two), ('preparation-status-service.mjs', 'preparation-run.mjs'))
        self.assertEqual(json.dumps(sent).replace(JOB, OTHER), json.dumps(again))

    def test_a_helper_that_took_the_start_and_died_before_answering_leaves_one_run(self):
        self.gateway({'dies': 'after'})
        with self.assertLogs(run_status.LOG, 'WARNING'):
            self.assertEqual(self.check(self.START)['status'], 'admitted')
        self.assertEqual(self.ran(), [JOB], 'one run')
        (one, first), (two, again) = self.sent()
        self.assertEqual((one, two), ('preparation-status-service.mjs', 'preparation-run.mjs'))
        self.assertEqual(first, again, 'the same key and the same content')

    def test_a_helper_that_died_before_the_gateway_took_it_leaves_one_run(self):
        self.gateway({'dies': 'before'})
        with self.assertLogs(run_status.LOG, 'WARNING'):
            self.assertEqual(self.check(self.START)['status'], 'admitted')
        self.assertEqual(self.ran(), [JOB])

    def test_a_helper_that_never_answers_is_stopped_and_the_next_try_confirms_the_same_run(self):
        self.gateway({'dies': 'silent'})
        with patch.object(run_status, 'START_SECONDS', 4), self.assertLogs(run_status.LOG, 'WARNING'):
            self.assertEqual(self.check(self.START), {'status': 'unavailable', 'reason': 'runner_timeout'})
        self.gateway({})
        self.assertEqual(self.check(self.START)['status'], 'admitted')
        self.assertEqual(self.ran(), [JOB])

    def test_a_gateway_too_busy_to_answer_in_time_is_asked_again_under_the_same_key(self):
        self.gateway({'dies': 'timeout'})
        self.assertEqual(self.check(self.START)['reason'], 'timeout')
        self.assertEqual(self.check(self.START)['status'], 'admitted')
        self.assertEqual(self.ran(), [JOB])

    def test_a_helper_stopped_for_a_check_that_hung_leaves_its_start_to_the_program(self):
        self.gateway({'dies': 'silent'})
        got = []
        start = threading.Thread(target=lambda: got.append(self.check(self.START)))
        with self.assertLogs(run_status.LOG, 'WARNING'):
            start.start()
            until = time.monotonic() + 20
            while not self.ran() and time.monotonic() < until:
                time.sleep(0.05)
            helper = next(iter(run_status._helpers.values()))
            helper.failed('hung', helper.service.proc)
            start.join(30)
        self.assertEqual(got[0]['status'], 'admitted')
        self.assertEqual(self.ran(), [JOB])

    def test_images_other_kinds_and_the_helper_off_go_through_the_program(self):
        image = {'type': 'image', 'mimeType': 'image/png', 'fileName': 'a.png', 'content': 'aGk='}
        self.check({**self.START, 'attachments': [image]})
        self.check({'action': 'start', 'kind': 'routine', 'job_id': OTHER, 'message': 'Go.'})
        self.check({**self.START, 'job_id': 'c' * 32, 'session_job_id': 'c' * 32}, self.config(status_service=False))
        self.assertEqual({who for who, _ in self.sent()}, {'preparation-run.mjs'})

    def test_it_is_ready_before_the_start_is_sent(self):
        run_status.warm(self.app.config)
        until = time.monotonic() + 20
        while not self.log() and time.monotonic() < until:
            time.sleep(0.05)
        self.assertEqual(len(self.loads('preparation-status-service.mjs')), 1)
        self.assertEqual(self.check(self.START)['status'], 'admitted')
        self.assertEqual(len(self.loads('preparation-status-service.mjs')), 1)
        run_status.warm(self.config(status_service=False))


class SignIns(Rig):
    """A Claude sign-in (Claude Code through OpenClaw's claude-cli runtime), Sign in with ChatGPT and an API key: the
    start and the background model it names go as before, through the program; the checks go to the helper and read
    the same."""
    MODELS = {'claude': ('claude-cli/claude-sonnet-4-6', SILENT_END), 'claude pinned': ('anthropic/claude-sonnet-4-6', SIGNED_OUT),
              'chatgpt': ('openai-codex/gpt-5.5', USAGE_LIMIT), 'api key': ('openai/gpt-5.5', {'status': 'ok', 'endedAt': 1})}

    def test_each_sign_in_starts_as_before_and_reads_its_end_the_same(self):
        for name, (model, end) in self.MODELS.items():
            with self.subTest(sign_in=name):
                agents = {'defaults': {'model': {'primary': model}, 'models': {model: {}}}}
                if name == 'claude pinned':
                    agents['defaults']['models'] = {model: {'agentRuntime': {'id': 'claude-cli'}}}
                (self.temp / 'openclaw.json').write_text(json.dumps({'agents': agents}))
                self.gateway({})
                job = format(len(name), 'x') * 32
                start = {'action': 'start', 'kind': 'review', 'job_id': job, 'message': 'Review these signals.'}
                self.assertEqual(self.check(start)['status'], 'admitted')
                sent = [e for e in self.log() if e.get('method') == 'agent'][-1]
                self.assertEqual(sent['who'], 'preparation-run.mjs')
                self.assertEqual(sent['params']['idempotencyKey'], job)
                status = {'action': 'status', 'kind': 'review', 'job_id': job}
                self.assertEqual(self.check(status)['status'], 'pending')
                self.gateway({'runs': {job: end}})
                self.assertEqual(self.check(status), self.program(status))
        self.assertEqual(len(self.loads('preparation-status-service.mjs')), 1)


class Journeys(Rig):
    """Work run end to end by its real step with the real runner, once with the helper and once with only the program
    (as before this change): after every step the stored state is the same, and so is the service log but for the
    helper's own lines (only when it crashed)."""

    def journey(self, helper, states, name):
        raise NotImplementedError

    def same(self, states, name, last=None):
        logs = {}
        for helper in (True, False):
            lines = logs[helper] = []
            handler = logging.Handler(logging.INFO)
            handler.emit = lambda record, lines=lines: lines.append(record.getMessage())
            run_status.LOG.addHandler(handler)
            try:
                logs[helper, 'seen'] = self.journey(helper, states, name)
            finally:
                run_status.LOG.removeHandler(handler)
        self.assertEqual(logs[True, 'seen'], logs[False, 'seen'])
        if last:
            self.assertEqual(logs[True, 'seen'][-1][0], last)
        own = [line for line in logs[True] if line.startswith('status helper')]
        self.assertEqual(bool(own), any('crash' in str(s) for s in states), own)
        self.assertEqual([line for line in logs[True] if line not in own], logs[False])
        return logs[True, 'seen']

    @staticmethod
    def ends(end):
        return lambda run: {'runs': {run: end}}


class Reviews(Journeys):
    """A review in review_step: it finishes, is aborted, fails on a signed-out Claude, runs past its time and is stopped,
    is lost in a Gateway restart and waited for, or goes through a helper crash and a Gateway outage."""

    def journey(self, helper, states, name):
        """The review's (status, error, error_phase, waiting on the Gateway) after each step; states: what the Gateway
        says before each step (given the run id), `_back` seconds the run is made older."""
        store = machine_main.Store(self.temp / f'{name}-{helper}.sqlite')
        app = object.__new__(machine_main.App)
        app.batch_review_on = lambda: False  # the agent turn (batched runs: test_review_batch_calls.py)
        app.store, app.status_helper, app.quick_first_review = store, helper, lambda db: 0
        app.config = self.config(accounts=[{'id': 'work'}], review_worker={'enabled': True, 'min_signals': 1, 'max_wait_minutes': 0, 'gap_seconds': 0, 'timeout_seconds': 1500})
        old = (dt.datetime.now(dt.timezone.utc) - dt.timedelta(days=2)).isoformat()
        with store.connect() as db:
            db.execute("UPDATE milestones SET at=? WHERE name='tracking_since'", (old,))
        store.commit_page('work', {}, [{'account_id': 'work', 'source_id': 'one', 'kind': 'gmail.message', 'occurred_at': timeutil.now(),
                                        'title': 'Hi', 'body': 'Can we meet on Friday?', 'metadata': {}, 'deleted': False}])
        seen, run_id = [], None
        for state in states:
            state = dict(state(run_id) if callable(state) else state)
            back = state.pop('_back', 0)
            self.gateway(state)
            with store.connect() as db:  # the next try is due
                db.execute('UPDATE review_runs SET retry_at=NULL')
                if back:
                    at = (dt.datetime.now(dt.timezone.utc) - dt.timedelta(seconds=back)).isoformat()
                    db.execute('UPDATE review_runs SET started_at=?,updated_at=?,error_at=CASE WHEN error_at IS NULL THEN NULL ELSE ? END', (at, at, at))
            app.review_step()
            with store.connect() as db:
                row = db.execute('SELECT run_id,status,error,error_phase,unavailable_since FROM review_runs ORDER BY started_at DESC LIMIT 1').fetchone()
            run_id = row['run_id']
            seen.append((row['status'], row['error'], row['error_phase'], bool(row['unavailable_since'])))
        return seen

    def test_a_review_runs_to_its_end(self):
        self.same([{}, {}, {}, {}, self.ends({'status': 'ok', 'endedAt': 1})], 'finish', 'ok')
        self.assertEqual(len(self.loads('preparation-status-service.mjs')), 1)
        self.assertEqual(len(self.loads('preparation-run.mjs')), 1 + 5, 'with the helper only the start; before, every check too')

    def test_a_review_aborted_in_the_gateway_ends_as_before(self):
        self.same([{}, {}, self.ends({'status': 'aborted', 'endedAt': 1})], 'aborted', 'aborted')

    def test_a_review_on_a_signed_out_claude_fails_as_before(self):
        seen = self.same([{}, {}, self.ends(SIGNED_OUT)], 'claude', 'error')
        self.assertEqual(seen[-1][1:3], ('auth_failed', 'runtime'))  # the sign-in ended: said by its name, not as a bare runtime error

    def test_a_review_past_its_time_is_stopped_as_before(self):
        self.same([{}, {}, {'_back': 4 * 3600}, lambda run: {**self.ends({'status': 'timeout', 'endedAt': 1})(run), '_back': 4 * 3600}],
                  'timeout', 'timed_out')

    def test_a_review_through_a_helper_crash_and_a_gateway_restart_ends_as_before(self):
        self.same([{}, {'crash': True}, {'offline': True}, {'offline': True}, {}, self.ends({'status': 'ok', 'endedAt': 1})], 'restart', 'ok')

    def test_a_review_lost_in_a_gateway_restart_is_waited_for_then_ended_as_before(self):
        gone = {'describe': {'session': {'activeRunIds': []}}, 'abort': {'ok': True, 'status': 'no-active-run', 'abortedRunId': None}, '_back': 600}
        seen = self.same([{}, {}, gone, gone, {**gone, '_back': 1200}], 'lost', 'lost')
        self.assertEqual(seen[2][:2], ('running', 'run_absent'))  # waited for restart recovery first


class Preparations(Journeys):
    """A preparation (Do it on a to-do) in preparation_step: it finishes, fails on a signed-out Claude, times out, is
    lost in a Gateway restart, or goes through a helper crash and a Gateway outage."""

    def journey(self, helper, states, name):
        """The preparation's (status, error) and its first run's status after each step. A run that ended without a
        draft queues the to-do again under a new job: the first run's row keeps how it ended."""
        store = machine_main.Store(self.temp / f'{name}-{helper}.sqlite')
        app = object.__new__(machine_main.App)
        app.batch_review_on = lambda: False  # the agent turn (batched runs: test_review_batch_calls.py)
        app.store, app.status_helper, app.config = store, helper, self.config()
        store.code_version = 'release-test'
        store.commit_page('work', {}, [{'account_id': 'work', 'source_id': 'one', 'kind': 'gmail.message', 'occurred_at': timeutil.now(),
                                        'title': 'Quote', 'body': 'Please send the quote.', 'metadata': {}, 'deleted': False}])
        sid = store.suggest('task', 'Send the quote', 'I can draft this.', [1])['id']
        store.decide(sid, 'accept', '', 'click', 'dashboard')
        seen, job = [], None
        for state in states:
            state = dict(state(job) if callable(state) else state)
            back = state.pop('_back', 0)
            self.gateway(state)
            with store.connect() as db:  # the next try is due; `_back`: old enough to be past the Gateway's queue
                db.execute('UPDATE preparations SET retry_at=NULL')
                if back:
                    db.execute('UPDATE preparations SET started_at=?', ((dt.datetime.now(dt.timezone.utc) - dt.timedelta(seconds=back)).isoformat(),))
            app.preparation_step()
            with store.connect() as db:
                row = db.execute('SELECT job_id,status,error FROM preparations WHERE suggestion_id=?', (sid,)).fetchone()
                job = job or row['job_id']
                run = db.execute('SELECT status FROM preparation_runs WHERE job_id=?', (job,)).fetchone()
            seen.append((row['status'], row['error'], run and run['status']))
        return seen

    def test_a_preparation_runs_to_its_end(self):
        seen = self.same([{}, {}, {}, self.ends({'status': 'ok', 'endedAt': 1})], 'p-finish')
        self.assertEqual(seen, [('running', None, 'running')] * 3 + [('queued', 'run_ended_without_preparation', 'ok')])
        self.assertEqual(len(self.loads('preparation-run.mjs')), 4, 'none with the helper; before, the start and every check')

    def test_a_preparation_on_a_signed_out_claude_fails_as_before(self):
        self.assertEqual(self.same([{}, {}, self.ends(SIGNED_OUT)], 'p-claude')[-1], ('queued', 'ai_run_failed', 'error'))

    def test_a_preparation_that_timed_out_ends_as_before(self):
        self.assertEqual(self.same([{}, {}, self.ends({'status': 'timeout', 'endedAt': 1})], 'p-timeout')[-1], ('queued', 'ai_run_timed_out', 'timed_out'))

    def test_a_preparation_lost_in_a_gateway_restart_ends_as_before(self):
        gone = {'describe': {'session': {'activeRunIds': [OTHER]}}, '_back': 600}
        self.assertEqual(self.same([{}, {}, gone], 'p-lost')[-1], ('queued', 'ai_run_interrupted', 'lost'))

    def test_a_preparation_through_a_helper_crash_and_a_gateway_restart_ends_as_before(self):
        seen = self.same([{}, {'crash': True}, {'offline': True}, {}, self.ends({'status': 'ok', 'endedAt': 1})], 'p-restart')
        self.assertEqual(seen[2], ('running', 'openclaw_unavailable', 'running'))
        self.assertEqual(seen[-1], ('queued', 'run_ended_without_preparation', 'ok'))


if __name__ == '__main__':
    unittest.main()
