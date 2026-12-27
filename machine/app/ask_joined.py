"""One question asked twice at once is one question (machine/app/search_ask.py): the search box asks as soon as typing rests, and the results
page, Enter or a second screen asks the same a moment later. Each used to make its own model turns. Here the later one waits
for the answer under way. A question typed over since (`turn`: the page's own count of what was typed) stops before its answer's turn."""
import collections
import concurrent.futures
import json
import re
import threading

TURN = re.compile(r'([a-z0-9]{6,20})\.(\d{1,9})')
PAGES = 200  # pages remembered
MARKS = ' ?？¿؟!.…'


class Over(Exception):
    """Typed over since: nobody waits for this answer."""


class Joined:
    def __init__(self):
        self.lock, self.doing, self.latest = threading.Lock(), {}, collections.OrderedDict()

    @staticmethod
    def key(question, *rest):
        return ' '.join(str(question or '').split()).strip(MARKS).casefold(), json.dumps(rest, sort_keys=True, default=str)

    def run(self, key, turn, work, ready=None):
        """(work(over)'s answer, whether it was joined): what another request for this key has under way, else made here. over() raises
        Over once every page that waits for it has asked something newer. ready(answer, how many get it): before anyone has it."""
        m = TURN.fullmatch(str(turn or ''))
        waits = (m[1], int(m[2])) if m else None  # None: one that is never typed over
        with self.lock:
            if m:
                self.latest[m[1]] = max(int(m[2]), self.latest.pop(m[1], 0))
                while len(self.latest) > PAGES:
                    self.latest.popitem(last=False)
            joined = self.doing.get(key)
            if joined:
                joined[1].append(waits)
            else:
                mine = self.doing[key] = concurrent.futures.Future(), [waits]
        if joined:
            return joined[0].result(), True

        def over():
            with self.lock:
                if all(w and self.latest.get(w[0], 0) > w[1] for w in mine[1]):
                    self.doing.pop(key, None)  # asked again from here on, it is made anew
                    raise Over
        try:
            answer = work(over)
        except BaseException as error:
            self.done(key, mine)
            mine[0].set_exception(error)
            mine[0].exception()  # nobody may be waiting
            raise
        self.done(key, mine)
        if ready:
            ready(answer, len(mine[1]))
        mine[0].set_result(answer)
        return answer, False

    def done(self, key, mine):
        with self.lock:
            if self.doing.get(key) is mine:
                del self.doing[key]


class Once:
    """A call whose answer is made once, whoever asks and however often."""

    def __init__(self, make):
        self.lock, self.make, self.answer = threading.Lock(), make, None

    def __call__(self):
        with self.lock:
            if self.make:
                make, self.make = self.make, None
                self.answer = {'same': True}  # when it fails, the answer shown stays
                self.answer = make()
            return self.answer
