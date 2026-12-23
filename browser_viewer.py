#!/usr/bin/env python3
"""The Machine's browser, seen from your own (optional).

A Chrome of its own on a virtual display (Xtigervnc), shown in noVNC over websockify, with a clipboard bridge so
Ctrl+C / Ctrl+V (Cmd on a Mac) work between your computer and that browser. Everything listens on 127.0.0.1 only:
the viewer on 6080, Chrome's DevTools port for OpenClaw on 9222. Both start the browser on first use, and it stops
after 15 idle minutes. Useful on a server without a screen; on a desktop the dashboard brings the right tab to the
front instead (`focus`).

On a desktop, the dashboard can also show its own screen live (optional, `browser_vnc` in the config): a VNC
server there on a unix socket (or 127.0.0.1), reached only through the dashboard's /browser/ under its own
sign-in, in noVNC (`browser_novnc`, the viewer files). See the README, "See the browser from anywhere".

    python3 browser_viewer.py install     units, viewer files, OpenClaw's `machine` browser profile
    python3 browser_viewer.py web DIR [NOVNC]  only the viewer files (noVNC plus the clipboard bridge) in DIR
    python3 browser_viewer.py view SOCKET VNC COMMAND...  the viewer's service: COMMAND (websockify) shows VNC through SOCKET,
                                          where the person's clicks and keys take turns with the runs
    python3 browser_viewer.py focus [URL] bring the tab showing URL (or the first one) to the front

Needs: Xtigervnc, websockify, noVNC, matchbox-window-manager and Chrome or Chromium. On Debian or Ubuntu:
    sudo apt install tigervnc-standalone-server websockify novnc matchbox-window-manager
"""
import base64
import hashlib
import http.client
import json
import mimetypes
import os
import secrets
import shutil
import signal
import socket
import struct
import subprocess
import sys
import threading
import time
import urllib.parse
import urllib.request
from pathlib import Path
from machine.owner_error import OwnerError

ROOT = Path(__file__).resolve().parent
UNITS = ROOT / 'deploy/browser'
NOVNC = Path('/usr/share/novnc')
HOME = Path(os.environ.get('HOME') or Path.home())
WEB = HOME / '.local/share/machine-browser/web'
VIEWER_URL = 'http://127.0.0.1:6080/vnc.html?autoconnect=1&reconnect=1&resize=scale'
CDP_URL = 'http://127.0.0.1:9222'
SWITCH_URL = 'http://127.0.0.1:9230'  # OpenClaw's way to it: the app's switch (machine/browser_control.py)
NEEDS = {'Xtigervnc': 'tigervnc-standalone-server', 'websockify': 'websockify', 'matchbox-window-manager': 'matchbox-window-manager'}


# The short address (a folder's index.html, e.g. a hosted Machine's /browser/): with no query of its own, it gives the
# page the long link's query (a phone gets the phone's size, others a scaled view) for noVNC to read as it starts,
# every release the same way, and takes it off the address again once noVNC has started (it drops its loading class
# right before it reads autoconnect), so the address stays short. The websocket path is the long link's: older noVNC
# reads it from the root (/browser/websockify), newer ones relative to the page; websockify takes any path.
SHORT_SETTINGS = ('<script>try{if(!location.search&&!location.hash){const bare=location.pathname,'
                  "phone=/Mobile|Android|iPhone|iPad/.test(navigator.userAgent);"
                  "history.replaceState(history.state,'',bare+'?autoconnect=1&reconnect=1&resize='+(phone?'remote':'scale')+'&path=browser/websockify');"
                  "const html=document.documentElement,until=Date.now()+15000,back=()=>{if(html.classList.contains('noVNC_loading')&&Date.now()<until)"
                  "return setTimeout(back,50);history.replaceState(history.state,'',bare)};setTimeout(back,50)}}catch(e){}</script>")


def index_page(page):
    """vnc.html as index.html: the short-address settings first in its head, before noVNC reads any."""
    head = page.find('<head')
    end = page.find('>', head) + 1 if head >= 0 else 0
    return page[:end] + SHORT_SETTINGS + page[end:]


