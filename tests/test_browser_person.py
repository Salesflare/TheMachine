"""One of the two has the browser at a time (machine/browser_person.py): the switch holds a run's actions while the
person clicks or types in the live view, and the view's relay (browser_viewer.PersonsInput) keeps their keys off what a
run put the focus on. Over real sockets, a made-up browser and VNC server at the ends."""
import json
import os
import re
import socket
import struct
import sys
import tempfile
import threading
import time
import unittest
from pathlib import Path
from unittest import mock

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
import browser_viewer as bv  # noqa: E402
from machine import browser_control as bc, browser_person as bp  # noqa: E402

PRESS = {'method': 'Input.dispatchMouseEvent', 'params': {'type': 'mousePressed', 'x': 1, 'y': 1}}
RELEASE = {'method': 'Input.dispatchMouseEvent', 'params': {'type': 'mouseReleased', 'x': 1, 'y': 1}}
READ = {'method': 'Runtime.callFunctionOn', 'params': {'functionDeclaration': '(u, ...a) => u.evaluate(...a)', 'arguments': [{'value': 'ariaSnapshot'}]}}
SCRIPT = {'method': 'Runtime.evaluate', 'params': {'expression': 'document.title'}}


class Chrome:
    """A browser's DevTools socket: keeps what it got, answers each message unless told to be slow."""

    def __init__(self):
        self.server, self.got, self.slow, self.head = socket.create_server(('127.0.0.1', 0)), [], set(), b''
        self.port = self.server.getsockname()[1]
        threading.Thread(target=self.accepts, daemon=True).start()

    def accepts(self):
        while True:
            try:
                conn, _ = self.server.accept()
            except OSError:
                return
            threading.Thread(target=self.one, args=(conn,), daemon=True).start()

    def one(self, conn):
        try:
            head = b''
            while b'\r\n\r\n' not in head:
                head += conn.recv(1)
            self.head = head
            if b'pgrade: websocket' not in head:
                conn.sendall(b'HTTP/1.1 200 OK\r\nContent-Length: 2\r\n\r\n{}')
                return conn.close()
            conn.sendall(b'HTTP/1.1 101 WebSocket Protocol Handshake\r\nUpgrade: WebSocket\r\nConnection: Upgrade\r\n\r\n')
            reads, whole = conn.makefile('rb'), b''
            while frame := bv.ws_read(reads.read):
                whole += frame[2]
                if not frame[1]:
                    continue
                said, whole = json.loads(whole), b''
                self.got.append(said)
                if said['method'] not in self.slow:
                    conn.sendall(bv.ws_frame(json.dumps({'id': said['id'], 'result': {'big': 'x' * said.get('big', 0)}}, separators=(',', ':')).encode(), 1))
        except (OSError, TypeError, ValueError, struct.error):
            pass


def masked(data, opcode=1, fin=True):
    n, mask = len(data), b'\x01\x02\x03\x04'
    size = bytes([0x80 | n]) if n < 126 else b'\xfe' + struct.pack('>H', n) if n < 65536 else b'\xff' + struct.pack('>Q', n)
    return bytes([(0x80 if fin else 0) | opcode]) + size + mask + bytes(b ^ mask[i % 4] for i, b in enumerate(data))


