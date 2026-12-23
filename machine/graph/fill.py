"""The lists (machine/graph/lists.py) brought up to date: a little at a time on a Machine that has none yet, and what
changed since before each build.

Not read yet: graph_touched has every message that came, changed or went (triggers), and graph_left the ranges of history
ids still to read (as machine/store/mail_met.py has them). Recent messages go first: they say which addresses are the
owner's, and that decides how all others count. Each piece is a short transaction of its own, so a stop at any moment
loses nothing, and a message read twice only replaces its own rows. When what the rows depend on besides the messages
changes (made_with), everything is to be read again, over the rows that are there. The lists are used once nothing is
left (ready); until then every build reads the messages."""
import array
import collections
import contextlib
import hashlib
import json
import logging
import sqlite3
import time

from machine.graph import core as graph, lists, setup
from machine.graph.identities import Rules
from machine.graph.lists import ASKS, COMING, GATE, LIVE
from machine.sources import phone_chats

LOG = logging.getLogger('personal-assistant')
PIECE = 500  # messages in one transaction: about a tenth of a second
END = 2 ** 62  # past every message id
STEP_SECONDS = 5
CHECK_SECONDS = 60  # of check_part, a day
PEOPLE = 50  # added up again at a time
CHANGED = 'id,account_id,kind,occurred_at,title,metadata,deleted,history'  # what lists.Lists.read reads of a message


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
    f'CREATE TRIGGER IF NOT EXISTS graph_touched_update AFTER UPDATE OF {CHANGED} ON events BEGIN '
    'INSERT OR IGNORE INTO graph_touched VALUES(old.id); INSERT OR IGNORE INTO graph_touched VALUES(new.id); END',
    'CREATE TRIGGER IF NOT EXISTS graph_touched_delete AFTER DELETE ON events BEGIN INSERT OR IGNORE INTO graph_touched VALUES(old.id); END',
    f"CREATE TRIGGER IF NOT EXISTS graph_touched_words AFTER UPDATE OF body ON events WHEN new.kind='{phone_chats.KIND}' BEGIN "
    'INSERT OR IGNORE INTO graph_touched VALUES(new.id); END',
)


def ensure(db):
    lists.ensure(db)
    for sql in (*TABLES, *TRIGGERS):
        db.execute(sql)


def empty(db):
    """Nothing of any message left: they are made again from the messages."""
    lists.empty(db)
    for table in ('graph_touched', 'graph_kept', 'graph_left'):
        if graph._table(db, table):
            db.execute(f'DELETE FROM {table}')


def owner_of(db, config, found):
    """The owner as a build knows them (machine/graph/setup.py prepare), without writing. found: own_addresses.evidence."""
    owner = graph.Owner(config, db)
    setup.learn_sent(owner, found['sent_by'])
    for identifier in graph.self_records(db, owner):
        owner.phones.update(graph.self_record_numbers(db.execute('SELECT fields FROM person_edits WHERE identifier=?', (identifier,))))
    return owner


def made_with(db, it):
    """What besides the messages decides the lists' rows, as one digest: how they are read (lists.VERSION), who the owner
    is and their accounts, who never counts (rooms, warm-up traffic) and the apps whose chats come from the phone. Whom the
    owner's word is on and who was deleted for good change more often: those are followed (_kept, _gone)."""
    owner, rules, plain = it.owner, it.rules, lambda values: sorted(map(str, values))
    said = [lists.VERSION, sorted((k, plain(v) if isinstance(v, (set, frozenset)) else str(v)) for k, v in vars(owner).items()
                                  if isinstance(v, (set, frozenset, str, tuple))),
            *map(plain, (rules.warmup, rules.rooms, rules.people_kept, it.apps, it.evidence.mine)),
            sorted((str(i), str(a.get('email')), str(a.get('service'))) for i, a in it.evidence.accounts.items())]
    return hashlib.blake2b(json.dumps(said).encode(), digest_size=16).hexdigest()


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


def _touch(db, numbers, where):
    """The messages these people are on are to be read again. where: this module's own words."""
    for chunk in lists.chunks(numbers):
        db.execute(f'INSERT OR IGNORE INTO graph_touched SELECT event_id FROM graph_on WHERE n IN (SELECT value FROM json_each(?)) AND {where}', (json.dumps(chunk),))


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
    _touch(db, [r[0] for c in lists.chunks(marks) for r in db.execute(
        'SELECT n FROM graph_who WHERE mark IN (SELECT value FROM json_each(?))', (json.dumps(c),))], f'bits&{GATE}')
    db.executemany('INSERT OR IGNORE INTO graph_touched SELECT event_id FROM graph_message WHERE event_id=?', [(e,) for e in events])
    db.executemany('DELETE FROM graph_kept WHERE mark=?', [(mark,) for mark in had.keys() - now.keys()])
    db.executemany('INSERT INTO graph_kept(mark,event_id) VALUES(?,?)', [(mark, now[mark]) for mark in now.keys() - had.keys()])


