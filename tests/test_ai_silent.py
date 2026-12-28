"""An AI that finishes no review for days while messages wait is said out loud (machine/app/ai_silent.py), and a review
that failed on an ended sign-in says so instead of "runtime_error", whichever program ran it: OpenClaw, Claude Code in
one go, or our own engine. Stand-in answers and made-up mail only."""
import datetime as dt
import json
import subprocess
import tempfile
import unittest
from pathlib import Path
from types import SimpleNamespace
from unittest import mock

import assistant as a
from machine.models import claude_print
from machine.help import chat as help_chat
import model_check
import model_fallback
from machine.runs import preparation_state
from machine import claude_signin
from machine.app import ai_silent
from machine.engine import runner as engine_runner
from machine.store import review_pause

CLAUDE = 'claude-cli/claude-opus-5-5'
ENDED = ('Failed to authenticate: OAuth session expired and could not be refreshed',
         'Failed to authenticate: this login reached its time limit and cannot be renewed. Run `claude auth login` to sign in again',
         'Failed to authenticate: OAuth token revoked. Log in again.', 'Not logged in · Please run /login', 'Login expired · Sign in again to continue')
NOT_ENDED = ('API Error: 529 Overloaded', 'Claude AI usage limit reached|1795975200', 'Unable to connect to API (ECONNREFUSED)',
             'OAuth access token could not be refreshed: another Claude Code process is holding the refresh lock',
             'OAuth access token could not be refreshed: the disk that holds the Claude Code config directory is full')


def ago(**span):
    return (dt.datetime.now(dt.timezone.utc) - dt.timedelta(**span)).isoformat(timespec='seconds')


class Base(unittest.TestCase):
    def setUp(self):
        self.temp = tempfile.TemporaryDirectory(); self.addCleanup(self.temp.cleanup)
        for part in (mock.patch.dict('os.environ', {'HOME': self.temp.name}), mock.patch.object(Path, 'home', return_value=Path(self.temp.name))):
            part.start(); self.addCleanup(part.stop)
        claude_signin.reset(); self.addCleanup(claude_signin.reset)
        path = Path(self.temp.name) / 'openclaw.json'
        path.write_text(json.dumps({'agents': {'defaults': {'model': {'primary': CLAUDE}}}}))
        token = Path(self.temp.name) / 'token'; token.write_text('test')
        self.config = {'credentials': {'api-token': str(token)}, 'database': str(Path(self.temp.name) / 'x.sqlite'), 'openclaw_config': str(path), 'review_worker': {'enabled': True},
                       'accounts': [{'id': 'work', 'service': 'gmail', 'email': 'o@example.com'}], 'manage_url': 'https://cp.example/setup'}
        self.app = a.App(self.config); self.store = self.app.store
        self.app.batch_review_on = lambda: False  # the agent turn; a batched one has its own test below

    def mail(self, days, n=1):
        self.store.commit_page('work', {}, [{'account_id': 'work', 'source_id': f'm{i}', 'kind': 'gmail.message', 'occurred_at': ago(days=days), 'title': 'Question',
                                             'body': 'Can you confirm?', 'metadata': {'from': 'Sam <sam@example.com>'}, 'deleted': False} for i in range(n)])
        with self.store.connect() as db:
            db.execute('UPDATE events SET ingested_at=?', (ago(days=days),))

    def ran(self, status, days, error=None, name=None):
        with self.store.connect() as db:
            db.execute('INSERT INTO review_runs(run_id,status,started_at,updated_at,finished_at,error) VALUES(?,?,?,?,?,?)',
                       (name or f'{status}{days}', status, ago(days=days), ago(days=days), ago(days=days), error))

    def one(self, sql):
        with self.store.connect() as db:
            row = db.execute(sql).fetchone()
            return tuple(row) if row else None


CHATGPT = 'openai/gpt-6.2-sol'
CHATGPT_LOST = (model_fallback.CHATGPT_ENDED, 'OAuth token refresh failed for openai: invalid_grant',
                'Codex token refresh failed: refresh_token_reused', 'Error 401: token_expired')
