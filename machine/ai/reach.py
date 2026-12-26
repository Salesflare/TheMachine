"""A self-hosted Machine's own address for AIs: https://<name>.mcp.themachine.computer/mcp (docs/ai-connections.md,
Where it runs). The cloud forwards, never reads (docs/network.md): it reads only the name in the AI's TLS hello and
passes the bytes on, so TLS ends here, with this Machine's own certificate.

1. Dial-back. A self-hosted Machine has no public port, so it asks the account for connections: GET
   /api/fleet/mcp-wait?wait=25 with its device token answers {conns: [id]}. For each, the Machine opens
   /api/fleet/mcp-stream/<id> (Upgrade: tm-mcp-stream/1); after 101 the AI's own TLS bytes follow, its hello first.
   A 401 there stops the loop: the token is gone (unpaired, or disconnected on the Account page).
2. TLS here. The Machine reads the hello (server name and ALPN), then answers with its certificate for that name, or,
   for a certificate authority checking it (ALPN acme-tls/1, RFC 8737), with the challenge certificate.
3. Only the public paths: /mcp, /.well-known/oauth-*, /oauth/token, /oauth/register, /oauth/revoke (ai_access
   PUBLIC_GET and PUBLIC_POST) go to the same handlers as on the dashboard (AiApp.ai_http), with no owner sign-in at
   all; anything else is 404. The authorization endpoint is the
   dashboard's, behind the owner's own sign-in, or with a passkey kept for this address, the consent page here
   (machine/web/passkey_consent.py).
4. The certificate (ACME, RFC 8555, TLS-ALPN-01): Let's Encrypt only, on an account with no contact, so no email
   address of the owner's goes to a third party. A failed try (or a rate limit) waits RETRY_FIRST, doubling up to
   RETRY_MAX, or the CA's Retry-After when that is longer. Key and certificate stay next to the database (0600) and
   never leave the Machine; renewed with RENEW_DAYS left; gone on Unpair (drop).

Needs the `cryptography` package, also as old as a supported system's own (Ubuntu 24.04 has 41: ends); without it
Settings, Apps says so and nothing here starts."""
from __future__ import annotations

import base64
import datetime as dt
import email.utils
import hashlib
import http.client
import io
import json
import logging
import re
import socket
import ssl
import threading
import time
import urllib.error
import urllib.parse
import urllib.request
from pathlib import Path

from machine import ai_access
import onboarding
from machine.config import AI_CERTIFICATES_NAME
from machine.web import passkey, passkey_consent
from machine import timeutil
from machine.faults import loop_failed

try:
    from cryptography import x509
    from cryptography.hazmat.primitives import hashes, serialization
    from cryptography.hazmat.primitives.asymmetric import ec
    from cryptography.hazmat.primitives.asymmetric.utils import decode_dss_signature
    from cryptography.x509.oid import NameOID
    AVAILABLE = True
except ImportError:  # Settings, Apps: "Install the cryptography package to use this address"
    AVAILABLE = False

LOG = logging.getLogger('personal-assistant')

CLOUD = 'https://app.themachine.computer'          # where mcp-wait and mcp-stream are
WAIT = 25                                          # seconds one mcp-wait may hold
STREAM_FIRST = 10                                  # seconds to open a stream once it is announced
ROUND_MAX = 1800                                   # seconds at most before a failed round is tried again
IDLE = 60                                          # seconds a connection may sit between requests
REQUESTS = 100                                     # requests per connection
HEAD_MAX = 16384                                   # bytes of request line and headers
UPGRADE = 'tm-mcp-stream/1'
ALPN_ACME = 'acme-tls/1'
OID_ACME_IDENTIFIER = '1.3.6.1.5.5.7.1.31'         # RFC 8737: the challenge certificate's critical extension
CA = 'https://acme-v02.api.letsencrypt.org/directory'  # the only CA: no account binding, no email address needed
RENEW_DAYS = 30
KEYS_KEPT = 200                                    # certificates asked for that are remembered: at a try a day, longer than one lasts
RETRY_FIRST, RETRY_MAX = 600, 86400                # seconds before another certificate try: doubles per failure
RETRY_AFTER_MAX = 7 * 86400                        # the longest Retry-After from the CA that is honored
CHUNK_LINE_MAX = 1024                              # bytes of one chunk-size line (with its extensions)
KEY_FILE, CERT_FILE, ACCOUNT_FILE = 'mcp-tls-key.pem', 'mcp-tls-cert.pem', 'acme-accounts.json'


class Refused(Exception):
    """The account refused this Machine's token (401): stop."""


