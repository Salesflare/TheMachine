"""machine/web/passkey.py: a passkey for the address for AIs is added only with the computer's own secret, and only one
the browser really made for this address."""
import base64
import hashlib
import json
import os
import re
import tempfile
import unittest
from pathlib import Path
from unittest import mock

from machine.ai import reach as ai_reach
from machine.config import STAYS_HERE
from machine.web import passkey

try:
    from cryptography.hazmat.primitives import serialization
    from cryptography.hazmat.primitives.asymmetric import ec, rsa
except ImportError:
    if os.environ.get('CI'):  # CI installs it (ci.yml): there these tests run, never skip
        raise
    ec = None

HOST = 'ann.mcp.themachine.computer'
ORIGIN = {'Origin': 'https://' + HOST, 'Sec-Fetch-Site': 'same-origin'}


def cose(key):
    """A public key the way an authenticator writes it into its data (RFC 9052/8230)."""
    numbers = key.public_key().public_numbers()
    if isinstance(key, rsa.RSAPrivateKey):
        return b'\xa4\x01\x03\x03\x39\x01\x00\x20\x59\x01\x00' + numbers.n.to_bytes(256, 'big') + b'\x21\x43\x01\x00\x01'
    return b'\xa5\x01\x02\x03\x26\x20\x01\x21\x58\x20' + numbers.x.to_bytes(32, 'big') + b'\x22\x58\x20' + numbers.y.to_bytes(32, 'big')


def made(challenge, host=HOST, origin=None, kind='webauthn.create', flags=0x45, key=None, alg=-7, said=None, ident=b'c' * 32, inside=None):
    """What a browser sends back for a passkey it made: the key inside the authenticator's data, as COSE has it."""
    key = key or ec.generate_private_key(ec.SECP256R1())
    data = (hashlib.sha256(host.encode()).digest() + bytes([flags]) + (7).to_bytes(4, 'big') + b'\0' * 16 + len(ident).to_bytes(2, 'big') + ident
            + (inside(key) if inside else cose(key)))
    client = {'type': kind, 'challenge': challenge, 'origin': origin or 'https://' + HOST, 'crossOrigin': False}
    spki = (said or key).public_key().public_bytes(serialization.Encoding.DER, serialization.PublicFormat.SubjectPublicKeyInfo)
    return {'id': passkey.b64u(ident), 'clientDataJSON': passkey.b64u(json.dumps(client).encode()), 'authenticatorData': passkey.b64u(data),
            'publicKey': passkey.b64u(spki), 'alg': alg}


