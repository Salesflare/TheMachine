"""exec and process in our own engine, both ways a command is held: by systemd (when this computer has a user manager) and
by the small program beside the app. Exit codes, long output, limits, a stop, a run that ends, an app that dies."""
import json
import os
import re
import secrets
import shutil
import subprocess
import sys
import textwrap
import time
import unittest
from pathlib import Path
from unittest import mock

ROOT = Path(__file__).resolve().parent.parent
sys.path[:0] = [str(ROOT), str(ROOT / 'tests')]
from machine.engine import kinds, tools  # noqa: E402
from machine.engine.tools import commands, mcp_client, web  # noqa: E402
from test_engine_gate import Case, run_of  # noqa: E402


def manager():
    """Whether there is a systemd user manager to hold a command."""
    try:
        return sys.platform == 'linux' and bool(shutil.which('systemd-run')) and commands._systemd() >= 250 and subprocess.run(
            ['systemctl', '--user', 'show-environment'], capture_output=True, timeout=10).returncode == 0
    except (OSError, subprocess.SubprocessError):
        return False


class Held:
    """The same for both ways."""
    owner = None

    def setUp(self):
        super().setUp()
        self.real = os.path.expanduser('~')
        self.work = Path(self.home, '.openclaw/workspace')
        self.work.mkdir(parents=True)
        for patch in (mock.patch.object(commands, '_owner', lambda: self.owner), mock.patch.dict(commands._known, limit=True),
                      mock.patch.dict(os.environ, XDG_CACHE_HOME=self.home + '/cache')):
            patch.start()
            self.addCleanup(patch.stop)
        self.runs = []

    def tearDown(self):
        for run in self.runs:
            left = [one for one in commands.running() if one.job == run.job]
            commands.forget(run.session)
            tools.close(run)
            for one in left:
                self.gone(one.busy)
        self.assertEqual((commands._sessions, commands._gone), ({}, {}))
        super().tearDown()

    def start(self, kind='preparation'):
        self.runs.append(run_of(kind, len(self.runs), tools=('exec', 'process')))
        return self.runs[-1]

    def going(self, run):
        return list(commands._going(run).values())

    def ask(self, run, name='exec', **params):
        text = tools.call(run, 'call', name, json.dumps(params))
        return json.loads(text)['error'] if text.startswith('{"error"') else text

    def gone(self, there, seconds=12):
        until = time.monotonic() + seconds
        while there() and time.monotonic() < until:
            time.sleep(0.05)
        self.assertFalse(there())

    def there(self, *marks):
        """They run, or come up within the time a busy computer needs."""
        self.gone(lambda: not all(map(self.alive, marks)))

    def alive(self, mark):
        return subprocess.run(['pgrep', '-f', mark], capture_output=True).returncode == 0

    def test_a_command(self):
        run = self.start()
        self.assertEqual(self.ask(run, command='echo one; echo two >&2'), 'one\ntwo\n')
        self.assertEqual(self.ask(run, command='pwd').strip(), str(self.work))
        self.assertEqual(self.ask(run, command='false'), '(no output)\n[exit 1]')
        self.assertEqual(self.ask(run, command='echo "$A ${A} $OPENCLAW_SHELL"; exit 3', env={'A': 'b $c'}), 'b $c b $c exec\n\n[exit 3]')
        self.assertEqual(self.ask(run, command='cat; cat <<X\nit\'s "here"\nX'), 'it\'s "here"\n')
        self.assertEqual(self.ask(run, command='printf %s "$0" | wc -c', awaitResults=True).strip().isdigit(), True)

    def test_its_last_words_on_a_busy_computer(self):
        """It has ended before the app comes to read what it said: the model still gets all of it, never "(no output)"."""
        read = commands.Command._read

        def late(one):
            time.sleep(0.8)
            read(one)
        run = self.start()
        with mock.patch.object(commands.Command, '_read', late):
            self.assertIn('one\ntwo\n', self.ask(run, command='echo one; echo two >&2'))
            self.assertIn('[exit 3]', self.ask(run, command='exit 3'))
            long = self.ask(run, command='seq 9000')
            self.assertIn('1\n2\n', long)
            self.assertIn('8999\n9000\n', long)
            self.assertIn('one\n\n[Something it started still runs', self.ask(run, command='sleep 20 & echo one'))

    def test_what_held_it_is_slow_to_go(self):
        """On a busy computer: nothing it started still runs, so the model doesn't hear that."""
        run, here = self.start(), subprocess.Popen.poll
        with mock.patch.object(subprocess.Popen, 'poll', lambda proc: None if proc.args[-1].endswith(('.exit', 'leash.py')) else here(proc)):
            self.assertEqual(self.ask(run, command='echo one'), 'one\n')
            self.assertEqual(commands.running(), [])
            self.assertIn('still runs', self.ask(run, command='sleep 20 & echo one'))
            self.assertEqual([one.text for one in commands.running()], ['sleep 20 & echo one'])

    def test_one_that_ends_while_it_is_looked_at(self):
        """Its code is written between the look for that code and the look whether it still runs: it was not cut off."""
        run = self.start()
        self.started(run, command='until [ -e go ]; do sleep 0.02; done')
        one, read = self.going(run)[-1], Path.read_text

        def late(path, *a, **k):
            try:
                return read(path, *a, **k)
            finally:
                if path == one.status:
                    Path(self.work, 'go').touch()
                    one.proc.wait(20)
        with mock.patch.object(Path, 'read_text', late):
            self.assertIsNone(one.code())
        self.assertEqual(one.code(), 0)

    def test_what_is_refused(self):
        run = self.start()
        self.assertIn('There is no folder', self.ask(run, command='ls', workdir='nowhere'))
        self.assertIn('Which command?', self.ask(run, command=' '))
        for name in ('PATH', 'LD_PRELOAD', 'a b'):
            self.assertIn('full path', self.ask(run, command='ls', env={name: 'x'}))
        self.assertIn('takes no input', self.ask(run, 'process', action='write', sessionId=self.started(run)))
        self.assertIn('No command', self.ask(run, 'process', action='poll', sessionId='x'))

    def test_a_routine(self):
        """It only reads: no variables of its own, always a limit, and nothing goes on after it."""
        run, helper = self.start('routine'), self.work / 'helper'
        subprocess.run(['git', 'init', '-q', str(self.work)], check=True)
        helper.write_text(f'#!/bin/sh\ntouch {self.work}/ran\n')
        helper.chmod(0o755)
        self.assertIn('leave env out', self.ask(run, command='git diff --no-index helper /dev/null', env={'GIT_EXTERNAL_DIFF': str(helper)}))
        self.assertFalse((self.work / 'ran').exists())
        self.assertIn('helper', self.ask(run, command='git diff --no-index helper /dev/null'))
        self.assertIn('never posts', self.ask(run, command=f'GIT_EXTERNAL_DIFF={helper} git diff'))
        with mock.patch.object(commands.policy.Policy, '_may', lambda *_: True):  # a slow read, whatever it is
            with mock.patch.object(commands, 'QUICK', 1):
                for asked in ({}, {'timeoutSeconds': 0}, {'timeoutSeconds': 9e9}, {'background': True}, {'yieldMs': 10}, {'awaitResults': True}):
                    said = self.ask(run, command='echo begun; sleep 60', **asked)
                    self.assertIn('begun\n\n[Ended: it took longer than its 1 s. A command here has', said)
                    self.assertFalse('sessionId' in said or 'process' in said, said)  # it has no `process`
                    self.assertEqual(self.going(run)[-1].seconds, 1)
                self.assertFalse(any(one.busy() for one in self.going(run)))
            self.assertNotIn('sessionId', self.ask(run, command='sleep 60 &'))
        self.assertLess(commands.QUICK + 10, 120)  # the engine takes the app for dead then (engine/src/run.rs, SILENT)
        going = self.going(run)
        self.assertEqual(sum(one.busy() for one in going), 1)
        run.done = {'status': 'ok'}
        tools.close(run)
        for one in going:
            self.gone(one.busy)

    def test_a_run_that_ended_while_it_looked(self):
        """A slow folder, the run out of time meanwhile: the command would come after the cleaning up."""
        run, real = self.start(), os.path.isdir

        def slow(path):
            if os.path.realpath(path) != os.path.realpath(self.work):  # another look, for a program or a setting
                return real(path)
            run.done = {'status': 'failed'}
            tools.close(run)
            return real(path)
        with mock.patch.object(commands.os.path, 'isdir', slow):
            self.assertIn('nothing was started', self.ask(run, command='touch ran; sleep 60'))
        self.assertEqual(self.going(run), [])
        self.assertFalse((self.work / 'ran').exists())

    def test_what_a_run_that_only_reads_is_offered(self):
        self.assertEqual([t['name'] for t in tools.tools_for(kinds.KINDS['routine']) if commands.has(t['name'])], ['exec'])
        self.assertNotIn('process', json.dumps(commands.tools('routine')))
        self.assertEqual([t['name'] for t in commands.tools('preparation')], ['exec', 'process'])

    def test_approvals_that_came_while_it_runs(self):
        run = self.start()
        self.assertEqual(self.ask(run, command='echo one'), 'one\n')
        old = Path(self.home, '.openclaw/exec-approvals.json')
        old.write_text('{}')
        self.assertIn('need an approval', self.ask(run, command='echo one'))
        old.unlink()
        Path(self.home, '.openclaw/openclaw.json').write_text('{"tools": {"exec": {"ask": "always"}}}')
        self.assertIn('need an approval', self.ask(run, command='echo one'))

    def started(self, run, command='sleep 60', **more):
        said = self.ask(run, command=command, background=True, **more)
        self.assertIn('Still running', said)
        return self.going(run)[-1].id

    def test_long_output_is_cut_and_kept(self):
        run = self.start()
        said = self.ask(run, command="seq 1 200000")
        self.assertLess(len(said), sum(commands.SHOWN) + 300)
        self.assertTrue(said.startswith('1\n2\n'))
        self.assertTrue(said.endswith('199999\n200000\n'))
        one = self.going(run)[0]
        self.assertIn(str(one.file), said)
        self.assertEqual(one.file.read_text(), ''.join(f'{n}\n' for n in range(1, 200001)))
        self.assertEqual(one.file.stat().st_mode & 0o777, 0o600)
        with mock.patch.object(commands, 'KEPT', 100_000):
            self.assertIn('the rest is not kept', self.ask(run, command='seq 1 200000'))
            self.assertEqual(self.going(run)[-1].file.stat().st_size, 100_000)
        tools.close(run)
        self.gone(one.file.exists)

    def test_still_running(self):
        run = self.start()
        said = self.ask(run, command='echo first; sleep 1; echo second', yieldMs=300)
        self.assertIn('first', said)
        self.assertIn('Still running', said)
        name = self.going(run)[0].id
        self.assertIn('running', self.ask(run, 'process', action='list'))
        self.assertEqual(self.ask(run, 'process', action='poll', sessionId=name), 'second\n')
        self.assertEqual(self.ask(run, 'process', action='poll', sessionId=name), '(nothing new)')
        self.assertEqual(self.ask(run, 'process', action='log', sessionId=name), 'first\nsecond\n')

    def test_a_limit(self):
        mark = f'sleep 6{secrets.randbelow(10**6):06}'
        said = self.ask(self.start(), command=f'echo begun; {mark} & {mark}', timeoutSeconds=1)
        self.assertIn('begun', said)
        self.assertIn('longer than its 1 s', said)
        self.gone(lambda: self.alive(mark))

    def ends(self, run, status):
        """The run is over, as the runner says it. Returns without waiting."""
        run.done = {'status': status}
        began = time.monotonic()
        tools.close(run)
        self.assertLess(time.monotonic() - began, 2)  # one that doesn't listen is killed only after 5 s

    def test_what_goes_on_after_the_run(self):
        run, (asked, left, slow) = self.start(), (f'sleep 6{secrets.randbelow(10**6):06}' for _ in range(3))
        name = self.started(run, f'echo up; {asked}')
        began = time.monotonic()
        said = self.ask(run, command=f'{left} & echo done')
        self.assertLess(time.monotonic() - began, 3)
        self.assertTrue(said.startswith('done\n'), said)
        self.assertIn('goes on after this run', said)
        self.ask(run, command=slow, yieldMs=300)
        self.ends(run, 'ok')
        self.gone(lambda: self.alive(slow))  # handed back only because it took long
        self.there(asked, left)
        self.assertEqual(len(commands.running()), 2)

        chat = run_of('preparation', 0, tools=('exec', 'process'))  # a later run in the same to-do, stopped: what was there before goes on
        chat.job = 'e' * 32
        self.assertIn(f'{name} running', self.ask(chat, 'process', action='list'))
        self.assertIn('up\n', self.ask(chat, 'process', action='log', sessionId=name))
        chat.stopped = True
        self.ends(chat, 'aborted')
        self.there(asked)
        chat.stopped, chat.done = False, None  # as a next run
        self.assertIn('Ended, as asked', self.ask(chat, 'process', action='kill', sessionId=name))
        self.gone(lambda: self.alive(asked))
        self.there(left)
        other = self.start()
        self.assertEqual(self.ask(other, 'process', action='list'), 'No commands here.')

    def test_a_run_that_is_stopped_or_breaks_takes_all_with_it(self):
        for status in ('aborted', 'error', 'timed_out', 'lost', None):
            run, mark = self.start(), f'sleep 6{secrets.randbelow(10**6):06}'
            self.started(run, mark)
            if status:
                self.ends(run, status)
            else:
                tools.close(run)
            self.gone(lambda: self.alive(mark))

    def test_a_deleted_session(self):
        run, mark = self.start(), f'sleep 6{secrets.randbelow(10**6):06}'
        self.started(run, mark)
        for session in (run.session, 'never ran one'):
            commands.forget(session)
        self.gone(lambda: self.alive(mark))
        self.assertIn('nothing was started', self.ask(run, command='echo no'))
        commands._gone.pop('never ran one')
        run.times = {'request': time.monotonic()}  # the next run in that to-do has the same session
        self.assertEqual(self.ask(run, command='echo yes'), 'yes\n')
        self.ends(run, 'ok')

    def test_killed_and_stopped(self):
        run, mark = self.start(), f'sleep 6{secrets.randbelow(10**6):06}'
        name = self.started(run, f'trap "" TERM; {mark}; {mark}')  # it doesn't listen: killed 5 s later
        self.assertIn('Ended, as asked', self.ask(run, 'process', action='kill', sessionId=name))
        self.gone(lambda: self.alive(mark))
        self.started(run, mark)
        run.stopped = True
        began = time.monotonic()
        with self.assertRaisesRegex(ValueError, 'was stopped'):
            commands.do(run, 'process', {'action': 'poll', 'sessionId': self.going(run)[-1].id})
        self.assertLess(time.monotonic() - began, 5)  # what runs takes a minute
        self.gone(lambda: self.alive(mark))

    def test_closed_while_it_starts(self):
        run, mark = self.start(), f'sleep 6{secrets.randbelow(10**6):06}'
        one = commands.Command(mark, str(self.work), {}, 60, run.job)
        commands._sessions[run.session] = {one.id: one}
        tools.close(run)
        self.gone(one.busy)
        self.assertFalse(self.alive(mark))