class AcmeError(Exception):
    """retry_after: seconds the CA asked to wait (a rate limit), else None."""

    def __init__(self, message, retry_after=None):
        super().__init__(message)
        self.retry_after = retry_after


def retry_after(value, now=None):
    """Seconds from a Retry-After header (delta-seconds or an HTTP date), else None."""
    value = str(value or '').strip()
    if value.isdigit():
        return int(value)
    try:
        at = email.utils.parsedate_to_datetime(value)
    except (TypeError, ValueError):
        return None
    if at is None:
        return None
    return max(0, int((at - (now or timeutil.clock())).total_seconds()))


def backoff(failures, asked=None):
    """Seconds before the next certificate try after failures in a row: RETRY_FIRST doubling up to RETRY_MAX, or what
    the CA asked (Retry-After, capped at RETRY_AFTER_MAX) when that is longer."""
    wait = min(RETRY_FIRST * 2 ** max(failures - 1, 0), RETRY_MAX)
    return max(wait, min(asked or 0, RETRY_AFTER_MAX))


def b64u(data):
    return base64.urlsafe_b64encode(data).rstrip(b'=').decode()


def folder(config):
    return Path(config['database']).expanduser().parent


def drop(config):
    """Unpair: the certificate, its key, which ones were asked for, the CA accounts and the passkeys for the address go."""
    for name in (KEY_FILE, CERT_FILE, ACCOUNT_FILE, passkey.FILE_NAME, AI_CERTIFICATES_NAME):
        (folder(config) / name).unlink(missing_ok=True)


# ------------------------------------------------------------------ the certificate on disk


def load_cert(config):
    """(certificate, chain pem) when there is one, else (None, None)."""
    path = folder(config) / CERT_FILE
    if not AVAILABLE or not path.exists() or not (folder(config) / KEY_FILE).exists():
        return None, None
    data = path.read_bytes()
    try:
        return x509.load_pem_x509_certificate(data), data
    except ValueError:
        return None, None


def names_of(cert):
    try:
        return cert.extensions.get_extension_for_class(x509.SubjectAlternativeName).value.get_values_for_type(x509.DNSName)
    except x509.ExtensionNotFound:
        return []


def ends(cert):
    """When the certificate ends, with its time zone. cryptography before 42 only has not_valid_after: UTC without one."""
    found = getattr(cert, 'not_valid_after_utc', None)
    return found or cert.not_valid_after.replace(tzinfo=dt.timezone.utc)


def needs_cert(config, host, now=None):
    """No certificate yet, one for another name, or RENEW_DAYS or fewer left."""
    cert, _ = load_cert(config)
    if cert is None or host not in names_of(cert):
        return True
    now = now or timeutil.clock()
    return ends(cert) - now <= dt.timedelta(days=RENEW_DAYS)


_ASKED = threading.Lock()


def asked_for(config, host, public=None, told=()):
    """{'host', 'since', 'keys', 'told'}: the public keys (SHA-256) this Machine asked certificates for this address with,
    so another's stands out (machine/app/cert_watch.py). public: one more, noted before the CA is asked, so a try cut
    off halfway never looks like someone else's. told: ones the owner now knows of, so not told again. A new address
    starts afresh; since: from when this is complete."""
    path = folder(config) / AI_CERTIFICATES_NAME
    with _ASKED:
        try:
            found = json.loads(path.read_text())
        except (OSError, ValueError):
            found = None
        if not isinstance(found, dict) or found.get('host') != host or not _whole(found):  # damaged: afresh, it never stops a renewal
            cert = load_cert(config)[0]
            kept = {'host': host, 'since': timeutil.stamp(), 'keys': [key_hash(cert.public_key())] if cert else [], 'told': []}
        else:
            kept = dict(found)
        if public:
            kept['keys'] = [*kept['keys'], key_hash(public)][-KEYS_KEPT:]
        if told:
            kept['told'] = [*kept['told'], *told][-KEYS_KEPT:]
        if kept != found:
            onboarding.write_private(path, json.dumps(kept))
        return kept


def _whole(found):
    try:
        since = dt.datetime.fromisoformat(found['since'])
        return since.tzinfo is not None and all(isinstance(found[k], list) and all(isinstance(v, str) for v in found[k]) for k in ('keys', 'told'))
    except (KeyError, TypeError, ValueError):
        return False


def key_hash(public):
    return hashlib.sha256(public.public_bytes(serialization.Encoding.DER, serialization.PublicFormat.SubjectPublicKeyInfo)).hexdigest()


