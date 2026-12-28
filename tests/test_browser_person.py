"""One of the two has the browser at a time (machine/browser_person.py): the switch holds a run's actions while the
person clicks or types in the live view, and the view's relay (browser_viewer.PersonsInput) keeps their keys off what a
run put the focus on. Over real sockets, a made-up browser and VNC server at the ends."""
import itertools
import json
import os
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
from machine.engine.tools import browser_chrome  # noqa: E402

PRESS = {'method': 'Input.dispatchMouseEvent', 'params': {'type': 'mousePressed', 'x': 1, 'y': 1}}
RELEASE = {'method': 'Input.dispatchMouseEvent', 'params': {'type': 'mouseReleased', 'x': 1, 'y': 1}}
READ = {'method': 'Runtime.callFunctionOn', 'params': {'functionDeclaration': '(u, ...a) => u.evaluate(...a)', 'arguments': [{'value': 'ariaSnapshot'}]}}
SCRIPT = {'method': 'Runtime.evaluate', 'params': {'expression': 'document.title'}}


class Chrome:
    """A browser's DevTools socket: keeps what it got, answers each message unless told to be slow."""

    def __init__(self):
        self.server, self.got, self.slow, self.head, self.fails, self.conn = socket.create_server(('127.0.0.1', 0)), [], set(), b'', False, None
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
            self.conn = self.conn or conn
            conn.sendall(b'HTTP/1.1 101 WebSocket Protocol Handshake\r\nUpgrade: WebSocket\r\nConnection: Upgrade\r\n\r\n')
            reads, whole = conn.makefile('rb'), b''
            while frame := bv.ws_read(reads.read):
                whole += frame[2]
                if not frame[1]:
                    continue
                said, whole = json.loads(whole), b''
                self.got.append(said)
                if self.fails:
                    conn.sendall(bv.ws_frame(json.dumps({'id': said['id'], 'error': {'message': 'no'}}, separators=(',', ':')).encode(), 1))
                elif said['method'] not in self.slow:
                    conn.sendall(bv.ws_frame(json.dumps({'id': said['id'], 'result': {'big': 'x' * said.get('big', 0)}}, separators=(',', ':')).encode(), 1))
        except (OSError, TypeError, ValueError, struct.error):
            pass


    def says(self, said):
        self.conn.sendall(bv.ws_frame(json.dumps(said, separators=(',', ':')).encode(), 1))


def masked(data, opcode=1, fin=True):
    n, mask = len(data), b'\x01\x02\x03\x04'
    size = bytes([0x80 | n]) if n < 126 else b'\xfe' + struct.pack('>H', n) if n < 65536 else b'\xff' + struct.pack('>Q', n)
    return bytes([(0x80 if fin else 0) | opcode]) + size + mask + bytes(b ^ mask[i % 4] for i, b in enumerate(data))


