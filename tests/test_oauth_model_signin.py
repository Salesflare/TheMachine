"""An expired model sign-in reaches its owner even when OpenClaw owns the refresh. No real sends or model calls."""
import datetime as dt
import json
import subprocess
import tempfile
import unittest
from pathlib import Path
from unittest.mock import Mock, patch

import assistant
import model_check
from machine.app import ai_signin, status
from pinned import pinned

MODEL = 'openai/gpt-6.2-sol'
EXPIRED = 'token_expired: Sign in to ChatGPT again in OpenClaw.'
TEXT = 'ChatGPT is signed out, so nothing new gets checked or prepared.'
BODY = 'Nothing new gets checked or prepared until you sign in again.'
AT = '2026-11-09T12:00:00+00:00'
MANAGE = 'https://example.invalid/setup'
SHEET = 'https://example.invalid/open#signin-ai=chatgpt'  # the dashboard, with its sign-in sheet open
OFF = '[Turn these emails off in Settings, Notifications](https://example.invalid/open#settings/resultmail)'


class ModelSignIn(unittest.TestCase):
    def setUp(self):
        tmp = tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        self.path = Path(tmp.name, 'openclaw.json')
        self.app = object.__new__(assistant.App)
        self.app.store = assistant.Store(Path(tmp.name, 'machine.sqlite'))
        self.app.config = {'openclaw_config': str(self.path), 'manage_url': MANAGE, 'telegram_owner': '1'}
        self.app.first_look_over = lambda db: True
        self.app.notify_mail_target = Mock(return_value=('https://example.invalid/mail', 'fake'))
        self.app.notify_on = Mock(return_value=True)
        self.configure()
        self.push, self.telegram, self.mail = Mock(return_value=True), Mock(), Mock(return_value=True)
        reach = patch.object(ai_signin, 'push_reach', return_value=([], 1))
        reach.start()
        self.addCleanup(reach.stop)

    def configure(self, model=MODEL, mode='oauth'):
        self.model = model
        provider = model.partition('/')[0]
        self.path.write_text(json.dumps({'agents': {'defaults': {'model': model}},
                                         'auth': {'profiles': {f'{provider}:default': {'provider': provider, 'mode': mode}}}}))

    def check(self, error=None):
        def cli(args, **kwargs):
            self.assertEqual(args[1:5], ['infer', 'model', 'run', '--gateway'])
            result = {'ok': True, 'outputs': [{'text': 'OK'}]} if not error else {'ok': False, 'error': {'message': error}}
            return subprocess.CompletedProcess(args, int(bool(error)), json.dumps(result), '')
        with patch.object(model_check.model_fallback.openclaw_gateway, 'wait', return_value=True):
            found = self.app.model_check_run(self.model, run=lambda config, model: model_check.probe(config, model, cli))
        self.assertEqual(found['ok'], error is None)
        return found

    def step(self, when=None):
        with patch.object(ai_signin, 'local_tz', return_value=dt.timezone.utc):
            return ai_signin.step(self.app, when, push=self.push, telegram=self.telegram, mail=self.mail)

    def test_chatgpt_without_the_broker_notifies_once_across_checks_then_again_after_recovery(self):
        with pinned(AT) as pin, patch.object(assistant.Store, 'record_error') as faults:
            found = self.check(EXPIRED)
            with patch.object(status, 'main_model', return_value=MODEL), patch.object(status, 'model_ready', return_value=True):
                items = status.needs_you(self.app.config, found)
            self.assertIn({'id': 'chatgpt-signed-out', 'text': TEXT, 'url': MANAGE + '?step=model#model',
                           'action': 'Sign in again', 'sheet': 'chatgpt', 'stay': True}, items)
            self.assertEqual(self.step(pin.at.replace(hour=3)), [])
            self.assertEqual(self.step(), ['push', 'telegram', 'email'])
            payload = self.push.call_args.args[3]
            self.assertEqual((payload['title'], payload['body'], payload['_body'], payload['url']),
                             ('ChatGPT is signed out', BODY, BODY, SHEET))
            self.assertEqual(self.push.call_args.kwargs['kind'], 'result')
            self.assertEqual(self.telegram.call_args.args[1]['text'], TEXT)
            self.assertEqual(self.telegram.call_args.args[1]['buttons'], [[{'text': 'Sign in again', 'url': SHEET}]])
            self.assertEqual(self.mail.call_args.args[2], 'ChatGPT is signed out')
            self.assertEqual(self.mail.call_args.args[3].split('\n\n'),
                             ['ChatGPT is signed out', BODY, 'Sign in again: ' + SHEET, OFF])
            first_delivery = self.mail.call_args.kwargs['delivery']

            pin.move(minutes=5)
            self.check(EXPIRED)
            self.app.store = assistant.Store(self.app.store.path)  # reopen the on-disk notice and check state
            self.assertEqual(self.step(), [])
            self.configure('openai-codex/gpt-6.1-sol')
            pin.move(minutes=5)
            self.check(EXPIRED)
            self.assertEqual(self.step(), [])
            faults.assert_not_called()

            pin.move(minutes=5)
            self.check()
            self.assertEqual(self.step(), [])
            pin.move(minutes=5)
            self.check(EXPIRED)
            self.assertEqual(self.step(), ['push', 'telegram', 'email'])
            self.assertNotEqual(first_delivery, self.mail.call_args.kwargs['delivery'])

    def test_broker_can_warn_before_the_next_check_without_sending_again(self):
        self.app.config['credential_broker'] = True
        with pinned(AT) as pin, patch.object(status, 'sign_in_service', return_value={'state': 'signed_out'}):
            self.check()
            pin.move(minutes=5)
            self.assertEqual(self.step(), ['push', 'telegram', 'email'])
            self.check(EXPIRED)
            self.assertEqual(self.step(), [])

    def test_other_oauth_provider_uses_the_same_choices_and_non_auth_failures_still_report(self):
        self.configure('anthropic/claude-sonnet')
        self.app.notify_on.side_effect = lambda kind, channel: channel == 'push'
        with pinned(AT) as pin, patch.object(self.app.store, 'record_error') as faults:
            self.check('OAuth token refresh failed for anthropic: HTTP 503. Please try again shortly.')
            self.assertEqual(self.step(), [])
            faults.assert_called_once()
            faults.reset_mock()
            pin.move(minutes=5)
            self.check('OAuth token refresh failed for anthropic: invalid_grant. Please try again or re-authenticate.')
            self.assertEqual(self.step(), ['push'])
            payload = self.push.call_args.args[3]
            self.assertEqual((payload['title'], payload['body'], payload['_body']), ('Claude is signed out', BODY, BODY))
            faults.assert_not_called()
            self.telegram.assert_not_called()
            self.mail.assert_not_called()

    def test_provider_without_a_named_title_uses_the_same_push_and_email_body(self):
        self.configure('google-gemini-cli/gemini-fixture')
        with pinned(AT):
            self.check('OAuth token refresh failed for google-gemini-cli: invalid_grant.')
            self.assertEqual(self.step(), ['push', 'telegram', 'email'])
        payload = self.push.call_args.args[3]
        self.assertEqual((payload['title'], payload['body'], payload['_body']), ('Your AI is signed out', BODY, BODY))
        self.assertEqual(self.mail.call_args.args[2], 'Your AI is signed out')
        self.assertEqual(self.mail.call_args.args[3].split('\n\n'),
                         ['Your AI is signed out', BODY, 'Sign in again: ' + MANAGE.rsplit('/setup', 1)[0] + '/open#signin-ai=pick', OFF])

    def test_an_api_key_error_and_an_old_models_lapse_do_not_notify(self):
        with pinned(AT), patch.object(self.app.store, 'record_error') as faults:
            self.configure(mode='api_key')
            self.assertTrue(self.check('401 Unauthorized: token_expired')['key_refused'])
            self.assertEqual(self.step(), [])
            faults.assert_not_called()  # the owner's own key, refused: Needs you asks for a new one (model_check.key_refused)
            self.configure()
            self.check(EXPIRED)
            self.configure('included/gpt-6-luna')
            self.assertEqual(self.step(), [])


if __name__ == '__main__':
    unittest.main()