def keep_cert(config, key, chain_pem):
    key_pem = key.private_bytes(serialization.Encoding.PEM, serialization.PrivateFormat.PKCS8, serialization.NoEncryption())
    onboarding.write_private(folder(config) / KEY_FILE, key_pem.decode())
    onboarding.write_private(folder(config) / CERT_FILE, chain_pem.decode() if isinstance(chain_pem, bytes) else chain_pem)


# ------------------------------------------------------------------ ACME (RFC 8555) with TLS-ALPN-01 (RFC 8737)


def new_key():
    return ec.generate_private_key(ec.SECP256R1())


def jwk(key):
    numbers = key.public_key().public_numbers()
    return {'crv': 'P-256', 'kty': 'EC', 'x': b64u(numbers.x.to_bytes(32, 'big')), 'y': b64u(numbers.y.to_bytes(32, 'big'))}


def thumbprint(key):
    return b64u(hashlib.sha256(json.dumps(jwk(key), sort_keys=True, separators=(',', ':')).encode()).digest())


def challenge_cert(host, key_authorization):
    """RFC 8737: a self-signed certificate for host with the critical acmeIdentifier extension holding the SHA-256 of
    the key authorization (DER OCTET STRING). (certificate, key)"""
    key = new_key()
    digest = hashlib.sha256(key_authorization.encode()).digest()
    now = timeutil.clock()
    name = x509.Name([x509.NameAttribute(NameOID.COMMON_NAME, host)])
    cert = (x509.CertificateBuilder().subject_name(name).issuer_name(name).public_key(key.public_key())
            .serial_number(x509.random_serial_number()).not_valid_before(now - dt.timedelta(minutes=5))
            .not_valid_after(now + dt.timedelta(days=1))
            .add_extension(x509.SubjectAlternativeName([x509.DNSName(host)]), critical=False)
            .add_extension(x509.UnrecognizedExtension(x509.ObjectIdentifier(OID_ACME_IDENTIFIER), b'\x04\x20' + digest), critical=True)
            .sign(key, hashes.SHA256()))
    return cert, key


class _NoRedirect(urllib.request.HTTPRedirectHandler):
    def redirect_request(self, req, fp, code, msg, headers, newurl):
        return None  # urllib then raises HTTPError with the 3xx code


NO_REDIRECTS = urllib.request.build_opener(_NoRedirect)


def origin(url):
    """(scheme, host, port) of an http(s) URL, else None."""
    try:
        link = urllib.parse.urlsplit(str(url or ''))
        port = link.port or {'https': 443, 'http': 80}.get(link.scheme)
    except ValueError:
        return None
    if link.scheme not in ('https', 'http') or not link.hostname:
        return None
    return link.scheme, link.hostname.lower(), port


