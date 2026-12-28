"""OpenClaw commands and graph children share a few slots. The owner waits within the command's timeout and goes
first; background work skips while the slots are busy. The app places that take a run argument default to the gate.
tests/test_architecture.py (OpenclawCommands) checks that every app launch uses the gate. No OpenClaw: fake commands."""
import inspect
import subprocess
import sys
import threading
import time
import unittest
from pathlib import Path
from unittest.mock import Mock, patch

from machine.graph import apart as graph_apart
from machine import steps_apart
from machine.shared_graph import apart as shared_graph_apart
from machine import child_oom, openclaw_cli
from machine.store import graph_history


class Slots(unittest.TestCase):
    def test_one_per_4_gb(self):
        self.assertEqual([openclaw_cli.slots(gb * 1_000_000_000) for gb in (2, 3.8, 4, 7.8, 16, 64)], [1, 1, 1, 2, 4, 4])
        self.assertEqual(openclaw_cli.slots(0), openclaw_cli.MAX_SLOTS)  # unknown: as before, nearly no limit

    def test_never_more_than_the_slots_at_once(self):
        running, most, lock, two = [0], [0], threading.Lock(), threading.Event()

        def fake(args, **kw):
            with lock:
                running[0] += 1
                most[0] = max(most[0], running[0])
                if running[0] == 2:
                    two.set()
            two.wait(20)  # the first until the second is there too, however late its thread starts
            time.sleep(0.05)
            with lock:
                running[0] -= 1
            return subprocess.CompletedProcess(args, 0, '{}', '')
        with patch.object(openclaw_cli, '_free', threading.BoundedSemaphore(2)), patch.object(openclaw_cli.subprocess, 'run', fake):
            threads = [threading.Thread(target=openclaw_cli.run, args=(['openclaw', 'models', 'status'],), kwargs={'timeout': 30})
                       for _ in range(6)]
            for t in threads:
                t.start()
            for t in threads:
                t.join()
        self.assertEqual(most[0], 2)

    def test_the_wait_counts_against_the_timeout(self):
        gate, seen = threading.BoundedSemaphore(1), []
        fake = lambda args, **kw: seen.append(kw['timeout']) or subprocess.CompletedProcess(args, 0, '', '')
        with patch.object(openclaw_cli, '_free', gate), patch.object(openclaw_cli.subprocess, 'run', fake):
            with openclaw_cli.slot(10, clock=iter([100.0]).__next__) as left:
                self.assertEqual(left, 10)  # a free slot: all its time
            gate.acquire()  # another command holds the only slot, and lets go of it in a moment
            threading.Timer(0.05, gate.release).start()
            with openclaw_cli.slot(10, clock=iter([100.0, 104.0]).__next__) as left:
                self.assertEqual(left, 6.0)  # four seconds waited for it
            gate.acquire()  # another command holds the only slot
            with self.assertRaises(openclaw_cli.SlotBusy):  # a TimeoutExpired, so every caller handles it already
                openclaw_cli.run(['openclaw', 'infer', 'audio', 'providers', '--json'], timeout=0.05)
            gate.release()
            openclaw_cli.run(['openclaw', 'gateway', 'call', 'usage.status'], timeout=60, capture_output=True)
        self.assertEqual(len(seen), 1)
        self.assertLessEqual(seen[0], 60)
        self.assertEqual(gate.acquire(blocking=False), True)  # the slot came back, also after the timeout

    def test_background_work_never_waits(self):
        """try_run: with no slot free it starts nothing and says so at once; with one free it runs as run does."""
        gate, seen = threading.BoundedSemaphore(1), []
        fake = lambda args, **kw: seen.append(kw['timeout']) or subprocess.CompletedProcess(args, 0, '', '')
        with patch.object(openclaw_cli, '_free', gate), patch.object(openclaw_cli.subprocess, 'run', fake):
            gate.acquire()  # another command holds the only slot
            start = time.monotonic()
            with self.assertRaises(openclaw_cli.SlotBusy) as caught:
                openclaw_cli.try_run(['openclaw', 'gateway', 'call', 'usage.status'], timeout=90)
            self.assertLess(time.monotonic() - start, 1)
            self.assertTrue(isinstance(caught.exception, subprocess.TimeoutExpired) and openclaw_cli.busy(caught.exception))
            self.assertFalse(openclaw_cli.busy(subprocess.TimeoutExpired('openclaw', 90)))  # a command that ran too long
            gate.release()
            openclaw_cli.try_run(['openclaw', 'gateway', 'call', 'usage.status'], timeout=90)
        self.assertEqual(seen, [90])
        self.assertTrue(gate.acquire(blocking=False))

    def test_the_owner_goes_first(self):
        """While a run() call waits for the slot, try_run leaves it to that call, also the moment it comes free: the
        owner never loses the slot to a background reading that happened to ask in between."""
        gate, order = threading.BoundedSemaphore(1), []

        def fake(args, **kw):
            order.append(args[-1])
            return subprocess.CompletedProcess(args, 0, '', '')
        with patch.object(openclaw_cli, '_free', gate), patch.object(openclaw_cli.subprocess, 'run', fake):
            for _ in range(20):
                gate.acquire()  # another command holds the only slot
                owner = threading.Thread(target=openclaw_cli.run, args=(['openclaw', 'owner'],), kwargs={'timeout': 5})
                owner.start()
                for _ in range(200):
                    if openclaw_cli.waiting():
                        break
                    time.sleep(0.001)
                self.assertEqual(openclaw_cli.waiting(), 1)
                self.assertFalse(openclaw_cli.free())
                gate.release()  # the slot comes free while the owner waits: background work asking now gets none
                first = len(order)
                while owner.is_alive():  # asking as fast as it can, from the moment the slot is free
                    try:
                        openclaw_cli.try_run(['openclaw', 'background'], timeout=5)
                    except openclaw_cli.SlotBusy:
                        pass
                owner.join()
                self.assertEqual(order[first], 'owner')
            self.assertEqual(openclaw_cli.waiting(), 0)
            self.assertTrue(openclaw_cli.free())
            openclaw_cli.try_run(['openclaw', 'background'], timeout=5)  # nobody waits: background work runs
        self.assertEqual(order.count('owner'), 20)
        self.assertEqual(order[-1], 'background')

    def test_claude_code_takes_no_slot(self):
        """Claude Code's print mode is not an `openclaw` command: the gates hand it plain subprocess.run."""
        stand_in = lambda *a, **k: None
        self.assertIs(openclaw_cli.ungated(openclaw_cli.run), subprocess.run)
        self.assertIs(openclaw_cli.ungated(openclaw_cli.try_run), subprocess.run)
        self.assertIs(openclaw_cli.ungated(stand_in), stand_in)

    def test_a_failed_command_gives_its_slot_back(self):
        gate = threading.BoundedSemaphore(1)
        with patch.object(openclaw_cli, '_free', gate), patch.object(openclaw_cli.subprocess, 'run', side_effect=OSError):
            with self.assertRaises(OSError):
                openclaw_cli.run(['openclaw', 'models', 'status'], timeout=5)
        self.assertTrue(gate.acquire(blocking=False))

    def test_only_openclaw_commands_wait(self):
        for args, gated in ((['openclaw', 'models'], True), (['/home/m/.local/bin/openclaw', 'x'], True), (('openclaw.cmd',), True),
                            (['systemctl', '--user'], False), (['git', 'log'], False), (['/usr/bin/gbrain', 'call'], False), ([], False)):
            with self.subTest(args):
                self.assertEqual(openclaw_cli.is_openclaw(args), gated)
        gate = threading.BoundedSemaphore(1)
        gate.acquire()  # the only slot is taken: an openclaw command would wait, anything else runs at once
        ok = lambda args, **kw: subprocess.CompletedProcess(args, 0, '', '')
        with patch.object(openclaw_cli, '_free', gate), patch.object(openclaw_cli.subprocess, 'run', ok):
            self.assertEqual(openclaw_cli.run_any(['systemctl', '--user', 'show'], timeout=5).returncode, 0)
            with self.assertRaises(subprocess.TimeoutExpired):
                openclaw_cli.run_any(['openclaw', 'plugins', 'list', '--json'], timeout=0.05)


