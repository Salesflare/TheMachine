"""A working fallback billed apart from the main model sets the usage rules aside (model_fallback.py and its checks in
assistant.py): no pacing, no waiting for a reached limit, one short line on top; a fallback that fails, or a run that
still ended on the limit, brings the rules back. 2026-10-31: teammates' hosted Machines paused at 65% of the ChatGPT
5-hour window although their pay-per-use fallback could carry the work. No Gateway, no model call."""
import json
import subprocess
import tempfile
import time
import unittest
from pathlib import Path

from machine.models import budget as model_budget
import model_fallback as f
import machine.main as machine_main


HOUR = 3600


def usage(short, week=10):
    now_s = time.time()
    return [{'provider': 'openai', 'name': 'ChatGPT', 'windows': [{'label': '5h', 'used': short, 'reset': now_s + 2 * HOUR},
                                                                  {'label': 'Week', 'used': week, 'reset': now_s + 5 * 86400}]}]


class Answer:
    def __init__(self, returncode=0, stdout=''):
        self.returncode, self.stdout = returncode, stdout


class Module(unittest.TestCase):
    def test_only_fallbacks_billed_apart_count(self):
        fallbacks = ['openai-codex/gpt-6.1-sol', 'work-api/gpt-6.1-sol', 'ollama/glm-5.3-flash']
        self.assertEqual(f.separate('openai/gpt-6.1-sol', fallbacks), ['work-api/gpt-6.1-sol', 'ollama/glm-5.3-flash'])
        self.assertEqual(f.separate('claude-cli/opus', ['anthropic/claude-opus', 'openai/gpt-6.1-sol']), ['openai/gpt-6.1-sol'])
        with tempfile.TemporaryDirectory() as tmp:
            path = Path(tmp, 'openclaw.json')
            path.write_text(json.dumps({'agents': {'defaults': {'model': {'primary': 'openai/gpt-6.1-sol', 'fallbacks': fallbacks}}}}))
            self.assertEqual(f.configured({'openclaw_config': str(path)}), ('openai/gpt-6.1-sol', fallbacks))
            path.write_text(json.dumps({'agents': {'defaults': {'model': 'openai/gpt-6.1-sol'}}}))
            self.assertEqual(f.configured({'openclaw_config': str(path)}), ('openai/gpt-6.1-sol', []))
            self.assertEqual(f.configured({'openclaw_config': str(Path(tmp, 'missing.json'))}), ('', []))

    def test_the_check_is_one_strict_tiny_turn_on_the_fallback_alone(self):
        seen = {}

        def run(args, **kw):
            seen['args'] = args
            return Answer(0, json.dumps({'ok': True, 'provider': 'work-api', 'outputs': [{'text': 'OK'}]}))
        self.assertTrue(f.probe({'openclaw': 'oc'}, 'work-api/gpt-6.1-sol', run))
        self.assertEqual(seen['args'], ['oc', 'infer', 'model', 'run', '--gateway', '--json', '--model', 'work-api/gpt-6.1-sol',
                                        '--prompt', f.PROMPT])
        self.assertFalse(f.probe({}, 'x/y', lambda *_, **__: Answer(1, json.dumps({'ok': False, 'error': {'message': 'Unknown model'}}))))
        self.assertFalse(f.probe({}, 'x/y', lambda *_, **__: Answer(0, json.dumps({'ok': True, 'outputs': []}))))

        def slow(*_, **__):
            raise subprocess.TimeoutExpired('oc', 1)
        self.assertFalse(f.probe({}, 'x/y', slow))

    def test_health_counts_a_recent_pass_until_something_fails_and_never_checks_too_often(self):
        answers = [True]
        calls = []
        health = f.Health(lambda config, model: calls.append(model) or answers[-1])
        now_s = time.time()
        self.assertIsNone(health.working(['b/x'], now_s))  # never checked: the rules apply
        self.assertEqual(health.refresh({}, ['b/x'], now_s), 'b/x')
        self.assertEqual(health.working(['b/x']), 'b/x')
        self.assertIsNone(health.working(['b/x'], time.time() + f.OK_SECONDS + 1))  # too old
        self.assertEqual(health.refresh({}, ['b/x']), 'b/x')
        self.assertEqual(calls, ['b/x'])  # still fresh: not checked again
        health.doubt()
        self.assertIsNone(health.working(['b/x']))
        self.assertIsNone(health.refresh({}, ['b/x']))  # checked within CHECK_GAP: waits
        answers.append(False)
        self.assertIsNone(health.refresh({}, ['b/x'], time.time() + f.CHECK_GAP + 1))
        self.assertEqual(calls, ['b/x', 'b/x'])
        self.assertIsNone(health.working(['b/x']))  # failing: the rules are back
        # The next fallback in the chain carries it instead
        answers.append(True)
        self.assertEqual(health.refresh({}, ['b/x', 'c/y'], time.time() + f.CHECK_GAP + 2), 'c/y')


