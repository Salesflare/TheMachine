"""The mark that a Graph build is wanted (App.graph_dirty), and who asked for it and what a try waited for: for the log
line of a slow build only. Names of our own functions and kinds of work, never what anything says."""
import sys
import threading
import time

MOST = 4  # askers named in the line


class Asked(threading.Event):
    def __init__(self):
        super().__init__()
        self.lock = threading.Lock()
        self.who, self.held = {}, {}  # {who: how often}: for the next build, and for the one that runs
        self.began, self.since, self.met = 0.0, None, []  # when this try began, and the first that didn't come through; what those met

    def set(self):
        call = sys._getframe(1)
        while call.f_code.co_name in ('graph_later', '<lambda>') and call.f_back:
            call = call.f_back
        with self.lock:
            self.who[call.f_code.co_name] = self.who.get(call.f_code.co_name, 0) + 1
        super().set()

    def said(self):
        """'asked=... waited=...s for=...' since the last build that came through, or ''. Asked during a build: the next one's."""
        with self.lock:
            self.held, self.who, self.began = self.who, {}, time.monotonic()
        names = [f'{name}:{n}' if n > 1 else name for name, n in sorted(self.held.items(), key=lambda x: -x[1])]
        return ' '.join(filter(None, (names and 'asked=' + ','.join(names[:MOST]),
                                      self.since is not None and f"waited={self.began - self.since:.0f}s for={','.join(self.met) or 'other'}")))

    def failed(self, met):
        """The build said() was read for didn't come through: its askers stay."""
        with self.lock:
            for name, n in self.held.items():
                self.who[name] = self.who.get(name, 0) + n
        self.since = self.began if self.since is None else self.since
        self.met = [*self.met, *(m for m in met if m not in self.met)]
        super().set()

    def built(self):
        self.since, self.met = None, []
