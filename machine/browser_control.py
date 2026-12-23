"""The Machine's browser tool in the owner's own Chrome, through The Machine for Chrome (extension/; docs/help/
browser.md).

OpenClaw's browser profiles attach to the switch here (SWITCH_PORT, 127.0.0.1 only) instead of straight to the Machine's
own browser (CDP_PORT; a hosted Machine's agent and browser_viewer.install point them here once a release has this file).
Per connection the switch either passes the bytes through to that browser, or, while the extension lets the Machine use
the owner's Chrome (use_computer), answers as a browser itself whose only pages are the tabs the extension opened for
the Machine in its own tab group: commands go to the extension, which runs them with chrome.debugger on those tabs only,
and their events come back. The owner's other tabs never show, and nothing here can open one.

The extension keeps one WebSocket to its Machine (GET /api/browser/control, machine/web/handler.py: the subprotocol
`tm-browser-control.1, <its device token>`, the token checked by browser_history.admit; a hosted Machine's gate checked
it first). JSON text frames:
- from the extension: hello {prefer, stopped, version, product, ua, tabs}, state {prefer, stopped}, reply {id, result |
  error}, event {tab, method, params}, tab {tab, info}, gone {tab}, ping (every PING_EVERY s; DEAD s without a frame
  ends it). A tab's info: {targetId, url, title}.
- to it: call {id, op: open | close | activate | cdp, args}, pong, prefer {prefer} (the Connections card), grant {active}
  (a borrow bound to this connection began or ended: with Prefer my Machine the extension acts only while one is
  active, and closes its tabs when it ends), bye {reason}.

The owner's choice, `prefer` (Browse with, in the extension and on the card), kept by the Machine per browser
(browser_devices.prefer): its stored choice routes, the extension only shows it (take_state). 'computer' uses their Chrome whenever it
is connected and not stopped; 'machine' keeps to the Machine's own browser and borrows theirs only for a task the owner
sends there: Google refused the sign-in there, and the owner pressed Try it in my Chrome in the sign-in dialog (borrow,
machine/app/browser.py borrow_on_click). Stop in the extension
ends it at once. A task that loses the owner's Chrome mid-run carries on in the Machine's own browser (OpenClaw connects
again and lands there) and says so in one line (changes, preparation_state.note_route).

Safety: the switch answers no request with an Origin header or a Host other than loopback (a web page can't reach it),
and only what the table in extension/cdp-schema.js names crosses (SCHEMA): the commands, events and fields OpenClaw's
browser tool uses, addresses without their keys. No cookies, no other site's storage, no files from that computer, no
browser-wide commands, http and https pages only. The rules for what a task may do are the
Machine's, the same in either browser: the tool is the same."""
import ipaddress
import json
import re
import secrets
import select
import socket
import socketserver
import struct
import threading
import time
import urllib.parse
from pathlib import Path

from browser_viewer import ws_accept, ws_frame, ws_read
from machine import browser_person
from machine.config import LOG
from machine.url_keys import decoded, key_like, sensitive_route, unescaped

LAYER = 0

PROTOCOL = 'tm-browser-control.1'
SWITCH_PORT = 9230
CDP_PORT = 9222  # the Machine's own browser's DevTools (browser_viewer.CDP_URL)
PREFER = ('computer', 'machine')
BROWSE_WITH = {'computer': 'Prefer this computer', 'machine': 'Prefer my Machine'}  # the card's words (t() there)
PING_EVERY = 20  # the extension's
DEAD = 60  # seconds without a frame from the extension: gone
CALL_WAIT = 60  # seconds the extension has to answer a call
PENDING = 256  # calls waiting on the extension at once
IDLE = 20  # seconds a connection to the browser not in use any more stays quiet before it is closed (it opens again)
BORROW = 1800  # seconds a borrow lasts at most
CONNECTIONS = 64
CONNECT = 10
HEAD_MAX = 16384
TEXT_MAX = 16 << 20
PASS_MAX = 64 << 20  # one frame a run sends the Machine's own browser: a script or a request's body, files go by their path
PERSON = '/the-machine/person'
TABS_OVER_HTTP = re.compile(r'/json/(?:new|activate|close)\b')  # as Target.createTarget, activateTarget and closeTarget
FRAGMENTS = 256  # frames one message may come in (pings between them count too)
MESSAGE_SECONDS = 30  # from its first fragment to its last
WRITE_WAIT = 5  # seconds a write to a connection may block before that connection is dropped (one stalled reader never holds the rest)
TABS = 40  # the extension's tabs the Machine may hold at once
SESSIONS = 128  # sessions on one DevTools connection
UPGRADES = 4  # extension connections being set up or open at once (the newest one stays)
BROWSER_TARGET = 'machine-for-chrome'
CONTEXT = 'machine-for-chrome'
LOOPBACK_HOST = re.compile(r'(?:127\.0\.0\.1|localhost|\[::1\])(?::\d{1,5})?')
TARGET_ID = re.compile(r'[A-Za-z0-9_-]{1,64}')
NOT_HERE = "Not in the owner's Chrome"
# What crosses between the Machine and the owner's Chrome, one table for this switch and the extension
# (extension/cdp-schema.js, read here between its two schema lines): only the commands OpenClaw's browser tool uses,
# with only the params it names for some; only the events it reads, and of each result and event only the fields it
# reads, addresses without their keys. Everything else is dropped: cookies, headers but a body's type and size, what a
# page posts, WebSocket and EventSource messages, the DOM's own events. extension/tests/cdp-cases.json: the cases both pass.
SCHEMA_FILE = Path(__file__).resolve().parent.parent / 'extension' / 'cdp-schema.js'
SCHEMA = json.loads(re.search(r'^// schema: begin\n(.*)^// schema: end$', SCHEMA_FILE.read_text(encoding='utf-8'), re.S | re.M)[1])
WEB = ('http', 'https', 'ws', 'wss')
UPGRADING = threading.BoundedSemaphore(UPGRADES)

_lock = threading.RLock()
_ext = [None]  # the connected extension, or None
_clients = set()  # the switch's connections, either kind
_borrow = {}  # task id -> {'until': time.monotonic() it ends at most, 'run': its run's state (borrow), 'seen': (when, state)}
_changes = []  # ('machine', since): the owner's Chrome went while the Machine used it since `since` (time.time())
_state = {'used_since': None}


def allowed(method):
    """A command a tab session may send on to the owner's Chrome: one in the table."""
    return isinstance(method, str) and method in SCHEMA['commands']


_SCHEME = re.compile(r'([A-Za-z][A-Za-z0-9+.-]*):')
_PARTS = re.compile(r'(?:[A-Za-z][A-Za-z0-9+.-]*:)?(?://([^/?#]*))?([^?#]*)(?:\?([^#]*))?(?:#(.*))?', re.S)
_DROP = object()
# The only site part taken: a name (letters, digits, dots, dashes) or a bracketed IPv6 address, and a port. Anything
# else (a user or password, an escape, a name outside ASCII) is read differently by different parsers: not shown.
_HOST = re.compile(r'(?:[A-Za-z0-9-]+(?:\.[A-Za-z0-9-]+)*\.?|\[[0-9A-Fa-f:.]+\])(?::[0-9]{1,5})?')
LINK = '[link]'  # an address that doesn't read one way only


def _query_value(key, value):
    """A query value that may cross: under a name the table keeps, never an address, a path or a key."""
    plain = unescaped(value)  # case kept for the key check; lowercase only to match the name
    return decoded(key) in SCHEMA['query_values'] and not key_like(value) and not re.search(r'[/\\:@]', plain)


_C0 = ''.join(map(chr, range(33)))