def build_web(web=WEB, novnc=NOVNC):
    """noVNC as packaged, plus the clipboard bridge: its files linked, its page loading the bridge too, and that page
    again as index.html for the folder's short address."""
    web, novnc = Path(web), Path(novnc)
    web.mkdir(parents=True, exist_ok=True)
    page = (novnc / 'vnc.html').read_text()
    page = page.replace('</head>', '    <script type="module" src="machine-clipboard.js"></script>\n</head>', 1)
    page = page.replace('</head>', '    <script type="module" src="machine-view.js"></script>\n</head>', 1)
    for name, text in (('vnc.html', page), ('index.html', index_page(page)), ('machine-clipboard.js', (UNITS / 'machine-clipboard.js').read_text()),
                       ('machine-view.js', (UNITS / 'machine-view.js').read_text())):
        target = web / name
        if not target.exists() or target.is_symlink() or target.read_text() != text:
            target.unlink(missing_ok=True)
            target.write_text(text)
            target.chmod(0o644)
    for item in novnc.iterdir():
        link = web / item.name
        if item.name not in ('vnc.html', 'index.html') and not link.is_symlink() and not link.exists():
            link.symlink_to(item)


def missing():
    """What has to be installed first, as package names."""
    gone = [package for binary, package in NEEDS.items() if not shutil.which(binary)]
    if not (NOVNC / 'vnc.html').exists():
        gone.append('novnc')
    if not any(shutil.which(b) for b in ('google-chrome-stable', 'chromium', 'chromium-browser')):
        gone.append('google-chrome-stable (or chromium)')
    return gone


def install(say=print, openclaw='openclaw'):
    """Units in ~/.config/systemd/user, the viewer files, both entry sockets on, and OpenClaw's `machine` profile.
    Returns the viewer address, or None when something is missing."""
    gone = missing()
    if gone:
        say('  The browser viewer needs: ' + ', '.join(gone) + '\n  Install them (sudo apt install ...) and run this again.')
        return None
    units = HOME / '.config/systemd/user'
    units.mkdir(parents=True, exist_ok=True)
    for unit in sorted(UNITS.glob('machine-browser-*')):
        (units / unit.name).write_text(unit.read_text().replace('%h/.openclaw/workspace/tools/personal-assistant', str(ROOT)))
    settings = HOME / '.config/machine-browser/browser.env'
    if not settings.exists():
        chrome = next(b for b in ('google-chrome-stable', 'chromium', 'chromium-browser') if shutil.which(b))
        settings.parent.mkdir(parents=True, exist_ok=True)
        settings.write_text(f'# The browser for The Machine\'s viewer (see browser_viewer.py)\nBROWSER_BIN={chrome}\n')
    (HOME / '.local/share/machine-browser/chrome').mkdir(parents=True, exist_ok=True)
    build_web()
    subprocess.run(['systemctl', '--user', 'daemon-reload'], check=True, timeout=60)
    subprocess.run(['systemctl', '--user', 'enable', '--now', 'machine-browser-view.socket', 'machine-browser-cdp.socket'], check=True, timeout=60)
    # OpenClaw attaches to this browser, through the app's switch (the owner's Chrome instead while The Machine for
    # Chrome lends it); the units own its life.
    for args in (['browser.profiles.machine', json.dumps({'cdpUrl': SWITCH_URL, 'attachOnly': True}), '--strict-json'],
                 ['browser.defaultProfile', 'machine']):
        if shutil.which(openclaw) and subprocess.run([openclaw, 'config', 'set', *args], capture_output=True, timeout=60).returncode:
            say('  OpenClaw did not take the browser profile; set browser.profiles.machine.cdpUrl to ' + SWITCH_URL + ' yourself.')
    say('  The browser viewer is on: ' + VIEWER_URL)
    return VIEWER_URL


def focus(page=None, cdp_url=CDP_URL, timeout=5, target=None):
    """Bring a tab to the front (Target.activateTarget over the DevTools HTTP endpoint): the one with DevTools ID
    `target`, else the one showing `page` (same address, else same site), else the first page. Returns the tab's
    address, or None without a browser."""
    base = cdp_url.rstrip('/')
    if urllib.parse.urlsplit(base).hostname not in ('127.0.0.1', 'localhost', '::1'):
        raise OwnerError('Only a browser on this machine')
    try:
        with urllib.request.urlopen(base + '/json/list', timeout=timeout) as response:
            tabs = [t for t in json.loads(response.read()) if t.get('type') == 'page']
    except (OSError, ValueError):
        return None
    if not tabs:
        return None
    site = urllib.parse.urlsplit(page or '').hostname
    tab = (next((t for t in tabs if target and t.get('id') == target), None)
           or next((t for t in tabs if page and t.get('url') == page), None)
           or next((t for t in tabs if site and urllib.parse.urlsplit(t.get('url', '')).hostname == site), None) or tabs[0])
    try:
        urllib.request.urlopen(base + '/json/activate/' + urllib.parse.quote(tab['id'], safe=''), timeout=timeout).close()
    except OSError:
        return None
    raise_window(base, tab.get('title') or '')
    return tab.get('url') or ''


