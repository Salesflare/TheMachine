"""A passkey for a self-hosted Machine's address for AIs, https://<name>.mcp.themachine.computer (machine/ai/reach.py), so an AI
can be let in from a browser that is not on the owner's Tailscale network (docs/ai-connections.md, "A passkey").
This module adds one, keeps it, and checks what it signs; machine/web/passkey_consent.py asks for it.

Adding is only possible from the computer the Machine runs on. `assistant passkey` asks the service (with the service's
own token) for a secret that works once, for ten minutes, and opens a page of this computer's own that hands it, in the
address's fragment, to /passkey at the address for AIs. That page's one script trades it for a WebAuthn request, and
sends back what the browser made. The secret is never printed and in no program's arguments.

What is checked of a new passkey (attestation "none": the browser is trusted, as it is with the secret itself): it was
made for this challenge, at this origin, for this address (the RP ID), with the person present and verified, and the
public key the browser hands over is the one in the authenticator data's COSE key, field by field. ES256 and RS256 only. Only
public keys are kept, in ai-passkeys.json next to the address's certificate (0600, in no export). A passkey belongs to
the address it was made for: after another username it no longer counts. `assistant passkey reset` removes them all
(connected AIs stay connected); Unpair does too (ai_reach.drop).

The limit, as for the address itself: whoever controls the DNS of themachine.computer could stand in for the address
and get a certificate for it. The passkey ceremony would then run against their page. Docs say so."""
import base64
import hashlib
import hmac
import html
import json
import secrets
import threading
import time
from pathlib import Path

from machine import i18n
from machine import locale_prefs
from machine import timeutil
from machine.config import ADD_PASSKEY_NAME, AI_PASSKEYS_NAME
from machine.credentials import vault

try:
    from cryptography.exceptions import InvalidSignature
    from cryptography.hazmat.primitives import hashes, serialization
    from cryptography.hazmat.primitives.asymmetric import ec, padding, rsa
    AVAILABLE = True
except ImportError:  # as the address itself (ai_reach.AVAILABLE)
    AVAILABLE = False

PAGE, SCRIPT, OPTIONS, FINISH = '/passkey', '/passkey.js', '/passkey/options', '/passkey/finish'
PUBLIC_GET, PUBLIC_POST = (PAGE, SCRIPT), (OPTIONS, FINISH)
START, RESET = '/local/passkey', '/local/passkey-reset'  # the CLI's two, with the service's token
FILE_NAME, LAUNCH_NAME = AI_PASSKEYS_NAME, ADD_PASSKEY_NAME
SECRET_SECONDS = 600
TRIES = 5          # answers a browser may send back for one secret
KEPT = 10          # passkeys at most
PER_MINUTE = 30    # requests to add a passkey, or to approve with one, from anyone
BODY_MAX = 16384
APPROVAL_SECONDS = 300  # from the request to approve to the passkey's answer
APPROVALS = PER_MINUTE * 5  # such requests open at once: as many as the limit lets in meanwhile, so no one's asking ends another's
ALGS = (-7, -257)  # ES256, RS256
PRESENT, VERIFIED, ATTESTED = 0x01, 0x04, 0x40


class Refused(ValueError):
    """Not a passkey this Machine takes, or not a request it answers. The browser is told nothing more."""


def b64u(data):
    return base64.urlsafe_b64encode(data).rstrip(b'=').decode()


def unb64(text):
    if not isinstance(text, str) or len(text) > BODY_MAX:
        raise Refused  # not text
    try:
        return base64.urlsafe_b64decode(text + '=' * (-len(text) % 4))
    except ValueError:
        raise Refused from None  # not base64


def digest(text):
    return hashlib.sha256(text.encode()).hexdigest()


def _cbor(data, at, inner=False):
    """(value, where the next starts) for one CBOR item of the kinds a COSE key has: whole numbers, bytes, text, and one
    map of those."""
    if at >= len(data):
        raise Refused  # cut short
    kind, size = data[at] >> 5, data[at] & 31
    at += 1
    if size >= 24:
        width = {24: 1, 25: 2, 26: 4}.get(size)
        if not width or at + width > len(data):
            raise Refused  # a length this has no use for
        size, at = int.from_bytes(data[at:at + width], 'big'), at + width
    if kind in (0, 1):
        return (size if kind == 0 else -1 - size), at
    if kind in (2, 3) and at + size <= len(data):
        return bytes(data[at:at + size]), at + size
    if kind == 5 and not inner:
        found = {}
        for _ in range(size):
            name, at = _cbor(data, at, True)
            found[name], at = _cbor(data, at, True)
        return found, at
    raise Refused  # not in a COSE key


