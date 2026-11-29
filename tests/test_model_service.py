"""model_service: every one-shot model turn on OpenClaw (search answers, Help and the background passes) goes through
one long-running helper, not a new OpenClaw process per turn. One process serves turn after turn and many at once; a
model that fails says so in the CLI's words; the Gateway waits no longer than the CLI let it; a helper that can't start,
stops, hangs, can't reach the Gateway or is out of date leaves the turn to the CLI, once; a turn the CLI would rewrite
first (a mixed-case model, a thinking alias, an agent list) goes to the CLI. A registry-wide check fails when a new
place starts the CLI for a turn itself. The helper is a stand-in script here; nothing reaches a Gateway."""
import ast
import json
import os
import re
import sys
import tempfile
import threading
import time
import unittest
from pathlib import Path
from unittest import mock

sys.path[:0] = [str(Path(__file__).resolve().parent.parent)]
import claude_print  # noqa: E402
import help_chat  # noqa: E402
import model_service  # noqa: E402

ROOT = Path(__file__).resolve().parent.parent

FAKE = r'''
import json, os, sys, threading, time
starts = os.environ['FAKE_STARTS']
open(starts, 'a').write('start\n')
print(json.dumps({'ready': True}), flush=True)
lock = threading.Lock()
def answer(req):
    p = req['prompt']
    if p == 'slow':
        time.sleep(0.4)
    if p == 'die':
        os._exit(1)
    if p == 'hang':
        return
    if p.startswith('many'):
        time.sleep(0.05)
    errors = {'late': 'timeout', 'fail': 'unavailable', 'gateway': 'gateway', 'invalid': 'invalid', 'stale': 'stale'}
    if p in errors:
        reply = {'id': req['id'], 'error': errors[p]}
    elif p == 'blank':
        reply = {'id': req['id'], 'ok': True, 'text': ''}
    elif p == 'budget':
        reply = {'id': req['id'], 'ok': True, 'text': str(req['timeout_ms'])}
    else:
        reply = {'id': req['id'], 'ok': True, 'text': 'Said: ' + p + (' with ' + req['model'] if req.get('model') else '') + (' at ' + req['thinking'] if req.get('thinking') else '')}
    with lock:
        print(json.dumps(reply), flush=True)
for line in sys.stdin:
    threading.Thread(target=answer, args=(json.loads(line),)).start()
'''

# Every place that makes a one-shot model turn on OpenClaw, and so goes through model_service.run (the PR's inventory).
# A new place adds itself here; one that starts the CLI itself fails test_no_place_starts_the_cli_itself.
SITES = {
    'bring_in_app.py': 2, 'bug_gate.py': 1, 'history_notes_app.py': 1, 'kept_lessons.py': 1, 'learned_skills_app.py': 1,
    'mail_cleanup_app.py': 2, 'memory_import_app.py': 1, 'missed_work.py': 1, 'reading_digest_app.py': 1,
    'reorder_app.py': 1, 'secondhand_app.py': 1, 'stay_in_touch_app.py': 1, 'subscriptions_app.py': 1,
    'machine/app/family_questions.py': 1, 'machine/app/first_pass.py': 1, 'machine/app/graph_actions.py': 1,
    'machine/app/handled_check.py': 1, 'machine/app/meeting_prep.py': 1, 'machine/app/meeting_writes.py': 1,
    'machine/app/promise_checks.py': 2, 'machine/app/result_checks.py': 1, 'machine/app/search_ask.py': 2,
    'machine/app/summaries.py': 4, 'machine/app/trips.py': 1, 'machine/app/workers.py': 1,
}
# The only places that may still start `openclaw infer model run` themselves, and why
CLI_ALLOWED = {
    'help_chat.py': 'openclaw_model_run: the CLI path itself, model_service.run falls back to it',
    'model_fallback.py': 'the model and fallback checks read the provider error and attempts the CLI prints',
    'missed_work.py': 'a stand-in run (tests) keeps the CLI call it always made',
}


