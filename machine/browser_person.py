"""One of the two has the Machine's browser at a time: the person in its live view, or a run.

The live view (noVNC) puts the person's keys straight into the browser's screen, where they go to whatever has the
focus, also a button a run pressed a moment ago: a space typed in a note pressed a page's Order (December 2026). So the
view's way in (browser_viewer.PersonsInput) asks here before it lets a click or a key through, and the switch every
engine's browser commands pass (browser_control._pass) asks before it lets a run's action through:

- From the person's click or key on, a run's actions wait (act), at most HOLD seconds, less than an engine's own time
  for a step, and are then refused with WAITS. Actions already sent end first (person waits for them, MIDWAY at most).
- The person has it until QUIET seconds without a click or key, or until they close the view.
- After their turn a run does nothing in a tab it had before (AGAIN) until it has read that tab: by tab, not by connection,
  since OpenClaw reads some pages over a connection of their own. A tab it opens afterwards is its own. Refused every time:
  OpenClaw's Playwright tries a refused step again by itself, for 8 seconds, and then only says that it timed out. So its
  plugin asks first, and says it at once (asked).
- A key of theirs is dropped while the focus is a run's: it acted after their last click here, however long ago. A click
  gives them the focus, and their keys go through; the view says so.

Moving the mouse and scrolling are only looking. Nothing here reads what is typed: only that it was a click or a key."""
import json
import re
import secrets
import threading
import time

LAYER = 0

QUIET = 10
HOLD = 6
MIDWAY = 1
OLD = 5  # an action without an answer for this long (a script that waits for something) is not waited for
SCRIPTS = 2  # a run's script this short ago can have moved the focus: filling in a field focuses it so, right before the typing
# The first can come in the middle of a step, after its press went through (an engine looks at the page then): never "not done"
WAITS = ('The owner is using this browser right now, so it waits. That is no reason to stop: they are done soon. Your last step can be done already: '
         'read the page again in a moment, and do only what is still to do.')
AGAIN = 'The owner used this browser since you last read the page, and can have changed it. Your last step can be done already, or not at all. Read the page again first.'

ACTS = re.compile(r'Input\.|Runtime\.(evaluate|callFunctionOn)$|DOM\.(focus|setFileInputFiles|scrollIntoViewIfNeeded)$|Page\.(navigate|navigateToHistoryEntry|reload|close|'
                  r'bringToFront|handleJavaScriptDialog)$|Target\.(createTarget|activateTarget|closeTarget)$')
LOOKS = re.compile(r'Runtime\.')  # reads the page, or acts on it: only its script knows. Waits as an action, moves no focus by itself
MOVES = re.compile(r'Page\.(close|reload|handleJavaScriptDialog)$|Target\.closeTarget$|DOM\.scrollIntoViewIfNeeded$')  # moves no focus
READS = re.compile(r'ariaSnapshot|machine\.read\(', re.I)  # OpenClaw's snapshot (Playwright's) and our engine's
TREE = 'Accessibility.getFullAXTree'  # OpenClaw's other snapshots
# What belongs to a reading or only looks, as the engines send it (recorded from OpenClaw 2026.11.33): their libraries, OpenClaw's
# marks for its references, Playwright's end of a click, and our engine's questions to the page
HELPS = re.compile(r'"expression": ?"(?:(?:\\n|\s)*\(\(\) => \{(?:\\n|\s)*const (?:module = \{\}|out = \[\]);|document\.querySelectorAll\(\\"\[data-openclaw|'
                   r'// What the engine.s browser tool runs in a page)|"functionDeclaration": ?"function\(attribute\) \{|"\(h\) => h\.stop\(\)"|'
                   r'"\([a-z, ]*\) => machine\.(?:state|frame|framed|has|is|at|covered|find|off|near|landed|followed)\(')
ATTACHED = re.compile(rb'\{"method":"Target\.attachedToTarget","params":\{"sessionId":"(\w+)","targetInfo":\{"targetId":"(\w+)","type":"(\w+)"')
PARENT = re.compile(rb'"sessionId":"(\w+)"\}$')
NOTHING = 'void 0'  # OpenClaw asks the page this after a press, to see that it still answers; refused, a press that was done looked failed
SCRIPT = 20000  # a longer message is a library put in the page, whatever words are in it
PRESSES, LETS_GO = ('mousePressed', 'keyDown', 'rawKeyDown', 'touchStart'), ('mouseReleased', 'keyUp', 'touchEnd', 'touchCancel')


