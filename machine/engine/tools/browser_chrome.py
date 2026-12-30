"""Drives Chrome over its own DevTools protocol for the engine's browser tool (browser.py): tabs, reading a page as lines,
and clicks and keys as a person's. No Playwright and no OpenClaw; the page half is browser_page.js.

One `Chrome` is one connection to one running browser, for one run. It touches only tabs it was given or opened itself. A
click counts as done only when the element was in view, nothing lay over it, and the page's own click event reached it."""
from __future__ import annotations

import base64
import itertools
import json
import re
import threading
import time
import urllib.parse
from pathlib import Path

from machine.setup.browser_login import browser_cdp
from machine import browser_person

LAYER = 3
PAGE = (Path(__file__).parent / 'browser_page.js').read_text(encoding='utf-8')
WORLD = 'the-machine'
ANSWER = 15       # seconds one DevTools call may take
AGAIN = 2         # seconds before a picture is asked for again
FIND = 1.5        # to find an element that is moving, covered or being drawn again
SETTLE = 2.5      # for a page to come to rest after an action; one that never does is read as it is
LOAD = 10         # for a new page to be there
STILL = 0.15      # nothing changed for this long: at rest
LASTS = 8         # a request still open this long, from before the run's last step, is one the page keeps open for news
QUICK = 2.5       # one that answers within this is a plain question, so its address is always waited for
RESTLESS = 0.6    # at least this long on a page with a part that never rests (browser_page.js): what the step did there can't be told from the rest
SIGN = 1.5        # what a press does shows within this, or it did nothing: a panel, a result
LISTS = 0.7       # and what typing does: a list of suggestions
FRAMES = 8        # iframes read in one page
TALL = 6000  # pixels of a long page in one picture
LET_GO = {'mousePressed': 'mouseReleased', 'keyDown': 'keyUp', 'rawKeyDown': 'keyUp'}
INSIDE = {'autoAttach': True, 'waitForDebuggerOnStart': True, 'flatten': True, 'filter': [{'type': 'iframe'}]}  # a frame in a process of its own waits for us
DOCUMENTS = {'patterns': [{'urlPattern': '*', 'resourceType': 'Document', 'requestStage': 'Request'}]}

KEYS = {'enter': ('Enter', 13, '\r'), 'tab': ('Tab', 9, ''), 'escape': ('Escape', 27, ''), 'backspace': ('Backspace', 8, ''), 'delete': ('Delete', 46, ''),
        'space': (' ', 32, ' '), 'arrowup': ('ArrowUp', 38, ''), 'arrowdown': ('ArrowDown', 40, ''), 'arrowleft': ('ArrowLeft', 37, ''),
        'arrowright': ('ArrowRight', 39, ''), 'home': ('Home', 36, ''), 'end': ('End', 35, ''), 'pageup': ('PageUp', 33, ''), 'pagedown': ('PageDown', 34, ''),
        **{f'f{n}': (f'F{n}', 111 + n, '') for n in range(1, 13)}}
ALIAS = {'esc': 'escape', 'return': 'enter', 'del': 'delete', ' ': 'space', 'up': 'arrowup', 'down': 'arrowdown', 'left': 'arrowleft', 'right': 'arrowright'}
MODIFIERS = {'alt': 1, 'control': 2, 'ctrl': 2, 'meta': 4, 'cmd': 4, 'command': 4, 'shift': 8}


class Trouble(Exception):
    """The browser or the page didn't do it; the words are for the model."""


class Late(Trouble):
    """No answer in the time given."""


class DialogOpen(Trouble):
    pass


class Gone(Trouble):
    """The page this was about is no longer there."""


def address(request):
    """What tells a page's requests apart: how and where, without what is asked there."""
    return request.get('method'), str(request.get('url') or '').partition('?')[0]


class Tab:
    def __init__(self, target, session, name):
        self.target, self.session, self.name, self.main = target, session, name, target
        self.worlds, self.children, self.dialog, self.downloads = {}, {}, None, []
        self.since = time.time()  # when the run's last step on it began
        self.told_of = None  # what the run was told of a download that ended since its last step
        self.sign = None  # (loads, changes, how long) from before the run's last step, until the page shows what it did (Chrome.mark)
        self.resting, self.stood = set(), 0  # what the page still waited for when that step began, and which page (loads) it was
        self.older = set()  # what it had asked for and not got when it was last at rest
        self.since_asked = {}  # {request: (when, its address)} of `asked`
        self.half = -1  # the page (loads) that was still loading something when it was last read, though it could be used
        self.unrested = ''  # why the page was read before it was at rest the last time, one word (settle)
        self.loads, self.asked, self.refs, self.lines, self.offset, self.url, self.title = 0, set(), {}, None, 0, '', ''
        self.refs_of = -1   # the page (loads) that `refs` are of
        self.keep = False   # to stay open for the owner
        self.earlier = False  # an earlier run of this to-do opened it
        self.wrote = None   # a list while its console is read
        self.unseen = None  # a click whose arrival wasn't seen
        self.shown = -1     # the page (loads) that `lines` are of
        self.acted = False  # something was clicked or typed here
        self.worked = False  # the last step was work, so a tab it opened is too
        self.controls = {}  # {number: what the page's script says of a control}, of its last reading
        self.put = {}       # {number: what the run wrote there since its last reading}
        self.theirs = {}    # {number: what the owner put there}, until the run was told so when it would write over it
        self.typed = []     # the numbers of those it still has to hear of
        self.looked = 0     # when the page was last read (time.monotonic)
        self.secret = {}    # {number: whether what is typed there may be a password or a code}, of this page
        self.went = None    # the first page asked for since the last click: (method, address)
        self.denied = None  # why the page it was led to is not opened
        self.told = time.monotonic()  # what the owner did in it before this, the run knows


