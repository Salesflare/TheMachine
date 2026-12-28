"""model_service: every one-shot model turn on OpenClaw (search answers, Help and the background passes) goes through
one long-running helper, not a new OpenClaw process per turn. One process serves turn after turn and many at once; a
model that fails says so in the CLI's words; the Gateway waits no longer than the CLI let it; a helper that can't start,
stops before it sent the turn, can't reach the Gateway or is out of date leaves the turn to the CLI, once; a turn it
already sent never runs twice; a hung turn is stopped alone; a turn the CLI would rewrite first (a mixed-case model, a
thinking alias) or answer on another agent goes to the CLI. The registry-wide check that no place starts the CLI
itself is in tests/test_architecture.py. The helper is a stand-in script here; nothing reaches a Gateway."""
import json
import os
import sys
import tempfile
import threading
import time
import unittest
from pathlib import Path
from unittest import mock

sys.path[:0] = [str(Path(__file__).resolve().parent.parent)]
from machine.models import claude_print  # noqa: E402
from machine.help import chat as help_chat  # noqa: E402
import model_service  # noqa: E402
from machine.credentials import own_chatgpt  # noqa: E402

ROOT = Path(__file__).resolve().parent.parent

FAKE = r'''
import json, os, sys, threading, time
starts = os.environ['FAKE_STARTS']
open(starts, 'a').write('start\n')
time.sleep(float(os.environ.get('FAKE_START_DELAY') or 0))  # a slow cold start
print(json.dumps({'ready': True}), flush=True)
lock = threading.Lock()
prompts = {}
def say(line):
    with lock:
        print(json.dumps(line), flush=True)
def answer(req):
    p = req['prompt']
    if p == 'die':  # before the turn went to the Gateway
        os._exit(1)
    say({'id': req['id'], 'sent': True})
    if p == 'slow':
        time.sleep(0.4)
    if p == 'drop':  # after it went
        time.sleep(0.1)
        os._exit(1)
    if p in ('hang', 'wedge'):  # a hung turn; 'hang' stops on {cancel}, 'wedge' takes the helper down with it
        return
    if p == 'slow35':  # answers 3.5 s after it went, unless the Gateway's own wait (timeout_ms) ends first
        wait = req['timeout_ms'] / 1000
        time.sleep(min(3.5, wait))
        if wait < 3.5:
            open(starts, 'a').write('cut\n')
            say({'id': req['id'], 'error': 'timeout'})
        else:
            say({'id': req['id'], 'ok': True, 'text': 'Said: slow35'})
        return
    if p.startswith('many'):
        time.sleep(0.05)
    errors = {'late': 'timeout', 'fail': 'unavailable', 'refused': 'refused', 'gateway': 'gateway', 'invalid': 'invalid', 'stale': 'stale', 'lost': 'lost'}
    if p in errors:
        reply = {'id': req['id'], 'error': errors[p]}
    elif p == 'blank':
        reply = {'id': req['id'], 'ok': True, 'text': ''}
    elif p == 'budget':
        reply = {'id': req['id'], 'ok': True, 'text': str(req['timeout_ms'])}
    elif p == 'counted':  # what the Gateway counted for the turn, odd values among it
        reply = {'id': req['id'], 'ok': True, 'text': 'Said: counted',
                 'usage': {'provider': 'openai', 'model': 'gpt-5.5', 'input': 1200, 'output': 80, 'cacheRead': 9000}}
    elif p == 'miscounted':
        reply = {'id': req['id'], 'ok': True, 'text': 'Said: miscounted', 'usage': {'input': '12', 'output': True, 'model': 7}}
    else:
        reply = {'id': req['id'], 'ok': True, 'text': 'Said: ' + p + (' with ' + req['model'] if req.get('model') else '') + (' at ' + req['thinking'] if req.get('thinking') else '')}
    say(reply)
for line in sys.stdin:
    req = json.loads(line)
    if 'cancel' in req:
        if prompts.get(req['cancel']) == 'hang':
            say({'id': req['cancel'], 'error': 'cancelled'})
        elif prompts.get(req['cancel']) == 'wedge':
            open(starts, 'a').write('wedged\n')
            while True:
                time.sleep(1)  # reads nothing more: the whole helper hangs
        continue
    prompts[req['id']] = req['prompt']
    if req['prompt'] == 'freeze':  # its event loop stops: it reads nothing more, and answers nothing
        say({'id': req['id'], 'sent': True})
        while True:
            time.sleep(1)
    threading.Thread(target=answer, args=(req,)).start()
'''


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
                      mock.patch('onboarding.openclaw_settings', return_value={}),  # OpenClaw's implicit agent `main`
                      mock.patch.object(claude_print, 'ref', return_value=None)):
            patch.start(); self.addCleanup(patch.stop)

    def stop(self):
        if self.service.proc and self.service.proc.poll() is None:
            self.service.proc.stdin.close()
            self.service.proc.wait(5)

    def called_with_time_left(self, cli, args, timeout):
        """The CLI ran once, with these arguments and what was left of `timeout` after the helper's try (a moment)."""
        cli.assert_called_once()
        self.assertEqual(cli.call_args.args, args)
        self.assertLessEqual(cli.call_args.kwargs['timeout'], timeout)
        self.assertGreater(cli.call_args.kwargs['timeout'], timeout - 2)

    def started(self):
        return self.starts.read_text().count('start') if self.starts.exists() else 0

    def test_one_line_in_the_log_says_what_a_turn_was_for_and_used(self):
        def turn(config, text, model, thinking, timeout, usage, purpose, on_text, asked, way, work):
            way.append('key')
            usage.append({'provider': 'included', 'model': 'luna', 'input': 1200, 'cached': 800, 'output': 40})
            return 'the reply'
        used = []
        with mock.patch.object(model_service, '_turn', turn), self.assertLogs('personal-assistant', 'INFO') as log:
            model_service.run({}, 'a private question', purpose='first_pass', usage=used)
        self.assertRegex(log.output[0], r'one-shot purpose=first_pass status=ok way=key model=included/luna input=1200 cached=800 output=40 seconds=0\.\d$')
        self.assertNotIn('private', '\n'.join(log.output))
        self.assertEqual([u['input'] for u in used], [1200])
        with mock.patch.object(model_service, '_turn', side_effect=OSError), self.assertLogs('personal-assistant', 'INFO') as log, self.assertRaises(OSError):
            model_service.run({}, 'x')
        self.assertIn('purpose=unnamed status=error way=- model=-/- input=- cached=- output=-', log.output[0])

    def test_one_process_answers_turn_after_turn(self):
        with mock.patch.object(help_chat, 'openclaw_model_run', side_effect=AssertionError('no CLI')):
            self.assertEqual(model_service.run({}, 'hello'), 'Said: hello')
            self.assertEqual(model_service.run({}, 'again', 'openai/gpt-5.5', 'low'), 'Said: again with openai/gpt-5.5 at low')
            self.assertEqual(model_service.run({}, 'blank'), '')  # blank texts are '', as the CLI's
        self.assertEqual(self.started(), 1)

    def test_a_caller_that_asks_gets_what_the_turn_used(self):
        used = []
        with mock.patch.object(help_chat, 'openclaw_model_run', side_effect=AssertionError('no CLI')):
            self.assertEqual(model_service.run({}, 'counted', usage=used), 'Said: counted')  # the reply is the same
            self.assertEqual(model_service.run({}, 'hello', usage=used), 'Said: hello')  # says nothing: adds nothing
            self.assertEqual(model_service.run({}, 'miscounted', usage=used), 'Said: miscounted')  # not counts: left out
            self.assertEqual(model_service.run({}, 'counted'), 'Said: counted')  # nobody asked
        self.assertEqual(used, [{'provider': 'openai', 'model': 'gpt-5.5', 'input': 1200, 'output': 80}])
        with mock.patch.object(help_chat, 'openclaw_model_run', return_value='From the CLI'):
            self.assertEqual(model_service.run({}, 'gateway', usage=used), 'From the CLI')  # the CLI says none
        self.assertEqual(len(used), 1)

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
            # A thinking level the Gateway refused for the model: the same words, and a reason callers can tell apart
            with self.assertRaisesRegex(help_chat.Unavailable, 'can’t reach your model') as refused:
                model_service.run({}, 'refused')
            self.assertEqual(refused.exception.reason, 'refused')

    def test_the_gateway_waits_as_long_as_the_cli_let_it(self):
        """The CLI waits 120 s for the Gateway whatever the caller gives it: a turn with 180 s still ended there, as
        "can't reach"; within the caller's own time the CLI was stopped, "took too long"."""
        # less the moment the helper took to start, on the first
        self.assertTrue(44000 < int(model_service.run({}, 'budget', timeout=45)) <= 45000)
        self.assertTrue(119000 < int(model_service.run({}, 'budget', timeout=120)) <= 120000)
        self.assertEqual(model_service.run({}, 'budget', timeout=600), '120000')
        with self.assertRaisesRegex(help_chat.Unavailable, 'can’t reach your model'):
            model_service.run({}, 'late', timeout=180)
        with self.assertRaisesRegex(help_chat.Unavailable, 'took too long'):
            model_service.run({}, 'late', timeout=120)

    def test_a_helper_that_cannot_reach_the_gateway_or_is_out_of_date_leaves_the_turn_to_the_cli_once(self):
        for prompt in ('gateway', 'invalid', 'stale'):
            with self.subTest(prompt), mock.patch.object(help_chat, 'openclaw_model_run', return_value='From the CLI') as cli:
                self.assertEqual(model_service.run({}, prompt, 'openai/gpt-5.5', 'low', timeout=90), 'From the CLI')
                self.called_with_time_left(cli, ({}, prompt, 'openai/gpt-5.5', 'low'), 90)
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
        self.called_with_time_left(cli, ({}, 'die', None, None), 5)
        with mock.patch.object(help_chat, 'openclaw_model_run', side_effect=AssertionError('no CLI')):
            self.assertEqual(model_service.run({}, 'next'), 'Said: next')
        self.assertEqual(self.started(), 2)

    def outcomes(self, prompts, delay=0.2, timeout=10):
        """Each prompt's answer, or its error's text, run at once (each `delay` after the one before); and the CLI's."""
        out, cli = {}, []
        def by_cli(config, text, model=None, thinking=None, timeout=None):
            cli.append(text)
            return 'CLI: ' + text
        def one(p):
            try:
                out[p] = model_service.run({}, p, timeout=timeout)
            except help_chat.Unavailable as error:
                out[p] = str(error)
        with mock.patch.object(help_chat, 'openclaw_model_run', side_effect=by_cli):
            threads = [threading.Thread(target=one, args=(p,), daemon=True) for p in prompts]
            for th in threads:
                th.start()
                time.sleep(delay)
            for th in threads:
                th.join(20)
        return out, sorted(cli)

    def test_a_crash_wakes_every_turn_on_it_and_only_those_never_sent_go_to_the_cli(self):
        """A turn that already went to the Gateway may still be answered and paid there: it ends as the CLI's would
        when its connection dropped, never runs twice. One the helper hadn't sent yet goes to the CLI once."""
        self.assertEqual(model_service.run({}, 'hello'), 'Said: hello')
        out, cli = self.outcomes(('wedge', 'die'))
        self.assertEqual(out, {'wedge': 'Help can’t reach your model right now.', 'die': 'CLI: die'})
        self.assertEqual(cli, ['die'])

    def test_a_connection_dropped_after_the_turn_went_is_not_run_again(self):
        for prompt in ('lost', 'drop'):
            with self.subTest(prompt):
                out, cli = self.outcomes((prompt,))
                self.assertEqual(out, {prompt: 'Help can’t reach your model right now.'})  # the CLI's own words for it
                self.assertEqual(cli, [])

    def test_a_hung_turn_is_stopped_alone_and_the_others_go_on(self):
        self.assertEqual(model_service.run({}, 'hello'), 'Said: hello')
        proc = self.service.proc
        with mock.patch.object(model_service, 'LATE_SECONDS', 0.2), \
                mock.patch.object(model_service, 'gateway_wait', side_effect=lambda t: 0.3 if t == 60 else 5):
            start = time.monotonic()
            out = {}
            other = threading.Thread(target=lambda: out.__setitem__('slow', model_service.run({}, 'slow', timeout=30)))
            with mock.patch.object(help_chat, 'openclaw_model_run', side_effect=AssertionError('no CLI: its time is up')):
                other.start()
                with self.assertRaisesRegex(help_chat.Unavailable, 'took too long'):
                    model_service.run({}, 'hang', timeout=60)
                other.join(10)
            self.assertLess(time.monotonic() - start, 5)
        self.assertEqual(out, {'slow': 'Said: slow'})
        self.assertIs(self.service.proc, proc)  # the same helper goes on
        self.assertIsNone(proc.poll())
        self.assertEqual(model_service.run({}, 'next'), 'Said: next')
        self.assertEqual(self.started(), 1)

    def test_a_hung_helper_is_stopped_its_other_turns_are_not_run_twice_and_the_next_starts_a_fresh_one(self):
        self.assertEqual(model_service.run({}, 'hello'), 'Said: hello')
        old = self.service.proc
        with mock.patch.object(model_service, 'LATE_SECONDS', 0.2), mock.patch.object(model_service, 'CANCEL_SECONDS', 0.3), \
                mock.patch.object(model_service, 'gateway_wait', side_effect=lambda t: 0.3 if t == 60 else 5):
            out, cli = {}, []
            def others():
                try:
                    out['hang'] = model_service.run({}, 'hang', timeout=30)  # sent, waiting on the Gateway
                except help_chat.Unavailable as error:
                    out['hang'] = str(error)
            other = threading.Thread(target=others)
            with mock.patch.object(help_chat, 'openclaw_model_run', side_effect=lambda *a, **k: cli.append(a[1])):
                other.start()
                time.sleep(0.1)
                start = time.monotonic()
                with self.assertRaisesRegex(help_chat.Unavailable, 'took too long'):
                    model_service.run({}, 'wedge', timeout=60)
                other.join(10)
            self.assertLess(time.monotonic() - start, 5)
        old.wait(5)  # stopped
        self.assertEqual(out, {'hang': 'Help can’t reach your model right now.'})
        self.assertEqual(cli, [])
        self.assertEqual(model_service.run({}, 'next'), 'Said: next')
        self.assertEqual(self.started(), 2)

    def test_a_turn_a_frozen_helper_never_took_goes_to_the_cli_once(self):
        """A short prompt fits the pipe, so its write returns, yet the frozen helper never reads it: it never says it
        sent it. When the turn's time is up and the helper doesn't confirm the stop, it is stopped, and the turn goes to
        the CLI once (it never reached the Gateway) instead of ending as "took too long". The sent one is not rerun."""
        self.assertEqual(model_service.run({}, 'hello'), 'Said: hello')
        old = self.service.proc
        self.addCleanup(lambda: old.poll() is None and old.kill())
        out, cli = {}, []
        def by_cli(config, text, model=None, thinking=None, timeout=None):
            cli.append(text)
            return 'CLI: ' + text
        def one(p, timeout):
            try:
                out[p] = model_service.run({}, p, timeout=timeout)
            except help_chat.Unavailable as error:
                out[p] = str(error)
        with mock.patch.object(model_service, 'WRITE_SECONDS', 0.5), mock.patch.object(model_service, 'CANCEL_SECONDS', 0.3), \
                mock.patch.object(help_chat, 'openclaw_model_run', side_effect=by_cli):
            frozen = threading.Thread(target=one, args=('freeze', 60), daemon=True)
            frozen.start()
            time.sleep(0.3)
            start = time.monotonic()
            one('small', 3)
            frozen.join(10)
            took = time.monotonic() - start
        self.assertEqual(out, {'freeze': 'Help can’t reach your model right now.', 'small': 'CLI: small'})
        self.assertEqual(cli, ['small'])
        self.assertLess(took, 5)
        old.wait(5)
        self.assertEqual(model_service.run({}, 'next'), 'Said: next')
        self.assertEqual(self.started(), 2)

    def test_the_cli_after_a_frozen_helper_gets_only_the_time_left(self):
        """A helper that has the prompt and says nothing of it is frozen (a reading one says `sent` within milliseconds):
        it is stopped after WRITE_SECONDS, and the CLI runs with what is left of the caller's time, so the turn never
        takes much longer than that time. A slow CLI uses all it gets; nothing is left after it."""
        self.assertEqual(model_service.run({}, 'hello'), 'Said: hello')
        old = self.service.proc
        self.addCleanup(lambda: old.poll() is None and old.kill())
        given = []
        def slow_cli(config, text, model=None, thinking=None, timeout=None):
            given.append(timeout)
            time.sleep(timeout)  # a CLI that uses all its time, then gives up as the CLI does
            raise help_chat.Unavailable(help_chat.t('Help took too long to answer. Try again.'))
        out = {}
        def one(p, t):
            try:
                out[p] = model_service.run({}, p, timeout=t)
            except help_chat.Unavailable as error:
                out[p] = str(error)
        with mock.patch.object(model_service, 'WRITE_SECONDS', 1), mock.patch.object(model_service, 'CANCEL_SECONDS', 0.3), \
                mock.patch.object(help_chat, 'openclaw_model_run', side_effect=slow_cli):
            frozen = threading.Thread(target=one, args=('freeze', 60), daemon=True)
            frozen.start()
            time.sleep(0.3)
            start = time.monotonic()
            one('small', 8)
            took = time.monotonic() - start
            frozen.join(10)
        self.assertEqual(out['small'], 'Help took too long to answer. Try again.')
        self.assertEqual(out['freeze'], 'Help can’t reach your model right now.')  # sent: not run again
        self.assertEqual(len(given), 1)
        self.assertGreater(given[0], 2)  # the time left after about a second's wait for the helper
        self.assertLess(given[0], 7.5)
        self.assertLess(took, 8 + 3)  # the caller's 8 s, and a moment

    def test_after_a_slow_start_the_gateway_gets_only_the_time_left(self):
        """A cold start of 3 s of a 4 s turn: the Gateway gets the 1 s left, so it gives up when the turn does. Before,
        it got the whole 4 s from when the helper read the prompt, and an answer it was paid for came after the turn
        had already given up on it and was thrown away."""
        self.service.env = dict(self.service.env, FAKE_START_DELAY='3')
        with mock.patch.object(model_service, 'LATE_SECONDS', 0.2), \
                mock.patch.object(help_chat, 'openclaw_model_run', side_effect=AssertionError('no CLI')):
            with self.assertRaisesRegex(help_chat.Unavailable, 'took too long'):
                model_service.run({}, 'slow35', timeout=4)
        self.assertIn('cut', self.starts.read_text())  # the Gateway's own wait ended it: nothing answered and thrown away
        self.assertEqual(self.started(), 1)  # not hung: the same helper goes on
        self.assertIsNone(self.service.proc.poll())

    def test_a_helper_that_stops_reading_holds_up_no_turn(self):
        """Its event loop froze: it reads no more prompts, so a long one fills the pipe and its write blocks. That
        write waits WRITE_SECONDS at most, and holds up no other turn: the helper counts as dead then. The turn it had
        sent ends as "can't reach", those it never got go to the CLI once, and the next turn starts a fresh helper."""
        self.assertEqual(model_service.run({}, 'hello'), 'Said: hello')
        old = self.service.proc
        self.addCleanup(lambda: old.poll() is None and old.kill())
        long = 'x' * 4_000_000  # more than any pipe holds
        with mock.patch.object(model_service, 'WRITE_SECONDS', 0.5, create=True):
            start = time.monotonic()
            out, cli = self.outcomes(('freeze', long, 'small'), delay=0.3, timeout=30)
            took = time.monotonic() - start
        name = lambda text: 'long' if text == long else text.replace(long, 'long')
        self.assertEqual({name(k): name(v) for k, v in out.items()},
                         {'freeze': 'Help can’t reach your model right now.', 'long': 'CLI: long', 'small': 'CLI: small'})
        self.assertEqual(sorted(map(name, cli)), ['long', 'small'])
        self.assertLess(took, 8)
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
        config = {own_chatgpt.FLAG: False}  # The Machine's own ChatGPT sign-in would be asked first
        for model, thinking in (('openai/GPT-5.5', None), ('openai/gpt-5.5@work', None), ('gpt-5.5', None),
                                (None, 'on'), (None, 'think-hard'), ('Work_API/gpt-5', None)):
            with self.subTest(model=model, thinking=thinking), \
                    mock.patch.object(help_chat, 'openclaw_model_run', return_value='From the CLI') as cli:
                self.assertEqual(model_service.run(config, 'hello', model, thinking, timeout=60), 'From the CLI')
                cli.assert_called_once_with(config, 'hello', model, thinking, timeout=60)
        with mock.patch('onboarding.openclaw_settings', return_value={'agents': {'entries': {'ops': {}}}}), \
                mock.patch.object(help_chat, 'openclaw_model_run', return_value='From the CLI'):
            self.assertEqual(model_service.run({}, 'hello'), 'From the CLI')
        with mock.patch.object(claude_print, 'ref', return_value='claude-cli/claude-sonnet-5'), \
                mock.patch.object(help_chat, 'openclaw_model_run', return_value='From Claude Code'):
            self.assertEqual(model_service.run({}, 'hello'), 'From Claude Code')
        self.assertEqual(self.started(), 0)
        for level in sorted(model_service.LEVELS):
            self.assertTrue(model_service.takes({}, 'work-api/gpt-6.1-sol', level), level)