class Client:
    """A run's connection, as the switch has it."""

    def __init__(self, tab=None, since=0):
        self.since = since
        self.sent = {}  # actions not answered yet: {id: since}
        self.down = set()  # what is pressed: 'mouse', 'key'
        self.tab, self.tabs = tab, {}  # the tab it is a connection to, or {session: tab}, an iframe's its page's
        self.reading = {}  # readings not answered yet: {id: (tab, since)}

    def midway(self, now):
        return bool(self.down) or any(now - since < OLD for since in self.sent.values())


class Turns:
    def __init__(self, clock=time.monotonic):
        self.clock, self.change = clock, threading.Condition()
        self.clients, self.views = set(), {}  # views: {the view's id: whether they clicked or typed in it}
        self.until, self.moved, self.script, self.waited, self.lost = 0, None, None, False, False
        self.touched, self.tabs, self.told = None, {}, set()  # their last click or key; {tab: [first seen, last read]}; tabs whose dialog was refused since

    def theirs(self):
        return self.clock() < self.until

    # --- the person
    def person(self, view, what):
        """Their 'click' or 'key' in the view: True once it may go through, False for a key that would reach what a run
        put the focus on."""
        with self.change:
            now = self.clock()
            starts = now >= self.until
            self.until = now + QUIET
            self.touched = now
            if starts:
                self.told = set()
                self.waited = self.lost = False
                end = now + MIDWAY
                while any(c.midway(now) for c in self.clients) and (left := end - self.clock()) > 0:
                    self.change.wait(left)
                self.until = self.clock() + QUIET
            if starts and self.moved is None and self.script is not None and now - self.script < SCRIPTS:
                self.moved = self.script
            if what == 'key' and self.moved is not None:
                self.lost = True
                self.views.setdefault(view, False)
                return False
            self.views[view], self.moved, self.lost = True, None, False
            return True

    def view(self):
        """For a live view in this process (the dashboard's own): what PersonsInput asks."""
        view = secrets.token_hex(8)
        return lambda what: self.gone(view) if what == 'gone' else self.person(view, what)

    def gone(self, view):
        with self.change:
            if self.views.pop(view, None) is not None and not self.views:
                self.until = 0
                self.change.notify_all()

    def state(self):
        """For the view's line: `waits` a run's action waited in this turn of theirs, `click` their keys go nowhere until they click."""
        with self.change:
            return {'waits': self.theirs() and self.waited, 'click': self.theirs() and self.lost}

    # --- a run
    def joined(self, tab=None):
        client = Client(tab, self.clock())
        with self.change:
            self.clients.add(client)
        return client

    def wait(self, seconds, stopped=lambda: False):
        """For a run in this process (our own engine): True once the person is done, or the run is over; False when they go on longer."""
        with self.change:
            end = self.clock() + seconds
            while self.theirs() and not stopped():
                self.waited = True
                if (left := end - self.clock()) <= 0:
                    return False
                self.change.wait(min(left, self.until - self.clock() + .01, .5))
            return True

    def acted(self):
        """A run acts on a browser it reaches without the switch, as on a desktop: the focus is its own from here."""
        with self.change:
            if not self.theirs():
                self.moved = self.clock()

    def asked(self, acts=False, tab=None):
        """For a run in OpenClaw, whose plugin asks before a browser call starts (openclaw-plugin/browser-turn.ts): WAITS while
        they have it, AGAIN when it is to read `tab` first, else None. acts: it does more than look, in a browser the switch doesn't see."""
        with self.change:
            theirs = self.theirs()
            if not theirs and isinstance(tab, str) and tab in self.tabs and self.stale(None, tab):
                return AGAIN
            if acts and not theirs:
                self.moved = self.clock()
            self.waited = self.waited or theirs
            return WAITS if theirs else None

    def left(self, client):
        with self.change:
            self.clients.discard(client)
            self.change.notify_all()

    def act(self, client, text, gone=lambda: False):
        """A run's message to the browser: None when it goes on (after waiting), else why it does not. gone: whether the run's
        connection closed; what it asked before that is not done after the person's turn either."""
        said = _message(text)
        method = said.get('method')
        if method == TREE:
            with self.change:
                self._reads(client, said, client.tabs.get(said.get('sessionId'), said.get('sessionId') or client.tab))
        if not isinstance(method, str) or not ACTS.match(method):
            return None
        params = said.get('params') if isinstance(said.get('params'), dict) else {}
        kind = params.get('type')
        tab = params.get('targetId') if method.startswith('Target.') else client.tabs.get(said.get('sessionId'), said.get('sessionId') or client.tab)
        if method == 'Runtime.evaluate' and params.get('expression') == NOTHING:
            return None
        with self.change:
            if kind in LETS_GO:  # what was pressed is let go, whoever has the browser
                self._sent(client, said)
                client.down.discard('key' if kind == 'keyUp' else 'mouse')
                self.change.notify_all()
                return None
            end = self.clock() + HOLD
            while self.theirs():
                self.waited = True
                if (left := min(end, self.until) - self.clock()) > 0:
                    self.change.wait(min(left, .5))
                if gone():
                    return WAITS
                if self.theirs() and self.clock() >= end:
                    return WAITS
            looks = LOOKS.match(method)
            if looks and READS.search(text) and len(text) < SCRIPT:
                self._reads(client, said, tab)
            elif looks and (HELPS.search(text[:900]) or READS.search(text)):
                pass
            elif self.stale(client, tab) and not (method == 'Page.handleJavaScriptDialog' and tab in self.told):
                if method == 'Page.handleJavaScriptDialog':  # once: a page with a dialog can't be read
                    self.told.add(tab)
                return AGAIN
            elif looks:
                self.script = self.clock()
            elif not MOVES.match(method) and kind not in ('mouseMoved', 'mouseWheel'):
                self.moved = self.clock()
            if kind in PRESSES:
                client.down.add('key' if 'ey' in kind else 'mouse')
            self._sent(client, said)
            return None

    def _sent(self, client, said):
        if isinstance(said.get('id'), int):
            now = self.clock()
            if len(client.sent) > 200:  # answers that never came: their tab closed
                client.sent = {i: since for i, since in client.sent.items() if now - since < OLD}
            client.sent[said['id']] = now

    def stale(self, client, tab):
        """Whether they had the browser since a run last read this tab. A tab first seen after that is new."""
        seen, read = self._tab(tab, client and client.since) if tab else (0, 0)
        return bool(tab) and self.touched is not None and seen <= self.touched and read <= self.touched

    def _tab(self, tab, since=None):
        if len(self.tabs) > 1000:
            self.tabs = dict(list(self.tabs.items())[500:])
        return self.tabs.setdefault(tab, [self.clock() if since is None else since, 0])

    def _reads(self, client, said, tab):
        if tab and isinstance(said.get('id'), int):
            self._tab(tab, client.since)
            client.reading[said['id']] = tab, self.clock()

    def attached(self, client, piece):
        """The browser says which tab a session is for (Target.attachedToTarget)."""
        if found := ATTACHED.match(piece):
            session, tab, kind = (x.decode() for x in found.groups())
            parent = PARENT.search(piece[-200:])
            with self.change:
                if kind != 'page' and parent:
                    tab = client.tabs.get(parent[1].decode(), tab)
                client.tabs[session] = tab
                self._tab(tab)

    def answered(self, client, ident, good=True):
        with self.change:
            tab, since = client.reading.pop(ident, (None, 0))
            if tab and good:
                self._tab(tab)[1] = since
            if client.sent.pop(ident, None) is not None:
                self.change.notify_all()


def _message(text):
    try:
        said = json.loads(text)
    except ValueError:
        return {}
    return said if isinstance(said, dict) else {}


def refusal(text, why):
    """The browser's own way to say no to that message."""
    said = _message(text)
    return json.dumps({'id': said.get('id'), 'error': {'code': -32000, 'message': why},
                       **({'sessionId': said['sessionId']} if 'sessionId' in said else {})}).encode()


TURNS = Turns()