class ModelService(unittest.TestCase):
    def setUp(self):
        self.temp = tempfile.TemporaryDirectory(); self.addCleanup(self.temp.cleanup)
        self.script = Path(self.temp.name) / 'fake.py'
        self.script.write_text(FAKE)
        self.starts = Path(self.temp.name) / 'starts'
        env = dict(os.environ, FAKE_STARTS=str(self.starts))
        self.service = model_service.Service([sys.executable, str(self.script)], env)
        self.addCleanup(self.stop)
        for patch in (mock.patch.object(model_service, 'service', lambda config: self.service),
                      mock.patch.object(model_service, 'one_agent', return_value=True),
                      mock.patch.object(claude_print, 'ref', return_value=None)):
            patch.start(); self.addCleanup(patch.stop)

    def stop(self):
        if self.service.proc and self.service.proc.poll() is None:
            self.service.proc.stdin.close()
            self.service.proc.wait(5)

    def started(self):
        return self.starts.read_text().count('start') if self.starts.exists() else 0

    def test_one_process_answers_turn_after_turn(self):
        with mock.patch.object(help_chat, 'openclaw_model_run', side_effect=AssertionError('no CLI')):
            self.assertEqual(model_service.run({}, 'hello'), 'Said: hello')
            self.assertEqual(model_service.run({}, 'again', 'openai/gpt-5.5', 'low'), 'Said: again with openai/gpt-5.5 at low')
            self.assertEqual(model_service.run({}, 'blank'), '')  # blank texts are '', as the CLI's
        self.assertEqual(self.started(), 1)

    def test_turns_at_once_each_get_their_own_answer(self):
        out = {}
        threads = [threading.Thread(target=lambda p=p: out.__setitem__(p, model_service.run({}, p))) for p in ('slow', 'quick', 'third')]
        for th in threads:
            th.start()
        for th in threads:
            th.join(10)
        self.assertEqual(out, {'slow': 'Said: slow', 'quick': 'Said: quick', 'third': 'Said: third'})
        self.assertEqual(self.started(), 1)

    def test_many_background_turns_at_once_share_one_process(self):
        out, prompts = {}, [f'many {n}' for n in range(40)]
        with mock.patch.object(help_chat, 'openclaw_model_run', side_effect=AssertionError('no CLI')):
            threads = [threading.Thread(target=lambda p=p: out.__setitem__(p, model_service.run({}, p, timeout=30))) for p in prompts]
            for th in threads:
                th.start()
            for th in threads:
                th.join(20)
        self.assertEqual(out, {p: 'Said: ' + p for p in prompts})
        self.assertEqual(self.started(), 1)
        self.assertEqual(self.service.waiting, {})  # nothing left behind

    def test_a_failed_turn_says_so_as_before(self):
        with mock.patch.object(help_chat, 'openclaw_model_run', side_effect=AssertionError('no CLI')):
            with self.assertRaisesRegex(help_chat.Unavailable, 'can’t reach your model'):
                model_service.run({}, 'fail')
            with self.assertRaisesRegex(help_chat.Unavailable, 'took too long'):
                model_service.run({}, 'late')

    def test_the_gateway_waits_as_long_as_the_cli_let_it(self):
        """The CLI waits 120 s for the Gateway whatever the caller gives it: a turn with 180 s still ended there, as
        "can't reach"; within the caller's own time the CLI was stopped, "took too long"."""
        self.assertEqual(model_service.run({}, 'budget', timeout=45), '45000')
        self.assertEqual(model_service.run({}, 'budget', timeout=120), '120000')
        self.assertEqual(model_service.run({}, 'budget', timeout=600), '120000')
        with self.assertRaisesRegex(help_chat.Unavailable, 'can’t reach your model'):
            model_service.run({}, 'late', timeout=180)
        with self.assertRaisesRegex(help_chat.Unavailable, 'took too long'):
            model_service.run({}, 'late', timeout=120)

    def test_a_helper_that_cannot_reach_the_gateway_or_is_out_of_date_leaves_the_turn_to_the_cli_once(self):
        for prompt in ('gateway', 'invalid', 'stale'):
            with self.subTest(prompt), mock.patch.object(help_chat, 'openclaw_model_run', return_value='From the CLI') as cli:
                self.assertEqual(model_service.run({}, prompt, 'openai/gpt-5.5', 'low', timeout=90), 'From the CLI')
                cli.assert_called_once_with({}, prompt, 'openai/gpt-5.5', 'low', timeout=90)
        with mock.patch.object(help_chat, 'openclaw_model_run', side_effect=help_chat.Unavailable('Help can’t reach your model right now.')):
            with self.assertRaisesRegex(help_chat.Unavailable, 'can’t reach'):  # the CLI's own error, not a second retry
                model_service.run({}, 'gateway')

    def test_an_out_of_date_helper_gets_no_new_turn(self):
        self.assertEqual(model_service.run({}, 'hello'), 'Said: hello')
        old = self.service.proc
        with mock.patch.object(help_chat, 'openclaw_model_run', return_value='From the CLI'):
            self.assertEqual(model_service.run({}, 'stale'), 'From the CLI')
        with mock.patch.object(help_chat, 'openclaw_model_run', side_effect=AssertionError('no CLI')):
            self.assertEqual(model_service.run({}, 'next'), 'Said: next')
        self.assertIsNot(self.service.proc, old)
        self.assertEqual(self.started(), 2)
        old.stdin.close()
        old.wait(5)

    def test_a_helper_that_stops_leaves_the_turn_to_the_cli_and_starts_again(self):
        with mock.patch.object(help_chat, 'openclaw_model_run', return_value='From the CLI') as cli:
            self.assertEqual(model_service.run({}, 'die', timeout=5), 'From the CLI')
        cli.assert_called_once_with({}, 'die', None, None, timeout=5)
        with mock.patch.object(help_chat, 'openclaw_model_run', side_effect=AssertionError('no CLI')):
            self.assertEqual(model_service.run({}, 'next'), 'Said: next')
        self.assertEqual(self.started(), 2)

    def test_a_crash_wakes_every_turn_on_it_and_each_goes_to_the_cli_once(self):
        self.assertEqual(model_service.run({}, 'hello'), 'Said: hello')
        out, cli = {}, []
        def by_cli(config, text, model=None, thinking=None, timeout=None):
            cli.append(text)
            return 'CLI: ' + text
        with mock.patch.object(help_chat, 'openclaw_model_run', side_effect=by_cli):
            threads = [threading.Thread(target=lambda p=p: out.__setitem__(p, model_service.run({}, p, timeout=10))) for p in ('hang', 'die')]
            threads[0].start()
            time.sleep(0.2)
            threads[1].start()
            for th in threads:
                th.join(20)
        self.assertEqual(out, {'hang': 'CLI: hang', 'die': 'CLI: die'})
        self.assertEqual(sorted(cli), ['die', 'hang'])

    def test_a_hung_helper_is_stopped_and_the_next_turn_starts_a_fresh_one(self):
        self.assertEqual(model_service.run({}, 'hello'), 'Said: hello')
        old = self.service.proc
        with mock.patch.object(model_service, 'LATE_SECONDS', 0.2), \
                mock.patch.object(model_service, 'gateway_wait', return_value=0.3), \
                mock.patch.object(help_chat, 'openclaw_model_run', side_effect=AssertionError('no CLI: its time is up')):
            start = time.monotonic()
            with self.assertRaisesRegex(help_chat.Unavailable, 'took too long'):
                model_service.run({}, 'hang', timeout=60)
            self.assertLess(time.monotonic() - start, 5)
        old.wait(5)  # stopped
        self.assertEqual(model_service.run({}, 'next'), 'Said: next')
        self.assertEqual(self.started(), 2)

    def test_a_helper_that_exited_but_is_not_reaped_yet_gets_no_turn(self):
        """A busy computer: its output has ended, yet poll() still says it runs for a moment. The next turn starts a
        new helper instead of being written to the old one, where it waited out the timeout or went to the CLI."""
        self.assertEqual(model_service.run({}, 'hello'), 'Said: hello')
        old = self.service.proc
        with mock.patch.object(help_chat, 'openclaw_model_run', return_value='From the CLI'):
            self.assertEqual(model_service.run({}, 'die', timeout=5), 'From the CLI')
        old.wait(5)
        with mock.patch.object(old, 'poll', return_value=None), \
                mock.patch.object(help_chat, 'openclaw_model_run', side_effect=AssertionError('no CLI')):
            self.assertEqual(model_service.run({}, 'next', timeout=5), 'Said: next')
        self.assertEqual(self.started(), 2)

    def test_a_helper_that_cannot_start_leaves_the_turn_to_the_cli(self):
        self.service.command = [str(Path(self.temp.name) / 'missing')]
        with mock.patch.object(help_chat, 'openclaw_model_run', return_value='From the CLI'):
            self.assertEqual(model_service.run({}, 'hello'), 'From the CLI')

    def test_turns_the_cli_rewrites_first_go_to_the_cli(self):
        """The CLI looks a mixed-case model up in the catalog, takes an @auth-profile, turns a thinking alias into its
        level, and picks the agent from an agent list: the helper does none of that, so those turns stay the CLI's."""
        for model, thinking in (('openai/GPT-5.5', None), ('openai/gpt-5.5@work', None), ('gpt-5.5', None),
                                (None, 'on'), (None, 'think-hard'), ('Work_API/gpt-5', None)):
            with self.subTest(model=model, thinking=thinking), \
                    mock.patch.object(help_chat, 'openclaw_model_run', return_value='From the CLI') as cli:
                self.assertEqual(model_service.run({}, 'hello', model, thinking, timeout=60), 'From the CLI')
                cli.assert_called_once_with({}, 'hello', model, thinking, timeout=60)
        with mock.patch.object(model_service, 'one_agent', return_value=False), \
                mock.patch.object(help_chat, 'openclaw_model_run', return_value='From the CLI'):
            self.assertEqual(model_service.run({}, 'hello'), 'From the CLI')
        with mock.patch.object(claude_print, 'ref', return_value='claude-cli/claude-sonnet-5'), \
                mock.patch.object(help_chat, 'openclaw_model_run', return_value='From Claude Code'):
            self.assertEqual(model_service.run({}, 'hello'), 'From Claude Code')
        self.assertEqual(self.started(), 0)
        for level in sorted(model_service.LEVELS):
            self.assertTrue(model_service.takes({}, 'work-api/gpt-6.1-sol', level), level)


