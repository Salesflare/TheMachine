"""The Machine's browser tool in the owner's own Chrome (machine/browser_control.py): the switch OpenClaw attaches to
passes through to the Machine's own browser, or answers as a browser whose only pages are the extension's tabs; what
never reaches the owner's Chrome; Stop, the owner's choice, borrowing, a removed token; the upgrade at
/api/browser/control; the one line a task's steps get. A stand-in extension on a socket pair; offline, 127.0.0.1 only.
The end-to-end case drives a real (fenced, headless) Chromium with Playwright through the switch and a stand-in
extension that does what chrome.debugger does (tests/browser_control_e2e.mjs)."""
import base64
import email.message
import json
import os
from pathlib import Path
import shutil
import socket
import struct
import subprocess
import tempfile
import threading
import time
import types
import unittest

from machine import browser_control as bc
from machine import browser as machine_browser
from machine.sources import browser_history as bh
from machine.web.handler import make_handler
import machine.main as machine_main
from machine.runs import preparation_state

ROOT = Path(__file__).resolve().parent.parent
TOKEN = 'tmbr1_' + 'A' * 43
CONFIG = {'accounts': [{'id': 'browser', 'service': 'browser', 'transport': 'extension', 'boundary': 'personal:browser'}]}


def frame(payload, opcode=1, mask=True):
    """A client's frame (masked), as a browser or Playwright sends it."""
    key = os.urandom(4) if mask else b''
    n = len(payload)
    head = bytes([0x80 | opcode])
    head += bytes([(0x80 if mask else 0) | n]) if n < 126 else bytes([(0x80 if mask else 0) | 126]) + struct.pack('>H', n) \
        if n < 65536 else bytes([(0x80 if mask else 0) | 127]) + struct.pack('>Q', n)
    body = bytes(b ^ key[i % 4] for i, b in enumerate(payload)) if mask else payload
    return head + key + body


class Socket:
    """A client end: masked frames out, the server's frames in."""

    def __init__(self, sock, rest=b''):
        self.sock, self.data = sock, rest
        self.sock.settimeout(5)

    def exact(self, n):
        while len(self.data) < n:
            chunk = self.sock.recv(65536)
            if not chunk:
                raise EOFError
            self.data += chunk
        out, self.data = self.data[:n], self.data[n:]
        return out

    def send(self, message):
        self.sock.sendall(frame(json.dumps(message).encode()))

    def recv(self):
        """The next message, or None once the other side closed."""
        while True:
            try:
                head = self.exact(2)
            except (EOFError, OSError):
                return None
            n = head[1] & 0x7f
            n = struct.unpack('>H', self.exact(2))[0] if n == 126 else struct.unpack('>Q', self.exact(8))[0] if n == 127 else n
            data = self.exact(n)
            if head[0] & 0x0f == 8:
                return None
            if head[0] & 0x0f == 1:
                return json.loads(data)


class Extension(Socket):
    """The extension's side: answers calls as chrome.debugger would, for tabs it opened."""

    def __init__(self, prefer='computer', stopped=False, still=None, tabs=(), keep=None, hello_fields=None):
        mine, theirs = socket.socketpair()
        super().__init__(mine)
        self.calls, self.next, self.alive, self.reply_with = [], 100, True, None
        def serve():
            try:
                bc.serve(theirs.makefile('rb'), theirs, 'device', still, keep)
            finally:
                theirs.close()
        self.thread = threading.Thread(target=serve, daemon=True)
        self.thread.start()
        self.send({'type': 'hello', 'prefer': prefer, 'stopped': stopped, 'product': 'Chrome/146.0.0.0', 'ua': 'Mozilla/5.0 Test',
                   'label': 'Chrome on Linux', 'tabs': [{'tab': t, 'info': {'targetId': f'T{t}', 'url': 'https://a.example/', 'title': 'A'}}
                                                        for t in tabs], **(hello_fields or {})})
        self.answers = threading.Thread(target=self.answer, daemon=True)
        self.answers.start()
        for _ in range(100):
            if bc.connected():
                break
            time.sleep(0.02)

    def answer(self):
        while (message := self.recv()) is not None:
            if message.get('type') != 'call':
                self.calls.append(message)
                continue
            self.calls.append(message)
            op, args = message['op'], message['args']
            if op == 'open':
                self.next += 1
                result = {'tab': self.next, 'info': {'targetId': f'T{self.next}', 'url': args['url'], 'title': ''}}
            elif op == 'cdp':
                result = self.reply_with or {'result': {'type': 'string', 'value': args['method']}, 'echo': args['tab']}
            else:
                result = {}
            self.send({'type': 'reply', 'id': message['id'], 'result': result})
        self.alive = False

    def ops(self, op):
        return [c['args'] for c in self.calls if c.get('type') == 'call' and c['op'] == op]

    def close(self):
        try:
            self.sock.shutdown(socket.SHUT_RDWR)
        except OSError:
            pass
        self.thread.join(5)
        self.answers.join(5)
        self.sock.close()


class Upstream(threading.Thread):
    """The Machine's own browser's DevTools, faked: answers each request with what it got."""

    def __init__(self):
        super().__init__(daemon=True)
        self.server = socket.socket()
        self.server.bind(('127.0.0.1', 0))
        self.server.listen()
        self.port, self.got = self.server.getsockname()[1], []

    def run(self):
        while True:
            try:
                conn, _ = self.server.accept()
            except OSError:
                return
            data = b''
            conn.settimeout(5)
            try:
                while b'\r\n\r\n' not in data:
                    data += conn.recv(4096)
                self.got.append(data)
                if data.startswith(b'GET /hold'):  # a connection that stays, quiet
                    conn.settimeout(None)
                    while conn.recv(4096):
                        pass
                body = json.dumps({'own': True, 'path': data.split(b' ')[1].decode()}).encode()
                conn.sendall(b'HTTP/1.1 200 OK\r\nContent-Length: %d\r\nConnection: close\r\n\r\n%s' % (len(body), body))
            except OSError:
                pass
            conn.close()


class Base(unittest.TestCase):
    def setUp(self):
        bc.reset()
        self.addCleanup(bc.reset)
        self.upstream = Upstream()
        self.upstream.start()
        self.addCleanup(self.upstream.server.close)
        self.switch = bc.Switch(0, self.upstream.port)
        threading.Thread(target=self.switch.serve_forever, daemon=True).start()
        self.addCleanup(self.switch.server_close)
        self.addCleanup(self.switch.shutdown)
        self.port = self.switch.server_address[1]

    def http(self, path, method='GET', **headers):
        sock = socket.create_connection(('127.0.0.1', self.port), 5)
        try:
            head = {'Host': f'127.0.0.1:{self.port}', **headers}
            sock.sendall((f'{method} {path} HTTP/1.1\r\n' + ''.join(f'{k}: {v}\r\n' for k, v in head.items() if v is not None) + '\r\n').encode())
            data = b''
            while chunk := sock.recv(65536):
                data += chunk
        finally:
            sock.close()
        head, _, body = data.partition(b'\r\n\r\n')
        return int(head.split(b' ')[1]), json.loads(body) if body.startswith((b'{', b'[')) else body

    def socket(self, path=None, **headers):
        sock = socket.create_connection(('127.0.0.1', self.port), 5)
        key = base64.b64encode(os.urandom(16)).decode()
        head = {'Host': f'127.0.0.1:{self.port}', 'Upgrade': 'websocket', 'Connection': 'Upgrade', 'Sec-WebSocket-Key': key,
                'Sec-WebSocket-Version': '13', **headers}
        sock.sendall((f'GET {path or "/devtools/browser/" + bc.BROWSER_TARGET} HTTP/1.1\r\n'
                      + ''.join(f'{k}: {v}\r\n' for k, v in head.items()) + '\r\n').encode())
        data = b''
        while b'\r\n\r\n' not in data:
            chunk = sock.recv(4096)
            if not chunk:
                break
            data += chunk
        head, _, rest = data.partition(b'\r\n\r\n')
        self.assertIn(b' 101 ', head.split(b'\r\n')[0])
        client = Socket(sock, rest)
        self.addCleanup(sock.close)
        return client

    def extension(self, **kwargs):
        ext = Extension(**kwargs)
        self.addCleanup(ext.close)
        return ext

    def call(self, client, method, params=None, session=None, ident=[0]):
        ident[0] += 1
        client.send({'id': ident[0], 'method': method, 'params': params or {}, **({'sessionId': session} if session else {})})
        events = []
        while (message := client.recv()) is not None:
            if message.get('id') == ident[0]:
                return message, events
            events.append(message)
        return None, events