class App(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        path = Path(self.tmp.name, 'openclaw.json')
        path.write_text(json.dumps({'agents': {'defaults': {'model': {'primary': 'openai/gpt-6.1-sol',
                                                                       'fallbacks': ['work-api/gpt-6.1-sol']}}}}))
        self.app = object.__new__(machine_main.App)
        self.app.config = {'openclaw_config': str(path), 'review_worker': {'enabled': True}}
        self.app.usage_limit = None
        self.checks = []
        self.answer = True
        self.app._fallback_health = f.Health(lambda config, model: self.checks.append(model) or self.answer)

    def tearDown(self):
        self.tmp.cleanup()

    def test_without_a_working_fallback_the_usage_rules_hold(self):
        self.app.model_usage = usage(70)
        self.assertEqual(self.app.background_pause()['window'], '5h')
        self.assertTrue(self.app.follow_up_pause())
        self.assertTrue(self.app.history_paced())
        self.app.model_usage = usage(100)
        self.assertTrue(self.app.background_pause(owner=True)['limited'])
        self.assertNotIn('fallback', self.app.model_pause())

    def test_a_working_fallback_sets_pacing_and_reached_limits_aside(self):
        self.app.model_usage = usage(70, week=95)
        self.assertEqual(self.app.check_fallback(), 'work-api/gpt-6.1-sol')
        self.assertEqual(self.checks, ['work-api/gpt-6.1-sol'])
        self.assertIsNone(self.app.background_pause())
        self.assertIsNone(self.app.background_pause(first=True))
        self.assertIsNone(self.app.background_pause(signals=True))
        self.assertIsNone(self.app.follow_up_pause())
        self.assertFalse(self.app.history_paced())
        self.assertTrue(self.app.model_room())
        self.assertIsNone(self.app.short_window())  # the first review counts signals instead of the window
        self.app.review_paused = {'window': '5h', 'until': time.time() + HOUR, 'limited': False}
        self.assertIsNone(self.app.review_pause())
        # The limit reached: work goes on (OpenClaw answers with the fallback), and the banner says so in one line
        self.app.model_usage = usage(100)
        self.app.model_status = {'limit_reached': True, 'limit_resets_at': int(time.time()) + HOUR}
        self.assertIsNone(self.app.background_pause(owner=True))
        self.assertEqual(self.app.model_pause(), {'window': 'limit', 'until': self.app.model_status['limit_resets_at'],
                                                  'name': 'ChatGPT', 'fallback': True})

    def test_a_run_that_still_hit_the_limit_or_a_failing_fallback_brings_the_rules_back(self):
        self.app.model_usage = usage(100)
        self.app.check_fallback()
        self.assertIsNone(self.app.background_pause(owner=True))
        until = int(time.time()) + HOUR
        self.app.note_usage_limit({'status': 'error', 'error': 'usage_limited', 'retry_at': until})
        self.assertEqual(self.app.background_pause(owner=True), {'window': 'limit', 'until': until, 'limited': True})
        self.assertIsNone(self.app.check_fallback())  # checked a moment ago: not again within CHECK_GAP
        self.assertEqual(len(self.checks), 1)
        self.app._fallback_health.seen['work-api/gpt-6.1-sol']['tried'] -= model_fallback_gap()
        self.answer = False
        self.assertIsNone(self.app.check_fallback())
        self.assertTrue(self.app.background_pause(owner=True)['limited'])
        self.answer = True
        self.app._fallback_health.seen['work-api/gpt-6.1-sol']['tried'] -= model_fallback_gap()
        self.assertTrue(self.app.check_fallback())
        self.assertIsNone(self.app.background_pause(owner=True))

    def test_background_runs_go_on_the_fallback_while_the_limit_is_reached(self):
        """OpenClaw moves only the main model to its fallbacks: a review on a cheaper model of the same sign-in hit the
        limit again each time a fallback check passed (2026-11-22)."""
        self.app.model_usage = usage(40)
        self.assertIsNone(self.app.limit_fallback())  # room left: the cheaper background model as before
        self.app.model_usage = usage(100)
        self.assertIsNone(self.app.limit_fallback())  # no fallback known to work yet
        self.app.check_fallback()
        self.assertEqual(self.app.limit_fallback(), 'work-api/gpt-6.1-sol')
        self.app.model_usage = usage(40)
        self.app.usage_limit = {'until': time.time() + HOUR, 'at': int(time.time()), 'provider': 'openai'}
        self.assertEqual(self.app.limit_fallback(), 'work-api/gpt-6.1-sol')
        self.answer = False
        self.app._fallback_health.doubt()
        self.assertIsNone(self.app.limit_fallback())  # no working fallback: the limit holds the run instead

    def test_the_fallback_is_only_checked_while_the_limits_would_hold_work(self):
        self.app.model_usage = usage(20)
        self.assertIsNone(self.app.check_fallback())
        self.assertEqual(self.checks, [])
        self.app.model_usage = usage(model_budget.FOLLOW_UP_PAUSE)
        self.assertTrue(self.app.check_fallback())

    def test_a_fallback_on_the_same_sign_in_never_counts(self):
        Path(self.app.config['openclaw_config']).write_text(json.dumps({'agents': {'defaults': {'model': {
            'primary': 'openai/gpt-6.1-sol', 'fallbacks': ['openai-codex/gpt-6-astra']}}}}))
        self.app.model_usage = usage(70)
        self.assertIsNone(self.app.check_fallback())
        self.assertEqual(self.checks, [])
        self.assertEqual(self.app.background_pause()['window'], '5h')

    def test_new_astra_fallback_does_not_run_or_clear_the_hold(self):
        Path(self.app.config['openclaw_config']).write_text(json.dumps({'agents': {'defaults': {'model': {
            'primary': 'openai/gpt-6.1-sol', 'fallbacks': ['work-api/gpt-6.3-astra', 'other-key/gpt-6.2-sol']}}}}))
        self.app.model_usage = usage(100)
        self.assertEqual(self.app.check_fallback(), 'other-key/gpt-6.2-sol')
        self.assertEqual(self.app.limit_fallback(), 'other-key/gpt-6.2-sol')
        self.assertEqual(self.checks, ['other-key/gpt-6.2-sol'])

    def test_new_astra_fallback_uses_its_allowed_sol_sibling(self):
        primary, astra, sol = 'openai/gpt-6.1-sol', 'work-api/gpt-6.3-astra', 'work-api/gpt-6.2-sol'
        Path(self.app.config['openclaw_config']).write_text(json.dumps({'agents': {'defaults': {
            'models': {ref: {} for ref in (primary, astra, sol)}, 'model': {'primary': primary, 'fallbacks': [astra]}}}}))
        self.app.model_usage = usage(100)
        self.assertEqual(self.app.check_fallback(), sol)
        self.assertEqual(self.app.limit_fallback(), sol)
        self.assertEqual(self.checks, [sol])


class StandIn(unittest.TestCase):
    """Included AI standing in at a usage limit (the owner's Use Included AI on the limit banner): the banner offers it
    on a hosted Machine, onboarding or long after; once the account set it as the fallback, it carries work only
    while the owner's own limit is reached, and their own model takes over again at the reset. Fake data, no model call."""
    def setUp(self):
        import assistant
        self.tmp = tempfile.TemporaryDirectory()
        self.addCleanup(self.tmp.cleanup)
        self.path = Path(self.tmp.name, 'openclaw.json')
        self.fallbacks([])
        self.app = object.__new__(machine_main.App)
        self.app.store = assistant.Store(Path(self.tmp.name) / 'events.sqlite')
        self.app.config = {'openclaw_config': str(self.path), 'review_worker': {'enabled': True},
                           'manage_url': 'https://app.example.test/setup', 'model': 'openai/gpt-6.2-sol'}
        self.app.usage_limit = None
        self.answer = True
        self.app._fallback_health = f.Health(lambda config, model: self.answer)

    def fallbacks(self, models):
        self.path.write_text(json.dumps({'agents': {'defaults': {'model': {'primary': 'openai/gpt-6.2-sol', 'fallbacks': models}}}}))

    def test_a_limit_offers_included_ai_onboarding_or_not(self):
        from datetime import timedelta
        self.app.model_usage = usage(100)
        self.assertEqual(self.app.model_pause()['standin'], True)
        with self.app.store.connect() as db:  # a to-do acted on, setup weeks ago: still offered
            db.execute('PRAGMA foreign_keys=OFF')  # the decision alone; its to-do doesn't matter here
            db.execute("INSERT INTO decisions(id,suggestion_id,choice,feedback,source,created_at) VALUES('d1','s1','accept','','dashboard',?)",
                       (f_now(),))
            db.execute("INSERT OR REPLACE INTO milestones(name,at) VALUES('tracking_since',?)",
                       ((dt_now() - timedelta(days=30)).isoformat(),))
        self.assertEqual(self.app.model_pause()['standin'], True)
        self.app.model_usage = usage(70)  # not reached: no banner, no offer
        self.assertIsNone(self.app.model_pause())

    def test_no_offer_off_hosted(self):
        self.app.model_usage = usage(100)
        self.app.config.pop('manage_url')
        self.assertNotIn('standin', self.app.model_pause())  # self-hosted: nothing to offer
        self.assertEqual(self.app.model_pause()['window'], '5h')  # the banner as today

    def test_stand_in_carries_work_only_while_the_limit_is_reached_then_own_again(self):
        self.fallbacks(['included/gpt-6-luna'])
        self.app.model_usage = usage(100)
        self.assertNotIn('standin', self.app.model_pause())  # set already: no second offer
        self.assertEqual(self.app.check_fallback(), 'included/gpt-6-luna')
        self.assertIsNone(self.app.background_pause(owner=True))  # work goes on, on Included AI
        self.assertEqual(self.app.limit_fallback(), 'included/gpt-6-luna')
        pause = self.app.model_pause()
        self.assertEqual((pause['included'], pause['fallback'], pause['name']), (True, True, 'ChatGPT'))
        self.assertEqual(pause['until'], self.app.model_usage[0]['windows'][0]['reset'])  # the line's reset time
        # The window reset: their own model again, and its usual pacing (65% holds background work, as before)
        self.app.model_usage = usage(70)
        self.assertIsNone(self.app.fallback_covers())
        self.assertIsNone(self.app.limit_fallback())
        self.assertIsNone(self.app.model_pause())
        self.assertEqual(self.app.background_pause()['window'], '5h')

    def test_cap_reached_leaves_the_limit_as_today(self):
        self.fallbacks(['included/gpt-6-luna'])
        self.app.model_usage = usage(100)
        self.answer = False  # Included AI answers 429 past its month's cap: its check fails
        self.assertIsNone(self.app.check_fallback())
        self.assertTrue(self.app.background_pause(owner=True)['limited'])
        self.assertEqual(self.app.model_pause()['window'], '5h')
        self.assertNotIn('included', self.app.model_pause())
        self.assertNotIn('standin', self.app.model_pause())


def f_now():
    from machine.timeutil import now
    return now()


def dt_now():
    import datetime
    return datetime.datetime.fromisoformat(f_now())


def model_fallback_gap():
    return f.CHECK_GAP + 1


if __name__ == '__main__':
    unittest.main()