def shown_url(url):
    """An address as a DevTools client sees it (extension/control.js shownUrl, the same rules, extension/tests/
    cdp-cases.json): where it is, never the keys that open it. Absolute, scheme-relative (//host/...) and relative
    (/path, path) alike. No user or password; of the query only the names, but a value the table keeps (query_values:
    a search's words, a page number) that holds no address, path or key (a return address, ?next=%2Fr%2F..., never
    crosses), and a bare key goes; never a fragment. A path part that looks like a key ends the address there, and so
    does any part after a share route (share_routes: /s/, /share/, /d/, /invite/), whatever its length; a sign-in, reset, invite or payment route
    (sensitive_route) shows only its site. Of any other scheme only its name (data:, mailto:, javascript:), but
    about:blank and about:srcdoc; a blob: address by the one inside it. Only an address that reads one way only: a
    web one as scheme://site, //site, /path or a relative path, its site a plain name or IPv6 address (no user or
    password); anything else is [link] (https:/user:pass@site, https:site, an escaped or non-ASCII site). The extension
    checks the same against Chrome's own parser (WHATWG URL)."""
    # as the WHATWG URL parser reads it first: tabs and newlines anywhere gone, controls and spaces trimmed, and \ as /
    text = re.sub(r'[\t\n\r]', '', '' if url is None else str(url)).strip(_C0).replace('\\', '/')
    found = _SCHEME.match(text)
    name = found[1].lower() if found else ''
    if name == 'about':
        return text.lower() if re.fullmatch(r'about:(?:blank|srcdoc)', text, re.I) else 'about:'
    if name == 'blob':
        return 'blob:' + shown_url(text[5:])
    if name and name not in WEB:
        return name + ':'
    if name and not text[len(name) + 1:].startswith('//'):  # https:/site, https:site: read as a site by some, a path by others
        return LINK
    netloc, path, query, fragment = _PARTS.fullmatch(text).groups()
    if netloc is not None and not _HOST.fullmatch(netloc):
        return LINK
    path, query, fragment = re.sub(r'/{2,}', '/', path or ''), query or '', fragment or ''  # /d//key reads as /d/key to many sites
    site = (name + ':' if name else '') + ('' if netloc is None else '//' + netloc)
    if sensitive_route(path):  # a sign-in, reset, invite or payment page: its site only
        return site + '/'
    segments = path.split('/')
    cut = next((i for i, part in enumerate(segments) if key_like(part)
                or (i and decoded(segments[i - 1]) in SCHEMA['share_routes'])), None)  # after a share route (/s/, /d/): anything
    if cut is not None:  # a key in the path: the path up to it, and nothing after
        return site + '/'.join(segments[:cut]) + '/'
    kept = []
    for part in (p for p in query.split('&') if p):
        key, sep, value = part.partition('=')
        if not re.fullmatch(r'[\w.-]{1,40}', key, re.A) or key_like(key):  # every name, a flag (?edit) or not: a plain
            continue  # name, never a path or a key (?KEY= is a bare key too)
        kept.append(key + (sep + (value if _query_value(key, value) else '') if sep else ''))
    query = '&'.join(kept)
    return site + path + ('?' + query if query else '')  # never a fragment: it can hold a route with a key (#/share/...)


def _shown_attribute(name, value):
    """An attribute's value as it may cross: an address one (the table's url_attributes) without its keys, a list too."""
    if not isinstance(value, str):
        return ''
    name = name.lower()
    if name not in SCHEMA['url_attributes']:
        return value
    if name == 'ping':
        return ' '.join(shown_url(u) for u in re.split(r'\s+', value.strip()))
    return shown_url(value)


def shaped(kind, value):
    """`value` as its kind in the table lets it cross, or _DROP: never a field the table doesn't name."""
    if kind == 'keep':
        return value
    if kind is False:
        return False
    if isinstance(kind, list):
        return [x for x in (shaped(kind[0], v) for v in value) if x is not _DROP] if isinstance(value, list) else _DROP
    if isinstance(kind, dict):
        if not isinstance(value, dict):
            return _DROP
        out = {}
        for key, inner in kind.items():
            if key in value and (v := shaped(inner, value[key])) is not _DROP:
                out[key] = v
        return out
    if not isinstance(kind, str):
        return _DROP
    if kind.startswith('$'):
        return shaped(SCHEMA['defs'][kind[1:]], value) if kind[1:] in SCHEMA['defs'] else _DROP
    if kind == 'url':
        return shown_url(value) if isinstance(value, str) else _DROP
    if kind == 'text':  # page content (a title, a dialog's message, an error): as it is, like what a script reads
        return value if isinstance(value, str) else _DROP
    if kind == 'fragment':  # never: a fragment can hold a route with a key (#/share/...)
        return '' if isinstance(value, str) else _DROP
    if kind == 'headers' and isinstance(value, list):
        return [{'name': h['name'], 'value': h['value']} for h in value if isinstance(h, dict) and str(h.get('name')).lower() in SCHEMA['headers']
                and isinstance(h.get('value'), str)]
    if kind == 'headers':
        return {n: v for n, v in value.items() if str(n).lower() in SCHEMA['headers'] and isinstance(v, str)} if isinstance(value, dict) else _DROP
    if kind == 'attributes':
        if not isinstance(value, list):
            return _DROP
        out = []
        for i in range(0, len(value) - 1, 2):
            if isinstance(value[i], str) and value[i].lower() not in SCHEMA['dropped_attributes']:  # srcset: never
                out += [value[i], _shown_attribute(value[i], value[i + 1])]
        return out
    if kind == 'axproperties':
        if not isinstance(value, list):
            return _DROP
        out = []
        for p in value:
            if not (isinstance(p, dict) and isinstance(p.get('name'), str) and isinstance(p.get('value'), dict) and isinstance(p['value'].get('type'), str)):
                continue
            v = p['value'].get('value', _DROP)
            v = v if v is None or isinstance(v, (str, int, float, bool)) else _DROP
            v = shown_url(v) if p['name'] == 'url' and isinstance(v, str) else v
            out.append({'name': p['name'], 'value': {'type': p['value']['type'], **({} if v is _DROP else {'value': v})}})
        return out
    return _DROP


def result(method, value):
    """What of a command's answer crosses."""
    got = shaped(SCHEMA['commands'].get(method, {}), value if isinstance(value, dict) else {})
    return got if isinstance(got, dict) else {}


def event_params(method, value):
    """What of an event crosses, or None for an event that never does."""
    if method not in SCHEMA['events']:
        return None
    got = shaped(SCHEMA['events'][method], value if isinstance(value, dict) else {})
    return got if isinstance(got, dict) else {}


_REFUSED = object()


def _shaped(shape, value):
    """`value` in a param_shapes shape: only the fields it names, a plain value where it says keep, any JSON where it
    says any; _REFUSED for another kind of value, or anything in a field it refuses (a drag's files)."""
    if shape == 'any':
        return value
    if isinstance(shape, list):
        if not isinstance(value, list):
            return _REFUSED
        items = [_shaped(shape[0], v) for v in value]
        return _REFUSED if any(v is _REFUSED for v in items) else items
    if isinstance(shape, dict):
        if not isinstance(value, dict):
            return _REFUSED
        out = {}
        for name, inner in shape.items():
            if name not in value:
                continue
            if inner == 'refuse':
                if value[name] in (None, '', [], {}):
                    continue  # empty: nothing to carry
                return _REFUSED
            out[name] = _shaped(inner, value[name])
            if out[name] is _REFUSED:
                return _REFUSED
        return out
    return value if value is None or isinstance(value, (str, int, float, bool)) else _REFUSED


def sent_params(method, given):
    """A command's params as they reach the tab: only those the table names for it (none for a command it doesn't),
    each in its param_shapes shape (a plain value or a list of them without one). None: the command doesn't go."""
    params = given if isinstance(given, dict) else {}
    shapes = SCHEMA['param_shapes'].get(method, {})
    sent = {}
    for name in SCHEMA['params'].get(method, ()):
        if name in params:
            value = params[name]
            shape = shapes.get(name, ['keep'] if isinstance(value, list) else 'keep')
            sent[name] = _shaped(shape, value)
            if sent[name] is _REFUSED:
                return None
    return _input(method, sent)


