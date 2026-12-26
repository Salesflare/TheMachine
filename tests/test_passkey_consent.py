"""machine/web/passkey_consent.py: at the address for AIs an AI is let in only with the owner's passkey, once, for the
very request and choice the passkey signed."""
import base64
import hashlib
import importlib.util
import itertools
import json
import os
import re
import tempfile
import threading
import time
import unittest
import urllib.parse
from pathlib import Path
from unittest import mock

from machine import ai_access
from machine.app import ai_access as ai_app
from machine.ai import reach as ai_reach
from machine.web import passkey, passkey_consent
import test_passkey as made_up

try:
    from cryptography.hazmat.primitives import hashes
    from cryptography.hazmat.primitives.asymmetric import ec, padding, rsa
except ImportError:
    if os.environ.get('CI'):  # CI installs it (ci.yml): there these tests run, never skip
        raise
    ec = None

spec = importlib.util.spec_from_file_location('passkey_consent_assistant', Path(__file__).parent.parent.joinpath('assistant.py'))
a = importlib.util.module_from_spec(spec)
spec.loader.exec_module(a)

HOST = 'ann.mcp.themachine.computer'
DASHBOARD = 'https://machine.example:8443'
ORIGIN = {'Origin': 'https://' + HOST, 'Sec-Fetch-Site': 'same-origin'}
CLAUDE = 'https://claude.ai/api/mcp/auth_callback'
ACCOUNTS = [{'id': 'w', 'boundary': 'work:acme.example', 'service': 'gmail', 'transport': 'gog', 'email': 'pat@acme.example'},
            {'id': 'p', 'boundary': 'personal:pat@home.example', 'service': 'gmail', 'transport': 'gog', 'email': 'pat@home.example'}]


COUNT = itertools.count(8)  # an authenticator's count goes up with each use; test_passkey's made ones start at 7


def signed(options, key, ident, host=HOST, origin=None, kind='webauthn.get', flags=0x05, count=None, by=None):
    """What a browser sends back once a passkey signed a request."""
    client = json.dumps({'type': kind, 'challenge': options['challenge'], 'origin': origin or 'https://' + HOST, 'crossOrigin': False}).encode()
    data = hashlib.sha256(host.encode()).digest() + bytes([flags]) + (next(COUNT) if count is None else count).to_bytes(4, 'big')
    over, by = data + hashlib.sha256(client).digest(), by or key
    signature = by.sign(over, padding.PKCS1v15(), hashes.SHA256()) if isinstance(by, rsa.RSAPrivateKey) else by.sign(over, ec.ECDSA(hashes.SHA256()))
    return {'id': passkey.b64u(ident), 'clientDataJSON': passkey.b64u(client), 'authenticatorData': passkey.b64u(data), 'signature': passkey.b64u(signature)}