def debugs_on(pid, port):
    """Whether process `pid` is a browser started with DevTools on `port` (its own command line says so)."""
    try:
        args = Path(f'/proc/{int(pid)}/cmdline').read_bytes().replace(b'\0', b' ').split()  # Chrome joins its own with spaces
    except (OSError, ValueError):
        return False
    return f'--remote-debugging-port={port}'.encode() in args


def hyprctl(*args, timeout=5):
    """Hyprland's own command line as JSON (-i 0: the session's instance, also from a service without its
    environment), or None when this isn't a Hyprland desktop."""
    if not shutil.which('hyprctl') or not (Path(os.environ.get('XDG_RUNTIME_DIR') or f'/run/user/{os.getuid()}') / 'hypr').is_dir():
        return None
    try:
        result = subprocess.run(['hyprctl', '-i', '0', *args], capture_output=True, text=True, timeout=timeout)
        return json.loads(result.stdout) if '-j' in args else result.stdout
    except (OSError, ValueError, subprocess.TimeoutExpired):
        return None


def browser_windows(cdp_url):
    port = urllib.parse.urlsplit(cdp_url).port
    clients = hyprctl('clients', '-j') if port else None
    return sorted((c for c in clients or [] if c.get('mapped') and not c.get('hidden') and debugs_on(c.get('pid'), port)),
                  key=lambda c: c.get('focusHistoryID', 99))


def raise_window(cdp_url, title=''):
    """On Hyprland, also make the browser window showing that tab the focused one, so it is on screen."""
    try:
        windows = browser_windows(cdp_url)
    except OSError:
        return
    window = next((w for w in windows if title and str(w.get('title', '')).startswith(title)), windows[0] if windows else None)
    if window and window.get('address'):
        hyprctl('dispatch', 'focuswindow', 'address:' + window['address'])


def on_screen(box, region):
    """A box given as fractions of the browser's window, as fractions of its screen: inside `region` (window_region),
    or the whole screen when the window fills it (no region known). None for no box."""
    if not box:
        return None
    r = region or {'x': 0, 'y': 0, 'w': 1, 'h': 1}
    return {'x': r['x'] + box['x'] * r['w'], 'y': r['y'] + box['y'] * r['h'], 'w': box['w'] * r['w'], 'h': box['h'] * r['h']}


def window_region(cdp_url):
    """Where the browser's front window is on its screen, as fractions of that screen, for the viewer to frame it
    (Hyprland only; None elsewhere or when it isn't on screen)."""
    try:
        windows = browser_windows(cdp_url)
    except OSError:
        return None
    monitors = {m.get('id'): m for m in hyprctl('monitors', '-j') or []} if windows else {}
    for window in windows:
        monitor = monitors.get(window.get('monitor'))
        if not monitor or (monitor.get('activeWorkspace') or {}).get('id') != (window.get('workspace') or {}).get('id'):
            continue
        scale = monitor.get('scale') or 1
        width, height = monitor['width'] / scale, monitor['height'] / scale
        if monitor.get('transform', 0) % 2:
            width, height = height, width
        (x, y), (w, h) = window['at'], window['size']
        return {'x': (x - monitor['x']) / width, 'y': (y - monitor['y']) / height, 'w': w / width, 'h': h / height}
    return None


# ------------------------------------------------- the dashboard's own view of a desktop (browser_vnc, optional)
WS_GUID = b'258EAFA5-E914-47DA-95CA-C5AB0DC85B11'
MAX_FRAME = 16 << 20


VIEW_QUERY = 'autoconnect=1&reconnect=1&resize=off&view_clip=1&frame=window'


def view_link(base='/', web=None):
    """The dashboard's viewer under `base` (the dashboard's own path): just <base>browser, with its settings in the
    dashboard's /browser/defaults.json and mandatory.json (`view_settings`). A noVNC from before those files (1.5)
    gets the long vnc.html?... address, which keeps working on newer ones too."""
    if web is None or has_settings(web):
        return _base(base) + 'browser'
    return _base(base) + 'browser/vnc.html?' + VIEW_QUERY + '&path=' + urllib.parse.quote(_base(base).lstrip('/') + 'browser/websockify')


