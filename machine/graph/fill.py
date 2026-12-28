"""The lists (machine/graph/lists.py) brought up to date: a little at a time on a Machine that has none yet, and what
changed since before each build.

Not read yet: graph_touched has every message that came, changed or went (triggers), and graph_left the ranges of history
ids still to read (as machine/store/mail_met.py has them). Recent messages go first: they say which addresses are the
owner's, and that decides how all others count. Each piece is a short transaction of its own, so a stop at any moment
loses nothing, and a message read twice only replaces its own rows. When what the rows depend on besides the messages
changes (made_with), everything is to be read again, over the rows that are there: they say which addresses are the
owner's. Someone deleted for good empties them (core.delete_person); lists that turned out wrong are emptied a piece at a
time too (empty_first). The lists are used once nothing is left (ready); until then every build reads the messages."""
import collections
import contextlib
import hashlib
import json
import logging
import sqlite3
import time

from machine import write_turns
from machine.graph import core as graph, lists, part, setup
from machine.graph.identities import Rules

LOG = logging.getLogger('personal-assistant')
PIECE = 500  # messages in one transaction: about a tenth of a second
END = 2 ** 62  # past every message id
EMPTY_FIRST = -1  # graph_left.first, before every message id: the lists are to be emptied before anything is read
OUT = 5000  # rows of the lists taken out in one transaction: less than a tenth of a second
STEP_SECONDS = 5
BREATH = 0.12  # between two pieces: a waiting writer looks again every 0.1 second at most (SQLite), so it gets its turn
CHECK_SECONDS = 60  # of check_part, a day
PEOPLE = 50  # added up again at a time


@contextlib.contextmanager
def _piece(db):
    db.execute('BEGIN IMMEDIATE')
    try:
        yield db
        db.execute('COMMIT')
    finally:
        if db.in_transaction:
            db.execute('ROLLBACK')


def on(db):
    """connect, for some and catch_up, on a connection that keeps its own transactions (a build's)."""
    return lambda: _piece(db)


TABLES = (
    'CREATE TABLE IF NOT EXISTS graph_touched(event_id INTEGER PRIMARY KEY)',  # messages to read again
    'CREATE TABLE IF NOT EXISTS graph_kept(mark INTEGER PRIMARY KEY,event_id INTEGER)',  # whom and what the owner's word was on when last read, as marks
    'CREATE TABLE IF NOT EXISTS graph_left(first INTEGER PRIMARY KEY,last INTEGER NOT NULL)',  # ranges of history not read yet
)
TRIGGERS = (
    'CREATE TRIGGER IF NOT EXISTS graph_touched_insert AFTER INSERT ON events BEGIN INSERT OR IGNORE INTO graph_touched VALUES(new.id); END',
    # of what lists.Lists.read reads of a message
    'CREATE TRIGGER IF NOT EXISTS graph_touched_update AFTER UPDATE OF id,account_id,kind,occurred_at,title,metadata,deleted,history ON events BEGIN '
    'INSERT OR IGNORE INTO graph_touched VALUES(old.id); INSERT OR IGNORE INTO graph_touched VALUES(new.id); END',
    'CREATE TRIGGER IF NOT EXISTS graph_touched_delete AFTER DELETE ON events BEGIN INSERT OR IGNORE INTO graph_touched VALUES(old.id); END',
    "CREATE TRIGGER IF NOT EXISTS graph_touched_words AFTER UPDATE OF body ON events WHEN new.kind='android.notification' BEGIN "
    'INSERT OR IGNORE INTO graph_touched VALUES(new.id); END',
)


def ensure(db):
    lists.ensure(db)
    for sql in (*TABLES, *TRIGGERS):
        db.execute(sql)


def empty(db):
    """Nothing of any message left: they are made again from the messages."""
    lists.empty(db)
    if graph._table(db, 'graph_left'):  # made together (ensure)
        db.execute('DELETE FROM graph_touched')
        db.execute('DELETE FROM graph_kept')
        db.execute('DELETE FROM graph_left')


