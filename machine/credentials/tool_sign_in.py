"""The Machine's own sign-ins to the owner's tool servers (mcp.servers in OpenClaw's settings with `auth: "oauth"`), for a Machine that
doesn't use OpenClaw: OpenClaw keeps and renews its own there, and a renewal works once, so two programs never share one.

The way in is the one of the Model Context Protocol (https://modelcontextprotocol.io/specification/2025-06-18/basic/authorization): the
server says who signs people in for it, The Machine registers itself there as a new program, and the owner agrees on that page. As with ChatGPT
(own_chatgpt.py) the browser of the Machine's own computer comes back to 127.0.0.1. Any other comes back to the dashboard's own https
address (`home`), or the sign-in doesn't start: nobody ever pastes an address (tests/test_sign_in_returns.py).

Kept in the sign-in service's sealed vault under a key of its own, OWN. No token is ever in a log, an error, a status or an address. One
renewal at a time across processes, and the new pair is on disk before anything uses it."""
from __future__ import annotations

import base64
import contextlib
import hashlib
import hmac
import json
import logging
import re
import secrets
import threading
import time
import urllib.error
import urllib.parse
import urllib.request

from machine.credentials import own_chatgpt
from machine.credentials.vault import VaultError

OWN, LOCK = 'tool_sign_ins', 'tool-sign-ins.lock'  # its key in the vault's document, and its lock
NAME = 'The Machine'
HOME = 'tool-sign-in'  # under the dashboard's own address (machine/web/handler.py)
MARGIN = 90       # seconds an access token must still be good for
AGAIN = 60        # and between two tries to renew one, when the server doesn't answer
USUAL = 3600      # how long one lasts where the server doesn't say
MAX_ANSWER = 200_000
LOOPBACK = ('127.0.0.1', 'localhost', '::1')
ENDED = {'invalid_grant', 'invalid_client', 'unauthorized_client'}


class Refused(Exception):
    """Its text is a code, never a value."""


# ------------------------------------------------------------------ talking to the server and to who signs in for it

def safe(url, hosts=()):
    """An address a key may go to: https, or this computer. hosts: only these and what is under them, for a service whose own are known."""
    try:
        parts = urllib.parse.urlsplit(str(url or ''))
        host = parts.hostname or ''
        if hosts and not (re.fullmatch(r'[a-z0-9.-]+', host) and any(host == h or host.endswith('.' + h) for h in hosts)):
            return False
        return bool(host) and not parts.username and (parts.scheme == 'https' or parts.scheme == 'http' and host in LOOPBACK)
    except ValueError:
        return False


def ask(url, form=None, body=None, headers=None, opener=None, hosts=()):
    """(status, answer, headers) of one call, never redirected. answer: {} when it isn't an object. Raises Refused."""
    if not safe(url, hosts):
        raise Refused('address')
    data = urllib.parse.urlencode(form).encode() if form is not None else json.dumps(body).encode() if body is not None else None
    kind = {'Content-Type': 'application/x-www-form-urlencoded' if form is not None else 'application/json'} if data else {}
    call = urllib.request.Request(url, data=data, headers={'Accept': 'application/json', 'User-Agent': 'the-machine', **kind, **(headers or {})})
    try:
        with (opener or own_chatgpt.send)(call, timeout=own_chatgpt.TIMEOUT) as response:
            status, raw, head = response.status, response.read(MAX_ANSWER), response.headers
    except urllib.error.HTTPError as error:
        with error:
            status, head = error.code, error.headers
            try:
                raw = error.read(MAX_ANSWER)
            except OSError:
                raw = b''
    except (urllib.error.URLError, OSError):
        raise Refused('unreachable') from None
    try:
        answer = json.loads(raw or b'{}')
    except ValueError:
        answer = {}
    return status, answer if isinstance(answer, dict) else {}, head


