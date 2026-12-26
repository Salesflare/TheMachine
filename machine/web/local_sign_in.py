"""The dashboard on this computer itself, http://127.0.0.1:<port>, without Tailscale (docs/architecture.md, "On this
computer"). `assistant open` asks the service for a link that works once, for two minutes; the browser that opens it gets
a session cookie of its own. Nothing else signs in here: a login header or a proxy's request never counts at this address.

By number, never `localhost`: a browser tries ::1 for that name first, where another account on this computer could
answer in the Machine's name. http://localhost:<port> only forwards here.

Only digests are kept: the links in memory, the sessions in data/local-sessions.json (0600, in no export). A session
lasts 30 days after its last use. Where the system can tell (Linux, local_caller.py), connections of other accounts on
this computer are refused too. Not on WSL, where the browser is on Windows. Never on a hosted Machine."""
import contextlib
import hashlib
import html
import json
import os
import secrets
import socket
import threading
import time
import urllib.parse
from pathlib import Path

from machine import ai_access
from machine import i18n
from machine import locale_prefs
from machine.setup import service
from machine.config import LOCAL_SESSIONS_NAME
from machine.credentials import vault
from machine.sources import gateway

OPEN, LINK, SIGN_OUT = '/open', '/local/link', '/local/sign-out'  # the link's page; the CLI's two, with the service's token
COOKIE = 'tm_local'
LINK_SECONDS = 120
SESSION_SECONDS = 30 * 86400
RENEW_SECONDS = 86400  # a session's last use is written down, and its cookie sent again, once a day
KEPT = 10  # sessions and open links at most; the oldest go
FORWARDED = ('Forwarded', 'X-Forwarded-For', 'X-Forwarded-Host', 'X-Forwarded-Proto', 'X-Real-IP', 'Via', 'Tailscale-User-Login',
             'X-Tailnet-Client')  # a proxy passed it on: not a browser on this computer
PAGE = '''<!doctype html><html lang="{lang}"><meta charset="utf-8"><meta name="viewport" content="width=device-width">
<meta name="color-scheme" content="light dark"><title>The Machine</title>
<style>body{{font:16px/1.5 system-ui;max-width:32em;margin:3em auto;padding:0 16px}}h1{{font-size:24px;margin:0 0 12px}}
p{{margin:0 0 12px}}.run{{display:flex;align-items:center;gap:12px}}code{{font:16px ui-monospace,monospace}}
button{{font:inherit;padding:6px 14px;border:1px solid GrayText;border-radius:8px;background:none;color:inherit;cursor:pointer}}</style>
<body data-go="{go}"><main hidden><h1>{title}</h1><p id="how">{how}</p><p id="old" hidden>{old}</p>
<p class="run"><code translate="no">assistant open</code><button type="button">{copy}</button></p></main>
<script>
const go=document.body.dataset.go,secret=location.hash.slice(1),show=old=>{{how.hidden=old;document.getElementById('old').hidden=!old;document.querySelector('main').hidden=false}};
document.querySelector('button').onclick=e=>navigator.clipboard.writeText('assistant open').then(()=>{{e.target.textContent={copied}}});
if(secret){{history.replaceState(null,'','open');fetch('open',{{method:'POST',headers:{{'Content-Type':'application/json'}},body:JSON.stringify({{secret}})}})
 .then(r=>r.ok?location.replace('./'):show(true),()=>show(true))}}
else if(go)location.replace(go);else show(false);
</script></body></html>'''


def digest(text):
    return hashlib.sha256(text.encode()).hexdigest()


class LocalSignIn:
    def __init__(self, config):
        self.on = not gateway.hosted(config)
        self.path = Path(config['database']).expanduser().parent / LOCAL_SESSIONS_NAME if config.get('database') else None
        self.windows_browser = service.wsl()
        self.lock, self.links, self.sessions, self.screens = threading.Lock(), {}, {}, set()
        try:
            kept = json.loads(self.path.read_text()) if self.path else {}
            self.sessions = {k: v for k, v in kept.items() if isinstance(v, (int, float))}
        except (OSError, ValueError, AttributeError):
            pass  # none yet, or unreadable: sign in again

    def _save(self):
        if self.path:
            vault.write_private(self.path, json.dumps(self.sessions).encode())

    def _add(self, found, value):
        """One more secret among these: the secret itself; only its digest stays here."""
        secret = secrets.token_urlsafe(32)
        while len(found) >= KEPT:
            found.pop(min(found, key=found.get))
        found[digest(secret)] = value
        return secret

    def link(self):
        with self.lock:
            return self._add(self.links, time.monotonic() + LINK_SECONDS)

    def enter(self, secret):
        """A new session for a link's secret, which then works no more; None for a used, old or made-up one."""
        with self.lock:
            until = self.links.pop(digest(secret), None)
            if until is None or until < time.monotonic():
                return None
            session = self._add(self.sessions, int(time.time()))
            self._save()
            return session

    def session(self, headers):
        """The session a request's cookie names, while it lasts; None without one."""
        for part in (headers.get('Cookie') or '').split(';'):
            name, _, value = part.strip().partition('=')
            if name == COOKIE and time.time() - self.sessions.get(digest(value), 0) < SESSION_SECONDS:
                return value
        return None

    def renew(self, session):
        """Writes a session's use down once a day: whether its cookie should go out again."""
        with self.lock:
            key = digest(session)
            if key not in self.sessions or time.time() - self.sessions[key] < RENEW_SECONDS:
                return False
            self.sessions[key] = int(time.time())
            self._save()
            return True

    def sign_out(self):
        with self.lock:
            self.links, self.sessions = {}, {}
            self._save()
            for connection in self.screens:
                with contextlib.suppress(OSError):
                    connection.shutdown(socket.SHUT_RDWR)

    @contextlib.contextmanager
    def screen(self, headers, connection):
        """While this session looks at the Machine's browser (browser_viewer.bridge): signing out ends that too."""
        with self.lock:
            if self.session(headers) is None:
                raise ValueError  # signed out since
            self.screens.add(connection)
        try:
            yield
        finally:
            with self.lock:
                self.screens.discard(connection)

    def from_here(self, headers, caller):
        """Whether a request comes straight from this account's own browser here, and not through another page."""
        return (not any(name in headers for name in FORWARDED) and headers.get('Sec-Fetch-Site') in (None, 'none', 'same-origin')
                and (caller is None or self.windows_browser or caller in (0, getattr(os, 'getuid', int)())))

    def signed_in(self, headers, caller):
        return self.from_here(headers, caller) and self.session(headers) is not None