CHATGPT_KEPT = ('You have hit your ChatGPT usage limit (plus plan). Try again in ~41 min.', '503 upstream connect error', 'fetch failed: ECONNRESET',
                'OAuth token refresh failed for openai: 503 Service Unavailable', 'OAuth token refresh failed for openai: timeout, please try again')


class Silent(Base):
    def item(self, items=(), limited=None):
        return self.app.silent_item(list(items), self.one("SELECT max(finished_at) FROM review_runs WHERE status='ok'")[0], limited)

    def test_days_without_a_review_while_messages_wait_show_one_line(self):
        self.mail(4, 3); self.ran('ok', 5); self.ran('error', 0, 'runtime_error')
        found = self.item()
        self.assertEqual((found['id'], found['text'], found['url']), ('ai-silent', ai_silent.TEXT, 'https://cp.example/setup?step=model#model'))

    def test_never_while_something_else_explains_it_or_nothing_is_wrong(self):
        self.mail(4); self.ran('error', 5, 'runtime_error')
        self.assertTrue(self.item())
        for name in ai_silent.SAID:
            self.assertIsNone(self.item([{'id': name}]), name)
        self.assertIsNone(self.item(limited={'window': 'limit'}))
        with mock.patch.object(ai_silent, 'models_included', return_value=True):
            self.assertIsNone(self.item())
        self.app.config['review_worker'] = {'enabled': False}
        self.assertIsNone(self.item())
        self.app.config['review_worker'] = {'enabled': True}
        self.ran('ok', 1)
        self.assertIsNone(self.item())

    def test_a_quiet_week_or_a_new_install_is_not_silence(self):
        self.ran('ok', 6); self.mail(0)  # nothing came for days, and then one message
        self.assertIsNone(self.item())
        with self.store.connect() as db:
            db.execute('DELETE FROM review_runs'); db.execute('UPDATE events SET ingested_at=?', (ago(days=9),))
        self.assertIsNone(self.item())  # reviews never started: the first look says how that goes
        self.ran('error', 1)
        self.assertIsNone(self.item())

    def test_a_plan_near_its_limit_says_that(self):
        self.mail(5); self.ran('ok', 5)
        with self.store.connect() as db:
            review_pause.note(db, {'window': 'week', 'until': None})
        self.assertEqual(self.item()['text'], ai_silent.LIMIT_TEXT)

    def test_the_team_hears_it_once_a_day_and_never_for_what_only_the_owner_ends(self):
        self.mail(4); self.ran('error', 4, 'runtime_error')
        with self.assertLogs('personal-assistant', 'ERROR'):
            self.assertTrue(self.app.reviews_silent_note())
        self.app.silent_looked = float('-inf')
        self.assertFalse(self.app.reviews_silent_note())
        self.assertEqual(self.one("SELECT kind,message FROM error_feed WHERE kind LIKE 'ReviewsSilent%'"), ('ReviewsSilent.runtime_error', 'no review result'))
        for window in ('signin', 'week'):
            self.app.silent_looked, self.app.silent_noted = float('-inf'), None
            with self.store.connect() as db:
                review_pause.note(db, {'window': window, 'until': None})
            self.assertFalse(self.app.reviews_silent_note(), window)