def has_settings(web=WEB):
    """Whether this noVNC reads defaults.json and mandatory.json (1.5 and later)."""
    try:
        return 'defaults.json' in (Path(web).expanduser() / 'vnc.html').read_text()
    except (OSError, UnicodeError):
        return False


def _base(base):
    return '/' + base.strip('/') + '/' if base.strip('/') else '/'


def view_settings(base='/'):
    """noVNC's own settings for the dashboard's viewer, as (defaults.json, mandatory.json). The websocket path is
    absolute and fixed, so it works from /browser, /browser/ and vnc.html alike; `frame` is for machine-view.js."""
    defaults = {'autoconnect': True, 'reconnect': True, 'resize': 'off', 'view_clip': True, 'frame': 'window'}
    return defaults, {'path': _base(base) + 'browser/websockify'}


def short_page(page, base='/'):
    """vnc.html for <base>browser and <base>browser/: a <base> first in its head, so its own relative files,
    settings and websocket resolve under /browser/ also without the trailing slash."""
    tag = '<base href="' + _base(base) + 'browser/">'
    head = page.find('<head')
    end = page.find('>', head) + 1 if head >= 0 else 0
    return page[:end] + tag + page[end:]


def vnc_target(spec):
    """`browser_vnc` as a socket address: a unix socket path, or a port on this machine's loopback only."""
    spec = os.path.expandvars(os.path.expanduser(str(spec or '').strip()))
    if spec.startswith('unix:'):
        spec = spec[5:]
    if spec.startswith('/'):
        return socket.AF_UNIX, spec
    host, _, port = spec.rpartition(':')
    host = host.strip('[]') or '127.0.0.1'
    if host not in ('127.0.0.1', 'localhost', '::1') or not port.isdigit():
        raise ValueError('browser_vnc is a unix socket path or a 127.0.0.1 port')
    return (socket.AF_INET6 if host == '::1' else socket.AF_INET), (host, int(port))


OWN_FILES = ('machine-view.js', 'machine-clipboard.js')


def view_file(web, path):
    """The viewer file for /browser/<path> in `web` (noVNC, maybe with links into its package), or None. The
    Machine's own scripts come from this app, not from `web`: that folder is written once, at install, so an update
    never reached it and the pane kept an old viewer (one that opened mostly black, a corner of the browser showing)."""
    parts = [p for p in urllib.parse.unquote(path).split('/') if p]
    if not parts or any(p.startswith('.') or '\\' in p for p in parts):
        return None
    if len(parts) == 1 and parts[0] in OWN_FILES and (UNITS / parts[0]).is_file():
        return UNITS / parts[0]
    found = Path(web).expanduser().joinpath(*parts)
    return found if found.is_file() else None


def file_type(path):
    kind = mimetypes.guess_type(path.name)[0] or 'application/octet-stream'
    return kind + ('; charset=utf-8' if kind.startswith('text/') or kind.endswith(('javascript', 'json')) else '')


def ws_accept(key):
    return base64.b64encode(hashlib.sha1(key.encode() + WS_GUID).digest()).decode()


def ws_frame(payload, opcode=2):
    head = bytes([0x80 | opcode])
    n = len(payload)
    head += bytes([n]) if n < 126 else bytes([126]) + struct.pack('>H', n) if n < 65536 else bytes([127]) + struct.pack('>Q', n)
    return head + payload


def ws_read(read):
    """One frame from a client (always masked): (opcode, fin, payload); None at the end."""
    head = read(2)
    if len(head) < 2:
        return None
    n = head[1] & 0x7f
    if not head[1] & 0x80:
        raise ValueError('unmasked client frame')
    if n == 126:
        n = struct.unpack('>H', read(2))[0]
    elif n == 127:
        n = struct.unpack('>Q', read(8))[0]
    if n > MAX_FRAME:
        raise ValueError('frame too large')
    mask, data = read(4), read(n)
    if len(mask) < 4 or len(data) < n:
        return None
    return head[0] & 0x0f, bool(head[0] & 0x80), bytes(b ^ mask[i % 4] for i, b in enumerate(data))