class WhileTheGatewayStarts(unittest.TestCase):
    """2026-12-28, after a computer started: a command of ours for the newer Opus ended the starting Gateway, twice."""

    def setUp(self):
        self.ran = []
        self.enterContext(patch.object(openclaw_cli, 'gateway', {}))
        self.enterContext(patch.object(openclaw_cli.subprocess, 'run', lambda args, **kw: self.ran.append(kw['timeout']) or subprocess.CompletedProcess(args, 0, '', '')))

    def test_background_work_starts_nothing(self):
        with patch.object(openclaw_cli.openclaw_gateway, 'starting', return_value=True), self.assertRaises(openclaw_cli.SlotBusy):
            openclaw_cli.try_run(['openclaw', 'models', 'list'], timeout=90)
        self.assertEqual(self.ran, [])
        with patch.object(openclaw_cli.openclaw_gateway, 'starting', return_value=False):
            openclaw_cli.try_run(['openclaw', 'models', 'list'], timeout=90)
        self.assertEqual(self.ran, [90])

    def test_the_owner_s_work_waits_for_it(self):
        with patch.object(openclaw_cli.openclaw_gateway, 'wait', return_value=20) as wait:
            openclaw_cli.run(['openclaw', 'skills', 'list'], timeout=60)
        self.assertEqual((self.ran, wait.call_args.args), ([40], ({}, 60)))
        with patch.object(openclaw_cli.openclaw_gateway, 'wait', return_value=None), self.assertRaises(openclaw_cli.SlotBusy):
            openclaw_cli.run(['openclaw', 'skills', 'list'], timeout=60)
        self.assertEqual(self.ran, [40])

    def test_only_its_own_commands_and_only_where_it_is_in_use(self):
        with patch.object(openclaw_cli.openclaw_gateway, 'starting', side_effect=AssertionError), patch.object(openclaw_cli.openclaw_gateway, 'wait', side_effect=AssertionError):
            openclaw_cli.run(['node', 'x.mjs'], timeout=60)
            with patch.object(openclaw_cli, 'closed', True), self.assertRaises(openclaw_cli.openclaw_off.Off):
                openclaw_cli.run(['openclaw', 'skills', 'list'], timeout=60)