def known(base, name, path=''):
    """A well-known address on `base`'s host."""
    parts = urllib.parse.urlsplit(base)
    return f'{parts.scheme}://{parts.netloc}/.well-known/{name}{path.rstrip("/")}'


def first(urls, wants, opener=None, hosts=()):
    """The first of these documents that has `wants`; {} when none has."""
    for url in dict.fromkeys(urls):
        try:
            status, answer, _ = ask(url, opener=opener, hosts=hosts)
        except Refused as refused:
            if str(refused) == 'unreachable':
                raise
            continue
        if status == 200 and answer.get(wants):
            return answer
    return {}


def found(url, opener=None, hosts=()):
    """Who signs people in for this server: {'authorize', 'token', 'register', 'issuer', 'resource', 'scope'}. hosts: as safe's, for every one of them."""
    path = urllib.parse.urlsplit(url).path
    _, _, head = ask(url, body={'jsonrpc': '2.0', 'id': 1, 'method': 'ping'}, headers={'Accept': 'application/json, text/event-stream'}, opener=opener, hosts=hosts)
    said = dict(re.findall(r'\b(\w{1,60})="([^"]*)"', (head.get('WWW-Authenticate') or '')[:8000]))
    about = first([u for u in (said.get('resource_metadata'), known(url, 'oauth-protected-resource', path), known(url, 'oauth-protected-resource')) if u],
                  'authorization_servers', opener, hosts)
    if about.get('resource') and not covers(about['resource'], url):
        raise Refused('address')  # a sign-in for another address than this one
    servers = about.get('authorization_servers')
    issuer = servers[0] if isinstance(servers, list) and servers and isinstance(servers[0], str) else '{0.scheme}://{0.netloc}'.format(urllib.parse.urlsplit(url))
    if not safe(issuer, hosts):
        raise Refused('address')
    under = urllib.parse.urlsplit(issuer).path.rstrip('/')
    ways = first([known(issuer, 'oauth-authorization-server', under), known(issuer, 'openid-configuration', under), issuer.rstrip('/') + '/.well-known/openid-configuration'],
                 'token_endpoint', opener, hosts)
    methods = ways.get('code_challenge_methods_supported')
    if not ways or not safe(ways.get('authorization_endpoint')) or not safe(ways.get('token_endpoint')) or isinstance(methods, list) and 'S256' not in methods:
        raise Refused('not_offered')
    if hosts and not all(safe(ways[k], hosts) for k in ('authorization_endpoint', 'token_endpoint', 'registration_endpoint') if ways.get(k)):
        raise Refused('address')
    named = ways.get('issuer') if isinstance(ways.get('issuer'), str) else issuer
    if [urllib.parse.urlsplit(named)[i] for i in (0, 1)] != [urllib.parse.urlsplit(issuer)[i] for i in (0, 1)]:
        raise Refused('address')  # another site's; the same site with its sign-in under a path of its own is common
    scopes = about.get('scopes_supported')
    return {'authorize': ways['authorization_endpoint'], 'token': ways['token_endpoint'], 'register': ways.get('registration_endpoint'), 'issuer': named,
            'names_issuer': ways.get('authorization_response_iss_parameter_supported') is True, 'resource': about.get('resource') or url.partition('#')[0],
            'scope': said.get('scope') or ' '.join(s for s in scopes if isinstance(s, str)) if isinstance(scopes, list) or said.get('scope') else ''}


def covers(resource, url):
    """Whether what a server calls itself is this address, or the part of its host that this address is in."""
    try:
        mine, its = urllib.parse.urlsplit(url), urllib.parse.urlsplit(str(resource))
        return (its.scheme, its.netloc.lower()) == (mine.scheme, mine.netloc.lower()) and (mine.path.rstrip('/') + '/').startswith(its.path.rstrip('/') + '/')
    except ValueError:
        return False