class PersonsInput:
    """What the live view sends its VNC server, read just enough to know a click or a key. Before one goes on, `asks`
    (what: 'click' or 'key') says whether it may: machine/browser_person.py, one of the two has the browser at a time.
    feed(bytes) gives what goes on. What it can't read (another sign-in, an unknown message) goes on as it is."""
    BUTTONS = 0b111  # left, middle, right; the rest is the wheel
    SIZES = {0: 20, 3: 10, 4: 8, 150: 10, 250: 4}

    def __init__(self, asks):
        self.asks, self.data, self.step, self.buttons, self.keys = asks, b'', 'version', 0, set()

    def feed(self, data):
        self.data += data
        out = b''
        while self.data:
            if self.step == 'blind':
                out, self.data = out + self.data, b''
                break
            n = self.size()
            if n is None or len(self.data) < n:
                break
            message, self.data = self.data[:n], self.data[n:]
            if self.goes(message):
                out += message
        return out

    def size(self):
        """How long the first message is; None while that can't be seen yet."""
        d = self.data
        if self.step != 'on':
            return 12 if self.step == 'version' else 1
        kind, have = d[0], len(d)
        if kind in self.SIZES:
            return self.SIZES[kind]
        if kind == 2:  # encodings
            return 4 + 4 * int.from_bytes(d[2:4], 'big') if have >= 4 else None
        if kind == 5:  # the pointer; with more buttons one byte longer
            return (7 if d[1] & 0x80 else 6) if have >= 2 else None
        if kind == 6:  # the clipboard; a negative length is its longer form
            return 8 + abs(int.from_bytes(d[4:8], 'big', signed=True)) if have >= 8 else None
        if kind == 248:
            return 9 + d[8] if have >= 9 else None
        if kind == 251:  # the screen's size
            return 8 + 16 * d[6] if have >= 7 else None
        if kind == 255 and have >= 2 and d[1] == 0:  # a key with its place on the keyboard
            return 12
        if kind == 255 and have < 2:
            return None
        self.step = 'blind'
        return 0

    def goes(self, m):
        if self.step == 'version':
            self.step = 'sign-in' if m.startswith(b'RFB 003.') and m[8:11] >= b'007' else 'blind'
        elif self.step == 'sign-in':
            self.step = 'shared' if m == b'\x01' else 'blind'
        elif self.step == 'shared':
            self.step = 'on'
        elif m and m[0] == 5:
            pressed, self.buttons = m[1] & self.BUTTONS & ~self.buttons, m[1] & self.BUTTONS
            if pressed:
                self.asks('click')
        elif m and m[0] in (4, 255):
            down, key = (m[1], m[4:8]) if m[0] == 4 else (int.from_bytes(m[2:4], 'big'), m[4:8])
            if not down:
                gone = key in self.keys
                self.keys.discard(key)
                return gone
            if not self.asks('key'):
                return False
            self.keys.add(key)
        return True


FRESH = 1  # seconds an answer to a key holds: runs wait far longer than that after it


def asks_switch(view, switch=SWITCH_URL, timeout=3):
    """PersonsInput's `asks`, at the app's switch. When the app doesn't answer the person's input goes on: runs have
    no other way to this browser, so none acts then either."""
    said = [None, 0]
    # nosemgrep: this machine's own address, plain on purpose
    where = urllib.parse.urlsplit(switch)

    def asks(what):
        if what == 'key' and said[0] and time.monotonic() - said[1] < FRESH:
            return True
        ok, connection = True, http.client.HTTPConnection(where.hostname, where.port, timeout=timeout)
        try:
            connection.request('POST', '/the-machine/person?' + urllib.parse.urlencode({'view': view, 'what': what}), headers={'Content-Length': '0'})
            answer = connection.getresponse()
            if answer.status == 200:
                ok = json.loads(answer.read()).get('ok') is not False
        except (OSError, ValueError, AttributeError, http.client.HTTPException):
            pass
        finally:
            connection.close()
        said[:] = ok, time.monotonic()
        return ok
    return asks


def _stop(*socks):
    for s in socks:
        try:
            s.shutdown(socket.SHUT_RDWR)
        except OSError:
            pass


