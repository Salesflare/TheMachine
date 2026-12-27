"""The computer's own logs (machine/system_logs.py): read only and local, only real problems become to-dos (routine
restarts stay silent, per the owner's decision of October 10, 2026), quietly, and no log text is ever kept. All records
here are synthetic."""
import contextlib
import datetime as dt
import importlib.util
import json
import tempfile
import unittest
from pathlib import Path
from unittest import mock

from machine import system_logs as s
from pinned import pinned

ROOT = Path(__file__).resolve().parent.parent
spec = importlib.util.spec_from_file_location('syslog_assistant', ROOT / 'assistant.py')
a = importlib.util.module_from_spec(spec)
spec.loader.exec_module(a)
GATEWAY = {'id': 'openclaw-gateway', 'service': 'gateway'}
NOW = dt.datetime(2026, 11, 7, 12, 0, tzinfo=dt.timezone.utc)
UID = '1000'


def ago(minutes):
    return NOW - dt.timedelta(minutes=minutes)


def restart(unit, minutes):
    return {'MESSAGE_ID': s.RESTARTED, 'USER_UNIT': unit, 'at': ago(minutes)}


def result(unit, minutes, how='exit-code'):
    return {'MESSAGE_ID': s.RESULT, 'USER_UNIT': unit, 'UNIT_RESULT': how, 'at': ago(minutes)}


def started(unit, minutes):
    return {'MESSAGE_ID': s.STARTED, 'USER_UNIT': unit, 'JOB_RESULT': 'done', 'at': ago(minutes)}


def failed_run(unit, minutes):
    """A oneshot's run that ended in an error, as systemd logs it: the result, then the start job that failed."""
    return [result(unit, minutes), {'MESSAGE_ID': s.START_FAILED, 'USER_UNIT': unit, 'JOB_RESULT': 'failed', 'at': ago(minutes)}]


def crash(exe, minutes, cmdline=None, uid=UID, signal='11'):
    row = {'MESSAGE_ID': s.COREDUMP, 'COREDUMP_EXE': exe, 'COREDUMP_COMM': exe.rsplit('/', 1)[-1], 'COREDUMP_SIGNAL': signal,
           'COREDUMP_PID': '4242', 'COREDUMP_UID': uid, 'at': ago(minutes)}
    if cmdline is not None:
        row['COREDUMP_CMDLINE'] = cmdline
    return row


def detect(rows, failed=(), **kw):
    return s.detect(rows, failed, NOW, uid=UID, **kw)