def new_key(body, host, challenge):
    """What is kept of the passkey a browser made (the module's text says what is checked). Raises Refused."""
    if not AVAILABLE:
        raise Refused  # no cryptography package
    try:
        client = json.loads(unb64(body.get('clientDataJSON')))
    except (ValueError, AttributeError):
        raise Refused from None  # client data
    if not isinstance(client, dict) or client.get('type') != 'webauthn.create' or client.get('crossOrigin') is True \
            or client.get('origin') != 'https://' + host or not hmac.compare_digest(str(client.get('challenge')), b64u(challenge)):
        raise Refused  # not this request
    data = unb64(body.get('authenticatorData'))
    if len(data) < 55 or data[:32] != hashlib.sha256(host.encode()).digest():
        raise Refused  # another address
    if data[32] & (PRESENT | VERIFIED | ATTESTED) != PRESENT | VERIFIED | ATTESTED:
        raise Refused  # not verified
    size = int.from_bytes(data[53:55], 'big')
    ident, cose = data[55:55 + size], data[55 + size:]
    if not 16 <= size <= 1023 or len(ident) != size or body.get('id') != b64u(ident):
        raise Refused  # credential id
    alg, spki = body.get('alg'), unb64(body.get('publicKey'))
    try:
        key = serialization.load_der_public_key(spki)
    except (ValueError, TypeError):
        raise Refused from None  # public key
    if alg == -7 and isinstance(key, ec.EllipticCurvePublicKey) and isinstance(key.curve, ec.SECP256R1):
        numbers = key.public_numbers()
        same = {1: 2, 3: -7, -1: 1, -2: numbers.x.to_bytes(32, 'big'), -3: numbers.y.to_bytes(32, 'big')}
    elif alg == -257 and isinstance(key, rsa.RSAPublicKey) and key.key_size >= 2048:
        numbers = key.public_numbers()
        same = {1: 3, 3: -257, -1: numbers.n.to_bytes(key.key_size // 8, 'big'), -2: numbers.e.to_bytes((numbers.e.bit_length() + 7) // 8, 'big')}
    else:
        raise Refused  # key type
    inside = _cbor(cose, 0)[0]  # the COSE key the authenticator put in what it signs over
    if not isinstance(inside, dict) or any(inside.get(name) != value for name, value in same.items()):
        raise Refused  # another key
    return {'id': b64u(ident), 'alg': alg, 'key': base64.b64encode(spki).decode(), 'host': host,
            'added': timeutil.stamp(), 'count': int.from_bytes(data[33:37], 'big')}


def proof(body, host, challenge, keys):
    """(id, count) of the kept passkey that signed a browser's answer to this challenge (WebAuthn get): at this origin,
    for this address, with the person present and verified, and a signature of that key over it all. A count that
    does not go up, for a passkey that counts, is a copy. Raises Refused."""
    if not AVAILABLE:
        raise Refused  # no cryptography package
    raw = unb64(body.get('clientDataJSON'))
    try:
        client = json.loads(raw)
    except ValueError:
        raise Refused from None  # client data
    if not isinstance(client, dict) or client.get('type') != 'webauthn.get' or client.get('crossOrigin') is True \
            or client.get('origin') != 'https://' + host or not hmac.compare_digest(str(client.get('challenge')), b64u(challenge)):
        raise Refused  # not this request
    data = unb64(body.get('authenticatorData'))
    if len(data) < 37 or data[:32] != hashlib.sha256(host.encode()).digest():
        raise Refused  # another address
    if data[32] & (PRESENT | VERIFIED) != PRESENT | VERIFIED:
        raise Refused  # not verified
    key = next((k for k in keys if k['id'] == body.get('id')), None)
    if not key:
        raise Refused  # not a passkey kept here
    try:
        public = serialization.load_der_public_key(base64.b64decode(key['key']))
        signed, signature = data + hashlib.sha256(raw).digest(), unb64(body.get('signature'))
        if key.get('alg') == -7 and isinstance(public, ec.EllipticCurvePublicKey):
            public.verify(signature, signed, ec.ECDSA(hashes.SHA256()))
        elif key.get('alg') == -257 and isinstance(public, rsa.RSAPublicKey):
            public.verify(signature, signed, padding.PKCS1v15(), hashes.SHA256())
        else:
            raise Refused  # key type
    except (InvalidSignature, ValueError, TypeError, KeyError):
        raise Refused from None  # not signed by it
    count, before = int.from_bytes(data[33:37], 'big'), key.get('count') if isinstance(key.get('count'), int) else 0
    if (count or before) and count <= before:
        raise Refused  # a copy of the authenticator
    return key['id'], count


class Passkeys:
    """The passkeys on disk, and in memory (a restart ends them) the one request to add another that is open and the
    requests to approve something with one."""

    def __init__(self, config):
        self.path = Path(config['database']).expanduser().parent / FILE_NAME
        self.lock = threading.Lock()
        self.pending = None  # {'secret': digest, 'until', 'host', 'challenge', 'tries'}
        self.approvals = {}  # challenge: {'binding', 'until', 'host'}
        self.asked = []

    def _read(self):
        try:
            found = json.loads(self.path.read_text())
        except (OSError, ValueError):
            return []
        return [k for k in found if isinstance(k, dict) and isinstance(k.get('id'), str)] if isinstance(found, list) else []

    def keys(self, host):
        """The passkeys that count at this address."""
        return [k for k in self._read() if k.get('host') == host]

    def reset(self):
        with self.lock:
            had = len(self._read())
            self.path.unlink(missing_ok=True)
            self._close()
            self.approvals = {}
            return had

    def ask(self, host, binding):
        """A WebAuthn request for one approval (binding: what it is for), or None without a passkey here."""
        with self.lock:
            keys = [k for k in self._read() if k.get('host') == host]
            if not keys:
                return None
            now = time.monotonic()
            self.approvals = {c: a for c, a in self.approvals.items() if a['until'] > now}
            while len(self.approvals) >= APPROVALS:
                del self.approvals[next(iter(self.approvals))]
            challenge = b64u(secrets.token_bytes(32))
            self.approvals[challenge] = {'binding': binding, 'until': now + APPROVAL_SECONDS, 'host': host}
            return {'challenge': challenge, 'rpId': host, 'timeout': 120000, 'userVerification': 'required',
                    'allowCredentials': [{'type': 'public-key', 'id': k['id']} for k in keys]}

    def approve(self, host, binding, body):
        """Passes once a kept passkey signed the request made for this very binding, which then works no more (nor
        after any other answer to it). Raises Refused."""
        with self.lock:
            try:
                named = json.loads(unb64(body.get('clientDataJSON'))).get('challenge')
            except (ValueError, AttributeError):
                raise Refused from None  # client data
            found = self.approvals.pop(named, None) if isinstance(named, str) else None
            if not found or found['until'] < time.monotonic() or found['host'] != host or not hmac.compare_digest(found['binding'], binding):
                raise Refused  # not asked, used, old, or for something else
            keys = self._read()
            ident, count = proof(body, host, unb64(named), [k for k in keys if k.get('host') == host])
            if count:
                self._write([{**k, 'count': count} if k['id'] == ident and k.get('host') == host else k for k in keys])

    def _close(self):
        """The open request ends, and the page that carried its secret goes."""
        self.pending = None
        self.path.with_name(LAUNCH_NAME).unlink(missing_ok=True)

    def start(self, host):
        """A new secret for one more passkey at this address; one that was open ends."""
        with self.lock:
            secret = secrets.token_urlsafe(32)
            self.pending = {'secret': digest(secret), 'until': time.monotonic() + SECRET_SECONDS, 'host': host, 'challenge': None, 'tries': 0}
            return secret

    def busy(self):
        """Whether OPTIONS and FINISH were asked too often this minute (by anyone: the cloud forwards, so no address is known)."""
        with self.lock:
            now = time.monotonic()
            self.asked = [at for at in self.asked if now - at < 60]
            if len(self.asked) >= PER_MINUTE:
                return True
            self.asked.append(now)
            return False

    def _open(self, secret, host):
        found = self.pending
        if not found or not isinstance(secret, str) or not hmac.compare_digest(found['secret'], digest(secret)):
            return None
        if found['until'] < time.monotonic() or found['host'] != host:
            self._close()
            return None
        return found

    def options(self, secret, host):
        """The WebAuthn request for this secret, with a fresh challenge; None for a used, old or made-up one."""
        with self.lock:
            found = self._open(secret, host)
            if not found:
                return None
            found['challenge'] = secrets.token_bytes(32)
            return {'challenge': b64u(found['challenge']), 'rp': {'id': host, 'name': 'The Machine'},
                    'user': {'id': b64u(hashlib.sha256(('owner@' + host).encode()).digest()[:16]), 'name': host, 'displayName': 'The Machine'},
                    'pubKeyCredParams': [{'type': 'public-key', 'alg': alg} for alg in ALGS], 'attestation': 'none', 'timeout': 120000,
                    'authenticatorSelection': {'residentKey': 'preferred', 'userVerification': 'required'},
                    'excludeCredentials': [{'type': 'public-key', 'id': k['id']} for k in self._read() if k.get('host') == host]}

    def finish(self, secret, host, body):
        """Keeps the passkey the browser made for this secret, which then works no more. Raises Refused."""
        with self.lock:
            found = self._open(secret, host)
            if not found or not found['challenge']:
                raise Refused  # no open request
            found['tries'] += 1
            if found['tries'] > TRIES:
                self._close()
                raise Refused  # too many tries
            key = new_key(body, host, found['challenge'])
            kept = [k for k in self._read() if k.get('host') == host and k['id'] != key['id']]
            if len(kept) >= KEPT:
                raise Refused  # too many passkeys
            self._close()
            self._write(kept + [key])
            return key

    def _write(self, keys):
        vault.write_private(self.path, (json.dumps(keys, indent=1) + '\n').encode())


_MAKING = threading.Lock()


def of(app):
    """This App's passkeys: one object, for the service's routes and the address for AIs."""
    with _MAKING:
        if app.__dict__.get('passkeys') is None:
            app.passkeys = Passkeys(app.config)
        return app.passkeys


class PasskeyPages:
    """The handler's part (machine/web/handler.py): what `assistant passkey` asks, with the service's own token."""

    def passkey_post(self, path):
        if path not in (START, RESET):
            return False
        app = self.passkey_app
        if not self.internal():
            self.output(403, {'error': 'Unauthorized'})
        elif path == RESET:
            self.output(200, {'removed': of(app).reset()})
        else:
            reach = app.ai_reach()
            host = app.ai_mcp_host()
            why = ('hosted' if reach.get('hosted') else 'unpaired' if not reach.get('paired') else 'package' if not AVAILABLE
                   else None if host and reach.get('tls') == 'ready' else 'address')
            if why:
                self.output(409, {'error': why})
            else:
                self.output(200, {'secret': of(app).start(host), 'host': host})
        return True


# ------------------------------------------------------------------ the page at the address for AIs

STYLE = ('body{font:16px/1.5 system-ui;max-width:30em;margin:3em auto;padding:0 16px}h1{font-size:24px;margin:0 0 12px}p{margin:0 0 12px}'
         'code{font:16px ui-monospace,monospace}'
         'button{font:inherit;padding:8px 16px;border:1px solid GrayText;border-radius:8px;background:none;color:inherit;cursor:pointer}')
HEADERS = {'Content-Security-Policy': "default-src 'none'; script-src 'self'; connect-src 'self'; style-src 'sha256-"
                                      + base64.b64encode(hashlib.sha256(STYLE.encode()).digest()).decode()
                                      + "'; frame-ancestors 'none'; base-uri 'none'; form-action 'none'",
           'X-Frame-Options': 'DENY', 'Cross-Origin-Opener-Policy': 'same-origin', 'Cache-Control': 'no-store'}
HTML = ('<!doctype html><html lang="{lang}"><meta charset="utf-8"><meta name="viewport" content="width=device-width">'
        '<meta name="color-scheme" content="light dark"><meta name="robots" content="noindex"><title>The Machine</title><style>' + STYLE + '</style>'
        '<body><main><h1>{title}</h1>'
        '<div data-state="ready" hidden><p>{why}</p><p><button type="button" id="add">{add}</button></p></div>'
        '<p data-state="working" hidden>{working}</p>'
        '<p data-state="done" hidden>{done}</p>'
        '<div data-state="canceled" hidden><p>{canceled}</p><p><button type="button" id="again">{again}</button></p></div>'
        '<div data-state="old" hidden><p>{old}</p><p><code translate="no">assistant passkey</code></p></div>'
        '<p data-state="unsupported" hidden>{unsupported}</p>'
        '</main><script src="/passkey.js"></script></body></html>')
JS = '''(() => {
  const say = state => { for (const part of document.querySelectorAll('[data-state]')) part.hidden = part.dataset.state !== state; };
  const secret = location.hash.slice(1);
  history.replaceState(null, '', location.pathname);
  const text = bytes => btoa(String.fromCharCode(...new Uint8Array(bytes))).replace(/\\+/g, '-').replace(/\\//g, '_').replace(/=+$/, '');
  const bytes = given => Uint8Array.from(atob(given.replace(/-/g, '+').replace(/_/g, '/')), c => c.charCodeAt(0));
  const post = (path, body) => fetch(path, {method: 'POST', headers: {'Content-Type': 'application/json'}, body: JSON.stringify(body)});
  if (!secret) return say('old');
  if (!window.PublicKeyCredential) return say('unsupported');
  const add = async () => {
    say('working');
    let asked;
    try { asked = await post('/passkey/options', {secret}); } catch (e) { return say('canceled'); }
    if (!asked.ok) return say('old');
    let made;
    try {
      const options = await asked.json();
      options.challenge = bytes(options.challenge);
      options.user.id = bytes(options.user.id);
      options.excludeCredentials = options.excludeCredentials.map(c => ({...c, id: bytes(c.id)}));
      made = await navigator.credentials.create({publicKey: options});
    } catch (e) { return say('canceled'); }
    const got = made.response;
    try {
      const kept = await post('/passkey/finish', {secret, id: made.id, clientDataJSON: text(got.clientDataJSON),
        authenticatorData: text(got.getAuthenticatorData()), publicKey: text(got.getPublicKey()), alg: got.getPublicKeyAlgorithm()});
      say(kept.ok ? 'done' : 'old');
    } catch (e) { say('canceled'); }
  };
  document.getElementById('add').onclick = add;
  document.getElementById('again').onclick = add;
  say('ready');
})();
'''


def page():
    words = {'title': i18n.t('Add a passkey to your Machine'),
             'why': i18n.t('With it you let an AI connect to your Machine from any browser, without Tailscale.'),
             'add': i18n.t('Add a passkey'), 'working': i18n.t('Follow your browser’s steps…'),
             'done': i18n.t('Passkey added. You can close this page.'), 'canceled': i18n.t('No passkey was added.'),
             'again': i18n.t('Try again'),
             'old': i18n.t('This link was used already or is over 10 minutes old. Run this on your Machine’s computer for a new one:'),
             'unsupported': i18n.t('This browser has no passkeys. Open the link in another browser on this computer.'),
             'lang': locale_prefs.language()}
    found = HTML
    for name, value in words.items():
        found = found.replace('{' + name + '}', html.escape(value))
    return found


def _json(status, value):
    return status, {**HEADERS, 'Content-Type': 'application/json'}, json.dumps(value).encode()


def http(passkeys, method, path, headers, body, host, added=None):
    """(status, headers, bytes) for the paths in PUBLIC_GET and PUBLIC_POST, at the address for AIs only. added: called
    once a passkey was kept (the owner is told)."""
    if method == 'GET' and path == PAGE:
        return 200, {**HEADERS, 'Content-Type': 'text/html; charset=utf-8'}, page().encode()
    if method == 'GET' and path == SCRIPT:
        return 200, {**HEADERS, 'Content-Type': 'text/javascript; charset=utf-8'}, JS.encode()
    if method != 'POST' or path not in PUBLIC_POST:
        return _json(404, {'error': 'Not found'})
    if passkeys.busy():
        return _json(429, {'error': 'Too many requests'})
    try:
        if headers.get('Origin') != 'https://' + host or headers.get('Sec-Fetch-Site') not in (None, 'same-origin') or len(body or b'') > BODY_MAX:
            raise Refused  # another page
        asked = json.loads(body or b'null')
        if not isinstance(asked, dict):
            raise Refused  # not an object
        if path == OPTIONS:
            found = passkeys.options(asked.get('secret'), host)
            if not found:
                raise Refused  # no open request
            return _json(200, found)
        passkeys.finish(asked.get('secret'), host, asked)
    except (Refused, ValueError):
        return _json(403, {'error': 'Unauthorized'})
    if added:
        added()
    return _json(200, {})


def allowed(method, path):
    return (method == 'GET' and path in PUBLIC_GET) or (method == 'POST' and path in PUBLIC_POST)


def file_page(host, secret):
    """The page of this computer's own that `assistant passkey` opens: it goes on to the address for AIs with the secret
    in the fragment, which no server and no program's arguments see."""
    return ('<!doctype html><meta charset="utf-8"><title>The Machine</title><script>location.replace('
            + json.dumps(f'https://{host}{PAGE}#{secret}').replace('<', '\\u003c') + ')</script>\n')
