import base64, datetime as dt, hashlib, json, os, socket, struct, sys, tempfile, threading, time, unittest
from unittest.mock import patch
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent / 'integrations'))
import browser_cdp  # noqa: E402


class FakeBrowser:
    """Just enough of Chrome's DevTools endpoint: the /json list, new and close calls, and a page WebSocket."""

    def __init__(self, value, exception=None):
        self.value, self.exception, self.tabs, self.calls = value, exception, {'A1': 'page'}, []
        self.frozen = self.silent = self.crashed = False
        self.server = socket.socket()
        self.server.bind(('127.0.0.1', 0))
        self.server.listen(8)
        self.base = 'http://127.0.0.1:%d' % self.server.getsockname()[1]
        threading.Thread(target=self.serve, daemon=True).start()

    def serve(self):
        while True:
            try:
                conn, _ = self.server.accept()
            except OSError:
                return
            threading.Thread(target=self.handle, args=(conn,), daemon=True).start()

    def answer(self, conn, status, body):
        data = json.dumps(body).encode() if not isinstance(body, bytes) else body
        conn.sendall(b'HTTP/1.1 %s\r\nContent-Length: %d\r\nConnection: close\r\n\r\n' % (status.encode(), len(data)) + data)

    def handle(self, conn):
        head = b''
        while b'\r\n\r\n' not in head:
            head += conn.recv(4096)
        method, path = head.split(b' ')[:2]
        method, path = method.decode(), path.decode()
        self.calls.append((method, path))
        if path == '/json/list':
            self.answer(conn, '200 OK', [{'id': i, 'type': t} for i, t in self.tabs.items()] + [{'id': 'W', 'type': 'worker'}])
        elif path.startswith('/json/new?'):
            if method != 'PUT':
                return self.answer(conn, '405 Method Not Allowed', b'use PUT')
            self.tabs['B2'] = 'page'
            self.answer(conn, '200 OK', {'id': 'B2', 'type': 'page', 'url': path[10:]})
        elif path.startswith('/json/close/'):
            found = self.tabs.pop(path[12:], None)
            self.answer(conn, '200 OK' if found else '404 Not Found', b'Target is closing' if found else b'No such target id')
        elif path.startswith('/devtools/page/'):
            key = [l.split(b': ')[1] for l in head.split(b'\r\n') if l.lower().startswith(b'sec-websocket-key')][0]
            accept = base64.b64encode(hashlib.sha1(key + b'258EAFA5-E914-47DA-95CA-C5AB0DC85B11').digest())
            conn.sendall(b'HTTP/1.1 101 Switching Protocols\r\nUpgrade: websocket\r\nConnection: Upgrade\r\nSec-WebSocket-Accept: ' + accept + b'\r\n\r\n')
            while True:  # one connection may carry several calls (evaluate wakes the tab first)
                try:
                    request = json.loads(self.read_frame(conn))
                except (OSError, ValueError, struct.error):
                    break
                self.calls.append(('ws', request['method'], request['params']))
                if self.silent:  # a tab that doesn't answer at all
                    continue
                if self.crashed:
                    conn.sendall(self.frame(b'{"method":"Inspector.targetCrashed","params":{}}'))
                    continue
                if request['method'] == 'Page.setWebLifecycleState':
                    self.frozen = request['params']['state'] == 'frozen'
                if request['method'] == 'Page.startScreencast':  # its first frame may come before its answer
                    for name in ('Page.frameNavigated', 'Page.screencastFrame'):
                        conn.sendall(self.frame(json.dumps({'method': name, 'params': {'data': 'AAAA', 'sessionId': 1}}).encode()))
                if request['method'] == 'Page.navigate':
                    for reply in ({'method': 'Page.frameNavigated', 'params': {'frame': {'loaderId': 'LOADER'}}},
                                  {'id': request['id'], 'result': {'loaderId': 'LOADER'}}):
                        conn.sendall(self.frame(json.dumps(reply).encode()))
                    continue
                if request['method'] != 'Runtime.evaluate':
                    conn.sendall(self.frame(json.dumps({'id': request['id'], 'result': {}}).encode()))
                    continue
                if self.frozen:  # runs the script but its promise never settles: no answer
                    continue
                conn.sendall(self.frame(json.dumps({'method': 'Page.frameNavigated', 'params': {}}).encode()))
                result = ({'result': {'type': 'object'}, 'exceptionDetails': {'exception': {'description': self.exception}}}
                          if self.exception else {'result': {'type': 'object', 'value': self.value}})
                reply = json.dumps({'id': request['id'], 'result': result}).encode()
                half = len(reply) // 2  # in two fragments, as Chrome may send a big answer
                conn.sendall(self.frame(reply[:half], opcode=1, last=False) + self.frame(reply[half:], opcode=0))
        conn.close()

    @staticmethod
    def read_frame(conn):
        def read(n):
            data = b''
            while len(data) < n:
                chunk = conn.recv(n - len(data))
                if not chunk:
                    raise OSError('closed')
                data += chunk
            return data
        first, second = read(2)
        n = second & 0x7f
        n = struct.unpack('!H', read(2))[0] if n == 126 else struct.unpack('!Q', read(8))[0] if n == 127 else n
        mask = read(4)
        return bytes(b ^ mask[i % 4] for i, b in enumerate(read(n))).decode()

    @staticmethod
    def frame(data, opcode=1, last=True):
        n = len(data)
        size = struct.pack('!B', n) if n < 126 else struct.pack('!BH', 126, n) if n < 65536 else struct.pack('!BQ', 127, n)
        return struct.pack('!B', (0x80 if last else 0) | opcode) + size + data

    def stop(self):
        try:
            self.server.shutdown(socket.SHUT_RDWR)  # wakes the accept() so the port really closes
        except OSError:
            pass
        self.server.close()