def _input(method, sent):
    """A key or mouse event as it reaches the tab (the table's keys, the extension's input the same), or None: never
    one that reads or fills the person's clipboard. A key event: only the editor commands keys.commands names, never a
    keys.clipboard shortcut (Ctrl/Cmd+V, Shift+Insert, the Paste key), and no text with Ctrl or Meta. A mouse event:
    never a keys.buttons button (a middle click pastes the selection on Linux)."""
    keys = SCHEMA['keys']
    modifiers = sent.get('modifiers', 0)
    if method in ('Input.dispatchKeyEvent', 'Input.dispatchMouseEvent', 'Input.dispatchDragEvent') and (
            not isinstance(modifiers, int) or isinstance(modifiers, bool)):
        return None
    if method == 'Input.dispatchMouseEvent':
        buttons = sent.get('buttons', 0)
        if sent.get('button') in keys['buttons'] or not isinstance(buttons, int) or isinstance(buttons, bool) or buttons & 4:
            return None
    if method != 'Input.dispatchKeyEvent':
        return sent
    commands = sent.get('commands', [])
    if not isinstance(commands, list) or any(not isinstance(c, str) or c.lower() not in keys['commands'] for c in commands):
        return None
    key, code, virtual = str(sent.get('key') or '').lower(), sent.get('code'), sent.get('windowsVirtualKeyCode')
    for rule in keys['clipboard']:
        if (not rule['modifiers'] or modifiers & rule['modifiers']) and (key in rule['keys'] or code in rule['codes'] or virtual in rule['virtual']):
            return None
    if modifiers & 6:  # Ctrl or Meta: a shortcut, never text
        return {k: v for k, v in sent.items() if k not in ('text', 'unmodifiedText')}
    return sent


def bound_writes(sock):
    """A write that blocks longer than WRITE_WAIT seconds fails (reads stay as they are)."""
    try:
        sock.setsockopt(socket.SOL_SOCKET, socket.SO_SNDTIMEO, struct.pack('ll', WRITE_WAIT, 0))
    except (OSError, AttributeError, struct.error):
        pass


PRIVATE_NAMES = ('localhost', 'local', 'internal', 'lan', 'home.arpa', 'intranet', 'corp')


def private_host(host):
    """A name or address on the owner's own computer or network: loopback, private, link-local, a one-label or
    .local name, also spelled as Chrome reads it (127.1, 0x7f.0.0.1, 2130706433). The extension checks the address a
    name resolved to as well (extension/control.js)."""
    host = str(host or '').strip('[]').rstrip('.').lower()
    if not host or '.' not in host and ':' not in host and not host.isdigit():
        return True
    if any(host == n or host.endswith('.' + n) for n in PRIVATE_NAMES):
        return True
    try:
        address = ipaddress.ip_address(host)
    except ValueError:
        try:
            address = ipaddress.ip_address(socket.inet_aton(host)) if re.fullmatch(r'[0-9a-fx.]+', host) else None
        except OSError:
            address = None
    if address is None:
        return False
    address = getattr(address, 'ipv4_mapped', None) or address
    return not address.is_global


def web_address(url):
    """Pages the Machine may open there: http and https, and a blank tab. Never one on the owner's own computer or
    network (private_host)."""
    if url == 'about:blank':
        return True
    try:
        parts = urllib.parse.urlsplit(url)
        host = parts.hostname
    except ValueError:
        return False
    return parts.scheme in ('http', 'https') and not private_host(host)


# ---------------------------------------------------------------- the extension's side