class Acme:
    """One CA account: directory, nonces, signed requests (ES256, JWS with jwk until the account has its kid)."""

    def __init__(self, directory, key, kid=None, timeout=20):
        self.directory_url, self.key, self.kid, self.timeout = directory, key, kid, timeout
        self.dir, self.nonce = None, None

    def _open(self, method, url, data=None, headers=None):
        """Only the CA's own origin (scheme, host and port of its directory): the URLs in its answers (nonce, order,
        authorization, challenge, finalize, certificate) never send this Machine anywhere else, and a redirect is
        refused, not followed."""
        if origin(self.directory_url) is None or origin(url) != origin(self.directory_url):
            raise AcmeError('a URL outside the CA')
        request = urllib.request.Request(url, data=data, method=method, headers=headers or {})
        try:
            with NO_REDIRECTS.open(request, timeout=self.timeout) as response:
                return response.status, response.headers, response.read()
        except urllib.error.HTTPError as error:
            with error:
                if 300 <= error.code < 400:
                    raise AcmeError(f'redirect {error.code}') from None
                return error.code, error.headers, error.read()

    def directory(self):
        if self.dir is None:
            status, _, body = self._open('GET', self.directory_url)
            if status != 200:
                raise AcmeError(f'directory {status}')
            self.dir = json.loads(body)
        return self.dir

    def _nonce(self):
        if self.nonce:
            found, self.nonce = self.nonce, None
            return found
        _, headers, _ = self._open('HEAD', self.directory()['newNonce'])
        found = headers.get('Replay-Nonce')
        if not found:
            raise AcmeError('no nonce')
        return found

    def _sign(self, protected, payload):
        head = b64u(json.dumps(protected).encode())
        body = '' if payload is None else b64u(json.dumps(payload).encode())
        r, s = decode_dss_signature(self.key.sign(f'{head}.{body}'.encode(), ec.ECDSA(hashes.SHA256())))
        return {'protected': head, 'payload': body, 'signature': b64u(r.to_bytes(32, 'big') + s.to_bytes(32, 'big'))}

    def post(self, url, payload, use_jwk=False):
        """A signed POST (payload None: POST-as-GET). (status, headers, json or bytes); one retry on badNonce."""
        for attempt in (0, 1):
            protected = {'alg': 'ES256', 'nonce': self._nonce(), 'url': url}
            if use_jwk or not self.kid:
                protected['jwk'] = jwk(self.key)
            else:
                protected['kid'] = self.kid
            status, headers, body = self._open('POST', url, json.dumps(self._sign(protected, payload)).encode(),
                                               {'Content-Type': 'application/jose+json'})
            self.nonce = headers.get('Replay-Nonce') or None
            kind = headers.get('Content-Type', '')
            found = json.loads(body or b'{}') if 'json' in kind else body
            if status == 400 and isinstance(found, dict) and found.get('type', '').endswith(':badNonce') and not attempt:
                continue
            if status >= 400:
                detail = found.get('detail') if isinstance(found, dict) else ''
                limited = status == 429 or (isinstance(found, dict) and str(found.get('type', '')).endswith(':rateLimited'))
                raise AcmeError(f'{status} {str(detail)[:200]}', retry_after(headers.get('Retry-After')) if limited else None)
            return status, headers, found
        raise AcmeError('bad nonce')

    def account(self):
        """newAccount (finds the existing one too), with no contact: no email address of the owner's goes to the CA."""
        url = self.directory()['newAccount']
        _, headers, _ = self.post(url, {'termsOfServiceAgreed': True}, use_jwk=True)
        self.kid = headers.get('Location')
        if not self.kid:
            raise AcmeError('no account')
        return self.kid

    def poll(self, url, done, wait, tries=30):
        for _ in range(tries):
            _, headers, found = self.post(url, None)
            if found.get('status') in done:
                return found
            if found.get('status') == 'invalid':
                problem = (found.get('error') or {}).get('detail') or next(
                    ((c.get('error') or {}).get('detail') for c in found.get('challenges', []) if c.get('error')), '')
                raise AcmeError('invalid ' + str(problem)[:200])
            try:
                pause = min(max(int(headers.get('Retry-After') or 2), 1), 30)
            except ValueError:
                pause = 2
            wait(pause)
        raise AcmeError('took too long')

    def certificate(self, host, challenges, wait=time.sleep, asking=None):
        """An order for host, its TLS-ALPN-01 challenge answered through challenges (host -> context while it lasts),
        then finalize. (key, chain pem). asking: told the key before the CA is asked to sign it."""
        _, headers, order = self.post(self.directory()['newOrder'], {'identifiers': [{'type': 'dns', 'value': host}]})
        order_url = headers.get('Location')
        for authz_url in order.get('authorizations', []):
            _, _, authz = self.post(authz_url, None)
            if authz.get('status') == 'valid':
                continue
            found = next((c for c in authz.get('challenges', []) if c.get('type') == 'tls-alpn-01'), None)
            if not found:
                raise AcmeError('no tls-alpn-01 challenge')
            cert, key = challenge_cert(host, found['token'] + '.' + thumbprint(self.key))
            challenges[host] = context(cert, key, ALPN_ACME)
            try:
                self.post(found['url'], {})
                self.poll(authz_url, ('valid',), wait)
            finally:
                challenges.pop(host, None)
        key = new_key()
        if asking:
            asking(key.public_key())
        csr = (x509.CertificateSigningRequestBuilder().subject_name(x509.Name([x509.NameAttribute(NameOID.COMMON_NAME, host)]))
               .add_extension(x509.SubjectAlternativeName([x509.DNSName(host)]), critical=False).sign(key, hashes.SHA256()))
        self.post(order['finalize'], {'csr': b64u(csr.public_bytes(serialization.Encoding.DER))})
        order = self.poll(order_url, ('valid',), wait)
        _, _, chain = self.post(order['certificate'], None)
        if not isinstance(chain, bytes) or b'BEGIN CERTIFICATE' not in chain:
            raise AcmeError('no certificate')
        return key, chain


def accounts(config):
    path = folder(config) / ACCOUNT_FILE
    try:
        found = json.loads(path.read_text())
        return found if isinstance(found, dict) else {}
    except (OSError, ValueError):
        return {}


