"""The Machine's own official "Sign in with ChatGPT", for the owner's plan (docs/credential-broker.md, "Our own sign-in").

Offered everywhere, never forced: nothing changes until the owner presses it and says yes on OpenAI's own page. Off with
`"chatgpt_own_sign_in": false` in config.json; `"chatgpt_own_hosted": false` does it for hosted Machines alone, which the
control plane can say to one or to all of them, should OpenAI object (docs/credential-broker.md).
It stands beside OpenClaw's own ChatGPT sign-in and never reads, changes or pauses it: another client, other tokens.
It does nothing until it answered a short question (_may), and OpenClaw goes on doing the work The Machine does by itself
until the owner said yes to that too.

The flow is OpenAI's for open-source apps (developers.openai.com/siwc/token-sharing-open-source): the first sign-in
registers "The Machine" for this account and brings back a client id of its own, which later sign-ins use again. No
secret and no key of ours is involved. The owner reads and accepts OpenAI's terms on OpenAI's own page.

- `Attempt` listens on http://127.0.0.1:<port>/auth/callback for one sign-in, with its own state, nonce and PKCE
  verifier. It takes the answer only when the state fits, and keeps the tokens only when the ID token is OpenAI's own
  for this client and this attempt (signature, issuer, audience, end, nonce), and is the same account as before when the
  client was registered already.
- `away`: the browser is on another device, whose own 127.0.0.1 OpenAI's page comes back to. The desktop or phone app
  listens there, or the owner copies the address: `answered` takes it here, by the same rules. Only the one-time code
  crosses; the verifier it needs never leaves this computer.
- Kept in the sign-in service's sealed vault (vault.py) under a key of its own, OWN: the service's own code never looks
  at it. No token is ever in a log, an error, a status, a command or an address; the ID token is not kept at all.
- `access` gives the access token to one call, renewed shortly before its hour ends: one renewal at a time across
  processes (its own lock), the new pair on disk before anything uses it.
- Two yeses: the sign-in itself covers what the owner asks for. Work the Machine does by itself (reviews, briefs,
  drafts ahead) needs `background`, off until they tick it, kept with its date and the words they saw."""
from __future__ import annotations

import base64
import contextlib
import hashlib
import hmac
import http.server
import json
import secrets
import shutil
import subprocess
import threading
import time
import urllib.error
import urllib.parse
import urllib.request
import uuid

from machine.credentials import refresh
from machine.credentials.refresh import RefreshError
from machine import openclaw_off
from machine.credentials.vault import VAULT, Vault, VaultError, choose_key, folder, key_file

FLAG, HOSTED = 'chatgpt_own_sign_in', 'chatgpt_own_hosted'
MOVES = 'chatgpt_own_moves'  # a hosted Machine the control plane switches over once its sign-in is ready (docs/configuration.md)
STANDS_IN = 'chatgpt_own_stands_in'
TRY = 'chatgpt_own_try'  # the milestone of the app's events database that says how the last sign-in went (machine/app/chatgpt_own.py)
OWN = 'own_chatgpt'  # its key in the vault's document
LOCK = 'own-chatgpt.lock'  # one renewal, sign-in or sign-out at a time, across processes
NAME = 'The Machine'
ISSUER = 'https://auth.openai.com'
AUTHORIZE = ISSUER + '/api/accounts/authorize'
TOKEN = ISSUER + '/api/accounts/oauth/token'
DISCOVERY = ISSUER + '/.well-known/openid-configuration'
RESOURCE = 'https://api.openai.com/v1'
REGISTER = 'dynamic_agent_client'  # only to register: the callback brings the client id that is kept
PLAN = 'chatgpt.tokens.use.direct'  # the scope that lets this app use the plan
SCOPES = ('openid', 'profile', 'email', 'offline_access', 'resource.invoke', PLAN)
CALLBACK = '/auth/callback'
PORTS = range(20000, 30000)  # another device's (`away`): below what systems hand out themselves
WAIT = 1800  # seconds a started sign-in waits for the browser: people look for a password, a phone or the paid account first
RENEW_LEFT = 600  # an access token (one hour) is renewed when it ends within this
MARGIN = 120  # and never sent when it ends within this
IDLE = 7 * 86400  # renewed at least this often, so an unused sign-in outlives its refresh token's 30 days
TIMEOUT = 30
MAX_ANSWER = 200_000
REVOKED = refresh.REVOKED | {'token_expired'}