def empty_first(db):
    """Lists that say something wrong: nobody reads them from here on, and the next steps empty them, then fill them again. In a
    moment: a large store's lists are millions of rows, seconds in one transaction."""
    lists.forget_state(db)
    db.execute('INSERT OR REPLACE INTO graph_left(first,last) VALUES(?,0)', (EMPTY_FIRST,))


def _emptying(db):
    return db.execute('SELECT 1 FROM graph_left WHERE first=?', (EMPTY_FIRST,)).fetchone() is not None


def owner_of(db, config, found):
    """The owner as a build knows them (machine/graph/setup.py prepare), without writing. found: own_addresses.evidence."""
    owner = graph.Owner(config, db)
    setup.learn_sent(owner, found['sent_by'])
    for identifier in graph.self_records(db, owner):
        owner.phones.update(graph.self_record_numbers(db.execute('SELECT fields FROM person_edits WHERE identifier=?', (identifier,))))
    return owner


def made_with(db, it):
    """What besides the messages decides the lists' rows, as one digest: how they are read (lists.VERSION), who the owner
    is and their accounts, their time zone (a day's bounds), who never counts (rooms, warm-up traffic, someone deleted for
    good or folded into About you) and the apps whose chats come from the phone. Whom the owner's word is on changes more
    often: that is followed (_kept)."""
    owner, rules, plain = it.owner, it.rules, lambda values: sorted(map(str, values))
    said = [lists.VERSION, str(it.tz), _gone(db), plain(graph.self_records(db, owner)),
            sorted((k, plain(v) if isinstance(v, (set, frozenset)) else str(v)) for k, v in vars(owner).items()
                                  if isinstance(v, (set, frozenset, str, tuple))),
            *map(plain, (rules.warmup, rules.rooms, rules.people_kept, it.apps, it.evidence.mine)),
            sorted((str(i), str(a.get('email')), str(a.get('service'))) for i, a in it.evidence.accounts.items())]
    return hashlib.blake2b(json.dumps(said).encode(), digest_size=16).hexdigest()


def _gone(db):
    """Who was deleted for good, as one digest."""
    rows = db.execute('SELECT * FROM forgotten_people').fetchall() if graph._table(db, 'forgotten_people') else []
    return hashlib.blake2b(repr(sorted(repr(tuple(r)) for r in rows)).encode(), digest_size=16).hexdigest()


def _lists(db, config, now):
    """(the lists as a build would read them now, their digest)."""
    owner = owner_of(db, config, lists.own_evidence(db, config, lists.Who(db)))
    it = lists.Lists(db, owner, Rules(db, owner), config, graph.parse_time(now))
    return it, made_with(db, it)


def _everything(db):
    """All messages to be read (again)."""
    db.execute('INSERT OR IGNORE INTO graph_touched SELECT id FROM events WHERE history=0')
    db.execute('DELETE FROM graph_left')
    db.execute('INSERT INTO graph_left(first,last) VALUES(1,?)', (END,))


def _kept(db, it):
    """Whom and what the owner's word or work is on (identities.Rules.kept): a mailing of theirs counts its sender, so of
    who came or went since, the mail they sent is read again."""
    now = {it.who.mark(str(k)): k if isinstance(k, int) else None for k in it.rules.kept if isinstance(k, int) or not it.rules.gone(k)}
    had = dict(db.execute('SELECT mark,event_id FROM graph_kept').fetchall())
    changed = now.keys() ^ had.keys()
    if not changed:
        return
    marks, events = [], []
    for mark in changed:
        event_id = now.get(mark, had.get(mark))
        (marks if event_id is None else events).append(mark if event_id is None else event_id)
    for chunk in lists.chunks(marks):
        db.execute('INSERT OR IGNORE INTO graph_touched SELECT o.event_id FROM graph_who w CROSS JOIN graph_on o ON o.n=w.n '
                   'WHERE w.mark IN (SELECT value FROM json_each(?)) AND o.bits&32768', (json.dumps(chunk),))
    db.executemany('INSERT OR IGNORE INTO graph_touched SELECT event_id FROM graph_message WHERE event_id=?', [(e,) for e in events])
    db.executemany('DELETE FROM graph_kept WHERE mark=?', [(mark,) for mark in had.keys() - now.keys()])
    db.executemany('INSERT INTO graph_kept(mark,event_id) VALUES(?,?)', [(mark, now[mark]) for mark in now.keys() - had.keys()])


