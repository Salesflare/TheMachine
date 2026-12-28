"""Google's page in a setup that signs in with the owner's own Google app: Gmail and Google Calendar (onboarding.sign_in_web) and
Search Console (search_console_setup.py). Another service that signs in on a page of its own uses it with its `name` (Trakkr): its page
comes back to the dashboard's own https address (`home`), which answers the question (machine/app/connect.py), or to a browser on the
Machine's own computer. Never by pasting: when neither can be, it doesn't start.

Google's own page is the exception (tests/test_sign_in_returns.py says why). Such an app comes back only to http://127.0.0.1:<port>/oauth2/callback, the computer or phone with the browser. gog makes the
link, with a port of its own choice, and keeps it for 10 minutes (the same link again within those). What comes back gets here
in one of three ways:
- a browser on the Machine's own computer: Back listens there, on that port, while the question waits;
- The Machine's phone or desktop app: it listens on its own device and gives the answer to the dashboard
  (dashboard/connections-google.js);
- any other browser, only for Google: the owner copies the page's address and pastes it.

Closing Google's page, coming back late, or a wrong address or account never ends the setup: it asks again, with a link that
works and `why`. A terminal is asked once. The address holds a one-time code, worth nothing without the verifier gog keeps:
it is never logged or shown."""
import base64
import binascii
import contextlib
import hmac
import http.server
import json
import os
import re
import threading
import urllib.parse
from pathlib import Path

import i18n

PROMPT = 'The address Google sent you to'
LASTS = 610  # seconds one link is offered: gog keeps it for 600, so the next one is new
QUIET = 6    # that many links without an answer, about an hour, end the setup
WHY = {'address': ('That is not the address Google sent you to', 'start again'),
       'denied': ('Google was not allowed to give access', 'start again and allow access on Google’s page'),
       'other': ('You signed in with another Google account', 'start again and pick the same account on Google’s page'),
       'failed': ('Google did not accept that sign-in', 'start again; the address works only once and for a few minutes')}


def sign_in(ob, ui, email, again, start, finish, name=''):
    """start(): Google's link, from gog. finish(landed): hands gog the address it came back to; '' when that signed in,
    else a key of WHY."""
    why, quiet, web = '', 0, hasattr(ui, 'extra')
    while True:
        url = start()
        if not web:
            ui.say(f'Open this address{"" if name else f", sign in as {email}"} and allow ' + ('access again.' if again else 'read-only access.')
                   + f' Then copy the whole address {name or "Google"} sends you to.\n{url}')
        landed = None
        with Back(url, ui) if hasattr(ui, 'answer') else contextlib.nullcontext() as back:
            if name and not parts(url)[0].startswith('https://') and not (back and back.on):
                from machine.credentials.tool_sign_in import Refused
                raise Refused('no_return')
            if web:
                ui.extra = {'google': {'url': url, 'email': email, 'again': again, 'here': bool(back and back.on), 'why': why,
                                       **({'name': name, 'home': parts(url)[0].startswith('https://')} if name else {})}}
            before, ui.wait = getattr(ui, 'wait', None), LASTS
            try:
                landed = ui.ask(PROMPT.replace('Google', name or 'Google'), always=True).strip()
            except ob.SetupError as error:
                quiet += 1
                if error.code != 'no_answer' or quiet >= QUIET:
                    raise
            finally:
                ui.wait = before
        if landed is None:  # nobody there: the same step, with a link that still works
            why = ''
            continue
        quiet = 0
        landed = landed if '://' in landed else 'http://' + landed  # some browsers leave it out of what they copy
        why = wrong(landed, url) or finish(landed)
        if not why:
            return
        if not web:
            raise ob.SetupError(*(said.replace('Google', name or 'Google') for said in WHY[why]))


@contextlib.contextmanager
def keeping(config, account):
    """Around a setup and its check: when either fails or stops, the Google sign-in this account had before is put back. gog
    writes a new one over it as soon as Google said yes, also with a box left unticked."""
    before = _files(config, account)
    try:
        yield
    except BaseException:
        if before:
            _put_back(before, _files(config, account), account)
        raise


def _files(config, account):
    """{file: its bytes} of the Google sign-ins this account reads with: Search Console's own folder, or gog's keyring."""
    import onboarding as ob
    try:
        if account.get('service') == 'search_console':
            from connectors import search_console
            return {f: f.read_bytes() for f in search_console.home_of(config, account['id']).rglob('*') if f.is_file()}
        if account.get('service') not in ('gmail', 'calendar') or account.get('transport') != 'gog' or not config.get('gog'):
            return {}
        listed = ob.run([config['gog'], 'auth', 'credentials', 'list', '--json'], env=ob.gog_env(config), timeout=20)
        rings = {Path(c['path']).parent / 'keyring' for c in json.loads(listed.stdout)['clients']}
        return {f: f.read_bytes() for ring in rings for f in ring.glob('_gogcli_key_v1_*') if _key(f).startswith(('token:', 'token-sub:'))}
    except (OSError, ValueError, KeyError, TypeError):
        return {}