def obtain(config, host, challenges, ca=CA, wait=time.sleep):
    """A certificate for host from Let's Encrypt, kept 0600. Raises AcmeError (with retry_after on a rate limit)."""
    kept = accounts(config)
    try:
        saved = kept.get('letsencrypt') or {}
        key = serialization.load_pem_private_key(saved['key'].encode(), None) if saved.get('key') else new_key()
        client = Acme(ca, key, saved.get('kid'))
        if not client.kid:
            if client.directory().get('meta', {}).get('externalAccountRequired'):
                raise AcmeError('the CA wants an account binding')
            client.account()
            kept['letsencrypt'] = {'key': key.private_bytes(serialization.Encoding.PEM, serialization.PrivateFormat.PKCS8,
                                                            serialization.NoEncryption()).decode(), 'kid': client.kid}
            onboarding.write_private(folder(config) / ACCOUNT_FILE, json.dumps(kept))
        cert_key, chain = client.certificate(host, challenges, wait, lambda public: asked_for(config, host, public))
        keep_cert(config, cert_key, chain)
    except AcmeError:
        raise
    except (OSError, ValueError, KeyError) as error:
        raise AcmeError(type(error).__name__) from error
    LOG.info('mcp certificate ca=letsencrypt')
    return 'letsencrypt'


# ------------------------------------------------------------------ TLS here


def context_files(certfile, keyfile, alpn):
    """A server context for one certificate chain and its key (files), offering only alpn."""
    ctx = ssl.SSLContext(ssl.PROTOCOL_TLS_SERVER)
    ctx.minimum_version = ssl.TLSVersion.TLSv1_2
    ctx.load_cert_chain(certfile, keyfile)
    ctx.set_alpn_protocols([alpn])
    return ctx


def context(cert, key, alpn):
    """The same for a certificate and key in memory (the challenge's, made for one check): load_cert_chain reads
    files only, so a private temporary file holds them for that moment."""
    import os
    import tempfile
    pem = cert.public_bytes(serialization.Encoding.PEM) + key.private_bytes(
        serialization.Encoding.PEM, serialization.PrivateFormat.PKCS8, serialization.NoEncryption())
    fd, path = tempfile.mkstemp(prefix='tm-acme-', suffix='.pem')
    try:
        with os.fdopen(fd, 'wb') as handle:
            handle.write(pem)
        return context_files(path, path, alpn)
    finally:
        os.unlink(path)


def hello(data):
    """(server name, [alpn]) from a TLS ClientHello record; None while it is incomplete; ValueError when it is not one."""
    if len(data) < 5:
        return None
    if data[0] != 22:
        raise ValueError('not a TLS handshake')
    size = int.from_bytes(data[3:5], 'big')
    if len(data) < 5 + size:
        return None
    body = data[5:5 + size]
    if not body or body[0] != 1:
        raise ValueError('not a ClientHello')
    at = 4 + 2 + 32
    at += 1 + body[at]                                   # session id
    at += 2 + int.from_bytes(body[at:at + 2], 'big')     # cipher suites
    at += 1 + body[at]                                   # compression
    end = at + 2 + int.from_bytes(body[at:at + 2], 'big')
    at += 2
    name, alpn = None, []
    while at + 4 <= min(end, len(body)):
        kind, length = int.from_bytes(body[at:at + 2], 'big'), int.from_bytes(body[at + 2:at + 4], 'big')
        value = body[at + 4:at + 4 + length]
        if kind == 0 and len(value) > 5 and value[2] == 0:
            name = value[5:5 + int.from_bytes(value[3:5], 'big')].decode('ascii', 'replace').lower()
        elif kind == 16:
            i = 2
            while i < len(value):
                alpn.append(value[i + 1:i + 1 + value[i]].decode('ascii', 'replace'))
                i += 1 + value[i]
        at += 4 + length
    return name, alpn


class TLS:
    """TLS over a stream that already started: the bytes read so far go in first (MemoryBIO), then the socket."""

    def __init__(self, sock, ctx, first):
        self.sock, self.incoming, self.outgoing = sock, ssl.MemoryBIO(), ssl.MemoryBIO()
        self.incoming.write(first)
        self.obj = ctx.wrap_bio(self.incoming, self.outgoing, server_side=True)

    def _flush(self):
        data = self.outgoing.read()
        if data:
            self.sock.sendall(data)

    def _fill(self):
        data = self.sock.recv(65536)
        if data:
            self.incoming.write(data)
        else:
            self.incoming.write_eof()

    def _do(self, call):
        while True:
            try:
                found = call()
                self._flush()
                return found
            except ssl.SSLWantReadError:
                self._flush()
                self._fill()

    def handshake(self):
        self._do(self.obj.do_handshake)
        return self.obj.selected_alpn_protocol()

    def recv(self, size=65536):
        try:
            return self._do(lambda: self.obj.read(size))
        except (ssl.SSLZeroReturnError, ssl.SSLEOFError):
            return b''

    def sendall(self, data):
        self._do(lambda: self.obj.write(data))