def person_relay(listen, vnc, switch=SWITCH_URL):
    """A unix socket for websockify in front of the VNC server's own: the person's input asks first (PersonsInput)."""
    Path(listen).unlink(missing_ok=True)
    server = socket.socket(socket.AF_UNIX, socket.SOCK_STREAM)
    before = os.umask(0o177)
    try:
        server.bind(str(listen))
    except OSError:
        server.close()
        raise
    finally:
        os.umask(before)
    server.listen(16)

    def one(conn):
        asks = asks_switch(secrets.token_hex(8), switch)
        reads, screen = PersonsInput(asks), socket.socket(socket.AF_UNIX, socket.SOCK_STREAM)
        try:
            screen.connect(str(vnc))

            def down():
                try:
                    while data := screen.recv(65536):
                        conn.sendall(data)
                except OSError:
                    pass
                _stop(conn, screen)
            threading.Thread(target=down, daemon=True).start()
            while data := conn.recv(65536):
                if goes := reads.feed(data):
                    screen.sendall(goes)
        except OSError:
            pass
        finally:
            asks('gone')
            _stop(conn, screen)
            conn.close()
            screen.close()

    def serve():
        while True:
            try:
                conn, _ = server.accept()
            except OSError:
                return
            threading.Thread(target=one, args=(conn,), daemon=True).start()
    threading.Thread(target=serve, daemon=True).start()
    return server


def view(listen, vnc, command, switch=SWITCH_URL):
    """The viewer's service: the relay, and websockify (`command`) in front of it until it ends. No relay: straight to the screen."""
    try:
        server = person_relay(listen, vnc, switch)
    except OSError as error:
        print(f'browser view: no relay ({type(error).__name__}), straight to the screen', file=sys.stderr, flush=True)
        server, command = None, [str(vnc) if part == str(listen) else part for part in command]
    child = subprocess.Popen(command)
    signal.signal(signal.SIGTERM, lambda *_: child.terminate())
    try:
        return child.wait()
    finally:
        if server:
            server.close()
            Path(listen).unlink(missing_ok=True)


def bridge(rfile, connection, target, headers, asks):
    """A noVNC websocket (already accepted by the caller's checks) to the VNC server at `target`: binary frames
    both ways until either side ends. The person's clicks and keys ask first (PersonsInput's `asks`)."""
    family, address = vnc_target(target)
    upstream = socket.socket(family, socket.SOCK_STREAM)
    upstream.settimeout(10)
    upstream.connect(address)
    upstream.settimeout(None)
    offered = [p.strip() for p in headers.get('Sec-WebSocket-Protocol', '').split(',') if p.strip()]
    connection.settimeout(None)
    connection.sendall(('HTTP/1.1 101 Switching Protocols\r\nUpgrade: websocket\r\nConnection: Upgrade\r\n'
                        f"Sec-WebSocket-Accept: {ws_accept(headers['Sec-WebSocket-Key'])}\r\n"
                        + ('Sec-WebSocket-Protocol: binary\r\n' if 'binary' in offered else '') + '\r\n').encode())
    lock, reads = threading.Lock(), PersonsInput(asks)

    def send(data, opcode=2):
        with lock:
            connection.sendall(ws_frame(data, opcode))

    def down():
        try:
            while data := upstream.recv(65536):
                send(data)
        except OSError:
            pass
        finally:
            try:
                send(b'', 8)
            except OSError:
                pass
            for s in (connection, upstream):
                try:
                    s.shutdown(socket.SHUT_RDWR)
                except OSError:
                    pass

    worker = threading.Thread(target=down, daemon=True)
    worker.start()
    try:
        while frame := ws_read(rfile.read):
            opcode, _, data = frame
            if opcode == 8:
                break
            if opcode == 9:
                send(data, 10)
            elif opcode in (0, 1, 2) and (goes := reads.feed(data)):
                upstream.sendall(goes)
    except (OSError, ValueError, struct.error):
        pass
    finally:
        asks('gone')
        try:
            upstream.shutdown(socket.SHUT_RDWR)
        except OSError:
            pass
        worker.join(5)
        upstream.close()


def main(argv=None):
    argv = sys.argv[1:] if argv is None else argv
    if argv[:1] == ['web'] and len(argv) in (2, 3):
        build_web(*argv[1:])
        return 0
    if argv == ['view']:  # the viewer's unit asks whether the relay is here and starts; anything but 0 and it shows the screen without it
        return 0
    if argv[:1] == ['view'] and len(argv) > 3:
        return view(*argv[1:3], argv[3:])
    if argv[:1] == ['install']:
        return 0 if install() else 1
    if argv[:1] == ['focus']:
        shown = focus(argv[1] if len(argv) > 1 else None)
        print(shown if shown is not None else 'No browser to bring to the front')
        return 0 if shown is not None else 1
    print(__doc__)
    return 2


if __name__ == '__main__':
    sys.exit(main())