def _next(db):
    """The next piece: the messages that changed, then a range of history. Taken off what is left, in the caller's transaction."""
    ids = [r[0] for r in db.execute('SELECT event_id FROM graph_touched ORDER BY event_id LIMIT ?', (PIECE,))]
    if ids:
        db.execute('DELETE FROM graph_touched WHERE event_id<=?', (ids[-1],))
        return ids
    row = db.execute('SELECT first,last FROM graph_left ORDER BY first LIMIT 1').fetchone()
    if row is None:
        return []
    ids = [r[0] for r in db.execute('SELECT id FROM events WHERE history=1 AND id BETWEEN ? AND ? ORDER BY id LIMIT ?', (row[0], row[1], PIECE))]
    db.execute('DELETE FROM graph_left WHERE first=?', (row[0],))
    if len(ids) == PIECE:
        db.execute('INSERT INTO graph_left(first,last) VALUES(?,?)', (ids[-1] + 1, row[1]))
    return ids


def _own_key(db):
    """Whether the lists were made under the message key this store has: a backup restored elsewhere has another one, and
    neither their text nor their marks say anything there."""
    had = lists.state(db).get('key')
    return had is None or had == lists.Who(db).mark('key')


def step(db, config, now, known=None):
    """One piece, in the caller's transaction. True when there may be more. known: _lists, read in it just now."""
    ensure(db)
    gone = _gone(db)
    if not _own_key(db) or lists.state(db).get('gone', gone) != gone:
        empty_first(db)
    if _emptying(db):
        if lists.empty_some(db, OUT):
            empty(db)  # and what was noted meanwhile: all is read again
        return True
    it, wanted = known or _lists(db, config, now)
    state = lists.state(db)
    if state.get('with') != wanted:
        _everything(db)
        state = {**state, 'with': wanted, 'since': it.since, 'key': it.who.mark('key'), 'gone': gone}
        state.pop('published', None)
        lists.set_state(db, state)
    elif state['since'] != it.since:  # history reaches further back than when it was read, or less far
        low, high = sorted((state['since'], it.since))
        db.execute('INSERT OR IGNORE INTO graph_touched SELECT id FROM events WHERE history=1 AND occurred_at>=? AND occurred_at<?', (low, high))
        state['since'] = it.since
        lists.set_state(db, state)
    _kept(db, it)
    ids = _next(db)
    if ids:
        it.apply(ids)
    return bool(ids)


def some(connect, config, now, seconds=STEP_SECONDS):
    """Pieces for so many seconds at most, each on a connection from connect() and in a transaction of its own, with a
    breath for other writers in between. True when nothing is left."""
    end = time.monotonic() + seconds
    while time.monotonic() < end:
        if not write_turns.turns(connect, lambda db: step(db, config, now)):
            return True
        time.sleep(BREATH)
    return False


def ready(db, config, now):
    """Whether a build may read the lists: every message was read, as they would be read now. Then _lists' answer."""
    if not graph._table(db, 'graph_lists') or not _own_key(db) or db.execute('SELECT 1 FROM graph_left LIMIT 1').fetchone():
        return False
    known = _lists(db, config, now)
    return lists.state(db).get('with') == known[1] and known


def readable(db):
    """Whether what the lists say of one message can be read now, a build or not: it holds for every message in graph_message
    that isn't in graph_touched."""
    return graph._table(db, 'graph_lists') and graph._table(db, 'graph_touched') and _own_key(db) and not _emptying(db)