class Rules(unittest.TestCase):
    def test_only_the_pages_own_commands_reach_the_owners_chrome(self):
        for method in ('Page.navigate', 'Runtime.evaluate', 'Input.dispatchMouseEvent', 'DOM.getDocument', 'Network.enable',
                       'Accessibility.getFullAXTree', 'Page.captureScreenshot', 'Emulation.setDeviceMetricsOverride'):
            self.assertTrue(bc.allowed(method), method)
        for method in ('Network.getAllCookies', 'Network.getCookies', 'Network.setCookie', 'Network.clearBrowserCookies', 'Storage.getCookies',
                       'Storage.clearDataForOrigin', 'IndexedDB.requestData', 'DOMStorage.getDOMStorageItems', 'CacheStorage.requestEntries',
                       'ServiceWorker.enable', 'Browser.close', 'SystemInfo.getInfo', 'Target.createTarget', 'Target.attachToTarget',
                       'DOM.setFileInputFiles', 'Page.setDownloadBehavior', 'Network.loadNetworkResource', 'Extensions.loadUnpacked',
                       'Autofill.trigger', 'WebAuthn.enable', 'Security.setIgnoreCertificateErrors', 'Tethering.bind', 'PWA.install'):
            self.assertFalse(bc.allowed(method), method)
        for url, ok in (('https://a.example/', True), ('http://a.example/x', True), ('about:blank', True), ('file:///etc/passwd', False),
                        ('chrome://settings', False), ('javascript:alert(1)', False), ('data:text/html,x', False), ('', False)):
            self.assertEqual(bc.web_address(url), ok, url)
        # Never the owner's own computer or network, however it is spelled
        for url in ('http://localhost:8080/', 'http://127.0.0.1/', 'http://127.1/', 'http://0x7f.0.0.1/', 'http://2130706433/',
                    'http://[::1]/', 'http://[::ffff:127.0.0.1]/', 'http://10.1.2.3/', 'http://192.168.1.1/', 'http://169.254.169.254/',
                    'http://100.101.102.103/', 'http://[fe80::1]/', 'http://printer/', 'http://nas.local/', 'http://app.localhost/',
                    'http://0.0.0.0/', 'http://router.home.arpa/'):
            self.assertFalse(bc.web_address(url), url)
        for url in ('https://8.8.8.8/', 'https://example.com/', 'https://[2606:4700::1111]/'):
            self.assertTrue(bc.web_address(url), url)

    def test_the_token_comes_from_the_one_subprotocol_exactly(self):
        def of(*values):
            headers = email.message.Message()
            for value in values:
                headers['Sec-WebSocket-Protocol'] = value
            return bc.token_of(headers)
        self.assertEqual(of('tm-browser-control.1, ' + TOKEN), TOKEN)
        self.assertEqual(of('tm-browser-control.1,' + TOKEN), TOKEN)
        for values in ((), ('tm-browser-control.1, ' + TOKEN,) * 2, (TOKEN,), ('tm-browser-control.1',), ('tm-browser-control.2, ' + TOKEN,),
                       (' tm-browser-control.1, ' + TOKEN,), ('tm-browser-control.1,  ' + TOKEN,)):
            self.assertNotEqual(of(*values), TOKEN, values)