class OneAgent(unittest.TestCase):
    def test_only_the_implicit_main_agent(self):
        temp = tempfile.TemporaryDirectory(); self.addCleanup(temp.cleanup)
        path = Path(temp.name) / 'openclaw.json'
        cases = [(None, True), ({}, True), ({'agents': {'defaults': {'model': {'primary': 'openai/gpt-5.5'}}}}, True),
                 ({'agents': {'list': [{'id': 'main'}]}}, False), ({'agents': {'list': []}}, False),
                 ({'agents': {'ownership': 'explicit'}}, False), ({'agents': {'defaults': {'systemAgent': {'agentId': 'ops'}}}}, False)]
        for settings, expected in cases:
            with self.subTest(settings):
                if settings is None:
                    path.unlink(missing_ok=True)
                else:
                    path.write_text(json.dumps(settings))
                with mock.patch.dict(os.environ, {'OPENCLAW_CONFIG_PATH': str(path)}):
                    self.assertIs(model_service.one_agent(), expected)


class Wiring(unittest.TestCase):
    def test_one_helper_per_process_started_only_when_needed(self):
        self.assertTrue(model_service.SCRIPT.exists())
        with mock.patch.dict(model_service._services, clear=True):
            one = model_service.service({'openclaw': '/opt/oc/bin/openclaw'})
            self.assertIs(model_service.service({'openclaw': '/opt/oc/bin/openclaw'}), one)
            self.assertEqual(one.command[1], str(model_service.SCRIPT))
            self.assertIsNone(one.proc)  # nothing starts until a turn or warm()

    def test_search_and_help_turns_go_through_the_helper(self):
        self.assertIn('model_service.run(self.config, text, model, thinking, timeout=search_ask.TIMEOUT)', (ROOT / 'machine/app/search_ask.py').read_text())
        self.assertIn('model_service.run(self.config, text, model, thinking, timeout=search_ask.PLAN_TIMEOUT)', (ROOT / 'machine/app/search_ask.py').read_text())
        self.assertIn('run=run or model_service.run', (ROOT / 'support_app.py').read_text())

    def test_every_one_shot_place_goes_through_the_helper(self):
        """The inventory: each place calls model_service.run as often as it makes a turn, never the CLI path."""
        found = {}
        for path in code_files('.py'):
            n = path.read_text().count('model_service.run(')
            if n and path.name != 'model_service.py':
                found[path.relative_to(ROOT).as_posix()] = n
        self.assertEqual(found, SITES)

    def test_no_place_starts_the_cli_itself(self):
        """Registry-wide: a new one-shot turn that calls help_chat.openclaw_model_run, or starts `openclaw infer model
        run` (Python or JavaScript), fails here; it goes through model_service.run instead."""
        direct, starts = [], []
        for path in code_files('.py'):
            rel = path.relative_to(ROOT).as_posix()
            tree = ast.parse(path.read_text())
            for node in ast.walk(tree):
                if isinstance(node, ast.Attribute) and node.attr == 'openclaw_model_run' and rel not in ('model_service.py',):
                    direct.append(f'{rel}:{node.lineno}')
                if isinstance(node, ast.List):
                    words = [e.value for e in node.elts if isinstance(e, ast.Constant) and isinstance(e.value, str)]
                    if any(words[i:i + 3] == ['infer', 'model', 'run'] for i in range(len(words))) and rel not in CLI_ALLOWED:
                        starts.append(f'{rel}:{node.lineno}')
        for path in code_files('.mjs', '.ts', '.js'):
            text = path.read_text()
            for m in re.finditer(r"""['"]infer['"]\s*,\s*['"]model['"]\s*,\s*['"]run['"]""", text):
                starts.append(f'{path.relative_to(ROOT).as_posix()}:{text.count(chr(10), 0, m.start()) + 1}')
        self.assertEqual(direct, [], 'call model_service.run instead of help_chat.openclaw_model_run')
        self.assertEqual(starts, [], 'a one-shot turn goes through model_service.run, not its own `infer model run`')
        for rel in CLI_ALLOWED:
            self.assertIn("'infer', 'model', 'run'", (ROOT / rel).read_text(), rel)  # the list stays true


def code_files(*suffixes):
    """The app's own code: no tests, dependencies, docs or build output."""
    skip = {'tests', 'node_modules', 'docs', '.git', 'dist', 'build', 'scripts', 'site'}
    for suffix in suffixes:
        for path in ROOT.rglob('*' + suffix):
            if not skip.intersection(path.relative_to(ROOT).parts[:-1]):
                yield path


if __name__ == '__main__':
    unittest.main()