class Detection(unittest.TestCase):
    def test_routine_restarts_and_single_failures_stay_silent(self):
        rows = [restart('sync-notes.service', 50), restart('sync-notes.service', 20), result('sync-notes.service', 21),
                result('backup.service', 300), result('backup.service', 30, 'success')]
        self.assertEqual(detect(rows), [])
        # five restarts spread over a day are routine too
        self.assertEqual(detect([restart('sync-notes.service', m) for m in (60, 300, 600, 900, 1200)]), [])

    def test_a_crash_loop_a_unit_systemd_gave_up_on_and_out_of_memory(self):
        loop = [restart('sync-notes.service', m) for m in (55, 45, 30, 20, 10)]
        [found] = detect(loop)
        self.assertEqual((found['kind'], found['name'], found['count'], found['key']), ('crash_loop', 'sync-notes', 5, 'crash_loop:sync-notes'))
        [found] = detect(loop + [result('sync-notes.service', 5, 'start-limit-hit')])
        self.assertEqual(found['kind'], 'gave_up')  # one to-do per unit: the clearest kind
        [found] = detect([result('indexer.service', 40, 'oom-kill')])
        self.assertEqual(found['kind'], 'out_of_memory')

    def test_repeated_failures_and_a_unit_that_stays_failed(self):
        self.assertEqual(detect([result('backup.service', m) for m in (600, 300)]), [])
        [found] = detect([result('backup.service', m) for m in (600, 300, 60)])
        self.assertEqual((found['kind'], found['count']), ('repeated_failures', 3))
        self.assertEqual(detect([result('backup.service', 10)], failed={'backup.service'}), [])  # just failed: may still come back
        [found] = detect([result('backup.service', 90)], failed={'backup.service'})
        self.assertEqual(found['kind'], 'stays_failed')
        [found] = detect([], failed={'backup.service'})  # failed before the window
        self.assertEqual((found['kind'], found['last_at']), ('stays_failed', None))

    def test_a_failed_unit_nobody_asks_to_run_is_not_down(self):
        # A disabled unit whose job a newer one took over failed on its own (the newer one holds what it needs). Nothing
        # wants it, so it is not down and a restart would only fail again.
        shown = '\n\n'.join((
            'Id=old-sync.service\nUnitFileState=disabled\nWantedBy=\nRequiredBy=\nUpheldBy=\nBoundBy=\nTriggeredBy=',
            'Id=nightly.service\nUnitFileState=static\nWantedBy=\nRequiredBy=\nUpheldBy=\nBoundBy=\nTriggeredBy=nightly.timer',
            'Id=helper.service\nUnitFileState=disabled\nWantedBy=notes-app.service\nRequiredBy=\nTriggeredBy=',
            'Id=backup.service\nUnitFileState=enabled\nWantedBy=default.target\nTriggeredBy=',
            'Id=gone.service\nUnitFileState=\nWantedBy=\nTriggeredBy='))
        calls = []
        run = lambda args, **kw: calls.append(args) or (0, shown)
        units = {'old-sync.service', 'nightly.service', 'helper.service', 'backup.service', 'gone.service'}
        self.assertEqual(s.unit_activation(units, run), ({'old-sync.service'}, set()))
        self.assertEqual(calls[0][:3], ['systemctl', '--user', 'show'])
        self.assertEqual(s.unit_activation(units, lambda *a, **k: (1, '')), (set(), set()))  # no systemd: each counts as wanted
        self.assertEqual(s.unit_activation(set(), lambda *a, **k: 1 / 0), (set(), set()))
        idle = {'old-sync.service'}
        self.assertEqual(detect([], failed={'old-sync.service'}, idle=idle), [])
        self.assertEqual(detect([result('old-sync.service', 300, 'start-limit-hit')], failed={'old-sync.service'}, idle=idle), [])
        [found] = detect([result('old-sync.service', m) for m in (600, 300, 60)], failed={'old-sync.service'}, idle=idle)
        self.assertEqual((found['kind'], found.get('fix')), ('repeated_failures', None))  # something ran it: still a problem
        # the scan leaves it out of the units failed now, so an open "is down" to-do about it closes by itself
        def systemctl(args, **kw):
            if args[:3] == ['systemctl', '--user', 'list-units']:
                return 0, 'old-sync.service loaded failed failed Old sync\nbackup.service loaded failed failed Backup\n'
            return (0, shown) if args[:3] == ['systemctl', '--user', 'show'] else (0, '')
        with mock.patch.object(s, 'supported', return_value=(True, '')), mock.patch.object(s, 'omarchy', return_value=False):
            result_ = s.scan(run=systemctl, now=NOW, which=lambda name: None)
        self.assertEqual(result_['failed'], {'backup.service'})
        self.assertEqual([f['unit'] for f in result_['findings']], ['backup.service'])

    def test_one_off_commands_and_app_scopes_that_exit_are_not_problems(self):
        rows = [result('run-u42.service', m) for m in (50, 40, 30)] + [result('app-Hyprland-editor-1a2b3c4d.scope', m) for m in (50, 40, 30)]
        self.assertEqual(detect(rows, failed={'run-u42.service'}), [])
        [found] = detect([result('app-Hyprland-editor-1a2b3c4d.scope', 30, 'oom-kill')])
        self.assertEqual((found['kind'], found['name']), ('out_of_memory', 'editor'))

    def test_a_one_off_command_that_ran_out_of_memory_is_nobodys_to_do(self):
        for unit in ('run-r1a2b.service', 'run-p410621-i42294937.scope', 'the-machine-command-5d6397.service'):
            self.assertEqual(detect([result(unit, 30, 'oom-kill')]), [], unit)

    def test_timer_failures_with_a_success_between_them_still_need_three_in_a_day(self):
        unit = 'backup.service'
        scheduled = {unit}
        rows = failed_run(unit, 140) + [started(unit, 110)] + failed_run(unit, 80)
        self.assertEqual(detect(rows, failed={unit}, scheduled=scheduled), [])
        [found] = detect(failed_run(unit, 200) + rows, failed={unit}, scheduled=scheduled)
        self.assertEqual((found['kind'], found['count']), ('repeated_failures', 3))
        self.assertEqual(detect([], failed={unit}, scheduled=scheduled), [])  # its failure may be older than the window
        self.assertEqual(detect([result(unit, 90, 'start-limit-hit')], failed={unit}, scheduled=scheduled), [])

    def test_a_crash_dump_counts_but_a_browsers_helpers_and_headless_test_browsers_do_not(self):
        rows = [crash('/usr/bin/examplebrowser', 30, '/usr/bin/examplebrowser --type=renderer'),
                crash('/usr/bin/examplebrowser', 20, '/usr/bin/examplebrowser --headless --remote-debugging-port=0'),
                crash('/usr/bin/notes-app', 600, '/usr/bin/notes-app'), crash('/usr/bin/notes-app', 10, '/usr/bin/notes-app'),
                crash('/usr/bin/other-users-app', 10, '/usr/bin/other-users-app', uid='1001')]
        [found] = detect(rows)
        self.assertEqual((found['kind'], found['name'], found['count'], found['signal'], found['pid']), ('crashed', 'notes-app', 2, 'SIGSEGV', '4242'))

    def test_without_a_command_line_one_crash_stays_quiet(self):
        # coredumpctl's own list has no command line, so a browser helper can't be told apart: two crashes or nothing
        self.assertEqual(detect([crash('/usr/bin/notes-app', 10)]), [])
        self.assertEqual(len(detect([crash('/usr/bin/notes-app', 10), crash('/usr/bin/notes-app', 5)])), 1)

    def test_omarchy_pieces_only_on_omarchy(self):
        rows = [crash('/usr/bin/quickshell', 10, 'quickshell -p /usr/share/omarchy/shell')]
        self.assertEqual(detect(rows, on_omarchy=True)[0]['piece'], 'bar')
        self.assertIsNone(detect(rows)[0]['piece'])
        found = detect([], on_omarchy=True, config_errors=2)
        self.assertEqual([(f['kind'], f['count']) for f in found], [('hyprland_config', 2)])
        self.assertEqual(detect([], config_errors=2), [])

    def test_a_morning_of_test_browsers_and_a_gateway_restart_makes_one_to_do_for_the_owners_own_app(self):
        # the fixture (tests/system_logs_fixture.jsonl, synthetic): 60 crashes of Playwright's headless Chromium and its
        # renderers, Playwright's own builds, a Puppeteer Chrome, a remote-debugging Chromium on a /tmp profile, a CI
        # runner's job, the OpenClaw browser going down with a deliberate Gateway restart, and notes-app crashing 3 times
        text = (ROOT / 'tests' / 'system_logs_fixture.jsonl').read_text()
        rows = s.read_journal(run=lambda *a, **k: (0, text))
        [found] = detect(rows)
        self.assertEqual((found['key'], found['count']), ('crashed:notes-app', 3))
        self.assertEqual((found['first_at'], found['last_at']), (NOW.replace(hour=8, minute=10).isoformat(), NOW.replace(hour=11, minute=30).isoformat()))
        # the Gateway's own failure came from the stop, so it isn't one of its failures either
        self.assertEqual(detect(rows + [result('openclaw-gateway.service', m) for m in (300, 200)]), [found])

    def test_automated_browsers_by_meaning(self):
        self.assertTrue(s.automated('/usr/bin/chromium --headless=new about:blank'))
        self.assertTrue(s.automated('/usr/bin/chromium --type=gpu-process'))
        self.assertTrue(s.automated('/usr/bin/chromium --enable-automation --user-data-dir=/home/o/x'))
        self.assertTrue(s.automated('/usr/bin/chromium --remote-debugging-pipe'))
        self.assertTrue(s.automated(None, '/home/o/.cache/ms-playwright/firefox-1490/firefox/firefox'))  # no command line recorded
        self.assertTrue(s.automated('/usr/bin/node test.js', '/usr/bin/node', 'actions.runner.org-app.box.service'))
        self.assertTrue(s.automated('/opt/google/chrome/chrome --remote-debugging-port=0 --user-data-dir=/tmp/x'))
        # the owner's own browser stays theirs, also with remote debugging on a profile they keep
        self.assertFalse(s.automated('/opt/google/chrome/chrome --profile-directory=Default'))
        self.assertFalse(s.automated('/opt/google/chrome/chrome --remote-debugging-port=9222 --user-data-dir=/home/o/.config/chrome-work'))
        self.assertFalse(s.automated('/usr/bin/headless-notes --open'))  # a word in a name is not a flag

    def test_a_script_crash_is_named_by_its_script_not_its_interpreter(self):
        rows = [crash('/usr/bin/python3.14', 30, '/usr/bin/python3 -u /home/o/apps/backup.py --nightly'),
                crash('/usr/bin/node', 20, 'node --require ./env.js /home/o/apps/server.mjs'),
                crash('/usr/bin/python3.14', 10, '/usr/bin/python3 -m http.server 8000'),
                crash('/usr/bin/bash', 5, 'bash -c "sleep 1"')]
        found = {f['name']: f for f in detect(rows)}
        self.assertEqual(sorted(found), ['backup.py', 'bash', 'http.server', 'server.mjs'])
        self.assertEqual((found['backup.py']['key'], found['backup.py']['program']), ('crashed:backup.py', 'backup.py'))
        self.assertEqual(s.card(found['backup.py'])[0], 'backup.py crashed')
        self.assertEqual(s.script_of('/usr/bin/notes-app --open x.py', '/usr/bin/notes-app'), (None, False))  # not an interpreter
        self.assertEqual(s.script_of('deno run -A main.ts', '/usr/bin/deno'), ('main.ts', False))
        self.assertEqual(s.script_of('node --test', '/usr/bin/node'), (None, True))

    def test_a_program_name_the_kernel_cut_is_shown_whole(self):
        # the kernel keeps 15 bytes of a process's name
        [found] = detect([{**crash('/opt/notes/notes-for-the-desktop', 30, '/opt/notes/notes-for-the-desktop'), 'COREDUMP_COMM': 'notes-for-the-d'}])
        self.assertEqual((found['key'], found['name']), ('crashed:notes-for-the-desktop', 'notes-for-the-desktop'))
        self.assertEqual(s.card(found)[0], 'notes-for-the-desktop crashed')
        self.assertEqual(s.program_name('notes-for-the-d', 'notes-for-the-desktop (deleted)'), 'notes-for-the-desktop')  # updated since
        self.assertEqual(s.program_name('render-thread-1', 'notes-for-the-desktop'), 'render-thread-1')  # a name of its own
        self.assertEqual(s.program_name('notes', 'notes-for-the-desktop'), 'notes')
        self.assertEqual(s.program_name('', 'notes'), 'notes')

    def test_developer_test_and_agent_runs_stay_quiet(self):
        def run(cmdline='/usr/bin/python3 -u scripts/sync.py', exe='/usr/bin/python3.14', **fields):
            row = crash(exe, 10, cmdline)
            row.update({'COREDUMP_CWD': '/home/o/projects/app', **fields})
            return row
        agent = '/user.slice/user-1000.slice/user@1000.service/app.slice/dev-claude-agent.service'
        quiet = [run(COREDUMP_USER_UNIT='dev-claude-agent.service', COREDUMP_CGROUP=agent),  # a coding agent's service ran it
                 run(COREDUMP_CGROUP='/user.slice/user-1000.slice/user@1000.service/app.slice/codex-session-7.scope'),
                 run(COREDUMP_CWD='/tmp/agent-42/checkout'),  # a throwaway checkout
                 run(COREDUMP_CWD='/home/o/.cache/task-9/repo'),
                 run('/tmp/build-1/out/app', '/tmp/build-1/out/app'),  # a program built in a temporary folder
                 run('/usr/bin/python3 -m pytest -x tests', COREDUMP_CWD='/home/o/projects/app'),  # test runners and test files
                 run('/usr/bin/python3 -m unittest discover -s tests'),
                 run('/usr/bin/python3 tests/test_sync.py'),
                 run('node /home/o/projects/app/node_modules/.bin/vitest run', '/usr/bin/node'),
                 run('node --test', '/usr/bin/node'),
                 run('/usr/bin/chromium --type=renderer', '/usr/bin/chromium', COREDUMP_SIGNAL='5')]  # a test's browser helper
        for row in quiet:
            self.assertTrue(s.automated(row['COREDUMP_CMDLINE'], row['COREDUMP_EXE']) or s.dev_run(row), row)
        self.assertEqual(detect(quiet), [])
        # the owner's own programs still count: an app, a script of theirs, The Machine itself, the coding agent itself,
        # and an AppImage (it runs from /tmp/.mount_*)
        kept = [run('/usr/bin/notes-app', '/usr/bin/notes-app', COREDUMP_USER_UNIT='app-Hyprland-notes\\x2dapp-1a2b.scope'),
                run('/usr/bin/python3 /home/o/apps/backup.py'),
                run('/usr/bin/python3 -u assistant.py serve', COREDUMP_USER_UNIT='personal-assistant.service', COREDUMP_CWD='/home/o/the-machine'),
                run('/usr/bin/claude', '/usr/bin/claude', COREDUMP_USER_UNIT='dev-claude-agent.service', COREDUMP_CGROUP=agent),
                run('/tmp/.mount_EditorAbc/editor', '/tmp/.mount_EditorAbc/editor', COREDUMP_CWD='/home/o')]
        self.assertEqual(sorted(f['name'] for f in detect(kept)), ['assistant.py', 'backup.py', 'claude', 'editor', 'notes-app'])

    def test_a_crash_while_its_service_stops_is_expected_but_not_any_other_time(self):
        browser = '/opt/google/chrome/chrome --remote-debugging-port=18800 --user-data-dir=/home/o/.openclaw/browser/openclaw/user-data'
        down = crash('/opt/google/chrome/chrome', 20, browser)
        stop = [{'MESSAGE_ID': s.STOPPING, 'USER_UNIT': 'openclaw-gateway.service', 'at': ago(25)},
                {'MESSAGE_ID': s.STOPPED, 'USER_UNIT': 'openclaw-gateway.service', 'at': ago(21)}]
        self.assertEqual(detect(stop + [down]), [])  # just after the stop: the dump is written a moment later
        self.assertEqual(detect(stop[:1] + [down]), [])  # a stop still going on
        [found] = detect(stop + [down, crash('/opt/google/chrome/chrome', 200, browser)])
        self.assertEqual(found['count'], 1)  # the same browser crashing on its own still counts
        other = [dict(r, USER_UNIT='backup.service') for r in stop]
        self.assertEqual(len(detect(other + [down])), 1)  # another service's stop says nothing about this browser
        own = dict(crash('/usr/bin/sync-tool', 20, '/usr/bin/sync-tool --watch'), COREDUMP_USER_UNIT='sync.service')
        self.assertEqual(detect([dict(r, USER_UNIT='sync.service') for r in stop] + [own]), [])  # it ran in the stopping unit

    def test_repeated_crashes_read_with_their_count_and_time_span(self):
        rows = [crash('/usr/bin/notes-app', m, '/usr/bin/notes-app') for m in (230, 120, 30)]
        [found] = detect(rows)
        with mock.patch('machine.system_logs.local_tz', return_value=dt.timezone.utc), mock.patch('machine.locale_prefs.is_h12', return_value=True):
            title, body, signal = s.card(found)
        self.assertEqual(title, 'notes-app crashed 3 times in a day')
        self.assertTrue(body.startswith('It stopped unexpectedly 3 times between Sat\xa08:10 AM and Sat\xa011:30 AM (SIGSEGV) and left crash reports.'), body)
        self.assertIn('Seen: 3×', signal)
        _, body, _ = s.card(dict(found, count=1))
        self.assertTrue(body.startswith('The program stopped unexpectedly (SIGSEGV) and left a crash report.'), body)

    def test_a_unit_whose_latest_run_went_well_is_not_reported_as_failing(self):
        unit = 'updater.service'
        three = [row for m in (1200, 600, 400) for row in failed_run(unit, m)]
        # three failed runs, then one that finished well: what it does is getting done again
        self.assertEqual(detect(three + [started(unit, 300)]), [])
        self.assertEqual(detect(three + [started(unit, 500), started(unit, 300), started(unit, 100)]), [])
        # the last run failed: reported, with every failed run counted
        [found] = detect(three)
        self.assertEqual((found['kind'], found['count'], found['key']), ('repeated_failures', 3, 'repeated_failures:updater'))
        [found] = detect(three + [started(unit, 500)] + failed_run(unit, 200))
        self.assertEqual((found['kind'], found['count']), ('repeated_failures', 4))
        # a run that went well before the three failed ones changes nothing
        [found] = detect([started(unit, 1300)] + three)
        self.assertEqual((found['kind'], found['count']), ('repeated_failures', 3))
        # a start that ended any other way than done is no good run
        [found] = detect(three + [dict(started(unit, 300), JOB_RESULT='skipped')])
        self.assertEqual(found['kind'], 'repeated_failures')
        # the good run of another unit says nothing about this one
        [found] = detect(three + [started('backup.service', 300)])
        self.assertEqual(found['unit'], unit)

    def test_a_service_that_fails_after_starting_is_not_cleared_by_starting_again(self):
        unit = 'sync-notes.service'
        rows = [row for m in (900, 600, 300) for row in (started(unit, m + 5), result(unit, m))] + [started(unit, 100)]
        [found] = detect(rows)  # it came up and failed later, three times: being up again proves nothing
        self.assertEqual((found['kind'], found['count']), ('repeated_failures', 3))
        # the other kinds keep their own rules: a unit still failed stays reported, one that ran out of memory too
        [found] = detect(failed_run(unit, 600) + [started(unit, 500)] + failed_run(unit, 200), failed={unit})
        self.assertEqual(found['kind'], 'stays_failed')
        oom = [result(unit, 600, 'oom-kill'), result(unit, 400, 'oom-kill'), result(unit, 300, 'oom-kill'), started(unit, 100)]
        self.assertEqual(detect(oom)[0]['kind'], 'out_of_memory')
        # start records alone make no finding and hide no unit that failed before the window
        self.assertEqual(detect([started(unit, 100)]), [])
        self.assertEqual(detect([started(unit, 100)], failed={unit})[0]['kind'], 'stays_failed')

    def test_a_service_that_fixed_itself_brings_no_todo_about_its_past_failures(self):
        unit = 'chat-bridge.service'
        # a network drop: three failures within a minute, then it reconnected and has run for hours
        drop = [row for m in (1020, 1019.7, 1019.4) for row in (result(unit, m), restart(unit, m - 0.1))]
        self.assertEqual(detect(drop, running={unit: ago(1019)}), [])
        # still failing (not up now, or up only since before its last failure): reported as before
        [found] = detect(drop)
        self.assertEqual((found['kind'], found['count'], found['steady']), ('repeated_failures', 3, 1800))
        [found] = detect(drop, running={unit: ago(1100)})
        self.assertEqual(found['kind'], 'repeated_failures')
        # failures spread over the day: up 40 minutes is not long enough when they came hours apart
        spread = [result(unit, m) for m in (600, 300, 60)]
        [found] = detect(spread, running={unit: ago(40)})
        self.assertEqual((found['kind'], found['steady']), ('repeated_failures', 300 * 60))
        self.assertEqual(s.detect(spread, (), NOW + dt.timedelta(hours=5), uid=UID, running={unit: ago(59)}), [])  # up 5 h since
        # one short burst, up again just now: quiet; the next read decides if it fails again
        self.assertEqual(detect([result(unit, m) for m in (12, 11, 10)], running={unit: ago(9)}), [])
        # a restart loop that stopped and stayed up: quiet too
        loop = [restart('sync-notes.service', m) for m in (55, 50, 45, 40, 35)]
        self.assertEqual(detect(loop, running={'sync-notes.service': ago(34)}), [])
        oom = [result(unit, m, 'oom-kill') for m in (300, 200)]
        self.assertEqual(detect(oom, running={unit: ago(100)}), [])  # up again and well since: nothing for the owner to do
        self.assertEqual(detect([*oom, result(unit, 40, 'oom-kill')], running={unit: ago(39)})[0]['kind'], 'out_of_memory')  # it keeps coming back
        self.assertTrue(detect(oom, failed={unit})[0]['down'])

    def test_steady_is_the_longest_gap_between_failures_at_least_healthy(self):
        self.assertEqual(s.steady([ago(3), ago(2), ago(1)]), s.HEALTHY)
        self.assertEqual(s.steady([ago(200), ago(100), ago(90)]), dt.timedelta(minutes=100))
        self.assertFalse(s.fixed_itself([ago(200), ago(100)], ago(50), NOW))  # up 50 minutes, failures 100 apart
        self.assertTrue(s.fixed_itself([ago(200), ago(100)], ago(99), NOW + dt.timedelta(minutes=10)))
        self.assertFalse(s.fixed_itself([], ago(10), NOW))
        self.assertFalse(s.fixed_itself([ago(5)], None, NOW))

    def test_a_start_in_the_last_failures_second_still_needs_enough_uptime(self):
        half_second = dt.timedelta(milliseconds=500)
        times = [ago(200) + half_second, ago(100) + half_second]
        since = ago(100)
        self.assertFalse(s.fixed_itself(times, since - dt.timedelta(seconds=1), NOW))
        self.assertFalse(s.fixed_itself(times, since, NOW - half_second))
        self.assertTrue(s.fixed_itself(times, since, NOW))

    def test_unit_names_read_the_way_the_owner_knows_them(self):
        self.assertEqual(s.unit_name('app-Hyprland-gtk\\x2dlaunch-16f504ee.scope'), 'gtk-launch')
        self.assertEqual(s.unit_name('backup.service'), 'backup')
        self.assertEqual(s.unit_name('wayland-wm@hyprland.desktop.service'), 'wayland-wm@hyprland.desktop')