class BrowserCdpTest(unittest.TestCase):
    def test_open_evaluate_and_close_one_tab_without_openclaw(self):
        big = {'messages': [{'text': 'x' * 70000}], 'more': False}
        browser = FakeBrowser(big)
        self.addCleanup(browser.stop)
        self.assertEqual(browser_cdp.tab_ids(browser.base), {'A1'})
        target = browser_cdp.open_tab(browser.base, 'https://www.linkedin.com/robots.txt')
        self.assertEqual(target, 'B2')
        self.assertEqual(browser_cdp.evaluate(browser.base, target, 'async () => ({})', 5000), big)
        ws = [c for c in browser.calls if c[0] == 'ws'][-1]
        self.assertEqual(ws[1], 'Runtime.evaluate')
        self.assertTrue(ws[2]['awaitPromise'] and ws[2]['returnByValue'])
        self.assertEqual(ws[2]['expression'], '(async () => ({}))()')
        browser_cdp.close_tab(browser.base, target)
        browser_cdp.close_tab(browser.base, target)  # already gone: fine
        self.assertEqual(browser_cdp.tab_ids(browser.base), {'A1'})

    def test_evaluate_wakes_a_frozen_tab_first(self):
        # A browser kept up for hours can hold a background tab frozen: the script runs, but its fetches never settle,
        # so without waking the tab the call hangs until its timeout.
        browser = FakeBrowser({'ok': 1})
        self.addCleanup(browser.stop)
        browser.frozen = True
        self.assertEqual(browser_cdp.evaluate(browser.base, 'A1', 'async () => 1', 2000), {'ok': 1})
        self.assertEqual([c[1] for c in browser.calls if c[0] == 'ws'], ['Page.enable', 'Page.setWebLifecycleState', 'Runtime.evaluate'])
        self.assertEqual([c[2] for c in browser.calls if c[0] == 'ws'][1], {'state': 'active'})

    def test_a_tab_that_does_not_answer_fails_fast(self):
        browser = FakeBrowser({'ok': 1})
        self.addCleanup(browser.stop)
        browser.silent = True
        with patch.object(browser_cdp, 'WAKE_SECONDS', 0.5):
            started = time.monotonic()
            with self.assertRaisesRegex(browser_cdp.CdpError, 'did not answer in time'):
                browser_cdp.evaluate(browser.base, 'A1', 'async () => 1', 60000)
        self.assertLess(time.monotonic() - started, 10)  # not the evaluate's 90 seconds
        self.assertEqual([c[1] for c in browser.calls if c[0] == 'ws'], ['Page.enable'])

    def test_crashed_target_reports_failure_without_running_the_script(self):
        browser = FakeBrowser({})
        self.addCleanup(browser.stop)
        browser.crashed = True
        with self.assertRaises(browser_cdp.TargetCrashed):
            browser_cdp.evaluate(browser.base, 'A1', 'async () => 1', 2000)
        self.assertEqual([c[1] for c in browser.calls if c[0] == 'ws'], ['Page.enable'])

    def test_cold_navigation_waits_for_the_committed_loader(self):
        browser = FakeBrowser({})
        self.addCleanup(browser.stop)
        browser_cdp.navigate(browser.base, 'A1', 'https://example.test', timeout=2, wait_for_commit=True)
        self.assertEqual([c[1] for c in browser.calls if c[0] == 'ws'], ['Page.enable', 'Page.navigate'])

    def test_an_event_that_comes_before_the_answer_is_kept(self):
        browser = FakeBrowser({'ok': 1})
        self.addCleanup(browser.stop)
        with browser_cdp.Session(browser.base, 'A1', timeout=2) as tab:
            tab.call('Page.startScreencast', {'maxWidth': 800}, keep='Page.screencastFrame')
            self.assertEqual(tab.event('Page.screencastFrame'), {'data': 'AAAA', 'sessionId': 1})
            started = time.monotonic()
            with self.assertRaisesRegex(browser_cdp.CdpError, 'did not answer in time'):
                tab.event('Page.screencastFrame')  # held once, not twice; no second frame: within the timeout
            self.assertLess(time.monotonic() - started, 5)

    def test_a_failing_script_or_missing_browser_is_an_error(self):
        browser = FakeBrowser(None, exception='TypeError: boom')
        self.addCleanup(browser.stop)
        with self.assertRaisesRegex(browser_cdp.CdpError, 'boom'):
            browser_cdp.evaluate(browser.base, 'A1', '() => 1', 5000)
        browser.stop()
        with self.assertRaisesRegex(browser_cdp.CdpError, 'not reachable'):
            browser_cdp.tab_ids(browser.base)