def due(db, now):
    """Time went by: the meetings that began and the messages too old now are to be read again, and those whose sender the
    Graph may know by now. In the caller's transaction, before the pieces of a build."""
    since = lists.state(db)['since']
    current = graph.parse_time(now)
    old = lists.micros(current - graph.dt.timedelta(days=graph.HORIZON_DAYS))
    history = lists.micros(graph.parse_time(since)) if not since.startswith('9999') else END
    db.execute('INSERT OR IGNORE INTO graph_touched SELECT event_id FROM graph_message WHERE bits&16 AND at<=?', (lists.micros(current),))
    db.execute('INSERT OR IGNORE INTO graph_touched SELECT event_id FROM graph_message WHERE at<? OR at<? AND NOT bits&8', (old, max(old, history)))
    db.execute('INSERT OR IGNORE INTO graph_touched SELECT event_id FROM graph_message WHERE bits&2097152')


def catch_up(connect, config, now, pieces=200):
    """Before a build: the lists as the messages are now. False when they can't be used (never filled, or not up to date
    after so many pieces): the build reads the messages."""
    def first(db):
        if not (known := ready(db, config, now)):
            if not wanted(db):  # made with other settings, or under another key: filled again from here on
                _everything(db)
            return False
        due(db, now)
        step(db, config, now, known)
        return True
    try:
        if not write_turns.turns(connect, first):
            return False
        for _ in range(pieces):
            if not write_turns.turns(connect, lambda db: step(db, config, now)):
                return True  # nothing left to read, and with these settings (step)
    except sqlite3.IntegrityError:  # rows that contradict each other: made again from the messages
        LOG.error('graph lists made again reason=integrity')
        with connect() as db:
            empty_first(db)
    return False


def wanted(db):
    """Whether there is anything left to fill, in a moment: what the server asks before it starts a process for it."""
    return not graph._table(db, 'graph_lists') or not lists.state(db) or db.execute('SELECT 1 FROM graph_left LIMIT 1').fetchone() is not None


CHANGED = ('changed', 'changed-checked')


def mode(config, path):
    """config.json's graph_lists as it is now, no restart needed: 'on' without one: from the lists, over everyone;
    'changed': only the people a change concerns (machine/graph/part.py), 'changed-checked': also held against everyone every hour; 'compare': builds read the messages, and
    the lists are only held against them (compare); 'off' and anything else: builds read the messages and nothing is
    filled. What changes meanwhile is noted either way, so on again goes on from there."""
    try:
        with open(path, encoding='utf-8') as handle:
            config = json.load(handle)
    except (OSError, ValueError, TypeError):
        pass
    value = (config or {}).get('graph_lists', 'on')
    return value if value in ('on', *CHANGED, 'compare') else 'on' if value is True else 'off'


def check_due(db, day):
    """(whether the lists were not checked yet today, how many messages they have: None while they are being filled)."""
    if wanted(db):
        return False, None
    return lists.state(db).get('checked') != day, db.execute('SELECT count(*) FROM graph_message').fetchone()[0]


def check(db, both, build, day):
    """Once a day: the lists held against the messages (both: machine/graph/held.py). {table: rows} of what differed ({} when nothing
    did); then the lists are made again from the start, and builds read the messages until they are: this one at once, or when
    an edit comes in meanwhile the next. None when they could not be held against each other. build(lists): a build."""
    differs = both()
    if differs is not None:
        _checked(db, differs, day)
    if differs:
        with contextlib.suppress(graph.Outdated):
            build(False)
    return differs


def noted_check(db, done, at):
    """A check was done, or could not be (at: when, as ISO). How many could not be since the last one, once: when that is a day
    ago or more; else None."""
    with _piece(db):
        state = lists.state(db)
        if not state:
            return None  # just emptied, or never filled: nothing to check
        had = {'at': at, 'missed': 0} if done or not state.get('held') else dict(state['held'])
        had['missed'] += not done
        long = graph.parse_time(at) - graph.parse_time(had['at']) >= graph.dt.timedelta(days=1)
        warn, had['said'] = long and not had.get('said'), long
        lists.set_state(db, {**state, 'held': had})
    return had['missed'] if warn else None