class Reading(unittest.TestCase):
    def test_it_asks_only_for_systemds_own_records_and_never_a_message(self):
        calls = []

        def run(args, timeout=None, env=None):
            calls.append(args)
            line = {'__REALTIME_TIMESTAMP': str(int(NOW.timestamp() * 1e6)), 'MESSAGE_ID': s.RESULT, 'USER_UNIT': 'backup.service',
                    'UNIT_RESULT': 'exit-code', 'MESSAGE': 'synthetic text that must not be kept'}
            return 0, json.dumps(line) + '\nnot json\n'
        [row] = s.read_journal(run=run)
        args = calls[0]
        self.assertEqual(args[:2], ['journalctl', '--user'])
        self.assertNotIn('sudo', args)
        self.assertIn('-n', args)
        fields = next(a for a in args if a.startswith('--output-fields='))
        self.assertNotIn('MESSAGE,', fields + ',')
        self.assertEqual(sorted(a for a in args if a.startswith('MESSAGE_ID=')), sorted(f'MESSAGE_ID={i}' for i in (s.RESTARTED, s.RESULT, s.COREDUMP, s.STOPPING, s.STOPPED)))
        self.assertNotIn('MESSAGE', row)
        self.assertIsNone(s.read_journal(run=lambda *a, **k: (1, '')))

    def test_the_starts_of_a_unit_that_failed_are_read_and_only_those(self):
        calls = []
        stamp = lambda minutes: str(int(ago(minutes).timestamp() * 1e6))
        fails = [{'__REALTIME_TIMESTAMP': stamp(m), 'MESSAGE_ID': s.RESULT, 'USER_UNIT': 'updater.service', 'UNIT_RESULT': 'exit-code'} for m in (900, 600, 300)]
        fails += [{'__REALTIME_TIMESTAMP': stamp(m), 'MESSAGE_ID': s.START_FAILED, 'USER_UNIT': 'updater.service', 'JOB_RESULT': 'failed'} for m in (900, 600, 300)]
        once = [{'__REALTIME_TIMESTAMP': stamp(50), 'MESSAGE_ID': s.RESULT, 'USER_UNIT': 'backup.service', 'UNIT_RESULT': 'exit-code'}]
        good = [{'__REALTIME_TIMESTAMP': stamp(100), 'MESSAGE_ID': s.STARTED, 'USER_UNIT': 'updater.service', 'JOB_RESULT': 'done',
                 'MESSAGE': 'synthetic text that must not be kept'}]

        def run(args, timeout=None, env=None):
            calls.append(args)
            return 0, '\n'.join(json.dumps(line) for line in (fails[3:] + good if f'MESSAGE_ID={s.STARTED}' in args else fails[:3] + once))
        rows = s.read_journal(run=run)
        rows += s.read_starts(s.failure_times(rows), set(), run=run)
        self.assertEqual(len(calls), 2)
        second = calls[1]
        self.assertEqual(second[:2], ['journalctl', '--user'])
        self.assertIn('-n', second)
        self.assertEqual([a for a in second if a.startswith('USER_UNIT=')], ['USER_UNIT=updater.service'])  # not the unit that failed once
        self.assertEqual(sorted(a for a in second if a.startswith('MESSAGE_ID=')), sorted(f'MESSAGE_ID={i}' for i in (s.STARTED, s.START_FAILED)))
        self.assertNotIn('MESSAGE,', next(a for a in second if a.startswith('--output-fields=')) + ',')
        self.assertTrue(all('MESSAGE' not in row for row in rows))
        self.assertEqual(len(rows), 8)
        self.assertEqual(s.detect(rows, (), NOW, uid=UID), [])  # three failed runs, then a good one
        # no unit failed often enough: nothing more is read; a second read that fails leaves the finding as it was
        calls.clear()
        s.read_starts({'backup.service': [ago(50)]}, set(), run=lambda args, **kw: calls.append(args))
        self.assertEqual(calls, [])
        rows = s._rows('\n'.join(json.dumps(line) for line in fails[:3]))
        rows += s.read_starts(s.failure_times(rows), set(), run=lambda *a, **kw: (1, ''))
        self.assertEqual([f['kind'] for f in s.detect(rows, (), NOW, uid=UID)], ['repeated_failures'])

    def test_only_a_timer_waiting_for_its_next_run_keeps_a_service_from_being_down(self):
        service = 'backup.service'
        self.assertEqual(s.detect([], {service}, NOW)[0]['kind'], 'stays_failed')
        for file_state, dependency, trigger, active, substate, realtime, monotonic, scheduled in (
            ('static', '', 'backup.timer', 'active', 'waiting', '@1794052800', '0', True),
            ('disabled', '', 'backup.timer', 'active', 'waiting', '', '3h 24min', True),
            ('enabled', '', 'backup.timer', 'active', 'waiting', '@1794052800', '0', False),
            ('static', 'default.target', 'backup.timer', 'active', 'waiting', '@1794052800', '0', False),
            ('static', '', 'backup.timer backup.socket', 'active', 'waiting', '@1794052800', '0', False),
            ('static', '', 'backup.timer', 'inactive', 'dead', '', '0', False),
            ('static', '', 'backup.timer', 'active', 'elapsed', '', 'infinity', False),
            ('static', '', 'backup.timer', 'active', 'waiting', '', '0', False),
        ):
            with self.subTest(file_state=file_state, dependency=dependency, trigger=trigger, active=active, substate=substate,
                              realtime=realtime, monotonic=monotonic):
                def run(args, **kw):
                    if args[-1] == service:
                        return 0, f'Id={service}\nUnitFileState={file_state}\nWantedBy={dependency}\nTriggeredBy={trigger}\n'
                    self.assertEqual(args[-1], 'backup.timer')
                    return 0, (f'Id=backup.timer\nActiveState={active}\nSubState={substate}\n'
                               f'NextElapseUSecRealtime={realtime}\nNextElapseUSecMonotonic={monotonic}\n')
                self.assertEqual(s.unit_activation({service}, run), (set(), {service} if scheduled else set()))

    def test_which_troubled_services_are_up_and_since_when(self):
        calls = []
        out = (f'Id=chat-bridge.service\nActiveState=active\nActiveEnterTimestamp=@{int(ago(600).timestamp())}\n\n'
               'Id=backup.service\nActiveState=failed\nActiveEnterTimestamp=@1\n\n'
               'Id=notes.service\nActiveState=active\nActiveEnterTimestamp=Thu 2026-11-05 10:00:00 CET\n')
        run = lambda args, **kw: calls.append(args) or (0, out)
        up = s.running_since({'chat-bridge.service', 'backup.service', 'notes.service'}, run)
        self.assertEqual(up, {'chat-bridge.service': ago(600)})  # a time it can't read never counts as fixed
        self.assertEqual(calls[0][:4], ['systemctl', '--user', 'show', '--timestamp=unix'])
        self.assertEqual(s.running_since(set(), run), {})
        self.assertEqual(len(calls), 1)  # nothing to ask: nothing runs
        self.assertEqual(s.running_since({'chat-bridge.service'}, lambda *a, **k: (1, '')), {})
        # the scan asks only about services that failed or restarted, and settles with what it found
        journal = '\n'.join(json.dumps({'__REALTIME_TIMESTAMP': str(int(at.timestamp() * 1e6)), 'MESSAGE_ID': s.RESULT,
                                        'USER_UNIT': 'chat-bridge.service', 'UNIT_RESULT': 'exit-code'})
                            for at in (ago(602), ago(601), ago(600) + dt.timedelta(milliseconds=500)))
        asked = []

        def system(args, timeout=None, env=None):
            if args[0] == 'journalctl':
                return 0, journal if f'MESSAGE_ID={s.RESULT}' in args else ''
            if args[:3] == ['systemctl', '--user', 'show'] and '--timestamp=unix' in args:
                asked.append(args[-1])
                return 0, out
            return 0, ''
        with mock.patch.object(s, 'supported', return_value=(True, '')), mock.patch.object(s, 'omarchy', return_value=False):
            scanned = s.scan(run=system, now=NOW, which=lambda name: None)
        self.assertEqual(asked, ['chat-bridge.service'])
        self.assertEqual((scanned['findings'], scanned['running']), ([], {'chat-bridge.service': ago(600)}))

    def test_coredumpctl_list_is_read_when_the_journal_has_no_crashes(self):
        listed = [{'pid': 7, 'uid': 1000, 'sig': 6, 'exe': '/usr/bin/notes-app', 'time': int(NOW.timestamp() * 1e6)}]
        rows = s.read_coredumps(run=lambda *a, **k: (0, json.dumps(listed)))
        self.assertEqual((rows[0]['COREDUMP_EXE'], rows[0]['COREDUMP_SIGNAL'], 'COREDUMP_CMDLINE' in rows[0]), ('/usr/bin/notes-app', '6', False))
        self.assertEqual(s.read_coredumps(run=lambda *a, **k: (1, '')), [])

    def test_other_systems_degrade_cleanly_and_nothing_runs(self):
        self.assertEqual(s.supported('darwin')[0], False)
        self.assertEqual(s.supported('win32')[0], False)
        self.assertEqual(s.supported('linux', which=lambda name: None)[0], False)
        with tempfile.TemporaryDirectory() as tmp:
            self.assertEqual(s.supported('linux', which=lambda name: '/usr/bin/' + name, systemd_dir=Path(tmp) / 'none'),
                             (False, 'systemd is not running here'))  # WSL without systemd, a container
            self.assertEqual(s.supported('linux', which=lambda name: '/usr/bin/' + name, systemd_dir=tmp), (True, ''))
        with mock.patch.object(s, 'supported', return_value=(False, 'macOS keeps no systemd journal')):
            ran = []
            self.assertEqual(s.scan(run=lambda *a, **k: ran.append(a) or (0, ''))['findings'], [])
            self.assertEqual(ran, [])