class Switch(Base):
    def test_without_the_extension_everything_goes_to_the_machines_own_browser(self):
        self.assertEqual(self.http('/json/version'), (200, {'own': True, 'path': '/json/version'}))
        self.assertEqual(self.http('/devtools/browser/x', Upgrade='websocket', Connection='Upgrade')[1]['own'], True)
        self.assertEqual(len(self.upstream.got), 2)
        self.assertIn(f'Host: 127.0.0.1:{self.port}'.encode(), self.upstream.got[0])  # Chrome builds its addresses from it

    def test_a_web_page_never_reaches_it(self):
        for ext in (None, 'connected'):
            if ext:
                self.extension()
            for headers in ({'Origin': 'https://evil.example'}, {'Origin': 'null'}, {'Host': 'evil.example:9230'},
                            {'Host': 'rebind.example'}, {'Host': None}):
                self.assertEqual(self.http('/json/version', **headers)[0], 403, (ext, headers))
        self.assertEqual(self.upstream.got, [])

    def test_the_extensions_tabs_are_the_only_pages(self):
        self.extension(tabs=(7,))
        status, version = self.http('/json/version')
        self.assertEqual((status, version['Browser'], version['webSocketDebuggerUrl']),
                         (200, 'Chrome/146.0.0.0', f'ws://127.0.0.1:{self.port}/devtools/browser/{bc.BROWSER_TARGET}'))
        status, tabs = self.http('/json/list')
        self.assertEqual([(t['id'], t['url'], t['webSocketDebuggerUrl']) for t in tabs],
                         [('T7', 'https://a.example/', f'ws://127.0.0.1:{self.port}/devtools/page/T7')])
        self.assertEqual(self.http('/json/new?https://b.example/')[0], 405)  # PUT, as Chrome
        status, opened = self.http('/json/new?https://b.example/', 'PUT')
        self.assertEqual((status, opened['id'], opened['url']), (200, 'T101', 'https://b.example/'))
        self.assertEqual(self.http('/json/new?file:///etc/passwd', 'PUT')[0], 403)
        self.assertEqual(self.http('/json/activate/T101'), (200, b'Target activated'))
        self.assertEqual(self.http('/json/close/T101'), (200, b'Target is closing'))
        self.assertEqual(self.http('/json/close/T999')[0], 404)  # never a tab it didn't open
        self.assertEqual(self.upstream.got, [])

    def test_playwrights_way_in_and_the_page_commands(self):
        ext = self.extension(tabs=(7,))
        client = self.socket()
        reply, _ = self.call(client, 'Browser.getVersion')
        self.assertEqual(reply['result']['product'], 'Chrome/146.0.0.0')
        reply, events = self.call(client, 'Target.setAutoAttach', {'autoAttach': True, 'waitForDebuggerOnStart': True, 'flatten': True})
        attached = client.recv()  # the tab it has, after the answer
        self.assertEqual((attached['method'], attached['params']['targetInfo']['targetId'], attached['params']['targetInfo']['browserContextId']),
                         ('Target.attachedToTarget', 'T7', bc.CONTEXT))
        session = attached['params']['sessionId']
        reply, events = self.call(client, 'Target.createTarget', {'url': 'about:blank'})
        self.assertEqual(reply['result'], {'targetId': 'T101'})
        self.assertEqual([(e['method'], e['params']['targetInfo']['targetId']) for e in events], [('Target.attachedToTarget', 'T101')])  # first
        reply, _ = self.call(client, 'Runtime.evaluate', {'expression': '1+1'}, session)
        # of an answer only what the table names
        self.assertEqual((reply['sessionId'], reply['result']), (session, {'result': {'type': 'string', 'value': 'Runtime.evaluate'}}))
        self.assertEqual(ext.ops('cdp')[-1], {'tab': 7, 'method': 'Runtime.evaluate', 'params': {'expression': '1+1'}})
        self.call(client, 'Page.createIsolatedWorld', {'frameId': 'F', 'worldName': 'utility', 'grantUniveralAccess': True}, session)
        self.assertEqual(ext.ops('cdp')[-1]['params'], {'frameId': 'F', 'worldName': 'utility'})  # never a world that reaches other sites
        before = len(ext.ops('cdp'))
        for method, params in (('Network.getAllCookies', {}), ('Storage.getCookies', {}), ('DOM.setFileInputFiles', {'files': ['/etc/passwd']}),
                               ('Page.navigate', {'url': 'file:///etc/passwd'}), ('IndexedDB.requestDatabaseNames', {'securityOrigin': 'https://b.example'}),
                               ('Target.createTarget', {'url': 'about:blank'}),
                               # a file in a drag, or an object where the table takes a plain value
                               ('Input.dispatchDragEvent', {'type': 'drop', 'x': 1, 'y': 1, 'data': {'items': [], 'files': ['/etc/passwd']}}),
                               ('Runtime.evaluate', {'expression': {'toString': '1'}})):
            reply, _ = self.call(client, method, params, session)
            self.assertEqual(reply['error']['message'], bc.NOT_HERE, method)
        for method in ('Storage.getCookies', 'Browser.close', 'Target.createBrowserContext', 'SystemInfo.getInfo'):
            self.assertEqual(self.call(client, method)[0]['error']['message'], bc.NOT_HERE, method)
        self.assertEqual(self.call(client, 'Target.createTarget', {'url': 'file:///etc/passwd'})[0]['error']['message'], bc.NOT_HERE)
        self.assertEqual(self.call(client, 'Target.createTarget', {'url': 'http://127.0.0.1:9/'})[0]['error']['message'], bc.NOT_HERE)
        self.assertEqual(len(ext.ops('cdp')), before)  # none of them reached the extension
        self.assertEqual(self.call(client, 'Target.attachToTarget', {'targetId': 'OWNERS-TAB', 'flatten': True})[0]['error']['message'],
                         'No target with given id found')
        # the extension's events reach the tab's sessions; a tab that goes, its session with it
        ext.send({'type': 'event', 'tab': 7, 'method': 'Page.loadEventFired', 'params': {'timestamp': 1}})
        self.assertEqual(client.recv(), {'method': 'Page.loadEventFired', 'params': {'timestamp': 1}, 'sessionId': session})
        ext.send({'type': 'gone', 'tab': 7})
        self.assertEqual(client.recv(), {'method': 'Target.detachedFromTarget', 'params': {'sessionId': session, 'targetId': 'T7'}})
        self.assertEqual(self.call(client, 'Runtime.evaluate', {}, session)[0]['error']['message'], 'No session with given id')

    def test_an_old_extensions_private_opt_in_does_not_allow_private_pages(self):
        ext = self.extension(tabs=(7,), hello_fields={'private': True})
        client = self.socket()
        reply, _ = self.call(client, 'Target.attachToTarget', {'targetId': 'T7', 'flatten': True})
        session = reply['result']['sessionId']
        url = 'http://localhost:8080/'
        self.assertEqual(self.http('/json/new?' + url, 'PUT')[0], 403)
        self.assertEqual(self.call(client, 'Target.createTarget', {'url': url})[0]['error']['message'], bc.NOT_HERE)
        self.assertEqual(self.call(client, 'Page.navigate', {'url': url}, session)[0]['error']['message'], bc.NOT_HERE)
        self.assertEqual(ext.ops('open'), [])
        self.assertEqual(ext.ops('cdp'), [])

    def test_a_second_browser_session_for_playwrights_cdp_sessions(self):
        self.extension(tabs=(7,))
        client = self.socket()
        root = self.call(client, 'Target.attachToBrowserTarget')[0]['result']['sessionId']
        reply, events = self.call(client, 'Target.attachToTarget', {'targetId': 'T7', 'flatten': True}, root)
        self.assertEqual(events[0]['sessionId'], root)
        self.assertEqual(self.call(client, 'Target.getTargetInfo', {}, reply['result']['sessionId'])[0]['result']['targetInfo']['targetId'], 'T7')

    def test_stop_ends_it_at_once_and_the_task_carries_on_in_the_machines_own(self):
        ext = self.extension(tabs=(7,))
        client = self.socket()
        self.call(client, 'Browser.getVersion')
        ext.send({'type': 'state', 'prefer': 'computer', 'stopped': True})
        self.assertIsNone(client.recv())  # closed: OpenClaw connects again
        self.assertEqual(self.http('/json/version')[1]['own'], True)
        self.assertEqual([c[0] for c in bc.changes()], ['machine'])
        self.assertEqual(bc.changes(), [])
        self.assertEqual(bc.status(), {'connected': True, 'prefer': 'computer', 'stopped': True, 'label': 'Chrome on Linux', 'device': 'device'})

    def test_a_message_in_endless_empty_pieces_ends_the_connection(self):
        ext = self.extension(tabs=(7,))
        self.assertIsNotNone(bc.connected())
        piece = lambda first: bytes([0x01 if first else 0x00, 0x80]) + os.urandom(4)  # not the last, masked, empty
        ext.sock.sendall(piece(True) + b''.join(piece(False) for _ in range(bc.FRAGMENTS + 1)))
        for _ in range(200):
            if bc.connected() is None:
                break
            time.sleep(0.02)
        self.assertIsNone(bc.connected())

    def test_the_extension_going_ends_its_connections_too(self):
        ext = self.extension(tabs=(7,))
        client = self.socket()
        self.call(client, 'Browser.getVersion')
        ext.close()
        self.assertIsNone(client.recv())
        self.assertEqual([c[0] for c in bc.changes()], ['machine'])
        self.assertEqual(bc.status(), {'connected': False, 'prefer': None, 'stopped': False, 'label': '', 'device': None})  # nothing kept

    def test_prefer_the_machine_borrows_only_for_a_task(self):
        ext = self.extension(prefer='machine', tabs=(7,))
        self.assertEqual(self.http('/json/version')[1]['own'], True)
        self.assertTrue(bc.can_borrow())
        run = ['waiting']
        look = lambda: (time.sleep(bc.RUN_LOOK + 0.05), bc.borrowed())  # the run's state, read again
        bc.borrow('task-1', lambda: run[0], bc.can_borrow())
        self.assertEqual(self.http('/json/version')[1]['own'], True)  # its retry is queued, not going: nothing changes
        run[0] = 'running'
        look()
        self.assertEqual(self.http('/json/version')[1]['Browser'], 'Chrome/146.0.0.0')
        client = self.socket()
        self.call(client, 'Browser.getVersion')
        self.assertTrue(bc.give_back('task-1'))
        self.assertIsNone(client.recv())  # the borrow's connection closes with it: no later task reuses it
        self.assertEqual(self.http('/json/version')[1]['own'], True)
        # Its run ended, or was canceled or replaced: the borrow ends, and its connections with it
        run[0] = 'running'
        bc.borrow('task-3', lambda: run[0], bc.can_borrow())
        look()
        client = self.socket()
        self.call(client, 'Browser.getVersion')
        run[0] = 'over'
        look()
        self.assertIsNone(client.recv())
        self.assertEqual((self.http('/json/version')[1]['own'], bc.borrowing()), (True, set()))
        bc.borrow('task-2', lambda: 'running', bc.can_borrow(), seconds=0)  # a borrow ends on its own too
        self.assertEqual(self.http('/json/version')[1]['own'], True)
        bc.set_prefer('computer', 'another-computer')  # a row of a browser not connected now: not this one
        self.assertEqual(bc.status()['prefer'], 'machine')
        bc.set_prefer('computer', 'device')
        self.assertEqual(bc.status()['prefer'], 'computer')  # at once, before Chrome says anything
        for _ in range(100):
            if any(c.get('type') == 'prefer' for c in ext.calls):
                break
            time.sleep(0.02)
        self.assertIn({'type': 'prefer', 'prefer': 'computer'}, ext.calls)

    def test_a_borrow_is_bound_to_its_chrome_connection_stop_or_another_chrome_ends_it(self):
        settle = lambda: time.sleep(bc.RUN_LOOK + 0.05)
        a = self.extension(prefer='machine', tabs=(7,))
        at_click = bc.can_borrow()  # Chrome A, as the owner clicked
        self.assertTrue(bc.borrow('task-1', lambda: 'running', at_click))
        settle()
        self.assertTrue(bc.borrowed())
        wait_for = lambda message: next((True for _ in range(100) if message in a.calls or time.sleep(0.02)), False)
        self.assertTrue(wait_for({'type': 'grant', 'active': True}), a.calls)
        # Chrome A stops: the borrow ends for good, also after Let it browse here
        a.send({'type': 'state', 'prefer': 'machine', 'stopped': True})
        for _ in range(100):
            if not bc.borrowing():
                break
            time.sleep(0.02)
        self.assertEqual(bc.borrowing(), set())
        self.assertTrue(wait_for({'type': 'grant', 'active': False}), 'Stop ends the grant in the extension: its tabs close')
        a.send({'type': 'state', 'prefer': 'machine', 'stopped': False})
        settle()
        self.assertFalse(bc.borrowed())
        self.assertFalse(bc.borrow('task-1b', lambda: 'running', at_click), 'a click from before that Stop borrows nothing')
        # Chrome B connects with Prefer my Machine: the retry never moves to it without another click
        at_click = bc.can_borrow()
        self.assertTrue(bc.borrow('task-2', lambda: 'running', at_click))
        b = self.extension(prefer='machine', tabs=(8,))
        for _ in range(100):
            if bc.connected() not in (None, at_click[0]):
                break
            time.sleep(0.02)
        self.assertIsNot(bc.connected(), at_click[0])
        self.assertFalse(bc.borrow('task-2b', lambda: 'running', at_click), 'a click made while Chrome A was there never borrows B')
        self.assertIs(bc.connected() is not None, True)
        settle()
        self.assertFalse(bc.borrowed())
        self.assertEqual((bc.borrowing(), bc.use_computer()), (set(), False))
        self.assertEqual(self.http('/json/version')[1]['own'], True)
        # Stopped, gone or revoked: nothing to borrow with
        b.send({'type': 'state', 'prefer': 'machine', 'stopped': True})
        for _ in range(100):
            if bc.connected().stopped:
                break
            time.sleep(0.02)
        self.assertFalse(bc.borrow('task-3', lambda: 'running', bc.can_borrow()))
        b.send({'type': 'state', 'prefer': 'machine', 'stopped': False})
        for _ in range(100):
            if not bc.connected().stopped:
                break
            time.sleep(0.02)
        self.assertTrue(bc.borrow('task-4', lambda: 'running', bc.can_borrow()))
        bc.revoked('device')
        self.assertEqual(bc.borrowing(), set())
        bc.set_prefer('anything', 'device')

    def test_a_quiet_connection_to_the_other_browser_closes(self):
        self.extension(prefer='machine')
        passed = socket.create_connection(('127.0.0.1', self.port), 5)
        self.addCleanup(passed.close)
        passed.sendall(f'GET /hold HTTP/1.1\r\nHost: 127.0.0.1:{self.port}\r\n\r\n'.encode())
        for _ in range(100):
            if self.upstream.got:
                break
            time.sleep(0.02)
        self.assertTrue(self.upstream.got)
        bc.set_prefer('computer', 'device')
        with bc._lock:
            bc._ext[0].prefer = 'computer'
        self.assertEqual(bc._reroute(), [])  # in use a moment ago: it stays
        with bc._lock:
            for c in bc._clients:
                c.last -= bc.IDLE
        # Quiet for IDLE: closed. By this look, or by the one the extension's connect runs on its own thread (it may
        # come after the lines above), so the test checks the connection, not which look closed it
        bc._reroute()
        passed.settimeout(5)
        self.assertEqual(passed.recv(1), b'')

    def test_a_removed_token_ends_the_connection(self):
        alive = [True]
        ext = self.extension(still=lambda: alive[0])
        alive[0] = False
        with bc._lock:
            bc._ext[0].clock = lambda: time.monotonic() + bc.PING_EVERY
        ext.send({'type': 'ping'})
        for _ in range(100):
            if not ext.alive:
                break
            time.sleep(0.02)
        self.assertIn({'type': 'bye', 'reason': 'removed'}, ext.calls)
        self.assertIsNone(bc.connected())

    def test_the_newest_computer_wins(self):
        first = self.extension()
        self.extension()
        for _ in range(100):
            if not first.alive:
                break
            time.sleep(0.02)
        self.assertIn({'type': 'bye', 'reason': 'replaced'}, first.calls)
        self.assertIsNotNone(bc.connected())