class Refused(Exception):
    """Not signed in, not allowed, or not now. Its text is a code, never a value."""


def offered(config):
    """Everywhere, unless it is switched off: here, or for a hosted Machine."""
    config = config or {}
    return config.get(FLAG, True) is True and (config.get(HOSTED, True) is True or not str(config.get('manage_url') or '').startswith('https://'))


def stands_in(config):
    """Whether Included AI does the work only because the person's ChatGPT sign-ins have ended (the hosting control plane says so)."""
    return config.get(STANDS_IN) is True


def moves(config):
    """Whether OpenClaw still does work here, or keeps the ChatGPT sign-in (lean), that this sign-in can take over."""
    return not openclaw_off.on(config) or openclaw_off.lean(config)


def asks(config):
    """Whether its owner is offered this sign-in to work with: always on their own computer, on a hosted Machine where the host says so."""
    hosted = str(config.get('manage_url') or '').startswith('https://')
    return offered(config) and moves(config) and (not hosted or config.get(MOVES) is True) and can_sign_in(config)


def _there(config):
    """Whether anything was ever kept here. Asked first, so a Machine where nobody signed in makes no vault and no key."""
    base = folder(config)
    return base in _unsaved or (base / VAULT).exists()


_vaults, _vaults_lock = {}, threading.Lock()
_shown = {}  # vault folder: (the vault's time, what status() says of it), no value in it
_unsaved = {}  # vault folder: a renewed record the disk would not take, written before anything else happens


def vault(config):
    """The sign-in service's vault (one per folder and process: the key is read once)."""
    base = folder(config)
    with _vaults_lock:
        if base not in _vaults:
            _vaults[base] = Vault(base, choose_key(base, key_file(config)))
        return _vaults[base]


def _record(store):
    return dict(store.read().get(OWN) or {})


def _save(store, record):
    with store.locked():  # the service's lock: its document is read and written whole
        doc = store.read()
        doc[OWN] = record
        store.write(doc)


# ------------------------------------------------------------------ talking to OpenAI
class _NoRedirect(urllib.request.HTTPRedirectHandler):
    """A token goes to the address above and nowhere else."""

    def redirect_request(self, *args):
        return None


def send(request, timeout=TIMEOUT):
    """One https call; a redirect is an error like any other."""
    return urllib.request.build_opener(_NoRedirect()).open(request, timeout=timeout)


def _ask(url, form=None, opener=None, now=time.time):
    """(answer, clock difference) of one call. Raises RefreshError: a code, never what was sent or said."""
    data = urllib.parse.urlencode(form).encode() if form is not None else None
    request = urllib.request.Request(url, data=data, headers={'Accept': 'application/json', 'User-Agent': 'the-machine',
                                     **({'Content-Type': 'application/x-www-form-urlencoded'} if data else {})})
    try:
        with (opener or send)(request, timeout=TIMEOUT) as response:
            raw, skew = response.read(MAX_ANSWER), refresh.server_skew(response.headers, now())
    except urllib.error.HTTPError as error:
        try:
            code = str(refresh._error_code(error.read(20_000)) or f'http_{error.code}')
        except OSError:
            code = f'http_{error.code}'
        finally:
            error.close()
        code = code if code.replace('_', '').isalnum() and len(code) <= 60 else f'http_{error.code}'
        kind = 'transient' if error.code == 429 or error.code >= 500 else 'revoked' if code in REVOKED else 'rejected'
        raise RefreshError(kind, code, error.code) from None
    except (urllib.error.URLError, OSError) as error:
        raise RefreshError('transient', type(getattr(error, 'reason', error)).__name__) from None
    if not raw.strip():
        return {}, skew
    try:
        answer = json.loads(raw)
    except ValueError:
        answer = None
    if not isinstance(answer, dict):
        raise RefreshError('transient', 'unreadable_answer')
    return answer, skew