class ToDos(unittest.TestCase):
    def setUp(self):
        tmp = tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        self.store = a.Store(Path(tmp.name) / 'a.sqlite')
        self.config = {'accounts': [GATEWAY]}

    def todos(self):
        with self.store.connect() as db:
            return [dict(r) for r in db.execute('SELECT id, title, body, status, origin FROM suggestions ORDER BY created_at, rowid')]

    def finding(self, kind='repeated_failures', name='backup', **extra):
        return dict({'key': f'{kind}:{name}', 'kind': kind, 'name': name, 'unit': name + '.service', 'count': 3,
                     'last_at': NOW.isoformat()}, **extra)

    def test_a_finding_reads_in_plain_words_with_its_fix_and_no_log_text(self):
        title, body, signal = s.card(self.finding())
        self.assertEqual(title, 'backup failed 3 times in a day')
        self.assertIn('waits for your OK', body)
        # plain words first; the command comes last, so the to-do keeps it under Show more
        self.assertTrue(body.endswith('In a terminal, journalctl --user -u backup.service -n 50 shows why.'), body)
        self.assertLess(body.index('waits for your OK'), body.index('journalctl'))
        self.assertNotIn('systemd', body.split('In a terminal')[0])
        self.assertIn('Unit: backup.service', signal)
        title, body, _ = s.card(self.finding('crashed', 'quickshell', unit=None, program='quickshell', piece='bar', pid='4242', count=1),
                                which=lambda name: '/usr/bin/' + name)
        self.assertEqual(title, 'The bar crashed')
        self.assertIn('omarchy-restart-shell', body)
        self.assertIn('coredumpctl info 4242', body)

    def test_each_problem_comes_once_and_quietly(self):
        self.assertEqual(self.store.system_log_cards(GATEWAY['id'], [self.finding()]), 1)
        self.assertEqual(self.store.system_log_cards(GATEWAY['id'], [self.finding()]), 0)  # the same problem again: still open
        [todo] = self.todos()
        self.assertEqual((todo['title'], todo['origin']), ('backup failed 3 times in a day', 'machine'))
        with self.store.connect() as db:
            event = db.execute("SELECT kind, analyzed_version FROM events WHERE kind='machine.system_log'").fetchone()
        self.assertEqual(tuple(event), ('machine.system_log', 1))  # read already: no review makes another to-do
        self.assertEqual(a.todo_source('machine.system_log'), 'The Machine itself')
        # at most PER_DAY new ones a day, however many problems there are
        more = [self.finding('crashed', f'app{i}', unit=None, program=f'app{i}', pid='1', count=1) for i in range(4)]
        self.assertEqual(self.store.system_log_cards(GATEWAY['id'], more), s.PER_DAY - 1)

    def test_closed_comes_back_only_after_the_quiet_time(self):
        self.store.system_log_cards(GATEWAY['id'], [self.finding()])
        [todo] = self.todos()
        with self.store.connect() as db:
            db.execute("UPDATE suggestions SET status='completed' WHERE id=?", (todo['id'],))
        self.assertEqual(self.store.system_log_cards(GATEWAY['id'], [self.finding()], per_day=10), 0)
        with self.store.connect() as db:
            db.execute("UPDATE events SET ingested_at=?, source_id='syslog:repeated_failures:backup:2026-01-01' WHERE kind='machine.system_log'",
                       ((NOW - s.QUIET - dt.timedelta(days=300)).isoformat(),))
        self.assertEqual(self.store.system_log_cards(GATEWAY['id'], [self.finding()], per_day=10), 1)

    def test_a_source_of_the_machines_own_is_named_as_the_owner_knows_it_never_by_its_unit(self):
        import onboarding
        from machine.setup import service
        from machine.setup import signal_setup
        from machine import services
        signal = {'id': 'personal-signal', 'service': 'signal'}
        self.assertEqual(signal_setup.unit(signal), onboarding.telegram_unit(signal))  # one unit name for both mirrors
        loop = [restart('the-machine-personal-signal.service', m) for m in (55, 45, 30, 20, 10)]
        config = {'accounts': [GATEWAY, signal]}
        [found] = s.named(detect(loop), config)
        self.assertEqual(found['key'], 'crash_loop:the-machine-personal-signal')  # a to-do raised before stays deduped
        title, body, _ = s.card(found)
        self.assertEqual(title, 'Signal keeps restarting')
        self.assertNotIn('journalctl', body)  # the to-do's chat looks into it; no terminal command
        self.assertIn('Ask in this to-do’s chat', body)
        self.assertEqual(s.named(detect(loop), {'accounts': [GATEWAY]})[0]['name'], 'the-machine-personal-signal')  # no account: as before
        # every service a source unit can run for: no unit name or account id reaches the title, for any kind of finding
        for key, row in services.SERVICES.items():
            if not row['name']:
                continue
            account = {'id': f'work-{key}-2', 'service': key}
            unit = service.source_unit(account)
            for kind in ('crash_loop', 'gave_up', 'out_of_memory', 'repeated_failures', 'stays_failed'):
                [finding] = s.named([self.finding(kind=kind, name=s.unit_name(unit), unit=unit)], {'accounts': [account]})
                title = s.card(finding)[0]
                self.assertIn(row['name'], title)
                for technical in (unit, 'the-machine', '.service', account['id']):
                    self.assertNotIn(technical, title, (key, kind))
        [line] = s.doctor(config, scan_logs=lambda: {'supported': True, 'omarchy': False, 'findings': detect(loop)})
        self.assertIn('Signal keeps restarting', line[1])

    def test_the_gateway_source_names_the_machines_own_units_in_its_todos(self):
        class NoJournal:
            def read(self, cursor=None, since=None):
                return []
        signal = {'id': 'personal-signal', 'service': 'signal'}
        loop = [restart('the-machine-personal-signal.service', m) for m in (55, 45, 30, 20, 10)]
        with mock.patch('machine.sources.gateway.GatewayJournal', return_value=NoJournal()):
            a.sync_gateway(self.store, {'accounts': [GATEWAY, signal]}, GATEWAY, scan_logs=lambda: {'supported': True, 'findings': detect(loop)})
        [todo] = self.todos()
        self.assertEqual(todo['title'], 'Signal keeps restarting')
        self.assertNotIn('journalctl', todo['body'])

    def test_the_gateway_source_reads_them_at_most_every_half_hour_and_can_be_off(self):
        class NoJournal:
            def read(self, cursor=None, since=None):
                return []
        scans = []
        scan = lambda: scans.append(1) or {'findings': [self.finding()]}
        with mock.patch('machine.sources.gateway.GatewayJournal', return_value=NoJournal()):
            a.sync_gateway(self.store, {**self.config, 'computer_logs': False}, GATEWAY, scan_logs=scan)
            self.assertEqual(scans, [])
            a.sync_gateway(self.store, self.config, GATEWAY, scan_logs=scan)
            a.sync_gateway(self.store, self.config, GATEWAY, scan_logs=scan)
            self.assertEqual(len(scans), 1)
            self.assertEqual(len(self.todos()), 1)
            a.sync_gateway(self.store, self.config, GATEWAY, NoJournal())  # a test's own source: never the real logs
        self.assertEqual(len(scans), 1)

    def test_a_todo_about_a_unit_that_is_down_closes_itself_once_it_is_not(self):
        # The nightly update's unit failed once, then ran well (or was reset): its "is down" to-do should not linger.
        down = [self.finding('stays_failed', 'the-machine-update'), self.finding('gave_up', 'backup'),
                self.finding('repeated_failures', 'sync')]
        self.assertEqual(self.store.system_log_cards(GATEWAY['id'], down, per_day=10), 3)
        self.assertEqual(self.store.settle_system_log_cards(None), [])  # systemd could not be asked: nothing closes
        self.assertEqual(self.store.settle_system_log_cards({'the-machine-update.service', 'backup.service'}), [])
        closed = self.store.settle_system_log_cards({'backup.service'})
        todos = {t['title']: t for t in self.todos()}
        self.assertEqual(closed, [todos['the-machine-update is down after a failure']['id']])
        self.assertEqual(todos['the-machine-update is down after a failure']['status'], 'completed')
        self.assertEqual(todos['backup stopped after failing to start']['status'], 'pending')
        self.assertEqual(todos['sync failed 3 times in a day']['status'], 'pending')  # about the past day, not about now
        with self.store.connect() as db:
            note = db.execute("SELECT feedback FROM decisions WHERE suggestion_id=?", (closed[0],)).fetchone()[0]
            moves = db.execute('SELECT suggestion_id,from_status,to_status,reason FROM todo_moves').fetchall()
        self.assertIn('no longer down', note)
        self.assertEqual([tuple(m) for m in moves], [(closed[0], 'pending', 'completed', 'over')])
        class NoJournal:
            def read(self, cursor=None, since=None):
                return []
        scan = lambda: {'supported': True, 'findings': [], 'failed': set()}  # the gateway source settles them as it reads
        with mock.patch('machine.sources.gateway.GatewayJournal', return_value=NoJournal()):
            a.sync_gateway(self.store, {**self.config, 'database': str(Path(self.store.path))}, GATEWAY, scan_logs=scan)
        self.assertEqual({t['title']: t['status'] for t in self.todos()}['backup stopped after failing to start'], 'completed')
        self.assertIsNone(s.failed_units(run=lambda *a, **k: (1, ''), unknown=None))
        self.assertEqual(s.failed_units(run=lambda *a, **k: (0, 'backup.service loaded failed failed Backup\n')), {'backup.service'})

    def test_a_down_todo_closes_on_a_sync_before_the_next_journal_scan(self):
        unit = 'backup.service'
        [down] = detect(failed_run(unit, 90), failed={unit})
        self.assertEqual(down['kind'], 'stays_failed')
        stop = self.finding('gave_up', 'sync')
        failed = {unit, stop['unit']}
        scan = mock.Mock(return_value={'supported': True, 'findings': [down, stop], 'failed': failed})
        read_failed = mock.Mock(side_effect=[None, set()])
        journal = mock.Mock()
        journal.read.return_value = []
        with pinned(NOW) as pin, mock.patch.object(s, 'supported', return_value=(True, '')):
            a.sync_gateway(self.store, self.config, GATEWAY, journal, scan, read_failed)
            pin.move(minutes=5)
            a.sync_gateway(self.store, self.config, GATEWAY, journal, scan, read_failed)
            self.assertEqual([t['status'] for t in self.todos()], ['pending', 'pending'])
            pin.move(minutes=5)
            a.sync_gateway(self.store, self.config, GATEWAY, journal, scan, read_failed)
        scan.assert_called_once_with()
        self.assertEqual([t['status'] for t in self.todos()], ['completed', 'completed'])

    def test_timer_job_stays_quiet_after_one_failure_and_closes_after_a_success(self):
        self.store = a.Store(Path(self.store.path).with_name('sealed.sqlite'), protect=True)
        unit = 'backup.service'
        failed = {unit}
        rows = failed_run(unit, 90)

        def run(args, **kw):
            if args[0] == 'journalctl':
                return 0, '\n'.join(json.dumps({**{k: v for k, v in row.items() if k != 'at'},
                                                '__REALTIME_TIMESTAMP': str(int(row['at'].timestamp() * 1e6))})
                                    for row in rows if f"MESSAGE_ID={row['MESSAGE_ID']}" in args and pin.at - s.WINDOW <= row['at'] <= pin.at)
            if args[2] == 'list-units':
                return 0, '\n'.join(f'{name} loaded failed failed' for name in failed)
            if args[-1] == 'backup.timer':
                return 0, 'Id=backup.timer\nActiveState=active\nSubState=waiting\nNextElapseUSecRealtime=@1794052800\n'
            if '--timestamp=unix' in args:  # a oneshot is not running after it finishes
                return 0, f'Id={unit}\nActiveState={"failed" if failed else "inactive"}\n'
            return 0, f'Id={unit}\nUnitFileState=static\nTriggeredBy=backup.timer\n'

        journal = mock.Mock()
        journal.read.return_value = []
        scan = s.scan
        with (pinned(NOW) as pin, mock.patch.object(s, 'supported', return_value=(True, '')),
              mock.patch.object(s, 'omarchy', return_value=False),
              mock.patch('machine.sources.gateway.GatewayJournal', return_value=journal),
              mock.patch.object(s, 'scan', side_effect=lambda **kw: scan(run=run, which=lambda name: None, **kw))):
            a.sync_gateway(self.store, self.config, GATEWAY)
            self.assertEqual(self.todos(), [])
            pin.move(minutes=30)
            rows += failed_run(unit, -30)
            a.sync_gateway(self.store, self.config, GATEWAY)
            [todo] = self.todos()
            self.assertEqual((todo['title'], todo['status']), ('backup failed 2 times in a day', 'pending'))
            pin.move(days=1, minutes=5)  # both failures have aged out while the job waited to run again
            failed.clear()
            a.sync_gateway(self.store, self.config, GATEWAY)
            self.assertEqual(self.todos()[0]['status'], 'pending')  # clearing failed isn't proof of a good run
            pin.move(minutes=30)
            rows += [dict(started(unit, 0), at=pin.at)]
            a.sync_gateway(self.store, self.config, GATEWAY)
            self.assertEqual(self.todos()[0]['status'], 'completed')
            pin.move(minutes=30)
            a.sync_gateway(self.store, self.config, GATEWAY)
            self.assertEqual(len(self.todos()), 1)

    def test_a_todo_about_past_failures_closes_once_the_unit_has_run_fine_since(self):
        real = dt.datetime.now(dt.timezone.utc)
        last = (real - dt.timedelta(hours=2)).replace(microsecond=500_000)
        made = [self.finding('repeated_failures', 'bridge', last_at=last.isoformat(), steady=1800),
                self.finding('crash_loop', 'sync', last_at=last.isoformat()),  # an older to-do: no steady of its own
                self.finding('repeated_failures', 'busy', last_at=last.isoformat(), steady=1800),
                self.finding('repeated_failures', 'spread', last_at=last.isoformat(), steady=4 * 3600)]
        self.assertEqual(self.store.system_log_cards(GATEWAY['id'], made, per_day=10), 4)
        ids = {t['title'].split()[0]: t['id'] for t in self.todos()}
        with self.store.connect() as db:  # the owner is chatting in one of them
            db.execute("INSERT INTO preparations(suggestion_id,decision_id,job_id,status,created_at,updated_at) VALUES(?,?,?,?,?,?)",
                       (ids['busy'], 'd1', 'j1', 'done', real.isoformat(), real.isoformat()))
        up = {u: last + dt.timedelta(minutes=1) for u in ('bridge.service', 'sync.service', 'busy.service', 'spread.service')}
        up['bridge.service'] = last.replace(microsecond=0)  # systemctl reports the start to the second
        self.assertEqual(self.store.settle_system_log_cards(set(), None), [])  # no reading: nothing closes
        self.assertEqual(self.store.settle_system_log_cards(set(), {'bridge.service': real - dt.timedelta(minutes=10)}), [])  # up 10 minutes
        self.assertEqual(self.store.settle_system_log_cards(set(), {'bridge.service': last - dt.timedelta(minutes=1)}), [])  # failed since
        closed = self.store.settle_system_log_cards(set(), up)
        self.assertEqual(sorted(closed), sorted([ids['bridge'], ids['sync']]))
        status = {t['title'].split()[0]: t['status'] for t in self.todos()}
        self.assertEqual(status, {'bridge': 'completed', 'sync': 'completed', 'busy': 'pending', 'spread': 'pending'})
        with self.store.connect() as db:
            note = db.execute("SELECT feedback FROM decisions WHERE suggestion_id=?", (ids['bridge'],)).fetchone()[0]
        self.assertEqual(note, 'Running fine again.')
        # the gateway source passes what the scan found
        class NoJournal:
            def read(self, cursor=None, since=None):
                return []
        with self.store.connect() as db:
            db.execute("UPDATE preparations SET updated_at=? WHERE suggestion_id=?", ((real - dt.timedelta(hours=1)).isoformat(), ids['busy']))
        scan = lambda: {'supported': True, 'findings': [], 'failed': set(), 'running': up}
        with mock.patch('machine.sources.gateway.GatewayJournal', return_value=NoJournal()):
            a.sync_gateway(self.store, self.config, GATEWAY, scan_logs=scan)
        self.assertEqual({t['title'].split()[0]: t['status'] for t in self.todos()}['busy'], 'completed')

    def test_a_bridge_the_nightly_update_could_not_put_in_becomes_one_todo_and_closes_once_in(self):
        from machine import bridge_wait
        data = Path(self.store.path).parent
        waits = data / bridge_wait.NAME
        self.assertFalse(self.store.bridge_wait_card(GATEWAY['id'], data))
        for night in range(bridge_wait.TRIES):
            self.assertFalse(self.store.bridge_wait_card(GATEWAY['id'], data))  # quiet until a few nights failed
            bridge_wait.note(waits, 'abc', failed='admitted work did not settle within 60s', now=f'2026-11-1{night}T04:00:00+00:00')
        self.assertTrue(self.store.bridge_wait_card(GATEWAY['id'], data))
        self.assertFalse(self.store.bridge_wait_card(GATEWAY['id'], data))  # one to-do, not one a night
        [todo] = self.todos()
        self.assertEqual((todo['title'], todo['origin'], todo['status']), ('Finish installing the last update', 'machine', 'pending'))
        for technical in ('systemctl', 'journalctl', 'install.sh', 'drain', 'settle'):
            self.assertNotIn(technical, todo['body'])
        self.store.parked_fix_cards(GATEWAY['id'], [{'sha': 'a' * 40, 'subject': 'A fix of its own', 'changes': False}])
        waits.unlink()  # the bridge is in (installer.write_stamp)
        self.assertFalse(self.store.bridge_wait_card(GATEWAY['id'], data))
        self.assertEqual([t['status'] for t in self.todos()], ['completed', 'pending'])  # a set-aside fix stays open

    def test_a_hosted_machine_brings_no_todos_about_its_server(self):
        # the server and its services are ours to keep running: its own agent tells the team, not the owner
        class NoJournal:
            def read(self, cursor=None, since=None):
                return []
        scans = []
        scan = lambda: scans.append(1) or {'findings': [self.finding(kind='crash_loop', name='openclaw-gateway', unit='openclaw-gateway.service')]}
        with mock.patch('machine.sources.gateway.GatewayJournal', return_value=NoJournal()):
            a.sync_gateway(self.store, {**self.config, 'manage_url': 'https://app.themachine.computer/m/abc'}, GATEWAY, scan_logs=scan)
        self.assertEqual(scans, [])
        self.assertEqual(self.todos(), [])

    def test_doctor_lines_are_scrubbed_like_learnings(self):
        lines = s.doctor_lines({'supported': True, 'omarchy': False, 'findings': [self.finding(name='mail-sam@example.com', unit='mail-sam@example.com.service')]})
        self.assertEqual(len(lines), 1)
        self.assertEqual(lines[0][0], '!')
        self.assertNotIn('sam@example.com', ' '.join(lines[0]))
        self.assertEqual(s.doctor_lines({'supported': False, 'reason': 'macOS keeps no systemd journal', 'omarchy': False, 'findings': []})[0][0], '✓')
        self.assertEqual(s.doctor({'computer_logs': False}, scan_logs=lambda: self.fail('read while off')), [])