def _gone(db, it, state):
    """Someone deleted for good (or folded into About you): nothing here tells who they were from then on, and the messages
    they were on are read again without them. One back again: nothing here says where they were on, so everything is read
    again."""
    rows = db.execute('SELECT * FROM forgotten_people').fetchall() if graph._table(db, 'forgotten_people') else []
    now = sorted(hashlib.blake2b(repr(r).encode(), digest_size=8).hexdigest() for r in (*map(tuple, rows), *graph.self_records(db, it.owner)))
    had = state.get('gone', [])
    if now == had:
        return
    if set(had) - set(now):
        _everything(db)
    _wipe(db, it.rules.gone, state)
    state['gone'] = now
    lists.set_state(db, state)


def forget(db, gone):
    """Someone deleted for good, in that transaction: their text in the lists goes with them. gone: core.forgotten(db)."""
    if graph._table(db, 'graph_lists') and (state := lists.state(db)) and _own_key(db):
        _wipe(db, gone, state)
        lists.set_state(db, state)


def _wipe(db, gone, state):
    """Who is gone and the names only they had: nothing tells them from the lists any more, by text or mark, from this
    transaction on. Their messages are to be read again without them."""
    sealer = getattr(db, 'sealer', None)
    out = [(n, mark) for n, mark, who in db.execute('SELECT n,mark,who FROM graph_who WHERE who IS NOT NULL').fetchall()
           if lists.is_gone(sealer.open(who) if sealer else who, gone)]
    if not out:
        return
    numbers = [n for n, _ in out]
    _touch(db, numbers, '1')
    db.executemany('INSERT OR IGNORE INTO graph_touched SELECT event_id FROM graph_says WHERE key=?', [(n,) for n in numbers])
    asked = set(numbers)
    for event_id, own in db.execute('SELECT event_id,own FROM graph_message WHERE own IS NOT NULL').fetchall():
        if not asked.isdisjoint(array.array('i', own)):
            db.execute('INSERT OR IGNORE INTO graph_touched VALUES(?)', (event_id,))
    db.executemany('DELETE FROM graph_kept WHERE mark=?', [(mark,) for _, mark in out])
    numbers += lists.names_of(db, numbers)
    lists.wipe(db, numbers)
    state['unused'] = sorted({*state.get('unused', ()), *numbers})


def _unused(db, state):
    """The names only someone deleted for good had, once their messages are read again: gone too."""
    lists.drop_unused(db, state.pop('unused'))
    lists.set_state(db, state)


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


def step(db, config, now):
    """One piece, in the caller's transaction. True when there may be more."""
    ensure(db)
    if not _own_key(db):
        empty(db)
    it, wanted = _lists(db, config, now)
    state = lists.state(db)
    if state.get('with') != wanted:
        _everything(db)
        state = {**state, 'with': wanted, 'since': it.since, 'key': it.who.mark('key')}
        state.pop('published', None)
        lists.set_state(db, state)
    elif state['since'] != it.since:  # history reaches further back than when it was read, or less far
        low, high = sorted((state['since'], it.since))
        db.execute('INSERT OR IGNORE INTO graph_touched SELECT id FROM events WHERE history=1 AND occurred_at>=? AND occurred_at<?', (low, high))
        state['since'] = it.since
        lists.set_state(db, state)
    _kept(db, it)
    _gone(db, it, state)
    ids = _next(db)
    if ids:
        it.apply(ids)
    elif state.get('unused'):
        _unused(db, state)
    return bool(ids)


def some(connect, config, now, seconds=STEP_SECONDS):
    """Pieces for so many seconds at most, each on a connection from connect() and in a transaction of its own, with a
    breath for other writers in between. True when nothing is left."""
    end = time.monotonic() + seconds
    while time.monotonic() < end:
        with connect() as db:
            if not step(db, config, now):
                return True
        time.sleep(0.02)
    return False


def ready(db, config, now):
    """Whether a build may read the lists: every message was read, as they would be read now."""
    if not graph._table(db, 'graph_lists') or not _own_key(db) or db.execute('SELECT 1 FROM graph_left LIMIT 1').fetchone():
        return False
    return lists.state(db).get('with') == _lists(db, config, now)[1]


def due(db, now):
    """Time went by: the meetings that began and the messages too old now are to be read again, and those whose sender the
    Graph may know by now. In the caller's transaction, before the pieces of a build."""
    since = lists.state(db)['since']
    current = graph.parse_time(now)
    old = lists.micros(current - graph.dt.timedelta(days=graph.HORIZON_DAYS))
    history = lists.micros(graph.parse_time(since)) if not since.startswith('9999') else END
    db.execute(f'INSERT OR IGNORE INTO graph_touched SELECT event_id FROM graph_message WHERE bits&{COMING} AND at<=?', (lists.micros(current),))
    db.execute(f'INSERT OR IGNORE INTO graph_touched SELECT event_id FROM graph_message WHERE at<? OR at<? AND NOT bits&{LIVE}', (old, max(old, history)))
    db.execute(f'INSERT OR IGNORE INTO graph_touched SELECT event_id FROM graph_message WHERE bits&{ASKS}')