class Run:
    """An engine's connection through the switch."""

    def __init__(self, port, path='/devtools/browser/x'):
        self.sock, self.ids = socket.create_connection(('127.0.0.1', port), 15), 0
        self.sock.sendall(f'GET {path} HTTP/1.1\r\nHost: 127.0.0.1:{port}\r\nUpgrade: websocket\r\nConnection: Upgrade\r\n'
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
        app = BrowserApp()
        app.config = {}
        ask = lambda **said: app.browser_turn_action('browser_turn', said)  # noqa: E731
        self.assertEqual(ask(), {'theirs': False})
        self.turns.person('view', 'key')
        self.assertEqual(ask(), {'theirs': True, 'why': bp.WAITS})
        self.assertTrue(self.turns.state()['waits'])  # and the view's line says a run waits
        self.turns.gone('view')
        self.assertEqual(ask(acts=True), {'theirs': False})
        self.assertTrue(self.turns.person('phone', 'key'))  # behind the switch, which sees what a call does
        self.turns.gone('phone')
        app.config = {'browser_vnc': '/nowhere'}  # a desktop: OpenClaw reaches its browser without the switch
        ask(acts=True)
        self.assertFalse(self.turns.person('phone', 'key'))

    def test_everything_passes_unchanged_when_nobody_is_in_the_view(self):
        run = self.run_()
        for said in (SCRIPT, PRESS, RELEASE, {'method': 'Page.enable'}):
            self.assertIn('result', run.call(said))
        self.assertEqual([m['method'] for m in self.chrome.got], ['Runtime.evaluate', 'Input.dispatchMouseEvent', 'Input.dispatchMouseEvent', 'Page.enable'])
        self.assertNotIn(b'xtensions', self.chrome.head)  # no compression: the switch reads the messages

    def test_an_answer_is_not_held_up_on_its_way(self):
        run = self.run_()
        run.call({'method': 'Page.enable'})
        took = []
        for _ in range(50):
            began = time.monotonic()
            run.call({'method': 'Page.enable'})
            took.append(time.monotonic() - began)
        self.assertLess(sorted(took)[10], .03)  # the network held every answer sent in two pieces up for 40 ms; a busy computer only some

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
        for _ in range(20):  # until it is read: Playwright tries again by itself
            self.assertEqual(run.call(PRESS)['error']['message'], bp.AGAIN)
        self.chrome.fails = True
        run.call(READ)
        self.chrome.fails = False
        self.assertEqual(run.call(PRESS)['error']['message'], bp.AGAIN)  # a reading that failed is none
        run.call(READ)
        self.assertIn('result', run.call(PRESS))

    def test_after_reading_the_page_again_the_run_goes_on(self):
        run = self.run_()
        self.view('click')
        self.assertIn('result', run.call(READ))
        self.assertIn('result', run.call(PRESS))

    def test_a_script_that_changes_the_page_waits_for_the_reading_and_what_belongs_to_one_does_not(self):
        run = self.run_()
        self.view('click')
        change = {'method': 'Runtime.callFunctionOn', 'params': {'functionDeclaration': '(utilityScript, ...args) => utilityScript.evaluate(...args)', 'arguments': [
            {'value': 'async ([injected, node, { optionsToSelect: optionsToSelect2, force }]) => injected.selectOptions(node, optionsToSelect2)'}]}}
        for _ in range(20):
            self.assertEqual(run.call(change)['error']['message'], bp.AGAIN)
        library = '\n        (() => {\n        \n        const module = {};\n        \nvar __commonJS = obj => {'
        for said in ({'expression': library}, {'expression': library + 'ariaSnapshot' + ' ' * bp.SCRIPT}, {'expression': '(() => {\n          const out = [];\n'},
                     {'expression': 'document.querySelectorAll("[data-openclaw-cdp-ci]").forEach((el) => 0)'}, {'expression': browser_chrome.PAGE},
                     {'functionDeclaration': 'function(attribute) {\n          const roots = [];'}, {'functionDeclaration': '() => machine.state()'},
                     {'functionDeclaration': '(u, ...a) => u.evaluate(...a)', 'arguments': [{'value': '(h) => h.stop()'}]}):
            self.assertIn('result', run.call({'method': 'Runtime.evaluate' if 'expression' in said else 'Runtime.callFunctionOn', 'params': said}), said)
        self.assertEqual(run.call(PRESS)['error']['message'], bp.AGAIN)  # none of them is the reading
        self.assertIn('result', run.call(READ))
        self.assertIn('result', run.call(change))

    def test_openclaws_plugin_is_told_at_once_to_read_the_tab_first(self):
        run = self.run_()
        for session, tab in (('A1', 'T1'), ('B1', 'T2')):
            self.chrome.says({'method': 'Target.attachedToTarget', 'params': {'sessionId': session, 'targetInfo': {'targetId': tab, 'type': 'page'}}})
            run.answer()
        self.assertIsNone(self.turns.asked(tab='T1'))
        self.view('click')
        self.assertEqual(self.turns.asked(tab='T1'), bp.WAITS)
        time.sleep(0.7)
        run.call({**READ, 'sessionId': 'A1'})
        self.assertEqual([self.turns.asked(tab=t) for t in ('T1', 'T2', 't2', None)], [None, bp.AGAIN, None, None])

    def test_a_reading_over_a_connection_of_its_own_counts_for_that_tab(self):
        run = self.run_()
        for session, tab, kind, parent in (('A1', 'T1', 'page', ''), ('B1', 'T2', 'page', ''), ('F1', 'T9', 'iframe', 'A1')):
            self.chrome.says({'method': 'Target.attachedToTarget', 'params': {'sessionId': session, 'targetInfo': {'targetId': tab, 'type': kind}}, **({'sessionId': parent} if parent else {})})
        run.answer(), run.answer(), run.answer()
        self.view('click')
        time.sleep(0.7)
        other = Run(self.port, '/devtools/page/T1')
        self.addCleanup(other.sock.close)
        other.call({'method': 'Accessibility.getFullAXTree', 'sessionId': None})
        for session, goes in (('A1', True), ('F1', True), ('B1', False)):
            self.assertEqual('result' in run.call({**PRESS, 'sessionId': session}), goes, session)
        run.call({**RELEASE, 'sessionId': 'A1'})
        self.assertIn('error', run.call({'method': 'Target.closeTarget', 'sessionId': None, 'params': {'targetId': 'T2'}}))

    def test_a_tab_opened_after_the_persons_turn_is_the_runs_own(self):
        run = self.run_()
        self.view('click')
        self.assertIn('result', run.call({'method': 'Target.createTarget', 'sessionId': None, 'params': {'url': 'about:blank'}}))
        self.chrome.says({'method': 'Target.attachedToTarget', 'params': {'sessionId': 'N1', 'targetInfo': {'targetId': 'T3', 'type': 'page'}}})
        run.answer()
        self.assertIn('result', run.call({'method': 'Page.navigate', 'sessionId': 'N1', 'params': {'url': 'https://a.example'}}))

    def test_a_dialog_that_keeps_the_page_from_being_read_can_be_answered(self):
        run, dialog = self.run_(), {'method': 'Page.handleJavaScriptDialog', 'params': {'accept': False}}
        self.view('click')
        self.assertIn('error', run.call(dialog))
        self.assertIn('result', run.call(dialog))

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
        with mock.patch.object(bp, 'MIDWAY', 60), mock.patch.object(bp, 'OLD', 60):
            person = threading.Thread(target=self.view, args=('click',), daemon=True)
            person.start()
            time.sleep(0.2)
            self.assertTrue(person.is_alive())  # the person's click waits for the run's own to end
            run.call(RELEASE)
            person.join(20)
            self.assertFalse(person.is_alive())  # and no longer: not all of MIDWAY
        self.assertEqual(len(self.chrome.got), 2)

    def test_the_person_never_waits_long_for_an_action_without_an_answer(self):
        self.chrome.slow.add('Runtime.evaluate')
        run = self.run_()
        run.ask(SCRIPT)
        time.sleep(0.1)
        began = time.monotonic()
        with mock.patch.object(bp, 'OLD', 60):
            self.view('click')
        self.assertLess(time.monotonic() - began, 10)
        with mock.patch.object(bp, 'MIDWAY', 60), mock.patch.object(bp, 'OLD', 60):
            began = time.monotonic()
            self.view('click')
            self.assertLess(time.monotonic() - began, 10)  # their next click doesn't wait again

    def test_a_press_that_was_done_is_not_told_as_not_done(self):
        """OpenClaw's step: the press, then an empty question to the page, which came in the person's turn."""
        run = self.run_()
        run.call(PRESS), run.call(RELEASE)
        with mock.patch.object(bp, 'HOLD', 2), mock.patch.object(bp, 'QUIET', 20):
            self.view('click')
            began = time.monotonic()
            self.assertIn('result', run.call({'method': 'Runtime.evaluate', 'params': {'expression': 'void 0'}}))
            self.assertLess(time.monotonic() - began, 1.8)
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


class AnAnswerIsNotedFirst(Base):
    def test_an_action_right_after_the_reading_is_not_sent_back_to_read_again(self):
        run, noted = self.run_(), self.turns.answered
        self.view('click')
        time.sleep(0.7)
        with mock.patch.object(self.turns, 'answered', lambda *a: (time.sleep(0.2), noted(*a))):
            run.call(READ)
            self.assertNotIn('error', run.call(PRESS))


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
        run.call(READ)
        run.call(SCRIPT)  # filling in: focus by script, then the typing, which waits now
        time.sleep(bv.FRESH)
        with mock.patch.object(bp, 'SCRIPTS', 5):
            self.assertFalse(self.view('key'))

    def test_reading_does_not_take_the_focus(self):
        run = self.run_()
        self.view('click')
        run.call(READ), run.call({'method': 'Page.captureScreenshot'})
        self.assertTrue(self.view('key'))

    def test_a_view_opened_after_the_run_acted_asks_for_a_click_however_long_ago(self):
        run = self.run_()
        run.call(PRESS), run.call(RELEASE)
        for later in (0, 3600):
            with mock.patch.object(self.turns, 'clock', lambda: time.monotonic() + later):
                self.assertFalse(self.turns.person('phone', 'key'))
                self.assertTrue(self.turns.state()['click'])  # the view says to click
                self.turns.gone('phone')
        self.assertTrue(self.view('click'))
        self.assertTrue(self.view('key'))

    def test_the_dashboards_own_view_takes_its_turn_too(self):
        asks = self.turns.view()
        self.turns.acted()
        self.assertFalse(asks('key'))
        self.assertTrue(asks('click'))
        self.assertTrue(asks('key'))
        self.assertTrue(self.turns.theirs())
        asks('gone')
        self.assertFalse(self.turns.theirs())

    def test_without_the_switch_our_own_engine_says_itself_that_it_acted(self):
        self.turns.acted()
        self.assertFalse(self.turns.person('phone', 'key'))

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


class Reading(unittest.TestCase):
    def test_a_big_message_in_small_pieces_is_read_in_a_moment(self):
        piece, left = b'x' * 65536, [384]  # 24 MiB, an upload a run holds in memory

        class Conn:
            def recv(self, n):
                left[0] -= 1
                return piece if left[0] >= 0 else b''
        began = time.process_time()
        buffered = bc.Buffered(Conn(), b'head')
        self.assertEqual(buffered.read(4), b'head')
        self.assertEqual(len(buffered.read(384 * 65536)), 384 * 65536)
        self.assertLess(time.process_time() - began, 1)  # it copied all it had at every piece: 3.8 seconds

    def test_our_engine_gets_the_switchs_words_whole(self):
        for words in (bp.WAITS, bp.AGAIN):
            chrome = object.__new__(browser_chrome.Chrome)
            chrome.ids, chrome.sessions, chrome.asked, chrome.answers, chrome.over = itertools.count(1), {}, set(), {}, False
            chrome.heard, chrome.free, chrome.stopped = threading.Condition(), lambda: None, lambda: False
            chrome.send = lambda method, params, session, ident, asks: chrome.answers.update({ident: {'error': {'message': words}}})
            with self.assertRaises(browser_chrome.Trouble) as said:
                chrome.call('Page.reload')
            self.assertEqual(str(said.exception), words)


class TheUnit(unittest.TestCase):
    def test_a_relay_that_can_not_start_shows_the_screen_straight(self):
        with tempfile.TemporaryDirectory() as tmp, mock.patch.object(bv.signal, 'signal'):
            listen, shown = tmp + '/nowhere/person.sock', tmp + '/shown'
            self.assertEqual(bv.view(listen, tmp + '/vnc.sock', ['sh', '-c', f'echo "$1" > {shown}', 'sh', listen]), 0)
            self.assertEqual(Path(shown).read_text().strip(), tmp + '/vnc.sock')

    def test_the_unit_asks_the_program_itself_whether_the_relay_starts(self):
        self.assertEqual(bv.main(['view']), 0)
        self.assertIn('if /usr/bin/python3 %h/.openclaw/workspace/tools/personal-assistant/browser_viewer.py view >/dev/null 2>&1; then', (bv.UNITS / 'machine-browser-novnc.service').read_text())

    def test_the_viewers_service_goes_through_the_relay_and_without_it_straight(self):
        unit = (bv.UNITS / 'machine-browser-novnc.service').read_text()
        self.assertIn('browser_viewer.py view %t/machine-browser/person.sock %t/machine-browser/vnc.sock /usr/bin/websockify', unit)
        self.assertRegex(unit, r'else exec /usr/bin/websockify .*vnc\.sock 127')


if __name__ == '__main__':
    unittest.main()