class Extension:
    """One extension connection, already accepted by handler.py's checks."""

    def __init__(self, read, conn, device=None, still=None, clock=time.monotonic, keep=None):
        self.read, self.conn, self.device, self.still, self.clock = read, conn, device, still, clock
        self.keep = keep  # Browse with as the Machine keeps it (browser_history.kept_prefer, bound to this browser)
        self.announced = None  # the last Browse with this Chrome said: only a change of it is the owner's in Chrome
        self.write = threading.Lock()
        self.pending = {}  # call id -> (done(result, error), asked at)
        self.next = 0
        self.tabs = {}  # targetId -> {'tab': int, 'info': {targetId, url, title}}
        self.prefer, self.stopped, self.hello = 'computer', False, {}
        self.stops = 0  # one more at each Stop: a borrow asked for before one never lands after it (borrow's `at`)
        self.gone = threading.Event()
        self.checked = clock()
        self.granted = False  # what it was last told of a borrow (grant)

    def grant(self, active):
        """Tells the extension a borrow bound to it began or ended, once per change."""
        if active == self.granted or self.gone.is_set():
            return
        self.granted = active
        try:
            self.send({'type': 'grant', 'active': active})
        except OSError:
            pass

    def send(self, message):
        data = ws_frame(json.dumps(message, separators=(',', ':')).encode(), 1)
        with self.write:
            self.conn.sendall(data)

    def call(self, op, args, done):
        """Asks the extension; done(result, error) once it answers (or with an error when it can't)."""
        if not self.gone.is_set() and self.still and self.clock() - self.checked >= PING_EVERY:
            self.checked = self.clock()
            if not self.still():  # removed since: no call reaches it
                self.revoke()
        with _lock:
            if self.gone.is_set() or self.stopped or len(self.pending) >= PENDING:
                failed = 'gone' if self.gone.is_set() else 'Stopped' if self.stopped else 'busy'
            else:
                failed, self.next = None, self.next + 1
                ident = self.next
                self.pending[ident] = (done, self.clock())
        if failed:
            return done(None, failed)
        try:
            self.send({'type': 'call', 'id': ident, 'op': op, 'args': args})
        except OSError:
            with _lock:
                found = self.pending.pop(ident, None)
            if found:
                done(None, 'gone')

    def ask(self, op, args, timeout=CALL_WAIT):
        """call, waited for: the result, or ControlError."""
        answer, ready = {}, threading.Event()
        self.call(op, args, lambda result, error: (answer.update(result=result, error=error), ready.set()))
        if not ready.wait(timeout):
            raise ControlError('timeout')
        if answer['error']:
            raise ControlError(answer['error'])
        return answer['result']

    def stale(self):
        """Fails the calls that waited past CALL_WAIT."""
        cut = self.clock() - CALL_WAIT
        with _lock:
            late = [k for k, (_, at) in self.pending.items() if at < cut]
            done = [self.pending.pop(k)[0] for k in late]
        for d in done:
            d(None, 'timeout')

    def end(self):
        self.gone.set()
        with _lock:
            done = [d for d, _ in self.pending.values()]
            self.pending.clear()
        for d in done:
            d(None, 'gone')

    def revoke(self):
        """Its token ended (Removed on the card, or Disconnect): it goes now. Its sockets close first (its own, and the
        DevTools connections that used it), so nothing a waiting call's failure sets off can still reach that Chrome;
        then its calls fail. No goodbye: a write could wait; the extension hears why when it tries again."""
        self.gone.set()
        _end_borrows(self)
        _shut(self.conn)
        _reroute(urgent=True)
        self.end()

    def take_state(self, message, hello=False):
        """Browse with: the Machine's own stored choice routes its browsing. Chrome's word counts only as the owner
        changing it there (a change from what this connection said before), or for a browser with none stored yet (its
        consent page's choice, at hello); a hello repeating an old choice, say one the card's change never reached,
        changes nothing, and the Machine tells it its own (prefer)."""
        prefer, stopped = message.get('prefer'), message.get('stopped')
        if prefer in PREFER:
            changed, self.announced = prefer != self.announced and not hello, prefer
            if self.keep is None:
                self.prefer = prefer
            elif hello:
                stored = self.keep(None)
                self.prefer = stored if stored in PREFER else prefer if self.keep(prefer) else 'machine'
            elif changed and self.keep(prefer):
                self.prefer = prefer
        if isinstance(stopped, bool):
            self.stops += stopped and not self.stopped
            self.stopped = stopped

    def take_tab(self, tab, info):
        """A tab of the extension's, new or changed: (targetId, new) or None when it doesn't read right."""
        if not isinstance(tab, int) or isinstance(tab, bool) or not isinstance(info, dict):
            return None
        target = info.get('targetId')
        if not isinstance(target, str) or not TARGET_ID.fullmatch(target):
            return None
        clean = {'targetId': target, 'url': shown_url(str(info.get('url') or '')[:8192]), 'title': str(info.get('title') or '')[:1024]}
        with _lock:
            new = target not in self.tabs
            if new and len(self.tabs) >= TABS:
                return None
            self.tabs[target] = {'tab': tab, 'info': clean}
        return target, new

    def target_of(self, tab):
        with _lock:
            return next((t for t, v in self.tabs.items() if v['tab'] == tab), None)

    def frame(self):
        """The next whole text message (fragments joined), or None at the end. Pings answered here."""
        parts, size, frames, began = [], 0, 0, None
        while True:
            got = ws_read(self.read)
            if got is None:
                return None
            opcode, fin, data = got
            if parts:  # a message in pieces: bounded in frames and time too, not only bytes (empty pieces add none)
                frames += 1
                if frames > FRAGMENTS or time.monotonic() - began > MESSAGE_SECONDS:
                    raise ValueError(FRAGMENTS)  # a broken peer
            if opcode == 8:
                return None
            if opcode == 9:
                with self.write:
                    self.conn.sendall(ws_frame(data, 10))
                continue
            if opcode == 10:
                continue
            size += len(data)
            if size > TEXT_MAX:
                raise ValueError(TEXT_MAX)  # a broken peer
            if fin:
                return b''.join([*parts, data])
            if not parts:
                began = time.monotonic()
            parts.append(data)

    def run(self):
        """Reads until the extension goes: hello first, then the rest (handle)."""
        first = self.frame()
        message = _json(first)
        if not message or message.get('type') != 'hello':
            return
        self.hello = {k: str(message.get(k) or '')[:200] for k in ('version', 'product', 'ua', 'label')}
        for entry in message.get('tabs') or [] if isinstance(message.get('tabs'), list) else []:
            if isinstance(entry, dict):
                self.take_tab(entry.get('tab'), entry.get('info'))
        self.take_state(message, hello=True)
        if self.still and not self.still():  # removed while it said hello
            self.bye('removed')
            return
        self.checked = self.clock()
        _connected(self)
        if self.keep is not None and self.prefer != self.announced:
            self.send({'type': 'prefer', 'prefer': self.prefer})  # the Machine's choice, for the extension to show
        while (data := self.frame()) is not None and not self.gone.is_set():
            if self.still and self.clock() - self.checked >= PING_EVERY:
                self.checked = self.clock()
                if not self.still():  # Removed on the card, or Disconnect in the extension
                    self.bye('removed')
                    return
            self.handle(_json(data) or {})

    def handle(self, message):
        kind = message.get('type')
        if kind == 'ping':
            self.send({'type': 'pong'})
        elif kind == 'reply':
            with _lock:
                found = self.pending.pop(message.get('id'), None)
            if found:
                error = message.get('error')
                found[0](message.get('result') if not error else None, str(error)[:300] if error else None)
        elif kind == 'event':
            target, method = self.target_of(message.get('tab')), message.get('method')
            params = event_params(method, message.get('params')) if target and isinstance(method, str) else None
            if params is not None:
                for client in _emulated():
                    client.tab_event(target, method, params)
        elif kind == 'tab':
            found = self.take_tab(message.get('tab'), message.get('info'))
            if found:
                for client in _emulated():
                    client.tab_seen(self, *found)
        elif kind == 'gone':
            target = self.target_of(message.get('tab'))
            if target:
                with _lock:
                    self.tabs.pop(target, None)
                for client in _emulated():
                    client.tab_gone(target)
        elif kind == 'state':
            before = self.prefer
            self.take_state(message)
            ended = _end_borrows(self) if self.stopped else []  # Stop: for good, also after Let it browse here
            _reroute(urgent=self.prefer != before or bool(ended))  # Browse with changed: the other browser from the next step

    def bye(self, reason):
        try:
            self.send({'type': 'bye', 'reason': reason})
        except OSError:
            pass


class ControlError(Exception):
    pass


def _json(data):
    try:
        message = json.loads(data) if data else None
    except (ValueError, UnicodeDecodeError):
        return None
    return message if isinstance(message, dict) else None


def serve(rfile, connection, device=None, still=None, keep=None):
    """An extension's connection, accepted by handler.py (the owner's or the gate's, the token admitted, an upgrade):
    101, then its frames until it goes. `still()`: its token is still good (checked every PING_EVERY seconds)."""
    if not UPGRADING.acquire(blocking=False):
        return
    connection.settimeout(DEAD)
    bound_writes(connection)
    ext = Extension(rfile.read, connection, device, still, keep=keep)
    try:
        ext.run()
    except (OSError, ValueError):
        pass
    finally:
        ext.end()
        _went(ext)
        UPGRADING.release()


def answer_upgrade(connection, key):
    connection.sendall(('HTTP/1.1 101 Switching Protocols\r\nUpgrade: websocket\r\nConnection: Upgrade\r\n'
                        f'Sec-WebSocket-Accept: {ws_accept(key)}\r\nSec-WebSocket-Protocol: {PROTOCOL}\r\n\r\n').encode())


def token_of(headers):
    """The device token an extension's upgrade offers: exactly one Sec-WebSocket-Protocol that is exactly
    `tm-browser-control.1, <token>` (one space at most, as the hosted gate reads it), else ''."""
    offered = headers.get_all('Sec-WebSocket-Protocol') or []
    name, comma, token = offered[0].partition(',') if len(offered) == 1 else ('', '', '')
    token = token[1:] if token.startswith(' ') else token
    return token if comma and name == PROTOCOL else ''


def _connected(ext):
    with _lock:
        old, _ext[0] = _ext[0], ext
    if old is not None and old is not ext:
        _end_borrows(old)
        old.bye('replaced')  # the newest computer's Chrome: one at a time
        _shut(old.conn)
    LOG.info('browser control: a Chrome connected (prefer=%s stopped=%s)', ext.prefer, ext.stopped)
    _reroute()


def _went(ext):
    with _lock:
        if _ext[0] is not ext:
            return
        _ext[0] = None
    _end_borrows(ext)
    LOG.info('browser control: the Chrome went')
    _reroute()


def connected():
    with _lock:
        ext = _ext[0]
        return ext if ext is not None and not ext.gone.is_set() else None


def available():
    """The owner's Chrome can be used: the extension is connected and not stopped."""
    ext = connected()
    return ext is not None and not ext.stopped


def revoked(device=None):
    """A browser's token ended (machine/sources/browser_history.py revoke; None: every browser's): its live connection
    goes at once, not at its next check."""
    ext = connected()
    if ext is not None and (device is None or ext.device == device):
        ext.revoke()


RUN_LOOK = 1.0  # seconds a borrowing run's state is taken as known


