"""A small background turn's reply that can't be read (cut off, not the JSON asked for) is no answer: never a verdict.

`read` reads the JSON in a reply and raises Unreadable when there is none. `ask` runs the turn, and once more when its
reply can't be read. `waiting` counts what stayed unreadable, so a job rests before it asks again and a broken model
never costs more than a few turns: each item is asked in TRIES passes a day at most, a job has PASSES_A_DAY such passes,
REST_SECONDS apart. A turn that ran out of time counts the same (`tried`: it was paid for); with no model there the items only
wait AWAY_SECONDS, so the others go first (`failed`). Kept in memory: a restart starts the count over. Nothing here in the normal case: a reply that reads
costs one turn, as before."""
import json
import threading
import time

LAYER = 0  # a small turn's reply, read and asked once more (a leaf)
TRIES = 3
PASSES_A_DAY = 6
REST_SECONDS = 1800
AWAY_SECONDS = 7200  # items whose turn found no model go behind the others this long: it can be away, or refuse just these
NOT_THEIRS = ('busy', 'plan_limit', 'signed_out')  # help_chat.Unavailable's reasons that say nothing of the items: what holds all work holds them
DAY = 24 * 3600
AGAIN = '\n\nYour last reply to this could not be read (cut off, or not valid JSON). Answer again: only the complete JSON asked for above.'


class Unreadable(ValueError):
    """A reply that is not the answer asked for."""


def read(reply, kind=dict):
    """The JSON object (kind dict) or array (list) in a reply, in a code fence or with words around it: the first one,
    when the reply says it twice. A line break as it is inside a text counts too: models write long texts so. Raises Unreadable when it has none or it is cut off."""
    text = str(reply or '')
    start = text.find('{' if kind is dict else '[')
    try:
        return json.JSONDecoder(strict=False).raw_decode(text, start)[0] if start >= 0 else _none()
    except (ValueError, RecursionError):
        raise Unreadable('unreadable reply') from None


def _none():
    raise Unreadable('no reply')


def rows(reply, key):
    """The array of objects in a reply, each with `key`; an empty one is an answer too, one without any such object isn't."""
    found = read(reply, list)
    out = [x for x in found if isinstance(x, dict) and x.get(key)]
    if found and not out:
        raise Unreadable('not the rows asked for')
    return out


def ask(turn, prompt, parse):
    """parse(turn(prompt)); when parse raises Unreadable the turn runs once more, told so. A second one is raised."""
    try:
        return parse(turn(prompt))
    except Unreadable:
        return parse(turn(prompt + AGAIN))


def tried(error):
    """Whether the turn that ended in this error counts as a try: all but no model there (help_chat.Unavailable, known by its
    name in this leaf), except one that ran out of time."""
    return type(error).__name__ != 'Unavailable' or getattr(error, 'reason', None) == 'late'


class Waiting:
    """One job's unreadable passes of the last day, and the items on them."""

    def __init__(self):
        self.lock, self.passes, self.items = threading.Lock(), [], {}
        self.away, self.away_at = {}, 0  # items whose turn found no model, and the last such turn

    def missed(self, refs):
        """A pass over these items stayed unreadable."""
        at = time.time()
        with self.lock:
            self.passes = [t for t in self.passes if at - t < DAY] + [at]
            self.items = {r: kept for r, ts in self.items.items() if (kept := [t for t in ts if at - t < DAY])}
            for ref in refs:
                self.items.setdefault(ref, []).append(at)

    def failed(self, refs, error):
        """A pass over these items ended in this error."""
        if tried(error):
            return self.missed(refs)
        if error.reason in NOT_THEIRS:
            return None
        at = time.time()
        with self.lock:
            self.away_at = at
            self.away = {**{r: t for r, t in self.away.items() if at - t < AWAY_SECONDS}, **dict.fromkeys(refs, at)}

    def tries(self, ref):
        return sum(time.time() - t < DAY for t in self.items.get(ref, ()))

    def today(self):
        return sum(time.time() - t < DAY for t in self.passes)

    def spent(self, ref):
        """Asked often enough today, or its turn found no model a while ago: left alone."""
        return self.tries(ref) >= TRIES or time.time() - self.away.get(ref, 0) < AWAY_SECONDS

    def resting(self):
        """The last pass failed a moment ago, or enough did today: no turn now."""
        return self.out() or time.time() - self.away_at < REST_SECONDS or bool(self.passes) and time.time() - self.passes[-1] < REST_SECONDS

    def out(self):
        """Enough unreadable passes today: no turn until tomorrow."""
        return self.today() >= PASSES_A_DAY


def waiting(app, job):
    """The app's Waiting of one job."""
    return app.__dict__.setdefault('_unreadable', {}).setdefault(job, Waiting())
