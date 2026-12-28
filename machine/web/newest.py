"""Search as you type, on the server: of one page's searches only one runs at a time and only the newest waits. A search for
words typed over since is never started: ten letters used to start ten searches side by side, each slowing the others. One that
is running stops at its keyword ranking (over, machine/search/word_ranking.py).
A page names itself and counts its searches (`turn=<page>.<n>`), the search window, the Graph page and the Inbox each their own;
one without a turn runs as it always did."""
import collections
import contextlib
import re
import threading

from machine.search import word_ranking

TURN = re.compile(r'([a-z0-9]{6,20})\.(\d{1,9})')
PAGES = 200  # pages remembered


class Newest:
    def __init__(self):
        self.change, self.latest, self.running = threading.Condition(), collections.OrderedDict(), set()

    def over(self, given):
        """A check whether the page has asked a newer search since, of any kind (nobody reads this one's answer), or None without a turn."""
        m = TURN.fullmatch(str(given or ''))
        return (lambda: any(n > int(m[2]) for (page, _), n in list(self.latest.items()) if page == m[1])) if m else None

    @contextlib.contextmanager
    def only(self, given, kind=''):
        """Runs the block as this page's one search of its kind, stopped where it looks (word_ranking.look, stoppable).
        Raises TypedOver when it never started or was stopped."""
        with self.turn(given, kind) as go:
            if not go:
                raise word_ranking.TypedOver
            with word_ranking.stopping(self.over(given)):
                yield

    @contextlib.contextmanager
    def turn(self, given, kind=''):
        """Yields whether to run this search: False when the page has asked a newer one of this kind. Waits while the
        page's search before it still runs."""
        m = TURN.fullmatch(str(given or ''))
        if not m:
            yield True
            return
        page, n = (m[1], kind), int(m[2])
        with self.change:
            self.latest[page] = max(n, self.latest.pop(page, 0))
            while len(self.latest) > PAGES:
                self.latest.popitem(last=False)
            self.change.notify_all()
            self.change.wait_for(lambda: page not in self.running or self.latest.get(page) != n)
            go = self.latest.get(page) == n
            if go:
                self.running.add(page)
        try:
            yield go
        finally:
            if go:
                with self.change:
                    self.running.discard(page)
                    self.change.notify_all()
