"""The AI's real check before the first look (model_check.py, App.model_check_run, the first look's gate and fallback):
a sign-in that exists is not enough, one tiny fixed call must answer first. 2026-10-27: a new owner's first look started
while the Claude sign-in was still finishing, its tries failed, and the first to-do came 9.7 hours later. A stand-in
model and fake mail only: no Gateway, no model call, nothing is sent."""
import datetime as dt
import importlib.util
import json
import os
import re
import subprocess
import tempfile
import time
import unittest
from pathlib import Path
from unittest import mock
from unittest.mock import patch

import model_check as mc
from seams import patch_everywhere  # noqa: E402

spec = importlib.util.spec_from_file_location('model_check_assistant', Path(__file__).parent.parent.joinpath('assistant.py'))
a = importlib.util.module_from_spec(spec); spec.loader.exec_module(a)

MAIN, OTHER = 'claude-cli/claude-opus-5-5', 'openai-codex/gpt-6.1-sol'


class Runner:
    def __init__(self, *results): self.results = list(results); self.requests = []
    def __call__(self, request): self.requests.append(request); return {'status': self.results.pop(0)}


class StandIn:
    """The stand-in model: answers per model ref (None: the main model) with (ok, error), and counts the calls."""
    def __init__(self, **answers): self.answers, self.calls = answers, []
    def __call__(self, config, model=None):
        self.calls.append(model)
        return self.answers.get(model or 'main', (False, 'no answer'))


class Answer:
    def __init__(self, returncode=0, stdout='', stderr=''):
        self.returncode, self.stdout, self.stderr = returncode, stdout, stderr


def mail(source_id, days_ago=1):
    when = (dt.datetime.now(dt.timezone.utc) - dt.timedelta(days=days_ago)).isoformat()
    return {'account_id': 'work', 'source_id': source_id, 'kind': 'gmail.message', 'occurred_at': when, 'title': 'Pricing question',
            'body': 'Can you confirm?', 'metadata': {'from': 'Sam Example <sam@example.com>'}, 'deleted': False}


class Limit(unittest.TestCase):
    def test_a_limit_and_no_credits_are_told_apart_from_the_providers_words(self):
        cases = {
            'You have hit your ChatGPT usage limit (plus plan). Try again in ~87 min.': 'limit',
            # Gemini's per-minute limit, in OpenAI's words for no credits: the code says which
            '429 You exceeded your current quota, please check your plan and billing details.': 'limit',
            'Insufficient credits. Add more using https://openrouter.ai/settings/credits': 'quota',
            'You have reached your spending limit.': 'quota', 'billing_hard_limit_reached': 'quota',
            'Billing hard limit has been reached': 'quota', '402 Payment Required': 'quota', 'HTTP 402': 'quota',
            'max_tokens limit exceeded': None, 'Input exceeds the context length limit: limit exceeded': None,
            'This model\'s maximum context window is 128000 tokens. Rate limit reached.': None,
            'Claude AI usage limit reached|1795975200': 'limit',
            'Rate limit reached for gpt-6 in organization org-x on tokens per min. Please try again in 20s.': 'limit',
            '429 Too Many Requests': 'limit',
            '429 {"error":{"code":"insufficient_quota"}}': 'quota',
            'Your credit balance is too low to access the Anthropic API.': 'quota',
            '⚠️ OpenAI returned a billing error — check your account\'s balance and usage limits before trying again.': 'quota',
            '401 Unauthorized: OAuth token has expired.': None, 'No answer within 90 seconds.': None, '': None, None: None,
        }
        for words, kind in cases.items():
            self.assertEqual(mc.limit(words), kind, words)

    def test_the_limit_words_are_the_ones_a_runs_failure_is_read_by(self):
        """One list: preparation-run.mjs reads a review's or preparation's failure by the same words."""
        source = Path(__file__).parent.parent.joinpath('helpers', 'preparation-run.mjs').read_text()
        usage = re.search(r'^const USAGE_LIMIT=/(.+)/i;$', source, re.M).group(1)
        rate = re.search(r"else if\(/(.+)/i\.test\(text\)\)\{error='rate_limited'", source).group(1)
        self.assertEqual((mc.USAGE_LIMIT.pattern, mc.RATE_LIMIT.pattern), (usage, rate))
        auth = re.search(r"^  \[/(.+)/i,'auth_failed'\],$", source, re.M).group(1)
        self.assertEqual(mc.AUTH.pattern, auth)


class FreeTier(unittest.TestCase):
    """2026-12: a hosted Machine on a free-tier Gemini key: its checks alternated a rate limit and a timeout, reviews
    waited at the limit over and over, and nothing said that waiting would never help: a key with billing, or Included
    AI, does."""
    GEMINI = 'google/gemini-test'
    # Gemini's words without its rate-limits link: a link through a docs folder reads to test_select as a doc this test opens
    WORDS = ('Gemini API error (429 Too Many Requests): {"error": {"code": 429, "status": "RESOURCE_EXHAUSTED", "message": '
             '"You exceeded your current quota, please check your plan and billing details. To monitor your current usage, '
             'head to: https://ai.dev/usage?tab=rate-limit. * Quota exceeded for metric: '
             'generativelanguage.googleapis.com/generate_content_free_tier_requests, limit: 0, model: gemini-test"}}')

    def check(self, answer, found=None, model=GEMINI):
        return mc.check(found, {}, model, '2026-12-13T10:00:00+00:00', run=lambda config, model: answer)

    def test_the_quota_name_survives_as_free_tier_words_within_the_cut(self):
        error = mc.short_error(self.WORDS)
        self.assertLessEqual(len(error), mc.ERROR_CHARS)
        self.assertIn('free tier', error)
        self.assertNotIn('generate_content_free_tier_requests', error)
        self.assertEqual(mc.limit(error), 'limit')

    def test_a_free_tier_limit_is_marked_by_its_words_or_on_a_gemini_key(self):
        error = mc.short_error(self.WORDS)
        self.assertTrue(self.check((False, error), model='openai/gpt-test')['free_tier'])
        # OpenClaw's rewording of Gemini's 429: on a Gemini key that is the free tier too
        self.assertTrue(self.check((False, '⚠️ The AI service needs a short break. Please try again in ~60 min.'))['free_tier'])
        for answer, model in (((False, 'Rate limit reached. Try again in 20s.'), 'openai/gpt-test'),  # a paid key's hiccup
                              ((False, 'insufficient_quota'), self.GEMINI),  # out of credits: add credits
                              ((False, 'Rate limit reached.'), 'google-gemini-cli/gemini-test'),  # a sign-in, not a key
                              ((False, '401 Unauthorized'), self.GEMINI), ((True, None), self.GEMINI)):
            self.assertNotIn('free_tier', self.check(answer, model=model), (answer, model))

    def test_a_timeout_after_a_limit_keeps_the_limit(self):
        first = self.check((False, 'needs a short break'))
        timed_out = self.check((False, mc.NOT_REACHED[0]), first)
        self.assertEqual((timed_out['error'], timed_out['limit'], timed_out['failed']), ('needs a short break', 'limit', 2))
        self.assertTrue(timed_out['free_tier'])
        # a timeout with no limit before it stays a timeout, and so does one after a check of another model
        self.assertNotIn('limit', self.check((False, mc.NOT_REACHED[0]), self.check((False, 'boom'))))
        self.assertNotIn('limit', self.check((False, mc.NOT_REACHED[0]), {**first, 'model': 'google/other'}))