def _key(file):
    """What a file of gog's keyring holds: token:<app>:<address>, token-sub:<app>:<Google's ID>, client/..."""
    name = file.name.removeprefix('_gogcli_key_v1_')
    try:
        return base64.urlsafe_b64decode(name + '=' * (-len(name) % 4)).decode()
    except (binascii.Error, ValueError):
        return ''


def _put_back(before, now, account):
    changed = [f for f, was in before.items() if now.get(f) != was]
    if account.get('service') != 'search_console':  # never another address's, signed in again meanwhile
        own = [f for f in changed if _key(f).lower().endswith(':' + str(account.get('email')).lower())]
        changed = own and own + [f for f in changed if _key(f).startswith('token-sub:')]
    for file in now.keys() - before.keys() if account.get('service') == 'search_console' else ():  # what the new one added
        file.unlink(missing_ok=True)
    for file in changed:
        file.parent.mkdir(parents=True, exist_ok=True, mode=0o700)
        fresh = file.with_name(file.name + '.back')
        with open(os.open(fresh, os.O_WRONLY | os.O_CREAT | os.O_TRUNC, 0o600), 'wb') as out:
            out.write(before[file])
        os.replace(fresh, file)


def refused(result):
    """Why gog's second step failed, for finish()."""
    return '' if not result.returncode else 'other' if 'authorized as' in result.stderr else 'failed'


def parts(url):
    """(redirect address, state) of Google's link; empty when it has none."""
    asked = urllib.parse.parse_qs(urllib.parse.urlsplit(url).query)
    return tuple((asked.get(name) or [''])[0] for name in ('redirect_uri', 'state'))


def wrong(landed, url):
    """'' when this is the address this link comes back to, with a code; else a key of WHY."""
    try:
        at = urllib.parse.urlsplit(landed)
        given, host = urllib.parse.parse_qs(at.query), at.hostname
    except ValueError:
        return 'address'
    home = landed.partition('?')[0] == parts(url)[0]
    if not home and (at.scheme != 'http' or host not in ('127.0.0.1', 'localhost')) or not ('code' in given or 'error' in given):
        return 'address'
    state = parts(url)[1]
    if state and given.get('state') != [state]:  # an earlier link's
        return 'failed'
    return '' if 'code' in given else 'denied' if given['error'] == ['access_denied'] else 'failed'


class Back(http.server.ThreadingHTTPServer):
    """Google's way back for a browser on this computer: listens on 127.0.0.1 only, at the port of this link, while its question
    waits. One request counts: the link's own path with its state, and it answers the question. `on`: it listens (else the
    port is taken, or the link has none, and the owner pastes the address)."""
    daemon_threads = True

    def __init__(self, url, ui):
        self.back, self.state = parts(url)
        self.ui, self.on, self.once = ui, False, threading.Lock()
        found = re.fullmatch(r'http://(127\.0\.0\.1:(\d{4,5}))(/[\w/-]+)', self.back)
        if not found or len(self.state) < 32 or not 1024 <= int(found[2]) <= 65535:
            return
        self.host, self.path = found[1], found[3]
        try:
            super().__init__(('127.0.0.1', int(found[2])), _Page)
        except OSError:
            return
        self.on = True
        threading.Thread(target=self.serve_forever, kwargs={'poll_interval': 0.2}, name='google-back', daemon=True).start()

    def __exit__(self, *_):
        if self.on:
            self.shutdown()
            self.server_close()

    def handle_error(self, request, client_address):
        pass  # its lines would hold the address with the code


class _Page(http.server.BaseHTTPRequestHandler):
    timeout = 10

    def log_message(self, *args):
        pass  # the address holds the code

    def do_GET(self):
        server = self.server
        path, _, query = self.path.partition('?')
        given = urllib.parse.parse_qs(query).get('state') or ['']
        ours = (self.headers.get('Host') == server.host and path == server.path and len(given) == 1
                and hmac.compare_digest(given[0].encode(), server.state.encode()) and server.once.acquire(blocking=False))
        # The code leaves the address bar as the page opens
        body = ('<!doctype html><meta charset="utf-8"><meta name="viewport" content="width=device-width"><title>The Machine</title>'
                '<style>body{margin:0;min-height:100vh;display:grid;place-items:center;font:18px system-ui,sans-serif;color-scheme:light dark}</style>'
                f'<p>{i18n.t("Go back to The Machine. You can close this tab.")}</p><script>history.replaceState(null,"","/")</script>').encode() if ours else b''
        self.send_response(200 if ours else 404)
        for name, value in (('Content-Type', 'text/html; charset=utf-8'), ('Content-Length', str(len(body))), ('Cache-Control', 'no-store'),
                            ('Referrer-Policy', 'no-referrer'), ('X-Content-Type-Options', 'nosniff'), ('Connection', 'close')):
            self.send_header(name, value)
        self.end_headers()
        self.wfile.write(body)
        if ours:
            self.wfile.flush()
            server.ui.answer((server.ui.view()['question'] or {}).get('id'), f'{server.back}?{query}')
