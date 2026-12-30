"""machine/upkeep/memory_rebuild.py: OpenClaw's memory rebuild that never ends by itself, and the quiet night for it.
Everything against a temporary OpenClaw folder, log and a fake `openclaw cron`; nothing touches this computer's."""
import datetime as dt
import json
import os
from pathlib import Path
import shutil
import sqlite3
import subprocess
import tempfile
import threading
import time
import unittest
from unittest import mock
from zoneinfo import ZoneInfo

from machine.app.model_pacing import ModelPacingApp
from machine.app.workers import WorkersApp
from machine import openclaw_cli
from machine.upkeep import memory_rebuild

TZ = ZoneInfo('Europe/Brussels')
GEMMA = '/models/hf_ggml-org_embeddinggemma-300M-Q8_0.gguf'


def at(hour, day=14, minute=5):
    return dt.datetime(2026, 11, day, hour, minute, tzinfo=TZ)


class FakeCron:
    """`openclaw cron list|enable|disable` over a few jobs, as OpenClaw answers: `list` hides disabled jobs without
    --all, an unknown id or a system-owned monitor ("heartbeat:" declarationKey) fails the switch. `down` makes the
    Gateway not answer; `refuse` makes every switch exit non-zero, changed or not."""

    def __init__(self, jobs):
        self.jobs = {job['id']: job for job in jobs}
        self.calls, self.down, self.refuse, self.slow, self.busy = [], False, False, False, False

    def __call__(self, command, **kwargs):
        self.calls.append(command[1:])
        if self.down:
            return subprocess.CompletedProcess(command, 1, '', 'gateway closed')
        if command[1:3] == ['cron', 'list']:
            listed = [job for job in self.jobs.values() if job['enabled'] or '--all' in command]
            return subprocess.CompletedProcess(command, 0, json.dumps({'jobs': listed, 'total': len(listed)}), '')
        if command[1:3] in (['cron', 'enable'], ['cron', 'disable']):
            found = self.jobs.get(command[3])
            if not found:
                return subprocess.CompletedProcess(command, 1, '', 'unknown cron job id')
            if str(found.get('declarationKey') or '').startswith('heartbeat:'):
                return subprocess.CompletedProcess(command, 1, '', 'system-owned monitor jobs cannot be edited by cron clients')
            found['enabled'] = command[2] == 'enable'
            return subprocess.CompletedProcess(command, 1 if self.refuse else 0, '{}', '')
        if command[1:4] == ['gateway', 'call', 'memory.search']:
            if self.slow:
                raise subprocess.TimeoutExpired(command, kwargs.get('timeout'))
            if self.busy:  # another `openclaw` command held the slot: never asked
                raise openclaw_cli.SlotBusy('openclaw', 0)
            return subprocess.CompletedProcess(command, 0, json.dumps({'results': [{'snippet': 'private note'}]}), '')
        return subprocess.CompletedProcess(command, 1, '', 'unknown')

    def enabled(self):
        return sorted(job_id for job_id, job in self.jobs.items() if job['enabled'])


def job(job_id, kind, enabled=True):
    return {'id': job_id, 'enabled': enabled, 'payload': {'kind': kind}}