def borrowed(clock=time.monotonic):
    """A borrowing task's run is going now: only then does the owner's Chrome stand in (a run still waiting to start
    changes nothing). A borrow whose run ended, was canceled or replaced, or whose time ran out, ends here, and so does
    one whose Chrome connection isn't the live, unstopped one any more (_end_borrows)."""
    if _end_borrows():
        _reroute(urgent=True)
    at = clock()
    with _lock:
        looks = [(t, b['run']) for t, b in _borrow.items() if b['until'] > at and (b['seen'] is None or at - b['seen'][0] >= RUN_LOOK)]
    fresh = {}
    for task, run in looks:  # outside the lock: it reads the database
        try:
            fresh[task] = run()
        except Exception:  # unknown: as not going, and asked again next time
            fresh[task] = 'waiting'
    started = False
    with _lock:
        for task, state in fresh.items():
            if task in _borrow:
                before = _borrow[task]['seen']
                started |= state == 'running' and (before is None or before[1] != 'running')
                _borrow[task]['seen'] = (at, state)
        over = [t for t, b in _borrow.items() if b['until'] <= at or b['seen'] and b['seen'][1] == 'over']
        for task in over:
            _borrow.pop(task)
        going = any(b['seen'] and b['seen'][1] == 'running' for b in _borrow.values())
    if over:
        _tell_grant()
    if over or started:  # its run started: the Machine's own browser's connections close; it ended: the owner's
        _reroute(urgent=True)
    return going


def use_computer():
    """Where the Machine's browser tool goes now: True for the owner's Chrome."""
    ext = connected()
    return ext is not None and not ext.stopped and (ext.prefer == 'computer' or borrowed())


def can_borrow():
    """The owner prefers the Machine's own browser and theirs is there to borrow for a task its own couldn't do: that
    connection and its Stop generation, for borrow's `at` (None when not)."""
    ext = connected()
    return (ext, ext.stops) if ext is not None and not ext.stopped and ext.prefer == 'machine' else None


def borrow(task, run, at, seconds=BORROW, clock=time.monotonic):
    """The owner's Chrome for `task` (prefer 'machine') while `run()` says its run is 'running' ('waiting' until it
    starts, 'over' once it ended, was canceled or replaced), until give_back or `seconds`. Once it runs, the Machine's
    own browser's connections close, so its next browser step lands in the owner's Chrome. `at`: can_borrow's answer
    when the owner clicked: still that same connection, with no Stop since, or nothing is borrowed (never a Chrome that
    connected meanwhile)."""
    if not at:
        return False
    ext, stops = at
    with _lock:
        if _ext[0] is not ext or ext.gone.is_set() or ext.stopped or ext.stops != stops or ext.prefer != 'machine':
            return False
        _borrow[task] = {'until': clock() + seconds, 'run': run, 'seen': None, 'ext': ext}
    _tell_grant()
    _reroute(urgent=True)
    return True


def _tell_grant():
    """The live extension hears whether a borrow bound to it is active (Extension.grant)."""
    live = connected()
    if live is not None:
        with _lock:
            active = any(b['ext'] is live for b in _borrow.values())
        live.grant(active)


def _end_borrows(ext=None):
    """Borrows bound to `ext` (None: to any but the live, unstopped connection) end: Stop, revoke, the Chrome going or
    replaced by another. A borrow never moves to another connection, also not one of the same browser again."""
    live = connected()
    with _lock:
        if ext is not None:
            over = [t for t, b in _borrow.items() if b['ext'] is ext]
        else:
            over = [t for t, b in _borrow.items() if live is None or live.stopped or b['ext'] is not live]
        for task in over:
            _borrow.pop(task)
    if over:
        _tell_grant()
    return over


def give_back(task):
    with _lock:
        had = _borrow.pop(task, None) is not None
    if had:
        _tell_grant()
        _reroute(urgent=True)  # its connections close now, so no later task reuses them in the owner's Chrome
    return had


def borrowing():
    with _lock:
        return set(_borrow)


def set_prefer(prefer, device):
    """The Connections card's Browse with for the browser `device` (its row), once the Machine stored it
    (browser_history.kept_prefer): it routes from the next step, and the extension hears it to show it (a hint: the
    Machine's own choice routes, whatever Chrome says). Nothing when that browser isn't the one connected."""
    ext = connected()
    if prefer not in PREFER or ext is None or not device or ext.device != device:
        return
    before, ext.prefer = ext.prefer, prefer
    if before != prefer:
        _reroute(urgent=True)
    try:
        ext.send({'type': 'prefer', 'prefer': prefer})
    except OSError:
        pass


def status():
    """For the Connections card: {connected, prefer, stopped, label, device} (device: the browser_devices id that
    connected). Nothing while none is connected: the card shows Browse with only then."""
    ext = connected()
    if ext is not None:
        return {'connected': True, 'prefer': ext.prefer, 'stopped': ext.stopped, 'label': ext.hello.get('label') or '', 'device': ext.device}
    return {'connected': False, 'prefer': None, 'stopped': False, 'label': '', 'device': None}


def changes():
    """What happened since the last call, for the to-dos' steps: [('machine', since)] each time the owner's Chrome went
    while the Machine used it (since: when it began using it, time.time())."""
    with _lock:
        found = list(_changes)
        _changes.clear()
        return found


def reset():
    with _lock:
        ext, _ext[0] = _ext[0], None
        clients = list(_clients)
        _clients.clear()
        _borrow.clear()
        _changes.clear()
        _state['used_since'] = None
    if ext is not None:
        ext.end()
        _shut(ext.conn)
    for c in clients:
        _shut(c.conn)


# ---------------------------------------------------------------- the switch: OpenClaw's side

class Connection:
    """One connection to the switch: `mode` 'machine' (passed through to the Machine's own browser) or 'computer'
    (answered here, the owner's Chrome behind it)."""

    def __init__(self, conn, mode, clock=time.monotonic):
        self.conn, self.mode, self.clock = conn, mode, clock
        self.last = clock()

    def touch(self):
        self.last = self.clock()