class Defaults(unittest.TestCase):
    def test_the_defaults_are_the_gate(self):
        """The app places that take a run argument for their openclaw command default to the gate: run where the owner
        waits for it or where it must happen (the AI's check, dictation, turning the owner's jobs on again), try_run for
        background work."""
        import chat_model
        import model_check
        import model_fallback
        import models
        from machine.skills import core as skills
        from machine.voice import voice_input
        from machine.ai import photo_reading
        from machine.app import whatsapp_images as whatsapp_images_app
        from machine.voice import voice_notes
        from machine import model_usage, signin_search
        from machine.upkeep import memory_rebuild
        waits = (models.model_ready, voice_input.openai_transcribe, model_fallback.turn, model_check.probe,
                 memory_rebuild.switch_jobs, memory_rebuild.close, memory_rebuild.step, skills.Catalog.__init__)
        skips = (voice_input.openai_ready, voice_notes.ready, voice_notes.transcribe, photo_reading.describe,
                 model_fallback.probe, model_check.warm_up, signin_search.provider_set_up, signin_search.search,
                 chat_model.gateway_call, chat_model.read_catalog, model_usage.usage_status, model_usage.model_usage,
                 memory_rebuild.list_jobs, memory_rebuild.turn_jobs, memory_rebuild.start_rebuild,
                 *(getattr(whatsapp_images_app.WhatsAppImagesApp, name) for name in (
                     'whatsapp_photo_step', 'whatsapp_photo_read', 'whatsapp_voice_ready', 'whatsapp_voice_step', 'whatsapp_voice_take')))
        for gate, functions in ((openclaw_cli.run, waits), (openclaw_cli.try_run, skips)):
            for function in functions:
                with self.subTest(function.__qualname__):
                    self.assertIs(inspect.signature(function).parameters['run'].default, gate)


