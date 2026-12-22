"""Which order of search results is better on real use: today's (embeddings.fuse) or `closeness_ranking` (embeddings.joined)?
With `"closeness_ranking": "compare"` in the `embeddings` block, today's order stays the one in use. For a question asked in
search, both are worked out from the same found messages, and once the answer is there, it counts where the messages it
cites stood in each.

What is kept (search_order_counts) is a number per day and kind of place, nothing else: never a question, a word, a title, a
message's id, an account, a person or a time of day, and no row per question. It stays on this Machine and goes after
KEEP_DAYS. It stops by itself at ENOUGH cited messages or after MOST_DAYS. `python3 assistant.py search-orders` shows it.

It favors today's order: an answer can only cite what that order let it read. 'unread' counts the questions for which the new
order's first three had a message the answer never got to read, so how much that can hide is known. Only for a question about no
one person or time ('open'): the others leave messages out for another reason than their place."""
import collections
import contextlib
import datetime as dt
import sqlite3
import threading

SCHEMA = 'CREATE TABLE IF NOT EXISTS search_order_counts(day TEXT NOT NULL,what TEXT NOT NULL,count INTEGER NOT NULL,PRIMARY KEY(day,what))'
KEEP_DAYS, MOST_DAYS, ENOUGH = 60, 28, 200
PLACES = ((1, 'first'), (3, 'top3'), (10, 'top10'), (10 ** 9, 'lower'))
STEPS = ((10, 'ms_10'), (30, 'ms_30'), (100, 'ms_100'), (300, 'ms_300'), (10 ** 9, 'ms_more'))
RUN = threading.local()


@contextlib.contextmanager
def question(settings):
    """A list that gets (today's order, the new one, milliseconds it took) of each search this thread makes for one
    question, in memory only. Empty unless the setting asks for the comparison."""
    before, runs = getattr(RUN, 'runs', None), []
    RUN.runs = runs if (settings or {}).get('closeness_ranking') == 'compare' else None
    try:
        yield runs
    finally:
        RUN.runs = before


def wanted():
    return getattr(RUN, 'runs', None) is not None


def add(today, new, seconds):
    RUN.runs.append((list(today), list(new), seconds * 1000))


def then(change):
    """What the caller does to the order it got, done to both orders of its latest search."""
    if wanted() and RUN.runs:
        today, new, ms = RUN.runs[-1]
        RUN.runs[-1] = change(today), change(new), ms


def bucket(place, of):
    return 'none' if place is None else next(name for most, name in of if place <= most)


def counts(runs, cited, unread=None):
    """{what: how many} for one question. runs: `question`'s list; cited: the messages its answer cites; unread: whether the new
    order's first three had one the answer could have read but was not given (None: not known, for a narrowed question)."""
    out = collections.Counter({'questions': 1, bucket(sum(ms for _, _, ms in runs), STEPS): 1})
    place = lambda order, i: order.index(i) + 1 if i in order else None  # noqa: E731
    best = lambda which, i: min((p for run in runs if (p := place(run[which], i))), default=None)  # noqa: E731
    if unread is not None:
        out['open'] += 1
        out['unread'] += bool(unread)
    found = [(old, new) for i in cited for old, new in [(best(0, i), best(1, i))] if old or new]  # the others came in another way
    out['uncited'] += not found
    for old, new in found:
        out[f'cited:{bucket(old, PLACES)}:{bucket(new, PLACES)}'] += 1
        out['level' if old == new else 'new_higher' if new and (not old or new < old) else 'today_higher'] += 1
    return +out


def note(connect, runs, cited, day, unread=None):
    """Count one question (counts)."""
    found = counts(runs, cited, unread)
    with connect() as db:
        db.execute(SCHEMA)
        if not over(db, day):
            db.executemany('INSERT INTO search_order_counts(day,what,count) VALUES(?,?,?) ON CONFLICT(day,what) DO UPDATE SET count=count+excluded.count',
                           [(day.isoformat(), what, n) for what, n in found.items()])
        db.execute('DELETE FROM search_order_counts WHERE day<?', ((day - dt.timedelta(days=KEEP_DAYS)).isoformat(),))


def over(db, day):
    """Whether there is enough: ENOUGH cited messages, or MOST_DAYS since the first question."""
    first, cited = db.execute("SELECT min(day),sum(CASE WHEN what LIKE 'cited:%' THEN count END) FROM search_order_counts").fetchone()
    return bool(first) and ((cited or 0) >= ENOUGH or (day - dt.date.fromisoformat(first)).days >= MOST_DAYS)


def report(db):
    """What was counted, in a few lines."""
    try:
        total = collections.Counter({r[0]: r[1] for r in db.execute('SELECT what,sum(count) FROM search_order_counts GROUP BY what')})
    except sqlite3.OperationalError:  # no question was compared yet
        total = collections.Counter()
    if not total['questions']:
        return 'Nothing counted yet. It needs "closeness_ranking": "compare" in the embeddings block.'
    cited = {tuple(k.split(':')[1:]): n for k, n in total.items() if k.startswith('cited:')}
    all_cited = sum(cited.values())
    share = lambda which, names: f'{sum(n for k, n in cited.items() if k[which] in names)} of {all_cited}'  # noqa: E731
    return '\n'.join([
        f"Questions: {total['questions']}, of which {total['uncited']} with no cited message that either order had",
        f"Cited message first: today's order {share(0, ('first',))}, the new one {share(1, ('first',))}",
        f"Cited message in the first 3: today's order {share(0, ('first', 'top3'))}, the new one {share(1, ('first', 'top3'))}",
        f"Higher in today's order: {total['today_higher']}, in the new one: {total['new_higher']}, in the same place: {total['level']}",
        f"The new order's first 3 had a message the answer never got to read: {total['unread']} of {total['open']} questions not narrowed to a person or time",
        'Extra time per question: ' + ', '.join(f"{label} {total[k]}" for k, label in (
            ('ms_10', 'up to 10 ms:'), ('ms_30', 'up to 30:'), ('ms_100', 'up to 100:'), ('ms_300', 'up to 300:'), ('ms_more', 'more:'))),
        "This favors today's order: an answer can only cite what that order let it read."])