@unittest.skipIf(ec is None, 'needs the cryptography package')
class Consent(unittest.TestCase):
    def setUp(self):
        self.temp = tempfile.TemporaryDirectory()
        self.addCleanup(self.temp.cleanup)
        self.store = a.Store(Path(self.temp.name) / 'events.sqlite')
        self.app = object.__new__(a.App)
        self.app.store, self.app.token, self.app.stop = self.store, 'test-token', threading.Event()
        self.app.ai_limiter = ai_access.Limiter()
        self.app.config = {'accounts': [dict(x) for x in ACCOUNTS], 'tailscale_owner': 'owner@example.com', 'database': str(Path(self.temp.name) / 'events.sqlite'),
                           'dashboard_host': 'machine.example:8443', 'port': 0, 'http_timeout': 2}
        self.app.ai_reach_kept = (time.monotonic(), {'name': 'ann'})
        self.side = ai_app.AiReachSide(self.app)
        self.keys = passkey.of(self.app)
        _, _, data = self.http('POST', '/oauth/register', json.dumps({'redirect_uris': [CLAUDE], 'client_name': 'Claude'}).encode(), {})
        self.client = json.loads(data)['client_id']
        self.verifier = 'v' * 48
        self.challenge = base64.urlsafe_b64encode(hashlib.sha256(self.verifier.encode()).digest()).rstrip(b'=').decode()

    def http(self, method, path, body=b'', headers=ORIGIN):
        return self.side.handle(method, path, headers, body, HOST)

    def post(self, path, form, headers=ORIGIN):
        status, _, data = self.http('POST', path, json.dumps(form).encode(), headers)
        return status, json.loads(data)

    def add(self, key=None, ident=b'c' * 32, alg=-7):
        key = key or ec.generate_private_key(ec.SECP256R1())
        secret = self.keys.start(HOST)
        asked = self.keys.options(secret, HOST)
        self.keys.finish(secret, HOST, made_up.made(asked['challenge'], key=key, ident=ident, alg=alg))
        return key

    def form(self, **change):
        return {'client_id': self.client, 'redirect_uri': CLAUDE, 'state': 'st', 'code_challenge': self.challenge, 'scope': 'read',
                'resource': f'https://{HOST}/mcp', 'level': 'read', 'area': 'both', 'expiry': '30d', 'choice': 'connect', **change}

    def query(self, **change):
        return urllib.parse.urlencode({'response_type': 'code', 'client_id': self.client, 'redirect_uri': CLAUDE, 'state': 'st', 'code_challenge': self.challenge,
                                       'code_challenge_method': 'S256', 'resource': f'https://{HOST}/mcp', **change})

    def asked(self, form):
        status, got = self.post(passkey_consent.ASK, form)
        self.assertEqual(status, 200, got)
        return got['publicKey']

    def test_an_ai_is_let_in_with_the_passkey_once(self):
        metadata = lambda: json.loads(self.http('GET', '/.well-known/oauth-authorization-server', headers={})[2])
        self.assertEqual(metadata()['authorization_endpoint'], DASHBOARD + '/oauth/authorize')  # no passkey: the dashboard asks, as before
        self.assertEqual(self.http('GET', '/oauth/authorize?' + self.query(), headers={})[0], 404)
        self.assertEqual(self.post(passkey_consent.ASK, self.form())[0], 403)
        key = self.add()
        self.assertEqual((metadata()['authorization_endpoint'], metadata()['issuer']), (f'https://{HOST}/oauth/authorize', f'https://{HOST}'))
        status, headers, data = self.http('GET', '/oauth/authorize?' + self.query(), headers={})
        page = data.decode()
        self.assertEqual(status, 200)
        self.assertIn('Claude wants to connect to your Machine', page)
        self.assertEqual(re.findall(r'<script[^>]*>', page), ['<script src="/passkey/consent.js">'])
        self.assertNotIn('name="csrf"', page)
        options = self.asked(self.form(level='draft', messages='on'))
        self.assertEqual((options['rpId'], options['userVerification'], options['allowCredentials']),
                         (HOST, 'required', [{'type': 'public-key', 'id': passkey.b64u(b'c' * 32)}]))
        answer = signed(options, key, b'c' * 32)
        status, got = self.post(passkey_consent.APPROVE, {**self.form(level='draft', messages='on'), **answer})
        self.assertEqual(status, 200, got)
        back = urllib.parse.urlsplit(got['to'])
        said = urllib.parse.parse_qs(back.query)
        self.assertEqual((back.netloc + back.path, said['state'], said['iss']), ('claude.ai/api/mcp/auth_callback', ['st'], [f'https://{HOST}']))
        status, _, data = self.http('POST', '/oauth/token', urllib.parse.urlencode({
            'grant_type': 'authorization_code', 'code': said['code'][0], 'redirect_uri': CLAUDE, 'client_id': self.client, 'code_verifier': self.verifier}).encode(), {})
        self.assertEqual(status, 200, data)
        with self.store.connect() as db:
            row = db.execute('SELECT level,area,messages FROM ai_connections').fetchall()
        self.assertEqual([tuple(r) for r in row], [('draft', 'both', 1)])
        # The same answer again: nothing
        self.assertEqual(self.post(passkey_consent.APPROVE, {**self.form(level='draft', messages='on'), **answer})[0], 403)
        self.assertEqual(self.keys.reset(), 1)  # no passkey any more: the dashboard asks again
        self.assertEqual(metadata()['authorization_endpoint'], DASHBOARD + '/oauth/authorize')

    def test_an_approval_is_for_one_request_and_one_choice(self):
        key = self.add()
        for name, change in (('more access', {'level': 'draft'}), ('messages too', {'messages': 'on'}), ('longer', {'expiry': '1y'}),
                             ('another area', {'area': 'work'}), ('another state', {'state': 'other'}),
                             ('another PKCE challenge', {'code_challenge': 'x' * 43}), ('the dashboard as the address', {'resource': DASHBOARD + '/mcp'})):
            options = self.asked(self.form())
            self.assertEqual(self.post(passkey_consent.APPROVE, {**self.form(**change), **signed(options, key, b'c' * 32)})[0], 403, name)
            # and the request is gone with that try
            self.assertEqual(self.post(passkey_consent.APPROVE, {**self.form(), **signed(options, key, b'c' * 32)})[0], 403, name)
            self.keys.asked.clear()
        _, _, data = self.http('POST', '/oauth/register', json.dumps({'redirect_uris': ['https://other.example/cb'], 'client_name': 'Other'}).encode(), {})
        other = {'client_id': json.loads(data)['client_id'], 'redirect_uri': 'https://other.example/cb'}
        options = self.asked(self.form())
        self.assertEqual(self.post(passkey_consent.APPROVE, {**self.form(**other), **signed(options, key, b'c' * 32)})[0], 403)
        with self.store.connect() as db:
            self.assertEqual(db.execute('SELECT COUNT(*) FROM ai_connections').fetchone()[0], 0)
            self.assertEqual(db.execute('SELECT COUNT(*) FROM ai_codes').fetchone()[0], 0)

    def test_only_a_kept_passkey_that_signed_here_and_now(self):
        key = self.add()
        stranger = ec.generate_private_key(ec.SECP256R1())
        for name, change in (('signed by another key', {'by': stranger}), ('another site', {'origin': 'https://evil.example'}),
                             ('another address', {'host': 'bob.mcp.themachine.computer'}), ('not verified', {'flags': 0x01}),
                             ('not present', {'flags': 0x04}), ('a new passkey, not a sign-in', {'kind': 'webauthn.create'})):
            options = self.asked(self.form())
            self.assertEqual(self.post(passkey_consent.APPROVE, {**self.form(), **signed(options, key, b'c' * 32, **change)})[0], 403, name)
            self.keys.asked.clear()
        options = self.asked(self.form())
        self.assertEqual(self.post(passkey_consent.APPROVE, {**self.form(), **signed(options, key, b'u' * 32)})[0], 403)  # an id not kept here
        first, second = self.asked(self.form()), self.asked(self.form())
        self.assertEqual(self.post(passkey_consent.APPROVE, {**self.form(), **signed(first, key, b'c' * 32, count=500)})[0], 200)
        self.assertEqual(self.keys.keys(HOST)[0]['count'], 500)
        self.assertEqual(self.post(passkey_consent.APPROVE, {**self.form(), **signed(second, key, b'c' * 32, count=500)})[0], 403)  # a copy: its count stood still
        self.keys.asked.clear()
        options = self.asked(self.form())
        with mock.patch.object(passkey.time, 'monotonic', return_value=time.monotonic() + passkey.APPROVAL_SECONDS + 1):
            self.assertEqual(self.post(passkey_consent.APPROVE, {**self.form(), **signed(options, key, b'c' * 32, count=501)})[0], 403)  # too late
        options = self.asked(self.form())
        for headers in ({}, {'Origin': 'https://evil.example'}, {**ORIGIN, 'Sec-Fetch-Site': 'cross-site'}):
            self.assertEqual(self.post(passkey_consent.APPROVE, {**self.form(), **signed(options, key, b'c' * 32, count=501)}, headers)[0], 403)
        self.assertEqual(self.post(passkey_consent.APPROVE, {**self.form(), **signed(options, key, b'c' * 32, count=501)})[0], 200)  # a refused page left it open
        rsa_key = self.add(rsa.generate_private_key(public_exponent=65537, key_size=2048), b'r' * 20, -257)
        self.keys.asked.clear()
        options = self.asked(self.form())
        self.assertEqual(len(options['allowCredentials']), 2)
        self.assertEqual(self.post(passkey_consent.APPROVE, {**self.form(), **signed(options, rsa_key, b'r' * 20)})[0], 200)

    def test_a_flood_of_requests_never_breaks_off_an_approval(self):
        key = self.add()
        self.keys.asked.clear()
        first = self.asked(self.form())
        for _ in range(passkey.PER_MINUTE - 1):
            self.asked(self.form())
        self.assertEqual(self.post(passkey_consent.ASK, self.form())[0], 429)
        for _ in range(passkey.APPROVALS - passkey.PER_MINUTE):  # the other four minutes the first one lasts
            self.keys.asked.clear()
            self.asked(self.form())
        self.assertEqual(len(self.keys.approvals), passkey.APPROVALS)
        self.keys.asked[:] = [time.monotonic()] * passkey.PER_MINUTE
        self.assertEqual(self.post(passkey_consent.APPROVE, {**self.form(), **signed(first, key, b'c' * 32)})[0], 200)
        for _ in range(3):
            self.keys.asked.clear()
            self.asked(self.form())
        self.assertEqual(len(self.keys.approvals), passkey.APPROVALS)  # and never more
        self.assertEqual(self.http('GET', '/oauth/authorize?' + self.query(), headers={})[0], 200)

    def test_the_answer_names_this_address_also_without_a_resource(self):
        key = self.add()
        form = self.form(resource='')
        status, got = self.post(passkey_consent.APPROVE, {**form, **signed(self.asked(form), key, b'c' * 32)})
        self.assertEqual(status, 200, got)
        self.assertEqual(urllib.parse.parse_qs(urllib.parse.urlsplit(got['to']).query)['iss'], [f'https://{HOST}'])  # RFC 9207

    def exchange(self, to):
        code = urllib.parse.parse_qs(urllib.parse.urlsplit(to).query)['code'][0]
        return self.http('POST', '/oauth/token', urllib.parse.urlencode({'grant_type': 'authorization_code', 'code': code, 'redirect_uri': CLAUDE,
                                                                         'client_id': self.client, 'code_verifier': self.verifier}).encode(), {})[0]

    def test_the_area_it_shows_is_the_one_it_keeps(self):
        key = self.add()
        page = lambda: self.http('GET', '/oauth/authorize?' + self.query(), headers={})[2].decode()

        def area():
            with self.store.connect() as db:
                return db.execute('SELECT area FROM ai_connections').fetchone()[0]
        self.assertEqual(re.findall(r'type="radio" name="area" value="(\w+)"', page()), ['both', 'work', 'personal'])
        work = [x for x in self.app.config['accounts'] if a.graph.account_side(x) == 'work']
        self.app.config['accounts'] = work
        self.assertIn('<legend>What it can see</legend><input type="hidden" name="area" value="both"><p class="only">Work and Personal</p>', page())
        for picked in ('both', 'work'):  # work: picked while there were Personal accounts too
            options = self.asked(self.form(area=picked))
            self.assertEqual(self.post(passkey_consent.APPROVE, {**self.form(area=picked), **signed(options, key, b'c' * 32)})[0], 200)
            self.assertEqual(area(), picked)

    def test_a_code_gives_what_was_approved_with_it_or_nothing(self):
        key = self.add()

        def approved(**change):
            options = self.asked(self.form(**change))
            return self.post(passkey_consent.APPROVE, {**self.form(**change), **signed(options, key, b'c' * 32)})[1]['to']
        first, second = approved(), approved(level='draft', messages='on')
        self.assertEqual((self.exchange(first), self.exchange(second)), (400, 200))
        third = approved()
        with self.store.connect() as db:
            ident = db.execute('SELECT id FROM ai_connections').fetchone()[0]
            ai_access.change(db, ident, level='draft')  # in Settings, before the AI came for it
        self.assertEqual(self.exchange(third), 400)
        with self.store.connect() as db:
            self.assertEqual(db.execute("SELECT COUNT(*) FROM ai_tokens WHERE kind='refresh'").fetchone()[0], 1)  # a sign-in it has stays

    def test_cancel_and_mistakes_need_no_passkey(self):
        self.add()
        status, got = self.post(passkey_consent.ASK, self.form(choice='cancel'))
        self.assertEqual(status, 200)
        self.assertEqual(urllib.parse.parse_qs(urllib.parse.urlsplit(got['to']).query)['error'], ['access_denied'])
        status, headers, _ = self.http('GET', '/oauth/authorize?' + self.query(response_type='token'), headers={})
        self.assertEqual(status, 303)
        self.assertIn('error=unsupported_response_type', headers['Location'])
        # one nobody checked, and anyone may register: said here, so the Machine's address sends nobody on by itself
        _, _, data = self.http('POST', '/oauth/register', json.dumps({'redirect_uris': ['https://other.example/cb'], 'client_name': 'Other'}).encode(), {})
        status, headers, data = self.http('GET', '/oauth/authorize?' + self.query(client_id=json.loads(data)['client_id'], redirect_uri='https://other.example/cb',
                                                                                  response_type='token'), headers={})
        self.assertEqual((status, headers.get('Location')), (400, None))
        self.assertIn('response_type must be code', data.decode())
        status, headers, data = self.http('GET', '/oauth/authorize?' + self.query(client_id='nobody'), headers={})
        self.assertEqual(status, 400)
        self.assertIn('not registered here', data.decode())
        self.assertNotIn('script', headers['Content-Security-Policy'])
        self.assertEqual(self.post(passkey_consent.ASK, self.form(redirect_uri='https://evil.example/cb'))[0], 403)
        self.assertEqual(self.post(passkey_consent.ASK, self.form(level='everything'))[0], 403)
        self.assertEqual(self.post(passkey_consent.ASK, self.form(state=['a']))[0], 403)
        self.assertEqual(self.http('POST', passkey_consent.ASK, b'[]')[0], 403)
        with self.store.connect() as db:
            self.assertEqual(db.execute('SELECT COUNT(*) FROM ai_codes').fetchone()[0], 0)

    def test_the_page_cannot_be_embedded_and_lives_at_the_address_only(self):
        self.add()
        status, headers, data = self.http('GET', '/oauth/authorize?' + self.query(), headers={})
        policy = headers['Content-Security-Policy']
        self.assertEqual((headers['X-Frame-Options'], headers['Cache-Control']), ('DENY', 'no-store'))
        for part in ("default-src 'none'", "script-src 'self'", "frame-ancestors 'none'", "form-action 'none'", "base-uri 'none'"):
            self.assertIn(part, policy)
        self.assertNotIn('unsafe', policy)
        page = data.decode()
        style = re.search(r'<style>(.*?)</style>', page, re.S)[1]
        self.assertIn("'sha256-" + base64.b64encode(hashlib.sha256(style.encode()).digest()).decode() + "'", policy)
        self.assertNotIn('style="', page)  # the policy would drop it
        status, headers, script = self.http('GET', passkey_consent.SCRIPT, headers={})
        self.assertEqual((status, headers['Content-Type']), (200, 'text/javascript; charset=utf-8'))
        self.assertNotRegex(script.decode(), r'(^|\s)//|/\*')  # served without our comments
        for method, path in (('GET', '/oauth/authorize'), ('GET', passkey_consent.SCRIPT), ('POST', passkey_consent.ASK), ('POST', passkey_consent.APPROVE)):
            self.assertTrue(ai_reach.allowed(method, path), path)
        self.assertFalse(ai_reach.allowed('POST', '/oauth/authorize') or ai_reach.allowed('GET', passkey_consent.ASK))
        for path in (passkey_consent.SCRIPT, passkey_consent.ASK, passkey_consent.APPROVE, '/oauth/authorize'):  # the dashboard's address: its own page only
            self.assertNotIn(path, (*ai_access.PUBLIC_GET, *ai_access.PUBLIC_POST))
        # The address hands the page its query, and nothing else one
        seen = []

        class Stream:
            def __init__(self, data):
                self.data, self.out = data, b''

            def recv(self, size=65536):
                data, self.data = self.data[:size], self.data[size:]
                return data

            def sendall(self, data):
                self.out += data
        stream = Stream(b'GET /oauth/authorize?a=1 HTTP/1.1\r\nConnection: keep-alive\r\n\r\nGET /mcp?b=2 HTTP/1.1\r\nConnection: close\r\n\r\n')
        ai_reach.serve_http(stream, lambda method, path, headers, body: seen.append(path) or (200, {}, b''))
        self.assertEqual(seen, ['/oauth/authorize?a=1', '/mcp'])
        # A hosted Machine has no passkeys: its address keeps the dashboard's page
        self.app.config['manage_url'] = 'https://app.themachine.computer'
        self.app.config['dashboard_host'] = 'ann.themachine.computer'
        self.assertEqual(json.loads(self.http('GET', '/.well-known/oauth-authorization-server', headers={})[2])['authorization_endpoint'],
                         'https://ann.themachine.computer/oauth/authorize')


if __name__ == '__main__':
    unittest.main()