def read_head(stream, buffer):
    """(request head bytes, rest) or (None, buffer) when the stream closed first."""
    while b'\r\n\r\n' not in buffer:
        if len(buffer) > HEAD_MAX:
            raise ValueError('head too big')
        data = stream.recv()
        if not data:
            return None, buffer
        buffer += data
    head, rest = buffer.split(b'\r\n\r\n', 1)
    return head, rest


def answer(stream, status, headers, data, close):
    reason = http.client.responses.get(status, '')
    lines = [f'HTTP/1.1 {status} {reason}'] + [f'{k}: {v}' for k, v in headers.items()]
    lines += [f'Content-Length: {len(data)}', 'X-Content-Type-Options: nosniff', 'Referrer-Policy: no-referrer',
              'Cache-Control: no-store' if 'Cache-Control' not in headers else '', 'Connection: ' + ('close' if close else 'keep-alive')]
    stream.sendall(('\r\n'.join(x for x in lines if x) + '\r\n\r\n').encode('latin-1') + data)


def allowed(method, path):
    """The public paths, and at this address only, the page that adds a passkey (machine/web/passkey.py) and the consent
    page for an owner who has one (machine/web/passkey_consent.py)."""
    return (method == 'GET' and path in ai_access.PUBLIC_GET) or (method == 'POST' and path in ai_access.PUBLIC_POST) \
        or passkey.allowed(method, path) or passkey_consent.allowed(method, path)


class BadRequest(ValueError):
    """A request body this server refuses: status is the answer (400, 413, 501), then the connection closes."""

    def __init__(self, status):
        super().__init__(status)
        self.status = status


def _more(stream, buffer):
    data = stream.recv()
    if not data:
        raise EOFError
    return buffer + data


def read_line(stream, buffer, limit):
    """(line without CRLF, rest). BadRequest(400) past limit bytes without one."""
    while b'\r\n' not in buffer:
        if len(buffer) > limit:
            raise BadRequest(400)
        buffer = _more(stream, buffer)
    line, rest = buffer.split(b'\r\n', 1)
    if len(line) > limit:
        raise BadRequest(400)
    return line, rest


def read_chunked(stream, buffer, cap):
    """(body, rest) for a chunked body (RFC 9112 7.1): hex sizes, extensions ignored, trailers read and dropped. Over
    cap is 413 as soon as a chunk size says so, before its data is read; anything malformed is 400."""
    body = b''
    while True:
        line, buffer = read_line(stream, buffer, CHUNK_LINE_MAX)
        size = line.split(b';', 1)[0].strip(b' \t')
        if not re.fullmatch(rb'[0-9A-Fa-f]{1,16}', size):
            raise BadRequest(400)
        size = int(size, 16)
        if size == 0:
            break
        if len(body) + size > cap:
            raise BadRequest(413)
        while len(buffer) < size + 2:
            buffer = _more(stream, buffer)
        if buffer[size:size + 2] != b'\r\n':
            raise BadRequest(400)
        body, buffer = body + buffer[:size], buffer[size + 2:]
    taken = 0
    while True:  # trailers, up to the empty line: read and dropped
        line, buffer = read_line(stream, buffer, HEAD_MAX)
        taken += len(line) + 2
        if taken > HEAD_MAX:
            raise BadRequest(400)
        if not line:
            return body, buffer


def read_body(stream, buffer, headers, cap):
    """(body, rest) by Content-Length or chunked. Both at once is 400 (request smuggling), another coding 501."""
    codings = [c.strip().lower() for v in headers.get_all('Transfer-Encoding') or [] for c in v.split(',')]
    lengths = headers.get_all('Content-Length') or []
    if codings and lengths:
        raise BadRequest(400)
    if codings:
        if codings != ['chunked']:
            raise BadRequest(501)
        return read_chunked(stream, buffer, cap)
    if len(lengths) > 1 or (lengths and not re.fullmatch(r'[0-9]{1,12}', lengths[0].strip())):
        raise BadRequest(400)
    length = int(lengths[0]) if lengths else 0
    if length > cap:
        raise BadRequest(413)
    while len(buffer) < length:
        buffer = _more(stream, buffer)
    return buffer[:length], buffer[length:]