def _published(name, opener=None):
    """An address OpenAI publishes for itself (its keys, its sign-out), on its own host or not at all."""
    url = _ask(DISCOVERY, opener=opener)[0].get(name)
    if not isinstance(url, str) or not url.startswith(ISSUER + '/'):
        raise RefreshError('rejected', 'discovery')
    return url


def _b64(text):
    return base64.urlsafe_b64decode(text + '=' * (-len(text) % 4))


VERIFY = '''let text = ''; process.stdin.on('data', part => text += part).on('end', () => {
  const crypto = require('node:crypto'), {n, e, words, signature} = JSON.parse(text);
  const key = crypto.createPublicKey({key: {kty: 'RSA', n, e}, format: 'jwk'});
  process.stdout.write(crypto.verify('RSA-SHA256', Buffer.from(words), key, Buffer.from(signature, 'base64url')) ? 'signed' : 'no');
})'''


def _signed(key, words, signature, node):
    """Whether `words` carry the signature of this published RSA key, checked by Node's own cryptography: Node is here for the
    rest of the app too, so a sign-in needs nothing more installed. What can't be checked is not signed."""
    try:
        done = subprocess.run([node, '-e', VERIFY], input=json.dumps({'n': key['n'], 'e': key['e'], 'words': words, 'signature': signature}),
                   capture_output=True, text=True, timeout=TIMEOUT)
    except (OSError, subprocess.SubprocessError):
        return False
    return done.returncode == 0 and done.stdout == 'signed'


def identity(token, client_id, nonce, keys, now, node='node'):
    """The claims of an ID token that is OpenAI's own, for this client and this attempt. Raises Refused('identity')."""
    try:
        head, body, signature = token.split('.')
        header, claims = json.loads(_b64(head)), json.loads(_b64(body))
        if header.get('alg') != 'RS256':
            raise Refused('identity')
        key = next(k for k in keys if k.get('kid') == header.get('kid') and k.get('kty') == 'RSA' and k.get('use', 'sig') == 'sig')
        if not _signed(key, f'{head}.{body}', signature, node):
            raise Refused('identity')
        audience = claims.get('aud')
        audience = audience if isinstance(audience, list) else [audience]
        fits = (claims.get('iss') == ISSUER and client_id in audience and (len(audience) == 1 or claims.get('azp') == client_id)
                and float(claims['exp']) > now - refresh.SKEW_TRUST and isinstance(claims.get('sub'), str) and claims['sub']
                and hmac.compare_digest(str(claims.get('nonce') or '').encode(), nonce.encode()))
    except (ValueError, TypeError, KeyError, AttributeError, StopIteration):
        raise Refused('identity') from None
    if not fits:
        raise Refused('identity')
    return claims


def _pair(answer, record, now, skew):
    """`record` with the tokens of a good answer, its end by this computer's clock. RefreshError when one is missing."""
    access, renew = answer.get('access_token'), answer.get('refresh_token') or record.get('refresh_token')
    if not isinstance(access, str) or not access or not isinstance(renew, str) or not renew:
        raise RefreshError('transient', 'answer_without_tokens')
    ends, life = refresh.jwt_claims(access).get('exp'), answer.get('expires_in')
    ends = ends - skew if isinstance(ends, (int, float)) else now + (life if isinstance(life, (int, float)) else 3600)
    scopes = answer['scope'].split() if isinstance(answer.get('scope'), str) else record.get('scopes') or []
    return {**record, 'access_token': access, 'refresh_token': renew, 'expires_at': int(ends), 'renewed_at': int(now),
            'scopes': sorted(set(scopes)), 'plan': PLAN in scopes, 'state': 'ok', 'failures': 0, 'retry_at': 0, 'last_error': None,
            'renewing': None}


def node(config):
    """The Node that checks a signature: the one The Machine's helpers run on, or None."""
    return shutil.which(str((config or {}).get('node') or 'node'))


def can_sign_in(config):
    """Whether this computer can check OpenAI's signature on who signed in."""
    return node(config) is not None