class Emulated(Connection):
    """A DevTools WebSocket answered here. Sessions: '' is the connection itself (a browser, or the one page of
    /devtools/page/<id>); flat sessions come from attach (auto or asked), each a browser's or a page's."""

    def __init__(self, conn, ext, page=None):
        super().__init__(conn, 'computer')
        self.ext, self.write = ext, threading.Lock()
        self.sessions = {'': ('page', page) if page else ('browser', None)}
        self.auto, self.discover, self.announced = set(), set(), {}
        self.holds = set()  # targets whose requests wait for this client (Fetch.enable): the extension has one session a tab, for all

    def let_go(self):
        """The client went: a page it held requests of goes on by itself, unless another client holds them too."""
        with _lock:
            others = {t for client in _clients if client is not self for t in getattr(client, 'holds', ())}
            tabs = [self.ext.tabs[t]['tab'] for t in self.holds - others if t in self.ext.tabs]
            self.holds = set()
        for tab in tabs:
            self.ext.call('cdp', {'tab': tab, 'method': 'Fetch.disable', 'params': {}}, lambda result, error: None)

    def send(self, message):
        try:
            data = ws_frame(json.dumps(message, separators=(',', ':')).encode(), 1)
            with self.write:
                self.conn.sendall(data)
            self.touch()
        except (OSError, TypeError, ValueError):
            _shut(self.conn)

    def event(self, session, method, params):
        self.send({'method': method, 'params': params, **({'sessionId': session} if session else {})})

    def reply(self, session, ident, result=None, error=None):
        message = {'id': ident, **({'error': {'code': -32000, 'message': error}} if error else {'result': result or {}})}
        self.send({**message, **({'sessionId': session} if session else {})})

    def info(self, target):
        with _lock:
            found = self.ext.tabs.get(target)
        if not found:
            return None
        return {**found['info'], 'type': 'page', 'attached': True, 'canAccessOpener': False, 'browserContextId': CONTEXT}

    def attach(self, parent, target):
        """A new flat session on `target` for the browser session `parent`: attachedToTarget there, first."""
        info = self.info(target)
        if not info:
            return None
        session = secrets.token_hex(16).upper()
        with _lock:
            if len(self.sessions) >= SESSIONS:
                return None
            self.sessions[session] = ('page', target)
            self.announced.setdefault(parent, set()).add(target)
        self.event(parent, 'Target.attachedToTarget', {'sessionId': session, 'targetInfo': info, 'waitingForDebugger': False})
        return session

    def tab_seen(self, ext, target, new):
        if ext is not self.ext:
            return
        info = self.info(target)
        if not info:
            return
        with _lock:
            auto = [s for s in self.auto if target not in self.announced.get(s, ())]
            discover = list(self.discover)
        for parent in discover:
            self.event(parent, 'Target.targetCreated' if new else 'Target.targetInfoChanged', {'targetInfo': info})
        for parent in auto:
            self.attach(parent, target)

    def tab_gone(self, target):
        with _lock:
            sessions = [s for s, (kind, t) in self.sessions.items() if kind == 'page' and t == target and s]
            for s in sessions:
                self.sessions.pop(s, None)
            for seen in self.announced.values():
                seen.discard(target)
            parents = [p for p, (kind, _) in self.sessions.items() if kind == 'browser']
            discover = list(self.discover)
            root_gone = self.sessions[''] == ('page', target)
        for session in sessions:
            for parent in parents:
                self.event(parent, 'Target.detachedFromTarget', {'sessionId': session, 'targetId': target})
        for parent in discover:
            self.event(parent, 'Target.targetDestroyed', {'targetId': target})
        if root_gone:
            _shut(self.conn)

    def tab_event(self, target, method, params):
        with _lock:
            sessions = [s for s, (kind, t) in self.sessions.items() if kind == 'page' and t == target]
        for session in sessions:
            self.event(session, method, params)

    def run(self, read):
        while (got := ws_read(read)) is not None:
            opcode, fin, data = got
            if opcode == 8:
                return
            if opcode == 9:
                with self.write:
                    self.conn.sendall(ws_frame(data, 10))
                continue
            if opcode not in (0, 1) or not fin:  # Playwright and OpenClaw send each message whole
                continue
            if not use_computer():  # the owner's Chrome isn't this run's any more (a borrow ended, Stop): not one more step
                _shut(self.conn)
                return
            self.touch()
            message = _json(data)
            if message is None or not isinstance(message.get('id'), int) or not isinstance(message.get('method'), str):
                continue
            session = message.get('sessionId') or ''
            params = message.get('params') if isinstance(message.get('params'), dict) else {}
            with _lock:
                kind, target = self.sessions.get(session, (None, None))
            if kind is None:
                self.reply(session, message['id'], error='No session with given id')
            elif kind == 'browser':
                self.browser_command(session, message['id'], message['method'], params)
            else:
                self.page_command(session, target, message['id'], message['method'], params)

    def browser_command(self, session, ident, method, params):
        ok = lambda result=None: self.reply(session, ident, result)
        if method == 'Browser.getVersion':
            hello = self.ext.hello
            return ok({'protocolVersion': '1.3', 'product': hello.get('product') or 'Chrome/0', 'revision': '',
                       'userAgent': hello.get('ua') or '', 'jsVersion': ''})
        if method == 'Browser.setDownloadBehavior':
            return ok()  # downloads stay the owner's Chrome's own business
        if method == 'Target.setAutoAttach':
            with _lock:
                (self.auto.add if params.get('autoAttach') else self.auto.discard)(session)
                targets = list(self.ext.tabs)
            ok()
            if params.get('autoAttach'):
                for target in targets:
                    if target not in self.announced.get(session, ()):
                        self.attach(session, target)
            return None
        if method == 'Target.setDiscoverTargets':
            with _lock:
                (self.discover.add if params.get('discover') else self.discover.discard)(session)
                targets = list(self.ext.tabs)
            ok()
            for target in targets if params.get('discover') else ():
                info = self.info(target)
                if info:
                    self.event(session, 'Target.targetCreated', {'targetInfo': info})
            return None
        if method == 'Target.getTargets':
            with _lock:
                targets = list(self.ext.tabs)
            return ok({'targetInfos': [i for i in map(self.info, targets) if i]})
        if method == 'Target.getBrowserContexts':
            return ok({'browserContextIds': []})
        if method == 'Target.getTargetInfo':
            target = params.get('targetId')
            if not target:
                return ok({'targetInfo': {'targetId': BROWSER_TARGET, 'type': 'browser', 'title': '', 'url': '', 'attached': True,
                                          'canAccessOpener': False}})
            info = self.info(target)
            return ok({'targetInfo': info}) if info else self.reply(session, ident, error='No target with given id found')
        if method == 'Target.attachToBrowserTarget':
            new = secrets.token_hex(16).upper()
            with _lock:
                if len(self.sessions) >= SESSIONS:
                    new = None
                else:
                    self.sessions[new] = ('browser', None)
            return ok({'sessionId': new}) if new else self.reply(session, ident, error='Too many sessions')
        if method == 'Target.attachToTarget':
            new = self.attach(session, params.get('targetId'))
            return ok({'sessionId': new}) if new else self.reply(session, ident, error='No target with given id found')
        if method == 'Target.detachFromTarget':
            with _lock:
                gone = self.sessions.pop(params.get('sessionId') or '-', None) if params.get('sessionId') else None
            if not gone or gone[0] != 'page':
                return self.reply(session, ident, error='No session with given id')
            ok()
            return self.event(session, 'Target.detachedFromTarget', {'sessionId': params['sessionId'], 'targetId': gone[1]})
        if method == 'Target.createTarget':
            url = params.get('url') if isinstance(params.get('url'), str) else 'about:blank'
            if not web_address(url or 'about:blank'):
                return self.reply(session, ident, error=NOT_HERE)
            return self.ext.call('open', {'url': url or 'about:blank'}, lambda result, error: self.opened(session, ident, result, error))
        if method in ('Target.closeTarget', 'Target.activateTarget'):
            target = params.get('targetId')
            with _lock:
                tab = self.ext.tabs.get(target, {}).get('tab')
            if tab is None:
                return self.reply(session, ident, error='No target with given id found')
            op = 'close' if method == 'Target.closeTarget' else 'activate'
            return self.ext.call(op, {'tab': tab}, lambda result, error: self.reply(
                session, ident, {'success': True} if op == 'close' else {}, error))
        return self.reply(session, ident, error=NOT_HERE)

    def opened(self, session, ident, result, error):
        found = self.ext.take_tab((result or {}).get('tab'), (result or {}).get('info')) if not error else None
        if not found:
            return self.reply(session, ident, error=error or 'not opened')
        target = found[0]
        for client in _emulated():  # attachedToTarget before the answer: Playwright looks the page up as it gets it
            client.tab_seen(self.ext, target, True)
        self.reply(session, ident, {'targetId': target})

    def page_command(self, session, target, ident, method, params):
        if method == 'Target.setAutoAttach':
            return self.reply(session, ident)  # no frames or workers of their own here: the page's session sees them
        if method == 'Target.getTargetInfo':
            info = self.info(target)
            return self.reply(session, ident, {'targetInfo': info}) if info else self.reply(session, ident, error='No target with given id found')
        if method == 'Runtime.runIfWaitingForDebugger':
            return self.reply(session, ident)
        if not allowed(method):
            return self.reply(session, ident, error=NOT_HERE)
        # only the params the table names (a world's access to other sites' pages isn't one of them)
        params = sent_params(method, params)
        if params is None:
            return self.reply(session, ident, error=NOT_HERE)
        if method == 'Page.navigate' and not web_address(str(params.get('url') or '')):
            return self.reply(session, ident, error=NOT_HERE)
        with _lock:
            tab = self.ext.tabs.get(target, {}).get('tab')
            if tab is not None and method in ('Fetch.enable', 'Fetch.disable'):
                (self.holds.add if method == 'Fetch.enable' else self.holds.discard)(target)
        if tab is None:
            return self.reply(session, ident, error='No target with given id found')
        self.ext.call('cdp', {'tab': tab, 'method': method, 'params': params},
                      lambda answer, error: self.reply(session, ident, None if error else result(method, answer), error))