class Run:
    """An engine's connection through the switch."""

    def __init__(self, port):
        self.sock, self.ids = socket.create_connection(('127.0.0.1', port), 15), 0
        self.sock.sendall(f'GET /devtools/browser/x HTTP/1.1\r\nHost: 127.0.0.1:{port}\r\nUpgrade: websocket\r\nConnection: Upgrade\r\n'
                          'Sec-WebSocket-Key: eA==\r\nSec-WebSocket-Extensions: permessage-deflate\r\n\r\n'.encode())
        self.reads = self.sock.makefile('rb')
        while self.reads.readline() != b'\r\n':
            pass

    def ask(self, said, parts=1):
        self.ids += 1
        data = json.dumps({'id': self.ids, 'sessionId': 'S', **said}).encode()
        step = -(-len(data) // parts)
        pieces = [data[i:i + step] for i in range(0, len(data), step)]
        for i, piece in enumerate(pieces):
            self.sock.sendall(masked(piece, 0 if i else 1, i == len(pieces) - 1))

    def answer(self):
        head = self.reads.read(2)
        n = head[1] & 0x7f
        n = int.from_bytes(self.reads.read(2 if n == 126 else 8), 'big') if n > 125 else n
        return json.loads(self.reads.read(n))

    def call(self, said, **how):
        self.ask(said, **how)
        return self.answer()


class Base(unittest.TestCase):
    def setUp(self):
        self.turns = bp.Turns()
        for patch in (mock.patch.object(bp, 'TURNS', self.turns), mock.patch.object(bp, 'QUIET', 0.6), mock.patch.object(bp, 'HOLD', 3)):
            patch.start()
            self.addCleanup(patch.stop)
        bc.reset()
        self.chrome = Chrome()
        self.addCleanup(self.chrome.server.close)
        self.switch = bc.Switch(0, self.chrome.port)
        threading.Thread(target=self.switch.serve_forever, daemon=True).start()
        self.addCleanup(self.switch.server_close)
        self.addCleanup(self.switch.shutdown)
        self.port = self.switch.server_address[1]
        self.view = bv.asks_switch('view', f'http://127.0.0.1:{self.port}')

    def run_(self):
        run = Run(self.port)
        self.addCleanup(run.sock.close)
        return run


class TheRunWaits(Base):
    def test_openclaws_plugin_hears_whether_a_browser_call_waits(self):
        from machine.app.browser import BrowserApp
        ask = lambda: BrowserApp().browser_turn_action('browser_turn', {})  # noqa: E731
        self.assertEqual(ask(), {'theirs': False})
        self.turns.person('view', 'key')
        self.assertEqual(ask(), {'theirs': True, 'why': bp.WAITS})
        self.assertTrue(self.turns.state()['waits'])  # and the view's line says a run waits
        self.turns.gone('view')
        self.assertEqual(ask(), {'theirs': False})

    def test_everything_passes_unchanged_when_nobody_is_in_the_view(self):
        run = self.run_()
        for said in (SCRIPT, PRESS, RELEASE, {'method': 'Page.enable'}):
            self.assertIn('result', run.call(said))
        self.assertEqual([m['method'] for m in self.chrome.got], ['Runtime.evaluate', 'Input.dispatchMouseEvent', 'Input.dispatchMouseEvent', 'Page.enable'])
        self.assertNotIn(b'xtensions', self.chrome.head)  # no compression: the switch reads the messages

    def test_an_answer_is_not_held_up_on_its_way(self):
        run = self.run_()
        run.call({'method': 'Page.enable'})
        began = time.monotonic()
        for _ in range(50):
            run.call({'method': 'Page.enable'})
        self.assertLess(time.monotonic() - began, 1.5)  # the network held an answer sent in two pieces up for 40 ms

    def test_big_and_split_messages_pass_both_ways(self):
        said = run_said = {**SCRIPT, 'big': 300000, 'pad': 'y' * 200000}
        self.assertEqual(len(self.run_().call(run_said, parts=3)['result']['big']), 300000)
        self.assertEqual(self.chrome.got[0]['pad'], said['pad'])

    def test_an_action_waits_until_the_person_is_quiet_and_the_page_is_read_first(self):
        run = self.run_()
        self.assertTrue(self.view('click'))
        began = time.monotonic()
        said = run.call(PRESS)
        self.assertGreater(time.monotonic() - began, 0.4)
        self.assertEqual((said['id'], said['sessionId'], said['error']['message']), (1, 'S', bp.AGAIN))
        self.assertEqual(self.chrome.got, [])
        self.assertIn('result', run.call(PRESS))  # told once

    def test_after_reading_the_page_again_the_run_goes_on(self):
        run = self.run_()
        self.view('click')
        self.assertIn('result', run.call(READ))
        self.assertIn('result', run.call(PRESS))

    def test_a_library_that_names_the_reading_is_not_a_reading(self):
        run = self.run_()
        self.view('click')
        run.call({'method': 'Runtime.evaluate', 'params': {'expression': 'ariaSnapshot' + ' ' * bp.SCRIPT}})
        self.assertEqual(run.call(PRESS)['error']['message'], bp.AGAIN)

    def test_a_person_who_goes_on_typing_gets_the_action_refused(self):
        run = self.run_()
        with mock.patch.object(bp, 'HOLD', 0.3), mock.patch.object(bp, 'QUIET', 20):
            self.view('click')
            self.assertEqual(run.call(PRESS)['error']['message'], bp.WAITS)
            self.assertEqual(run.call(SCRIPT)['error']['message'], bp.WAITS)
        self.assertEqual(self.chrome.got, [])
        self.assertEqual(self.turns.state(), {'waits': True, 'click': False})

    def test_closing_the_view_lets_the_run_go_on_at_once(self):
        run = self.run_()
        with mock.patch.object(bp, 'QUIET', 60):
            self.view('click')
            threading.Timer(0.2, self.view, ('gone',)).start()
            self.assertIn('result', run.call(READ))
        self.assertEqual(self.turns.state(), {'waits': False, 'click': False})

    def test_what_a_run_pressed_is_let_go_also_in_the_persons_turn(self):
        run = self.run_()
        run.call(PRESS)
        began = time.monotonic()
        person = threading.Thread(target=self.view, args=('click',))
        person.start()
        time.sleep(0.2)
        self.assertTrue(person.is_alive())  # the person's click waits for the run's own to end
        run.call(RELEASE)
        person.join(2)
        self.assertLess(time.monotonic() - began, 0.9)
        self.assertEqual(len(self.chrome.got), 2)

    def test_the_person_never_waits_long_for_an_action_without_an_answer(self):
        self.chrome.slow.add('Runtime.evaluate')
        run = self.run_()
        run.ask(SCRIPT)
        time.sleep(0.1)
        began = time.monotonic()
        self.view('click')
        self.assertLess(time.monotonic() - began, 1.6)
        began = time.monotonic()
        self.view('click')
        self.assertLess(time.monotonic() - began, 0.3)

    def test_a_press_that_was_done_is_not_told_as_not_done(self):
        """OpenClaw's step: the press, then an empty question to the page, which came in the person's turn."""
        run = self.run_()
        run.call(PRESS), run.call(RELEASE)
        with mock.patch.object(bp, 'HOLD', 0.2):
            self.view('click')
            began = time.monotonic()
            self.assertIn('result', run.call({'method': 'Runtime.evaluate', 'params': {'expression': 'void 0'}}))
            self.assertLess(time.monotonic() - began, 0.2)
            self.assertIn('can be done already', run.call(SCRIPT)['error']['message'])

    def test_what_waited_is_not_done_once_the_run_is_gone(self):
        run = self.run_()
        self.view('click')
        run.ask(SCRIPT)
        run.ask(PRESS)
        time.sleep(0.1)
        run.sock.shutdown(socket.SHUT_RDWR)
        time.sleep(1.2)
        self.assertEqual(self.chrome.got, [])

    def test_the_page_is_not_scrolled_under_the_person(self):
        run = self.run_()
        with mock.patch.object(bp, 'HOLD', 0.2):
            self.view('click')
            self.assertEqual(run.call({'method': 'DOM.scrollIntoViewIfNeeded'})['error']['message'], bp.WAITS)

    def test_tabs_over_http_wait_too(self):
        with mock.patch.object(bp, 'HOLD', 0.2):
            self.view('click')
            for path, status in (('/json/activate/T', 500), ('/json/list', 200)):
                with socket.create_connection(('127.0.0.1', self.port), 5) as sock:
                    sock.sendall(f'GET {path} HTTP/1.1\r\nHost: 127.0.0.1:{self.port}\r\nConnection: close\r\n\r\n'.encode())
                    self.assertIn(f' {status} '.encode(), sock.recv(200))


class ThePersonsKeys(Base):
    def test_a_key_never_reaches_what_the_run_just_focused(self):
        run = self.run_()
        self.assertTrue(self.view('click'))
        self.assertTrue(self.view('key'))
        time.sleep(0.7)
        run.call(READ)
        run.call(PRESS), run.call(RELEASE)
        time.sleep(bv.FRESH)
        self.assertFalse(self.view('key'))
        self.assertEqual(self.turns.state()['click'], True)
        self.assertFalse(self.view('key'))
        self.assertTrue(self.view('click'))
        self.assertTrue(self.view('key'))
        self.assertEqual(self.turns.state()['click'], False)

    def test_a_field_a_run_focused_by_script_is_not_the_persons(self):
        run = self.run_()
        self.view('click')
        time.sleep(0.7)
        run.call(SCRIPT)  # filling in: focus by script, then the typing, which waits now
        time.sleep(bv.FRESH)
        with mock.patch.object(bp, 'SCRIPTS', 5):
            self.assertFalse(self.view('key'))

    def test_reading_does_not_take_the_focus(self):
        run = self.run_()
        self.view('click')
        run.call(READ), run.call({'method': 'Page.captureScreenshot'})
        self.assertTrue(self.view('key'))

    def test_a_view_opened_long_after_the_run_takes_keys_at_once(self):
        run = self.run_()
        run.call(PRESS), run.call(RELEASE)
        with mock.patch.object(bp, 'JUST', 0.1):
            time.sleep(0.2)
            self.assertTrue(self.view('key'))

    def test_a_view_opened_right_after_the_run_acted_asks_for_a_click(self):
        run = self.run_()
        run.call(PRESS), run.call(RELEASE)
        self.assertFalse(self.view('key'))

    def test_without_the_app_the_person_goes_on(self):
        self.assertTrue(bv.asks_switch('v', 'http://127.0.0.1:9')('key'))

    def test_a_web_page_can_not_say_it(self):
        with socket.create_connection(('127.0.0.1', self.port), 5) as sock:
            sock.sendall(f'POST {bc.PERSON}?view=a&what=click HTTP/1.1\r\nHost: 127.0.0.1:{self.port}\r\nOrigin: https://a.example\r\n\r\n'.encode())
            self.assertIn(b' 403 ', sock.recv(200))
        self.assertFalse(self.turns.theirs())


def key(down, sym=0x20):
    return struct.pack('>BBHI', 4, down, 0, sym)


def pointer(mask):
    return struct.pack('>BBHH', 5, mask, 10, 10)


HELLO = b'RFB 003.008\n\x01\x01'


class TheViewsInput(unittest.TestCase):
    def reads(self, *no):
        self.asked = []
        return bv.PersonsInput(lambda what: self.asked.append(what) or what not in no)

    def test_all_messages_pass_as_they_are_however_they_are_cut(self):
        qemu = struct.pack('>BBHII', 255, 0, 1, 0x61, 30)
        stream = (HELLO + struct.pack('>B3x16s', 0, b'p' * 16) + struct.pack('>BxH3i', 2, 3, 0, 7, -223) + struct.pack('>BBHHHH', 3, 1, 0, 0, 9, 9)
                  + struct.pack('>B3xi', 6, 4) + b'text' + struct.pack('>B3xi', 6, -8) + b'\0' * 8 + struct.pack('>BBHHHH', 150, 1, 0, 0, 9, 9)
                  + struct.pack('>B3xIB', 248, 1, 2) + b'ab' + struct.pack('>BxHHBx', 251, 800, 600, 1) + b's' * 16 + qemu + key(1) + key(0)
                  + pointer(1) + pointer(0) + struct.pack('>BBHHB', 5, 0x81, 1, 1, 1) + pointer(0))
        for step in (1, 7, len(stream)):
            reads = self.reads()
            self.assertEqual(b''.join(reads.feed(stream[i:i + step]) for i in range(0, len(stream), step)), stream)
            self.assertEqual(self.asked, ['key', 'key', 'click', 'click'])

    def test_moving_scrolling_and_letting_go_only_pass(self):
        reads = self.reads()
        reads.feed(HELLO)
        moves = pointer(0) + pointer(8) + pointer(0) + pointer(16)
        self.assertEqual((reads.feed(moves), self.asked), (moves, []))

    def test_a_refused_key_goes_nowhere_nor_does_its_letting_go(self):
        reads = self.reads('key')
        reads.feed(HELLO)
        self.assertEqual(reads.feed(key(1) + key(0) + pointer(1)), pointer(1))

    def test_a_held_key_that_repeats_is_let_go_once_when_refused_midway(self):
        answers = [True, False]
        reads = bv.PersonsInput(lambda what: answers.pop(0))
        reads.feed(HELLO)
        self.assertEqual(reads.feed(key(1) + key(1) + key(0)), key(1) + key(0))

    def test_what_it_can_not_read_passes(self):
        for start in (b'RFB 003.003\n', b'RFB 003.008\n\x02', HELLO + b'\xc8'):
            self.assertEqual(self.reads().feed(start + b'anything'), start + b'anything')


class TheRelay(Base):
    def test_the_vnc_server_gets_the_persons_input_only_when_it_is_their_turn(self):
        with tempfile.TemporaryDirectory() as tmp:
            screen = socket.socket(socket.AF_UNIX, socket.SOCK_STREAM)
            screen.bind(tmp + '/vnc.sock')
            screen.listen()
            relay = bv.person_relay(tmp + '/person.sock', tmp + '/vnc.sock', f'http://127.0.0.1:{self.port}')
            self.addCleanup(relay.close)
            self.addCleanup(screen.close)
            self.assertEqual(os.stat(tmp + '/person.sock').st_mode & 0o777, 0o600)
            run = self.run_()
            run.call(PRESS), run.call(RELEASE)
            with socket.socket(socket.AF_UNIX, socket.SOCK_STREAM) as person:
                person.connect(tmp + '/person.sock')
                vnc, _ = screen.accept()
                self.addCleanup(vnc.close)
                vnc.settimeout(5)
                person.settimeout(5)
                vnc.sendall(b'RFB 003.008\n')
                self.assertEqual(person.recv(99), b'RFB 003.008\n')
                person.sendall(HELLO + key(1) + key(0) + pointer(1) + pointer(0) + key(1))
                got = b''
                while len(got) < len(HELLO) + 20:
                    got += vnc.recv(99)
                self.assertEqual(got, HELLO + pointer(1) + pointer(0) + key(1))  # the space over the run's button went nowhere
                self.assertTrue(self.turns.theirs())
            for _ in range(50):
                if not self.turns.theirs():
                    break
                time.sleep(0.02)
            self.assertFalse(self.turns.theirs())  # the view closed


class TheUnit(unittest.TestCase):
    def test_the_viewers_service_goes_through_the_relay_and_without_it_straight(self):
        unit = (bv.UNITS / 'machine-browser-novnc.service').read_text()
        self.assertIn('browser_viewer.py view %t/machine-browser/person.sock %t/machine-browser/vnc.sock /usr/bin/websockify', unit)
        self.assertRegex(unit, r'else exec /usr/bin/websockify .*vnc\.sock 127')
        self.assertTrue(re.search(r'^def view\(', Path(bv.__file__).read_text(), re.M))


if __name__ == '__main__':
    unittest.main()