class GraphSlots(unittest.TestCase):
    builders = (
        (graph_apart, ({}, '', set(), {}, False, False), {'built': {'people': 1}}, {'people': 1}),
        (shared_graph_apart, (([], [], [], []), [], 'secret', [], []), {'found': [], 'read': [], 'nodes': {}}, []),
        (steps_apart, ('routine patterns', '2026-12-23', 'UTC', []), [{'key': 'one'}], [{'key': 'one'}]),
    )

    def setUp(self):
        self.gate = threading.BoundedSemaphore(1)
        self.enterContext(patch.object(openclaw_cli, '_free', self.gate))
        self.store = Mock(path='events.sqlite', _seal_key=None, sealer=None, protected=False)

    def assert_builders_busy(self):
        with patch.object(subprocess, 'Popen') as popen, self.assertNoLogs('personal-assistant', 'INFO'):
            for builder, args, _, _ in self.builders:
                with (self.subTest(builder=builder.__name__), self.assertRaises(builder.Busy),
                      patch.object(builder, '_dumps', side_effect=RuntimeError('config changed'))):
                    builder.run(self.store, *args)
            popen.assert_not_called()

    def test_no_graph_child_starts_during_an_openclaw_command(self):
        with patch.object(subprocess, 'run', side_effect=lambda *_a, **_kw: self.assert_builders_busy() or subprocess.CompletedProcess([], 0)):
            openclaw_cli.try_run(['openclaw', 'models', 'status'], timeout=5)
        self.assertTrue(openclaw_cli.free())

    def test_graph_children_leave_a_free_slot_for_a_waiting_owner(self):
        self.gate.acquire()
        acquire = self.gate.acquire

        def next_slot(blocking=True, timeout=None):
            if blocking:  # the owner is queued; the previous command finishes before the owner claims the slot
                self.assertEqual(openclaw_cli.waiting(), 1)
                self.gate.release()
                self.assert_builders_busy()
            return acquire(blocking, timeout)

        with patch.object(self.gate, 'acquire', side_effect=next_slot), patch.object(subprocess, 'run') as cli:
            openclaw_cli.run(['openclaw', 'models', 'status'], timeout=5)
        cli.assert_called_once()
        self.assertTrue(openclaw_cli.free())

    def test_graph_children_hold_the_slot_through_exit_and_give_it_back(self):
        for builder, args, reply, expected in self.builders:
            for outcome in ('success', 'timeout', 'error', 'killed', 'sandbox'):
                with self.subTest(builder=builder.__name__, outcome=outcome):
                    child = Mock(returncode={'error': 1, 'killed': -9}.get(outcome, 0))

                    def communicate(*args, **kwargs):
                        self.assertFalse(openclaw_cli.free())
                        if outcome == 'timeout' and kwargs:
                            raise subprocess.TimeoutExpired(builder.__name__, builder.TIMEOUT)
                        return builder._dumps(reply), b''
                    child.communicate.side_effect = communicate
                    child.kill.side_effect = lambda: self.assertFalse(openclaw_cli.free())

                    def start(*args, **kwargs):
                        self.assertFalse(openclaw_cli.free())
                        if outcome == 'sandbox':
                            raise PermissionError('no programs')
                        return child

                    with patch.object(subprocess, 'Popen', side_effect=start) as popen:
                        if outcome == 'killed':
                            with self.assertRaises(builder.Killed):
                                builder.run(self.store, *args)
                        else:
                            self.assertEqual(builder.run(self.store, *args), expected if outcome == 'success' else None)
                    popen.assert_called_once()
                    self.assertEqual(child.communicate.call_count, {'sandbox': 0, 'timeout': 2}.get(outcome, 1))
                    self.assertEqual(child.kill.call_count, int(outcome == 'timeout'))
                    self.assertTrue(openclaw_cli.free())