class DoIt(unittest.TestCase):
    """Do it runs one safe, known fix after the owner's OK: a failed unit of their own started again (never The
    Machine's own units, never the OpenClaw Gateway) or Omarchy's bar brought back. Nothing runs by itself."""
    def setUp(self):
        tmp = tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        self.store = a.Store(Path(tmp.name) / 'a.sqlite')
        self.which = lambda name: '/usr/bin/' + name

    def test_only_a_failed_unit_of_the_owners_own_and_the_bar_get_a_fix(self):
        old = [result('backup.service', 120 + i) for i in range(3)]
        [found] = detect(old, failed={'backup.service'})
        self.assertEqual(found['fix'], 'restart_unit')
        [found] = detect(old)  # running again now: nothing to start
        self.assertNotIn('fix', found)
        for unit in ('openclaw-gateway.service', 'personal-assistant.service', 'the-machine-update.service'):
            [found] = detect([], failed={unit})
            self.assertEqual(found['kind'], 'stays_failed')
            self.assertNotIn('fix', found)
            self.assertIsNone(s.fix_command({**found, 'fix': 'restart_unit'}, self.which))  # a to-do's metadata can't ask for it either
        loop = [restart('sync.service', i) for i in range(6)]
        self.assertNotIn('fix', detect(loop, failed={'sync.service'})[0])  # it restarts by itself: a restart fixes nothing
        bar = detect([crash('/usr/bin/quickshell', 5, ''), crash('/usr/bin/Hyprland', 5, '')], on_omarchy=True)
        self.assertEqual({f['name']: f.get('fix') for f in bar}, {'quickshell': 'restart_bar', 'Hyprland': None})

    def test_the_to_do_says_what_do_it_runs_and_the_crash_in_plain_words(self):
        finding = {'key': 'crashed:quickshell', 'kind': 'crashed', 'name': 'quickshell', 'program': 'quickshell', 'count': 2,
                   'pid': '4242', 'signal': 'SIGSEGV', 'piece': 'bar', 'fix': 'restart_bar', 'last_at': NOW.isoformat()}
        title, body, signal = s.card(finding, self.which)
        self.assertIn('Do it restarts the bar.', body)
        self.assertTrue(body.endswith('Do it restarts the bar.\n\nIn a terminal, coredumpctl info 4242 shows where it crashed.'), body)
        self.assertNotIn('Do it runs', body)  # said once
        self.assertIn('Crashed (SIGSEGV)', signal)
        self.assertNotIn('Signal:', signal)
        _, body, _ = s.card(finding, which=lambda name: None)  # no Omarchy command here: no Do it, the command to run instead
        self.assertNotIn('Do it restarts', body)

    def test_run_fix_runs_only_that_command_and_never_reads_its_output(self):
        calls = []
        def run(argv, **kw):
            calls.append((argv, kw.get('stdout')))
            return mock.Mock(returncode=0)
        finding = {'kind': 'stays_failed', 'name': 'backup', 'unit': 'backup.service', 'fix': 'restart_unit'}
        ok, text = s.run_fix(finding, run, self.which)
        self.assertTrue(ok)
        self.assertEqual(text, 'Ran systemctl --user restart backup.service. backup is running again.')
        self.assertEqual([c[0] for c in calls], [['systemctl', '--user', 'restart', 'backup.service'],
                                                ['systemctl', '--user', 'is-active', '--quiet', 'backup.service']])
        self.assertTrue(all(out == s.subprocess.DEVNULL for _, out in calls))
        stopped = lambda argv, **kw: mock.Mock(returncode=3 if 'is-active' in argv else 0)
        ok, text = s.run_fix(finding, stopped, self.which)
        self.assertFalse(ok)
        self.assertEqual(text, 'Ran systemctl --user restart backup.service, but backup stopped again. Ask in this to-do’s chat and '
                               'The Machine looks into why.')
        def missing(argv, **kw):
            raise OSError
        self.assertEqual(s.run_fix({'fix': 'restart_bar', 'name': 'quickshell'}, missing, self.which),
                         (False, 'Couldn’t run omarchy-restart-shell on this computer.'))
        calls.clear()
        self.assertFalse(s.run_fix({**finding, 'unit': 'openclaw-gateway.service'}, run, self.which)[0])
        self.assertEqual(calls, [])

    def todo(self, fix='restart_unit'):
        finding = {'key': 'stays_failed:backup', 'kind': 'stays_failed', 'name': 'backup', 'unit': 'backup.service', 'count': 1,
                   'fix': fix, 'last_at': None}
        with self.found_here():
            self.store.system_log_cards(GATEWAY['id'], [finding])
        with self.store.connect() as db:
            return dict(db.execute('SELECT * FROM suggestions').fetchone())

    def views(self, card):
        with self.found_here(), self.store.connect() as db:
            self.store.machine_fix_views(db, [card])
        return card

    @contextlib.contextmanager
    def found_here(self):
        """systemctl and Omarchy's command are on this computer, whatever runs the test (macOS has no systemctl). The
        store calls card and fix_command without `which`, and their default is shutil.which as it was at import, so
        the stand-in is their default here; a `which` passed in still counts."""
        fix_command, card = s.fix_command, s.card
        with mock.patch.object(s, 'fix_command', lambda finding, which=self.which: fix_command(finding, which)), \
                mock.patch.object(s, 'card', lambda finding, which=self.which: card(finding, which)):
            yield

    def job(self, sid):
        with self.store.connect() as db:
            db.execute("UPDATE preparations SET status='starting' WHERE suggestion_id=?", (sid,))
            return dict(db.execute('SELECT * FROM preparations WHERE suggestion_id=?', (sid,)).fetchone())

    def test_do_it_runs_the_fix_and_its_result_lands_in_the_to_do(self):
        card = self.views(self.todo())
        self.assertEqual(card['machine_fix'], 'systemctl --user restart backup.service')
        labels = [b['label'] for block in a.controls(card)['blocks'] for b in block['buttons']]
        self.assertEqual(labels[:3], ['Do it', 'Mark done', 'Snooze'])
        self.store.decide(card['id'], 'accept', '', 'd1', 'dashboard')
        with mock.patch('machine.system_logs.run_fix', return_value=(True, 'Ran systemctl --user restart backup.service. backup is running again.')) as run:
            self.assertTrue(self.store.machine_fix(self.job(card['id'])))
        self.assertEqual(run.call_args[0][0]['unit'], 'backup.service')
        with self.store.connect() as db:
            row = db.execute('SELECT status, body FROM suggestions WHERE id=?', (card['id'],)).fetchone()
        self.assertEqual(row['status'], 'prepared')
        self.assertIn('Do it restarts backup.', row['body'])  # the to-do keeps its text
        self.assertNotIn('Do it runs', row['body'])  # one sentence says what Do it does, not two
        self.assertNotIn('machine_fix', self.views(dict(self.store_card(card['id']))))  # done: Mark done and Snooze

    def store_card(self, sid):
        with self.store.connect() as db:
            return db.execute('SELECT * FROM suggestions WHERE id=?', (sid,)).fetchone()

    def test_a_fix_that_didnt_work_offers_do_it_again_and_a_chat_message_is_an_ai_turn(self):
        card = self.views(self.todo())
        self.store.decide(card['id'], 'accept', '', 'd1', 'dashboard')
        with mock.patch('machine.system_logs.run_fix', return_value=(False, 'systemctl --user restart backup.service didn’t work (exit code 1).')):
            self.store.machine_fix(self.job(card['id']))
        self.assertIn('machine_fix', self.views(dict(self.store_card(card['id']))))
        self.store.decide(card['id'], 'other', 'Why does it fail?', 'chat-1', 'dashboard')
        with mock.patch('machine.system_logs.run_fix') as run:
            self.assertFalse(self.store.machine_fix(self.job(card['id'])))
        run.assert_not_called()

    def test_its_chat_says_do_it_and_reads_no_ai_session(self):
        card = self.views(self.todo())
        self.store.decide(card['id'], 'accept', '', 'd1', 'dashboard')
        with self.store.connect() as db:  # the worker admits it as any run (preparation_runs), then machine_fix takes it
            job = self.job(card['id'])
            db.execute("INSERT INTO preparation_runs(job_id,suggestion_id,session_job_id,status,started_at) VALUES(?,?,?,'starting',?)",
                       (job['job_id'], card['id'], job['session_job_id'] or job['job_id'], NOW.isoformat()))
        with mock.patch('machine.system_logs.run_fix', return_value=(True, 'Ran omarchy-restart-shell. The bar is back.')):
            self.store.machine_fix(job)
        app = object.__new__(a.App)
        app.store, app.config = self.store, {'accounts': []}
        with mock.patch.object(app, 'card_chat_gateway', side_effect=AssertionError('no AI session to read')):
            chat = app.card_chat(card['id'])
        self.assertNotIn('unavailable', chat)
        texts = [i.get('text') for i in chat['items']]
        self.assertIn('Do it', texts)
        self.assertNotIn('Plan it', texts)
        self.assertEqual(texts[-1], 'Ran omarchy-restart-shell. The bar is back.')  # how it went, after the tap

    def test_without_a_safe_fix_no_do_it(self):
        card = self.views(self.todo(fix=None))
        self.assertNotIn('machine_fix', card)

    def taps(self, card):
        return [b['action']['value'].rsplit(':', 1)[1] for block in a.controls(card)['blocks'] for b in block['buttons']]

    def test_a_log_to_do_keeps_not_needed_and_then_never_comes_back(self):
        card = self.views(self.todo())
        self.assertTrue(card['machine_log'])
        self.assertEqual(self.taps(card), ['accept', 'complete', 'snooze', 'reject'])  # Not needed, like every other to-do
        self.assertEqual(self.taps({**card, 'machine_fix': None}), ['complete', 'snooze', 'reject'])  # also without a safe fix
        self.store.decide(card['id'], 'reject', '', 'd1', 'dashboard')
        finding = {'key': 'stays_failed:backup', 'kind': 'stays_failed', 'name': 'backup', 'unit': 'backup.service', 'count': 1, 'last_at': None}
        with self.store.connect() as db:  # long past the quiet time
            db.execute("UPDATE events SET ingested_at=? WHERE kind='machine.system_log'", ((NOW - s.QUIET - dt.timedelta(days=300)).isoformat(),))
        self.assertEqual(self.store.system_log_cards(GATEWAY['id'], [finding], per_day=10), 0)  # the same unit and cause: never again
        other = [dict(finding, key='crash_loop:backup', kind='crash_loop'), dict(finding, key='stays_failed:sync', name='sync', unit='sync.service')]
        self.assertEqual(self.store.system_log_cards(GATEWAY['id'], other, per_day=10), 2)  # another cause or unit still does

    def test_other_machine_notes_keep_only_done_and_snooze(self):
        card = {'id': 'x', 'origin': 'machine', 'owner_step': True, 'status': 'pending', 'title': 'Your update kept 1 of your own files'}
        self.assertEqual(self.taps(card), ['complete', 'snooze'])


if __name__ == '__main__':
    unittest.main()
