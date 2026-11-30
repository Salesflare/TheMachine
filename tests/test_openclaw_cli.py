"""machine/openclaw_cli.py: at most a few `openclaw` commands at once (each loads all of OpenClaw); work the owner waits
for waits its turn within its own timeout and goes first, background work skips while one runs; the app places that
take a run argument default to the gate. That every app place starting an `openclaw` command goes through it, and that
no caller hands plain subprocess.run on to one that would, is checked over the whole repository in
tests/test_architecture.py (OpenclawCommands, run on every change). No OpenClaw: fake commands."""
import inspect
import subprocess
import sys
import threading
import time
import unittest
from unittest.mock import patch

from machine import openclaw_cli


class Slots(unittest.TestCase):
    def test_one_per_4_gb(self):
        self.assertEqual([openclaw_cli.slots(gb * 1_000_000_000) for gb in (2, 3.8, 4, 7.8, 16, 64)], [1, 1, 1, 2, 4, 4])
        self.assertEqual(openclaw_cli.slots(0), openclaw_cli.MAX_SLOTS)  # unknown: as before, nearly no limit

    def test_never_more_than_the_slots_at_once(self):
        running, most, lock = [0], [0], threading.Lock()

        def fake(args, **kw):
            with lock:
                running[0] += 1
                most[0] = max(most[0], running[0])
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
            order.append(args[1])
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


class Defaults(unittest.TestCase):
    def test_the_defaults_are_the_gate(self):
        """The app places that take a run argument for their openclaw command default to the gate: run where the owner
        waits for it or where it must happen (the AI's check, dictation, turning the owner's jobs on again), try_run for
        background work."""
        import chat_model
        import model_check
        import model_fallback
        import models
        import skills
        import voice_input
        import whatsapp_images
        import whatsapp_images_app
        import whatsapp_voice
        from machine import model_usage, signin_search
        from machine.upkeep import memory_rebuild
        waits = (models.model_ready, voice_input.openai_transcribe, model_fallback.turn, model_check.probe,
                 memory_rebuild.switch_jobs, memory_rebuild.close, memory_rebuild.step, skills.Catalog.__init__)
        skips = (voice_input.openai_ready, whatsapp_voice.ready, whatsapp_voice.transcribe, whatsapp_images.describe,
                 model_fallback.probe, model_check.warm_up, signin_search.provider_set_up, signin_search.search,
                 chat_model.gateway_call, chat_model.read_catalog, model_usage.usage_status, model_usage.model_usage,
                 memory_rebuild.list_jobs, memory_rebuild.turn_jobs, memory_rebuild.start_rebuild,
                 *(getattr(whatsapp_images_app.WhatsAppImagesApp, name) for name in (
                     'whatsapp_photo_step', 'whatsapp_photo_read', 'whatsapp_voice_ready', 'whatsapp_voice_step', 'whatsapp_voice_take')))
        for gate, functions in ((openclaw_cli.run, waits), (openclaw_cli.try_run, skips)):
            for function in functions:
                with self.subTest(function.__qualname__):
                    self.assertIs(inspect.signature(function).parameters['run'].default, gate)


if __name__ == '__main__':
    sys.exit(unittest.main())
