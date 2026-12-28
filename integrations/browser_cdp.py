"""Direct DevTools (CDP) access to a browser the readers share, for when one is set (e.g. http://127.0.0.1:9222).

The OpenClaw browser commands attach Playwright to every tab, frame and worker of the browser and give up after
about 9 seconds, so on a small, busy server a browser with a few heavy pages open fails every read. This talks to
the one tab a reader opens, with the Python standard library only: open, evaluate, navigate, list and close.
"""
import base64, json, os, socket, struct, time, urllib.parse, urllib.request


def owner_tz():
    """The owner's time zone (the app's config, else ASSISTANT_TIMEZONE) for the times a reader prints; None, the computer's own,
    when neither says. A hosted computer runs on UTC, and an assistant that runs a reader reads these times as the owner's."""
    import timeutil
    path = os.environ.get('ASSISTANT_CONFIG') or os.path.expanduser('~/.local/share/personal-assistant/config.json')
    try:
        with open(path, encoding='utf-8') as f:
            name = json.load(f).get('timezone')
    except (OSError, ValueError, AttributeError):
        name = None
    name = name or os.environ.get('ASSISTANT_TIMEZONE')
    return timeutil.zone(name) if name and timeutil.zone_name(name) else None


class CdpError(Exception):
    pass


class TargetCrashed(CdpError):
    pass


# How long a tab gets to answer before a script runs in it (evaluate wakes it first); a tab that is up answers at once.
WAKE_SECONDS = 20


def _http(base, path, method='GET', timeout=60):
    # The first request may start the browser (socket activation), so it gets time.
    request = urllib.request.Request(base.rstrip('/') + path, method=method)
    try:
        with urllib.request.urlopen(request, timeout=timeout) as response:
            body = response.read().decode()
    except OSError as e:
        raise CdpError('browser not reachable at ' + base + ': ' + str(e)) from None
    try:
        return json.loads(body)
    except ValueError:
        return body


def tab_ids(base):
    return {t['id'] for t in _http(base, '/json/list') if t.get('type') == 'page'}


def pages(base, timeout=10):
    """The browser's tabs as [(id, address)], in the browser's own order (the one used last first)."""
    return [(t['id'], str(t.get('url') or '')) for t in _http(base, '/json/list', timeout=timeout)
            if t.get('type') == 'page' and t.get('id')]


def frames(base, timeout=10):
    """The browser's frames that run apart from their tab (another site's, in a process of their own) as
    [(id, parent id)]: the parent is the tab or the frame they sit in."""
    return [(t['id'], str(t.get('parentId') or '')) for t in _http(base, '/json/list', timeout=timeout)
            if t.get('type') == 'iframe' and t.get('id')]


def open_tab(base, url, *, timeout=60):
    tab = _http(base, '/json/new?' + urllib.parse.quote(url, safe=':/?&=%'), method='PUT', timeout=timeout)
    if not isinstance(tab, dict) or not tab.get('id'):
        raise CdpError('the browser did not open a tab: ' + str(tab)[:200])
    return tab['id']


def open_background_tab(base, url, *, rows=None, timeout=None):
    """A new tab behind the one in front, so someone looking at the browser (signing in there, in the viewer) keeps
    their page and their typing in it. /json/new always opens in front; Target.createTarget asked through an open
    tab can open behind it. Reuse the caller's inventory when it already checked the browser. With no tab open, or
    a browser that refuses it: in front, as open_tab."""
    try:
        if rows is None:
            rows = _http(base, '/json/list', timeout=timeout or 30)
        pages = [t for t in rows if t.get('type') == 'page' and t.get('id')]
    except CdpError:
        pages = []
    for page in pages[:1]:
        try:
            made = _call(base, page['id'], 'Target.createTarget', {'url': url, 'background': True}, timeout or 30)
        except (CdpError, OSError, ValueError):
            break
        if isinstance(made, dict) and made.get('targetId'):
            return made['targetId']
    return open_tab(base, url, timeout=timeout or 60)


def close_tab(base, target, *, timeout=30):
    try:
        _http(base, '/json/close/' + urllib.parse.quote(target, safe=''), timeout=timeout)
    except CdpError as e:
        if 'HTTP Error 404' not in str(e):  # 404: no such tab (any more), which is what closing wants
            raise