class Chrome:
    """stopped: asked right before everything that is sent and during every wait; true ends the call at once. free: raises when a click
    or a key may not go out now, asked right before each. refused: why an address isn't opened, or None: asked
    for every page and frame before its request goes out, redirects too, as OpenClaw does."""

    def __init__(self, base, stopped=lambda: False, wide=(1280, 900), refused=lambda url: None, free=lambda: None):
        info = browser_cdp._http(base, '/json/version', timeout=20)
        path = urllib.parse.urlsplit(str(info.get('webSocketDebuggerUrl') or '')).path if isinstance(info, dict) else ''
        if '/devtools/browser' not in path:
            raise Trouble('the browser gave no DevTools address')
        self.socket = browser_cdp._Socket(base, path.rpartition('/devtools/browser')[2].lstrip('/'), 20, 'browser')
        self.socket.sock.settimeout(None)
        self.stopped, self.wide, self.refused, self.free = stopped, wide, refused, free
        self.ids, self.names, self.sending, self.heard = itertools.count(1), itertools.count(1), threading.Lock(), threading.Condition()
        self.waits = {}  # {command: session}: a frame that waits until its requests are held
        self.halves = False  # `browser_half_loaded` (tools/browser.py)
        self.lasting, self.plain = set(), set()  # addresses a page keeps open for news, and those that answered at once (address)
        self.answers, self.asked, self.tabs, self.sessions, self.over, self.next = {}, set(), {}, {}, False, 1
        self.reader = threading.Thread(target=self._read, name='engine-browser', daemon=True)
        self.reader.start()

    # --- the connection

    def _read(self):
        try:
            while True:
                said = json.loads(self.socket.receive())
                with self.heard:
                    if 'id' in said:
                        child = self.waits.pop(said['id'], None)
                        if child and 'error' not in said:  # its requests are held from here on: now it may go
                            self.send('Runtime.runIfWaitingForDebugger', session=child)
                        if said['id'] in self.asked:
                            self.answers[said['id']] = said
                    else:
                        self._event(said.get('sessionId'), said['method'], said.get('params') or {})
                    self.heard.notify_all()
        except Exception:  # noqa: BLE001 - whatever ended it, the connection is over
            with self.heard:
                self.over = True
                self.heard.notify_all()

    def _event(self, session, method, params):
        tab = self.sessions.get(session)
        if tab is None:
            return
        if method == 'Page.javascriptDialogOpening':
            tab.dialog = {'type': params.get('type'), 'message': str(params.get('message') or '')[:500], 'session': session}
        elif method == 'Page.javascriptDialogClosed':
            tab.dialog = None
        elif method == 'Page.frameNavigated':
            frame = params.get('frame') or {}
            tab.worlds.pop(frame.get('id'), None)
            if not frame.get('parentId') and session == tab.session:
                tab.loads += 1
                tab.asked.clear()
                tab.since_asked.clear()
        elif method == 'Page.downloadWillBegin':
            tab.downloads.append({'name': str(params.get('suggestedFilename') or 'a file')[:200], 'since': tab.since, 'guid': str(params.get('guid')), 'state': None, 'size': None})
        elif method == 'Page.downloadProgress':
            for item in tab.downloads:
                if item['guid'] == params.get('guid'):
                    item.update(state=params.get('state'), size=params.get('receivedBytes'), whole=params.get('totalBytes'))
        elif method == 'Runtime.consoleAPICalled' and tab.wrote is not None:
            tab.wrote.append(f"{params.get('type')}: " + ' '.join(str(a.get('value', a.get('description') or a.get('type'))) for a in params.get('args') or ()))
        elif method == 'Runtime.exceptionThrown' and tab.wrote is not None:
            gone = params.get('exceptionDetails') or {}
            tab.wrote.append(f"exception: {(gone.get('exception') or {}).get('description') or gone.get('text')}")
        elif method == 'Log.entryAdded' and tab.wrote is not None:
            entry = params.get('entry') or {}
            tab.wrote.append(f"{entry.get('level')}: {entry.get('text')} {entry.get('url') or ''}".rstrip())
        elif method == 'Fetch.requestPaused':  # not here: it can take a look at the network's names
            threading.Thread(target=self._asks, args=(tab, session, params), name='engine-browser-asks', daemon=True).start()
        elif method == 'Network.requestWillBeSent':
            if params.get('type') == 'Document' and params.get('frameId') == tab.main and tab.went is None:
                tab.went = (params['request'].get('method'), params['request'].get('url'))
            where = address(params.get('request') or {})
            if params.get('type') == 'Document' or params.get('type') in ('XHR', 'Fetch') and where not in self.lasting:
                tab.asked.add(params.get('requestId'))
                tab.since_asked[params.get('requestId')] = (time.monotonic(), where)
        elif method == 'Network.responseReceived' and (params.get('response') or {}).get('mimeType') == 'text/event-stream':  # news for as long as the page is open
            tab.asked.discard(params.get('requestId'))
        elif method in ('Network.loadingFinished', 'Network.loadingFailed'):
            tab.asked.discard(params.get('requestId'))
            when, where = tab.since_asked.pop(params.get('requestId'), (0, None))
            if where and method == 'Network.loadingFinished' and time.monotonic() - when < QUICK:
                self.plain.add(where)
                self.lasting.discard(where)
        elif method == 'Target.attachedToTarget':  # an iframe of another site, in a process of its own
            child, info = params['sessionId'], params.get('targetInfo') or {}
            if info.get('type') == 'iframe':
                tab.children[info['targetId']] = (child, session)
                self.sessions[child] = tab
                self.send('Page.enable', session=child)
                self.send('Target.setAutoAttach', INSIDE, child)
                held = next(self.ids)
                self.waits[held] = child
                self.send('Fetch.enable', DOCUMENTS, child, held)
        elif method == 'Target.detachedFromTarget':
            self.sessions.pop(params.get('sessionId'), None)
            tab.children = {k: v for k, v in tab.children.items() if v[0] != params.get('sessionId')}
        elif method == 'Inspector.targetCrashed':
            tab.dialog = None
            tab.loads += 1

    def _asks(self, tab, session, params):
        url = str((params.get('request') or {}).get('url') or '')
        try:
            why = 'This run is over.' if self.stopped() else self.refused(url) if re.match('https?:', url, re.I) else None
        except Exception:  # noqa: BLE001 - not known is no
            why = 'It could not be checked.'
        if why and params.get('frameId') == tab.main:
            tab.denied = why
        self.send(*(('Fetch.failRequest', {'requestId': params['requestId'], 'errorReason': 'Aborted'}) if why else ('Fetch.continueRequest', {'requestId': params['requestId']})), session)

    def send(self, method, params=None, session=None, ident=None, asks=False):
        """asks: not once the run is over (over() itself may: it cleans up)."""
        ident = ident or next(self.ids)
        with self.sending:
            if asks and self.stopped():
                raise Trouble('This run is over.')
            try:
                self.socket.send(json.dumps({'id': ident, 'method': method, 'params': params or {}, **({'sessionId': session} if session else {})}))
            except OSError:
                self.over = True

    @staticmethod
    def _beside(params):
        """A mouse button let go beside the page: as a person does who thinks better of it, so the press before it makes no click or drop."""
        return {**params, 'x': -1, 'y': -1} if params['type'] == 'mouseReleased' else params

    def call(self, method, params=None, session=None, timeout=ANSWER, again=None):
        """again: for what Chrome can leave hanging: every AGAIN seconds without an answer this is done and the same is
        asked once more. The first answer counts, whichever it is for."""
        idents, started, tab = [], time.monotonic(), self.sessions.get(session)
        kind = (params or {}).get('type') if method.startswith('Input.') else None
        lets_go = kind in LET_GO.values()  # what was pressed is let go, whatever happened since
        if method.startswith('Input.') and not lets_go:
            self.free()
            if kind not in ('mouseMoved', 'mouseWheel'):
                browser_person.TURNS.acted()
        sent = False

        def ask():
            idents.append(next(self.ids))
            self.asked.add(idents[-1])
            self.send(method, self._beside(params) if lets_go and self.stopped() else params, session, idents[-1], asks=not lets_go)
        try:
            ask()
            sent = True
            with self.heard:
                while not (come := [i for i in idents if i in self.answers]):
                    if self.over:
                        raise Gone('The connection to the browser was lost.')
                    if tab and tab.dialog and method != 'Page.handleJavaScriptDialog':
                        raise DialogOpen('A dialog is open on the page.')
                    if self.stopped():
                        raise Trouble('This run is over.')
                    if time.monotonic() > started + timeout:
                        raise Late('The page did not answer in time.')
                    if again and time.monotonic() > started + AGAIN * len(idents):
                        again()
                        ask()
                    self.heard.wait(0.1)
                said = self.answers.pop(come[0])
        except Trouble as problem:
            if sent and kind in LET_GO and not isinstance(problem, DialogOpen):
                self.send(method, self._beside({k: v for k, v in params.items() if k not in ('text', 'commands')} | {'type': LET_GO[kind]}), session)
            raise
        finally:
            with self.heard:  # one that comes later is not kept
                for ident in idents:
                    self.asked.discard(ident)
                    self.answers.pop(ident, None)
        if 'error' in said:
            words = str(said['error'].get('message'))
            if words in (browser_person.WAITS, browser_person.AGAIN):  # whole: the tool knows them by their words
                raise Trouble(words)
            raise (Gone if re.search(r'context|session|node with given|frame|navigat|target', words, re.I) else Trouble)(words[:200])
        return said.get('result') or {}

    def pause(self, seconds):
        with self.heard:
            self.heard.wait(seconds)
        if self.stopped():
            raise Trouble('This run is over.')

    def close(self):
        """The connection only: the browser and its tabs stay."""
        self.over = True
        self.socket.close()

    def let_go(self, tab):
        """A tab that stays for the owner: no request of it waits for us any more."""
        for session in (tab.session, *(s for s, _ in list(tab.children.values()))):
            try:
                self.call('Fetch.disable', session=session, timeout=3)
            except Trouble:
                pass

    # --- tabs

    def unsent(self, tab):
        """{url, left}: the address, and [kind, name] of each field with something typed in it, in any frame, of a sign-in,
        and of a frame that can't be read ('unread')."""
        frames, found = self.frames(tab), None
        for at, frame in enumerate(frames):
            try:
                page = self.run(tab, *frame, '() => machine.unsent()', timeout=3)
            except DialogOpen:
                raise
            except Trouble:
                if not at:
                    raise
                page = {'left': [['unread', '']]}
            found = {**found, 'left': found['left'] + page['left']} if found else page
        return found

    def attach(self, target, name=None):
        for tab in self.tabs.values():
            if tab.target == target:
                return tab
        session = self.call('Target.attachToTarget', {'targetId': target, 'flatten': True})['sessionId']
        tab = Tab(target, session, name or next(n for n in (f't{i}' for i in self.names) if n not in self.tabs))
        with self.heard:
            self.sessions[session] = tab
        self.tabs[tab.name] = tab
        for method, params in (('Page.enable', {}), ('Network.enable', {'maxTotalBufferSize': 0, 'maxResourceBufferSize': 0}),
                               ('Fetch.enable', DOCUMENTS),
                               ('Target.setAutoAttach', INSIDE),
                               ('Emulation.setFocusEmulationEnabled', {'enabled': True})):  # a tab behind another draws and scrolls as one in front
            try:
                self.call(method, params, session)
            except DialogOpen:
                break
            except Trouble:
                pass  # the owner's own Chrome (machine/browser_control.py) doesn't pass every one on
        if not tab.dialog:
            tab.main = self.call('Page.getFrameTree', session=session)['frameTree']['frame']['id']
        return tab

    def open(self, url):
        target = self.call('Target.createTarget', {'url': 'about:blank', 'background': True})['targetId']
        tab = self.attach(target)
        self.go(tab, url)
        return tab

    def go(self, tab, url):
        before, tab.denied = tab.loads, None
        answer = self.call('Page.navigate', {'url': url}, tab.session, timeout=30)
        self.led(tab)
        if answer.get('errorText') and answer['errorText'] != 'net::ERR_ABORTED':  # aborted: it became a download
            raise Trouble(f"The page did not open: {answer['errorText']}.")
        self.settle(tab, before if answer.get('loaderId') else None)

    def led(self, tab):
        """Raises when the page was led to an address that isn't opened: nothing went out to it, and the page is still the one before."""
        why, tab.denied = tab.denied, None
        if why:
            raise Trouble('The site led to an address that is not opened. ' + why)

    def back(self, tab, step=-1):
        history = self.call('Page.getNavigationHistory', session=tab.session)
        at = history['currentIndex'] + step
        if not 0 <= at < len(history['entries']):
            raise Trouble('There is no page to go to that way.')
        self.call('Page.navigateToHistoryEntry', {'entryId': history['entries'][at]['id']}, tab.session)
        self.pause(0.1)
        self.settle(tab)

    def shut(self, tab):
        """Closes a tab; a page that asks whether to leave is told yes."""
        self.call('Target.closeTarget', {'targetId': tab.target})
        if tab.dialog:
            try:
                self.call('Page.handleJavaScriptDialog', {'accept': True}, tab.session, timeout=3)
            except Trouble:
                pass
        self.tabs.pop(tab.name, None)

    def alive(self, target):
        return any(t['targetId'] == target for t in self.targets())

    def targets(self):
        return [t for t in self.call('Target.getTargets')['targetInfos'] if t.get('type') == 'page']

    def opened_by(self, tab):
        """Tabs this tab's page opened that we don't have yet."""
        mine = {t.target for t in self.tabs.values()}
        return [self.attach(t['targetId']) for t in self.targets() if t.get('openerId') == tab.target and t['targetId'] not in mine]

    # --- the page

    def frames(self, tab):
        """[(frame id, session)] of the page, the main one first."""
        found = []
        def walk(tree, session):
            found.append((tree['frame']['id'], session))
            for child in tree.get('childFrames') or ():
                if child['frame']['id'] not in tab.children:
                    walk(child, session)
        walk(self.call('Page.getFrameTree', session=tab.session)['frameTree'], tab.session)
        for session, _ in list(tab.children.values()):
            try:
                walk(self.call('Page.getFrameTree', session=session, timeout=3)['frameTree'], session)
            except DialogOpen:
                raise
            except Trouble:
                pass
        return found

    def world(self, tab, frame, session):
        context = tab.worlds.get(frame)
        if context is None:
            context = self.call('Page.createIsolatedWorld', {'frameId': frame, 'worldName': WORLD}, session)['executionContextId']
            self.call('Runtime.evaluate', {'expression': PAGE, 'contextId': context}, session)
            tab.worlds[frame] = context
        return context

    def run(self, tab, frame, session, function, *args, by_value=True, timeout=ANSWER):
        """A function of ours in a frame's own world. args: values, or {'objectId': …} for an element."""
        for attempt in (0, 1):
            context = self.world(tab, frame, session)
            try:
                got = self.call('Runtime.callFunctionOn', {'functionDeclaration': function, 'executionContextId': context, 'returnByValue': by_value, 'awaitPromise': True,
                                                           'arguments': [a if isinstance(a, dict) and 'objectId' in a else {'value': a} for a in args]}, session, timeout)
            except Gone:
                tab.worlds.pop(frame, None)
                if attempt:
                    raise
                continue
            if got.get('exceptionDetails'):
                raise Trouble('The page could not be read.')
            return got['result'].get('value') if by_value else got['result']
        raise Gone('The page moved on.')

    def read(self, tab, urls=False):
        """The page's lines, those of its iframes where they stand. Keeps which frame each reference is in."""
        frames = self.frames(tab)
        found = None
        for _ in range(3):
            try:
                found = self.run(tab, *frames[0], '(n, u) => machine.read(n, u)', self.next, urls)
                break
            except Gone:
                self.pause(0.2)
                frames = self.frames(tab)
        if found is None:
            raise Trouble('The page keeps loading anew: it can’t be read now.')
        if tab.refs_of != tab.loads:  # another page: the old references mean nothing here
            tab.refs, tab.secret, tab.refs_of = {}, {}, tab.loads
        tab.controls = {}
        tab.url, tab.title = found['url'], found['title']
        found['lines'] = self._with_frames(tab, frames, frames[0], found, urls, [FRAMES])
        return found

    def _with_frames(self, tab, frames, here, found, urls, left):
        self.next = max(self.next, found['next'])
        for control in found['controls']:  # by the page's script, never by what a line looks like
            tab.refs[control['id']], tab.controls[control['id']], tab.secret[control['id']] = here, control, control['secret']
        lines, insides = found['lines'], {}
        for index, at in enumerate(found['frames']):
            if left[0] <= 0:
                break
            left[0] -= 1
            try:
                element = self.run(tab, *here, '(i) => machine.frame(i)', index, by_value=False)
                inside = self.call('DOM.describeNode', {'objectId': element['objectId']}, here[1])['node'].get('frameId')
                there = next((f for f in frames if f[0] == inside), None)
                if there is None:
                    continue  # another site's, in the owner's own Chrome: only its name
                part = self.run(tab, *there, '(n, u) => machine.read(n, u)', self.next, urls)
                insides[at] = self._with_frames(tab, frames, there, part, urls, left)
            except DialogOpen:
                raise
            except (Trouble, KeyError):
                continue
        return [text for at, line in enumerate(lines) for text in (line, *insides.get(at, ()))]

    def mark(self, tab, ref=None, within=SIGN):
        """Right before the last step of a call: settle then also waits for the first sign of what that step did (`within` at most), and for
        what the page puts up meanwhile without a word: a gray block, a spinner, the pressed button switched off, a part it emptied (`within`
        at most)."""
        try:
            frame, session = tab.refs.get(ref, (tab.main, tab.session))
            inside = frame != tab.main  # then the page around it shows nothing
            changes = self.run(tab, tab.main, tab.session, '(id) => machine.mark(id)', None if inside else ref, timeout=3)
            tab.sign = None if inside else (tab.loads, changes, within)
        except Trouble:
            tab.sign = None

    def settle(self, tab, before=None, least=0.08, all_in=False):
        """Waits until the page is at rest: loaded, what it asked for is in, nothing changed for a moment, and no 'Loading…'.
        before: tab.loads from before a navigation that surely comes. all_in: also wait for what was still coming when it was last
        read; after a step only for what that step asked for, as a page can keep one open for news. A part of the page that changed all
        the time already (a carousel, a counter) isn't waited for, nor a request that lasts (kept_open). tab.unrested says why it was
        read before it was at rest: moving, loading, asked or busy."""
        tab.unrested, sign, tab.sign = '', tab.sign, None
        self.kept_open(tab)
        started, older = time.monotonic(), set() if all_in or before is not None else set(tab.older)
        while before is not None and tab.loads == before and time.monotonic() - started < LOAD:
            self.pause(0.05)
        came, tab.older = tab.loads, set(tab.asked)
        while time.monotonic() - started < (LOAD if tab.loads != came or before is not None else SETTLE):
            if tab.dialog:
                return
            tab.older = set(tab.asked)
            try:
                state = self.run(tab, tab.main, tab.session, '() => machine.state()', timeout=3)
            except DialogOpen:
                return
            except Trouble:
                self.pause(0.1)
                continue
            waited = time.monotonic() - started
            if state['restless']:
                least = max(least, RESTLESS)
            if state['ready'] != 'loading' and state['still'] >= STILL * 1000 and waited > least and (not tab.asked - older or waited > SETTLE) and (state['ready'] == 'complete' or waited > SETTLE or self.halves and tab.half == tab.loads):
                if sign and waited < sign[2] and ((tab.loads, state['changes']) == sign[:2] or state['emptied']) and not tab.dialog and not tab.downloads or sign and state['working'] and waited < SETTLE:
                    self.pause(0.05)
                    continue
                if not state['busy'] or waited > SETTLE:
                    if state['ready'] != 'complete':  # a picture or an ad that never comes: waited for once, not after every step
                        tab.half = tab.loads
                    if waited > SETTLE:
                        tab.unrested = 'loading' if state['ready'] != 'complete' else 'asked' if tab.asked - older else 'busy' if state['busy'] else ''
                    return
            elif state['ready'] != 'loading' and waited > SETTLE:
                tab.unrested = 'moving'
                return
            self.pause(0.05)
        tab.unrested = 'loading'

    def kept_open(self, tab):
        """A request that was open before the run's last step on the page and has been for LASTS is one the page keeps open for news (a
        chat, a mailbox): neither it nor the next one to its address is waited for. Never an address that also answers at once."""
        for ident in tab.asked & tab.resting:
            when, where = tab.since_asked.get(ident, (None, None))
            if where and where not in self.plain and time.monotonic() - when > LASTS:
                self.lasting.add(where)
                tab.asked.discard(ident)
        tab.asked -= {ident for ident in tab.asked if tab.since_asked.get(ident, (0, None))[1] in self.lasting}  # and what this step just asked there

    # --- hands

    def element(self, tab, ref):
        if ref not in tab.refs:
            raise Trouble(f'There is no e{ref} on this page. Use a reference from its latest reading.')
        frame, session = tab.refs[ref]
        try:
            found = self.run(tab, frame, session, '(i) => machine.find(i)', ref, by_value=False)
        except Gone:
            raise Trouble(f'e{ref} went with its page.') from None
        if 'objectId' not in found:
            raise Trouble(f'e{ref} is no longer on the page.')
        return found, frame, session

    def offset(self, tab, session):
        """Where a frame of another process stands in the tab, added up over the frames it sits in."""
        x = y = 0
        while session != tab.session:
            frame, parent = next(((f, p) for f, (s, p) in tab.children.items() if s == session), (None, tab.session))
            if frame is None:
                break
            owner = self.call('DOM.getFrameOwner', {'frameId': frame}, parent)
            box = self.call('DOM.getBoxModel', {'backendNodeId': owner['backendNodeId']}, parent)['model']['content']
            x, y, session = x + box[0], y + box[1], parent
        return x, y

    def point(self, tab, ref, check=True):
        """The middle of an element once it is in view, standing still and with nothing over it: (x, y, element, frame, session)."""
        until, why = time.monotonic() + FIND, ''
        while True:
            found, frame, session = self.element(tab, ref)
            if check and self.run(tab, frame, session, '(e) => machine.off(e)', found):
                why = 'is disabled'
            else:
                target = self.run(tab, frame, session, '(e) => machine.stand(e)', found, by_value=False)
                try:
                    self.call('DOM.scrollIntoViewIfNeeded', {'objectId': target['objectId']}, session)
                    first = self._middle(target, session)
                    self.pause(0.03)
                    here = self._middle(target, session)
                except DialogOpen:
                    raise
                except Trouble:
                    first = here = None
                if here is None:
                    why = 'is not visible'
                elif first != here:
                    why = 'keeps moving'
                else:
                    x, y = self.offset(tab, session)
                    x, y = here[0] + x, here[1] + y
                    over = self.run(tab, frame, session, '(e) => machine.covered(e)', target) if check else ''
                    if check and not over and frame != tab.main:  # and nothing of the page over its frame
                        over = self.run(tab, tab.main, tab.session, '(x, y) => machine.framed(x, y)', x, y)
                    if not over:
                        return x, y, found, frame, session
                    why = f'is covered by {over}'
            if time.monotonic() > until:
                raise Trouble(f'Not done: e{ref} {why}.')
            self.pause(0.1)

    def _middle(self, element, session):
        for quad in self.call('DOM.getContentQuads', {'objectId': element['objectId']}, session)['quads']:
            xs, ys = quad[0::2], quad[1::2]
            if max(xs) - min(xs) > 1 and max(ys) - min(ys) > 1:
                return round(sum(xs) / 4, 1), round(sum(ys) / 4, 1)
        return None

    def click(self, tab, ref, double=False, button='left', modifiers=()):
        """Whether the page's click event was seen on the element; None: none was seen (some menus act on the press already)."""
        x, y, element, frame, session = self.point(tab, ref)
        loads, tab.went = tab.loads, None
        self._felt(tab, f'at e{ref}', x, y, element, frame, session)
        self.mouse(tab, x, y, double, button, modifiers)
        if button != 'left' or double or tab.loads != loads or tab.dialog:
            return True
        try:
            landed = self.run(tab, frame, session, '() => machine.landed()', timeout=3)
        except Trouble:
            return True  # the page left: what a click on a link does
        if landed is False:
            raise Trouble(f'The click did not reach e{ref}: the page moved while it was made. Look at the page again.')
        return landed

    def _felt(self, tab, part, x, y, element, frame, session):
        """Before a press: waits until this element's frame feels the mouse there. One that another process draws can hear of it seconds later
        on a busy computer: a press before that could still arrive when nobody looks anymore, and be made twice."""
        self.run(tab, frame, session, '(e) => machine.arm(e)', element)
        until, step = time.monotonic() + LOAD, 0
        while session != tab.session and not self.run(tab, frame, session, '() => machine.near()'):
            if time.monotonic() > until:
                raise Trouble(f'Not done: the part of the page {part} does not take the mouse yet. Nothing was pressed.')
            step = 1 - step
            self._glide(tab, x + step, y)
            self.pause(0.05)

    def click_at(self, tab, x, y, *how):
        """A click on a spot of the picture, whatever is there."""
        frame, session, at = tab.main, tab.session, (x, y)
        while 'objectId' in (hit := self.run(tab, frame, session, '(x, y) => machine.under(x, y)', *at, by_value=False)):
            inside = self.call('DOM.describeNode', {'objectId': hit['objectId']}, session)['node'].get('frameId')
            there = inside and next((f for f in self.frames(tab) if f[0] == inside), None)
            if not there:  # no frame, or another site's in the owner's own Chrome, which can't be asked
                self._felt(tab, f'at {x},{y}', x, y, hit, frame, session)
                break
            at = self.run(tab, frame, session, '(e, x, y) => machine.within(e, x, y)', hit, *at)
            frame, session = there
        self.mouse(tab, x, y, *how)

    def followed(self, tab, ref, to):
        """Whether the last click, on this link, did nothing but follow it. A page that acts on the click itself keeps the browser from
        following: that can be anything. Where the page is gone, what was asked for says it."""
        try:
            said = self.run(tab, *tab.refs[ref], '() => machine.followed()', timeout=3)
        except (Trouble, KeyError):
            said = None
        return tab.went == ('GET', to) if said is None else said

    def mouse(self, tab, x, y, double=False, button='left', modifiers=()):
        held = sum({MODIFIERS.get(str(m).lower(), 0) for m in modifiers})
        self._glide(tab, x, y, held)
        for count in (1, 2) if double else (1,):
            for kind in ('mousePressed', 'mouseReleased'):
                if not self._mouse(tab, kind, x, y, held, button=button, clickCount=count):
                    return

    def _glide(self, tab, x, y, held=0):
        """The mouse moved, without waiting to hear so: a tab behind another answers only after a second. The press comes after it anyway."""
        self.free()
        self.send('Input.dispatchMouseEvent', {'type': 'mouseMoved', 'x': x, 'y': y, 'modifiers': held}, tab.session, asks=True)

    def _mouse(self, tab, kind, x, y, held=0, **more):
        try:
            self.call('Input.dispatchMouseEvent', {'type': kind, 'x': x, 'y': y, 'modifiers': held, **more}, tab.session)
            return True
        except DialogOpen:  # what the click did
            return False

    def hover(self, tab, ref):
        x, y, *_ = self.point(tab, ref, check=False)
        self._mouse(tab, 'mouseMoved', x - 1, y)
        self._mouse(tab, 'mouseMoved', x, y)

    def drag(self, tab, start, end):
        x, y, *where = self.point(tab, start)
        self._felt(tab, f'at e{start}', x, y, *where)
        self._mouse(tab, 'mouseMoved', x, y)
        self._mouse(tab, 'mousePressed', x, y, button='left', clickCount=1)
        try:
            to_x, to_y, *_ = self.point(tab, end, check=False)
            for part in (0.3, 0.7, 1):
                self._mouse(tab, 'mouseMoved', x + (to_x - x) * part, y + (to_y - y) * part, button='left', buttons=1)
        except Trouble:
            self.send('Input.dispatchMouseEvent', self._beside({'type': 'mouseReleased', 'button': 'left', 'clickCount': 1}), tab.session)
            raise
        self._mouse(tab, 'mouseReleased', to_x, to_y, button='left', clickCount=1)

    def write(self, tab, ref, text, slowly=False):
        """Puts the text in a field in place of what is there, as typing does."""
        element, frame, session = self.element(tab, ref)
        self.call('DOM.scrollIntoViewIfNeeded', {'objectId': element['objectId']}, session)
        said = self.run(tab, frame, session, '(e, t) => machine.ready(e, t)', element, text)
        if said == 'set':
            return
        if said:
            raise Trouble(f'Not done: {said}.')
        if not text:
            self.press(tab, 'Delete', session)
        elif slowly:
            for letter in text:
                self.call('Input.dispatchKeyEvent', {'type': 'keyDown', 'text': letter, 'key': letter}, session)
                self.call('Input.dispatchKeyEvent', {'type': 'keyUp', 'key': letter}, session)
        else:
            self.call('Input.insertText', {'text': text}, session)

    def press(self, tab, key, session=None):
        *held, last = re.split(r'\+(?=.)', key) if len(key) > 1 else [key]
        bits = sum({MODIFIERS[m.lower()] for m in held if m.lower() in MODIFIERS})
        name, code, text = KEYS.get(ALIAS.get(last.lower(), last.lower()), (last, ord(last.upper()) if len(last) == 1 else 0, last if len(last) == 1 else ''))
        if not code:
            raise Trouble(f'There is no key {last}.')
        text = '' if bits & 7 else text
        told = {'key': name, 'code': name if len(name) > 1 else 'Space' if name == ' ' else f'Key{name.upper()}' if name.isalpha() else '', 'windowsVirtualKeyCode': code, 'modifiers': bits,
                **({'commands': ['selectAll']} if bits & 6 and name.lower() == 'a' else {})}
        scrolls = name in ('End', 'Home', 'PageDown', 'PageUp') and not bits and session is None
        at = self.run(tab, tab.main, tab.session, '() => machine.at()') if scrolls else None
        try:
            self.call('Input.dispatchKeyEvent', {'type': 'keyDown' if text else 'rawKeyDown', **told, **({'text': text} if text else {})}, session or tab.session)
            self.call('Input.dispatchKeyEvent', {'type': 'keyUp', **told}, session or tab.session)
            if scrolls:  # a tab behind another hears the key but doesn't always scroll by it
                self.pause(0.1)
                if self.run(tab, tab.main, tab.session, '() => machine.at()') == at:
                    self.run(tab, tab.main, tab.session, '(k) => machine.scroll(k)', name)
                # the page hears of a scroll at its next drawing, which is slow to come behind another tab
                self.run(tab, tab.main, tab.session, '() => new Promise(r => { setTimeout(r, 2000); requestAnimationFrame(() => requestAnimationFrame(() => r())); })')
        except DialogOpen:
            pass

    def choose(self, tab, ref, values):
        element, frame, session = self.element(tab, ref)
        said = self.run(tab, frame, session, "(e, v) => e.tagName === 'SELECT' ? machine.choose(e, v) : 'not a native list: click it, then click the option'", element, values)
        if said:
            raise Trouble(f'Not done: {said}.')

    def link(self, tab, ref):
        """The address a link on the page leads to."""
        element, frame, session = self.element(tab, ref)
        found = self.run(tab, frame, session, "(e) => { const a = e.closest?.('a[href]'); return a ? String(a.href) : ''; }", element)
        if not found:
            raise Trouble(f'e{ref} is no link: click it.')
        return found

    def scroll_to(self, tab, ref):
        element, _, session = self.element(tab, ref)
        self.call('DOM.scrollIntoViewIfNeeded', {'objectId': element['objectId']}, session)

    def origin(self, tab, ref):
        """The site of the page or frame this field is in, as it is now."""
        element, frame, session = self.element(tab, ref)
        return str(self.run(tab, frame, session, '(e) => String(e.ownerDocument.location.origin)', element) or '')

    def now(self, tab, ref):
        """What an element is now: {'kind', 'native': a list of the browser's own, 'checked'}; {} when it is gone."""
        try:
            element, frame, session = self.element(tab, ref)
            return self.run(tab, frame, session, '(e) => machine.is(e)', element)
        except Trouble:
            return {}

    def called(self, tab, ref):
        """What a control is called now, as a reading would say it; None when it is gone or can't be asked."""
        try:
            element, frame, session = self.element(tab, ref)
            return self.run(tab, frame, session, '(e) => machine.called(e)', element)
        except Trouble:
            return None

    def alone(self, tab, ref):
        """The language around a form's only button ('' when the page doesn't say); None for any other control."""
        try:
            element, frame, session = self.element(tab, ref)
            return self.run(tab, frame, session, '(e) => machine.alone(e)', element)
        except Trouble:
            return None

    def has(self, tab, text):
        return any(self._has(tab, frame, session, text) for frame, session in self.frames(tab))

    def _has(self, tab, frame, session, text):
        try:
            return self.run(tab, frame, session, '(t) => machine.has(t)', text)
        except DialogOpen:
            raise
        except Trouble:
            return False

    def shows_file(self, tab):
        """The kind of file a tab shows instead of a page, like application/pdf; '' for a page."""
        try:
            kind = str(self.run(tab, tab.main, tab.session, '() => document.contentType', timeout=3) or '')
        except Trouble:
            return ''
        return '' if re.search(r'html|xml|^text/|json', kind) else kind[:60]

    def keep_file(self, tab):
        """The file this tab shows as a download, asked for as the page itself would, with its sign-in."""
        self.run(tab, tab.main, tab.session, "() => { const a = document.createElement('a'); a.href = location.href; a.download = ''; a.click(); }")

    def evaluate(self, tab, function, ref=None, timeout=20):
        """The run's own script, in the page itself (not in our world)."""
        if ref is None:
            got = self.call('Runtime.evaluate', {'expression': f'({function})()', 'returnByValue': True, 'awaitPromise': True, 'userGesture': True}, tab.session, timeout)
        else:
            element, _, session = self.element(tab, ref)
            node = self.call('DOM.describeNode', {'objectId': element['objectId']}, session)['node']['backendNodeId']
            here = self.call('DOM.resolveNode', {'backendNodeId': node}, session)['object']
            got = self.call('Runtime.callFunctionOn', {'functionDeclaration': f'function() {{ return ({function})(this) }}', 'objectId': here['objectId'], 'returnByValue': True,
                                                       'awaitPromise': True, 'userGesture': True}, session, timeout)
        if got.get('exceptionDetails'):
            details = got['exceptionDetails']
            raise Trouble('The script failed: ' + str((details.get('exception') or {}).get('description') or details.get('text')).split('\n')[0][:300])
        return got['result'].get('value')

    def upload(self, tab, ref, paths):
        """Files into a file field, or into the one that the element there opens."""
        element, frame, session = self.element(tab, ref)
        field = self.run(tab, frame, session, "(e) => e.type === 'file' ? e : e.control?.type === 'file' ? e.control : e.querySelector?.('input[type=file]') || e.parentElement?.querySelector('input[type=file]')", element, by_value=False)
        if 'objectId' not in field:
            raise Trouble(f'e{ref} is no file field and has none beside it.')
        self.call('DOM.setFileInputFiles', {'files': [str(p) for p in paths], 'objectId': field['objectId']}, session)

    def answer(self, tab, accept, text=None):
        if not tab.dialog:
            raise Trouble('No dialog is open.')
        self.call('Page.handleJavaScriptDialog', {'accept': bool(accept), **({'promptText': text} if text is not None else {})}, tab.dialog['session'])
        tab.dialog = None

    def pdf(self, tab):
        return base64.b64decode(self.call('Page.printToPDF', {'printBackground': True}, tab.session, timeout=30)['data'])

    def picture(self, tab, ref=None, whole=False):
        """The part of the page in view as a JPEG, or the part around one element, or the whole page. And whether it was cut."""
        if ref is not None:
            self.scroll_to(tab, ref)
        asked, cut = {'format': 'jpeg', 'quality': 60, 'optimizeForSpeed': True}, False
        if whole:
            size = self.call('Page.getLayoutMetrics', session=tab.session)['cssContentSize']
            cut = size['height'] > TALL
            asked.update(captureBeyondViewport=True, clip={'x': 0, 'y': 0, 'width': size['width'], 'height': min(size['height'], TALL), 'scale': 1})
        # a tab behind another isn't always drawn again by itself; the picture waits for that, and one that hangs stays hanging
        return base64.b64decode(self.call('Page.captureScreenshot', asked, tab.session, timeout=20, again=lambda: self.draw(tab))['data']), cut

    def draw(self, tab):
        """Has the page drawn again, without anything on it changed."""
        self.send('Runtime.evaluate', {'expression': 'requestAnimationFrame(() => {})'}, tab.session, asks=True)

    def console(self, tab):
        """What the page wrote to its console, its errors and what the browser said of it. Chrome tells it all again each time it is asked,
        and it is asked only here: a page can notice."""
        tab.wrote = []
        for method in ('Runtime.enable', 'Log.enable'):
            self.call(method, session=tab.session)
        self.pause(0.2)
        for method in ('Runtime.disable', 'Log.disable'):
            self.call(method, session=tab.session)
        wrote, tab.wrote = tab.wrote, None
        return wrote

    def resize(self, tab, width, height):
        self.call('Emulation.setDeviceMetricsOverride', {'width': int(width), 'height': int(height), 'deviceScaleFactor': 0, 'mobile': False}, tab.session)

    def emulate(self, tab, scheme=None, zone=None, locale=None):
        """How this tab shows a page, until the run ends."""
        if scheme:
            self.call('Emulation.setEmulatedMedia', {'features': [{'name': 'prefers-color-scheme', 'value': '' if scheme == 'none' else str(scheme)}]}, tab.session)
        if zone:
            self.call('Emulation.setTimezoneOverride', {'timezoneId': str(zone)}, tab.session)
        if locale:
            self.call('Emulation.setLocaleOverride', {'locale': str(locale)}, tab.session)