class Named(Base):
    def test_claude_codes_own_words_for_an_ended_sign_in_and_for_other_trouble(self):
        for text in ENDED:
            self.assertTrue(claude_signin.said_signed_out(text), text)
        for text in NOT_ENDED:
            self.assertFalse(claude_signin.said_signed_out(text), text)

    def test_a_turn_in_one_go_keeps_that_the_sign_in_ended(self):
        def turn(text):
            answer = json.dumps({'type': 'result', 'is_error': True, 'result': text})
            with mock.patch.object(claude_print, 'ref', return_value='claude-opus-5-5'), \
                    mock.patch.object(claude_print, 'run', side_effect=claude_print.Failed(json.loads(answer)['result'])):
                with self.assertRaises(help_chat.Unavailable) as raised:
                    help_chat.openclaw_model_run(self.config, 'x', None, None)
            return raised.exception.reason
        self.assertEqual({turn(text) for text in ENDED}, {'signed_out'})
        self.assertEqual({turn(text) for text in NOT_ENDED}, {None})
        self.assertFalse(claude_signin.refusing())  # the check says it, never one turn

    def test_a_batched_review_on_an_ended_sign_in_is_no_bug_and_not_its_batchs_fault(self):
        self.app._batch_claim = 'claim'
        receipt = self.app.batch_failed(help_chat.Unavailable('x', reason='signed_out'))
        self.assertEqual((receipt['error'], receipt['reason']), ('runtime_error', 'auth_failed'))
        self.assertFalse(self.app.__dict__.get('_batch_fails'))
        self.assertEqual(self.one("SELECT count(*) FROM error_feed WHERE kind LIKE 'BatchReview%'"), (0,))
        self.assertNotIn('reason', self.app.batch_failed(help_chat.Unavailable('x')))

    def test_our_own_engine_says_why_in_the_same_words(self):
        for error, reason in (('auth_failed', 'auth_failed'), ('no_model', 'model_unavailable'), ('not_eligible', 'not_eligible'), ('provider_error', 'provider_error'), ('refused', None)):
            run = SimpleNamespace(done={'status': 'error', 'error': error}, kind=SimpleNamespace(name='review'), background=True, way=None, over=mock.Mock(is_set=lambda: True))
            me = SimpleNamespace(found=lambda job, run=run: run, app=self.app)
            self.assertEqual(engine_runner.Runner.status(me, {'job_id': 'j'}).get('reason'), reason, error)
        self.assertLessEqual(set(engine_runner.WHY.values()), preparation_state.REVIEW_REASONS)

    def fail(self, **receipt):
        self.mail(0, 60)
        self.ran('ok', 1)
        with self.store.connect() as db:
            db.execute("INSERT INTO milestones(name,at,detail) VALUES('model_check',?,?)", (ago(hours=9), json.dumps(
                {'model': CLAUDE, 'ok': True, 'at': ago(hours=9), 'stamp': model_check.sign_in_stamp(self.config), 'failed': 0})))
        self.app.review_step(lambda request: {'status': 'admitted'})
        self.app.review_step(lambda request: {'status': 'error', 'error': 'runtime_error', 'error_phase': 'runtime', **receipt})
        return self.one("SELECT error FROM review_runs WHERE status='error'")[0]

    def test_a_review_keeps_the_reason_its_runner_gave(self):
        self.assertEqual(self.fail(reason='auth_failed'), 'auth_failed')

    def test_one_without_a_reason_is_asked_once_and_then_says_signed_out(self):
        self.assertEqual(self.fail(reason='unclassified'), 'runtime_error')
        asked = []
        def probe(config, model=None):
            asked.append(model); return False, ENDED[0]
        with self.store.connect() as db:
            self.assertTrue(model_check.last(db)['recheck'])
        self.app.model_check_run(CLAUDE, True, probe)
        self.assertEqual(asked[:1], [None])
        self.assertEqual(self.one("SELECT error FROM review_runs WHERE status='error'"), ('auth_failed',))
        self.assertTrue(claude_signin.refusing())
        with self.store.connect() as db:
            self.assertTrue(self.app.claude_signed_out_hold(db))

    def test_a_chatgpt_sign_in_says_ended_only_when_it_is(self):
        path = Path(self.config['openclaw_config'])
        path.write_text(json.dumps({'agents': {'defaults': {'model': {'primary': CHATGPT}}}, 'auth': {'profiles': {'openai:default': {'provider': 'openai', 'mode': 'oauth'}}}}))
        for text in CHATGPT_LOST + CHATGPT_KEPT:
            found = {'model': CHATGPT, 'ok': False, 'error': text}
            self.assertEqual(model_check.oauth_signed_out(self.config, found, CHATGPT), 'chatgpt' if text in CHATGPT_LOST else None, text)

    def test_an_outage_or_a_limit_is_never_a_sign_out(self):
        self.fail(reason='unclassified')
        for text in NOT_ENDED:
            self.app.model_check_run(CLAUDE, True, lambda config, model=None, text=text: (False, text))
            self.assertFalse(claude_signin.refusing(), text)
        self.assertEqual(self.one("SELECT error FROM review_runs WHERE status='error'"), ('runtime_error',))


if __name__ == '__main__':
    unittest.main()