class HeldRequests(Base):
    """Requests of a page that wait for a DevTools client (Fetch.enable) go on when that client goes."""

    def test_they_end_with_the_last_client_that_held_them(self):
        ext = self.extension(tabs=(1,))
        clients = [self.socket(), self.socket(), self.socket()]
        for client, method in zip(clients, ('Fetch.enable', 'Fetch.enable', 'Page.enable')):
            session = self.call(client, 'Target.attachToTarget', {'targetId': 'T1', 'flatten': True})[0]['result']['sessionId']
            self.call(client, method, {}, session)
        ended = lambda: [a for a in ext.ops('cdp') if a['method'] == 'Fetch.disable']  # noqa: E731
        for client in clients:
            self.assertEqual(ended(), [] if client is not clients[2] else ended()[:1])
            client.sock.close()
            time.sleep(0.4)
        self.assertEqual([a['tab'] for a in ended()], [1])


class Guards(Base):
    """What Codex asked of the switch (PR review): no credentials cross, Stop and Remove end it at once, one stalled
    reader never holds the rest."""

    def test_no_cookie_or_credential_crosses(self):
        ext = self.extension(tabs=(7,))
        client = self.socket()
        self.call(client, 'Target.setAutoAttach', {'autoAttach': True, 'waitForDebuggerOnStart': False, 'flatten': True})
        session = client.recv()['params']['sessionId']
        ext.send({'type': 'event', 'tab': 7, 'method': 'Network.requestWillBeSentExtraInfo',
                  'params': {'requestId': '1', 'headers': {'Cookie': 'sid=FIXTURE'}, 'associatedCookies': [{'cookie': {'value': 'FIXTURE'}}]}})
        ext.send({'type': 'event', 'tab': 7, 'method': 'Network.responseReceived',
                  'params': {'requestId': '1', 'hasExtraInfo': True, 'response': {'url': 'https://a.example/', 'status': 200,
                             'headers': {'Set-Cookie': 'sid=FIXTURE', 'Content-Type': 'text/html'}, 'headersText': 'Set-Cookie: sid=FIXTURE',
                             'requestHeaders': {'Authorization': 'Bearer FIXTURE', 'X-Api-Key': 'FIXTURE', 'Accept': '*/*'}}}})
        ext.send({'type': 'event', 'tab': 7, 'method': 'Fetch.requestPaused',
                  'params': {'requestId': '2', 'request': {'url': 'https://a.example/', 'headers': {'cookie': 'sid=FIXTURE'}},
                             'responseHeaders': [{'name': 'set-cookie', 'value': 'sid=FIXTURE'}, {'name': 'Content-Type', 'value': 'text/html'}]}})
        got = [client.recv(), client.recv()]  # the extra-info event never came
        self.assertEqual([m['method'] for m in got], ['Network.responseReceived', 'Fetch.requestPaused'])
        self.assertNotIn('FIXTURE', json.dumps(got))
        self.assertEqual(got[0]['params']['response']['headers'], {'Content-Type': 'text/html'})  # only a body's type and size
        self.assertFalse(got[0]['params']['hasExtraInfo'])  # so Playwright waits for no extra info
        self.assertEqual(got[1]['params']['responseHeaders'], [{'name': 'Content-Type', 'value': 'text/html'}])
        self.assertFalse(bc.allowed('Network.getRequestPostData'))
        for method in ('Fetch.fulfillRequest', 'Fetch.continueResponse', 'Network.continueInterceptedRequest', 'Storage.setCookies'):
            self.assertFalse(bc.allowed(method), method)  # an answer of its own could set the owner's cookies
        for method in ('Fetch.enable', 'Fetch.continueRequest', 'Fetch.failRequest', 'Fetch.continueWithAuth'):
            self.assertTrue(bc.allowed(method), method)

    def test_a_signed_address_crosses_without_its_key(self):
        # One rule for headers, events and tabs (shown_url): where it is, never what opens it
        ext = self.extension(tabs=(7,))
        signed = 'https://files.example/download?token=FIXTURE&name=report.pdf'
        status, opened = self.http('/json/new?' + signed, 'PUT')
        self.assertEqual((status, opened['url']), (200, 'https://files.example/download?token=&name='))
        self.assertNotIn('FIXTURE', json.dumps(self.http('/json/list')[1]))
        client = self.socket()
        self.call(client, 'Target.setAutoAttach', {'autoAttach': True, 'waitForDebuggerOnStart': False, 'flatten': True})
        client.recv()
        ext.send({'type': 'event', 'tab': 7, 'method': 'Network.requestWillBeSent',
                  'params': {'requestId': '3', 'documentURL': 'https://login.example/continue?ticket=FIXTURE',
                             'request': {'url': 'https://s3.example/k.pdf?X-Amz-Signature=FIXTURE&X-Amz-Expires=300', 'urlFragment': '#access_token=FIXTURE',
                                         'headers': {'Referer': 'https://login.example/?code=FIXTURE', 'Accept': '*/*'}},
                             'redirectResponse': {'url': 'https://u:FIXTURE@files.example/', 'status': 302,
                                                  'headers': {'Location': signed, 'Content-Type': 'text/html'}}}})
        got = next(m for m in iter(client.recv, None) if m.get('method') == 'Network.requestWillBeSent')['params']
        self.assertNotIn('FIXTURE', json.dumps(got))
        self.assertEqual(got['request']['url'], 'https://s3.example/k.pdf?X-Amz-Signature=&X-Amz-Expires=')
        self.assertEqual((got['request']['headers'], got['redirectResponse']['headers']), ({}, {'Content-Type': 'text/html'}))  # a body's type and size only

    def test_only_what_the_table_names_crosses_the_cases_the_extension_passes_too(self):
        cases = json.loads((Path(bc.__file__).resolve().parent.parent / 'extension/tests/cdp-cases.json').read_text())
        for url, shown in cases['urls']:
            self.assertEqual(bc.shown_url(url), shown, url)
        for case in cases['events']:
            self.assertEqual(bc.event_params(case['method'], case['params']), case['shown'], case['method'])
        for case in cases['results']:
            self.assertEqual(bc.result(case['method'], case['result']), case['shown'], case['method'])
        for case in cases['params']:
            self.assertEqual(bc.sent_params(case['method'], case['params']), case['sent'], case['method'])
        for method in cases['refused']:
            self.assertFalse(bc.allowed(method), method)
        self.assertNotIn('FIXTURE', json.dumps([c['shown'] for c in cases['events'] + cases['results']] + [u[1] for u in cases['urls']]))
        # Every command names its params; one the table doesn't name sends none (never all of them)
        self.assertEqual(set(bc.SCHEMA['params']), set(bc.SCHEMA['commands']))
        self.assertEqual(bc.sent_params('Page.unlisted', {'url': 'https://a.example/'}), {})
        # A return address in a query value never crosses, encoded or not; only the table's names keep a value
        for url in ('https://app.example/start?next=%2Fr%2F7d2c1f9e-3b4a-4c5d-8e6f-0a1b2c3d4e5f%2F', '/done?continue=https://app.example/r/x'):
            self.assertNotIn('/r/', bc.shown_url(url).partition('?')[2], url)
        # and through the switch: an event, an answer, a command's params
        ext = self.extension(tabs=(7,))
        client = self.socket()
        self.call(client, 'Target.setAutoAttach', {'autoAttach': True, 'waitForDebuggerOnStart': False, 'flatten': True})
        session = client.recv()['params']['sessionId']
        for case in cases['events']:
            ext.send({'type': 'event', 'tab': 7, 'method': case['method'], 'params': case['params']})
        shown = [c for c in cases['events'] if c['shown'] is not None]
        got = [client.recv() for _ in shown]
        self.assertEqual([(m['method'], m['params']) for m in got], [(c['method'], c['shown']) for c in shown])
        ext.reply_with = {'node': cases['results'][0]['result']['node'], 'cookies': [{'value': 'FIXTURE'}]}
        answered = self.call(client, 'DOM.describeNode', {'nodeId': 1}, session=session)[0]
        self.assertEqual(answered['result'], cases['results'][0]['shown'])
        self.call(client, 'Page.createIsolatedWorld', {'frameId': 'F', 'grantUniveralAccess': True}, session=session)
        self.assertEqual(ext.ops('cdp')[-1]['params'], {'frameId': 'F'})

    def test_stop_and_remove_refuse_calls_at_once(self):
        ext = self.extension(tabs=(7,))
        ext.send({'type': 'state', 'prefer': 'computer', 'stopped': True})
        for _ in range(100):
            if bc.connected().stopped:
                break
            time.sleep(0.02)
        with self.assertRaises(bc.ControlError) as refused:
            bc.connected().ask('open', {'url': 'about:blank'}, timeout=2)
        self.assertEqual(str(refused.exception), 'Stopped')
        self.assertEqual(ext.ops('open'), [])
        ext.send({'type': 'state', 'prefer': 'computer', 'stopped': False})
        for _ in range(100):
            if not bc.connected().stopped:
                break
            time.sleep(0.02)
        bc.revoked('another-device')
        self.assertIsNotNone(bc.connected())
        live = bc.connected()
        bc.revoked('device')  # Remove on the card: the live connection goes now, not at its next check
        self.assertIsNone(bc.connected())
        with self.assertRaises(bc.ControlError):
            live.ask('open', {'url': 'about:blank'}, timeout=2)
        for _ in range(100):
            if not ext.alive:
                break
            time.sleep(0.02)
        self.assertFalse(ext.alive)  # closed, with no goodbye that could wait on a write
        self.assertEqual(ext.ops('open'), [])

    def test_a_token_removed_since_is_checked_before_a_call(self):
        alive = [True]
        ext = self.extension(still=lambda: alive[0], tabs=(7,))
        alive[0] = False
        live = bc.connected()
        live.checked -= bc.PING_EVERY
        with self.assertRaises(bc.ControlError):
            live.ask('open', {'url': 'about:blank'}, timeout=2)
        self.assertEqual(ext.ops('open'), [])
        self.assertIsNone(bc.connected())

    def test_a_stalled_reader_never_holds_stop(self):
        original = bc.WRITE_WAIT
        bc.WRITE_WAIT = 1
        self.addCleanup(setattr, bc, 'WRITE_WAIT', original)
        ext = self.extension(tabs=(7,))
        client = self.socket()
        client.sock.setsockopt(socket.SOL_SOCKET, socket.SO_RCVBUF, 4096)
        self.call(client, 'Target.setAutoAttach', {'autoAttach': True, 'waitForDebuggerOnStart': False, 'flatten': True})
        client.recv()
        big = 'x' * 60000
        for i in range(120):  # far more than the socket buffers hold; the client reads none of it
            ext.send({'type': 'event', 'tab': 7, 'method': 'Page.frameNavigated', 'params': {'n': i, 'pad': big}})
        ext.send({'type': 'state', 'prefer': 'computer', 'stopped': True})
        began = time.monotonic()
        while time.monotonic() - began < 15 and not (bc.connected() and bc.connected().stopped):
            time.sleep(0.05)
        self.assertTrue(bc.status()['stopped'])
        self.assertLess(time.monotonic() - began, 10)

    def test_tabs_and_sessions_have_a_ceiling(self):
        ext = self.extension(tabs=range(1, bc.TABS + 5))
        with bc._lock:
            self.assertEqual(len(bc.connected().tabs), bc.TABS)
        client = self.socket()
        for _ in range(100):  # registered just after its 101
            if bc._emulated():
                break
            time.sleep(0.02)
        with bc._lock:
            client_side = bc._emulated()[0]
            client_side.sessions.update({f'S{i}': ('browser', None) for i in range(bc.SESSIONS)})
        self.assertEqual(self.call(client, 'Target.attachToBrowserTarget')[0]['error']['message'], 'Too many sessions')
        self.assertTrue(ext.alive)