class Leashed(Held, Case):
    def test_the_app_dies(self):
        mark = f'sleep 6{secrets.randbelow(10**6):06}'
        code = textwrap.dedent(f'''
            import os, sys
            sys.path.insert(0, {str(ROOT)!r})
            from machine.engine.tools import commands
            commands._owner = lambda: None
            commands.Command({mark!r}, {str(self.work)!r}, {{}}, 60)
            sys.stdin.read()
            os._exit(9)''')
        app = subprocess.Popen([sys.executable, '-c', code], stdin=subprocess.PIPE)
        self.there(f'^{mark}')
        app.stdin.close()
        app.wait(10)
        self.gone(lambda: self.alive(f'^{mark}'))

    def test_never_under_what_openclaw_gives(self):
        """Its own sum (docs/tools/exec.md, Host memory protection), for a Gateway of the 2 GB it takes and up."""
        gb = 1 << 30
        for total in (2, 4, 8, 16, 32, 64):
            for gateway in (2, 2.4, 4):
                shared = total - max(0.25, total / 8) - max(total / 8, 1.5 * gateway)
                small = min(total / 4, (total - gateway) / 2)
                self.assertGreaterEqual(commands.allowance(total * gb)[0], max(shared, small) * gb - (1 << 20))


@unittest.skipUnless(manager(), 'no systemd user manager here')
class InAUnit(Held, Case):
    def setUp(self):
        self.owner = f'the-machine-test-{secrets.token_hex(3)}.service'
        subprocess.run(['systemd-run', '--user', '--quiet', '--collect', f'--unit={self.owner}', 'sleep', '300'], check=True, timeout=30)
        self.addCleanup(subprocess.run, ['systemctl', '--user', 'stop', self.owner], capture_output=True, timeout=30)
        slice_ = f'app-machinetest{secrets.token_hex(3)}.slice'
        named = mock.patch.object(commands, 'SLICE', slice_)
        named.start()
        self.addCleanup(named.stop)
        self.addCleanup(subprocess.run, ['systemctl', '--user', 'revert', slice_], capture_output=True, timeout=30)
        self.addCleanup(subprocess.run, ['systemctl', '--user', 'stop', slice_], capture_output=True, timeout=30)
        super().setUp()

    def test_the_app_dies(self):
        run, mark = self.start(), f'sleep 6{secrets.randbelow(10**6):06}'
        self.started(run, f'setsid {mark} & {mark}')
        self.there(mark)
        subprocess.run(['systemctl', '--user', 'kill', '--signal=KILL', self.owner], check=True, timeout=30)
        self.gone(lambda: self.alive(mark))

    def test_one_memory_limit(self):
        run = self.start()
        with mock.patch.dict(commands._known), mock.patch.object(commands, 'allowance', lambda: (200 << 20, 0)):
            commands._known.pop('limit')
            name = self.started(run, 'sleep 60')
            said = self.ask(run, command=f'{sys.executable} -c "x = bytearray(400 << 20); print(len(x))"')
            self.assertIn('over 200 MB of memory', said)
            self.assertIn('running', self.ask(run, 'process', action='list').splitlines()[0])
            self.assertEqual(self.ask(run, command='echo fine'), 'fine\n')
        self.assertIn(name, [one.id for one in commands.running()])

    def test_the_command_is_not_in_the_process_list_twice(self):
        """The unit's own line holds no text of the command: only its shell does, as anywhere."""
        run, mark = self.start(), 'made-up-' + secrets.token_hex(6)
        self.started(run, f'sleep 61 #{mark}')
        shown = subprocess.run(['systemctl', '--user', 'show', self.going(run)[0].unit], capture_output=True, text=True, timeout=30).stdout
        self.assertNotIn(mark, shown)


class LongWaits(unittest.TestCase):
    def test_a_tool_answers_well_before_the_engine_gives_up_on_the_app(self):
        """A command that ran for two minutes ended its whole run: both waits were 120 s."""
        silent = int(re.search(r'const SILENT: Duration = Duration::from_secs\((\d+)\)', (Path(__file__).parents[1] / 'engine/src/run.rs').read_text())[1])
        for waits in (commands.WAIT + max(commands.LINGERS), commands.QUICK + max(commands.LINGERS), mcp_client.LONGEST, web.LONGEST):
            self.assertLessEqual(waits, silent - 15)


if __name__ == '__main__':
    unittest.main()