class MemoryRebuildTest(unittest.TestCase):
    def setUp(self):
        self.tmp = Path(tempfile.mkdtemp(prefix='machine-memory-rebuild-'))
        self.addCleanup(shutil.rmtree, self.tmp, True)
        self.state = self.tmp / 'openclaw'
        self.agent = self.state / 'agents' / 'main' / 'agent'
        self.agent.mkdir(parents=True)
        self.data = self.tmp / 'data'
        self.data.mkdir()
        self.logs = self.tmp / 'logs'
        self.logs.mkdir()
        env = mock.patch.dict(os.environ, {'ASSISTANT_OPENCLAW_LOG_DIR': str(self.logs)})
        env.start()
        self.addCleanup(env.stop)
        wait = mock.patch.object(memory_rebuild, 'SEEN_SECONDS', 0)
        wait.start()
        self.addCleanup(wait.stop)
        self.settings = {'memory': {'search': {'provider': 'local'}}}
        self.save_meta(0)
        self.cron = FakeCron([job('beat', 'heartbeat'), job('brief', 'agentTurn'), job('backup', 'command'),
                              job('sync', 'script'), job('old', 'agentTurn', enabled=False)])

    def save_meta(self, version, model=GEMMA, provider='local', chunking=6):
        with sqlite3.connect(self.agent / 'openclaw-agent.sqlite') as db:
            db.execute('CREATE TABLE IF NOT EXISTS memory_index_meta (key TEXT PRIMARY KEY, value TEXT NOT NULL)')
            db.execute('INSERT OR REPLACE INTO memory_index_meta VALUES (?, ?)', ('memory_index_meta_v1', json.dumps(
                {'provider': provider, 'model': model, 'embeddingInputFormatVersion': version, 'chunkingVersion': chunking})))
            db.execute('INSERT OR REPLACE INTO memory_index_meta VALUES (?, ?)', ('memory_vector_rebuild_v1', 'clean'))

    def log(self, day, *times):
        lines = [json.dumps({'0': '{"subsystem":"memory"}', '1': 'memory sync failed (watch): MemoryBackgroundRebuildInterruptedError: '
                             'Memory background rebuild interrupted by foreground activity', 'time': t}) for t in times]
        lines.append(json.dumps({'0': '{"subsystem":"gateway"}', '1': 'ready', 'time': times[0] if times else f'{day}T00:00:00.000+01:00'}))
        with open(self.logs / f'openclaw-{day}.log', 'a') as out:
            out.write('\n'.join(lines) + '\n')

    def rebuilding(self, when):
        """OpenClaw writing its rebuild's copy at `when`."""
        shadow = self.agent / 'openclaw-agent.sqlite.memory-reindex-8762fa68-b86f-4bd0-a19b-7e1a4dae71d1'
        shadow.write_text('')
        os.utime(shadow, (when.timestamp(),) * 2)
        return shadow

    def step(self, local_now, hours=memory_rebuild.WINDOW):
        return memory_rebuild.step(self.data, 'openclaw', self.settings, self.state, local_now.timestamp(), local_now, hours, self.cron)

    def test_stuck_on_an_older_input_format_or_on_tries_cut_off(self):
        now = at(8).timestamp()
        self.assertEqual(memory_rebuild.stuck(self.settings, [self.agent], now), {'format_behind': True, 'interrupted': 0})
        self.save_meta(1)
        self.assertIsNone(memory_rebuild.stuck(self.settings, [self.agent], now))
        self.log('2026-11-13', '2026-11-13T04:15:58.249+01:00', '2026-11-13T09:33:32.282+01:00', '2026-11-13T22:45:45.599+01:00')
        self.log('2026-11-14', '2026-11-14T03:51:46.001+01:00', '2026-11-14T07:58:13.608+01:00')
        found = memory_rebuild.stuck(self.settings, [self.agent], now)
        self.assertEqual(found, {'format_behind': False, 'interrupted': 4})  # the day before: only the last 24 hours count
        self.assertIsNone(memory_rebuild.stuck(self.settings, [self.agent], at(8, day=16).timestamp()))
        self.assertIsNone(memory_rebuild.stuck({'memory': {'search': {'provider': 'openai'}}}, [self.agent], now))  # remote: not hours
        self.save_meta(0, model='nomic-embed-text')  # a model whose format did not change
        self.assertIsNone(memory_rebuild.stuck(self.settings, [self.agent], at(8, day=16).timestamp()))
        self.assertEqual(memory_rebuild.agent_dirs({'agents': {'list': [{'agentDir': str(self.tmp / 'x')}]}}, self.state),
                         [self.agent, self.tmp / 'x'])

    def test_chunks_older_than_this_openclaw_makes_count_as_behind(self):
        now = at(8).timestamp()
        touched = lambda version: {**self.settings, 'meta': {'lastTouchedVersion': version}}
        behind = {'format_behind': True, 'interrupted': 0}
        self.save_meta(1)
        for version, expected in (('2026.11.10', None), ('2026.11.33', behind), ('2026.12.14', behind), ('', None), (None, None)):
            self.assertEqual(memory_rebuild.stuck(touched(version), [self.agent], now), expected, version)
        self.assertIsNone(memory_rebuild.stuck({**self.settings, 'meta': 'x'}, [self.agent], now))
        self.save_meta(0, model='nomic-embed-text')  # every model's chunks, not only embeddinggemma's
        self.assertEqual(memory_rebuild.stuck(touched('2026.11.33'), [self.agent], now), behind)
        self.assertEqual(memory_rebuild.behind_agents(touched('2026.11.33'), self.state), ['main'])
        self.save_meta(1, provider='openai')  # a remote model: not hours
        self.assertIsNone(memory_rebuild.stuck(touched('2026.11.33'), [self.agent], now))
        self.save_meta(1, chunking=7)
        self.assertIsNone(memory_rebuild.stuck(touched('2026.11.33'), [self.agent], now))

    def test_the_window_stays_open_until_the_chunks_are_new(self):
        self.settings['meta'] = {'lastTouchedVersion': '2026.11.33'}
        self.save_meta(1)
        self.assertEqual(self.step(at(23)), 'opened')
        self.rebuilding(at(23, minute=10))
        self.assertEqual(self.step(at(23, minute=11)), 'open')
        self.assertEqual(self.step(at(23, minute=30)), 'open')  # its copy is quiet, the saved index still has the old chunks
        self.save_meta(1, chunking=7)
        self.assertEqual(self.step(at(23, minute=40)), 'done')

    def test_a_log_file_openclaw_json_names_is_read(self):
        path = self.tmp / 'gateway.log'
        path.write_text(json.dumps({'1': 'MemoryBackgroundRebuildInterruptedError', 'time': '2026-11-14T07:00:00+01:00'}) + '\nnot json MemoryBackgroundRebuildInterruptedError\n')
        settings = {**self.settings, 'logging': {'file': str(path)}}
        self.assertEqual(memory_rebuild.log_files(settings, dt.date(2026, 11, 14)), [path])
        self.assertEqual(memory_rebuild.interruptions([path], at(0).timestamp()), 1)  # a line without its time is not counted

    def test_tries_cut_off_on_another_gateway_sharing_the_log_do_not_count(self):
        def copy_line(folder, time):
            return json.dumps({'0': '{"subsystem":"sqlite/transaction"}', 'time': time,
                               '1': {'database': f'{folder}/openclaw-agent.sqlite.memory-reindex-0d4c'}})
        def cut(time):
            return json.dumps({'1': 'memory sync failed (watch): MemoryBackgroundRebuildInterruptedError', 'time': f'2026-11-14T{time}+01:00'})
        other = self.tmp / 'eval' / 'agents' / 'main' / 'agent'
        lines = [copy_line(self.agent, '2026-11-14T01:00:00+01:00'), cut('01:30:00'), cut('02:00:00'),
                 copy_line(other, '2026-11-14T03:00:00+01:00'), cut('03:30:00'), cut('04:00:00'), cut('04:30:00')]
        (self.logs / 'openclaw-2026-11-14.log').write_text('\n'.join(lines) + '\n')
        paths = memory_rebuild.log_files(self.settings, dt.date(2026, 11, 14))
        self.assertEqual(memory_rebuild.interruptions(paths, at(0).timestamp()), 5)
        self.assertEqual(memory_rebuild.interruptions(paths, at(0).timestamp(), [self.agent]), 2)  # after the eval's copy: not ours
        self.save_meta(1)
        self.assertIsNone(memory_rebuild.stuck(self.settings, [self.agent], at(8).timestamp()))  # 2: not stuck
        # a log only this Machine's Gateway writes: every try counts, whether a copy was named or not
        (self.logs / 'openclaw-2026-11-14.log').write_text('\n'.join(lines[:3] + lines[4:]) + '\n')
        self.assertEqual(memory_rebuild.interruptions(paths, at(0).timestamp(), [self.agent]), 5)

    def test_a_stuck_rebuild_gets_one_quiet_night(self):
        self.assertIsNone(self.step(at(22, minute=50)))  # not yet
        self.assertEqual(self.step(at(23, minute=0)), 'opened')
        self.assertEqual(self.cron.enabled(), ['backup', 'beat', 'brief', 'sync'])  # no rebuild runs yet: nobody's work waits
        self.assertIsNone(memory_rebuild.holding(self.data, at(23, minute=1).timestamp()))
        self.rebuilding(at(23, minute=9))
        self.assertEqual(self.step(at(23, minute=10)), 'open')
        self.assertEqual(self.cron.enabled(), ['backup', 'sync'])  # now the heartbeat and the job's turns are off; scripts and commands run
        held = memory_rebuild.holding(self.data, at(23, minute=30).timestamp())
        self.assertEqual(held['until'], at(7, day=15, minute=0).timestamp())
        # it goes on: still open, also once the saved index is past the format
        shadow = self.agent / 'openclaw-agent.sqlite.memory-reindex-8762fa68-b86f-4bd0-a19b-7e1a4dae71d1'
        shadow.write_text('')
        os.utime(shadow, (at(3, day=15).timestamp(),) * 2)
        self.save_meta(1)
        self.assertEqual(self.step(at(3, day=15, minute=1)), 'open')
        shadow.unlink()  # OpenClaw published the rebuilt index and removed its copy
        self.assertEqual(self.step(at(3, day=15, minute=11)), 'done')
        self.assertEqual(self.cron.enabled(), ['backup', 'beat', 'brief', 'sync'])  # every job it turned off is on again
        self.assertFalse(self.cron.jobs['old']['enabled'])  # one the owner had off stays off
        self.assertIsNone(memory_rebuild.holding(self.data, at(3, day=15, minute=12).timestamp()))
        self.assertIsNone(self.step(at(23, day=15)))  # done: not stuck any more, no window the next night

    def test_the_window_ends_at_its_hour_and_opens_once_a_night(self):
        self.assertEqual(self.step(at(23)), 'opened')
        self.rebuilding(at(23, minute=20))
        self.assertEqual(self.step(at(23, minute=21)), 'open')
        self.rebuilding(at(6, day=15, minute=54))
        self.assertEqual(self.step(at(6, day=15, minute=55)), 'open')  # still in the old format, nothing published
        self.assertEqual(self.step(at(7, day=15, minute=0)), 'ended')
        self.assertEqual(self.cron.enabled(), ['backup', 'beat', 'brief', 'sync'])
        self.assertIsNone(memory_rebuild.holding(self.data, at(7, day=15, minute=1).timestamp()))
        self.assertEqual(memory_rebuild.read_state(self.data)['outcome'], 'ended')
        self.assertEqual(self.step(at(23, day=15, minute=0)), 'opened')  # the next night tries again
        self.assertEqual(memory_rebuild.read_state(self.data)['night'], '2026-11-15')
        self.assertEqual(self.step(at(23, day=15, minute=20), hours=None), 'ended')  # ended early
        self.assertIsNone(self.step(at(23, day=15, minute=30)))  # once a night

    def test_jobs_that_did_not_turn_on_again_are_retried_and_nothing_opens_without_the_gateway(self):
        self.held()
        self.cron.down = True
        self.assertEqual(self.step(at(7, day=15)), 'ended')
        self.assertEqual(sorted(memory_rebuild.read_state(self.data)['jobs']), ['beat', 'brief'])
        self.assertIsNone(memory_rebuild.holding(self.data, at(7, day=15, minute=1).timestamp()))  # holds nothing meanwhile
        self.cron.down = False
        self.assertEqual(self.step(at(7, day=15, minute=10)), 'closing')
        self.assertEqual(self.cron.enabled(), ['backup', 'beat', 'brief', 'sync'])
        self.assertEqual(memory_rebuild.read_state(self.data)['jobs'], [])
        (self.data / memory_rebuild.STATE).unlink()
        self.cron.down = True
        self.assertIsNone(self.step(at(23, day=15)))
        self.assertFalse((self.data / memory_rebuild.STATE).exists())

    def test_opening_skips_while_openclaw_is_busy_and_turning_jobs_on_again_waits_its_turn(self):
        """machine/openclaw_cli.py: opening a window is background work (skipped while another `openclaw` command runs,
        tried again on the next step); turning the owner's jobs on again is not, so it waits for the slot."""
        gate = threading.BoundedSemaphore(1)
        with mock.patch.object(openclaw_cli, '_free', gate), mock.patch.object(openclaw_cli, '_run', self.cron):
            def step(local_now, hours=memory_rebuild.WINDOW):  # the gates of the running app, not a stand-in
                return memory_rebuild.step(self.data, 'openclaw', self.settings, self.state, local_now.timestamp(), local_now, hours)
            gate.acquire()  # another command holds the only slot
            self.assertIsNone(step(at(23, minute=0)))
            self.assertEqual((self.cron.calls, self.cron.enabled()), ([], ['backup', 'beat', 'brief', 'sync']))
            gate.release()
            self.rebuilding(at(23, minute=9))
            self.assertEqual(step(at(23, minute=10)), 'opened')  # the next step, within the hour
            self.assertEqual(self.cron.enabled(), ['backup', 'sync'])
            gate.acquire()
            threading.Timer(0.2, gate.release).start()  # the other command ends in a moment
            self.assertEqual(step(at(7, day=15)), 'ended')
            self.assertEqual(self.cron.enabled(), ['backup', 'beat', 'brief', 'sync'])  # on again: it waited
            self.assertEqual(memory_rebuild.read_state(self.data)['jobs'], [])

    def test_opening_asks_the_gateway_for_one_search_that_starts_the_rebuild(self):
        with self.assertLogs('personal-assistant', 'INFO') as logs:
            self.assertEqual(self.step(at(23, minute=0)), 'opened')
        searches = [call for call in self.cron.calls if call[:2] == ['gateway', 'call']]
        self.assertEqual(len(searches), 1)  # through the running Gateway only, never `openclaw memory ...` on the index
        self.assertEqual(json.loads(searches[0][searches[0].index('--params') + 1])['agentId'], 'main')
        state = memory_rebuild.read_state(self.data)
        self.assertEqual(state['started'], {'main': 'answered'})
        self.assertNotIn('private note', json.dumps(state) + ''.join(logs.output))  # results are thrown away
        self.assertEqual(self.step(at(23, minute=10)), 'open')
        self.assertEqual(len([call for call in self.cron.calls if call[:2] == ['gateway', 'call']]), 1)  # once

    def test_a_search_still_rebuilding_after_its_wait_is_no_answer_and_the_window_decides(self):
        self.cron.slow = True
        self.assertEqual(self.step(at(23, minute=0)), 'opened')
        self.assertEqual(memory_rebuild.read_state(self.data)['started'], {'main': 'no answer'})
        self.rebuilding(at(23, minute=9))
        self.assertEqual(self.step(at(23, minute=10)), 'open')
        self.assertEqual(self.step(at(23, minute=39)), 'open')  # it started: the window stays

    def test_a_start_that_found_openclaw_busy_is_asked_again_within_the_window(self):
        """machine/openclaw_cli.py: the search that starts the rebuild is background work. When another `openclaw` command
        held the slot it was never asked: not 'failed' for the night, the open window asks again on its next steps, and
        its half hour for a rebuild to show counts from when it was asked."""
        self.cron.busy = True
        self.assertEqual(self.step(at(23, minute=0)), 'opened')
        self.assertEqual(memory_rebuild.read_state(self.data)['started'], {'main': 'busy'})
        self.assertEqual(self.step(at(23, minute=10)), 'open')
        self.assertEqual(self.step(at(23, minute=40)), 'open')  # still busy: no 'no rebuild' while it was never asked
        self.cron.busy = False
        self.assertEqual(self.step(at(23, minute=50)), 'open')
        state = memory_rebuild.read_state(self.data)
        self.assertEqual((state['started'], state['asked']), ({'main': 'answered'}, at(23, minute=50).timestamp()))
        self.assertEqual(len([call for call in self.cron.calls if call[:2] == ['gateway', 'call']]), 4)
        self.assertEqual(self.step(at(0, minute=10, day=15)), 'open')  # half an hour from the ask, not from the opening
        self.assertEqual(self.step(at(0, minute=20, day=15)), 'no rebuild')

    def test_no_search_when_the_index_is_in_its_format(self):
        self.save_meta(1)
        self.log('2026-11-14', '2026-11-14T03:51:46.001+01:00', '2026-11-14T07:58:13.608+01:00', '2026-11-14T09:00:00.000+01:00')
        self.assertEqual(self.step(at(23, minute=0)), 'opened')  # stuck on tries cut off, not on the format
        self.assertNotIn('started', memory_rebuild.read_state(self.data))
        self.assertFalse([call for call in self.cron.calls if call[:2] == ['gateway', 'call']])

    def test_a_window_no_rebuild_starts_in_closes_after_half_an_hour(self):
        self.assertEqual(self.step(at(23, minute=0)), 'opened')
        self.assertEqual(self.step(at(23, minute=20)), 'open')
        self.assertEqual(self.step(at(23, minute=30)), 'no rebuild')
        self.assertEqual(self.cron.enabled(), ['backup', 'beat', 'brief', 'sync'])
        self.assertIsNone(memory_rebuild.holding(self.data, at(23, minute=31).timestamp()))  # reviews and turns go again
        self.assertEqual(memory_rebuild.read_state(self.data)['outcome'], 'no rebuild')
        self.assertIsNone(self.step(at(23, minute=40)))  # once a night

    def test_a_rebuild_seen_keeps_the_window_open_between_its_writes(self):
        self.assertEqual(self.step(at(23, minute=0)), 'opened')
        self.rebuilding(at(23, minute=9))
        self.assertEqual(self.step(at(23, minute=10)), 'open')
        self.assertEqual(memory_rebuild.read_state(self.data)['rebuild_seen'], at(23, minute=10).timestamp())
        self.assertEqual(self.cron.enabled(), ['backup', 'sync'])
        self.assertEqual(self.step(at(23, minute=35)), 'open')  # cut off and not restarted yet: the window stays open
        self.assertEqual(self.step(at(23, minute=40)), 'no rebuild')  # it stopped for good: the jobs don't stay off all night for it
        self.assertEqual(self.cron.enabled(), ['backup', 'beat', 'brief', 'sync'])

    def held(self):
        """A window with a rebuild running in it, so the turns are off."""
        self.rebuilding(at(23))
        self.assertEqual(self.step(at(23)), 'opened')
        self.assertEqual(self.cron.enabled(), [name for name in ('backup', 'monitor', 'sync') if name in self.cron.jobs])

    def test_no_job_is_touched_on_a_night_without_a_rebuild(self):
        for minute in (0, 10, 20, 30, 40):
            self.step(at(23, minute=minute))
        self.assertEqual(memory_rebuild.read_state(self.data)['outcome'], 'no rebuild')
        self.assertFalse([call for call in self.cron.calls if call[1] in ('enable', 'disable')])

    def test_a_crash_halfway_never_leaves_a_job_off(self):
        self.rebuilding(at(23))
        whole = self.cron.__call__

        def dies(command, **kwargs):
            if command[1:3] == ['cron', 'disable'] and not self.cron.jobs['beat']['enabled']:
                raise KeyboardInterrupt  # the app ends after the first job went off
            return whole(command, **kwargs)
        with self.assertRaises(KeyboardInterrupt):
            memory_rebuild.step(self.data, 'openclaw', self.settings, self.state, at(23).timestamp(), at(23), run=dies)
        self.assertEqual(self.cron.enabled(), ['backup', 'brief', 'sync'])
        self.assertEqual(self.step(at(9, day=15)), 'ended')  # the app is back, after the night
        self.assertEqual(self.cron.enabled(), ['backup', 'beat', 'brief', 'sync'])

    def test_a_window_from_the_version_before_is_closed_with_its_jobs(self):
        self.cron.jobs['beat']['enabled'] = False
        memory_rebuild.write_state(self.data, {'opened': at(23).timestamp(), 'until': at(7, day=15, minute=0).timestamp(), 'night': '2026-11-14', 'jobs': ['beat']})
        self.assertTrue(memory_rebuild.holding(self.data, at(23, minute=5).timestamp()))
        self.rebuilding(at(23, minute=9))
        self.assertEqual(self.step(at(23, minute=10)), 'open')
        self.assertEqual(memory_rebuild.read_state(self.data)['jobs'], ['beat', 'brief'])
        self.assertEqual(self.step(at(7, day=15)), 'ended')
        self.assertEqual(self.cron.enabled(), ['backup', 'beat', 'brief', 'sync'])

    def test_openclaws_own_heartbeat_monitor_is_left_alone(self):
        self.cron.jobs['monitor'] = {**job('monitor', 'heartbeat'), 'declarationKey': 'heartbeat:main'}
        self.held()
        self.assertNotIn('monitor', memory_rebuild.read_state(self.data)['jobs'])
        self.assertNotIn(['cron', 'disable', 'monitor'], self.cron.calls)
        self.assertEqual(self.step(at(7, day=15)), 'ended')
        self.assertEqual(memory_rebuild.read_state(self.data)['jobs'], [])

    def test_a_job_already_on_again_or_gone_counts_as_done(self):
        # the window from before this fix: it listed the heartbeat monitor, whose switch always fails
        self.cron.jobs['monitor'] = {**job('monitor', 'heartbeat'), 'declarationKey': 'heartbeat:main'}
        memory_rebuild.write_state(self.data, {'opened': at(23).timestamp(), 'until': at(7, day=15, minute=0).timestamp(),
                                               'night': '2026-11-14', 'closed': at(7, day=15).timestamp(),
                                               'outcome': 'ended', 'jobs': ['monitor', 'deleted']})
        self.assertEqual(self.step(at(9, day=15)), 'closing')
        self.assertEqual(memory_rebuild.read_state(self.data)['jobs'], [])
        self.assertIsNone(self.step(at(9, day=15, minute=10)))  # nothing left to do: no more looks, no more log lines
        # a switch that exits non-zero but did take is done too; a disabled job is not taken for a gone one
        self.cron.refuse = True
        self.assertEqual(memory_rebuild.switch_jobs('openclaw', ['brief', 'nope'], False, self.cron), [])
        self.assertFalse(self.cron.jobs['brief']['enabled'])
        self.cron.jobs['brief']['declarationKey'] = 'heartbeat:other'  # can't be switched any more, and is still off
        self.assertEqual(memory_rebuild.switch_jobs('openclaw', ['brief'], True, self.cron), ['brief'])

    def test_it_gives_up_after_a_few_tries_and_logs_once(self):
        self.held()
        self.cron.jobs['brief']['declarationKey'] = 'heartbeat:other'  # stays off whatever it tries
        with self.assertLogs('personal-assistant', 'INFO') as logs:
            self.assertEqual(self.step(at(7, day=15)), 'ended')
            for n in range(1, 6 * 40):  # every ten minutes for more than a day
                self.step(at(7, day=15) + dt.timedelta(minutes=10 * n), hours=None)
        lines = [record.getMessage() for record in logs.records]
        self.assertEqual(sum('jobs_left=1' in line and 'closing' in line for line in lines), memory_rebuild.CLOSE_MOST - 1)
        self.assertEqual(sum('gave up' in line for line in lines), 1)
        state = memory_rebuild.read_state(self.data)
        self.assertEqual((state['jobs'], state['not_on'], state['tries']), ([], ['brief'], memory_rebuild.CLOSE_MOST))
        self.assertEqual(state['closed'], at(7, day=15).timestamp())  # when it closed, not the last try
        self.assertEqual(self.cron.enabled(), ['backup', 'beat', 'sync'])

    def test_turned_off_it_closes_an_open_window_and_never_opens_one(self):
        self.held()
        self.assertEqual(self.step(at(23, minute=30), hours=None), 'ended')
        self.assertEqual(self.cron.enabled(), ['backup', 'beat', 'brief', 'sync'])
        (self.data / memory_rebuild.STATE).unlink()
        self.assertIsNone(self.step(at(23, day=15), hours=None))
        self.assertEqual(memory_rebuild.window_bounds(at(1), (1, 6))[1], at(6, minute=0))

    def test_only_background_turns_wait_while_it_is_open(self):
        class App(ModelPacingApp, WorkersApp):
            pass
        app = App.__new__(App)
        app.config = {'review_worker': {'enabled': True}}
        app.store = mock.Mock(path=str(self.data / 'assistant.sqlite'))
        app.model_usage, app.usage_limit, app.pacing = None, None, None
        with mock.patch.object(App, 'fallback_covers', return_value=None):
            self.assertIsNone(app.background_pause(job='review'))
            memory_rebuild.write_state(self.data, {'opened': time.time(), 'until': time.time() + 3600, 'jobs': []})
            self.assertIsNone(app.background_pause(job='review', signals=True))  # no rebuild runs in it
            memory_rebuild.write_state(self.data, {'opened': time.time(), 'held': time.time(), 'until': time.time() + 3600, 'jobs': []})
            held = app.background_pause(job='review', signals=True)
            self.assertEqual((held['window'], held['limited']), ('memory', False))
            self.assertIsNone(app.background_pause(owner=True))  # the owner's own turns go
            app.review_paused = held
            self.assertIsNone(app.review_pause())  # no budget banner for it
        self.assertEqual(App.memory_rebuild_hours(app), (23, 7))
        app.config['memory_rebuild_hours'] = False
        self.assertIsNone(App.memory_rebuild_hours(app))
        app.config['memory_rebuild_hours'] = [1, 6]
        self.assertEqual(App.memory_rebuild_hours(app), (1, 6))


if __name__ == '__main__':
    unittest.main()
