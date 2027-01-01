"""Everything that can go wrong while someone whose Machine works on their ChatGPT plan through OpenClaw signs in once more
(machine/app/chatgpt_own.py), with a made-up OpenAI. Each time: the page says what happened, OpenClaw's own sign-in is as it was
and does the work, nothing of the new one is used, and the step and a fixed code are kept for the hosting service."""
import contextlib
import datetime as dt
import json
import sqlite3
import tempfile
import time
import unittest
import urllib.parse
from pathlib import Path
from types import SimpleNamespace
from unittest import mock

import assistant
import fake_openai
import timeutil
from machine.config import LOG
from machine import chatgpt_plan, openclaw_switch
from machine.app import chatgpt_own
from machine.credentials import openclaw_side
from machine.credentials import own_chatgpt as own
from machine.engine import runner
from machine.owner_error import OwnerError
from machine.store import runtime_items

TOKENS, KEYS, MODELS, ANSWERS = '/api/accounts/oauth/token', '/jwks', '/v1/models', '/v1/responses'
NEVER = ('code-secret', 'access-secret', 'refresh-secret', '127.0.0.1', 'robin@', 'oaiapp')  # in no note and no log
BUSY = (503, {})


class Failures(unittest.TestCase):
    def setUp(self):
        self.base = Path(self.enterContext(tempfile.TemporaryDirectory()))
        (self.base / 'openclaw').mkdir()
        (self.base / 'openclaw/openclaw.json').write_text(json.dumps({'agents': {'defaults': {'model': {'primary': 'openai/gpt-fake'}}},
                                                                      'auth': {'profiles': {'openai:default': {'provider': 'openai', 'mode': 'oauth'}}}}))
        with contextlib.closing(sqlite3.connect(self.base / 'openclaw/state.sqlite')) as db, db:
            db.execute('CREATE TABLE auth_profile_store(store_key TEXT PRIMARY KEY, store_json TEXT)')
            db.execute('INSERT INTO auth_profile_store VALUES(?,?)', (openclaw_side.ROW, json.dumps({'profiles': {'openai:default': {'provider': 'openai', 'type': 'oauth', 'access': 'theirs'}}})))
        (self.base / 'key').write_bytes(b'k' * 32)
        (self.base / 'key').chmod(0o600)
        self.config = {'manage_url': 'https://box.example/setup', own.MOVES: True, 'database': str(self.base / 'a.sqlite'), 'openclaw_config': str(self.base / 'openclaw/openclaw.json'),
                       'openclaw_state': str(self.base / 'openclaw/state.sqlite'), 'credential_broker_dir': str(self.base / 'vault'), 'credential_broker_key': str(self.base / 'key')}
        self.openai = fake_openai.FakeOpenAI()
        self.addCleanup(self.openai.close)
        self.enterContext(mock.patch.object(own, 'send', self.openai.open))
        own._vaults.clear()
        own._unsaved.clear()
        chatgpt_plan.forget()
        self.store = assistant.Store(self.base / 'a.sqlite')
        self.theirs = self.files()
        self.enterContext(mock.patch.object(openclaw_side, 'databases', lambda _: [self.base / 'openclaw/state.sqlite']))
        self.app = self.start()
        self.logs = self.enterContext(self.assertLogs('personal-assistant', 'INFO'))

    def start(self):
        app = chatgpt_own.ChatGPTOwnApp()
        app.config, app.store, app.config_path = self.config, self.store, str(self.base / 'config.json')
        self.addCleanup(app.chatgpt_own_stop)
        return app

    def files(self):
        return {path.name: path.read_bytes() for path in (self.base / 'openclaw').iterdir()}

    def press(self, **more):
        return self.app.chatgpt_own_action('chatgpt_own', {'do': 'sign_in', 'background': True, 'away': True, **more}, owner_dashboard=True)['url']

    def address(self, url, **change):
        asked = dict(urllib.parse.parse_qsl(urllib.parse.urlsplit(url).query))
        code = f'code-secret-{len(self.openai.calls)}'
        self.openai.codes[code] = asked
        back = {'code': code, 'state': asked['state'], 'client_id': 'oaiapp_1', **change}
        return asked['redirect_uri'] + '?' + urllib.parse.urlencode({k: v for k, v in back.items() if v is not None})

    def paste(self, address):
        out = self.app.chatgpt_own_action('chatgpt_own', {'do': 'answer', 'address': address}, owner_dashboard=True)
        self.settled()
        return out

    def settled(self):
        end = time.monotonic() + 15
        while (self.app.__dict__.get('_chatgpt_trying') or any(t.name in ('chatgpt-own', 'chatgpt-own-try') and t.is_alive() for t in chatgpt_own.threading.enumerate())) and time.monotonic() < end:
            time.sleep(.02)

    def old_way_goes_on(self, problem, step, code):
        view = self.app.chatgpt_own_view()
        self.assertEqual((view and view['problem'], view and view['waiting']), (problem, False))
        self.assertEqual(self.files(), self.theirs)
        self.assertFalse(chatgpt_plan.ready(self.config))  # so nothing works on the new one
        for background in (False, True):
            self.assertRaises(own.Refused, own.access, self.config, background)
        found = openclaw_switch.failed_try(self.config)
        self.assertEqual((found['step'], found['code'], set(found)), (step, code, {'step', 'code', 'at'}))
        with sqlite3.connect(self.base / 'a.sqlite') as db:
            kept = str(db.execute("SELECT detail FROM milestones WHERE name LIKE 'chatgpt_own%'").fetchall())
        for secret in NEVER:
            self.assertNotIn(secret, kept + ' '.join(self.logs.output))

    # --- on OpenAI's page
    def test_what_goes_on_without_it_is_what_sign_out_says(self):
        """Settings, Model's question at Sign out (dashboard/settings-chatgpt.js CG_OUT)."""
        place = self.base / 'openclaw/openclaw.json'

        def without(model, signed_in=True, **config):
            place.write_text(json.dumps({'agents': {'defaults': {'model': {'primary': model}}},
                                         'auth': {'profiles': {'openai:default': {'provider': 'openai', 'mode': 'oauth'}} if signed_in else {}}}))
            self.app.config = {**self.config, **config}
            return self.app.chatgpt_own_without()
        self.assertEqual(without('openai/gpt-fake'), 'openclaw')
        self.assertEqual(without('openai/gpt-fake', openclaw_off='lean'), 'openclaw')
        self.assertEqual(without('openai/gpt-fake', signed_in=False), 'none')
        self.assertEqual(without('openai/gpt-fake', openai_by='key'), 'other')
        self.assertEqual(without('anthropic/claude-fake'), 'other')
        self.assertEqual(without('included/gpt-fake'), 'included')
        for model, goes_on in (('openai/gpt-fake', 'none'), ('anthropic/claude-fake', 'other'), ('included/gpt-fake', 'included')):  # without OpenClaw
            self.assertEqual(without(model, openclaw_off=True, openclaw_want='off'), goes_on)
        LOG.info('looked')  # setUp waits for a line

    def test_a_no_on_the_page(self):
        self.paste(self.address(self.press(), code=None, error='access_denied'))
        self.old_way_goes_on('declined', 'page', 'access_denied')

    def test_an_admin_who_does_not_allow_it(self):
        self.paste(self.address(self.press(), code=None, error='3p_delegated_access_policy_denied'))
        self.old_way_goes_on('not_allowed', 'page', '3p_delegated_access_policy_denied')

    def test_openai_out_of_order_on_its_page(self):
        self.paste(self.address(self.press(), code=None, error='server_error'))
        self.old_way_goes_on('openai_unreachable', 'page', 'server_error')

    def test_a_page_that_was_closed(self):
        with mock.patch.object(own, 'WAIT', .2):
            self.press()
            time.sleep(.4)
            self.settled()
        self.old_way_goes_on('expired', 'browser', 'expired')

    # --- the address
    def test_a_wrong_address_and_then_the_right_one(self):
        url = self.press()
        for wrong in ('', 'https://chatgpt.com/', self.address(url, state='another')):
            with self.assertRaisesRegex(OwnerError, 'isn’t the address of this sign-in'):
                self.paste(wrong)
        self.assertEqual((self.app.chatgpt_own_view()['waiting'], openclaw_switch.failed_try(self.config)['step']), (True, 'address'))  # it still waits
        self.paste(self.address(url))
        self.assertTrue(self.app.chatgpt_own_view()['signed_in'])

    def test_an_address_that_comes_too_late(self):
        url = self.press()
        self.app.chatgpt_own_action('chatgpt_own', {'do': 'cancel'}, owner_dashboard=True)
        self.settled()
        with self.assertRaisesRegex(OwnerError, 'has ended. Start again'):
            self.paste(self.address(url))
        self.old_way_goes_on(None, 'address', 'too_late')

    def test_the_page_says_how_long_a_link_is_good_and_again_makes_a_new_one(self):
        sheet = (Path(__file__).resolve().parent.parent / 'dashboard' / 'shell-ai-own.js').read_text(encoding='utf-8')
        self.assertIn(f"t('The link works for {own.WAIT // 60} minutes.')", sheet)
        old, new = self.press(), self.press()
        self.assertNotEqual(old, new)
        with self.assertRaisesRegex(OwnerError, 'isn’t the address of this sign-in'):
            self.paste(self.address(old))
        self.paste(self.address(new))
        self.assertTrue(self.app.chatgpt_own_view()['signed_in'])

    def test_an_address_without_its_code(self):
        self.paste(self.address(self.press(), code=None))
        self.old_way_goes_on('incomplete', 'page', 'incomplete')

    # --- the code and who signed in
    def test_a_plan_openai_turns_down(self):
        self.openai.fail[TOKENS] = (400, {'error': 'invalid_grant'})
        self.paste(self.address(self.press()))
        self.old_way_goes_on('turned_down', 'code', 'invalid_grant')
        self.assertTrue(self.app.chatgpt_own_view()['later'])  # the card doesn't ask again

    def test_on_included_ai_the_wait_and_the_refusal_show_too(self):
        """Seen live, December 2026: signed in with a free plan, and the page said nothing at all."""
        self.openai.fail[TOKENS] = (400, {'error': 'invalid_grant'})
        url = self.press()
        with mock.patch.object(chatgpt_plan, 'takes', return_value=False), mock.patch.object(own, 'stands_in', return_value=False), \
                mock.patch.object(self.app, 'chatgpt_own_free', return_value=True):
            self.assertTrue(self.app.chatgpt_own_view()['waiting'])
            self.paste(self.address(url))
            view = self.app.chatgpt_own_view()
            self.assertEqual((view['waiting'], view['problem']), (False, 'turned_down'))
            self.app._chatgpt_ended_at -= chatgpt_own.EXPLAINED
            self.assertIsNone(self.app.chatgpt_own_view())
            self.press()
            self.app.chatgpt_own_action('chatgpt_own', {'do': 'cancel'}, owner_dashboard=True)
            self.settled()
            self.assertIsNone(self.app.chatgpt_own_view())  # stopped by the owner: nothing to explain

    def test_the_next_try_after_that_uses_the_client_id_it_got_once(self):
        asked = lambda url: dict(urllib.parse.parse_qsl(urllib.parse.urlsplit(url).query))  # noqa: E731
        self.openai.fail[TOKENS] = (400, {'error': 'invalid_grant'})
        self.paste(self.address(self.press()))
        again = self.press()  # OpenAI's page can now say itself what is wrong with the plan
        self.assertEqual(asked(again)['client_id'], 'oaiapp_1')
        self.assertNotIn('agent_name_hint', asked(again))
        self.paste(self.address(again, code=None, client_id=None, error='access_denied'))
        self.old_way_goes_on('declined', 'page', 'access_denied')
        third = self.press()  # maybe with another account: registered anew
        self.assertEqual(asked(third)['client_id'], own.REGISTER)
        self.paste(self.address(third))
        self.openai.fail.clear()
        self.paste(self.address(self.press(), client_id=None))  # it was only a code that came too late
        self.assertTrue(self.app.chatgpt_own_view()['signed_in'])
        self.assertEqual(own._record(own.vault(self.config))['client_id'], 'oaiapp_1')
        self.assertNotIn('tried', own._record(own.vault(self.config)))

    def test_openai_away_when_the_code_goes_in(self):
        self.openai.fail[TOKENS] = BUSY
        self.paste(self.address(self.press()))
        self.old_way_goes_on('openai_unreachable', 'code', 'http_503')

    def test_no_network_when_the_code_goes_in(self):
        url = self.press()
        with mock.patch.object(own, 'send', side_effect=ConnectionRefusedError('secret words')):
            self.paste(self.address(url))
        self.old_way_goes_on('openai_unreachable', 'code', 'ConnectionRefusedError')

    def test_an_answer_that_is_not_openais(self):
        self.openai.claims = {'nonce': 'another'}
        self.paste(self.address(self.press()))
        self.old_way_goes_on('identity', 'identity', 'identity')

    def test_openais_keys_away(self):
        self.openai.fail[KEYS] = BUSY
        self.paste(self.address(self.press()))
        self.old_way_goes_on('openai_unreachable', 'identity', 'http_503')

    # --- this Machine
    def test_a_disk_that_takes_nothing(self):
        url, real = self.press(), own._save
        with mock.patch.object(own, '_save', side_effect=OSError('no room')):
            self.paste(self.address(url))
        self.assertIs(own._save, real)
        self.old_way_goes_on('not_saved', 'save', 'OSError')

    def test_a_restart_while_the_page_is_open(self):
        url = self.press()
        self.app.chatgpt_own_stop = lambda: None
        self.app = self.start()  # the service again: the sign-in it waited for is gone
        self.old_way_goes_on('restarted', 'browser', 'restarted')
        with self.assertRaisesRegex(OwnerError, 'has ended. Start again'):
            self.paste(self.address(url))
        self.paste(self.address(self.press()))  # and it works the next time
        self.assertEqual([self.app.chatgpt_own_view()[k] for k in ('signed_in', 'problem')], [True, None])

    def test_a_restart_just_after_it_was_kept(self):
        self.paste(self.address(self.press()))
        with self.store.connect() as db:  # it stopped before it could note that it was done
            db.execute('UPDATE milestones SET at=?,detail=? WHERE name=?', ((timeutil.clock() - dt.timedelta(minutes=1)).isoformat(), '{"open": true, "failed": null}', own.TRY))
        self.app = self.start()
        self.assertEqual([self.app.chatgpt_own_view()[k] for k in ('signed_in', 'problem')], [True, None])
        self.assertIsNone(openclaw_switch.failed_try(self.config))

    # --- signed in, but no work comes out
    def test_signed_in_but_no_model_answers(self):
        self.openai.fail[ANSWERS] = BUSY
        self.paste(self.address(self.press()))
        self.assertEqual(self.app.chatgpt_own_view()['move'], 'answer')  # the page: it tries again by itself, all works as before
        self.old_way_goes_on(None, 'question', 'no_answer')
        self.openai.fail.clear()
        self.app.chatgpt_own_test()
        self.settled()
        self.assertEqual(self.app.chatgpt_own_view()['move'], 'switching')

    def test_the_model_in_use_is_not_on_the_plan(self):
        self.openai.models = [{'slug': 'gpt-other', 'display_name': 'Other', 'visibility': 'list'}]
        self.paste(self.address(self.press()))
        view = self.app.chatgpt_own_view()
        self.assertEqual((view['move'], view['no_model']), ('model', 'gpt-fake'))
        self.assertEqual({k: v for k, v in openclaw_switch.failed_try(self.config).items() if k != 'at'}, {'step': 'model', 'code': 'not_on_plan'})
        self.assertEqual((self.files(), openclaw_switch.unanswered(self.config)), (self.theirs, {'openai/gpt-fake': False}))  # so OpenClaw stays

    # --- when OpenClaw may stop
    def test_openclaw_stays_until_real_work_was_done_on_it(self):
        self.assertFalse(openclaw_switch.proof_due({**self.config, own.MOVES: False}))
        self.paste(self.address(self.press()))
        self.assertTrue(openclaw_switch.proof_due(self.config))
        after = (timeutil.clock() + dt.timedelta(seconds=2)).isoformat()
        for kind, provider, status, at in (('preparation', 'openai', 'error', after), ('profile', 'openai', 'ok', after), ('review', 'included', 'ok', after), ('review', 'openai', 'ok', '2026-01-01T00:00:00+00:00')):
            self.ran(kind, provider, status, at)
            self.assertTrue(openclaw_switch.proof_due(self.config), (kind, provider, status, at))
        self.ran('preparation', 'openai', 'ok', after)
        self.assertFalse(openclaw_switch.proof_due(self.config))

    def test_a_to_do_that_got_no_answer_goes_on_in_openclaw(self):
        self.paste(self.address(self.press()))
        ours = runner.Runner(self.app, engine=object())
        again = {'action': 'start', 'kind': 'preparation', 'job_id': 'j2', 'session_job_id': 's', 'provider': 'openai', 'model': 'gpt-fake', 'background': False}
        for error, there in (('provider_error', True), ('auth_failed', True), ('connection_error', True), ('usage_limited', False), ('runtime_timeout', False)):
            self.ran('preparation', 'openai', 'error', timeutil.now(), error)
            with mock.patch.object(runner.Runner, 'route', lambda *_: SimpleNamespace(api='chatgpt')):
                self.assertEqual(ours.better_there(again), there, error)
        self.ran('preparation', 'openai', 'error', timeutil.now(), 'provider_error')
        with mock.patch.object(runner.Runner, 'route', lambda *_: SimpleNamespace(api='chatgpt')), mock.patch.object(runner.openclaw_off, 'on', return_value=True):
            self.assertFalse(ours.better_there(again))  # there is no OpenClaw any more: tried again here

    def test_a_review_that_failed_goes_on_in_openclaw(self):
        self.paste(self.address(self.press()))
        ours = runner.Runner(self.app, engine=object())
        self.assertTrue(ours.reviews({}))
        with self.store.connect() as db:
            db.executescript(runtime_items.SCHEMA)
            db.execute("INSERT INTO runtime_runs(id,session,kind,provider,model,at,status) VALUES('r1','r1','review','openai','gpt-fake',?,'error')", (timeutil.now(),))
            db.execute("INSERT INTO review_runs(run_id,status,started_at,updated_at,finished_at) VALUES('r1','error',?,?,?)", (timeutil.now(),) * 3)
        self.assertFalse(ours.reviews({}))

    def ran(self, kind, provider, status, at, error=None):
        with self.store.connect() as db:
            db.executescript(runtime_items.SCHEMA)
            db.execute('INSERT INTO runtime_runs(id,session,kind,provider,model,at,status,error) VALUES(lower(hex(randomblob(8))),?,?,?,?,?,?,?)', ('s', kind, provider, 'gpt-fake', at, status, error))

    def test_the_same_failure_is_told_once_a_day(self):
        self.openai.fail[TOKENS] = BUSY
        self.paste(self.address(self.press()))
        first = openclaw_switch.failed_try(self.config)
        self.paste(self.address(self.press()))
        self.assertEqual(openclaw_switch.failed_try(self.config), first)


if __name__ == '__main__':
    unittest.main()