class Probe(unittest.TestCase):
    def test_one_fixed_prompt_and_the_providers_own_error_without_keys(self):
        seen = []
        def run(args, **kw):
            seen.append(args)
            return Answer(1, json.dumps({'ok': False, 'error': {'message': 'invalid x-api-key sk-ant-abc123def456 for user sam@example.com'}}))
        ok, error = mc.probe({}, None, run=run)
        self.assertFalse(ok)
        self.assertIn('invalid x-api-key', error)
        self.assertNotIn('sk-ant-abc123def456', error)
        self.assertNotIn('sam@example.com', error)
        self.assertEqual(seen[0][seen[0].index('--prompt') + 1], mc.PROMPT)  # nothing of the owner's goes out
        self.assertNotIn('--model', seen[0])
        self.assertEqual(mc.probe({}, OTHER, run=lambda args, **kw: Answer(0, json.dumps({'ok': True, 'outputs': [{'text': 'OK'}]}))), (True, None))
        # Exit 0 with nothing said (a CLI's empty response) is no answer; stderr says why
        ok, error = mc.probe({}, None, run=lambda args, **kw: Answer(0, '{"ok": true, "outputs": []}', 'cli terminal failure\nCLI backend returned an empty response.'))
        self.assertFalse(ok)
        self.assertIn('empty response', error)
        def slow(args, **kw):
            raise subprocess.TimeoutExpired(args, 90)
        self.assertEqual(mc.probe({}, None, run=slow), (False, 'No answer within 90 seconds.'))

    def test_a_turn_that_got_no_slot_is_not_checked(self):
        """Another `openclaw` command held the only slot all along: the check never ran, so it is no failure."""
        from machine import openclaw_cli
        def busy(args, **kw):
            raise openclaw_cli.SlotBusy(args, 90)
        with self.assertRaises(openclaw_cli.SlotBusy):
            mc.probe({}, None, run=busy)
        self.assertIsNone(mc.model_fallback.probe({}, OTHER, busy))  # neither works nor failed
        health = mc.model_fallback.Health(check=lambda config, model: None)
        self.assertIsNone(health.refresh({}, [OTHER]))
        self.assertEqual(health.seen[OTHER], {})  # not counted as tried: the next round checks it


class Routes(unittest.TestCase):
    """2026-11-16: every Machine on a Claude sign-in failed the check ("No API key found for provider anthropic"):
    `infer model run` never takes the Claude CLI route, while reviews ran fine through Claude Code. A Gateway agent turn
    fixed it at about 48,000 tokens a check; Claude Code's own print mode takes about 550."""
    def setUp(self):
        self.temp = tempfile.TemporaryDirectory(); self.addCleanup(self.temp.cleanup)
        self.made = 0

    def config(self, model, models=None):
        self.made += 1
        path = Path(self.temp.name) / f'openclaw-{self.made}.json'
        path.write_text(json.dumps({'agents': {'defaults': {'model': {'primary': model}, 'models': models or {}}}}))
        return {'openclaw': 'oc', 'claude': '/opt/claude', 'openclaw_config': str(path)}

    def claude_reply(self, text='OK.', error=False):
        return Answer(1 if error else 0, json.dumps({'type': 'result', 'is_error': error, 'result': text}))

    def test_a_claude_sign_in_is_checked_through_claude_code_alone_on_that_model(self):
        pinned = {'anthropic/*': {'agentRuntime': {'id': 'claude-cli'}}}
        for config, model, name in ((self.config('anthropic/claude-opus-5-5', pinned), None, 'claude-opus-5-5'),
                                    (self.config(MAIN), None, 'claude-opus-5-5'),
                                    (self.config(OTHER, pinned), 'anthropic/claude-sonnet-5', 'claude-sonnet-5')):
            seen = []
            def run(args, **kw):
                seen.append((args, kw))
                return self.claude_reply()
            self.assertEqual(mc.probe(config, model, run=run), (True, None))
            self.assertEqual(len(seen), 1)  # no Gateway session to make or delete
            args, kw = seen[0]
            self.assertEqual(args[:2], ['/opt/claude', '-p'])
            self.assertEqual(args[args.index('--model') + 1], name)
            self.assertEqual(args[args.index('--tools') + 1], '')
            self.assertEqual(kw['input'], mc.PROMPT)  # nothing of the owner's goes out
            self.assertNotIn('infer', args)

    def test_on_the_claude_route_claude_codes_own_error_or_a_timeout_is_no_answer(self):
        config = self.config(MAIN)
        self.assertEqual(mc.probe(config, None, run=lambda args, **kw: self.claude_reply(' ')), (False, 'Claude Code gave an empty answer.'))
        self.assertEqual(mc.probe(config, None, run=lambda args, **kw: self.claude_reply('Not logged in. Please run /login', True)),
                         (False, 'Not logged in. Please run /login'))
        def slow(args, **kw):
            raise subprocess.TimeoutExpired(args, 90)
        self.assertEqual(mc.probe(config, None, run=slow), (False, 'No answer within 90 seconds.'))
        def gone(args, **kw):
            raise OSError('missing')
        self.assertEqual(mc.probe(config, None, run=gone), (False, 'Claude Code could not be started.'))
        self.assertFalse(mc.model_fallback.probe(config, None, lambda args, **kw: self.claude_reply('x', True)))
        self.assertTrue(mc.model_fallback.probe(config, None, lambda args, **kw: self.claude_reply()))

    def test_keys_and_the_chatgpt_sign_in_keep_the_raw_model_call(self):
        pinned = {'openai/gpt-6.1-sol': {'agentRuntime': {'id': 'openclaw'}}, 'anthropic/*': {'agentRuntime': {'id': 'claude-cli'}}}
        for config, model in ((self.config('openai/gpt-6.1-sol', pinned), None), (self.config('anthropic/claude-opus-5-5'), None),
                              (self.config(MAIN), OTHER), (self.config('work-api/gpt-6.1-sol'), None)):
            seen = []
            def run(args, **kw):
                seen.append(args)
                return Answer(0, json.dumps({'ok': True, 'outputs': [{'text': 'OK'}]}))
            self.assertEqual(mc.probe(config, model, run=run), (True, None))
            self.assertEqual(len(seen), 1)
            self.assertEqual(seen[0][:6], ['oc', 'infer', 'model', 'run', '--gateway', '--json'])
            self.assertEqual('--model' in seen[0], bool(model))


class WarmUp(unittest.TestCase):
    def test_gateway_rpcs_only_and_the_throwaway_session_is_always_deleted(self):
        seen = []
        def run(args, **kw):
            seen.append(args)
            return Answer(1 if args[3] == 'tools.effective' else 0)
        ok, seconds = mc.warm_up({'openclaw': 'oc'}, run=run, clock=iter([10.0, 12.5]).__next__)
        self.assertEqual((ok, seconds), (False, 2.5))
        self.assertEqual([s[:4] for s in seen], [['oc', 'gateway', 'call', m] for m in ('sessions.create', 'tools.effective', 'sessions.delete')])
        self.assertEqual(json.loads(seen[2][seen[2].index('--params') + 1]), {'key': mc.WARM_KEY, 'deleteTranscript': True})
        self.assertFalse(any(word in s for s in seen for word in ('agent', 'infer', 'chat.send')))  # no model call
        def gone(args, **kw):
            raise OSError('no openclaw')
        self.assertFalse(mc.warm_up({}, run=gone)[0])