@unittest.skipIf(ec is None, 'needs the cryptography package')
class Passkey(unittest.TestCase):
    def setUp(self):
        self.temp = tempfile.TemporaryDirectory()
        self.addCleanup(self.temp.cleanup)
        self.config = {'database': str(Path(self.temp.name) / 'events.sqlite')}
        self.keys = passkey.Passkeys(self.config)
        self.told = []

    def ask(self, method, path, body=None, headers=ORIGIN, host=HOST):
        status, out, data = passkey.http(self.keys, method, path, headers, json.dumps(body).encode() if body is not None else b'', host,
                                         lambda: self.told.append(1))
        return status, out, data

    def options(self, secret):
        status, _, data = self.ask('POST', passkey.OPTIONS, {'secret': secret})
        return json.loads(data) if status == 200 else status

    def test_one_is_added_with_the_secret_once(self):
        secret = self.keys.start(HOST)
        asked = self.options(secret)
        self.assertEqual((asked['rp']['id'], asked['attestation'], asked['authenticatorSelection']['userVerification']), (HOST, 'none', 'required'))
        self.assertEqual([p['alg'] for p in asked['pubKeyCredParams']], [-7, -257])
        launch = self.keys.path.with_name(passkey.LAUNCH_NAME)  # the page the command opened, with the secret in it
        launch.write_text(passkey.file_page(HOST, secret))
        self.assertIn(launch.name, STAYS_HERE)  # in no export or backup while it is there
        self.assertEqual(self.ask('POST', passkey.FINISH, {'secret': secret, **made(asked['challenge'])})[0], 200)
        self.assertFalse(launch.exists())
        self.assertEqual(self.told, [1])
        kept = self.keys.keys(HOST)
        self.assertEqual([(k['alg'], k['host'], k['count']) for k in kept], [(-7, HOST, 7)])
        self.assertEqual(self.keys.path.stat().st_mode & 0o777, 0o600)
        self.assertIn(self.keys.path.name, STAYS_HERE)  # in no export
        self.assertNotIn(secret, self.keys.path.read_text())
        # Used: neither a new request nor another answer
        self.assertEqual(self.options(secret), 403)
        self.assertEqual(self.ask('POST', passkey.FINISH, {'secret': secret, **made(asked['challenge'])})[0], 403)
        # The next one leaves the first out of what the browser may make again, and RS256 is taken too
        secret = self.keys.start(HOST)
        asked = self.options(secret)
        self.assertEqual([c['id'] for c in asked['excludeCredentials']], [kept[0]['id']])
        key = rsa.generate_private_key(public_exponent=65537, key_size=2048)
        self.assertEqual(self.ask('POST', passkey.FINISH, {'secret': secret, **made(asked['challenge'], key=key, alg=-257, ident=b'r' * 20)})[0], 200)
        self.assertEqual([k['alg'] for k in self.keys.keys(HOST)], [-7, -257])
        self.assertEqual(self.keys.keys('other.mcp.themachine.computer'), [])  # another username: none of these count
        self.assertEqual(self.keys.reset(), 2)
        self.assertEqual(self.keys.keys(HOST), [])

    def test_only_what_the_browser_made_for_this_request_here(self):
        other = ec.generate_private_key(ec.SECP256R1())
        for name, change in (('another site', {'origin': 'https://evil.example'}), ('a sign-in, not a new one', {'kind': 'webauthn.get'}),
                             ('another address', {'host': 'bob.mcp.themachine.computer'}), ('not verified', {'flags': 0x41}),
                             ('not present', {'flags': 0x44}), ('no key in it', {'flags': 0x05}), ('a key that is not the one inside', {'said': other}),
                             ('an algorithm that is not the key', {'alg': -257}), ('a short id', {'ident': b'x' * 8}),
                             ('the key only in what follows the COSE key', {'inside': lambda key: cose(other) + cose(key)}),
                             ('another curve named', {'inside': lambda key: cose(key).replace(b'\x20\x01\x21', b'\x20\x02\x21', 1)}),
                             ('a COSE key cut short', {'inside': lambda key: cose(key)[:40]}),
                             ('maps in maps', {'inside': lambda key: b'\xa1' * 4000}), ('no COSE key', {'inside': lambda key: b''})):
            secret = self.keys.start(HOST)
            asked = self.options(secret)
            self.assertEqual(self.ask('POST', passkey.FINISH, {'secret': secret, **made(asked['challenge'], **change)})[0], 403, name)
            self.keys.asked.clear()  # more cases than a minute's requests
        secret = self.keys.start(HOST)
        first = self.options(secret)['challenge']
        second = self.options(secret)['challenge']
        self.assertEqual(self.ask('POST', passkey.FINISH, {'secret': secret, **made(first)})[0], 403)  # an earlier request's
        sent = made(second)
        self.assertEqual(self.ask('POST', passkey.FINISH, {'secret': secret, **sent, 'id': passkey.b64u(b'z' * 32)})[0], 403)
        self.assertEqual(self.ask('POST', passkey.FINISH, {'secret': secret, **sent})[0], 200)  # a refused answer leaves the request open
        self.assertEqual(len(self.keys.keys(HOST)), 1)
        self.assertEqual(self.told, [1])

    def test_no_secret_no_way_in(self):
        self.assertEqual(self.options('made-up'), 403)  # none open
        secret = self.keys.start(HOST)
        self.assertEqual(self.options('made-up'), 403)
        self.assertEqual(self.options(None), 403)
        self.assertEqual(self.ask('POST', passkey.FINISH, {'secret': secret, **made('x')})[0], 403)  # before any request
        for headers in ({}, {'Origin': 'https://evil.example'}, {**ORIGIN, 'Sec-Fetch-Site': 'cross-site'}, {'Origin': 'http://' + HOST}):
            self.assertEqual(self.ask('POST', passkey.OPTIONS, {'secret': secret}, headers=headers)[0], 403, headers)
        self.assertEqual(self.ask('POST', passkey.OPTIONS, {'secret': secret}, host='bob.mcp.themachine.computer',
                                  headers={'Origin': 'https://bob.mcp.themachine.computer'})[0], 403)  # and that ends it
        self.assertEqual(self.options(secret), 403)
        # A new secret ends the one before; ten minutes end it too
        first, second = self.keys.start(HOST), self.keys.start(HOST)
        self.assertEqual(self.options(first), 403)
        self.assertIsInstance(self.options(second), dict)
        with mock.patch.object(passkey.time, 'monotonic', return_value=passkey.time.monotonic() + passkey.SECRET_SECONDS + 1):
            self.assertEqual(self.options(second), 403)
        # Five answers at most
        secret = self.keys.start(HOST)
        asked = self.options(secret)
        for _ in range(passkey.TRIES):
            self.assertEqual(self.ask('POST', passkey.FINISH, {'secret': secret, **made(asked['challenge'], flags=0x41)})[0], 403)
        self.assertEqual(self.ask('POST', passkey.FINISH, {'secret': secret, **made(asked['challenge'])})[0], 403)
        self.assertEqual(self.keys.keys(HOST), [])
        self.assertEqual(self.told, [])

    def test_too_many_requests_wait(self):
        for _ in range(passkey.PER_MINUTE):
            self.assertEqual(self.options('made-up'), 403)
        self.assertEqual(self.options('made-up'), 429)
        self.assertEqual(self.ask('GET', passkey.PAGE)[0], 200)  # the page itself is nobody's secret

    def test_the_page_is_static_and_cannot_be_embedded(self):
        status, headers, data = self.ask('GET', passkey.PAGE, headers={})
        page = data.decode()
        policy = headers['Content-Security-Policy']
        self.assertEqual((status, headers['X-Frame-Options'], headers['Cache-Control']), (200, 'DENY', 'no-store'))
        for part in ("default-src 'none'", "script-src 'self'", "frame-ancestors 'none'", "form-action 'none'", "base-uri 'none'"):
            self.assertIn(part, policy)
        style = re.search(r'<style>(.*?)</style>', page, re.S)[1]
        self.assertIn("'sha256-" + base64.b64encode(hashlib.sha256(style.encode()).digest()).decode() + "'", policy)
        self.assertEqual(re.findall(r'<script[^>]*>', page), ['<script src="/passkey.js">'])  # one script, none in the page
        self.assertNotIn('unsafe', policy)
        status, headers, script = self.ask('GET', passkey.SCRIPT, headers={})
        self.assertEqual((status, headers['Content-Type']), (200, 'text/javascript; charset=utf-8'))
        self.assertNotRegex(script.decode(), r'(^|\s)//|/\*')  # served without our comments
        self.assertEqual(self.ask('GET', '/passkey/options', headers={})[0], 404)
        self.assertEqual(self.ask('POST', passkey.PAGE, {})[0], 404)

    def test_the_command_asks_with_the_services_token_only(self):
        import types
        reach = {'hosted': False, 'paired': True, 'tls': 'ready'}
        app = types.SimpleNamespace(config=self.config, ai_reach=lambda: reach, ai_mcp_host=lambda: HOST)

        class Asked(passkey.PasskeyPages):
            passkey_app, token, sent = app, True, None

            def internal(self):
                return self.token

            def output(self, status, body):
                self.sent = (status, body)

        def ask(path, **more):
            asked = Asked()
            for name, value in more.items():
                setattr(asked, name, value)
            return asked.passkey_post(path), asked.sent
        self.assertEqual(ask('/local/link'), (False, None))  # not its route
        self.assertEqual(ask(passkey.START, token=False), (True, (403, {'error': 'Unauthorized'})))
        self.assertEqual(ask(passkey.RESET, token=False), (True, (403, {'error': 'Unauthorized'})))
        _, (status, made) = ask(passkey.START)
        self.assertEqual((status, made['host']), (200, HOST))
        self.assertIsInstance(passkey.http(passkey.of(app), 'POST', passkey.OPTIONS, ORIGIN, json.dumps({'secret': made['secret']}).encode(), HOST)[0], int)
        self.assertEqual(passkey.http(passkey.of(app), 'POST', passkey.OPTIONS, ORIGIN, json.dumps({'secret': made['secret']}).encode(), HOST)[0], 200)
        for change, why in (({'tls': 'getting'}, 'address'), ({'paired': False}, 'unpaired'), ({'hosted': True}, 'hosted')):
            reach.update(change)
            self.assertEqual(ask(passkey.START)[1], (409, {'error': why}))
        self.assertEqual(ask(passkey.RESET)[1], (200, {'removed': 0}))
        import cli
        handlers = [type(h).__name__ for h in cli.DIRECT.handlers]  # the token goes to this computer, through no proxy, after no redirect
        self.assertNotIn('ProxyHandler', handlers)
        self.assertIn('_Straight', handlers)
        with mock.patch.dict(os.environ, {'http_proxy': 'http://proxy.example:3128', 'no_proxy': ''}):
            self.assertNotIn('ProxyHandler', [type(h).__name__ for h in cli.DIRECT.handlers])
        source = Path(cli.__file__).read_text()
        self.assertEqual(source.split('def cmd_passkey')[1].split('\ndef ')[0].count('urlopen'), 0)
        self.assertIn('passkey.of(self).reset()', (Path(cli.__file__).parent / 'machine/app/ai_access.py').read_text().split('def ai_unpair')[1].split('\n    def ')[0])
        self.assertEqual(passkey.http(passkey.of(app), 'POST', passkey.OPTIONS, ORIGIN, json.dumps({'secret': made['secret']}).encode(), HOST)[0], 403)

    def test_the_owner_is_told_on_phones_computers_and_telegram(self):
        import types
        from machine.app import passkey_notice
        pushed, sent = [], []
        app = types.SimpleNamespace(config={'telegram_owner': '1'}, store=None, notify_on=lambda kind, channel: (kind, channel) == ('result', 'telegram'))
        push = lambda store, config, subscriptions, payload, label, **more: pushed.append((payload, label, more)) or [1]
        with mock.patch.object(passkey_notice, 'push_reach', return_value=(['s'], 0)), mock.patch.object(passkey_notice, 'telegram_on', return_value=True), \
             mock.patch.object(passkey_notice, 'dashboard_link', return_value='https://machine.example/'):
            self.assertEqual(passkey_notice.tell(app, push, lambda config, message: sent.append(message)), ['push', 'telegram'])
        payload, label, more = pushed[0]
        self.assertEqual((payload['title'], payload['tag'], label, more), ('Passkey added', 'ai-passkey', 'ai-passkey', {'kind': 'result', 'wake': 'result'}))
        self.assertIn('assistant passkey reset', payload['body'])
        self.assertIn('assistant passkey reset', sent[0]['text'])
        # Nothing to reach, Telegram off, or a push that fails: no error, and the dashboard's line is what is left
        with mock.patch.object(passkey_notice, 'push_reach', return_value=([], 0)), mock.patch.object(passkey_notice, 'telegram_on', return_value=False):
            self.assertEqual(passkey_notice.tell(app, push, None), [])
        with mock.patch.object(passkey_notice, 'push_reach', side_effect=OSError), mock.patch.object(passkey_notice, 'telegram_on', side_effect=OSError):
            self.assertEqual(passkey_notice.tell(app, push, None), [])
        dashboard = (Path(passkey.__file__).parents[2] / 'dashboard/settings-ai.js').read_text()
        self.assertIn("r.passkey?`<small>${esc(t('Passkey added {}',aiDay(r.passkey)))}</small>`", dashboard)

    def test_only_at_the_address_for_ais_and_gone_on_unpair(self):
        self.assertTrue(ai_reach.allowed('GET', passkey.PAGE) and ai_reach.allowed('POST', passkey.FINISH))
        self.assertFalse(ai_reach.allowed('POST', passkey.START) or ai_reach.allowed('POST', passkey.RESET) or ai_reach.allowed('GET', passkey.OPTIONS))
        from machine import ai_access
        for path in (*passkey.PUBLIC_GET, *passkey.PUBLIC_POST):  # the dashboard's own address serves none of it
            self.assertNotIn(path, (*ai_access.PUBLIC_GET, *ai_access.PUBLIC_POST))
        secret = self.keys.start(HOST)
        asked = self.options(secret)
        self.ask('POST', passkey.FINISH, {'secret': secret, **made(asked['challenge'])})
        self.assertTrue(self.keys.path.exists())
        ai_reach.drop(self.config)
        self.assertFalse(self.keys.path.exists())
        page = passkey.file_page(HOST, 'se</script>cret')
        self.assertIn(f'https://{HOST}/passkey#se', page)
        self.assertNotIn('</script>cret', page)


if __name__ == '__main__':
    unittest.main()