# ------------------------------------------------------------------ signing in
class Attempt:
    """One sign-in: `url` is what the owner's browser on this computer opens; `wait()` ends with status(). Nothing of an
    earlier sign-in changes until this one is whole. `background` and `words`: the second choice and what it said.
    `works(token)`: a short test of the new sign-in. Where a working one is there, that one stays, here and at OpenAI,
    until the new one has passed; a first one is kept, and does nothing until it has (try_again). `another`: a different ChatGPT account, registered anew. `away`: the browser is on another device (nothing listens here)."""

    def __init__(self, config, background=False, words='', another=False, opener=None, now=time.time, away=False, works=None):
        if not offered(config) or not can_sign_in(config):
            raise Refused('not_offered')
        self.store, self.opener, self.now, self.node = vault(config), opener, now, node(config)
        self.works = works
        self.choice = {'background': bool(background), 'words': str(words)[:500]}
        self.state, self.nonce, self.verifier = (secrets.token_urlsafe(48) for _ in range(3))
        self.before = _record(self.store)
        if not self.before.get('host_id'):  # this computer's, made once and kept before the first sign-in
            with self.store.locked(name=LOCK):
                self.before = _record(self.store)
                if not self.before.get('host_id'):
                    self.before['host_id'] = f'urn:uuid:{uuid.uuid4()}'
                    _save(self.store, self.before)
        self.client_id = None if another else self.before.get('client_id') or self._tried()
        self.outcome, self.done, self.kept = None, threading.Event(), None
        self.step, self.code = 'browser', None  # how far it got, and OpenAI's word for what went wrong: fixed names, for whoever helps (chatgpt_own_note)
        self.taking, self.saving = threading.Lock(), threading.Lock()
        self.away, self.server = away, None if away else _Listener(('127.0.0.1', 0), _Callback)
        self.redirect = f'http://127.0.0.1:{secrets.choice(PORTS) if away else self.server.server_address[1]}{CALLBACK}'
        self.url = AUTHORIZE + '?' + urllib.parse.urlencode(self._parameters())
        if self.server:
            self.server.attempt = self
            threading.Thread(target=self.server.serve_forever, kwargs={'poll_interval': 0.2}, name='chatgpt-sign-in', daemon=True).start()
        self.timer = threading.Timer(WAIT, self.cancel, args=('expired',))
        self.timer.daemon = True
        self.timer.start()

    def _tried(self):
        """The client id of a try whose code OpenAI turned down (_keep_tried), used for one more, as its docs ask: its page then says itself
        why a plan can't be used. Only once: the try after that registers anew, in case they choose another account."""
        if not self.before.get('tried'):
            return None
        with self.store.locked(name=LOCK):
            record = _record(self.store)
            tried = record.pop('tried', None)
            _save(self.store, record)
        self.before.pop('tried')
        return tried

    def _keep_tried(self, client):
        if not self.client_id:
            with contextlib.suppress(VaultError, OSError), self.store.locked(name=LOCK):  # without it the next try only registers anew
                record = _record(self.store)
                if not record.get('client_id'):
                    _save(self.store, {**record, 'tried': client})

    def _parameters(self):
        asked = {'client_id': self.client_id or REGISTER, 'ext_agent_host_id': self.before['host_id'], 'response_type': 'code',
                 'redirect_uri': self.redirect, 'scope': ' '.join(SCOPES), 'resource': RESOURCE, 'state': self.state,
                 'nonce': self.nonce, 'code_challenge_method': 'S256',
                 'code_challenge': base64.urlsafe_b64encode(hashlib.sha256(self.verifier.encode()).digest()).decode().rstrip('=')}
        if not self.client_id:
            asked['agent_name_hint'] = NAME
        elif self.before.get('plan') is False:
            asked['prompt'] = 'consent'  # they said no to the plan before and now ask for it: OpenAI asks them again
        return asked

    def answered(self, query):
        """The browser is back. False when it isn't this attempt's answer (it goes on waiting), else True once it ended."""
        given = {name: values[0] for name, values in urllib.parse.parse_qs(query).items()}
        if not hmac.compare_digest(given.get('state', '').encode(), self.state.encode()):
            return False
        with self.taking:  # a page loaded twice is one answer
            if self.done.is_set():
                return True
            try:
                self._keep(given)
                outcome = 'signed_in' if self.kept['plan'] else 'no_plan'
            except Refused as refused:
                outcome = str(refused)
            except RefreshError as error:
                outcome, self.code = 'openai_unreachable' if error.kind == 'transient' else 'refused', error.code
            except (VaultError, OSError) as error:
                outcome, self.code = 'not_saved', type(error).__name__
            except Exception as error:  # noqa: BLE001 - whatever it is, the attempt ends and says so; the error may hold a secret
                outcome, self.code = 'failed', type(error).__name__
            self.outcome = outcome
            self.done.set()
        return True

    def _keep(self, given):
        self.step = 'page'
        if given.get('error'):
            self.code = given['error'] if given['error'].replace('_', '').isalnum() and len(given['error']) <= 60 else 'other'
            # A work plan's admin doesn't allow it (3p_delegated_access_policy_denied). OpenAI said so on its own page and sent
            # nothing back when this was tried (December 2026); the wait then ends by itself, as 'expired'.
            if any('policy_denied' in given.get(name, '') for name in ('error', 'error_code', 'error_description')):
                raise Refused('not_allowed')
            if given['error'] in ('server_error', 'temporarily_unavailable'):
                raise Refused('openai_unreachable')
            raise Refused('declined' if given['error'] == 'access_denied' else 'refused')
        client = self.client_id or given.get('client_id')
        if not client or client == REGISTER or not given.get('code') or given.get('client_id', client) != client:
            raise Refused('incomplete')
        self.step = 'code'
        try:
            answer, skew = _ask(TOKEN, {'grant_type': 'authorization_code', 'client_id': client, 'code': given['code'],
                                        'code_verifier': self.verifier, 'redirect_uri': self.redirect, 'resource': RESOURCE}, self.opener, self.now)
        except RefreshError as error:
            # What someone on the free plan gets: OpenAI's page lets them say yes, and then turns the code down (live, 2026-12-25). Only
            # Go, Plus, Pro and Business can use this sign-in. A code that is too old gets the same answer.
            if error.code != 'invalid_grant':
                raise
            self.code = error.code
            self._keep_tried(client)
            raise Refused('turned_down') from None
        self.step = 'identity'
        keys = _ask(_published('jwks_uri', self.opener), opener=self.opener)[0].get('keys')
        claims = identity(answer.get('id_token'), client, self.nonce, keys if isinstance(keys, list) else [], self.now() + skew, self.node)
        if self.client_id and self.before.get('subject') and claims['sub'] != self.before['subject']:
            raise Refused('other_account')
        fresh, has = _pair(answer, {}, self.now(), skew), _record(self.store)
        self.step = 'question'
        works = fresh['plan'] and (self.works is None or self.works(fresh['access_token']))
        if _working(has) and has.get('answered') != 0 and not works:
            if client != has.get('client_id'):  # of the same registration, ending one could end the other
                with contextlib.suppress(RefreshError):
                    _end(fresh['refresh_token'], client, self.opener)
            raise Refused('kept_before')
        self.step = 'save'
        with self.saving, self.store.locked(name=LOCK):  # cancel() takes `saving` too, sign_out() the vault's lock
            now, there = int(self.now()), _record(self.store)
            gone = self.outcome if self.done.is_set() else 'canceled' if there.get('outs', 0) != self.before.get('outs', 0) else None
            if not gone:
                record = {'host_id': self.before['host_id'], 'client_id': client, 'subject': claims['sub'],
                          'email': str(claims.get('email') or '')[:200], 'signed_in_at': now, 'renewals': 0,
                          'answered': now if works else 0, 'background': self.choice['background'], 'welcomed': there.get('welcomed') is True, 'outs': there.get('outs', 0),
                          'said': [*(there.get('said') or []), {'at': now, **self.choice}][-20:]}
                kept = _pair(answer, record, now, skew)
                _save(self.store, kept)
                self.kept = kept
                _unsaved.pop(self.store.base, None)
        if gone:  # canceled or signed out meanwhile: what OpenAI just gave ends there, and nothing is kept
            if isinstance(answer.get('refresh_token'), str):
                try:
                    _end(answer['refresh_token'], client, self.opener)
                except RefreshError:
                    pass
            raise Refused(gone)
        old = there.get('refresh_token')
        if old and old != self.kept['refresh_token']:  # the sign-in this one takes the place of ends at OpenAI too
            try:
                _end(old, there['client_id'], self.opener)
            except RefreshError:
                pass  # it runs out by itself

    def cancel(self, why='canceled'):
        with self.saving:
            if not self.done.is_set() and not self.kept:  # kept already: it is a sign-in, and sign_out() ends those
                self.outcome = why
                self.done.set()
        self.close()

    def close(self):
        self.timer.cancel()
        if self.server:
            self.server.shutdown()
            self.server.server_close()

    def wait(self, seconds=WAIT):
        """How it ended: signed_in, no_plan, kept_before (the new one didn't pass), turned_down (no paid plan, or too late), not_allowed, declined, expired, canceled, or what went wrong. Its listener is gone then."""
        if not self.done.wait(seconds):
            self.cancel('expired')
        if self.server:
            self.server.told.wait(2)  # the browser hears the end before the listener goes
        self.close()
        return self.outcome


