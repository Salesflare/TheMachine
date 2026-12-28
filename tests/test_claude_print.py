"""One-shot turns on a Claude sign-in (machine/models/claude_print.py): Help and the other one-shot features failed there with "No API
key found", since `infer model run` never takes the Claude CLI route. A stand-in Claude Code only: nothing is sent."""
import json
import os
import subprocess
import tempfile
import unittest
from pathlib import Path
from unittest import mock

from machine import claude_plan
from machine.models import claude_print
from machine.help import chat as help_chat
import model_service
from machine import openclaw_cli


class Answer:
    def __init__(self, returncode=0, stdout='', stderr=''):
        self.returncode, self.stdout, self.stderr = returncode, stdout, stderr


def reply(text='OK', error=False):
    return Answer(1 if error else 0, json.dumps({'type': 'result', 'is_error': error, 'result': text}))


class ClaudePrint(unittest.TestCase):
    def setUp(self):
        self.temp = tempfile.TemporaryDirectory(); self.addCleanup(self.temp.cleanup)
        self.made = 0

    def config(self, model, models=None):
        self.made += 1
        path = Path(self.temp.name) / f'openclaw-{self.made}.json'
        path.write_text(json.dumps({'agents': {'defaults': {'model': {'primary': model}, 'models': models or {}}}}))
        return {'openclaw': 'oc', 'claude': '/opt/claude', 'openclaw_config': str(path)}

    def test_only_the_claude_cli_route_goes_through_claude_code(self):
        pinned = {'anthropic/*': {'agentRuntime': {'id': 'claude-cli'}}}
        self.assertEqual(claude_print.ref(self.config('anthropic/claude-opus-5-5', pinned)), 'anthropic/claude-opus-5-5')
        self.assertEqual(claude_print.ref(self.config('claude-cli/claude-opus-5-5')), 'claude-cli/claude-opus-5-5')
        self.assertEqual(claude_print.ref(self.config('openai/gpt-6.1-sol', pinned), 'anthropic/claude-sonnet-5'), 'anthropic/claude-sonnet-5')
        self.assertIsNone(claude_print.ref(self.config('anthropic/claude-opus-5-5')))  # an API key
        self.assertIsNone(claude_print.ref(self.config('openai/gpt-6.1-sol')))
        self.assertIsNone(claude_print.ref(self.config('claude-cli/claude-opus-5-5'), 'openai/gpt-6.1-sol'))

    def test_a_bare_turn_no_tools_no_settings_the_prompt_on_stdin_and_no_api_key(self):
        seen = {}
        def call(args, **kw):
            seen.update(args=args, **kw)
            return reply('OK.')
        with mock.patch.dict(os.environ, {'ANTHROPIC_API_KEY': 'x', 'ANTHROPIC_BASE_URL': 'y', 'HOME': os.environ.get('HOME', '/')}):
            self.assertEqual(claude_print.run({'claude': '/opt/claude'}, 'Reply with OK.', 'anthropic/claude-opus-5-5', 'off', call=call), 'OK.')
        args = seen['args']
        self.assertEqual(args[:2], ['/opt/claude', '-p'])
        self.assertEqual(args[args.index('--model') + 1], 'claude-opus-5-5')
        self.assertEqual(args[args.index('--tools') + 1], '')
        self.assertEqual(args[args.index('--setting-sources') + 1], '')
        self.assertEqual(args[args.index('--effort') + 1], 'low')
        for flag in ('--strict-mcp-config', '--disable-slash-commands', '--no-session-persistence'):
            self.assertIn(flag, args)
        self.assertNotIn('Reply with OK.', args)
        self.assertEqual(seen['input'], 'Reply with OK.')
        self.assertFalse({'ANTHROPIC_API_KEY', 'ANTHROPIC_BASE_URL'} & set(seen['env']))
        self.assertEqual(seen['env']['DISABLE_PROMPT_CACHING'], '1')  # nobody asks anything after it: a plan would pay twice to keep it
        self.assertFalse(os.path.exists(seen['cwd']))  # an empty folder, gone afterwards

    def test_a_setup_token_sign_in_in_its_user_settings_is_handed_on_and_nothing_else(self):
        # the cloud's agent keeps a hosted Machine's year-long sign-in there; a turn here reads no settings file
        home = Path(self.temp.name) / 'home'
        (home / '.claude').mkdir(parents=True)
        seen = {}
        def call(args, **kw):
            seen.update(kw)
            return reply('OK.')
        with mock.patch.dict(os.environ, {'HOME': str(home), 'CLAUDE_CODE_OAUTH_TOKEN': 'from-the-environment'}):
            claude_print.run({'claude': 'c'}, 'x', 'claude-cli/m', call=call)
            self.assertNotIn('CLAUDE_CODE_OAUTH_TOKEN', seen['env'])  # cleared, as OpenClaw does
            (home / '.claude' / 'settings.json').write_text(json.dumps({'env': {'CLAUDE_CODE_OAUTH_TOKEN': 'sk-ant-oat01-kept', 'OTHER': 'x'}}))
            claude_print.run({'claude': 'c'}, 'x', 'claude-cli/m', call=call)
            self.assertEqual(seen['env']['CLAUDE_CODE_OAUTH_TOKEN'], 'sk-ant-oat01-kept')
            self.assertNotIn('OTHER', seen['env'])
            # the AI's check signs in as OpenClaw's Gateway does, which never gets that token: it said ok while every
            # Gateway turn was "Not logged in" (2026-11-27)
            claude_print.run({'claude': 'c'}, 'x', 'claude-cli/m', call=call, gateway=True)
            self.assertNotIn('CLAUDE_CODE_OAUTH_TOKEN', seen['env'])
            for broken in ('not json', '[]', '{"env": []}'):
                (home / '.claude' / 'settings.json').write_text(broken)
                claude_print.run({'claude': 'c'}, 'x', 'claude-cli/m', call=call)
                self.assertNotIn('CLAUDE_CODE_OAUTH_TOKEN', seen['env'])

    def test_the_ai_s_check_and_the_fallback_checks_sign_in_as_the_gateway_does(self):
        import model_fallback
        with mock.patch.object(claude_print, 'run', return_value='OK') as run:
            self.assertTrue(model_fallback.turn(self.config('claude-cli/claude-opus-5-5'))[0])
        self.assertIs(run.call_args.kwargs.get('gateway'), True)  # one-shot features keep the hand-on (the test above)

    def test_a_machine_signed_in_with_a_token_is_not_called_signed_out(self):
        # Where its work doesn't go through OpenClaw's Gateway, the check signs in as that work does: with the token of
        # `claude setup-token`, which is only in Claude Code's user settings
        import model_check
        from machine import ours_first
        home = Path(self.temp.name) / 'token'
        (home / '.claude').mkdir(parents=True)
        (home / '.claude' / 'settings.json').write_text(json.dumps({'env': {'CLAUDE_CODE_OAUTH_TOKEN': 'made-up'}}))

        def call(args, **kw):
            return reply('OK.') if kw['env'].get('CLAUDE_CODE_OAUTH_TOKEN') == 'made-up' else reply('Not logged in · Please run /login', True)
        model = 'claude-cli/claude-opus-5-5'
        with mock.patch.dict(os.environ, {'HOME': str(home)}):
            for off, own, fine in ((True, False, True), (False, True, True), (False, False, False)):  # the last: OpenClaw does the work, and hasn't that token
                with self.subTest(openclaw_off=off, own_engine=own), mock.patch.object(ours_first, 'runs', return_value=own), \
                        mock.patch.object(claude_print.subprocess, 'run', call):
                    config = {**self.config(model), 'openclaw_off': off, 'own_loop': own}
                    found = model_check.check(None, config, model, '2026-12-27T10:00:00+00:00')
                    self.assertEqual((found['ok'], model_check.signed_out(found, model)), (fine, not fine))

    def test_a_model_the_plan_lacks_goes_on_with_the_next_one_down_for_a_day(self):
        config, asked = self.config('claude-cli/claude-opus-5-5'), []
        gone = {'type': 'result', 'is_error': True, 'api_error_status': 404, 'api_error_type': 'not_found_error', 'result': "There's an issue with the selected model."}

        def call(args, **_):
            asked.append(args[args.index('--model') + 1])
            return Answer(1, json.dumps(gone)) if asked[-1] in lacks else reply('Fine.')
        self.addCleanup(claude_plan.reset)
        lacks = {'claude-opus-5-5'}
        with mock.patch.object(claude_plan.openclaw_off, 'on', return_value=True), mock.patch.object(claude_plan.claude_signin, 'stamp', return_value=1) as signed:
            say = lambda: claude_print.run(config, 'Hi', 'claude-cli/claude-opus-5-5', call=call)  # noqa: E731
            self.assertEqual([say(), say(), asked], ['Fine.', 'Fine.', ['claude-opus-5-5', 'claude-sonnet-5-6', 'claude-sonnet-5-6']])
            lacks.add('claude-sonnet-5-6')
            asked.clear()
            self.assertEqual([say(), asked], ['Fine.', ['claude-sonnet-5-6', 'claude-haiku-5-5']])
            with mock.patch.object(claude_plan.time, 'monotonic', return_value=claude_plan.time.monotonic() + claude_plan.KEPT):
                self.assertEqual(claude_plan.there(config, 'claude-cli/claude-opus-5-5'), 'claude-opus-5-5')
            signed.return_value = 2  # another sign-in, maybe another plan
            self.assertEqual(claude_plan.there(config, 'claude-cli/claude-opus-5-5'), 'claude-opus-5-5')
            signed.return_value = 1
            lacks.add('claude-haiku-5-5')
            with self.assertRaisesRegex(claude_print.Failed, 'issue with the selected model'):
                say()
            claude_plan.reset()
            claude_plan.lacks('claude-haiku-4-5')
            self.assertIsNone(claude_plan.there(config, 'claude-cli/claude-haiku-4-5'))  # never a bigger one
        asked.clear()
        for fault in ({**gone, 'api_error_status': 529, 'api_error_type': 'overloaded_error'}, {**gone, 'api_error_type': None, 'api_error': 'usage_limit_reached'}):
            claude_plan.reset()
            with mock.patch.object(claude_plan.openclaw_off, 'on', return_value=True), self.assertRaises(claude_print.Failed):
                claude_print.run(config, 'Hi', 'claude-cli/claude-opus-5-5', call=lambda args, **_: Answer(1, json.dumps(fault)))
            self.assertFalse(claude_plan.lacking('claude-opus-5-5'))
        claude_print._limit.update(until=0.0, at=0.0)
        with self.assertRaises(claude_print.Failed):  # beside OpenClaw it is OpenClaw's to take
            claude_print.run(config, 'Hi', 'claude-cli/claude-opus-5-5', call=call)
        self.assertEqual(asked, ['claude-opus-5-5'])

    def test_without_the_data_kept_the_model_before_it_answers_also_beside_openclaw(self):
        self.addCleanup(claude_plan.reset)
        config, asked = self.config('claude-cli/claude-opus-5-6'), []
        gone = {'type': 'result', 'is_error': True, 'result': 'API Error: 400 In order to access this model, your organization or workspace must have data retention enabled.'}

        def call(args, **_):
            asked.append(args[args.index('--model') + 1])
            return Answer(1, json.dumps(gone)) if asked[-1] == 'claude-opus-5-6' else reply('Fine.')
        for off in (False, True):
            claude_plan.reset()
            asked.clear()
            with self.subTest(off=off), mock.patch.object(claude_plan.openclaw_off, 'on', return_value=off):
                say = lambda: claude_print.run(config, 'Hi', 'claude-cli/claude-opus-5-6', call=call)  # noqa: E731
                self.assertEqual([say(), say(), asked], ['Fine.', 'Fine.', ['claude-opus-5-6', 'claude-opus-5-5', 'claude-opus-5-5']])

    def test_a_model_an_organization_keeps_from_its_people(self):
        """The program answers with a Sonnet instead, and says so in one line: Opus 5.5 does the work, and the program's choice only once that is off too."""
        self.addCleanup(claude_plan.reset)
        config, asked, off = self.config('claude-cli/claude-opus-5-6'), [], {'claude-opus-5-6'}

        def call(args, **_):
            asked.append(name := args[args.index('--model') + 1])
            line = {'type': 'system', 'subtype': 'informational', 'model_restriction': {'requested_model': name, 'effective_model': 'claude-sonnet-5-6', 'at': 'start'}}
            return Answer(0, (json.dumps(line) + '\n' if name in off else '') + json.dumps({'type': 'result', 'is_error': False, 'result': 'Sonnet' if name in off else name}))
        with mock.patch.object(claude_plan.openclaw_off, 'on', return_value=False):
            say = lambda: claude_print.run(config, 'Hi', 'claude-cli/claude-opus-5-6', call=call)  # noqa: E731
            self.assertEqual([say(), say(), asked], ['claude-opus-5-5', 'claude-opus-5-5', ['claude-opus-5-6', 'claude-opus-5-5', 'claude-opus-5-5']])
            off.add('claude-opus-5-5')
            self.assertEqual(say(), 'Sonnet')

    def test_a_limit_waits_until_the_end_the_program_names_else_a_while(self):
        config, now = self.config('claude-cli/claude-opus-5-5'), int(claude_print.time.time())
        self.addCleanup(claude_print._limit.update, until=0.0, at=0.0, guess=True)
        said = json.dumps({'type': 'result', 'is_error': True, 'api_error': 'usage_limit_reached', 'result': 'At your limit.'})
        event = lambda status, end: json.dumps({'type': 'rate_limit_event', 'rate_limit_info': {'status': status, 'resetsAt': end}})  # noqa: E731
        for lines, until, guess in (([event('allowed_warning', now + 9), event('rejected', now + 7200), said], now + 7200, False),
                                    ([said], now + claude_print.LIMIT_REST, True), ([event('rejected', now - 60), said], now + claude_print.LIMIT_REST, True)):
            with self.assertRaises(claude_print.Limited):
                claude_print.run(config, 'Hi', 'claude-cli/claude-opus-5-5', call=lambda args, **_: Answer(1, '\n'.join(lines)))
            found = claude_print.pause(config)
            self.assertAlmostEqual(found['until'], until, delta=5)
            self.assertEqual(found['guess'], guess)

    def test_its_own_error_or_why_there_was_none(self):
        fail = lambda answer: (lambda args, **kw: answer)
        with self.assertRaisesRegex(claude_print.Failed, 'selected model'):
            claude_print.run({'claude': 'c'}, 'x', 'claude-cli/m', call=fail(reply("There's an issue with the selected model (m).", True)))
        with self.assertRaisesRegex(claude_print.Failed, 'Not logged in'):
            claude_print.run({'claude': 'c'}, 'x', 'claude-cli/m', call=fail(Answer(1, '', 'Not logged in. Run claude login.')))
        with self.assertRaisesRegex(claude_print.Failed, 'empty answer'):
            claude_print.run({'claude': 'c'}, 'x', 'claude-cli/m', call=fail(reply(' ')))
        def gone(args, **kw):
            raise OSError('missing')
        with self.assertRaisesRegex(claude_print.Failed, 'could not be started'):
            claude_print.run({'claude': 'c'}, 'x', 'claude-cli/m', call=gone)
        with mock.patch.object(claude_print, 'binary', return_value=None), self.assertRaisesRegex(claude_print.Failed, 'not installed'):
            claude_print.run({}, 'x', 'claude-cli/m', call=gone)

    def test_help_and_the_other_one_shot_turns_take_it_on_a_claude_sign_in(self):
        config = self.config('claude-cli/claude-opus-5-5')
        calls = []
        def stand_in(args, **kw):
            calls.append(args)
            self.assertEqual(args[0], '/opt/claude')  # never `infer model run`
            return reply('A short answer.')
        with mock.patch.object(subprocess, 'run', side_effect=stand_in):
            self.assertEqual(help_chat.openclaw_model_run(config, 'question'), 'A short answer.')
            self.assertEqual(model_service.run(config, 'question'), 'A short answer.')  # never the helper's Gateway call
        self.assertEqual(len(calls), 2)
        with mock.patch.object(subprocess, 'run', side_effect=subprocess.TimeoutExpired('claude', 1)):
            with self.assertRaisesRegex(help_chat.Unavailable, 'too long'):
                help_chat.openclaw_model_run(config, 'question')
        with mock.patch.object(subprocess, 'run', return_value=reply('Not logged in', True)):
            with self.assertRaisesRegex(help_chat.Unavailable, 'reach your model'):
                help_chat.openclaw_model_run(config, 'question')
        # Keys and the ChatGPT sign-in keep `infer model run`
        seen = []
        def infer(args, **kw):
            seen.append(args)
            return Answer(0, json.dumps({'ok': True, 'outputs': [{'text': 'Hi'}]}))
        with mock.patch.object(openclaw_cli, '_run', side_effect=infer):
            self.assertEqual(help_chat.openclaw_model_run(self.config('openai/gpt-6.1-sol'), 'question'), 'Hi')
        self.assertEqual(seen[0][1:4], ['infer', 'model', 'run'])


if __name__ == '__main__':
    unittest.main()
