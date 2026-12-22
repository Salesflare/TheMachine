"""A made-up OpenAI on this computer: sign-in, tokens, its published keys, sign-out, models and answers. Nothing leaves."""
import base64
import hashlib
import http.server
import json
import threading
import time
import urllib.parse
import urllib.request

from cryptography.hazmat.primitives import hashes
from cryptography.hazmat.primitives.asymmetric import padding, rsa

ISSUER, API = 'https://auth.openai.com', 'https://api.openai.com'
KEY = rsa.generate_private_key(public_exponent=65537, key_size=2048)
PLAN = 'openid profile email offline_access resource.invoke chatgpt.tokens.use.direct'


def b64(data):
    return base64.urlsafe_b64encode(data if isinstance(data, bytes) else json.dumps(data).encode()).decode().rstrip('=')


def jwt(claims, key=KEY, alg='RS256', kid='k1'):
    body = b64({'alg': alg, 'kid': kid}) + '.' + b64(claims)
    return body + '.' + b64(key.sign(body.encode(), padding.PKCS1v15(), hashes.SHA256()))


class FakeOpenAI:
    """`fail` maps a path to (status, body) or a callable; `claims` changes the next ID token; `calls` is what came in."""

    def __init__(self, now=time.time):
        self.now, self.calls, self.fail, self.claims, self.scope = now, [], {}, {}, PLAN
        self.key, self.subject, self.live, self.good, self.codes, self.made = KEY, 'user-1', set(), set(), {}, 0
        self.stream = [('response.output_text.delta', {'delta': 'Rea'}), ('response.output_text.delta', {'delta': 'dy'}),
                       ('response.completed', {'response': {'output': [], 'usage': {'input_tokens': 9, 'output_tokens': 2}}})]
        self.models = [{'slug': 'gpt-fake', 'display_name': 'Fake', 'visibility': 'list'}]
        self.lock, fake = threading.Lock(), self

        class Handler(http.server.BaseHTTPRequestHandler):
            def log_message(self, *args):
                pass

            def date_time_string(self, timestamp=None):
                return super().date_time_string(fake.now())

            def do_GET(self):
                self.do_POST()

            def do_POST(self):
                raw = self.rfile.read(int(self.headers.get('Content-Length') or 0))
                status, body, kind = fake.answer(self.path, raw, self.headers)
                body = body if isinstance(body, bytes) else json.dumps(body).encode()
                self.send_response(status)
                self.send_header('Content-Type', kind)
                self.send_header('Content-Length', str(len(body)))
                self.end_headers()
                self.wfile.write(body)

        self.server = http.server.ThreadingHTTPServer(('127.0.0.1', 0), Handler)
        self.home = f'http://127.0.0.1:{self.server.server_address[1]}'
        threading.Thread(target=self.server.serve_forever, daemon=True).start()

    def close(self):
        self.server.shutdown()
        self.server.server_close()

    def open(self, request, timeout=30):
        """The opener the code under test gets: the same request, to here. An address that isn't OpenAI's fails."""
        host = next(h for h in (ISSUER, API) if request.full_url.startswith(h + '/'))
        moved = urllib.request.Request(self.home + request.full_url[len(host):], data=request.data, method=request.get_method(),
                                       headers=dict(request.header_items()))
        return urllib.request.build_opener(urllib.request.ProxyHandler({})).open(moved, timeout=timeout)

    def answer(self, path, raw, headers):
        form = dict(urllib.parse.parse_qsl(raw.decode())) if 'form' in str(headers.get('Content-Type')) else raw
        with self.lock:
            self.calls.append((path, form, dict(headers)))
        wrong = self.fail.get(path)
        if callable(wrong):
            wrong = wrong(form)
        if wrong:
            return *wrong, 'application/json'
        if path == '/api/accounts/oauth/token':
            return *self.token(form), 'application/json'
        if path == '/.well-known/openid-configuration':
            return 200, {'jwks_uri': ISSUER + '/jwks', 'revocation_endpoint': ISSUER + '/revoke'}, 'application/json'
        if path == '/jwks':
            n = KEY.public_key().public_numbers()
            size = lambda v: b64(v.to_bytes((v.bit_length() + 7) // 8, 'big'))  # noqa: E731
            return 200, {'keys': [{'kid': 'k1', 'kty': 'RSA', 'use': 'sig', 'n': size(n.n), 'e': size(n.e)}]}, 'application/json'
        if path == '/revoke':
            self.live.discard(form['token'])
            return 200, b'', 'application/json'
        if path in ('/v1/models', '/v1/responses'):
            if headers.get('Authorization', '').removeprefix('Bearer ') not in self.good:
                return 401, {'detail': 'no'}, 'application/json'
            if path == '/v1/models':
                return 200, {'models': self.models}, 'application/json'
            return 200, ''.join(f'data: {json.dumps({"type": kind, **more})}\n\n' for kind, more in self.stream).encode(), 'text/event-stream'
        return 404, {}, 'application/json'

    def token(self, form):
        with self.lock:
            if form['grant_type'] == 'refresh_token':
                if form['refresh_token'] not in self.live:
                    return 400, {'error': {'code': 'refresh_token_reused'}}
                self.live.discard(form['refresh_token'])
                extra = {}
            else:
                asked = self.codes.pop(form['code'], None)
                challenge = base64.urlsafe_b64encode(hashlib.sha256(form['code_verifier'].encode()).digest()).decode().rstrip('=')
                if not asked or asked['code_challenge'] != challenge or asked['redirect_uri'] != form['redirect_uri']:
                    return 400, {'error': 'invalid_grant'}
                at = self.now()
                extra = {'id_token': jwt({'iss': ISSUER, 'aud': form['client_id'], 'sub': self.subject, 'nonce': asked['nonce'], 'iat': at,
                                          'exp': at + 3600, 'email': 'robin@larkspur.example', **self.claims}, self.key)}
            self.made += 1
            renew = f'refresh-secret-{self.made}'
            self.live.add(renew)
            access = f'access-secret-{self.made}.' + b64({'exp': self.now() + 3600}) + '.x'
            self.good.add(access)
            return 200, {'access_token': access, 'refresh_token': renew, 'expires_in': 3600, 'token_type': 'Bearer', 'scope': self.scope, **extra}

    def browser(self, url, client_id='oaiapp_1', **change):
        """The owner says yes on OpenAI's page: the browser comes back to the listener. Returns what the tab ends on."""
        asked = dict(urllib.parse.parse_qsl(urllib.parse.urlsplit(url).query))
        code = f'code-secret-{len(self.calls)}'
        self.codes[code] = asked
        back = {'code': code, 'state': asked['state'], **({'client_id': client_id} if client_id else {}), **change}
        back = {k: v for k, v in back.items() if v is not None}
        return visit(asked['redirect_uri'] + '?' + urllib.parse.urlencode(back))


def visit(url, headers=None):
    try:
        with urllib.request.build_opener(urllib.request.ProxyHandler({})).open(urllib.request.Request(url, headers=headers or {}), timeout=10) as page:
            return page.status, page.read().decode(), page.geturl()
    except urllib.error.HTTPError as error:
        with error:
            return error.code, error.read().decode(), url