SAID = {'signed_in': 'You are signed in. You can close this tab.',
        'no_plan': 'You are signed in, but The Machine may not use your ChatGPT plan. You can close this tab.'}


class _Listener(http.server.ThreadingHTTPServer):
    daemon_threads = True

    def __init__(self, *args):
        super().__init__(*args)
        self.told = threading.Event()

    def handle_error(self, request, client_address):
        pass  # a broken connection says nothing: its lines would hold the address with the code


class _Callback(http.server.BaseHTTPRequestHandler):
    timeout = 10

    def log_message(self, *args):
        pass  # the address holds the code

    def do_GET(self):
        path, _, query = self.path.partition('?')
        attempt = self.server.attempt
        if self.headers.get('Host') != f'127.0.0.1:{self.server.server_address[1]}':
            return self._say(403, 'Not here.')
        if path == '/auth/done' and attempt.done.is_set():
            self._say(200, SAID.get(attempt.outcome, 'The sign-in did not finish. Go back to The Machine and try again.'))
            self.server.told.set()
            return None
        if path != CALLBACK or not attempt.answered(query):
            return self._say(404, 'Nothing here.')
        self.send_response(303)  # the code leaves the address bar
        self.send_header('Location', '/auth/done')
        self.send_header('Content-Length', '0')
        self.end_headers()
        return None

    def _say(self, status, line):
        body = line.encode()
        self.send_response(status)
        for name, value in (('Content-Type', 'text/plain; charset=utf-8'), ('Content-Length', str(len(body))), ('Cache-Control', 'no-store'),
                            ('Referrer-Policy', 'no-referrer'), ('X-Content-Type-Options', 'nosniff')):
            self.send_header(name, value)
        self.end_headers()
        self.wfile.write(body)