def register(ways, redirect, opener=None, hosts=()):
    """This program made known there: (client id, its secret or '')."""
    if not ways['register']:
        raise Refused('no_registration')
    status, answer, _ = ask(ways['register'], body={'client_name': NAME, 'redirect_uris': [redirect], 'grant_types': ['authorization_code', 'refresh_token'],
                                                    'response_types': ['code'], 'application_type': 'web' if redirect.startswith('https:') else 'native', 'token_endpoint_auth_method': 'none'}, opener=opener, hosts=hosts)
    if status not in (200, 201) or not isinstance(answer.get('client_id'), str):
        said = answer.get('error') if re.fullmatch('[a-z_]{1,40}', str(answer.get('error'))) else '-'
        logging.getLogger('personal-assistant').info('sign-in registration refused by its server back=%s status=%s error=%s', 'dashboard' if redirect.startswith('https:') else 'device', status, said)
        raise Refused('unreachable' if status >= 500 or status == 429 else 'no_registration')
    secret = answer.get('client_secret') if answer.get('token_endpoint_auth_method') != 'none' else ''
    return answer['client_id'], secret if isinstance(secret, str) else ''


def tokens(record, form, opener=None, now=time.time, hosts=()):
    """`record` with a new pair. Raises Refused: 'ended' when the owner has to sign in again."""
    if record.get('secret'):
        form = {**form, 'client_secret': record['secret']}
    status, answer, _ = ask(record['token'], form={**form, 'client_id': record['client_id'], 'resource': record['resource']}, opener=opener, hosts=hosts)
    if status >= 500 or status == 429:
        raise Refused('unreachable')
    if status != 200:
        said = answer.get('error') if re.fullmatch('[a-z_]{1,40}', str(answer.get('error'))) else '-'
        logging.getLogger('personal-assistant').info('sign-in refused by its server grant=%s status=%s error=%s', form.get('grant_type'), status, said)
        raise Refused('ended' if answer.get('error') in ENDED else 'refused')  # only when it says so: a gate in between can answer 401 too
    access, life = answer.get('access_token'), answer.get('expires_in')
    if not isinstance(access, str) or not access or re.search(r'[\r\n]', access) or str(answer.get('token_type') or 'bearer').lower() != 'bearer':
        raise Refused('refused')
    renew = answer.get('refresh_token') or record.get('refresh_token')
    life = life if isinstance(life, (int, float)) and life > 0 else USUAL if renew else None
    return {**record, 'access_token': access, 'refresh_token': renew, 'expires_at': int(now() + life) if life else None, 'state': 'ok', 'retry_at': 0}


# ------------------------------------------------------------------ what is kept

def _records(store):
    kept = store.read().get(OWN)
    return dict(kept) if isinstance(kept, dict) else {}


def _save(store, name, record):
    with store.locked():
        doc = store.read()
        kept = {**(doc.get(OWN) or {}), name: record}
        doc[OWN] = {k: v for k, v in kept.items() if v}
        store.write(doc)


def title(config, name):
    """What the owner calls the account behind a tool server (`tool_server_names`), or ''."""
    named = (config or {}).get('tool_server_names')
    called = named.get(name) if isinstance(named, dict) else None
    return ' '.join(called.split())[:60] if isinstance(called, str) else ''


def record_of(config, name, url):
    """The sign-in kept for this server at this address; {} when there is none. Raises VaultError."""
    store = own_chatgpt.vault(config)
    record = _records(store).get(name) or {}
    return record if record.get('url') == url else {}


def status(config, servers):
    """{name: 'ok', 'ended' or 'none'} of these servers ({name: address})."""
    try:
        kept = _records(own_chatgpt.vault(config))
    except (VaultError, OSError):
        kept = {}
    return {name: (kept.get(name) or {}).get('state', 'none') if (kept.get(name) or {}).get('url') == url else 'none' for name, url in servers.items()}