class Borrowing(unittest.TestCase):
    """Prefer my Machine: a task borrows the owner's Chrome only on the owner's click in the sign-in dialog, offered when
    the site refused the Machine's own browser's sign-in, and only while no other run is going."""

    def test_only_the_owners_click_on_a_refusal_borrows_and_only_while_its_retry_runs(self):
        self.assertTrue(machine_browser.signin_rejected('https://accounts.google.com/v3/signin/rejected?continue=x'))
        self.assertTrue(machine_browser.signin_rejected('https://accounts.google.com/signin/rejected'))
        for url in ('https://accounts.google.com/v3/signin/challenge/ipp?x=1', 'https://accounts.google.com/signin/rejectedx',
                    'https://evil.example/accounts.google.com/signin/rejected', 'https://wise.com/login'):
            self.assertFalse(machine_browser.signin_rejected(url), url)
        for url in ('https://accounts.google.com/v3/signin/identifier?flowName=x', 'https://accounts.google.com/signin/v2/challenge/pwd',
                    'https://accounts.google.com/ServiceLogin?service=mail'):
            self.assertTrue(machine_browser.signin_step(url), url)
        for url in ('https://accounts.google.com/v3/signin/rejected', 'https://evil.example/accounts.google.com/signin/identifier'):
            self.assertFalse(machine_browser.signin_step(url), url)
        import machine.app.browser as app_browser
        temp = tempfile.TemporaryDirectory()
        self.addCleanup(temp.cleanup)
        store = machine_main.Store(Path(temp.name) / 'events.sqlite3')
        with store.connect() as db:
            # What a run wrote never decides it: an SMS code prompt says "blocked" too
            for task, job, reason in (('s1', 'j1', 'Sign-in blocked. Enter the six-digit number sent by SMS.'),
                                      ('s2', 'j2', 'Waiting on the sign-in')):
                db.execute("INSERT INTO preparations(suggestion_id,decision_id,job_id,status,reason,created_at,updated_at) VALUES(?,?,?,'blocked',?,'x','x')",
                           (task, 'd' + task, job, reason))
        tabs = [{'id': 'T1', 'url': 'https://accounts.google.com/v3/signin/challenge/ipp'},  # s1: the code step, on its tab
                {'id': 'T2', 'url': 'https://accounts.google.com/v3/signin/rejected?continue=x'},  # s2: Google refused this browser
                {'id': 'T3', 'url': 'https://accounts.google.com/v3/signin/rejected'}]  # a tab of no task's: says nothing of s1
        runner = object.__new__(type('Runner', (), {}))  # a BrowserApp's state, without the rest
        asked = []
        class Decide:  # as Store.decide's Try again: the retry queued under a new job, check and then in its transaction
            connect = store.connect
            def decide(self, suggestion_id, choice, feedback, decision_id, source, check=None, then=None):
                asked.append(suggestion_id)
                with store.connect() as db:
                    check(db)
                    db.execute("UPDATE preparations SET decision_id=?,job_id=?,status='queued' WHERE suggestion_id=?", (decision_id, retry[0], suggestion_id))
                    then(db, {})
        retry = ['j2b']
        runner.store = Decide()
        runner.signin_tabs = lambda: tabs
        runner.fresh_signin = lambda task, waits: None
        # As the real one: the blocked run's own tab IDs, and every tab of the site
        runner.signin_tabs_of = lambda task, job, page, found: ({'T1'} if task == 's1' else set(), list(found))
        runner.signin_created = {'s2': {'job': 'j2', 'tab': 'T2', 'tried': True}}  # s2's sign-in dialog opened T2, for its blocked run j2
        runner.borrow_run = lambda task: app_browser.BrowserApp.borrow_run(runner, task)
        runner.signin_tried = lambda found: app_browser.BrowserApp.signin_tried(runner, found)
        bc.reset()
        self.addCleanup(bc.reset)
        from machine.owner_error import OwnerError
        live = types.SimpleNamespace(stopped=False, stops=0, prefer='machine', gone=threading.Event(), grant=lambda on: None)  # the Chrome connected now
        original = bc.can_borrow
        bc.can_borrow = lambda: (live, 0)
        self.addCleanup(setattr, bc, 'can_borrow', original)
        bc._ext[0] = live
        self.addCleanup(bc._ext.__setitem__, 0, None)
        offer = lambda task: app_browser.BrowserApp.signin_refused(runner, task)
        click = lambda task, token: app_browser.BrowserApp.borrow_on_click(runner, task, token)
        runner.signin_watch_done = lambda job: app_browser.BrowserApp.signin_watch_done(runner, job)
        # Offers come only for the tab the dialog made for this exact blocked run, seen at the sign-in's step first
        runner.signin_created = {}
        runner.signin_opened = {'s2': 'T3'}  # a refusal tab the dialog only found (another task's) says nothing about s2
        self.assertIsNone(offer('s2'))
        runner.signin_created = {'s2': {'job': 'j2', 'tab': 'T9', 'tried': True}}  # closed now, while another refusal tab is open
        self.assertIsNone(offer('s2'))
        runner.signin_created = {'s2': {'job': 'j1old', 'tab': 'T2', 'tried': True}}  # made for an earlier run of the task
        self.assertIsNone(offer('s2'))
        runner.signin_created = {'s2': {'job': 'j2', 'tab': 'T2', 'tried': False}}  # landed on the refusal page directly
        self.assertIsNone(offer('s2'))
        # The email step seen in that tab first, then the refusal: offered, nothing more
        tabs[1]['url'] = 'https://accounts.google.com/v3/signin/identifier?continue=x'
        self.assertIsNone(offer('s2'))
        self.assertTrue(runner.signin_created['s2']['tried'])
        tabs[1]['url'] = 'https://accounts.google.com/v3/signin/rejected?continue=x'
        token = offer('s2')
        self.assertTrue(token)
        self.assertEqual(offer('s2'), token, 'one offer per blocked run')
        self.assertEqual((asked, bc.borrowing()), ([], set()), 'a refusal alone borrows nothing')
        # Not while the owner's Chrome can't be borrowed (Prefer this computer: it is used anyway; Stop; not connected)
        bc.can_borrow = lambda: None
        self.assertIsNone(offer('s2'))
        bc.can_borrow = original
        # A click with another offer, or for another task, borrows nothing
        with self.assertRaises(OwnerError):
            click('s2', 'not-the-offer')
        with self.assertRaises(OwnerError):
            click('s1', token)
        # The refusal tab closed or moved on after the offer: the click borrows nothing, and the offer is gone
        tabs[1]['url'] = 'https://accounts.google.com/v3/signin/identifier'
        with self.assertRaises(OwnerError):
            click('s2', token)
        self.assertEqual((asked, bc.borrowing()), ([], set()))
        tabs[1]['url'] = 'https://accounts.google.com/v3/signin/rejected?continue=x'
        self.assertIsNone(offer('s2'))
        runner.signin_created = {'s2': {'job': 'j2', 'tab': 'T2', 'tried': True}}
        token = offer('s2')
        # Not while another run is going (the offer stays for the click after)
        with store.connect() as db:
            db.execute("INSERT INTO preparations(suggestion_id,decision_id,job_id,status,created_at,updated_at) VALUES('s3','ds3','j3','running','x','x')")
        self.assertEqual(offer('s2'), token)
        runner.signin_created['s2']['offer'] = token
        with store.connect() as db:
            db.execute("UPDATE preparations SET status='done' WHERE job_id='j3'")
        # Another Chrome connects while the click reads the refusal tab: nothing is borrowed, from either
        other = types.SimpleNamespace(stopped=False, stops=0, prefer='machine', gone=threading.Event(), grant=lambda on: None)
        read = runner.signin_tabs
        runner.signin_tabs = lambda: (bc._ext.__setitem__(0, other), read())[1]
        with self.assertRaises(OwnerError):
            click('s2', token)
        self.assertEqual((asked, bc.borrowing()), ([], set()))
        runner.signin_tabs, bc._ext[0] = read, live
        runner.signin_created = {'s2': {'job': 'j2', 'tab': 'T2', 'tried': True}}
        token = offer('s2')
        # The owner's click: the exact blocked run tried again in their Chrome, the offer used up
        self.assertEqual(click('s2', token), {'borrowed': True})
        self.assertEqual((asked, bc.borrowing()), (['s2'], {'s2'}))
        self.assertEqual(runner.signin_created, {}, 'used once')
        with self.assertRaises(OwnerError):
            click('s2', token)
        self.assertEqual(asked, ['s2'])
        def state(status):
            with store.connect() as db:
                db.execute("UPDATE preparations SET status=? WHERE job_id='j2b'", (status,))
            return app_browser.BrowserApp.borrow_run(runner, 's2')
        self.assertEqual(state('queued'), 'waiting')  # queued: routing stays as it was
        self.assertEqual(state('running'), 'running')
        self.assertEqual(state('cancelled'), 'over')  # dismissed or ended: given back
        with store.connect() as db:
            db.execute("UPDATE preparations SET job_id='j2c',status='running' WHERE suggestion_id='s2'")
        self.assertEqual(app_browser.BrowserApp.borrow_run(runner, 's2'), 'over')  # another run replaced it
        bc._ext[0] = None
        bc.reset()
        bc._ext[0] = live
        # The owner's own Try again got in first: the blocked run moved on, so the click borrows nothing
        with store.connect() as db:
            db.execute("UPDATE preparations SET decision_id='dj2',job_id='j2',status='blocked' WHERE suggestion_id='s2'")
        runner.signin_created = {'s2': {'job': 'j2', 'tab': 'T2', 'tried': True}}
        token = offer('s2')
        with store.connect() as db:
            db.execute("UPDATE preparations SET decision_id='tap',job_id='j2d',status='queued' WHERE suggestion_id='s2'")
        with self.assertRaises(OwnerError):
            click('s2', token)
        self.assertEqual(bc.borrowing(), set())

    def test_a_navigation_to_the_refusal_page_alone_never_borrows(self):
        """The watcher sees the sign-in's step, then the refusal, with Prefer my Machine on: no click, no borrow."""
        import machine.app.browser as app_browser
        temp = tempfile.TemporaryDirectory()
        self.addCleanup(temp.cleanup)
        store = machine_main.Store(Path(temp.name) / 'events.sqlite3')
        with store.connect() as db:
            db.execute("INSERT INTO preparations(suggestion_id,decision_id,job_id,status,reason,created_at,updated_at) VALUES('s2','d','j2','blocked','Waiting on the sign-in','x','x')")
        tabs = [{'id': 'T2', 'url': 'https://accounts.google.com/v3/signin/identifier'}]
        runner = object.__new__(app_browser.BrowserApp)
        runner.store = store
        runner.signin_tabs = lambda: tabs
        runner.signin_waits = lambda: [('s2', 'j2', 'https://accounts.google.com/')]
        runner.signin_tabs_of = lambda task, job, page, found: (set(), list(found))
        runner.exit_challenges = lambda found: None
        runner.resume_signed_in = lambda **kw: []
        runner.signin_created = {'s2': {'job': 'j2', 'tab': 'T2', 'tried': False}}
        original_pages, original_borrow = app_browser.browser_login.pages, bc.can_borrow
        app_browser.browser_login.pages = lambda config: []
        bc.can_borrow = lambda: (object(), 0)
        self.addCleanup(setattr, app_browser.browser_login, 'pages', original_pages)
        self.addCleanup(setattr, bc, 'can_borrow', original_borrow)
        bc.reset()
        self.addCleanup(bc.reset)
        runner.config = {}
        tried = []
        original = bc.borrow
        bc.borrow = lambda task, run, *a, **kw: tried.append(task)
        self.addCleanup(setattr, bc, 'borrow', original)
        decided = []
        store.decide = lambda *a, **kw: decided.append(a)
        for url in ('https://accounts.google.com/v3/signin/identifier', 'https://accounts.google.com/v3/signin/rejected?continue=x'):
            tabs[0]['url'] = url
            self.assertEqual(app_browser.BrowserApp.watch_sign_ins(runner, now=True), [])
        self.assertEqual((tried, decided, bc.borrowing()), ([], [], set()))