class _Socket:
    """A minimal client WebSocket (RFC 6455): text frames out, text frames (possibly fragmented) in."""

    def __init__(self, base, target, timeout, kind='page', path=None):
        parsed = urllib.parse.urlparse(base)
        host, port = parsed.hostname or '127.0.0.1', parsed.port or 80
        self.sock = socket.create_connection((host, port), timeout=timeout)
        key = base64.b64encode(os.urandom(16)).decode()
        self.sock.sendall(('GET ' + (path or '/devtools/' + kind + '/' + urllib.parse.quote(target, safe='')) + ' HTTP/1.1\r\nHost: '
                           + host + ':' + str(port) + '\r\nUpgrade: websocket\r\nConnection: Upgrade\r\n'
                           'Sec-WebSocket-Key: ' + key + '\r\nSec-WebSocket-Version: 13\r\n\r\n').encode())
        head = b''
        while b'\r\n\r\n' not in head:
            chunk = self.sock.recv(4096)
            if not chunk:
                raise CdpError('the browser closed the connection to tab ' + target)
            head += chunk
        if b' 101 ' not in head.split(b'\r\n', 1)[0]:
            raise CdpError('the browser refused a connection to tab ' + target + ': '
                           + head.split(b'\r\n', 1)[0].decode(errors='replace'))
        self.rest = head.split(b'\r\n\r\n', 1)[1]

    def _read(self, n):
        while len(self.rest) < n:
            chunk = self.sock.recv(max(65536, n - len(self.rest)))
            if not chunk:
                raise CdpError('the browser closed the connection')
            self.rest += chunk
        data, self.rest = self.rest[:n], self.rest[n:]
        return data

    def send(self, text):
        data, mask = text.encode(), os.urandom(4)
        n = len(data)
        head = struct.pack('!B', 0x81) + (struct.pack('!B', 0x80 | n) if n < 126 else
                                          struct.pack('!BH', 0x80 | 126, n) if n < 65536 else
                                          struct.pack('!BQ', 0x80 | 127, n))
        self.sock.sendall(head + mask + bytes(b ^ mask[i % 4] for i, b in enumerate(data)))

    def receive(self):
        message = b''
        while True:
            first, second = self._read(2)
            n = second & 0x7f
            if n == 126:
                n = struct.unpack('!H', self._read(2))[0]
            elif n == 127:
                n = struct.unpack('!Q', self._read(8))[0]
            payload = self._read(n)
            opcode = first & 0x0f
            if opcode == 8:
                raise CdpError('the browser closed the connection')
            if opcode in (0, 1):
                message += payload
                if first & 0x80:
                    return message.decode()

    def close(self):
        try:
            self.sock.shutdown(socket.SHUT_RDWR)  # another thread that waits for a message hears of it
        except OSError:
            pass
        try:
            self.sock.close()
        except OSError:
            pass


def _call(base, target, method, params, timeout):
    ws = _Socket(base, target, timeout)
    try:
        ws.send(json.dumps({'id': 1, 'method': method, 'params': params}))
        while True:
            reply = json.loads(ws.receive())
            if reply.get('id') == 1:
                if 'error' in reply:
                    raise CdpError(method + ' failed: ' + str(reply['error'].get('message'))[:200])
                return reply.get('result') or {}
    except socket.timeout:
        raise CdpError('the browser did not answer in time') from None
    finally:
        ws.close()


def evaluate(base, target, fn, timeout_ms=90000):
    """Run a JavaScript function (source text, possibly async) in the tab and return its JSON value.

    The tab is woken first: a browser that stays up for hours (another program keeps it open) can hold a background
    tab frozen, and a frozen tab runs the script but never settles its fetches, so the call would hang until it times
    out. Waking a tab that isn't frozen changes nothing."""
    with Session(base, target, WAKE_SECONDS) as session:
        try:
            session.call('Page.enable')
            session.call('Page.setWebLifecycleState', {'state': 'active'})
        except TargetCrashed:
            raise
        except CdpError as e:
            if 'in time' in str(e):  # the tab doesn't answer at all: no use waiting the whole evaluate for it
                raise
            # a page that can't be woken (no page yet, an older browser): evaluate as before
        session.ws.sock.settimeout(timeout_ms / 1000 + 30)
        result = session.call('Runtime.evaluate', {'expression': '(' + fn + ')()', 'awaitPromise': True,
                                                   'returnByValue': True, 'timeout': timeout_ms})
    if result.get('exceptionDetails'):
        details = result['exceptionDetails']
        raise CdpError('script failed: ' + str((details.get('exception') or {}).get('description') or details.get('text'))[:200])
    return (result.get('result') or {}).get('value')