class ChildOOM(unittest.TestCase):
    def assert_oom_write(self, write):
        write.assert_called_once_with(Path('/proc/self/oom_score_adj'), '800', encoding='ascii')

    def test_openclaw_commands_raise_the_child_score_before_exec_on_linux(self):
        args = ['openclaw', 'models', 'status']
        for gate in (openclaw_cli.run, openclaw_cli.try_run):
            for failure in (None, OSError()):
                with (self.subTest(gate=gate.__name__, failure=failure), patch.object(sys, 'platform', 'linux'),
                      patch.object(Path, 'write_text', autospec=True, side_effect=failure) as write,
                      patch.object(subprocess, 'run') as start, patch.object(child_oom.os, 'execvp') as execvp):
                    gate(args, timeout=5)
                    start.assert_called_once_with([sys.executable, '-IS', child_oom.__file__, *args], timeout=5)
                    write.assert_not_called()  # the server's own score is untouched
                    execvp.side_effect = lambda *_: (self.assert_oom_write(write), given.append(child_oom.os.environ['NODE_OPTIONS']))
                    given = []
                    with patch.dict(child_oom.os.environ, {'NODE_OPTIONS': '--no-warnings'}):
                        child_oom.main(start.call_args.args[0][3:])
                    self.assertEqual(given, ['--no-warnings --max-semi-space-size=2'])  # less memory; the owner's own options stay
                    execvp.assert_called_once_with(args[0], args)

    def test_a_command_the_kernel_stopped_is_named_without_what_it_was_given(self):
        for code, told in ((-9, 1), (137, 1), (1, 0), (0, 0)):
            with self.subTest(code), patch.object(sys, 'platform', 'linux'), patch.object(openclaw_cli.LOG, 'warning') as warning, \
                    patch.object(subprocess, 'run', return_value=subprocess.CompletedProcess([], code)):
                openclaw_cli.run(['openclaw', 'infer', 'model', 'run', '--prompt', 'private words'], timeout=5)
                self.assertEqual(warning.call_count, told)
                if told:
                    self.assertEqual(warning.call_args.args[0] % warning.call_args.args[1:], f'openclaw command killed command=infer-model code={code}')

    def test_openclaw_does_not_use_a_launcher_off_linux(self):
        args = ['openclaw', 'models', 'status']
        with patch.object(sys, 'platform', 'darwin'), patch.object(subprocess, 'run') as start:
            openclaw_cli.run(args, timeout=5)
        start.assert_called_once_with(args, timeout=5)

    def test_graph_entry_points_raise_the_score_before_reading_the_request(self):
        for child in (graph_apart, shared_graph_apart, steps_apart):
            for platform, failure in (('linux', None), ('linux', OSError()), ('darwin', None)):
                stdin = Mock()

                def read():
                    if platform == 'linux':
                        self.assert_oom_write(write)
                    else:
                        write.assert_not_called()
                    raise EOFError
                stdin.buffer.read.side_effect = read
                with (self.subTest(child=child.__name__, platform=platform, failure=failure),
                      patch.object(sys, 'platform', platform), patch.object(sys, 'stdin', stdin),
                      patch.object(graph_history, 'KEEP', True),
                      patch.object(Path, 'write_text', autospec=True, side_effect=failure) as write,
                      self.assertRaises(EOFError)):
                    child.main()


if __name__ == '__main__':
    sys.exit(unittest.main())