def access(config, name, url, rejected=None, opener=None, now=time.time, hosts=()):
    """The key for one request, renewed when it is near its end or is the one the server just turned down. hosts: as safe's, where it is renewed.
    Raises Refused: 'none', 'ended', 'unreachable' or 'not_saved'."""
    try:
        record = record_of(config, name, url)
        if _good(record, rejected, now()):
            return record['access_token']
        store = own_chatgpt.vault(config)
        with store.locked(name=LOCK):
            record = record_of(config, name, url)  # who waited gets the other's
            if _good(record, rejected, now()):
                return record['access_token']
            if not record:
                raise Refused('none')
            if record.get('state') != 'ok' or not record.get('refresh_token') or hosts and not safe(record.get('token'), hosts):
                _save(store, name, {**record, 'state': 'ended'})
                raise Refused('ended')
            if now() < record.get('retry_at', 0):
                raise Refused('unreachable')
            _save(store, name, {**record, 'retry_at': int(now()) + AGAIN})  # the vault takes a write now, so the new pair will be kept
            try:
                fresh = tokens(record, {'grant_type': 'refresh_token', 'refresh_token': record['refresh_token']}, opener, now, hosts)
            except Refused as refused:
                if str(refused) == 'ended':
                    _save(store, name, {**record, 'state': 'ended', 'access_token': None, 'refresh_token': None})
                raise
            _save(store, name, fresh)
            return fresh['access_token']
    except (VaultError, OSError):
        raise Refused('not_saved') from None


def _good(record, rejected, at):
    ends = record.get('expires_at')
    return record.get('state') == 'ok' and bool(record.get('access_token')) and record['access_token'] != rejected and (not ends or ends - at > MARGIN)


def forget(config, name):
    """Signed out here. The server isn't told: many have no way to."""
    store = own_chatgpt.vault(config)
    with store.locked(name=LOCK):
        _save(store, name, None)


def tidy(config, start, used):
    """Forgets the sign-ins whose name begins with `start` and that nothing uses: of a setup that didn't finish, or replaced since."""
    store = own_chatgpt.vault(config)
    with store.locked(name=LOCK):
        for name in [n for n in _records(store) if n.startswith(start) and n not in used]:
            _save(store, name, None)