class BrowseWith(Base):
    def kept(self, stored=None):
        box = {'prefer': stored}

        def keep(prefer):
            if prefer is None:
                return box['prefer']
            box['prefer'] = prefer
            return True
        return box, keep

    def hinted(self, ext, prefer):
        for _ in range(100):
            if {'type': 'prefer', 'prefer': prefer} in ext.calls:
                return True
            time.sleep(0.02)
        return False

    def settle(self):
        for _ in range(20):
            time.sleep(0.02)

    def test_the_machine_keeps_it_and_chrome_repeating_an_old_choice_changes_nothing(self):
        # the card said Prefer my Machine while Chrome was away; it comes back saying Prefer this computer
        box, keep = self.kept('machine')
        ext = self.extension(prefer='computer', keep=keep)
        self.assertEqual((bc.status()['prefer'], bc.use_computer()), ('machine', False))
        self.assertTrue(self.hinted(ext, 'machine'))  # the Machine's own choice, for the extension to show
        ext.send({'type': 'state', 'prefer': 'computer', 'stopped': False})  # the same old word again (a Stop toggled)
        self.settle()
        self.assertEqual((bc.status()['prefer'], bc.use_computer(), box['prefer']), ('machine', False, 'machine'))
        ext.send({'type': 'state', 'prefer': 'machine', 'stopped': False})  # the extension took the hint
        ext.send({'type': 'state', 'prefer': 'computer', 'stopped': False})  # then the owner changed it in Chrome
        for _ in range(100):
            if bc.status()['prefer'] == 'computer':
                break
            time.sleep(0.02)
        self.assertEqual((bc.status()['prefer'], bc.use_computer(), box['prefer']), ('computer', True, 'computer'))

    def test_a_browser_with_nothing_stored_takes_its_own_choice_once(self):
        box, keep = self.kept()
        self.extension(prefer='computer', keep=keep)
        self.assertEqual((bc.status()['prefer'], box['prefer']), ('computer', 'computer'))

    def test_the_card_stores_it_on_the_machine_first_and_tells_chrome(self):
        from machine.app.browser_history import BrowserHistoryApp
        from machine.owner_error import OwnerError
        temp = tempfile.TemporaryDirectory()
        self.addCleanup(temp.cleanup)
        app = types.SimpleNamespace(store=machine_main.Store(Path(temp.name) / 'events.sqlite3', protect=True), config=CONFIG)
        device = bh.pair(app.store, CONFIG, bh.new_code(app.store, 'browser'), 'Chrome', control=True)[0]
        act = lambda args, owner=True: BrowserHistoryApp.browser_history_action(app, 'browser_control_prefer', args, owner)
        with self.assertRaises(OwnerError):
            act({'prefer': 'machine', 'device': device}, owner=False)
        with self.assertRaises(ValueError):
            act({'prefer': 'anywhere', 'device': device})
        with self.assertRaises(OwnerError):
            act({'prefer': 'machine', 'device': 'br_another'})  # the row of another computer: never this one
        with self.assertRaises(OwnerError):
            act({'prefer': 'machine'})
        # Saved with no Chrome connected: the Machine keeps it, and the next connection follows it
        self.assertEqual(act({'prefer': 'machine', 'device': device}), {'prefer': 'machine', 'saved': True})
        self.assertEqual(bh.kept_prefer(app.store, device), 'machine')
        ext = Extension(prefer='computer', keep=lambda prefer: bh.kept_prefer(app.store, device, prefer))
        self.addCleanup(ext.close)
        self.assertEqual((bc.status()['prefer'], bc.use_computer()), ('machine', False))
        self.assertTrue(self.hinted(ext, 'machine'))
        self.assertEqual(bc.status()['device'], 'device')  # the card shows it on that browser's row (views.py)

    def test_the_card_on_the_connected_chrome_routes_at_once(self):
        from machine.app.browser_history import BrowserHistoryApp
        box, keep = self.kept('computer')
        ext = self.extension(prefer='computer', keep=keep)
        store = types.SimpleNamespace()
        app = types.SimpleNamespace(store=store, config=CONFIG)
        import machine.app.browser_history as module
        stored = []
        original = module.browser_history.kept_prefer
        module.browser_history.kept_prefer = lambda s, d, p=None: stored.append((d, p)) or True
        self.addCleanup(setattr, module.browser_history, 'kept_prefer', original)
        self.assertEqual(BrowserHistoryApp.browser_history_action(app, 'browser_control_prefer', {'prefer': 'machine', 'device': 'device'}, True),
                         {'prefer': 'machine', 'saved': True})
        self.assertEqual((stored, bc.status()['prefer'], bc.use_computer()), ([('device', 'machine')], 'machine', False))
        self.assertTrue(self.hinted(ext, 'machine'))