# ------------------------------------------------------------------ using, choosing and signing out
def _flush(store):
    """A pair the disk would not take before goes first: nothing is sent while it is only in memory."""
    waiting = _unsaved.get(store.base)
    if waiting:
        _save(store, waiting)
        _unsaved.pop(store.base, None)


def renew(config, refused=None, opener=None, now=time.time):
    """The record, renewed when its access token is near its end, or is the one OpenAI turned down (`refused`). One at a
    time: who waited for the lock gets the other's new pair. Raises Refused."""
    store = vault(config)
    with store.locked(name=LOCK):
        try:
            _flush(store)
        except (VaultError, OSError):
            raise Refused('not_saved') from None
        record, at = _record(store), now()
        if record.get('state') != 'ok':
            raise Refused('signed_out')
        fresh = record['expires_at'] - at > RENEW_LEFT and at - record.get('renewed_at', 0) < IDLE
        if fresh and record['access_token'] != refused:
            return record
        if at < record.get('retry_at', 0):
            return record  # not again so soon; the token it has may still do (access)
        try:
            _save(store, {**record, 'renewing': int(at)})  # the vault takes a write now: the new pair will be kept
        except (VaultError, OSError):
            raise Refused('not_saved') from None
        try:
            answer, skew = _ask(TOKEN, {'grant_type': 'refresh_token', 'client_id': record['client_id'], 'resource': RESOURCE,
                                        'refresh_token': record['refresh_token']}, opener, now)
            record = {**_pair(answer, record, at, skew), 'renewals': record.get('renewals', 0) + 1}
        except RefreshError as error:
            record = _failed(record, error, at)
            if record.get('access_token') == refused:  # OpenAI turned it down: it has ended, whatever its time says
                record['expires_at'] = min(record['expires_at'], int(at))
        try:
            _save(store, record)
        except (VaultError, OSError):
            _unsaved[store.base] = record
            raise Refused('not_saved') from None
    if record['state'] != 'ok':
        raise Refused('signed_out')
    return record


