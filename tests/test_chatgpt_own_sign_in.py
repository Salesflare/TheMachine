"""The Machine's own official ChatGPT sign-in (machine/credentials/own_chatgpt.py), against a made-up OpenAI."""
import contextlib
import io
import json
import logging
import multiprocessing
import socket
import tempfile
import time
import unittest
import urllib.parse
from pathlib import Path
from unittest import mock

from cryptography.hazmat.primitives.asymmetric import rsa

import fake_openai
from machine import chatgpt_plan
from machine.engine import own_ai
from machine.credentials import __main__ as command
from machine.credentials import own_chatgpt as own
from machine.credentials.vault import VaultError

TOKENS = '/api/accounts/oauth/token'


def renew_in_a_process(config, home, results):
    """Another process whose token is near its end, at the same moment."""
    fake = mock.Mock(home=home)
    results.put(own.access(config, False, opener=lambda request, timeout: fake_openai.FakeOpenAI.open(fake, request, timeout))[0])


class OwnSignIn(unittest.TestCase):
    def setUp(self):
        temp = tempfile.TemporaryDirectory()
        self.addCleanup(temp.cleanup)
        self.base, self.at = Path(temp.name), time.time()
        self.config = {own.FLAG: True, 'credential_broker_dir': str(self.base / 'vault'), 'credential_broker_key': str(self.base / 'key')}
        (self.base / 'key').write_bytes(b'k' * 32)
        (self.base / 'key').chmod(0o600)
        self.openai = fake_openai.FakeOpenAI(self.now)
        self.addCleanup(self.openai.close)
        own._vaults.clear()
        own._unsaved.clear()

    def now(self):
        return self.at

    def attempt(self, **kw):
        attempt = own.Attempt(self.config, opener=self.openai.open, now=self.now, **kw)
        self.addCleanup(attempt.cancel)
        return attempt

    def sign_in(self, client_id='oaiapp_1', **kw):
        attempt = self.attempt(**kw)
        self.openai.browser(attempt.url, client_id)
        self.assertEqual(attempt.wait(5), 'signed_in')
        return attempt

    def record(self):
        return own._record(own.vault(self.config))

    def access(self, background=False, **kw):
        return own.access(self.config, background, opener=self.openai.open, now=self.now, **kw)[0]

    def refused(self, code, call, *args, **kw):
        with self.assertRaises(own.Refused) as found:
            call(*args, **kw)
        self.assertEqual(str(found.exception), code)

    def renewals(self):
        return [form for path, form, _ in self.openai.calls if path == TOKENS and form['grant_type'] == 'refresh_token']

    def test_the_first_sign_in_registers_the_machine_and_keeps_its_own_client(self):
        attempt = self.attempt(words='For what you ask.')
        url = urllib.parse.urlsplit(attempt.url)
        asked = dict(urllib.parse.parse_qsl(url.query))
        self.assertEqual(f'{url.scheme}://{url.netloc}{url.path}', 'https://auth.openai.com/api/accounts/authorize')
        self.assertEqual((asked['client_id'], asked['agent_name_hint'], asked['response_type'], asked['code_challenge_method'], asked['resource']),
                         ('dynamic_agent_client', 'The Machine', 'code', 'S256', 'https://api.openai.com/v1'))
        self.assertRegex(asked['redirect_uri'], r'^http://127\.0\.0\.1:\d+/auth/callback$')
        self.assertRegex(asked['ext_agent_host_id'], r'^urn:uuid:[0-9a-f-]{36}$')
        self.assertEqual(asked['scope'].split(), ['openid', 'profile', 'email', 'offline_access', 'resource.invoke', 'chatgpt.tokens.use.direct'])
        status, text, ended = self.openai.browser(attempt.url)
        self.assertEqual((status, text), (200, 'You are signed in. You can close this tab.'))
        self.assertTrue(ended.endswith('/auth/done'))  # the code is out of the address bar
        self.assertEqual(attempt.wait(5), 'signed_in')
        form = next(form for path, form, _ in self.openai.calls if path == TOKENS)
        self.assertEqual((form['client_id'], form['redirect_uri'], form['resource']), ('oaiapp_1', asked['redirect_uri'], asked['resource']))
        kept = self.record()
        self.assertEqual((kept['client_id'], kept['subject'], kept['host_id'], kept['background']), ('oaiapp_1', 'user-1', asked['ext_agent_host_id'], False))
        self.assertNotIn('id_token', kept)
        self.assertEqual(kept['said'], [{'at': int(self.at), 'background': False, 'words': 'For what you ask.'}])
        self.assertEqual(self.access(), kept['access_token'])
        with self.assertRaises(OSError):  # the listener is gone
            fake_openai.visit(asked['redirect_uri'])

    def test_later_sign_ins_use_the_same_client_and_only_the_same_account(self):
        self.sign_in()
        first = self.record()
        again = self.attempt()
        asked = dict(urllib.parse.parse_qsl(urllib.parse.urlsplit(again.url).query))
        self.assertEqual((asked['client_id'], asked['ext_agent_host_id']), ('oaiapp_1', first['host_id']))
        self.assertFalse({'agent_name_hint', 'id_token_hint', 'login_hint', 'prompt'} & set(asked))
        self.openai.browser(again.url, None)  # the callback may leave the client id out
        self.assertEqual(again.wait(5), 'signed_in')
        self.assertNotIn(first['refresh_token'], self.openai.live)  # the one it took the place of ended at OpenAI
        before = self.record()
        for change, client, why in (('user-2', 'oaiapp_1', 'other_account'), ('user-1', 'oaiapp_9', 'incomplete')):
            with self.subTest(why):
                self.openai.subject = change
                attempt = self.attempt()
                self.openai.browser(attempt.url, client)
                self.assertEqual((attempt.wait(5), self.record()), (why, before))
        self.openai.subject = 'user-2'
        self.sign_in('oaiapp_2', another=True)
        self.assertEqual((self.record()['client_id'], self.record()['subject'], self.record()['host_id']), ('oaiapp_2', 'user-2', first['host_id']))

    def test_an_answer_that_is_not_this_sign_ins_own_is_never_taken(self):
        attempt = self.attempt()
        for change in ({'state': 'other'}, {'state': None}):
            self.assertEqual(self.openai.browser(attempt.url, **change)[0], 404)
        port = attempt.redirect.split(':')[2].split('/')[0]
        self.assertEqual(fake_openai.visit(attempt.redirect + '?state=' + attempt.state, {'Host': 'evil.example:' + port})[0], 403)
        self.assertEqual(fake_openai.visit(attempt.redirect.replace('/callback', '/done'))[0], 404)
        self.assertFalse(attempt.done.is_set())  # it still waits for the real one
        self.assertEqual(self.openai.calls, [])
        attempt.cancel()
        stranger = rsa.generate_private_key(public_exponent=65537, key_size=2048)
        for name, claims, key in (('nonce', {'nonce': 'other'}, None), ('audience', {'aud': 'oaiapp_other'}, None), ('issuer', {'iss': 'https://evil.example'}, None),
                                  ('ended', {'exp': self.at - 100}, None), ('two audiences', {'aud': ['oaiapp_1', 'x']}, None), ('no subject', {'sub': ''}, None),
                                  ('signature', {}, stranger)):
            with self.subTest(name):
                self.openai.claims, self.openai.key = claims, key or fake_openai.KEY
                attempt = self.attempt()
                self.openai.browser(attempt.url)
                self.assertEqual((attempt.wait(5), self.record().get('access_token')), ('identity', None))
        for token in (None, 'x', 'a.b.c', fake_openai.jwt({}, alg='none')):
            self.refused('identity', own.identity, token, 'oaiapp_1', 'n', [], self.at)

    def test_a_hosted_machine_with_its_own_flag_signs_in_from_another_device(self):
        self.config.update({'manage_url': 'https://box.example/_manage', own.HOSTED: True})
        attempt = self.attempt(away=True)
        self.openai.codes['code-1'] = dict(urllib.parse.parse_qsl(urllib.parse.urlsplit(attempt.url).query))
        self.assertTrue(attempt.answered(urllib.parse.urlencode({'code': 'code-1', 'client_id': 'oaiapp_1', 'state': attempt.state})))
        self.assertEqual(attempt.wait(5), 'signed_in')
        self.config[own.HOSTED] = False
        self.refused('not_offered', own.access, self.config, False)

    def test_from_another_device_only_the_answer_crosses(self):
        attempt = self.attempt(away=True)
        asked = dict(urllib.parse.parse_qsl(urllib.parse.urlsplit(attempt.url).query))
        port = int(asked['redirect_uri'].removeprefix('http://127.0.0.1:').removesuffix('/auth/callback'))
        self.assertIn(port, own.PORTS)
        self.assertIsNone(attempt.server)
        with self.assertRaises(OSError):
            socket.create_connection(('127.0.0.1', port), 1).close()  # nothing listens on the Machine
        self.assertNotIn(attempt.verifier, attempt.url)
        self.openai.codes['code-1'] = asked
        self.assertFalse(attempt.answered('code=code-1&client_id=oaiapp_1&state=other'))
        self.assertFalse(attempt.done.is_set())
        self.assertTrue(attempt.answered(urllib.parse.urlencode({'code': 'code-1', 'client_id': 'oaiapp_1', 'state': attempt.state})))
        self.assertEqual(attempt.wait(5), 'signed_in')

    def test_openai_turns_the_code_down(self):
        # the free plan, seen live: their page lets them say yes, and then the code isn't taken. Nothing is kept or changed
        for code, outcome in (('invalid_grant', 'turned_down'), ('invalid_client', 'refused')):
            self.openai.fail[TOKENS] = (400, {'error': {'code': code}})
            attempt = self.attempt()
            self.openai.browser(attempt.url, 'oaiapp_1')
            self.assertEqual((attempt.wait(5), own.status(self.config)['signed_in'], self.record().get('client_id')), (outcome, False, None))

    def test_a_no_is_a_no(self):
        attempt = self.attempt()
        self.openai.browser(attempt.url, None, error='access_denied', code=None)
        self.assertEqual((attempt.wait(5), self.openai.calls), ('declined', []))
        for error, more, outcome in (('access_denied', {'error_code': '3p_delegated_access_policy_denied'}, 'not_allowed'),
                                     ('access_denied', {'error_description': '3p_delegated_access_policy_denied'}, 'not_allowed'),
                                     ('temporarily_unavailable', {}, 'openai_unreachable'), ('invalid_scope', {}, 'refused')):
            attempt = self.attempt()
            self.openai.browser(attempt.url, None, error=error, code=None, **more)
            self.assertEqual((attempt.wait(5), self.openai.calls), (outcome, []), (error, more))
        # signed in, but not for the plan: kept, never used, and asked again only when they start over themselves
        self.openai.scope = 'openid profile email offline_access resource.invoke'
        attempt = self.attempt(background=True)
        self.openai.browser(attempt.url)
        self.assertEqual(attempt.wait(5), 'no_plan')
        self.refused('no_plan', self.access)
        self.assertFalse(own.status(self.config)['plan'])
        self.openai.scope = fake_openai.PLAN
        self.assertIn('prompt=consent', self.sign_in(client_id=None).url)
        self.assertTrue(own.status(self.config)['plan'])

    def test_a_new_sign_in_takes_the_place_of_a_working_one_only_once_it_passed(self):
        self.sign_in()
        before, asked = self.record(), []

        def works(token):  # while it is tried, the one from before is in use and alive at OpenAI
            asked.append(token)
            self.assertEqual(self.record(), before)
            self.assertIn(before['refresh_token'], self.openai.live)
            return False

        def again(client, **kw):
            attempt = self.attempt(another=True, **kw)
            self.openai.browser(attempt.url, client)
            return attempt.wait(5)
        self.openai.subject = 'user-2'
        self.assertEqual(again('oaiapp_2', works=works), 'kept_before')
        self.assertEqual((len(asked), self.record(), self.openai.live), (1, before, {before['refresh_token']}))  # and the new one ended
        self.openai.scope = 'openid profile email offline_access resource.invoke'  # not for the plan: the same
        self.assertEqual((again('oaiapp_2', works=works), len(asked), self.record()), ('kept_before', 1, before))
        self.openai.scope = fake_openai.PLAN
        self.assertEqual(again('oaiapp_2', works=lambda token: chatgpt_plan.works(token, opener=self.openai.open)), 'signed_in')
        self.assertEqual((self.record()['subject'], self.openai.live), ('user-2', {self.record()['refresh_token']}))
        self.openai.models = []
        self.assertFalse(chatgpt_plan.works('any', opener=self.openai.open))

    def test_what_each_model_said_is_kept_with_this_sign_in(self):
        ask = lambda token, name: chatgpt_plan.answers_on(token, name, opener=self.openai.open)  # noqa: E731
        prove = lambda *names: own.prove(self.config, names, ask, opener=self.openai.open, now=self.now)  # noqa: E731
        self.sign_in()
        self.assertRaises(own.Refused, prove, 'gone')  # not without the yes for its own work
        self.sign_in(background=True)
        there = self.openai.models[0]
        there = there['slug'] if isinstance(there, dict) else there
        prove(there, 'gone')
        self.assertEqual(own.status(self.config)['models'], {there: True, 'gone': False})
        own.prove(self.config, ['quiet'], lambda *_: None, opener=self.openai.open, now=self.now)
        self.assertNotIn('quiet', own.status(self.config)['models'])
        self.sign_in(background=True)
        self.assertEqual(own.status(self.config)['models'], {})

    def test_a_token_renewed_while_the_new_one_is_tried_ends_too(self):
        self.sign_in()

        def works(token):
            self.at += 3300
            self.access()
            return True
        attempt = self.attempt(another=True, works=works)
        self.openai.browser(attempt.url, 'oaiapp_2')
        self.assertEqual(attempt.wait(5), 'signed_in')
        self.assertEqual(self.openai.live, {self.record()['refresh_token']})

    def test_the_machines_own_work_needs_its_own_yes(self):
        self.sign_in()
        self.refused('no_background', self.access, background=True)
        self.assertTrue(self.access())
        own.set_background(self.config, True, 'Also for work it does by itself.', now=self.now)
        self.assertTrue(self.access(background=True))
        own.set_background(self.config, False, now=self.now)
        self.refused('no_background', self.access, background=True)
        self.assertEqual([(s['background'], s['words']) for s in self.record()['said'][1:]], [(True, 'Also for work it does by itself.'), (False, '')])

    def test_a_cancel_or_sign_out_while_its_answer_is_on_the_way_keeps_nothing(self):
        def meanwhile(act):
            """The next attempt, with `act` run once the tokens are in and the keys are still being fetched."""
            def opener(request, timeout=None):
                answer = self.openai.open(request, timeout=timeout)
                if request.full_url == own.TOKEN and b'authorization_code' in request.data:
                    act(attempt)
                return answer
            attempt = own.Attempt(self.config, opener=opener, now=self.now)
            self.addCleanup(attempt.cancel)
            with contextlib.suppress(OSError):  # its listener is gone
                self.openai.browser(attempt.url)
            return attempt.wait(5)
        out = lambda attempt: own.sign_out(self.config, opener=self.openai.open, sleep=lambda s: None)  # noqa: E731
        for name, act in (('cancel', lambda attempt: attempt.cancel()), ('sign out', out)):
            with self.subTest(name):
                self.assertEqual(meanwhile(act), 'canceled')
                self.assertIsNone(self.record().get('access_token'))
                self.assertFalse(self.openai.live)  # what it was given ended at OpenAI
        self.sign_in()
        self.assertEqual(meanwhile(out), 'canceled')
        self.refused('signed_out', self.access)
        done = self.sign_in()
        done.cancel()  # too late to cancel: it is a sign-in, with Sign out
        self.assertEqual((done.outcome, bool(self.access())), ('signed_in', True))

    def test_a_yes_taken_back_while_a_renewal_waits_counts(self):
        self.sign_in(background=True)
        self.at += 3300  # near its end: the next call renews it
        renew = own.renew

        def later(*args, **kw):  # as a turn that waited for the lock finds it
            own.set_background(self.config, False, now=self.now)
            return renew(*args, **kw)
        with mock.patch.object(own, 'renew', later):
            self.refused('no_background', self.access, background=True)
        self.assertTrue(self.access())

    def test_without_node_to_check_the_signature_no_sign_in_starts(self):
        self.refused('not_offered', own.Attempt, {**self.config, 'node': '/nowhere/node'})

    def test_switched_off_there_is_none_of_it(self):
        self.sign_in()
        for change in ({own.FLAG: False}, {own.FLAG: 'yes'}, {'manage_url': 'https://box.example/_manage', own.HOSTED: False}, {'manage_url': 'https://box.example/_manage', own.HOSTED: 'yes'}):
            config = {**self.config, **change}
            self.assertEqual(own.status(config), {'offered': False})
            self.refused('not_offered', own.access, config, False)
            self.refused('not_offered', own.Attempt, config)

    def test_it_renews_before_the_end_and_saves_before_it_uses(self):
        self.sign_in()
        first = self.record()
        self.at += 2900
        self.assertEqual(self.access(), first['access_token'])
        self.at += 200
        new = self.access()
        self.assertNotEqual(new, first['access_token'])
        self.assertEqual((self.record()['access_token'], self.record()['renewing']), (new, None))
        self.assertEqual(self.renewals(), [{'grant_type': 'refresh_token', 'client_id': 'oaiapp_1', 'refresh_token': first['refresh_token'],
                                            'resource': 'https://api.openai.com/v1'}])
        self.assertNotEqual(self.access(refused=new), new)  # OpenAI turned it down: another, once
        self.assertEqual(self.access(refused=new), self.record()['access_token'])  # someone else renewed it already
        self.assertEqual(len(self.renewals()), 2)
        shown = own.status(self.config)
        self.assertEqual((shown['renewals'], shown['renewed_at']), (2, int(self.at)))
        self.sign_in()
        self.assertEqual(own.status(self.config)['renewals'], 0)

    def test_two_processes_renew_once(self):
        self.sign_in()
        store = own.vault(self.config)
        own._save(store, {**self.record(), 'expires_at': int(self.at) + 60})
        context, results = multiprocessing.get_context('spawn'), None
        results = context.Queue()
        both = [context.Process(target=renew_in_a_process, args=(self.config, self.openai.home, results)) for _ in range(2)]
        for one in both:
            one.start()
        found = {results.get(timeout=30) for _ in both}
        for one in both:
            one.join(10)
        self.assertEqual((len(self.renewals()), found), (1, {self.record()['access_token']}))

    def test_a_passing_failure_keeps_the_sign_in_and_a_dead_one_asks_again(self):
        self.sign_in()
        kept = self.record()['refresh_token']
        self.at += 3100
        self.openai.fail[TOKENS] = (503, {})
        self.assertTrue(self.access())  # ten minutes left: still good
        self.assertTrue(self.access())
        self.assertEqual((len(self.renewals()), self.record()['refresh_token']), (1, kept))  # and not asked at every call
        self.at += 450
        self.refused('ending', self.access)
        self.assertEqual(self.record()['refresh_token'], kept)
        self.at += 3600
        self.openai.fail[TOKENS] = (400, {'error': {'code': 'invalid_grant', 'message': kept}})
        self.refused('signed_out', self.access)
        record = self.record()
        self.assertEqual((record['access_token'], record['refresh_token'], record['client_id']), (None, None, 'oaiapp_1'))
        self.assertNotIn(kept, json.dumps(record))
        self.assertTrue(own.status(self.config)['ended'])
        del self.openai.fail[TOKENS]
        self.sign_in(None)
        self.assertFalse(own.status(self.config)['ended'])

    def test_a_disk_that_takes_nothing_never_loses_the_new_pair(self):
        self.sign_in()
        self.at += 3100
        real, store = own._save, own.vault(self.config)

        def full_after_the_answer(store, record):
            if record.get('renewing') is None:
                raise VaultError('full')
            real(store, record)
        with mock.patch.object(own, '_save', full_after_the_answer):
            self.refused('not_saved', self.access)  # never used while only in memory
            self.refused('not_saved', self.access)
        self.assertEqual(len(self.renewals()), 1)
        new = self.access()
        self.assertEqual((new, self.record()['access_token'], own._unsaved), (own._record(store)['access_token'], new, {}))
        self.assertEqual(len(self.renewals()), 1)
        self.at += 3100
        with mock.patch.object(own, '_save', side_effect=VaultError('full')):  # full from the start: OpenAI isn't even asked
            self.refused('not_saved', self.access)
        self.assertEqual(len(self.renewals()), 1)

    def test_a_crash_between_the_answer_and_the_disk_ends_in_a_clear_sign_in_again(self):
        self.sign_in()
        self.at += 3100
        with mock.patch.object(own, '_pair', side_effect=KeyboardInterrupt), self.assertRaises(KeyboardInterrupt):
            self.access()
        self.refused('signed_out', self.access)  # the spent token is tried once, never in a loop
        self.assertEqual(len(self.renewals()), 2)
        self.assertTrue(own.status(self.config)['ended'])

    def test_an_unused_sign_in_stays_alive(self):
        self.sign_in()
        own.keep_alive(self.config, self.openai.open, self.now)
        self.at += 8 * 86400
        own.keep_alive(self.config, self.openai.open, self.now)
        own.keep_alive(self.config, self.openai.open, self.now)
        self.assertEqual(len(self.renewals()), 1)

    def test_sign_out_ends_it_at_openai_and_here(self):
        for down in (False, True):
            with self.subTest(down=down):
                self.sign_in('oaiapp_1' if not down else None, background=True)
                record = self.record()
                self.openai.fail = {'/revoke': (503, {})} if down else {}
                self.assertEqual(own.sign_out(self.config, self.openai.open, sleep=lambda s: None), not down)
                self.assertEqual(record['refresh_token'] in self.openai.live, down)
                left = self.record()
                self.assertEqual((left['client_id'], left['state'], left['background']), ('oaiapp_1', 'signed_out', False))
                self.assertFalse({'access_token', 'refresh_token', 'email'} & set(left))
                self.refused('signed_out', self.access)
                self.assertFalse(own.status(self.config)['ended'])  # they did this themselves: nothing to say
                self.openai.fail = {}

    def test_the_sign_in_services_own_things_stay_as_they_are(self):
        store = own.vault(self.config)
        with store.locked():
            store.write({**store.read(), 'credentials': {'chatgpt': {'kind': 'oauth', 'access_token': 'theirs'}}, 'owner': 'broker', 'callers': {'app': {}}})
        self.sign_in()
        own.sign_out(self.config, self.openai.open, sleep=lambda s: None)
        doc = store.read()
        self.assertEqual((doc['credentials'], doc['owner'], doc['callers']), ({'chatgpt': {'kind': 'oauth', 'access_token': 'theirs'}}, 'broker', {'app': {}}))

    def test_a_secret_is_in_the_vault_and_nowhere_else(self):
        said = io.StringIO()
        with contextlib.redirect_stdout(said), contextlib.redirect_stderr(said), self.assertLogs(level='DEBUG') as logs:
            logging.getLogger().debug('one line, so there is something to look at')
            attempt = self.sign_in()
            self.at += 3100
            self.access()
            self.openai.fail[TOKENS] = (400, {'error': self.record()['refresh_token']})
            self.at += 3600
            self.refused('ending', self.access)
            print(own.status(self.config), attempt.url, self.record()['last_error'])
        text = said.getvalue() + ' '.join(logs.output)
        for secret in ('access-secret', 'refresh-secret', 'code-secret', attempt.verifier):
            self.assertNotIn(secret, text)
            for path in self.base.rglob('*'):
                if path.is_file():
                    self.assertNotIn(secret.encode(), path.read_bytes(), path.name)
        self.assertEqual((self.base / 'vault' / 'vault.sealed').stat().st_mode & 0o777, 0o600)

    def test_the_command(self):
        def run(*args, config=None, **kw):
            out = io.StringIO()
            with contextlib.redirect_stdout(out), contextlib.redirect_stderr(out), mock.patch.object(own, 'send', self.openai.open), \
                    mock.patch.object(command.webbrowser, 'open', **kw):
                return command.main(list(args), config=config or self.config), out.getvalue()
        code, text = run('chatgpt-sign-in', '--background', side_effect=lambda url: self.openai.browser(url) and True)
        self.assertEqual(code, 0, text)
        self.assertNotIn('auth.openai.com', text)
        self.assertIn('work it does by itself', self.record()['said'][0]['words'])
        self.assertTrue(self.record()['background'])
        for args, yes in (((), True), (('--another',), False)):  # OpenAI ended it: the same account's earlier yes goes on, another's doesn't
            own._save(own.vault(self.config), {**self.record(), 'background': True, 'state': 'signed_out', 'last_error': {'code': 'x', 'at': 1}, 'access_token': None, 'refresh_token': None})
            self.assertEqual(run('chatgpt-sign-in', *args, side_effect=lambda url: self.openai.browser(url, 'oaiapp_2' if '--another' in args else 'oaiapp_1') and True)[0], 0)
            self.assertEqual(self.record()['background'], yes)
        self.assertEqual(run('chatgpt-sign-out'), (0, 'Signed out.\n'))
        self.assertEqual(run('chatgpt-sign-in', return_value=False)[0], 1)
        with mock.patch.object(command.webbrowser, 'open', side_effect=AssertionError), mock.patch.object(own.Attempt, 'wait', lambda self: 'signed_in'), \
                mock.patch('machine.engine.own_ai.choose') as choose:
            code, text = run('chatgpt-sign-in', '--background', '--link', '--use')
            self.assertEqual((code, text.splitlines()[-1], choose.call_args.args[1]), (0, 'signed_in', 'chatgpt'))
            self.assertIn('https://auth.openai.com/', text)
            choose.side_effect = own_ai.Refused('no')
            self.assertEqual(run('chatgpt-sign-in', '--link', '--use')[1].splitlines()[-1], 'no_answer')
        self.assertEqual(run('chatgpt-sign-in', config={own.FLAG: False})[0], 2)


if __name__ == '__main__':
    unittest.main()