class Attempt:
    """One sign-in: `url` is what the owner's browser opens, `outcome` how it ended. The one before stays until this one is whole.
    home: the dashboard's own https address for it (HOME), where the tool's page sends the browser back. Without one the browser has to be on
    this computer: it is heard here, or by the caller when `heard` (google_step.Back). away: the browser is on another device.
    Raises Refused 'no_return' when the page can't come back by itself.
    keep: a name to keep this Machine's registration there under, for the next attempt (with home or heard, whose address stays the same).
    hosts: as safe's, for every address this sign-in uses there."""

    def __init__(self, config, name, url, given=None, away=False, opener=None, now=time.time, home='', keep='', hosts=(), heard=False):
        if away and not home and not heard:
            raise Refused('no_return')
        self.hosts, self.config, self.name, self.at, self.opener, self.now = hosts, config, name, url, opener, now
        self.outcome, self.done, self.taking = None, threading.Event(), threading.Lock()
        self.state, self.verifier = secrets.token_urlsafe(32), secrets.token_urlsafe(48)
        self.ways = found(url, opener, hosts)
        known = record_of(config, keep, url) if keep else {}
        known = known if known.get('token') == self.ways['token'] else {}
        back = known.get('redirect', '')
        known = known if (back == home if home else back.startswith('http:')) else {}  # else one for another address to come back to
        self.home, self.client = home, tuple(known['client']) if known else None
        if home and not known:
            try:
                self.client = register(self.ways, home, opener, hosts)
            except Refused as refused:
                logging.getLogger('personal-assistant').info('sign-in can not come back to the dashboard why=%s', refused)
                raise Refused('no_return') if str(refused) == 'no_registration' else refused from None
        self.server = None if heard or home else own_chatgpt._Listener(('127.0.0.1', 0), own_chatgpt._Callback)
        self.redirect = home or known.get('redirect') or f'http://127.0.0.1:{secrets.choice(own_chatgpt.PORTS) if heard else self.server.server_address[1]}{own_chatgpt.CALLBACK}'
        try:
            own = given if isinstance(given, dict) else {}
            # a client the owner set up there by hand only where new ones can't make themselves known: it was made for OpenClaw
            self.client = self.client or register(self.ways, self.redirect, opener, hosts) if self.ways['register'] or not own.get('clientId') else (own['clientId'], str(own.get('clientSecret') or ''))
        except Refused:
            if self.server:
                self.server.server_close()
            raise
        if keep and not known:
            store = own_chatgpt.vault(config)
            with store.locked(name=LOCK):
                _save(store, keep, {'url': url, 'redirect': self.redirect, 'client': list(self.client), 'token': self.ways['token']})
        scope = str(own.get('scope') or self.ways['scope'])
        challenge = base64.urlsafe_b64encode(hashlib.sha256(self.verifier.encode()).digest()).decode().rstrip('=')
        parts = urllib.parse.urlsplit(self.ways['authorize'])
        self.url = parts._replace(query=urllib.parse.urlencode([*urllib.parse.parse_qsl(parts.query), *{
            'response_type': 'code', 'client_id': self.client[0], 'redirect_uri': self.redirect, 'state': self.state, 'code_challenge': challenge,
            'code_challenge_method': 'S256', 'resource': self.ways['resource'], **({'scope': scope} if scope else {}),
            **({'prompt': 'consent'} if 'offline_access' in scope.split() else {})}.items()])).geturl()  # OpenID Connect gives no renewal without that question
        if self.server:
            self.server.attempt = self
            threading.Thread(target=self.server.serve_forever, kwargs={'poll_interval': 0.2}, name='tool-sign-in', daemon=True).start()
        self.timer = threading.Timer(own_chatgpt.WAIT, self.end, args=('expired',))
        self.timer.daemon = True
        self.timer.start()

    def answered(self, query):
        """The browser is back. False when it isn't this attempt's answer (it goes on waiting), else True once it ended."""
        given = {name: values[0] for name, values in urllib.parse.parse_qs(query).items()}
        if not hmac.compare_digest(given.get('state', '').encode(), self.state.encode()):
            return False
        with self.taking:
            if not self.done.is_set():
                try:
                    self._keep(given)
                    outcome = 'signed_in'
                except Refused as refused:
                    outcome = str(refused)
                except (VaultError, OSError):
                    outcome = 'not_saved'
                except Exception:  # noqa: BLE001 - whatever it is, the attempt ends and says so; the error may hold a secret
                    outcome = 'refused'
                self.outcome = outcome
                self.done.set()
                threading.Thread(target=self._close, name='tool-sign-in-end', daemon=True).start()
        return True

    def _keep(self, given):
        if given.get('error') or not given.get('code'):
            raise Refused('declined' if given.get('error') == 'access_denied' else 'refused')
        if given.get('iss', self.ways['issuer'] if not self.ways['names_issuer'] else '').rstrip('/') != self.ways['issuer'].rstrip('/'):
            raise Refused('refused')  # another one's answer
        record = {'url': self.at, 'client_id': self.client[0], 'secret': self.client[1], 'token': self.ways['token'], 'resource': self.ways['resource'], 'signed_in_at': int(self.now())}
        record = tokens(record, {'grant_type': 'authorization_code', 'code': given['code'], 'code_verifier': self.verifier, 'redirect_uri': self.redirect}, self.opener, self.now, self.hosts)
        store = own_chatgpt.vault(self.config)
        with store.locked(name=LOCK):
            _save(store, self.name, record)

    def end(self, why='canceled'):
        with self.taking:
            if self.done.is_set():
                return
            self.outcome = why
            self.done.set()
        self._close()

    def _close(self):
        self.timer.cancel()
        if self.server:
            if self.outcome not in ('canceled', 'expired'):
                self.server.told.wait(2)  # the browser hears the end before the listener goes
            self.server.shutdown()
            self.server.server_close()