def _failed(record, error, at):
    """A dead sign-in loses its tokens and asks for a new one; anything else keeps them and waits."""
    failures = record.get('failures', 0) + 1
    record = {**record, 'renewing': None, 'failures': failures, 'last_error': {'code': error.code, 'at': int(at)}}
    if error.kind == 'revoked':
        return {**record, 'state': 'signed_out', 'access_token': None, 'refresh_token': None}
    return {**record, 'retry_at': int(at + (refresh.backoff(failures) if error.kind == 'transient' else 3600))}


def _working(record):
    return record.get('state') == 'ok' and record.get('plan') is True and record.get('eligible') is not False


def _may(record, background):
    if record.get('state') != 'ok':
        raise Refused('signed_out')
    if not record.get('plan'):
        raise Refused('no_plan')
    if record.get('eligible') is False:
        raise Refused('not_eligible')
    if record.get('answered') == 0:  # one from before this was kept has none, and goes on as it did
        raise Refused('not_answered')
    if background and record.get('background') is not True:
        raise Refused('no_background')


def access(config, background, opener=None, now=time.time, refused=None):
    """(access token, client id) for one call. `background`: the Machine's own work, which needs its own yes. `refused`: the one
    OpenAI just turned down, never given again. Raises Refused."""
    if not offered(config):
        raise Refused('not_offered')
    if not _there(config):
        raise Refused('signed_out')
    try:
        record = _record(vault(config))
        _may(record, background)
        if refused or record['expires_at'] - now() <= RENEW_LEFT or vault(config).base in _unsaved:
            record = renew(config, refused, opener=opener, now=now)
    except (VaultError, OSError):
        raise Refused('vault') from None
    _may(record, background)  # it may have changed while this waited for the lock: another account, or that yes taken back
    if record['expires_at'] - now() < MARGIN or record['access_token'] == refused:
        raise Refused('ending')
    return record['access_token'], record['client_id']


def not_eligible(config, client_id):
    """OpenAI says this account may not use its plan here: not asked again until they sign in again."""
    store = vault(config)
    with contextlib.suppress(VaultError, OSError), store.locked(name=LOCK):
        record = _record(store)
        if record.get('client_id') == client_id and record.get('state') == 'ok':
            _save(store, {**record, 'eligible': False})


def keep_alive(config, opener=None, now=time.time):
    """Once in a while: an unused sign-in is renewed before its 30 days are over. Says nothing, sends no text."""
    if offered(config) and _there(config):
        try:
            record = _record(vault(config))
            if record.get('state') == 'ok' and now() - record.get('renewed_at', 0) >= IDLE:
                renew(config, opener=opener, now=now)
        except (Refused, VaultError, OSError):
            pass  # status() has it


def try_again(config, works, opener=None, now=time.time):
    """The short question once more, for a sign-in that didn't answer it yet. Whether it has answered now."""
    if not offered(config) or not _there(config):
        return False
    store = vault(config)
    record = _record(store)
    if record.get('state') != 'ok' or record.get('answered') != 0 or not record.get('plan') or record.get('eligible') is False:
        return False
    if record['expires_at'] - now() <= RENEW_LEFT:
        record = renew(config, opener=opener, now=now)
    if not works(record['access_token']):
        return False
    with store.locked(name=LOCK):
        _flush(store)
        latest = _record(store)
        if latest.get('state') != 'ok' or latest.get('signed_in_at') != record.get('signed_in_at'):
            return False  # signed out, or in again, meanwhile
        _save(store, {**latest, 'answered': int(now())})
    return True


def prove(config, names, ask, opener=None, now=time.time):
    """Asks each of these models a short question (`ask(token, name)`), for the Machine's own work. What came of it is kept with this sign-in
    (status `models`): True, or False where the plan doesn't have the model. None, no answer, is kept nowhere, so it is asked again."""
    for name in names:
        token = access(config, True, opener=opener, now=now)[0]
        said, store = ask(token, name), vault(config)
        if said is None:
            continue
        with store.locked(name=LOCK):
            _flush(store)
            latest = _record(store)
            if latest.get('state') != 'ok' or latest.get('access_token') != token:
                return  # signed out, in again or renewed meanwhile: the next look asks
            _save(store, {**latest, 'models': {**(latest.get('models') or {}), name: said}})


