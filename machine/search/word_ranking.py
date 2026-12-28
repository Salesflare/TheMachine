"""The keyword ranking of a question over a large history, made once for the searches that ask it at the same time.

Ranking every message with a word that is in a tenth of them takes seconds, and one search in the dashboard needs the same
ranking up to four times: its keyword step, the full one beside it, the title that leads and Browser history. So:

- Which messages are scored is chosen by the rarest words, by how many messages have each (no list of words, so it works in every
  language), at most CHOOSE messages. All the words score them, the common ones too. Up to ALL matches are all ranked.
- With only common words ("what did the") the newest messages that have them all are scored.
- For accounts that hold few of the messages (Browser history) only theirs are scored (within): looking for them down a ranking
  of everything read a message from the disk for each match on the way.
- Where the messages it may find can be listed by an index (one person's, some days', a small account's), only those are ranked (among):
  the same as going down the ranking of everything, without reading a message of anyone else.
- What came out is kept until the word index changes; a search that asks for the same while it is made waits for it.
- One that is typed over meanwhile stops (stopping, machine/web/newest.py)."""
import collections
import contextlib
import itertools
import json
import sqlite3
import threading

from machine.store import event_counts

CHOOSE, ALL = 30_000, 60_000  # messages scored at most when chosen, and when every match is
SMALL = 10_000   # with no more matches than this there is nothing to win: the plain ranking (embeddings.FOUND_RANKED)
KEEP = 5000      # places of a ranking kept
FEW, THEIR_NEWEST = 10_000, 2000  # within: accounts with no more messages than this are ranked whole; the matches taken of others
SHARE = 10       # and accounts with less than one in so many of all messages
LISTED = 100_000  # among: some days with no more messages than this are listed, and accounts when nothing else found enough
ENOUGH = 200     # fewer than this with a rare word: the newest with the common ones come after them
KEPT = 8         # rankings kept
CHECK = 20_000   # steps of SQLite between two looks whether it was typed over: a few milliseconds

COUNT = 'SELECT count(*) FROM (SELECT 1 FROM event_search WHERE event_search MATCH ? LIMIT ?)'
RANKED = 'SELECT rowid FROM event_search WHERE event_search MATCH ? ORDER BY rank LIMIT ?'
SCORES = 'SELECT rowid,rank FROM event_search WHERE event_search MATCH ? AND rowid>=?'
SINCE = 'SELECT min(rowid) FROM (SELECT rowid FROM event_search WHERE event_search MATCH ? ORDER BY rowid DESC LIMIT ?)'
# +rowid: the index is read once for the words, not once per message; only a message that is in the accounts is scored
THEIRS = '+rowid IN (SELECT id FROM events WHERE account_id IN (SELECT value FROM json_each(:accounts)))'
HELD = 'SELECT count(*) FROM (SELECT 1 FROM events WHERE account_id IN (SELECT value FROM json_each(:accounts)) LIMIT :most)'
WITHIN = f'SELECT rowid,rank FROM event_search WHERE event_search MATCH :words AND {THEIRS} AND rowid>=:since'
WITHIN_SINCE = f'SELECT min(rowid) FROM (SELECT rowid FROM event_search WHERE event_search MATCH :words AND {THEIRS} ORDER BY rowid DESC LIMIT :most)'
AMONG = {'ids': '+rowid IN (SELECT value FROM json_each(:ids))', 'accounts': THEIRS,
         'days': '+rowid IN (SELECT id FROM events WHERE account_id IN (SELECT value FROM json_each(:accounts)) AND occurred_at>=:since AND occurred_at<:until)'}
# +rank: only theirs get a score, and are sorted by it
RANKED_AMONG = {name: f'SELECT rowid FROM event_search WHERE event_search MATCH :words AND {them} AND rowid BETWEEN :low AND :high ORDER BY +rank' for name, them in AMONG.items()}
IN_DAYS = 'SELECT count(*) FROM (SELECT 1 FROM events WHERE account_id IN (SELECT value FROM json_each(:accounts)) AND occurred_at>=:since AND occurred_at<:until LIMIT :most)'
# The word index's own totals and list of parts: every write to it changes them
STATE = 'SELECT group_concat(hex(block)) FROM event_search_data WHERE id IN (1,10)'

Ranking = collections.namedtuple('Ranking', 'ids whole')  # whole: every match is in ids
_kept, _making, _change = collections.OrderedDict(), set(), threading.Condition()
_asking = threading.local()


class TypedOver(Exception):
    """The search this ranking was for was typed over."""


@contextlib.contextmanager
def stopping(over):
    """over(): whether the search this thread answers was typed over (None: it can't be). Its rankings stop then (TypedOver)."""
    _asking.over = over
    try:
        yield
    finally:
        _asking.over = None


def look():
    """Stops here (TypedOver) when the search this thread answers was typed over: between the parts of a search."""
    over = getattr(_asking, 'over', None)
    if over is not None and over():
        raise TypedOver


@contextlib.contextmanager
def stoppable(db):
    """One read that stops midway when typed over. Only around SQL whose errors nothing catches: what takes an error for
    "not there" would keep a wrong answer."""
    over = getattr(_asking, 'over', None)
    if over is None:
        yield
        return
    db.set_progress_handler(over, CHECK)
    try:
        yield
    except sqlite3.OperationalError as error:
        if 'interrupted' in str(error) and over():
            raise TypedOver from None
        raise
    finally:
        db.set_progress_handler(None, 0)


