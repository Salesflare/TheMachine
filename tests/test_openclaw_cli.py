"""machine/openclaw_cli.py: at most a few `openclaw` commands at once (each loads all of OpenClaw), the wait counted
against the command's own timeout, and every app place that starts one going through it. No OpenClaw: fake commands."""
import ast
import inspect
import re
import subprocess
import sys
import threading
import time
import unittest
from pathlib import Path
from unittest.mock import patch

from machine import openclaw_cli

ROOT = Path(__file__).resolve().parents[1]
SKIP = {'tests', 'node_modules', 'docs', '.git', 'dist', 'build', 'scripts', 'site'}
SPAWN = re.compile(r'\bsubprocess\.(?:run|Popen|check_output|check_call|call)\b')
# an argv list whose first item is the openclaw binary, in the forms the app writes it
OPENCLAW_ARGV = re.compile(r"""\[\s*(?:str\([^\[\]]*?get\(\s*['"]openclaw['"]\s*\)[^\[\]]*?\)|['"]openclaw['"]|openclaw|binary"""
                           r"""|self\.binary|self\.openclaw\(\)|command)\s*,""")
# Places that start a process with such an argv directly, and why that is right for them
DIRECT = {
    'backup.py:run': 'restic (self.binary), not openclaw',
    'browser_viewer.py:install': 'a setup step run from the command line, not by the running app',
    'integrations/linkedin_inbox.py:oc': 'a reader run as a program of its own; it cannot import the app',
    'integrations/x_inbox.py:oc': 'a reader run as a program of its own; it cannot import the app',
}


def direct_starts(source, rel):
    """'path:function' for each function that builds an openclaw argv and starts it with subprocess itself (in its body
    or as a parameter's default), docstrings and comments left out."""
    found = []
    tree = ast.parse(source)
    for node in ast.walk(tree):
        if not isinstance(node, (ast.FunctionDef, ast.AsyncFunctionDef)):
            continue
        text = ast.get_source_segment(source, node) or ''
        for inner in ast.walk(node):
            if inner is not node and isinstance(inner, (ast.FunctionDef, ast.AsyncFunctionDef)):
                text = text.replace(ast.get_source_segment(source, inner) or '', '')  # looked at on its own
        text = re.sub(r'#[^\n]*', '', re.sub(r'(?s)(\'\'\'|""").*?\1', '', text))
        if SPAWN.search(text) and OPENCLAW_ARGV.search(text):
            found.append(f'{rel}:{node.name}')
    return found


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
            with self.assertRaises(subprocess.TimeoutExpired):
                openclaw_cli.run(['openclaw', 'infer', 'audio', 'providers', '--json'], timeout=0.05)
            gate.release()
            openclaw_cli.run(['openclaw', 'gateway', 'call', 'usage.status'], timeout=60, capture_output=True)
        self.assertEqual(len(seen), 1)
        self.assertLessEqual(seen[0], 60)
        self.assertEqual(gate.acquire(blocking=False), True)  # the slot came back, also after the timeout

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


class EveryPlaceWaits(unittest.TestCase):
    """The places the app starts an `openclaw` command use openclaw_cli (its run as their default, or run/run_any)."""

    def test_no_place_starts_openclaw_itself(self):
        found = []
        for path in sorted(ROOT.rglob('*.py')):
            rel = path.relative_to(ROOT)
            if not SKIP.intersection(rel.parts[:-1]):
                found += direct_starts(path.read_text(encoding='utf-8'), rel.as_posix())
        self.assertEqual(sorted(set(found) - set(DIRECT)), [], 'start `openclaw` commands with machine.openclaw_cli.run')
        self.assertEqual(sorted(set(DIRECT) - set(found)), [])  # the list stays true

    def test_the_check_catches_every_form(self):
        for body in ("    return subprocess.run([str(config.get('openclaw') or 'openclaw'), 'models', 'status'], timeout=9)\n",
                     "    subprocess.run(['openclaw', 'browser', '--json'])\n",
                     "    subprocess.Popen([openclaw, 'logs'])\n",
                     "    self.run([self.binary, *args])\n",):
            source = 'def f(config, run=subprocess.run):\n' + body if 'self.run' in body else 'def f(config):\n' + body
            with self.subTest(body):
                self.assertEqual(direct_starts(source, 'x.py'), ['x.py:f'])
        for source in ("def f(config, run=openclaw_cli.run):\n    return run(['openclaw', 'models', 'status'], timeout=9)\n",
                       "def f():\n    subprocess.run(['systemctl', '--user', 'show'])\n",
                       'def f():\n    """It used to run subprocess.run([\'openclaw\', \'x\'])."""\n'):
            with self.subTest(source):
                self.assertEqual(direct_starts(source, 'x.py'), [])

    def test_the_defaults_are_the_gate(self):
        """The app places that take a run argument for their openclaw command default to the gate."""
        import chat_model
        import model_check
        import model_fallback
        import models
        import skills
        import voice_input
        import whatsapp_images
        import whatsapp_voice
        from machine import model_usage, signin_search
        from machine.upkeep import memory_rebuild
        for function in (models.model_ready, voice_input.openai_ready, voice_input.openai_transcribe, whatsapp_voice.ready,
                         whatsapp_voice.transcribe, whatsapp_images.describe, model_fallback.turn, model_fallback.probe,
                         model_check.probe, model_check.warm_up, signin_search.provider_set_up, signin_search.search,
                         chat_model.gateway_call, chat_model.read_catalog, model_usage.usage_status, model_usage.model_usage,
                         memory_rebuild.list_jobs, memory_rebuild.turn_jobs, memory_rebuild.switch_jobs,
                         memory_rebuild.start_rebuild, memory_rebuild.close, memory_rebuild.step, skills.Catalog.__init__):
            with self.subTest(function.__qualname__):
                self.assertIs(inspect.signature(function).parameters['run'].default, openclaw_cli.run)


if __name__ == '__main__':
    sys.exit(unittest.main())