class Upgrade(unittest.TestCase):
    """GET /api/browser/control on the app (handler.py browser_control)."""

    def setUp(self):
        temp = tempfile.TemporaryDirectory()
        self.addCleanup(temp.cleanup)
        self.app = types.SimpleNamespace(store=machine_main.Store(Path(temp.name) / 'events.sqlite3', protect=True), config=CONFIG)
        bh.LIMITS.seen.clear()
        bh.UNKNOWN.seen.clear()
        self.addCleanup(bh.UNKNOWN.seen.clear)
        code = bh.new_code(self.app.store, 'browser')
        self.token = bh.pair(self.app.store, CONFIG, code, 'Chrome', control=True)[3]
        bc.reset()
        self.addCleanup(bc.reset)

    def open(self, owner=True, token=None, origin='chrome-extension://abcdefghijklmnopabcdefghijklmnop', route=None, upgrade=True, protocol=None):
        got, served = [], []
        headers = email.message.Message()
        for name, value in [('Sec-WebSocket-Protocol', protocol or 'tm-browser-control.1, ' + (token or self.token)),
                            *([('Origin', origin)] if origin else []), *([('X-Machine-Route', route)] if route else []),
                            *([('Upgrade', 'websocket'), ('Connection', 'Upgrade'), ('Sec-WebSocket-Version', '13'),
                               ('Sec-WebSocket-Key', base64.b64encode(b'the sample nonce').decode())] if upgrade else [])]:
            headers[name] = value
        sent = []
        request = types.SimpleNamespace(owner=lambda: owner, rfile=None, close_connection=False, client_address=('127.0.0.1', 1), headers=headers,
                                        connection=types.SimpleNamespace(sendall=sent.append), output=lambda status, data: got.append((status, data)))
        original = bc.serve
        bc.serve = lambda rfile, conn, device, still, keep: served.append((device, still(), keep(None)))
        try:
            make_handler(self.app).browser_control(request)
        finally:
            bc.serve = original
        return (got[0] if got else (101, b''.join(sent).decode())), served

    def test_the_owners_extension_with_its_token(self):
        (status, head), served = self.open()
        self.assertEqual(status, 101)
        self.assertIn('Sec-WebSocket-Protocol: tm-browser-control.1\r\n', head)
        self.assertIn('Sec-WebSocket-Accept: s3pPLMBiTxaQ9kYGzzhZRbK+xOo=\r\n', head)
        self.assertEqual(len(served), 1)
        self.assertEqual(served[0][1:], (True, None))  # its token still good; no Browse with kept yet
        self.assertEqual(self.open(origin=None)[0][0], 101)

    def test_never_a_web_page_another_token_or_without_the_owner(self):
        self.assertEqual(self.open(origin='https://evil.example')[0], (403, {'error': 'Unauthorized'}))
        self.assertEqual(self.open(origin='null')[0], (403, {'error': 'Unauthorized'}))
        self.assertEqual(self.open(owner=False)[0], (403, {'error': 'Unauthorized'}))
        self.assertEqual(self.open(owner=False, route='browser')[0], (403, {'error': 'Unauthorized'}))  # not hosted
        self.assertEqual(self.open(token='tmbr1_' + 'B' * 43)[0], (401, {'error': 'unknown_browser'}))
        self.assertEqual(self.open(protocol=self.token)[0], (403, {'error': 'Unauthorized'}))
        self.assertEqual(self.open(upgrade=False)[0], (426, {'error': 'upgrade'}))
        self.app.config = {**CONFIG, 'manage_url': 'https://themachine.computer'}
        self.assertEqual(self.open(owner=False, route='browser')[0][0], 101)  # a hosted Machine: the gate's way
        bh.revoke(self.app.store)
        self.assertEqual(self.open(owner=False, route='browser')[0], (401, {'error': 'unknown_browser'}))

    def test_a_browser_paired_for_its_history_only_browses_only_with_a_new_code_and_its_own_key(self):
        _, history, _, none = bh.pair(self.app.store, CONFIG, bh.new_code(self.app.store, 'browser'), 'Chrome')
        self.assertIsNone(none)
        self.assertEqual(self.open(token=history)[0], (401, {'error': 'unknown_browser'}))
        with self.app.store.connect() as db:
            device = bh.device_for(db, history)
        # Its history token never turns browsing on, and never opens the connection
        bh.accept(self.app.store, CONFIG, history, json.dumps({'ops': [], 'control': True}).encode(), device)
        self.assertEqual(self.open(token=history)[0], (401, {'error': 'unknown_browser'}))
        with self.app.store.connect() as db:
            self.assertFalse(bh.device_for(db, history)['control'])
        # The paired browser's own token does nothing without a code; a used or made-up code neither
        for code in ('ABCD-EFGH', None):
            with self.assertRaises(bh.Refused):
                bh.pair(self.app.store, CONFIG, code, 'Chrome', control=True, token=history)
        with self.assertRaises(bh.Refused):  # a code turns browsing on only for a yes
            bh.pair(self.app.store, CONFIG, bh.new_code(self.app.store, 'browser'), 'Chrome', control=False, token=history)
        # A new code from the owner, with its token: the same browser gets browsing's own key
        same, again, _, key = bh.pair(self.app.store, CONFIG, bh.new_code(self.app.store, 'browser'), 'Chrome', control=True, token=history)
        self.assertEqual((same, again), (device['id'], history))
        self.assertNotEqual(key, history)
        (status, _), served = self.open(token=key)
        self.assertEqual((status, served[0][1]), (101, True))
        self.assertEqual(self.open(token=history)[0], (401, {'error': 'unknown_browser'}))  # never the history token
        # Its history token turns browsing off: that key ends, for good
        bh.accept(self.app.store, CONFIG, history, json.dumps({'ops': [], 'control': False}).encode(), device)
        self.assertEqual(self.open(token=key)[0], (401, {'error': 'unknown_browser'}))
        bh.accept(self.app.store, CONFIG, history, json.dumps({'ops': [], 'control': True}).encode(), device)
        self.assertEqual(self.open(token=key)[0], (401, {'error': 'unknown_browser'}))
        with self.assertRaises(bh.Refused):
            bh.accept(self.app.store, CONFIG, history, json.dumps({'ops': [], 'control': 'yes'}).encode(), device)



class Start(unittest.TestCase):
    def test_the_switch_starts_on_its_port(self):
        temp = tempfile.TemporaryDirectory()
        self.addCleanup(temp.cleanup)
        bc.reset()
        self.addCleanup(bc.reset)
        with socket.socket() as probe:  # a free port, never the real switch's
            probe.bind(('127.0.0.1', 0))
            port = probe.getsockname()[1]
        server = bc.start({'database': str(Path(temp.name) / 'events.sqlite3'), 'browser_control_port': port, 'browser_control_cdp_port': 1})
        self.assertIsNotNone(server)
        self.addCleanup(server.server_close)
        self.addCleanup(server.shutdown)
        self.addCleanup(server.stop_sweep.set)
        self.assertEqual(server.server_address[1], port)