class Agent(unittest.TestCase):
    """The agent the CLI answers on without --agent, as OpenClaw 2026.11.10 picks it (resolveAgentOperationAgentId:
    the `entries` roster before `list`, explicit ownership's system agent, the one marked default, the only one, else
    implicit `main`). The helper names `main`, so it takes a turn only when that is the CLI's agent too; None (the CLI
    refuses, or this can't be sure) leaves the turn to the CLI."""
    CASES = [
        (None, 'main'), ({}, 'main'), ({'agents': {'defaults': {'model': {'primary': 'openai/gpt-5.5'}}}}, 'main'),
        ({'agents': {'defaults': {'systemAgent': {'agentId': 'ops'}}}}, 'main'),  # only with explicit ownership
        ({'agents': {'ownership': 'explicit'}}, 'main'),
        ({'agents': {'ownership': 'explicit', 'defaults': {'systemAgent': {'agentId': 'ops'}}}}, 'main'),  # not on the roster
        # entries: read before list
        ({'agents': {'entries': {'main': {}}}}, 'main'),
        ({'agents': {'entries': {'ops': {'model': 'x/y'}}}}, 'ops'),
        ({'agents': {'entries': {'main': {}, 'ops': {'default': True}}}}, 'ops'),
        ({'agents': {'entries': {'Main': {}}}}, 'main'),
        ({'agents': {'entries': {'ops': {}, 'work': {}}}}, None),  # no single agent: the CLI refuses
        ({'agents': {'entries': {}}}, None),
        ({'agents': {'entries': None}}, None),
        ({'agents': {'entries': {'ops': {}}, 'list': [{'id': 'main'}]}}, 'ops'),
        ({'agents': {'entries': {'main': {}, 'ops': {}}, 'ownership': 'explicit', 'defaults': {'systemAgent': {'agentId': 'ops'}}}}, 'ops'),
        ({'agents': {'entries': {'main': {}, 'ops': {}}, 'ownership': 'explicit', 'defaults': {'systemAgent': {'agentId': 'main'}}}}, 'main'),
        ({'agents': {'entries': {'main': {'default': True}, 'ops': {'default': True}}}}, None),
        ({'agents': {'entries': {'main': {}, 'ops': {'default': 'yes'}}}}, None),  # only `true` marks it
        # list
        ({'agents': {'list': [{'id': 'main'}]}}, 'main'),
        ({'agents': {'list': [{'id': 'ops'}]}}, 'ops'),
        ({'agents': {'list': [{'id': 'main'}, {'id': 'ops', 'default': True}]}}, 'ops'),
        ({'agents': {'list': [{'id': 'main', 'default': True}, {'id': 'ops'}]}}, 'main'),
        ({'agents': {'list': []}}, None),
        # not plain enough to be sure: the CLI decides
        ({'agents': {'list': [{'id': 'ma in'}]}}, None),
        ({'agents': {'list': [{'name': 'no id'}]}}, None),
        ({'agents': {'$include': './agents.json'}}, None),
        ({'$include': './more.json'}, None),
    ]

    def test_the_agent_is_picked_as_the_cli_picks_it(self):
        for settings, expected in self.CASES:
            with self.subTest(settings):
                self.assertEqual(model_service.agent_id(settings), expected)

    def test_the_helper_takes_a_turn_only_on_the_cli_s_own_agent(self):
        temp = tempfile.TemporaryDirectory(); self.addCleanup(temp.cleanup)
        path = Path(temp.name) / 'openclaw.json'
        for settings, expected in self.CASES:
            with self.subTest(settings):
                if settings is None:
                    path.unlink(missing_ok=True)
                else:
                    path.write_text(json.dumps(settings))
                with mock.patch.dict(os.environ, {'OPENCLAW_CONFIG_PATH': str(path)}):
                    self.assertIs(model_service.takes({}, 'openai/gpt-5.5', 'low'), expected == 'main')