def _emulated():
    with _lock:
        return [c for c in _clients if isinstance(c, Emulated)]


def _reroute(urgent=False):
    """Connections that go to the browser not in use any more: closed (OpenClaw opens them again, through here). Those
    to the owner's Chrome at once when it can't be used, the rest once quiet for IDLE seconds (at once when `urgent`)."""
    want = 'computer' if use_computer() else 'machine'
    usable, current = available(), connected()
    cut = []
    with _lock:
        now = time.monotonic()
        for c in list(_clients):
            if isinstance(c, Emulated) and (c.ext is not current or not usable):
                cut.append(c)  # that Chrome went, or was stopped: nothing to wait for
            elif c.mode != want and (urgent or now - c.last >= IDLE):
                cut.append(c)
        if not usable and any(isinstance(c, Emulated) for c in cut) and _state['used_since']:
            _changes.append(('machine', _state['used_since']))
            del _changes[:-20]
        if not any(c.mode == 'computer' for c in _clients if c not in cut):
            _state['used_since'] = None
    for c in cut:
        _shut(c.conn)
    return cut


def _shut(sock):
    try:
        sock.shutdown(socket.SHUT_RDWR)
    except OSError:
        pass


def _close(sock):
    _shut(sock)
    try:
        sock.close()
    except OSError:
        pass


def _head(conn):
    """The request's head: (method, target, headers {lowercase name: [values]}, every byte read so far), or None."""
    data = b''
    while b'\r\n\r\n' not in data:
        if len(data) > HEAD_MAX:
            return None
        chunk = conn.recv(4096)
        if not chunk:
            return None
        data += chunk
    lines = data.split(b'\r\n\r\n', 1)[0].decode('latin-1').split('\r\n')
    first = lines[0].split(' ')
    if len(first) != 3:
        return None
    headers = {}
    for line in lines[1:]:
        name, colon, value = line.partition(':')
        if not colon:
            return None
        headers.setdefault(name.strip().lower(), []).append(value.strip())
    return first[0], first[1], headers, data


def _answer(conn, status, body=b'', kind='application/json; charset=UTF-8'):
    reason = {200: 'OK', 400: 'Bad Request', 403: 'Forbidden', 404: 'Not Found', 405: 'Method Not Allowed', 500: 'Internal Server Error',
              502: 'Bad Gateway'}[status]
    conn.sendall(f'HTTP/1.1 {status} {reason}\r\nContent-Type: {kind}\r\nContent-Length: {len(body)}\r\nConnection: close\r\n\r\n'.encode() + body)


def _target_entry(info, host):
    return {'description': '', 'devtoolsFrontendUrl': '', 'id': info['targetId'], 'title': info['title'], 'type': 'page',
            'url': info['url'], 'webSocketDebuggerUrl': f'ws://{host}/devtools/page/{info["targetId"]}'}


def _http(conn, ext, method, path, host):
    """DevTools' HTTP side, as Chrome answers it, for the extension's tabs only."""
    parts = urllib.parse.urlsplit(path)
    route = parts.path.rstrip('/') or '/'
    send = lambda value: _answer(conn, 200, json.dumps(value).encode())
    with _lock:
        tabs = [v['info'] for v in ext.tabs.values()]
    if route == '/json/version':
        return send({'Browser': ext.hello.get('product') or 'Chrome/0', 'Protocol-Version': '1.3', 'User-Agent': ext.hello.get('ua') or '',
                     'V8-Version': '', 'WebKit-Version': '', 'webSocketDebuggerUrl': f'ws://{host}/devtools/browser/{BROWSER_TARGET}'})
    if route in ('/json', '/json/list'):
        return send([_target_entry(i, host) for i in tabs])
    if route == '/json/new':
        if method != 'PUT':
            return _answer(conn, 405, b'Using unsafe HTTP verb GET to invoke /json/new. This action supports only PUT verb.', 'text/plain')
        url = urllib.parse.unquote(parts.query) or 'about:blank'
        if not web_address(url):
            return _answer(conn, 403)
        try:
            opened = ext.ask('open', {'url': url})
        except ControlError:
            return _answer(conn, 500)
        found = ext.take_tab((opened or {}).get('tab'), (opened or {}).get('info'))
        if not found:
            return _answer(conn, 500)
        for client in _emulated():
            client.tab_seen(ext, found[0], True)
        with _lock:
            entry = _target_entry(ext.tabs[found[0]]['info'], host)
        return send(entry)
    for op, prefix, said in (('activate', '/json/activate/', b'Target activated'), ('close', '/json/close/', b'Target is closing')):
        if route.startswith(prefix):
            with _lock:
                tab = ext.tabs.get(route[len(prefix):], {}).get('tab')
            if tab is None:
                return _answer(conn, 404, b'No such target id: ' + route[len(prefix):].encode()[:64], 'text/plain')
            try:
                ext.ask(op, {'tab': tab})
            except ControlError:
                return _answer(conn, 500)
            return _answer(conn, 200, said, 'text/plain')
    return _answer(conn, 404)


def _emulate(conn, ext, method, target, headers, rest, server):
    upgrade = 'websocket' in [v.lower() for v in headers.get('upgrade', [])]
    host = headers['host'][0]
    if not upgrade:
        conn.settimeout(CALL_WAIT + 5)
        return _http(conn, ext, method, target, host)
    path = urllib.parse.urlsplit(target).path
    page = path[len('/devtools/page/'):] if path.startswith('/devtools/page/') else None
    if method != 'GET' or not headers.get('sec-websocket-key') or not (path.startswith('/devtools/browser/') or page):
        return _answer(conn, 400)
    if page is not None:
        with _lock:
            if page not in ext.tabs:
                return _answer(conn, 404)
    conn.settimeout(None)
    bound_writes(conn)
    conn.sendall(('HTTP/1.1 101 WebSocket Protocol Handshake\r\nUpgrade: WebSocket\r\nConnection: Upgrade\r\n'
                  f'Sec-WebSocket-Accept: {ws_accept(headers["sec-websocket-key"][0])}\r\n\r\n').encode())
    client = Emulated(conn, ext, page)
    with _lock:
        _clients.add(client)
        _state['used_since'] = _state['used_since'] or time.time()
    try:
        buffered = Buffered(conn, rest)
        client.run(buffered.read)
    finally:
        with _lock:
            _clients.discard(client)
        client.let_go()


class Buffered:
    """Exact reads from a socket, what was read with the head first."""

    def __init__(self, conn, first=b''):
        self.conn, self.data = conn, bytearray(first)

    def read(self, n):
        while len(self.data) < n:
            chunk = self.conn.recv(min(1 << 20, max(65536, n - len(self.data))))
            if not chunk:
                break
            self.data += chunk
        with memoryview(self.data) as data:
            out = bytes(data[:n])
        del self.data[:n]
        return out