class OverTheWire(unittest.TestCase):
    """The app's real web server (tests/served.py): the extension's upgrade on a socket, as it arrives from the gate
    (hosted) or the owner's sign-in. 101 with only the control subprotocol (never the token back), frames both ways,
    and a well-formed token paired to another Machine refused."""

    def setUp(self):
        import served
        temp = tempfile.TemporaryDirectory()
        self.addCleanup(temp.cleanup)
        self.store = machine_main.Store(Path(temp.name) / 'events.sqlite3', protect=True)
        other = machine_main.Store(Path(temp.name) / 'other.sqlite3', protect=True)  # another Machine, its own pairing
        bh.LIMITS.seen.clear()
        bh.UNKNOWN.seen.clear()
        self.addCleanup(bh.UNKNOWN.seen.clear)
        self.token = bh.pair(self.store, CONFIG, bh.new_code(self.store, 'browser'), 'Chrome', control=True)[3]
        self.elsewhere = bh.pair(other, CONFIG, bh.new_code(other, 'browser'), 'Chrome', control=True)[3]
        bc.reset()
        self.addCleanup(bc.reset)
        app = object.__new__(machine_main.App)
        app.store, app.token, app.stop = self.store, 'test-token', threading.Event()
        app.graph_dirty = threading.Event()
        app.owner_token = 'owner-key'
        app.config = {**CONFIG, 'tailscale_owner': 'owner@example.com', 'dashboard_host': 'machine.example:8443', 'port': 0,
                      'http_timeout': 1, 'manage_url': 'https://themachine.computer'}
        self.app = app
        self.port = served.serve(self)

    def upgrade(self, token, hosted=True):
        """The socket and the response head, as far as the blank line; what came after it stays in the socket's reader."""
        sock = socket.create_connection(('127.0.0.1', self.port), timeout=5)
        self.addCleanup(sock.close)
        way = 'X-Machine-Route: browser\r\n' if hosted else 'Tailscale-User-Login: owner@example.com\r\n'
        sock.sendall((f'GET /api/browser/control HTTP/1.1\r\nHost: machine.example:8443\r\n{way}Upgrade: websocket\r\n'
                      'Connection: Upgrade\r\nSec-WebSocket-Version: 13\r\nSec-WebSocket-Key: '
                      f'{base64.b64encode(os.urandom(16)).decode()}\r\nOrigin: chrome-extension://abcdefghijklmnopabcdefghijklmnop\r\n'
                      f'Sec-WebSocket-Protocol: tm-browser-control.1, {token}\r\n\r\n').encode())
        data = b''
        while b'\r\n\r\n' not in data:
            chunk = sock.recv(4096)
            if not chunk:
                break
            data += chunk
        head, _, rest = data.partition(b'\r\n\r\n')
        return Socket(sock, rest), head.decode()

    def test_the_extensions_connection_end_to_end(self):
        for hosted in (True, False):
            with self.subTest(hosted=hosted):
                ws, head = self.upgrade(self.token, hosted)
                lines = head.split('\r\n')
                self.assertEqual(lines[0], 'HTTP/1.1 101 Switching Protocols')
                self.assertEqual([line for line in lines if line.lower().startswith('sec-websocket-protocol:')],
                                 ['Sec-WebSocket-Protocol: tm-browser-control.1'])
                self.assertNotIn(self.token, head)
                ws.send({'type': 'hello', 'prefer': 'computer', 'stopped': False, 'label': 'Chrome on Linux', 'tabs': []})
                ws.send({'type': 'ping'})
                self.assertEqual(ws.recv(), {'type': 'pong'})
                for _ in range(50):
                    if bc.status()['connected']:
                        break
                    time.sleep(0.05)
                self.assertTrue(bc.status()['connected'])
                ws.sock.close()
                for _ in range(50):
                    if not bc.status()['connected']:
                        break
                    time.sleep(0.05)
                self.assertFalse(bc.status()['connected'])

    def test_a_token_paired_to_another_machine(self):
        for hosted in (True, False):
            with self.subTest(hosted=hosted):
                ws, head = self.upgrade(self.elsewhere, hosted)
                self.assertRegex(head.split('\r\n')[0], r'^HTTP/1\.[01] 401 ')
                self.assertIn('"unknown_browser"', ws.data.decode() + ws.sock.recv(4096).decode())
                self.assertFalse(bc.status()['connected'])

class Steps(unittest.TestCase):
    def test_one_line_when_the_browser_moves(self):
        self.assertEqual(machine_browser.preparing_line('browser_route', {'to': 'machine'}), 'Carried on in the Machine instead')
        self.assertEqual(machine_browser.preparing_line('browser_route', {'to': 'computer'}), 'Continued in Chrome on the computer')
        self.assertIsNone(machine_browser.preparing_line('browser_route', {'to': 'elsewhere'}))
        catalog = json.loads((ROOT / 'i18n/en.json').read_text())
        for line in machine_browser.PREPARING_ROUTE.values():
            self.assertEqual(catalog.get(line), line)
            self.assertNotRegex(line, r'(?i)\b(you|your|browser|command|tab|tool)\b')
            self.assertLessEqual(len(line), 45)

    def test_the_running_task_that_used_the_owners_chrome_says_so(self):
        temp = tempfile.TemporaryDirectory()
        self.addCleanup(temp.cleanup)
        store = machine_main.Store(Path(temp.name) / 'events.sqlite3')
        with store.connect() as db:
            db.execute("INSERT INTO preparations(suggestion_id,decision_id,job_id,status,created_at,updated_at) VALUES('s1','ds1','j1','running','x','x')")
            db.execute("INSERT INTO preparation_calls(job_id,call_id,tool,params,started_at) VALUES('j1','c1','browser','{}','2026-12-01T00:00:00+00:00')")
            db.execute("INSERT INTO preparations(suggestion_id,decision_id,job_id,status,created_at,updated_at) VALUES('s2','ds2','j2','running','x','x')")
        import machine.app.browser as app_browser
        bc.reset()
        self.addCleanup(bc.reset)
        with bc._lock:
            bc._changes.append(('machine', 1796000000.0))  # 2026-11-30, before the step
        runner = types.SimpleNamespace(store=store)
        app_browser.BrowserApp.browser_route_step(runner)
        with store.connect() as db:
            rows = db.execute("SELECT job_id,tool,params FROM preparation_calls WHERE tool='browser_route'").fetchall()
            self.assertEqual([(r['job_id'], json.loads(r['params'])) for r in rows], [('j1', {'to': 'machine'})])
            self.assertEqual([s['title'] for s in machine_browser.preparation_steps(db, 'j1')], ['Working on it', 'Carried on in the Machine instead'])


@unittest.skipUnless(shutil.which('node') and os.name == 'posix', 'needs Node and Chromium')
class EndToEnd(Base):
    """Playwright's connectOverCDP (as OpenClaw's browser tool) through the switch, a stand-in extension that runs each
    command in a real headless Chromium as chrome.debugger does, on a .example name mapped to 127.0.0.1."""

    def test_playwright_drives_the_extensions_tab(self):
        import http.server

        class Page(http.server.BaseHTTPRequestHandler):
            def do_GET(self):
                body = b'<title>Form</title><input id=name><button onclick="document.title=document.getElementById(\'name\').value">Go</button>'
                self.send_response(200)
                self.send_header('Content-Type', 'text/html')
                self.send_header('Content-Length', str(len(body)))
                self.end_headers()
                self.wfile.write(body)

            def log_message(self, *args):
                pass
        site = http.server.ThreadingHTTPServer(('127.0.0.1', 0), Page)
        threading.Thread(target=site.serve_forever, daemon=True).start()
        self.addCleanup(site.server_close)
        self.addCleanup(site.shutdown)
        control = socket.socket()
        control.bind(('127.0.0.1', 0))
        control.listen()
        self.addCleanup(control.close)

        def accept():  # the Machine's end of the extension's connection, as handler.py hands it over
            conn, _ = control.accept()
            data = b''
            while b'\r\n\r\n' not in data:
                data += conn.recv(4096)
            key = next(line.split(b':', 1)[1].strip().decode() for line in data.split(b'\r\n') if line.lower().startswith(b'sec-websocket-key'))
            try:
                bc.answer_upgrade(conn, key)
                bc.serve(conn.makefile('rb'), conn, 'device', None)
            finally:
                conn.close()
        threading.Thread(target=accept, daemon=True).start()
        env = {**os.environ, 'CONTROL_URL': f'ws://127.0.0.1:{control.getsockname()[1]}/api/browser/control',
               'SWITCH_URL': f'http://127.0.0.1:{self.port}', 'PAGE_URL': f'http://form.example:{site.server_address[1]}/'}
        done = subprocess.run(['node', str(ROOT / 'tests/browser_control_e2e.mjs')], env=env, capture_output=True, text=True, timeout=120)
        if done.returncode == 77:
            self.skipTest(done.stdout.strip() or 'no Playwright or Chromium')
        self.assertEqual(done.returncode, 0, done.stdout[-3000:] + done.stderr[-3000:])
        result = json.loads(done.stdout.strip().splitlines()[-1])
        self.assertEqual(result['title'], 'typed by the Machine')
        self.assertEqual(result['pages'], [env['PAGE_URL']])  # only the extension's tab
        self.assertEqual(result['cookies'], 'refused')
        self.assertEqual(self.upstream.got, [])  # nothing went to the Machine's own browser


if __name__ == '__main__':
    unittest.main()