def set_background(config, on, words='', now=time.time):
    """The second choice changed in Settings, kept with its date and words."""
    store = vault(config)
    with store.locked(name=LOCK):
        _flush(store)
        record = _record(store)
        if record.get('state') != 'ok':
            raise Refused('signed_out')
        choice = {'background': bool(on), 'words': str(words)[:500]}
        _save(store, {**record, 'background': bool(on), 'said': [*(record.get('said') or []), {'at': int(now()), **choice}][-20:]})
    return status(config)


def _end(token, client_id, opener):
    _ask(_published('revocation_endpoint', opener), {'token': token, 'token_type_hint': 'refresh_token', 'client_id': client_id}, opener)


def seen(config):
    """They read that the plan is in use now (said once, after the first sign-in)."""
    store = vault(config)
    with store.locked(name=LOCK):
        _save(store, {**_record(store), 'welcomed': True})


def sign_out(config, opener=None, sleep=time.sleep):
    """Ends it at OpenAI, then here, whatever OpenAI says. Returns whether OpenAI confirmed. The client id and this
    computer's id stay for a later sign-in; both choices start over then."""
    store, confirmed = vault(config), False
    with store.locked(name=LOCK):
        record = _unsaved.get(store.base) or _record(store)
        for pause in (0, 1, 3) if record.get('refresh_token') else ():
            sleep(pause)
            try:
                _end(record['refresh_token'], record['client_id'], opener)
                confirmed = True
                break
            except RefreshError as error:
                if error.kind != 'transient':
                    break
        kept = {k: record[k] for k in ('host_id', 'client_id', 'subject', 'said', 'welcomed') if record.get(k)}
        # `outs`: a sign-in begun before this one ended sees it and keeps nothing (Attempt._keep)
        _save(store, {**kept, 'outs': record.get('outs', 0) + 1, 'state': 'signed_out', 'background': False})
        _unsaved.pop(store.base, None)
    return confirmed or not record.get('refresh_token')


def status(config):
    """What may be shown: never a token, an id or a code of OpenAI's."""
    if not offered(config):
        return {'offered': False}
    if not _there(config):
        return _view({})
    try:
        store = vault(config)
        # The file's number too: every save makes a new file, and two saves within milliseconds can get the same time
        found = store.path.stat() if store.exists() else None
        stamp = (found.st_mtime_ns, found.st_ino) if found else 0
        if _shown.get(store.base, (None,))[0] != stamp:  # the dashboard asks often: opened again only when it changed
            _shown[store.base] = (stamp, _view(_record(store)))
    except (VaultError, OSError):
        return {'offered': True, 'signed_in': False, 'vault': False}
    return dict(_shown[store.base][1])


def away_until(config, now=time.time):
    """Until when nothing on this sign-in can go though it hasn't ended: its token has, and OpenAI gave no new one. None: it can."""
    since, until = status(config).get('no_token') or (0, 0)
    return until if since <= now() < until else None


def _view(record):
    return {'offered': True, 'signed_in': record.get('state') == 'ok', 'plan': record.get('plan') is True and record.get('eligible') is not False, 'background': record.get('background') is True, 'answered': record.get('answered') != 0,
            'email': record.get('email'), 'welcome': record.get('state') == 'ok' and record.get('welcomed') is not True, 'signed_in_at': record.get('signed_in_at'), 'background_at': next((s['at'] for s in reversed(record.get('said') or []) if s.get('background')), None), 'renewals': record.get('renewals', 0), 'renewed_at': record.get('renewed_at'), 'failing': record.get('failures', 0) >= 5,
            'models': dict(record.get('models') or {}), 'no_token': (record.get('expires_at', 0) - MARGIN, record['retry_at']) if record.get('state') == 'ok' and record.get('retry_at') else None,
            'ended': record.get('state') == 'signed_out' and bool(record.get('last_error'))}