def _pass(conn, data, cdp_port, upgrade=False):
    """Both ways with the Machine's own browser, as it comes, but for one thing: a run's action waits, or is refused,
    while the person has the browser in its live view (browser_person)."""
    try:
        out = socket.create_connection(('127.0.0.1', cdp_port), CONNECT)
    except OSError:
        return _answer(conn, 502)
    client = Connection(conn, 'machine')
    with _lock:
        _clients.add(client)
    turns, run, lock = browser_person.TURNS, None, threading.Lock()
    try:
        for sock in (out, conn):
            sock.settimeout(None)
            sock.setsockopt(socket.IPPROTO_TCP, socket.TCP_NODELAY, 1)
        if upgrade:
            head, data = data.split(b'\r\n\r\n', 1)
            page = PAGE_PATH.match(head)
            run = turns.joined(page and page[1].decode())
            # no compression: the messages are read here
            out.sendall(re.sub(rb'(?im)^sec-websocket-extensions:.*\r\n', b'', head + b'\r\n') + b'\r\n')
        else:
            out.sendall(data)

        def ends(copy, src, dst):
            try:
                copy(src, dst)
            except (OSError, ValueError, struct.error):
                pass
            _shut(src)
            _shut(dst)

        def plain(src, dst):
            while chunk := src.recv(65536):
                dst.sendall(chunk)
                client.touch()

        def answers(src, dst):
            buffered = Buffered(src)
            head = b''
            while not head.endswith(b'\r\n\r\n'):
                byte = buffered.read(1)
                if not byte or len(head) > HEAD_MAX:
                    return
                head += byte
            dst.sendall(head)
            if b' 101 ' not in head.split(b'\r\n', 1)[0]:
                rest, buffered.data = buffered.data, b''
                dst.sendall(rest)
                return plain(src, dst)
            while (head := _head_of(buffered.read)):  # a picture or a file goes on in pieces, never kept whole
                left = head[1]
                with lock:
                    piece = buffered.read(min(left, 65536))
                    # noted before the run has it: its next step comes at once, and would be told to read the page it just read
                    if (answer := ANSWER_ID.match(piece)):
                        turns.answered(run, int(answer[1]), not answer[2] and b'"exceptionDetails":' not in piece)
                    else:
                        turns.attached(run, piece)
                    dst.sendall(head[0] + piece)  # in one go: a small second piece waits 40 ms for the first to be confirmed
                    left -= len(piece)
                    client.touch()
                    while left and (piece := buffered.read(min(left, 65536))):
                        dst.sendall(piece)
                        client.touch()
                        left -= len(piece)
                if left:
                    return

        def asks(src, dst):
            buffered, parts = Buffered(src, data), []
            while frame := _frame(buffered.read):
                raw, start, mask = frame
                client.touch()
                if raw[0] & 0x0f >= 8:  # ping, pong, close
                    dst.sendall(raw)
                    continue
                parts.append(frame)
                if not raw[0] & 0x80:
                    continue
                text = b''.join(_unmasked(memoryview(r)[s:], m) for r, s, m in parts).decode('utf-8', 'replace')
                if why := turns.act(run, text, lambda: _hung_up(src)):
                    with lock:
                        src.sendall(ws_frame(browser_person.refusal(text, why), 1))
                else:
                    dst.sendall(raw if len(parts) == 1 else b''.join(r for r, _, _ in parts))
                parts, frame, raw, text = [], None, b'', ''  # nothing big stays while it is quiet
        other = threading.Thread(target=ends, args=(answers if upgrade else plain, out, conn), daemon=True)
        other.start()
        ends(asks if upgrade else plain, conn, out)
        other.join(30)
    finally:
        if run:
            turns.left(run)
        with _lock:
            _clients.discard(client)
        _close(out)


ANSWER_ID = re.compile(rb'\{"id":(\d+)[,}]("error")?')  # Chrome's answers start with their number
PAGE_PATH = re.compile(rb'GET /devtools/page/(\w+)')


def _hung_up(sock):
    """Whether the other side closed, also with something of it still unread (Linux says so)."""
    if not hasattr(select, 'POLLRDHUP'):
        return False
    try:
        poll = select.poll()
        poll.register(sock, select.POLLRDHUP)
        return bool(poll.poll(0))
    except (OSError, ValueError):
        return True


def _head_of(read):
    """A WebSocket frame's head as it came, without its mask, and how long its content is; None at the end."""
    head = read(2)
    if len(head) < 2:
        return None
    n = head[1] & 0x7f
    if n > 125:
        more = read(2 if n == 126 else 8)
        head, n = head + more, int.from_bytes(more, 'big')
    return head, n


def _frame(read):
    """One WebSocket frame as it came: (its bytes, where its content starts, its mask or b''); None at the end."""
    found = _head_of(read)
    if not found:
        return None
    head, n = found
    mask = read(4) if head[1] & 0x80 else b''
    if n > PASS_MAX:
        raise ValueError('frame too large')
    content = read(n)
    return None if len(content) < n else (head + mask + content, len(head) + len(mask), mask)


def _unmasked(content, mask):
    n = len(content)
    if not mask or not n:
        return content
    return (int.from_bytes(content, 'big') ^ int.from_bytes((mask * (n // 4 + 1))[:n], 'big')).to_bytes(n, 'big')


def _persons(conn, target):
    """The live view's way in asks (browser_viewer.PersonsInput): may this click or key go through?"""
    asked = urllib.parse.parse_qs(urllib.parse.urlsplit(target).query)
    view, what = asked.get('view', [''])[0][:64], asked.get('what', [''])[0]
    if not view or what not in ('click', 'key', 'gone'):
        return _answer(conn, 400)
    if what == 'gone':
        browser_person.TURNS.gone(view)
    _answer(conn, 200, json.dumps({'ok': what == 'gone' or browser_person.TURNS.person(view, what)}).encode())


class Switch(socketserver.ThreadingTCPServer):
    daemon_threads = True
    allow_reuse_address = True

    def __init__(self, port, cdp_port=CDP_PORT):
        self.cdp_port = cdp_port
        self.slots = threading.BoundedSemaphore(CONNECTIONS)
        super().__init__(('127.0.0.1', port), _Handler)


class _Handler(socketserver.BaseRequestHandler):
    def handle(self):
        server, conn = self.server, self.request
        if not server.slots.acquire(blocking=False):
            return
        try:
            conn.settimeout(CONNECT)
            head = _head(conn)
            if not head:
                return
            method, target, headers, data = head
            # Only a program on this computer: never a web page (it sends an Origin, or a name of its own as the Host)
            if 'origin' in headers or len(headers.get('host', [])) != 1 or not LOOPBACK_HOST.fullmatch(headers['host'][0]):
                return _answer(conn, 403)
            if method == 'POST' and urllib.parse.urlsplit(target).path == PERSON:
                return _persons(conn, target)
            ext = connected() if use_computer() else None
            if ext is None:
                if TABS_OVER_HTTP.match(target) and (why := browser_person.TURNS.act(browser_person.Client(), '{"method": "Target.activateTarget"}')):
                    return _answer(conn, 500, why.encode(), 'text/plain; charset=UTF-8')
                return _pass(conn, data, server.cdp_port, 'websocket' in [v.lower() for v in headers.get('upgrade', [])])
            _emulate(conn, ext, method, target, headers, data.split(b'\r\n\r\n', 1)[1], server)
        except (OSError, ValueError, UnicodeError):
            pass
        finally:
            _close(conn)
            server.slots.release()


def _sweep(stop, every=2):
    while not stop.wait(every):
        try:
            ext = connected()
            if ext is not None:
                ext.stale()
            _reroute()
        except Exception as error:  # the next round tries again
            LOG.error('browser control sweep error=%s', type(error).__name__)


def start(config):
    """The switch, in threads of its own (serve.py; `browser_control` false: none, the sandbox). None when its port is
    taken."""
    try:
        server = Switch(int(config.get('browser_control_port') or SWITCH_PORT), int(config.get('browser_control_cdp_port') or CDP_PORT))
    except OSError as error:
        LOG.error('browser control: switch not started: %s', type(error).__name__)
        return None
    stop = threading.Event()
    server.stop_sweep = stop
    threading.Thread(target=server.serve_forever, name='browser-control', daemon=True).start()
    threading.Thread(target=_sweep, args=(stop,), name='browser-control-sweep', daemon=True).start()
    return server