def catch_up(connect, config, now, pieces=200):
    """Before a build: the lists as the messages are now. False when they can't be used (never filled, or not up to date
    after so many pieces): the build reads the messages."""
    with connect() as db:
        if not ready(db, config, now):
            return False
        due(db, now)
    try:
        for _ in range(pieces):
            with connect() as db:
                if not step(db, config, now):
                    return ready(db, config, now)
    except sqlite3.IntegrityError:  # rows that contradict each other: made again from the messages
        LOG.error('graph lists made again reason=integrity')
        with connect() as db:
            empty(db)
    return False


def wanted(db):
    """Whether there is anything left to fill, in a moment: what the server asks before it starts a process for it."""
    return not graph._table(db, 'graph_lists') or not lists.state(db) or db.execute('SELECT 1 FROM graph_left LIMIT 1').fetchone() is not None


def mode(config, path):
    """config.json's graph_lists as it is now, no restart needed: 'on' without one; 'compare': builds read the messages, and
    the lists are only held against them (compare); 'off' and anything else: builds read the messages and nothing is
    filled. What changes meanwhile is noted either way, so on again goes on from there."""
    try:
        with open(path, encoding='utf-8') as handle:
            config = json.load(handle)
    except (OSError, ValueError, TypeError):
        pass
    value = (config or {}).get('graph_lists', 'on')
    return value if value in ('on', 'compare') else 'on' if value is True else 'off'


def check_due(db, day):
    """(whether the lists were not checked yet today, how many messages they have: 0 while they are being filled)."""
    if wanted(db):
        return False, 0
    return lists.state(db).get('checked') != day, db.execute('SELECT count(*) FROM graph_message').fetchone()[0]


def check(db, build, mark, day):
    """Right after a build from the lists (mark: its own): the same build from the messages, which writes whatever the lists
    had wrong. {table: rows} of what differed ({} when nothing did), and then the lists are made again from the start; None
    when something came in meanwhile: nothing to compare. build(lists): a build."""
    if not setup.unchanged(db, mark):
        return None
    before = (setup.counters(db) or {}).get('events_shared')
    try:
        differs = build(False)['wrote']
    except graph.Outdated:
        return None
    if differs is None or before != (setup.counters(db) or {}).get('events_shared'):
        return None
    _checked(db, differs, day)
    return differs


def compare(db, build, mark):
    """Right after a build from the messages (mark: its own): {table: rows} that one from the lists would write, which none
    are; None when something came in meanwhile, or the lists are not filled yet."""
    if not setup.unchanged(db, mark):
        return None
    try:
        differs = build('compare')['wrote']
    except graph.Outdated:
        return None
    return differs if setup.unchanged(db, mark) else None


def _checked(db, differs, day, **more):
    with _piece(db):
        if differs:
            empty(db)
        else:
            lists.set_state(db, {**lists.state(db), 'checked': day, **more})


def check_part(db, config, now, day, seconds=CHECK_SECONDS):
    """For a Machine a whole build from the messages is too much for: some seconds of reading messages again and of adding
    people up again, each going on where the last day stopped. What check gives; None when the lists are not up to date."""
    if not catch_up(on(db), config, now):
        return None
    end, at, differs = time.monotonic() + seconds, dict(lists.state(db).get('part') or {}), collections.Counter()
    while time.monotonic() < end and not differs:
        differs += _messages_again(db, config, now, at)
        differs += _people_again(db, config, now, at)
        time.sleep(0.02)
    _checked(db, differs, day, part=at)
    return dict(differs)


def _differ(had, have):
    return collections.Counter({table: len(had[table] ^ have[table]) for table in had if had[table] != have[table]})


def _messages_again(db, config, now, at):
    """The next messages put into the lists again, and taken back: rows that are not what they were."""
    ids = {r[0] for table, key in (('events', 'id'), ('graph_message', 'event_id'), ('graph_on', 'event_id')) for r in db.execute(
        f'SELECT DISTINCT {key} FROM {table} WHERE {key}>? ORDER BY {key} LIMIT ?', (at.get('message', 0), PIECE))}
    ids = sorted(ids)[:PIECE]
    at['message'] = ids[-1] if ids else 0
    db.execute('BEGIN IMMEDIATE')
    try:
        ids = json.dumps([i for i in ids if not db.execute('SELECT 1 FROM graph_touched WHERE event_id=?', (i,)).fetchone()])  # came or changed just now: not read yet
        rows = lambda: {table: {tuple(r) for r in db.execute(f'SELECT * FROM {table} WHERE event_id IN (SELECT value FROM json_each(?))', (ids,))}
                        for table in ('graph_message', 'graph_on', 'graph_says')}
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
