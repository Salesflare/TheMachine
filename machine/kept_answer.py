"""An answer that takes a program or a file to find (is gh signed in, what may this Google sign-in write), kept so nobody
waits for it again: a fresh one as it is; an older one too, while the new one is found beside it for the next ask. Only
for what the AI is told; whatever lets a send or a write through asks for itself, each time."""
import threading
import time

from machine.config import LOG

LAYER = 0
JOINED = 30  # seconds an ask waits for the one under way before it asks itself
MOST = 8  # answers kept: one per set of accounts, a few in tests


class Kept:
    def __init__(self, what, fresh, old, clock=time.monotonic):
        self.what, self.fresh, self.old, self.clock = what, fresh, old, clock  # for the log; seconds
        self.found, self.finding, self.lock = {}, {}, threading.Lock()  # finding: {key: set once that answer is in}

    def get(self, key, find, fresh=False, clock=None):
        """find()'s answer, or the one kept. fresh: only one that is, for what acts on it."""
        clock = clock or self.clock
        with self.lock:
            at, answer = self.found.get(key, (None, None))
            age = None if at is None else clock() - at
            if age is not None and age < (self.fresh if fresh else self.old):
                if age >= self.fresh and key not in self.finding:
                    self.finding[key] = threading.Event()
                    threading.Thread(target=self._again, args=(key, find), name='kept-answer', daemon=True).start()
                return answer
            under_way = None if fresh else self.finding.get(key)
            mine = not fresh and not under_way
            if mine:
                self.finding[key] = threading.Event()
        if under_way:  # someone asks this already (a to-do opened just before its press): one program answers both
            under_way.wait(JOINED)
            with self.lock:
                at, answer = self.found.get(key, (None, None))
            if at is not None and clock() - at < self.old:
                return answer
        try:
            return self._find(key, find, clock)
        finally:
            if mine:
                self._over(key)

    def now(self, key, find, default=None):
        """The answer kept, or default when there is none: never waits, also not for the first one. One that is missing or
        past fresh is found beside it, for the next ask."""
        with self.lock:
            at, answer = self.found.get(key, (None, None))
            age = None if at is None else self.clock() - at
            if (age is None or age >= self.fresh) and key not in self.finding:
                self.finding[key] = threading.Event()
                threading.Thread(target=self._again, args=(key, find), name='kept-answer', daemon=True).start()
        return default if age is None or age >= self.old else answer

    def _over(self, key):
        with self.lock:
            self.finding.pop(key).set()

    def _find(self, key, find, clock=None):
        began, answer = (clock or self.clock)(), find()
        with self.lock:
            self.found[key] = began, answer
            while len(self.found) > MOST:
                self.found.pop(next(iter(self.found)))
        return answer

    def _again(self, key, find):
        try:
            self._find(key, find)
        except Exception as error:  # noqa: BLE001 - the one from before stays; past `old` the next ask finds it itself
            LOG.warning('kept answer not renewed what=%s error=%s', self.what, type(error).__name__)
        finally:
            self._over(key)

    def clear(self):
        with self.lock:
            self.found.clear()