def serve_http(stream, handle):
    """HTTP/1.1 on the TLS stream, keep-alive, Content-Length or chunked bodies. handle(method, path, headers, body)
    gives (status, headers, bytes) for the public paths; anything else is 404 here, before it reaches the App."""
    buffer = b''
    for _ in range(REQUESTS):
        head, buffer = read_head(stream, buffer)
        if head is None:
            return
        line, _, rest = head.partition(b'\r\n')
        parts = line.decode('latin-1').split(' ')
        if len(parts) != 3 or not parts[2].startswith('HTTP/1.'):
            return answer(stream, 400, {}, b'', True)
        method, target = parts[0], parts[1]
        headers = http.client.parse_headers(io.BytesIO(rest + b'\r\n\r\n'))
        close = (headers.get('Connection') or '').lower() == 'close' or parts[2] == 'HTTP/1.0'
        try:
            body, buffer = read_body(stream, buffer, headers, ai_access.BODY_MAX)
        except BadRequest as error:
            return answer(stream, error.status, {}, b'', True)
        except EOFError:
            return
        path = urllib.parse.urlsplit(target).path
        if not allowed(method, path):
            answer(stream, 404, {'Content-Type': 'application/json'}, b'{"error":"Not found"}', close)
        else:
            query = urllib.parse.urlsplit(target).query if method == 'GET' and path == ai_access.AUTHORIZE else ''
            status, out, data = handle(method, path + ('?' + query if query else ''), headers, body)  # only the consent page reads one
            answer(stream, status, out, data, close)
        if close:
            return


def serve(sock, first, host, handle, challenges, cert_context, timeout=IDLE):
    """One AI connection on sock (its first bytes in first): TLS here, then HTTP. Only host is answered."""
    sock.settimeout(STREAM_FIRST)
    data = first
    while (found := hello(data)) is None:
        more = sock.recv(65536)
        if not more:
            return
        data += more
    name, alpn = found
    if name != host:
        return  # not this Machine's name: no certificate for it
    if ALPN_ACME in alpn:
        ctx = challenges.get(host)
        if ctx:
            try:
                TLS(sock, ctx, data).handshake()  # the CA looks at the certificate only, then hangs up
            except (OSError, ssl.SSLError):
                pass
        return
    ctx = cert_context()
    if ctx is None:
        return
    sock.settimeout(timeout)
    stream = TLS(sock, ctx, data)
    stream.handshake()
    serve_http(stream, handle)


# ------------------------------------------------------------------ the loop


def _request(url, token, timeout):
    request = urllib.request.Request(url, headers={'Authorization': 'Bearer ' + token})
    try:
        with urllib.request.urlopen(request, timeout=timeout) as response:
            return json.loads(response.read() or b'{}')
    except urllib.error.HTTPError as error:
        with error:
            if error.code in (401, 403):
                raise Refused(str(error.code)) from None
            raise OSError(f'mcp-wait {error.code}') from None


def open_stream(base, token, conn_id, timeout=STREAM_FIRST):
    """The announced connection: (socket, bytes already read after the 101). Raises Refused on 401."""
    link = urllib.parse.urlsplit(base)
    port = link.port or (443 if link.scheme == 'https' else 80)
    sock = socket.create_connection((link.hostname, port), timeout=timeout)
    try:
        if link.scheme == 'https':
            sock = ssl.create_default_context().wrap_socket(sock, server_hostname=link.hostname)
        request = (f'GET /api/fleet/mcp-stream/{conn_id} HTTP/1.1\r\nHost: {link.hostname}\r\n'
                   f'Authorization: Bearer {token}\r\nConnection: Upgrade\r\nUpgrade: {UPGRADE}\r\n\r\n')
        sock.sendall(request.encode())
        buffer = b''
        while b'\r\n\r\n' not in buffer:
            data = sock.recv(4096)
            if not data or len(buffer) > HEAD_MAX:
                raise OSError('stream not opened')
            buffer += data
        head, rest = buffer.split(b'\r\n\r\n', 1)
        status = head.split(b' ', 2)[1] if head.count(b' ') else b''
        if status in (b'401', b'403'):
            raise Refused(status.decode())
        if status != b'101':
            raise OSError('stream ' + status.decode('latin-1')[:3])
        return sock, rest
    except BaseException:
        sock.close()
        raise