def check_changed(db, both, build):
    """What builds of only the people a change concerns left, against one over everyone (both: machine/graph/held.py, some): {table:
    rows} that differ; the next build is over everyone then, and made at once. None when they could not be held against each other."""
    differs = both()
    try:
        if differs:
            build(True)  # a chat may have waited for whom the Graph came to know by name only just now
            differs = both()
        if differs:
            with _piece(db):
                lists.set_state(db, {k: v for k, v in lists.state(db).items() if k != part.KEPT})
            build(True)
    except graph.Outdated:  # an edit came in: the next build does it
        pass
    return differs


def _checked(db, differs, day, **more):
    with _piece(db):
        if differs:
            empty_first(db)
        else:
            lists.set_state(db, {**lists.state(db), 'checked': day, **more})


def check_part(db, config, now, day, seconds=CHECK_SECONDS):
    """For a Machine a whole build from the messages is too much for: some seconds of reading messages again and of adding
    people up again, each going on where the last day stopped. What the passes make of them (who is one person, the scores) is
    not compared: only check and compare do that. It ends early once it has read everything there is. What check gives; None when
    the lists are not up to date."""
    if not catch_up(on(db), config, now):
        return None
    end, at, differs = time.monotonic() + seconds, dict(lists.state(db).get('part') or {}), collections.Counter()
    start, ends, left = dict(at), collections.Counter(), {'message': _messages_again, 'person': _people_again}
    while left and time.monotonic() < end and not differs:
        for key, again in list(left.items()):
            differs += again(db, config, now, at)
            ends[key] += not at[key]  # at the end: on from the first
            if ends[key] > 1 or ends[key] and at[key] >= start.get(key, 0):  # back where it began
                del left[key]
        time.sleep(BREATH)
    _checked(db, differs, day, part=at)
    return dict(differs)


def _differ(had, have):
    return collections.Counter({table: len(had[table] ^ have[table]) for table in had if had[table] != have[table]})


OF_THESE = {'graph_message': 'SELECT * FROM graph_message WHERE event_id IN (SELECT value FROM json_each(?))',
            'graph_on': 'SELECT * FROM graph_on WHERE event_id IN (SELECT value FROM json_each(?))',
            'graph_says': 'SELECT * FROM graph_says WHERE event_id IN (SELECT value FROM json_each(?))'}


def _messages_again(db, config, now, at):
    """The next messages put into the lists again, and taken back: rows that are not what they were."""
    ids = {r[0] for sql in ('SELECT id FROM events WHERE id>? ORDER BY id LIMIT ?', 'SELECT event_id FROM graph_message WHERE event_id>? ORDER BY event_id LIMIT ?',
                            'SELECT DISTINCT event_id FROM graph_on WHERE event_id>? ORDER BY event_id LIMIT ?') for r in db.execute(sql, (at.get('message', 0), PIECE))}
    ids = sorted(ids)[:PIECE]
    at['message'] = ids[-1] if ids else 0
    db.execute('BEGIN IMMEDIATE')
    try:
        ids = json.dumps([i for i in ids if not db.execute('SELECT 1 FROM graph_touched WHERE event_id=?', (i,)).fetchone()])  # came or changed just now: not read yet
        rows = lambda: {table: {tuple(r) for r in db.execute(sql, (ids,))} for table, sql in OF_THESE.items()}
        had = rows()
        _lists(db, config, now)[0].apply(json.loads(ids))
        return _differ(had, rows())
    except sqlite3.IntegrityError:  # they contradict each other
        return collections.Counter(graph_on=1)
    finally:
        db.execute('ROLLBACK')


def _people_again(db, config, now, at):
    """The next people added up again from the messages they are on: totals that are not what they were."""
    db.execute('BEGIN')
    try:
        it, differs = _lists(db, config, now)[0], collections.Counter()
        people = [r[0] for r in db.execute('SELECT n FROM graph_who WHERE n>? ORDER BY n LIMIT ?', (at.get('person', 0), PEOPLE))]
        at['person'] = people[-1] if people else 0
        for n in people:
            differs += _differ(*it.added_up(n))
        return differs
    finally:
        db.execute('ROLLBACK')