class Wiring(unittest.TestCase):
    def test_one_helper_per_process_started_only_when_needed(self):
        self.assertTrue(model_service.SCRIPT.exists())
        with mock.patch.dict(model_service._services, clear=True):
            one = model_service.service({'openclaw': '/opt/oc/bin/openclaw'})
            self.assertIs(model_service.service({'openclaw': '/opt/oc/bin/openclaw'}), one)
            self.assertEqual(one.command[1], str(model_service.SCRIPT))
            self.assertIsNone(one.proc)  # nothing starts until a turn or warm()

    def test_search_and_help_turns_go_through_the_helper(self):
        self.assertIn('model_service.run(self.config, text, model, thinking, timeout=search_ask.TIMEOUT, purpose=\'search_answer\', asked=True)', (ROOT / 'machine/app/search_ask.py').read_text())
        self.assertIn('model_service.run(self.config, text, model, thinking, timeout=search_ask.PLAN_TIMEOUT, purpose=\'search_plan\', asked=True)', (ROOT / 'machine/app/search_ask.py').read_text())
        self.assertIn('run=run, config=self.config', (ROOT / 'machine/app/support.py').read_text())  # none but a stand-in: help_chat's own

    # The registry-wide checks (every one-shot place goes through model_service.run, none starts the CLI itself) look
    # over the whole repository, so they run on every change: tests/test_architecture.py, OneShotModelTurns.


if __name__ == '__main__':
    unittest.main()