def cookie(session):
    return f'{COOKIE}={session}; Path=/; Max-Age={SESSION_SECONDS}; HttpOnly; SameSite=Strict'


def page(go=''):
    return PAGE.format(lang=html.escape(locale_prefs.language()), go=go, title=html.escape(i18n.t('Your dashboard')),
                       how=html.escape(i18n.t('Run this in a terminal on this computer, and your dashboard opens:')),
                       old=html.escape(i18n.t('This link was used already or is over 2 minutes old. Run this for a new one:')),
                       copy=html.escape(i18n.t('Copy')), copied=json.dumps(i18n.t('Copied')).replace('<', '\\u003c'))


class LocalPages:
    """The handler's part (machine/web/handler.py), over its own `local` (LocalSignIn) and `caller`."""

    def here(self):
        """This computer's own address for the dashboard, when the request names exactly that; '' for any other."""
        host = f'127.0.0.1:{self.server.server_address[1]}'
        return host if self.local.on and self.headers.get('Host') == host else ''

    def origin(self):
        """The origin the dashboard's own pages have at the address this request names."""
        return ('http://' if self.here() else 'https://') + self.headers.get('Host', '')

    def local_get(self, path):
        """Answers what only exists at this computer's own address; False for everything else."""
        if self.local.on and path in ('/', OPEN) and self.headers.get('Host') == f'localhost:{self.server.server_address[1]}':
            self.send_response(302)
            self.send_header('Location', f'http://127.0.0.1:{self.server.server_address[1]}{path}')
            self.send_header('Cache-Control', 'no-store')
            self.send_header('Content-Length', '0')
            self.end_headers()
            return True
        if self.here() and path == ai_access.AUTHORIZE:  # an AI is let in at the dashboard's https address only
            self.output(404, {'error': 'Not found'})
            return True
        if not self.here() or path not in ('/', OPEN) or self.internal():
            return False
        signed_in = self.local.signed_in(self.headers, self.caller)
        if path == '/' and signed_in:
            return False
        # A link on another site opens / without the cookie (SameSite=Strict): this page's own step to /open has it
        elsewhere = path == '/' and self.headers.get('Sec-Fetch-Site') in ('cross-site', 'same-site')
        self.output(200 if path == OPEN else 403, page('./' if signed_in else 'open' if elsewhere else ''), 'text/html')
        return True

    def local_post(self, path):
        """The link's secret for a session, and the CLI's two requests; False for everything else."""
        if path in (LINK, SIGN_OUT):
            if not self.internal() or not self.local.on:
                self.output(403, {'error': 'Unauthorized'})
            elif path == SIGN_OUT:
                self.local.sign_out()
                self.output(200, {})
            else:
                # checked: another account here could do nothing with the link, so it may show in a program's arguments
                self.output(200, {'secret': self.local.link(), 'checked': self.caller is not None and not self.local.windows_browser})
            return True
        if path == ai_access.AUTHORIZE and self.here():
            self.close_connection = True
            self.output(404, {'error': 'Not found'})
            return True
        if path != OPEN:
            return False
        try:
            size = int(self.headers.get('Content-Length') or 0)
            if not (self.here() and self.headers.get('Origin') == self.origin() and self.local.from_here(self.headers, self.caller) and 0 < size <= 1024):
                raise ValueError
            session = self.local.enter(str(json.loads(self.rfile.read(size))['secret']))
        except (OSError, ValueError, KeyError, TypeError):
            session = None
        if session:
            self.cookie = cookie(session)
            self.output(200, {})
        else:
            self.close_connection = True
            self.output(403, {'error': 'Unauthorized'})
        return True

    def local_renew(self):
        """Sends this session's cookie again when a day has passed, so it lasts from its last use."""
        if self.here() and (session := self.local.session(self.headers)) and self.local.renew(session):
            self.cookie = cookie(session)


def file_page(url):
    """A page that goes to the link, for a system where the link must stay out of a program's arguments (macOS, WSL)."""
    parts = urllib.parse.urlsplit(url)
    if parts.scheme != 'http' or parts.hostname != '127.0.0.1':
        raise ValueError  # only a link to this computer
    return f'<!doctype html><meta charset="utf-8"><title>The Machine</title><script>location.replace({json.dumps(url)})</script>\n'