class OwnersZone(unittest.TestCase):
    def test_the_lists_of_messages_say_the_owners_time(self):
        """Read on a hosted computer, whose own clock is UTC: a message of 8 PM in Los Angeles is of today, at 20:00."""
        import timeutil
        from integrations import linkedin_inbox, x_inbox
        self.addCleanup(timeutil.pin, None)
        timeutil.pin('2026-12-29T05:00:00+00:00')
        at = dt.datetime(2026, 12, 29, 4, tzinfo=dt.timezone.utc).timestamp() * 1000
        yesterday = at - 86400_000
        with tempfile.TemporaryDirectory() as folder:
            config = Path(folder) / 'config.json'
            config.write_text(json.dumps({'timezone': 'America/Los_Angeles'}))
            with patch.dict(os.environ, {'ASSISTANT_CONFIG': str(config)}):
                for reader in (linkedin_inbox, x_inbox):
                    self.assertEqual((reader.when(at), reader.when(yesterday)), ('20:00', 'Sun 20:00'))
            with patch.dict(os.environ, {'ASSISTANT_CONFIG': str(Path(folder) / 'none.json'), 'ASSISTANT_TIMEZONE': ''}):
                self.assertIsNone(linkedin_inbox.browser_cdp.owner_tz())  # the computer's own


if __name__ == '__main__':
    unittest.main()