class Reach:
    """The dial-back loop and the certificate for one self-hosted Machine. app gives: name() (the account's name, or
    None), token() (the device token, or None), handle(method, path, headers, body, host)."""

    def __init__(self, config, app, base=CLOUD, ca=CA, wait=None):
        self.config, self.app, self.base, self.ca = config, app, base, ca
        self.challenges, self.state, self.failures, self.next_try = {}, 'getting', 0, 0.0
        self.wait, self.away = wait, 0
        self.cert_lock, self.ctx, self.ctx_for = threading.Lock(), None, None
        # The ids being dialed now: the next mcp-wait can list one again before its stream is attached, and a second
        # dial for it only gets "gone" (logged as "stream not opened").
        self.dialing, self.dialing_lock = set(), threading.Lock()

    def host(self):
        name = self.app.name()
        return f'{name}.mcp.themachine.computer' if name else None

    def cert_context(self):
        if load_cert(self.config)[0] is None:
            return None
        stamp = (folder(self.config) / CERT_FILE).stat().st_mtime
        if self.ctx_for != stamp:
            self.ctx = context_files(folder(self.config) / CERT_FILE, folder(self.config) / KEY_FILE, 'http/1.1')
            self.ctx_for = stamp
        return self.ctx

    def certify(self, host):
        """Gets or renews the certificate in the background, at most one at a time, with backoff after failures."""
        if not needs_cert(self.config, host):
            self.state = 'ready'
            return
        if time.monotonic() < self.next_try:
            return
        if not self.cert_lock.acquire(blocking=False):
            return

        def work():
            try:
                obtain(self.config, host, self.challenges, self.ca, **({'wait': self.wait} if self.wait else {}))
                self.state, self.failures, self.next_try = 'ready', 0, 0.0
            except Exception as error:  # noqa: BLE001 - tried again after the backoff
                self.failures += 1
                pause = backoff(self.failures, getattr(error, 'retry_after', None))
                LOG.warning('mcp certificate failed error=%s retry_in=%ds', type(error).__name__, pause)
                self.state, self.next_try = 'failed', time.monotonic() + pause
            finally:
                self.cert_lock.release()
        if load_cert(self.config)[0] is None:
            self.state = 'getting'
        threading.Thread(target=work, name='mcp-cert', daemon=True).start()

    def claim(self, conn_id):
        with self.dialing_lock:
            if conn_id in self.dialing:
                return False
            self.dialing.add(conn_id)
            return True

    def connection(self, conn_id, host, token):
        try:
            sock, first = open_stream(self.base, token, conn_id)
        except (Refused, OSError) as error:
            LOG.info('mcp stream not opened error=%s', type(error).__name__)
            return
        finally:
            with self.dialing_lock:
                self.dialing.discard(conn_id)
        try:
            serve(sock, first, host, lambda m, p, h, b: self.app.handle(m, p, h, b, host), self.challenges, self.cert_context)
        except (OSError, ValueError, ssl.SSLError) as error:
            LOG.info('mcp connection ended error=%s', type(error).__name__)
        finally:
            try:
                sock.close()
            except OSError:
                pass

    def run(self, stop):
        """Until stop, or the account refuses the token. A round that fails in a way nobody expected never ends the
        loop (the address would stay dead until a restart, with Settings still saying it's ready or on its way): it is
        logged, Settings says the address isn't ready, and the next round comes after a pause (within the hour)."""
        failed = 0
        while not stop.is_set():
            try:
                self.round(stop)
                failed = 0
            except Refused:
                LOG.warning('mcp reach stopped: the account refused this Machine')
                self.state = 'refused'
                return
            except Exception as error:  # noqa: BLE001 - reported (FaultLog), and tried again
                loop_failed(LOG, 'mcp reach', error)
                self.state, failed = 'failed', failed + 1
                stop.wait(min(60 * 2 ** (failed - 1), ROUND_MAX))

    def round(self, stop):
        """One wait for connections. Waits a minute while there is no name yet, and longer each time the account is away."""
        host, token = self.host(), self.app.token()
        if not host or not token:
            stop.wait(60)
            return
        self.certify(host)
        try:
            found = _request(f'{self.base}/api/fleet/mcp-wait?wait={WAIT}', token, WAIT + 15)
            self.away = 0
        except (OSError, ValueError) as error:
            self.away = min(self.away + 1, 6)
            LOG.info('mcp wait away error=%s', type(error).__name__)
            stop.wait(5 * 2 ** self.away)
            return
        for conn_id in (found.get('conns') or [])[:20]:
            if isinstance(conn_id, str) and re.fullmatch(r'[0-9a-f]{16,64}', conn_id) and self.claim(conn_id):
                threading.Thread(target=self.connection, args=(conn_id, host, token), name='mcp-conn', daemon=True).start()