def _scores(db, few, full):
    """{id: score} by the words of `full` of the messages `few` finds: its own part, which counts twice, taken off again."""
    once = dict(db.execute(SCORES, (few, 0)).fetchall())
    return {i: score - once[i] for i, score in db.execute(SCORES, (f'({few}) AND ({full})', 0))} if once else {}


def _newest(db, match, most):
    since = db.execute(SINCE, (match, most)).fetchone()[0]
    return dict(db.execute(SCORES, (match, since)).fetchall()) if since is not None else {}


def _best(scores):
    return sorted(scores, key=lambda i: (round(scores[i], 9), i))


def _rank(db, words, join):
    seen = {w: n for w in dict.fromkeys(words) if (one := join([w], '')) and (n := db.execute(COUNT, (one, ALL + 1)).fetchone()[0])}
    rarest, full = sorted(seen, key=seen.get), join([w for w in words if w in seen], ' OR ')  # a word asked twice counts twice
    if sum(seen.values()) <= ALL:
        if sum(seen.values()) <= SMALL:
            return None
        ids = [r[0] for r in db.execute(RANKED, (full, KEEP + 1))]
        return Ranking(ids[:KEEP], len(ids) <= KEEP)
    few = [w for w, n in zip(rarest, itertools.accumulate(seen[w] for w in rarest)) if n <= CHOOSE]
    ids = _best(_scores(db, join(few, ' OR '), full)) if few else []
    if len(ids) < ENOUGH:
        common = [w for w in rarest if w not in few]
        for joiner in (' AND ', ' OR '):
            found = _newest(db, join(common, joiner), CHOOSE)
            have = set(ids)
            ids += [i for i in _best(found) if i not in have]
            if len(ids) >= ENOUGH:
                break
    return Ranking(ids[:KEEP], False)


def ranking(db, words, join):
    """The best matches for any of these words, best first (Ranking), or None with few enough to rank plainly.
    join(words, joiner): the expression the index takes (message_seal.match)."""
    return _once(db, join(words, ' OR '), lambda: _rank(db, words, join))


def within(db, words, join, accounts):
    """The ids in these accounts that match any of the words, best first: all of them. Only of accounts with more than FEW messages
    asked for nothing but common words, the newest THEIR_NEWEST matches."""
    asked = {'words': join(words, ' OR '), 'accounts': json.dumps(sorted(accounts))}

    def rank():
        since = 0
        if db.execute(HELD, {**asked, 'most': FEW + 1}).fetchone()[0] > FEW and all(
                db.execute(COUNT, (one, CHOOSE + 1)).fetchone()[0] > CHOOSE for w in dict.fromkeys(words) if (one := join([w], ''))):
            since = db.execute(WITHIN_SINCE, {**asked, 'most': THEIR_NEWEST}).fetchone()[0] or 0
        return _best(dict(db.execute(WITHIN, {**asked, 'since': since}).fetchall()))
    return _once(db, (asked['words'], asked['accounts']), rank)


def among(db, asked, most=None):
    """The ids that match asked['words'] (embeddings.FITS has the rest of asked), best first, of the messages an index can list: those given, else
    those of the days, else those of accounts with few: at most one in SHARE of all, and `most` (FEW). None when there are too many of them."""
    low, high = 0, 1 << 62
    if asked['ids'] is not None:
        by, ids = 'ids', json.loads(asked['ids'])
        low, high = min(ids, default=0), max(ids, default=0)
    elif asked['since'] is not None and db.execute(IN_DAYS, {**asked, 'most': LISTED + 1}).fetchone()[0] <= LISTED:
        by = 'days'
    else:
        held = event_counts.last_known(db)  # counting them now is seconds on a cold disk, and only the way there depends on it
        if sum(held.get(account, 0) for account in json.loads(asked['accounts'])) > min(most or FEW, sum(held.values()) // SHARE - 1):
            return None
        by = 'accounts'
    return _rows(db, RANKED_AMONG[by], {**asked, 'low': low, 'high': high})


def _rows(db, sql, asked):
    with stoppable(db):
        found = db.execute(sql, asked)
        first = found.fetchmany(1)  # sorted by now: that was the work
    return itertools.chain((r[0] for r in first), (r[0] for r in found))


def _once(db, asked, make):
    """make(), or what it gave before for the same (asked) with the word index as it is now."""
    path = next((r[2] for r in db.execute('PRAGMA database_list') if r[1] == 'main'), '')
    if not path or db.in_transaction and db.total_changes:  # in memory, or its own writes may be in it, which nobody else sees
        with stoppable(db):
            return make()
    state = db.execute(STATE).fetchone()[0]
    key = (path, state, asked)
    with _change:
        _change.wait_for(lambda: key not in _making)
        if key in _kept:
            _kept.move_to_end(key)
            return _kept[key]
        _making.add(key)
    try:
        with stoppable(db):
            made = make()
        with _change:
            _kept[key] = made
            while len(_kept) > KEPT:
                _kept.popitem(last=False)
        return made
    finally:
        with _change:
            _making.discard(key)
            _change.notify_all()