class Check(unittest.TestCase):
    def setUp(self):
        self.temp = tempfile.TemporaryDirectory(); self.addCleanup(self.temp.cleanup)
        self.store = a.Store(Path(self.temp.name) / 'events.sqlite')
        self.openclaw = Path(self.temp.name) / 'openclaw.json'
        self.openclaw.write_text(json.dumps({'agents': {'defaults': {'model': MAIN}}}))
        self.app = object.__new__(a.App); self.app.store = self.store
        self.app.batch_review_on = lambda: False  # the agent turn (batched runs: test_review_batch_calls.py)
        self.app.config = {'accounts': [{'id': 'gateway', 'service': 'gateway'}, {'id': 'work', 'service': 'gmail'}],
                           'review_worker': {'enabled': False}, 'delivery_enabled': False, 'openclaw_config': str(self.openclaw)}
        self.ready = True  # a sign-in or key exists (OpenClaw's `models status`)
        for name, value in (('main_model', lambda *x: MAIN), ('model_ready', lambda *x, **k: self.ready)):
            p = patch_everywhere(a, name, side_effect=value); p.start(); self.addCleanup(p.stop)
        self.app.chat_catalog = type('Catalog', (), {'refresh': lambda s, config: [{'ref': MAIN}, {'ref': OTHER}]})()
        self.store.commit_page('work', {}, [mail(f'm{n}', days_ago=3) for n in range(5)])

    def later(self, minutes):
        return patch_everywhere(a, 'now', return_value=(dt.datetime.now(dt.timezone.utc) + dt.timedelta(minutes=minutes)).isoformat(timespec='seconds'))

    def look(self, minutes=0):
        with self.later(minutes), self.store.connect() as db:
            return self.app.first_look(db)

    def checked(self, model, minutes=0):
        with self.later(minutes):
            return self.app.model_check_run(MAIN, True, model)

    def due(self, minutes=0):
        with self.later(minutes), self.store.connect() as db:
            return mc.due(mc.last(db), MAIN, mc.sign_in_stamp(self.app.config), dt.datetime.fromisoformat(a.now()))

    def test_our_own_sign_in_that_openai_ended_is_checked_although_nothing_is_ready(self):
        """Without OpenClaw nobody else says it: this check does, to the owner and in health (signed_out)."""
        self.ready = False
        for config, view, checked in (({'openclaw_off': True}, {'ended': True}, True), ({'openclaw_off': True}, {'ended': False}, False), ({}, {'ended': True}, False)):
            with self.subTest(config=config, view=view), mock.patch.dict(self.app.config, config), mock.patch('machine.app.first_look.own_chatgpt.status', return_value=view), \
                    mock.patch.object(self.app, 'model_check_run') as run:
                thread = self.app.model_check_kick()
                if thread:
                    thread.join(5)
                self.assertIs(run.called, checked)

    def test_a_sign_in_still_pending_checks_nothing_and_the_first_look_waits(self):
        self.ready = False
        self.assertEqual(self.look()['why'], 'model')
        self.assertIsNone(self.app.model_check_kick())  # no sign-in yet: no call
        self.ready = True
        # Signed in, not checked yet: the first look still waits, for the check, not for a sign-in
        look = self.look()
        self.assertEqual((look['state'], look['why']), ('waiting', 'model_check'))
        self.assertNotIn('error', look)
        self.assertTrue(self.due())
        self.checked(StandIn(main=(True, None)))
        self.assertEqual(self.look()['state'], 'due')
        self.assertFalse(self.due(600))  # an AI that answered isn't checked again

    def test_a_failed_check_has_a_line_about_the_plan_only_where_the_account_may_be_why(self):
        status = {'model': MAIN, 'chatgpt': False, 'claude_plan': True, 'plan': None, 'limit_reached': False}
        with self.assertLogs(a.LOG, 'INFO'):
            self.checked(StandIn(main=(False, '403 forbidden')))
        self.assertNotIn('plan', self.look())  # no sign-in known: nothing said
        self.app.model_status = status
        self.assertEqual(self.look()['plan'], 'claude')
        self.assertNotIn('plan_free', self.look())
        found = {'model': MAIN, 'ok': False, 'error': '403 forbidden'}
        self.assertEqual(mc.plan_note(found, {**status, 'plan': 'free'}), {'plan': 'claude', 'plan_free': True})
        self.assertEqual(mc.plan_note(found, {**status, 'chatgpt': True, 'plan': 'Free ($0.00)'}), {'plan': 'chatgpt', 'plan_free': True})
        for plan in (None, 'go', 'plus', 'self serve business'):  # ChatGPT: only when it says the account is free
            self.assertEqual(mc.plan_note(found, {**status, 'chatgpt': True, 'claude_plan': False, 'plan': plan}), {}, plan)
        for error in mc.NOT_REACHED:  # our own trouble
            self.assertEqual(mc.plan_note({**found, 'error': error}, status), {})
        for other in ({'plan': 'max'}, {'plan': 'team'}, {'model': OTHER}, {'claude_plan': False}):
            self.assertEqual(mc.plan_note(found, {**status, **other}), {}, other)
        # a limit, in the provider's words or kept with the check: no line about the plan
        self.assertEqual(mc.plan_note({**found, 'error': 'Claude AI usage limit reached'}, status), {})
        self.assertEqual(mc.plan_note({**found, 'limit': 'limit'}, status), {})

    def test_a_failed_call_keeps_the_owner_on_the_ai_step_and_a_reconnect_starts_the_first_look_at_once(self):
        with self.assertLogs(a.LOG, 'INFO'):
            self.checked(StandIn(main=(False, 'Claude Code is not signed in. Run claude login.')))
        look = self.look()
        self.assertEqual((look['why'], look['error']), ('model_check', 'Claude Code is not signed in. Run claude login.'))
        self.assertEqual(self.app.review_step(Runner()), None)  # no first look on an AI that doesn't answer
        with self.store.connect() as db:
            report = a.first_cards_report(db, self.app.config['accounts'])
        self.assertEqual((report['model_check']['ok'], report['model_check']['error']), (False, 'Claude Code is not signed in. Run claude login.'))
        # Comes round again by itself: a minute, two, then every five
        self.assertFalse(self.due(0.5))
        self.assertTrue(self.due(1.1))
        with self.assertLogs(a.LOG, 'INFO'):
            self.checked(StandIn(main=(False, 'still not')), 1.1)
        self.assertFalse(self.due(2.5))
        self.assertTrue(self.due(3.2))
        # The owner signs in again: checked at once, not after the backoff
        os.utime(self.openclaw, (1, 1))
        self.assertTrue(self.due(1.6))
        with self.assertLogs(a.LOG, 'INFO'):
            self.checked(StandIn(main=(True, None)), 1.6)
        self.assertEqual(self.look(1.6)['state'], 'due')
        runner = Runner('admitted')
        with self.later(2):
            self.assertEqual(self.app.review_step(runner), 'admitted')
        self.assertNotIn('model', runner.requests[0])  # on the main model

    def test_every_failed_check_counts_in_the_error_reports_as_one_signature(self):
        """A check that failed hundreds of times in a row only ever logged a line, so the error reports never showed it."""
        from machine import error_feed
        with self.assertLogs(a.LOG, 'INFO'):
            self.checked(StandIn(main=(False, 'No API key found for provider "anthropic".')))
            self.checked(StandIn(main=(False, 'No API key found for provider "anthropic".')), 1.1)
            self.checked(StandIn(main=(True, None)), 3.2)
        with self.store.connect() as db:
            error_feed.ensure(db)
            rows = [dict(r) for r in db.execute('SELECT source,kind,location,count FROM error_feed')]
        self.assertEqual(rows, [{'source': 'service', 'kind': 'ModelCheckFailed', 'location': 'machine/app/first_look.py:model_check_run', 'count': 2}])

    def test_a_claude_sign_in_that_lapsed_is_the_owners_and_never_reported(self):
        """2026-11-27: Claude Code's refresh failed before the sign-in's end, `claude auth status` still said signed in,
        and the check's failure went to the error reports as a bug while Needs you said nothing."""
        from machine import error_feed
        from machine import claude_signin
        claude_signin.reset(); self.addCleanup(claude_signin.reset)
        with patch.object(claude_signin, '_cache', {**claude_signin._cache, 'at': time.monotonic(), 'stamp': claude_signin.stamp(),
                                                    'found': {'signed_in': True, 'plan': 'max', 'expires_at': None}}):
            with self.assertLogs(a.LOG, 'INFO') as logs:
                self.checked(StandIn(main=(False, 'Failed to authenticate: OAuth session expired and could not be refreshed')))
            self.assertIn('model check signed out', '\n'.join(logs.output))
            self.assertFalse(claude_signin.read(self.app.config, wait=False)['signed_in'])  # Needs you and ai_signin say it
            with self.store.connect() as db:
                error_feed.ensure(db)
                self.assertEqual(db.execute('SELECT count(*) FROM error_feed').fetchone()[0], 0)
                self.assertEqual(mc.last(db)['error'], 'Failed to authenticate: OAuth session expired and could not be refreshed')
            with self.assertLogs(a.LOG, 'INFO'):
                self.checked(StandIn(main=(True, None)), 1.1)
            self.assertTrue(claude_signin.read(self.app.config, wait=False)['signed_in'])  # it answers again

    def test_a_usage_limit_says_it_lifts_by_itself_stays_out_of_the_error_reports_and_the_first_look_goes_on(self):
        """A new owner's plan hit its usage limit right after the quick look: the check failed with the provider's words,
        went to the error reports as a bug, and the dashboard said to sign in again, which never helps."""
        from machine import error_feed
        words = 'You have hit your ChatGPT usage limit (plus plan). Try again in ~87 min.'
        with self.assertLogs(a.LOG, 'INFO') as logs:
            self.checked(StandIn(main=(False, words)))
        self.assertIn('model check usage limit', '\n'.join(logs.output))
        look = self.look()
        self.assertEqual((look['why'], look['error'], look['limit']), ('model_check', words, 'limit'))
        self.assertNotIn('plan', look)
        with self.store.connect() as db:
            error_feed.ensure(db)
            self.assertEqual(db.execute('SELECT count(*) FROM error_feed').fetchone()[0], 0)
            self.assertEqual(a.first_cards_report(db, self.app.config['accounts'])['model_check']['limit'], 'limit')
        self.assertTrue(self.due(1.1))  # checked again on its own rounds, nothing for the owner to do
        with self.assertLogs(a.LOG, 'INFO'):
            self.checked(StandIn(main=(True, None)), 1.1)
        self.assertEqual(self.look(1.1)['state'], 'due')
        with self.store.connect() as db:
            self.assertNotIn('limit', a.first_cards_report(db, self.app.config['accounts'])['model_check'])

    def test_a_free_tier_limit_reaches_the_first_look_and_stays_out_of_the_error_reports(self):
        from machine import error_feed
        with self.assertLogs(a.LOG, 'INFO') as logs:
            self.checked(StandIn(main=(False, mc.short_error(FreeTier.WORDS))))
        self.assertIn('model check usage limit', '\n'.join(logs.output))
        look = self.look()
        self.assertEqual((look['limit'], look['free_tier']), ('limit', True))
        with self.assertLogs(a.LOG, 'INFO'):
            self.checked(StandIn(main=(False, mc.NOT_REACHED[0])), 1.1)  # ran out the clock at the limit
        self.assertTrue(self.look(1.1)['free_tier'])
        with self.store.connect() as db:
            error_feed.ensure(db)
            self.assertEqual(db.execute('SELECT count(*) FROM error_feed').fetchone()[0], 0)

    def test_out_of_credits_is_told_apart_from_a_limit_and_still_reported(self):
        from machine import error_feed
        words = 'You exceeded your current quota, please check your plan and billing details. (insufficient_quota)'
        with self.assertLogs(a.LOG, 'INFO'):
            self.checked(StandIn(main=(False, words)))
        self.assertEqual(self.look()['limit'], 'quota')
        with self.store.connect() as db:
            error_feed.ensure(db)
            self.assertEqual(db.execute('SELECT kind FROM error_feed').fetchall()[0][0], 'ModelCheckFailed')

    def test_a_plan_whose_windows_read_full_is_a_limit_whatever_the_words_but_never_a_refused_sign_in(self):
        full = {'model': MAIN, 'limit_reached': True, 'limit_resets_at': int(time.time()) + 3600}
        with self.assertLogs(a.LOG, 'INFO'):
            self.checked(StandIn(main=(False, 'LLM request failed.')))
        self.assertNotIn('limit', self.look())
        self.app.model_status = full
        with self.assertLogs(a.LOG, 'INFO') as logs, patch.object(self.app.store, 'record_error', wraps=self.app.store.record_error) as told:
            self.checked(StandIn(main=(False, 'LLM request failed.')), 1.1)
        self.assertEqual(self.look(1.1)['limit'], 'limit')
        # a limit read from the plan alone, not the provider's words: still in the error reports
        self.assertNotIn('model check usage limit', '\n'.join(logs.output))
        self.assertEqual(told.call_args[0][1], 'ModelCheckFailed')
        with self.store.connect() as db:  # the health report (the setup page) says the same as the dashboard
            self.assertEqual(a.first_cards_report(db, self.app.config['accounts'])['model_check']['limit'], 'limit')
        found = {'model': MAIN, 'ok': False, 'error': 'LLM request failed.'}
        self.assertEqual(mc.limit_note(found, full), {'limit': 'limit'})
        for status in ({**full, 'model': OTHER},  # another model's windows: not this check's
                       {**full, 'limit_resets_at': int(time.time()) - 60},  # read full once, its reset passed: a frozen flag
                       {**full, 'limit_resets_at': None}):
            self.assertEqual(mc.limit_note(found, status), {}, status)
        # A plan read full never makes a refused sign-in, our own trouble or Claude Code's signed-out words a limit
        for error in ('401 Unauthorized: token revoked', 'OpenClaw could not be started.',
                      'Failed to authenticate: OAuth session expired and could not be refreshed', 'Not logged in · Please run /login'):
            self.assertEqual(mc.limit_note({**found, 'error': error}, full), {}, error)

    def test_a_failed_first_look_comes_back_within_minutes(self):
        self.checked(StandIn(main=(True, None)))
        with self.later(1):
            self.assertEqual(self.app.review_step(Runner('admitted')), 'admitted')
        for minutes in (2, 10, 20, 30):  # failure after failure: never more than five minutes apart
            with self.later(minutes), self.store.connect() as db:
                db.execute("UPDATE review_runs SET status='error',error='runtime_error',finished_at=? WHERE finished_at IS NULL", (a.now(),))
            self.assertEqual(self.look(minutes + 0.5)['why'], 'retry')
            self.assertEqual(self.look(minutes + 5.1)['state'], 'due')
            with self.later(minutes + 5.1):
                self.assertEqual(self.app.review_step(Runner('admitted')), 'admitted')
        # A rate limit still waits out the limit
        with self.later(40), self.store.connect() as db:
            db.execute("UPDATE review_runs SET status='error',error='rate_limited',finished_at=? WHERE finished_at IS NULL", (a.now(),))
        self.assertEqual(self.look(46)['why'], 'retry')

    def test_with_reviews_on_a_failed_first_review_comes_back_within_minutes(self):
        self.app.config['review_worker'] = {'enabled': True}
        self.checked(StandIn(main=(True, None)))
        with self.later(1):
            self.assertEqual(self.app.review_step(Runner('admitted')), 'admitted')
        for n, minutes in enumerate((2, 8, 14, 20, 26)):
            with self.later(minutes), self.store.connect() as db:
                db.execute("UPDATE review_runs SET status='error',error='runtime_error',finished_at=? WHERE finished_at IS NULL", (a.now(),))
            with self.later(minutes + 5.1):
                self.assertEqual(self.app.review_step(Runner('admitted')), 'admitted', n)

    def test_another_signed_in_ai_carries_the_first_look_while_the_main_one_fails(self):
        model = StandIn(main=(False, '529 overloaded'), **{OTHER: (True, None)})
        with self.assertLogs(a.LOG, 'INFO'):
            self.checked(model)
        self.assertEqual(model.calls, [None, OTHER])  # the main model, then the other provider's
        self.assertEqual(self.look()['state'], 'due')
        runner = Runner('admitted')
        with self.later(1):
            self.assertEqual(self.app.review_step(runner), 'admitted')
        self.assertEqual((runner.requests[0]['provider'], runner.requests[0]['model']), ('openai-codex', 'gpt-6.1-sol'))
        # The main model answers again: the next first look goes back to it
        with self.later(2), self.store.connect() as db:
            db.execute("UPDATE review_runs SET status='error',error='runtime_error',finished_at=? WHERE finished_at IS NULL", (a.now(),))
        with self.later(3), self.assertLogs(a.LOG, 'INFO'):
            self.app.model_check_run(MAIN, True, StandIn(main=(True, None), **{OTHER: (True, None)}))
        with self.store.connect() as db:
            self.assertTrue(mc.passed(db, MAIN))

    def test_a_first_look_that_failed_on_a_working_main_model_tries_another_ai(self):
        self.checked(StandIn(main=(True, None)))
        with self.later(1):
            self.assertEqual(self.app.review_step(Runner('admitted')), 'admitted')
        with self.later(2), self.store.connect() as db:
            db.execute("UPDATE review_runs SET status='error',error='runtime_error',finished_at=? WHERE finished_at IS NULL", (a.now(),))
        other = StandIn(**{OTHER: (True, None)})
        with self.later(2.5), self.assertLogs(a.LOG, 'INFO'):
            self.app.model_check_run(MAIN, False, other)
        self.assertEqual(other.calls, [OTHER])  # the main model isn't checked again, the other one is
        runner = Runner('admitted')
        with self.later(7):
            self.assertEqual(self.app.review_step(runner), 'admitted')
        self.assertEqual(runner.requests[0]['model'], 'gpt-6.1-sol')

    def test_a_signed_out_claude_is_checked_hourly_and_reviews_wait_until_it_answers(self):
        """2026-11: hosted Machines signed out of Claude for days checked their AI every 5 minutes and started (and
        failed) every review."""
        from machine import claude_signin
        from machine.store import review_pause
        claude_signin.reset(); self.addCleanup(claude_signin.reset)
        self.app.config['review_worker'] = {'enabled': True}
        with self.store.connect() as db:  # the first look ended long ago
            db.execute("INSERT INTO milestones(name,at,detail) VALUES('first_dig_done',?,'{}')", (a.now(),))
        self.checked(StandIn(main=(True, None)))
        with self.later(1):
            self.assertEqual(self.app.review_step(Runner('admitted')), 'admitted')
        with self.later(2), self.store.connect() as db:
            db.execute("UPDATE review_runs SET status='error',error='runtime_error',finished_at=? WHERE finished_at IS NULL", (a.now(),))
        with self.assertLogs(a.LOG, 'INFO'):
            self.checked(StandIn(main=(False, 'Failed to authenticate: OAuth session expired and could not be refreshed')), 3)

        def due(minutes, claude=True):
            with self.later(minutes), self.store.connect() as db:
                return mc.due(mc.last(db), MAIN, mc.sign_in_stamp(self.app.config), dt.datetime.fromisoformat(a.now()), claude)
        self.assertFalse(due(9))
        self.assertTrue(due(64))
        self.assertTrue(due(9, claude=False))  # off the Claude route, or other words: every 5 minutes, as before
        for minutes in (10, 45, 100):
            with self.later(minutes):
                self.assertIsNone(self.app.review_step(Runner('admitted')))
        with self.store.connect() as db:
            self.assertEqual(review_pause.report(db)['window'], 'signin')  # by design, for the cloud's stall alert
        # A restart forgets the refusal: the stored check says it again, without a new check
        claude_signin.reset()
        with self.later(20):
            self.assertIsNone(self.app.model_check_kick())
        self.assertTrue(claude_signin.refusing())
        # The owner signs in again: checked at once, and the next review goes at once
        os.utime(self.openclaw, (1, 1))
        self.assertTrue(due(21))
        with self.assertLogs(a.LOG, 'INFO'):
            self.checked(StandIn(main=(True, None)), 21)
        with self.later(21.5):
            self.assertEqual(self.app.review_step(Runner('admitted')), 'admitted')

    def test_background_turns_wait_while_signed_out_and_the_owners_go(self):
        """2026-11: a hosted Machine signed out of Claude for days held its reviews, but its own profile and learning
        turns (profile_runs) still started and failed, each one an ops alert."""
        from machine import claude_signin
        claude_signin.reset(); self.addCleanup(claude_signin.reset)
        self.assertIsNone(self.app.background_pause(job='profile:x'))  # nothing refused: no read, the turn goes
        with self.assertLogs(a.LOG, 'INFO'):
            self.checked(StandIn(main=(False, 'Failed to authenticate: OAuth session expired and could not be refreshed')))
        self.assertTrue(claude_signin.refusing())
        held = self.app.background_pause(job='profile:x')
        self.assertEqual((held['window'], held['limited']), ('signin', False))
        with self.store.connect() as db:
            self.assertEqual(self.app.background_pause(job='update:x', db=db)['window'], 'signin')  # a caller's own connection
        self.assertIsNone(self.app.background_pause(owner=True))  # what the owner asks for still goes
        self.assertIsNone(self.app.review_pause())  # Needs you says it, not the review line
        # A profile turn of The Machine's own waits; the owner's own one goes
        with self.store.connect() as db:
            db.execute("INSERT INTO milestones(name,at,detail) VALUES('first_dig_done',?,'{}')", (a.now(),))
            db.execute("INSERT INTO profile_runs(run_id,status,started_at,updated_at,evidence,kind,auto) VALUES('mine','starting',?,?,'{}','tune',1)",
                       (a.now(), a.now()))
        runner = Runner('admitted')
        self.assertIsNone(self.app.profile_step(runner))
        self.assertEqual(runner.requests, [])
        # Another AI that stands in: the turns go again (as reviews do)
        self.openclaw.write_text(json.dumps({'agents': {'defaults': {'model': {'primary': MAIN, 'fallbacks': [OTHER]}}}}))
        self.assertIsNone(self.app.background_pause(job='profile:x'))
        self.openclaw.write_text(json.dumps({'agents': {'defaults': {'model': MAIN}}}))
        # The check answers again: the hold ends with it
        with self.assertLogs(a.LOG, 'INFO'):
            self.checked(StandIn(main=(True, None)), 70)
        self.assertFalse(claude_signin.refusing())
        self.assertIsNone(self.app.background_pause(job='profile:x'))

    def test_reviews_go_on_while_signed_out_when_another_ai_stands_in(self):
        self.openclaw.write_text(json.dumps({'agents': {'defaults': {'model': {'primary': MAIN, 'fallbacks': [OTHER]}}}}))
        with self.assertLogs(a.LOG, 'INFO'):
            self.checked(StandIn(main=(False, 'Not logged in · Please run /login')))
        with self.store.connect() as db:
            self.assertFalse(self.app.claude_signed_out_hold(db))
            self.openclaw.write_text(json.dumps({'agents': {'defaults': {'model': MAIN}}}))
            self.assertTrue(self.app.claude_signed_out_hold(db))
            note = mc.last(db)
        self.assertTrue(mc.signed_out(note, MAIN))
        for other in ({'error': '529 overloaded'}, {'ok': True}, {'model': OTHER}):  # not signed out, or not this model
            self.assertFalse(mc.signed_out({**note, **other}, MAIN), other)

    def test_no_other_ai_signed_in_keeps_waiting_on_the_main_one(self):
        self.app.chat_catalog = type('Catalog', (), {'refresh': lambda s, config: [{'ref': 'claude-cli/claude-sonnet-5-5'}]})()
        model = StandIn(main=(False, 'expired'))
        with self.assertLogs(a.LOG, 'INFO'):
            self.checked(model)
        self.assertEqual(model.calls, [None])  # the same provider is no fallback
        self.assertEqual(self.look()['why'], 'model_check')

    def test_the_agent_runtime_is_warmed_once_after_a_passed_check_and_before_any_review(self):
        warmed = []
        self.app.model_warm_up = lambda config: warmed.append(config) or (True, 1.0)
        with self.assertLogs(a.LOG, 'INFO'):
            self.checked(StandIn(main=(False, 'expired')))
        self.assertEqual(warmed, [])  # a failed check warms nothing
        with self.assertLogs(a.LOG, 'INFO'):
            self.checked(StandIn(main=(True, None)), minutes=2)
            self.checked(StandIn(main=(True, None)), minutes=60)
        self.assertEqual(len(warmed), 1)  # once per start
        self.app._agent_warmed = False
        with self.store.connect() as db:
            db.execute("INSERT INTO review_runs(run_id,status,started_at,updated_at) VALUES('r1','ok',?,?)", (a.now(), a.now()))
        self.assertIsNone(self.app.agent_warm_up())  # a review already ran: nothing left to warm for
        self.assertEqual(len(warmed), 1)
        del self.app.model_warm_up
        self.app._agent_warmed = False
        self.assertIsNone(self.app.agent_warm_up(run=StandIn()))  # a stand-in check never reaches the real Gateway

    def test_a_refused_own_key_stops_the_first_look_and_says_so_with_no_fallback(self):
        """2026-12: a made-up OpenAI key was saved on a hosted Machine; another AI answered the check, the first look ran on
        it and kept failing ("The last tries did not finish. Still trying.") and nothing said the key was the problem."""
        from machine import error_feed
        keyed = 'openai/gpt-test'
        p = patch_everywhere(a, 'main_model', side_effect=lambda *x: keyed); p.start(); self.addCleanup(p.stop)
        self.openclaw.write_text(json.dumps({'agents': {'defaults': {'model': keyed}},
                                             'auth': {'profiles': {'openai:default': {'provider': 'openai', 'mode': 'api_key'}}}}))
        words = 'HTTP 401: Incorrect API key provided: sk-proj-***. You can find your API key at https://platform.openai.com.'
        model = StandIn(main=(False, words), **{OTHER: (True, None)})
        with self.later(0), self.assertLogs(a.LOG, 'INFO') as logs:
            self.app.model_check_run(keyed, True, model)
        self.assertIn('model check key refused', '\n'.join(logs.output))
        self.assertEqual(model.calls, [None])  # no other AI is looked for: it would only hide the key
        look = self.look()
        self.assertEqual((look['state'], look['why'], look['key_refused']), ('waiting', 'model_check', True))
        with self.store.connect() as db:
            self.assertTrue(mc.key_refused(db, keyed))
            error_feed.ensure(db)
            self.assertEqual(db.execute('SELECT count(*) FROM error_feed').fetchone()[0], 0)  # the owner's key, not a bug
        # a new key that answers: the first look starts
        with self.later(6), self.assertLogs(a.LOG, 'INFO'):
            self.app.model_check_run(keyed, True, StandIn(main=(True, None)))
        self.assertEqual(self.look(6)['state'], 'due')

    def own_key(self, model='openai/gpt-6.1-sol'):
        p = patch_everywhere(a, 'main_model', side_effect=lambda *x: model); p.start(); self.addCleanup(p.stop)
        provider = model.split('/')[0]
        self.openclaw.write_text(json.dumps({'agents': {'defaults': {'model': model}},
                                             'auth': {'profiles': {provider + ':default': {'provider': provider, 'mode': 'api_key'}}}}))
        return model

    GONE = "Couldn't sign in to the AI service. Sign in again under Models. | model_not_found"  # OpenClaw's words for OpenAI's 403
    RESTS = 'Provider openai has auth issue (skipping all models)'
    NO = (False, 'HTTP 403: Project `proj_x` does not have access to model `gpt-6.1-sol` | model_not_found | invalid_request_error')

    def test_a_key_that_works_without_this_model_is_not_a_refused_key_and_the_next_model_starts_the_first_look(self):
        from machine import error_feed
        sol, terra, luna = self.own_key(), 'openai/gpt-6-sol', 'openai/gpt-6-luna'
        asked, says = [], {sol: self.NO, terra: self.NO, luna: (True, None)}
        ask = lambda config, model: asked.append(model) or says[model]  # noqa: E731
        with mock.patch.object(mc, 'ask_key', ask), mock.patch.object(mc, 'probe', StandIn(main=(False, self.GONE), **{luna: (False, self.RESTS)})) as model, \
                self.later(0), self.assertLogs(a.LOG, 'INFO'):
            self.app.model_check_run(sol, True)
        self.assertEqual((asked, model.calls), ([terra, luna], [None, luna]))  # OpenClaw isn't asked for one that isn't there: it would rest for it
        look = self.look()
        self.assertEqual((look['why'], look['no_model'], look['provider'], look['unreached']), ('model_check', 'GPT-6.1 Sol', 'openai', True))
        self.assertNotIn('key_refused', look)
        with self.store.connect() as db:
            error_feed.ensure(db)
            self.assertEqual(db.execute('SELECT count(*) FROM error_feed').fetchone()[0], 0)
        # OpenClaw's rest is over: the main model is asked past it, and the first look goes on the one that answers
        asked.clear()
        with mock.patch.object(mc, 'ask_key', ask), mock.patch.object(mc, 'probe', StandIn(**{luna: (True, None)})) as model, self.later(6), self.assertLogs(a.LOG, 'INFO'):
            self.app.model_check_run(sol, True)
        self.assertEqual((asked, model.calls), ([sol, terra, luna], [luna]))
        self.assertEqual(self.look(6)['state'], 'due')

    def test_a_key_without_any_of_the_models_says_what_to_allow(self):
        sol = self.own_key()
        with mock.patch.object(mc, 'ask_key', lambda config, model: self.NO), mock.patch.object(mc, 'probe', StandIn(main=(False, self.GONE))), \
                self.later(0), self.assertLogs(a.LOG, 'INFO'):
            self.app.model_check_run(sol, True)
        look = self.look()
        self.assertEqual((look['no_model'], look.get('unreached'), look.get('key_refused')), ('GPT-6.1 Sol', None, None))
        # allowed since: the main model itself again
        with mock.patch.object(mc, 'ask_key', lambda config, model: (True, None)), mock.patch.object(mc, 'probe', StandIn(main=(True, None))), \
                self.later(6), self.assertLogs(a.LOG, 'INFO'):
            self.app.model_check_run(sol, True)
        self.assertEqual(self.look(6)['state'], 'due')

    def test_openclaws_rest_never_hides_why(self):
        sol = self.own_key()
        rest = lambda config, model: (False, self.RESTS)  # noqa: E731
        first = mc.check(None, self.app.config, sol, a.now(), run=lambda *_: (False, self.GONE))
        self.assertTrue(first['no_model'])
        second = mc.check(first, self.app.config, sol, a.now(), run=rest)  # nothing can be asked past it: the first words stay
        self.assertEqual((second['error'], second['no_model'], second['failed']), (self.GONE, True, 2))
        # nothing said before it, or another main model since: the provider is asked itself
        self.assertTrue(mc.check(None, self.app.config, sol, a.now(), run=rest, ask=lambda *_: self.NO)['no_model'])
        self.assertTrue(mc.check(None, self.app.config, sol, a.now(), run=rest, ask=lambda *_: (False, 'HTTP 401: Incorrect API key provided'))['key_refused'])
        waits = mc.check(first, self.app.config, sol, a.now(), run=rest, ask=lambda *_: (True, None))
        self.assertTrue(waits['resting'] and mc.unreached(waits))
        self.assertFalse({'no_model', 'key_refused', 'limit'} & set(waits))
        self.assertNotIn('no_model', mc.check(None, self.app.config, sol, a.now(), run=rest))  # nobody can say: nothing is claimed

    def test_a_refused_key_and_no_credits_are_no_missing_model(self):
        for words in ('HTTP 401: Incorrect API key provided', '429 insufficient_quota', 'You exceeded your current quota', '503 overloaded'):
            self.assertNotIn('no_model', mc.check(None, self.app.config, self.own_key(), a.now(), run=lambda *_, words=words: (False, words)), words)
        self.assertEqual([mc.model_name(m) for m in ('openai/gpt-6.1-sol', 'openai/gpt-6-luna', 'anthropic/claude-opus-5-6', 'mistral/mistral-large-latest')],
                         ['GPT-6.1 Sol', 'GPT-6 Luna', 'Claude Opus 5.6', 'Mistral Large'])

    def test_one_short_question_goes_straight_to_the_keys_own_provider(self):
        import io
        import urllib.error
        from machine.engine import account, route
        sent = []

        def says(status, body):
            def opener(call, timeout):
                sent.append((call.full_url, dict(call.header_items()), json.loads(call.data)))
                if status >= 400:
                    raise urllib.error.HTTPError(call.full_url, status, '', {}, io.BytesIO(json.dumps(body).encode()))
                return io.BytesIO(b'{}')
            return opener
        for provider, model, end in (('openai', 'gpt-6.1-sol', '/responses'), ('anthropic', 'claude-opus-5-6', '/messages'), ('mistral', 'mistral-large-latest', '/chat/completions'),
                                     ('google', 'gemini-3.8-flash', '/chat/completions'), ('openrouter', 'openai/gpt-6-luna', '/chat/completions')):
            api, address, _ = route.PROVIDERS[provider]
            with mock.patch.object(route, 'way_to', return_value=route.Route(address, 'made-up-key', model, provider, api=api)):
                self.assertEqual(account.ask_key({}, f'{provider}/{model}', says(200, {})), (True, None))
                url, headers, body = sent.pop()
                self.assertEqual((url, body['model']), (address + end, model))
                self.assertIn('made-up-key', ' '.join(headers.values()))
                ok, error = account.ask_key({}, f'{provider}/{model}', says(404, {'error': {'message': 'no', 'code': 'model_not_found'}}))
                self.assertEqual((ok, error), (False, 'HTTP 404: no | model_not_found'))
                self.assertIsNone(account.ask_key({}, f'{provider}/{model}', says(503, {})))
        with mock.patch.object(route, 'way_to', return_value=route.Route('https://mine.example/v1', 'made-up-key', 'x', 'openai', api='responses')):
            self.assertIsNone(account.ask_key({}, 'openai/x', says(200, {})))  # an address of the owner's own is not asked

    def test_a_key_openclaw_rests_after_an_auth_or_billing_failure_is_the_owners_and_never_reported(self):
        """2026-12: a new self-hosted owner's own key failed its first calls; OpenClaw then rested it, every later check
        said so in OpenClaw's words, and each went to the error reports as a bug while the dashboard said to sign in again."""
        from machine import error_feed
        keyed = 'openai/gpt-test'
        p = patch_everywhere(a, 'main_model', side_effect=lambda *x: keyed); p.start(); self.addCleanup(p.stop)
        self.openclaw.write_text(json.dumps({'agents': {'defaults': {'model': keyed}},
                                             'models': {'providers': {'openai': {'apiKey': 'x'}}}}))
        words = ('Inline API key for provider "openai" is temporarily disabled after a provider auth/billing failure. '
                 'Retry after about 4 minutes, or switch to a different auth profile/API key.')
        with self.later(0), self.assertLogs(a.LOG, 'INFO') as logs:
            self.app.model_check_run(keyed, True, StandIn(main=(False, words)))
        self.assertIn('model check key refused', '\n'.join(logs.output))
        look = self.look()
        self.assertEqual((look['why'], look['key_refused']), ('model_check', True))  # "Your API key stopped working..."
        with self.store.connect() as db:
            error_feed.ensure(db)
            self.assertEqual(db.execute('SELECT count(*) FROM error_feed').fetchone()[0], 0)
        # out of credits before it: still says to add credits
        out = {'model': keyed, 'ok': False, 'failed': 1, 'error': 'insufficient_quota', 'limit': 'quota'}
        rested = mc.check(out, self.app.config, keyed, a.now(), run=lambda config, model: (False, words))
        self.assertEqual((rested['error'], rested['limit'], rested.get('key_refused')), ('insufficient_quota', 'quota', None))
        # Included AI's key is the Machine's own: still a report
        self.assertNotIn('key_refused', mc.check(None, self.app.config, 'themachine/included', a.now(), run=lambda config, model: (False, words)))
        # the owner's own key out of credits: says to add credits, not reported
        billing = "⚠️ OpenAI returned a billing error — check your account's balance and usage limits before trying again."
        with self.later(1.1), self.assertLogs(a.LOG, 'INFO') as logs:
            self.app.model_check_run(keyed, True, StandIn(main=(False, billing)))
        self.assertIn('model check out of credits', '\n'.join(logs.output))
        self.assertEqual(self.look(1.1)['limit'], 'quota')
        with self.store.connect() as db:
            self.assertEqual(db.execute('SELECT count(*) FROM error_feed').fetchone()[0], 0)

    def test_a_check_that_never_reached_the_ai_says_it_tries_again_and_is_still_reported(self):
        """2026-12: a new owner's Gateway was restarting during a check; the dashboard said to sign in again."""
        from machine import error_feed
        for minutes, words in ((0, 'Gateway not reachable at ws://127.0.0.1:18789 (ECONNREFUSED). Start it with "openclaw gateway".'),
                               (1.1, mc.NOT_REACHED[0])):
            with self.later(minutes), self.assertLogs(a.LOG, 'INFO'):
                self.app.model_check_run(MAIN, True, StandIn(main=(False, words)))
            look = self.look(minutes)
            self.assertTrue(look['unreached'], words)
            self.assertNotIn('plan', look)
        with self.store.connect() as db:
            error_feed.ensure(db)
            kinds = {r[0] for r in db.execute('SELECT kind FROM error_feed')}
        self.assertEqual(kinds, {'ModelCheckFailed'})  # our side, or a Gateway that never came up: still seen
        self.assertFalse(mc.unreached({'ok': False, 'error': 'boom'}))
        self.assertFalse(mc.unreached(None))

    def test_a_fallback_that_answered_never_carries_a_refused_key(self):
        import models
        keyed = 'openai/gpt-test'
        p = patch_everywhere(models, 'main_model', side_effect=lambda *x: keyed); p.start(); self.addCleanup(p.stop)
        for refused, carried in ((False, True), (True, False)):
            check = {'model': keyed, 'ok': False, 'at': a.now(), 'fallback': OTHER, **({'key_refused': True} if refused else {})}
            with self.store.connect() as db:
                db.execute("INSERT OR REPLACE INTO milestones(name,at,detail) VALUES('model_check',?,?)", (a.now(), json.dumps(check)))
                self.assertEqual(models.has_model(self.app.config, answered=db), carried, refused)

    def test_a_refused_sign_in_or_included_ai_is_no_refused_key(self):
        error = '401 Unauthorized'
        for profiles, model in (({'openai-codex:x': {'provider': 'openai-codex', 'mode': 'oauth'}}, 'openai-codex/gpt-test'),
                                ({'openai:x': {'provider': 'openai', 'mode': 'api_key'}, 'openai:y': {'provider': 'openai', 'mode': 'token'}}, 'openai/gpt-test'),
                                ({}, 'themachine/included'), ({}, 'openai/gpt-test')):
            self.openclaw.write_text(json.dumps({'auth': {'profiles': profiles}}))
            self.assertNotIn('key_refused', mc.check(None, self.app.config, model, a.now(), run=lambda config, model: (False, error)), model)
        # a provider of the owner's own, its key in the config: refused is the key's
        self.openclaw.write_text(json.dumps({'models': {'providers': {'acme': {'apiKey': 'x', 'baseUrl': 'https://llm.example'}}}}))
        self.assertTrue(mc.check(None, self.app.config, 'acme/m', a.now(), run=lambda config, model: (False, error))['key_refused'])
        # a limit is a limit, not a refused key
        self.openclaw.write_text(json.dumps({'auth': {'profiles': {'openai:x': {'provider': 'openai', 'mode': 'api_key'}}}}))
        self.assertNotIn('key_refused', mc.check(None, self.app.config, 'openai/gpt-test', a.now(), run=lambda config, model: (False, '429 Rate limit reached')))

    def test_a_check_that_got_no_slot_is_not_a_failure_and_comes_again(self):
        """2026-11-30 review: a check that waited out its time for another `openclaw` command to finish said "No answer
        within 90 seconds", counted as ModelCheckFailed, marked the Claude sign-in stale and looked for a fallback."""
        from machine import error_feed
        from machine import claude_signin, openclaw_cli

        def busy(config, model=None):
            raise openclaw_cli.SlotBusy('openclaw', 90)
        stale = patch.object(claude_signin, 'stale'); marked = stale.start(); self.addCleanup(stale.stop)
        with self.assertLogs(a.LOG, 'INFO') as logs:
            self.assertIsNone(self.checked(busy))
        self.assertIn('model check busy', '\n'.join(logs.output))
        self.assertNotIn('ERROR', '\n'.join(logs.output))
        with self.store.connect() as db:
            error_feed.ensure(db)
            self.assertEqual(db.execute('SELECT count(*) FROM error_feed').fetchone()[0], 0)
            self.assertIsNone(mc.last(db))  # nothing saved: still due
        self.assertTrue(self.due())
        marked.assert_not_called()
        # The main model failed, and the look for another AI got no slot: that look is due again, nothing kept from it
        with self.assertLogs(a.LOG, 'INFO'):
            self.checked(lambda config, model=None: (False, '529 overloaded') if model is None else busy(config, model), 1)
        with self.store.connect() as db:
            found = mc.last(db)
        self.assertFalse(found['ok'])
        self.assertNotIn('fallback_at', found)
        # A warm-up that got no slot waits for a later round of the kick, then warms
        warmed = []
        def warm(config):
            if not warmed:
                warmed.append('busy')
                raise openclaw_cli.SlotBusy('openclaw', 0)
            warmed.append('ok')
            return True, 1.0
        self.app.model_warm_up = warm
        with self.assertLogs(a.LOG, 'INFO'):
            self.checked(StandIn(main=(True, None)), 3)
        self.assertEqual(warmed, ['busy'])
        self.assertTrue(self.app._agent_warm_again)
        with self.later(4):
            self.app.model_check_kick().join(5)
        self.assertEqual(warmed, ['busy', 'ok'])
        self.assertFalse(self.app._agent_warm_again)


if __name__ == '__main__':
    unittest.main()