def navigate(base, target, url, timeout=60, *, wait_for_commit=False):
    if not wait_for_commit:
        _call(base, target, 'Page.navigate', {'url': url}, timeout)
        return
    with Session(base, target, timeout) as session:
        session.call('Page.enable')
        nav = session.call('Page.navigate', {'url': url}, keep='Page.frameNavigated')
        if nav.get('errorText') or not nav.get('loaderId'):
            raise CdpError('the new tab did not navigate')
        frame = session.event('Page.frameNavigated').get('frame') or {}
        if frame.get('loaderId') != nav['loaderId']:
            raise CdpError('the new tab navigated elsewhere')


class Session:
    """Several calls on one connection to a tab, in order (events in between are skipped)."""

    def __init__(self, base, target, timeout=30, kind='page'):
        self.ws, self.next, self.timeout = _Socket(base, target, timeout, kind), 0, timeout

    @classmethod
    def browser(cls, base, timeout=30):
        """A session with the browser itself (not a tab): what only it may do, like a fresh profile of its own
        (Target.createBrowserContext)."""
        info = _http(base, '/json/version', timeout=timeout)
        url = str(info.get('webSocketDebuggerUrl') or '') if isinstance(info, dict) else ''
        found = urllib.parse.urlsplit(url).path.rpartition('/devtools/browser/')[2]
        if not found:
            raise CdpError('the browser has no DevTools address of its own')
        return cls(base, found, timeout, kind='browser')

    def __enter__(self):
        return self

    def __exit__(self, *_):
        self.ws.close()

    def call(self, method, params=None, keep=None):
        """keep: an event's name to hold on to when it comes before the answer (the first one only), for event()."""
        self.next += 1
        try:
            self.ws.send(json.dumps({'id': self.next, 'method': method, 'params': params or {}}))
            while True:
                reply = json.loads(self.ws.receive())
                if reply.get('method') == 'Inspector.targetCrashed':
                    raise TargetCrashed('the browser tab crashed')
                if keep and reply.get('method') == keep and not getattr(self, 'kept', None):
                    self.kept = reply
                if reply.get('id') == self.next:
                    if 'error' in reply:
                        raise CdpError(method + ' failed: ' + str(reply['error'].get('message'))[:200])
                    return reply.get('result') or {}
        except socket.timeout:
            raise CdpError('the browser did not answer in time') from None

    def event(self, method):
        """The tab's next `method` event (or the one call(keep=method) held), its params; within the session's timeout,
        however many other events come in between."""
        end = time.monotonic() + self.timeout
        try:
            while time.monotonic() < end:
                reply, self.kept = getattr(self, 'kept', None) or json.loads(self.ws.receive()), None
                if reply.get('method') == method:
                    return reply.get('params') or {}
            raise socket.timeout
        except socket.timeout:
            raise CdpError('the browser did not answer in time') from None

    def run(self, fn, *args, context=None):
        """Call a JavaScript function (source text) with JSON arguments, passed as values, not written into the
        script. Returns its JSON value. context: an execution context's id (a frame's world) instead of the tab's
        own page."""
        where = {'executionContextId': context} if context else {
            'objectId': self.call('Runtime.evaluate', {'expression': 'globalThis'})['result']['objectId']}
        result = self.call('Runtime.callFunctionOn', {'functionDeclaration': fn, **where, 'returnByValue': True,
                                                      'awaitPromise': True, 'arguments': [{'value': a} for a in args]})
        if result.get('exceptionDetails'):
            raise CdpError('script failed')  # no details: they could quote what the script was given
        return (result.get('result') or {}).get('value')
