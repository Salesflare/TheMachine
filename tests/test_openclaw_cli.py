"""machine/openclaw_cli.py: at most a few `openclaw` commands at once (each loads all of OpenClaw); work the owner waits
for waits its turn within its own timeout, background work skips while one runs; every app place that starts one goes
through it, and no caller hands plain subprocess.run on to one that would. No OpenClaw: fake commands."""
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


GATES = ('openclaw_cli.run', 'openclaw_cli.try_run', 'openclaw_cli.run_any')


def defaults(node):
    """{parameter: its default, as written} of one function."""
    args = node.args
    positional = args.posonlyargs + args.args
    out = {a.arg: ast.unparse(d) for a, d in zip(positional[len(positional) - len(args.defaults):], args.defaults)}
    out.update((a.arg, ast.unparse(d)) for a, d in zip(args.kwonlyargs, args.kw_defaults) if d is not None)
    return out


def gated_names(trees):
    """The names of the functions (and of classes whose __init__ is one) that take a run defaulting to a gate."""
    names = set()
    for tree in trees:
        for node in ast.walk(tree):
            if isinstance(node, (ast.FunctionDef, ast.AsyncFunctionDef)) and set(defaults(node).values()) & set(GATES):
                names.add(node.name)
            if isinstance(node, ast.ClassDef):
                init = next((n for n in node.body if isinstance(n, ast.FunctionDef) and n.name == '__init__'), None)
                if init and set(defaults(init).values()) & set(GATES):
                    names.add(node.name)
    return names


def plain_hand_ons(tree, rel, gated):
    """'path:function' for each function whose own parameter defaults to subprocess.run and goes on to a gated one:
    called without that argument, the gated callee's `openclaw` command would bypass the gate (2026-11-30 review)."""
    found = []
    for node in ast.walk(tree):
        if not isinstance(node, (ast.FunctionDef, ast.AsyncFunctionDef)):
            continue
        plain = {name for name, default in defaults(node).items() if default == 'subprocess.run'}
        for call in ast.walk(node) if plain else ():
            func = getattr(call, 'func', None)
            name = func.attr if isinstance(func, ast.Attribute) else func.id if isinstance(func, ast.Name) else None
            values = [*call.args, *(k.value for k in call.keywords)] if isinstance(call, ast.Call) else []
            if name in gated and any(isinstance(v, ast.Name) and v.id in plain for v in values):
                found.append(f'{rel}:{node.name}')
                break
    return found


def app_trees():
    for path in sorted(ROOT.rglob('*.py')):
        rel = path.relative_to(ROOT)
        if not SKIP.intersection(rel.parts[:-1]):
            yield rel.as_posix(), path.read_text(encoding='utf-8')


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

    def test_no_place_hands_plain_subprocess_run_to_a_gated_one(self):
        """A caller whose own run defaults to subprocess.run and passes it on: the worker calls it with no arguments, so
        the callee's `openclaw` command never waits (WhatsApp photos and voice notes, 180 s commands, until 2026-11-30)."""
        sources = list(app_trees())
        trees = {rel: ast.parse(text) for rel, text in sources}
        gated = gated_names(trees.values())
        found = [hit for rel, tree in trees.items() for hit in plain_hand_ons(tree, rel, gated)]
        self.assertEqual(found, [], 'default run to machine.openclaw_cli.run (owner waits) or try_run (background)')
        old = ('def whatsapp_photo_step(self, run=subprocess.run):\n    return self.whatsapp_photo_read(row, run)\n'
               'def whatsapp_voice_ready(self, run=subprocess.run):\n    return whatsapp_voice.ready(self.config, run)\n'
               "def fine(self, run=subprocess.run):\n    return run(['systemctl'])\n")
        self.assertEqual(plain_hand_ons(ast.parse(old), 'x.py', gated), ['x.py:whatsapp_photo_step', 'x.py:whatsapp_voice_ready'])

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
