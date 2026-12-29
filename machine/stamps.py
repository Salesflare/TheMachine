"""Change counters per table, so what a request works out from a few tables can be kept between requests and worked out
again only once one of them changed (Kept, below).

data_stamps holds one counter per watched table; triggers add one on each insert, update and delete, in the same
transaction as the change, so a kept answer is never older than a committed change. The triggers are made by an
ensure (watch, from Store, graph.ensure or shared_graph.ensure), never on a request's read path; a table without its
triggers has no stamp, and what reads it is worked out each time, as before."""
import collections
import contextlib
import datetime
import hashlib
import json
import os
import re
import sqlite3
import threading
import time
import timeutil

from machine import table_names
from machine.timing import made_again

LAYER = 0  # change counters per table, so a request's answer is kept until its tables change

IDENTIFIER = re.compile(r'[a-z][a-z0-9_]{0,62}')
COUNTED = {op: f'CREATE TRIGGER {{new}} AFTER {op.upper()} ON {{table}} BEGIN UPDATE data_stamps SET n=n+1 WHERE name={{value}}; END'
           for op in ('insert', 'update', 'delete')}


def put(db, name, n):
    """A number kept under a name that counts no table's changes: how far a step came (machine/unspaced.py, machine/store/said_days.py)."""
    db.execute('INSERT OR REPLACE INTO data_stamps(name,n) VALUES(?,?)', (name, n))


def drop(db, names):
    if db.execute("SELECT 1 FROM sqlite_master WHERE type='table' AND name='data_stamps'").fetchone():
        db.executemany('DELETE FROM data_stamps WHERE name=?', ((name,) for name in names))


def watch(db, tables):
    """The triggers for these tables (those that exist), once."""
    db.execute('CREATE TABLE IF NOT EXISTS data_stamps(name TEXT PRIMARY KEY,n INTEGER NOT NULL)')
    have = {r[0] for r in db.execute("SELECT name FROM sqlite_master WHERE type='table'")}
    made = {r[0] for r in db.execute("SELECT name FROM sqlite_master WHERE type='trigger' AND name LIKE 'stamp\\_%' ESCAPE '\\'")}
    for table in dict.fromkeys(tables):  # each once, also when two modules' lists share one
        if table not in have:
            continue
        db.execute('INSERT OR IGNORE INTO data_stamps(name,n) VALUES(?,0)', (table,))
        for op, text in COUNTED.items():
            if f'stamp_{table}_{op}' not in made:
                db.execute(table_names.sql(db, text, table, new=f'stamp_{table}_{op}'))


# graph_who: graph_nodes as the sharing rules read it, who each person and organization is (id, kind, name and info
# without 'profile' and 'live'). A graph build rewrites those two and every person's strength each few minutes (some 30k
# changes an hour on a big graph), so what is kept by graph_nodes' own stamp (a person page's sharing rules and team
# graph: a second's work) was worked out again on nearly every request. Read by stamp(db, ('graph_who',)), like a table.
GRAPH_WHO = (
    "CREATE TRIGGER IF NOT EXISTS stamp_graph_who_insert AFTER INSERT ON graph_nodes BEGIN "
    "UPDATE data_stamps SET n=n+1 WHERE name='graph_who'; END",
    "CREATE TRIGGER IF NOT EXISTS stamp_graph_who_update AFTER UPDATE ON graph_nodes WHEN old.id IS NOT new.id "
    "OR old.kind IS NOT new.kind OR old.name IS NOT new.name "
    "OR (CASE WHEN json_valid(old.info) THEN json_remove(old.info,'$.profile','$.live') ELSE old.info END) IS NOT "
    "(CASE WHEN json_valid(new.info) THEN json_remove(new.info,'$.profile','$.live') ELSE new.info END) BEGIN "
    "UPDATE data_stamps SET n=n+1 WHERE name='graph_who'; END",
    "CREATE TRIGGER IF NOT EXISTS stamp_graph_who_delete AFTER DELETE ON graph_nodes BEGIN "
    "UPDATE data_stamps SET n=n+1 WHERE name='graph_who'; END",
)


def watch_graph_who(db):
    """graph_who's counter and triggers (when graph_nodes exists), once."""
    if not db.execute("SELECT 1 FROM sqlite_master WHERE type='table' AND name='graph_nodes'").fetchone():
        return
    db.execute('CREATE TABLE IF NOT EXISTS data_stamps(name TEXT PRIMARY KEY,n INTEGER NOT NULL)')
    db.execute("INSERT OR IGNORE INTO data_stamps(name,n) VALUES('graph_who',0)")
    for sql in GRAPH_WHO:
        db.execute(sql)


# graph_shared: graph_nodes as the Team Graph's publish reads it (shared_graph.collect), but for the score: who each
# person, organization and project is (id, kind, name, info without 'live') and its last contact (last_at). A graph build
# rewrites every person's strength, signals and live each few minutes, so graph_nodes' own counter moved every round and
# the publish read everything again. Read by stamp(db, ('graph_shared',)).
GRAPH_SHARED = (
    "CREATE TRIGGER IF NOT EXISTS stamp_graph_shared_insert AFTER INSERT ON graph_nodes BEGIN "
    "UPDATE data_stamps SET n=n+1 WHERE name='graph_shared'; END",
    "CREATE TRIGGER IF NOT EXISTS stamp_graph_shared_update AFTER UPDATE ON graph_nodes WHEN old.id IS NOT new.id "
    "OR old.kind IS NOT new.kind OR old.name IS NOT new.name OR old.last_at IS NOT new.last_at "
    "OR (CASE WHEN json_valid(old.info) THEN json_remove(old.info,'$.live') ELSE old.info END) IS NOT "
    "(CASE WHEN json_valid(new.info) THEN json_remove(new.info,'$.live') ELSE new.info END) BEGIN "
    "UPDATE data_stamps SET n=n+1 WHERE name='graph_shared'; END",
    "CREATE TRIGGER IF NOT EXISTS stamp_graph_shared_delete AFTER DELETE ON graph_nodes BEGIN "
    "UPDATE data_stamps SET n=n+1 WHERE name='graph_shared'; END",
)
# graph_scores: the same rows' strength to three decimals alone, which nothing the team gets comes from. It fades with
# time, so some moves on every build: the publish keeps the records it has (machine/shared_graph/since.py).
GRAPH_SCORES = (
    "CREATE TRIGGER IF NOT EXISTS stamp_graph_scores_update AFTER UPDATE ON graph_nodes WHEN "
    "round(old.strength,3) IS NOT round(new.strength,3) BEGIN UPDATE data_stamps SET n=n+1 WHERE name='graph_scores'; END",
    "CREATE TRIGGER IF NOT EXISTS stamp_graph_scores_delete AFTER DELETE ON graph_nodes BEGIN "
    "UPDATE data_stamps SET n=n+1 WHERE name='graph_scores'; END",
)


# links_shared: graph_links as that publish reads it, which links there are (a, b, kind), not their strength or last
# contact, which a graph build rewrites on thousands of links an hour (machine.graph.publish changes them in place, so the
# trigger can compare).
LINKS_SHARED = (
    "CREATE TRIGGER IF NOT EXISTS stamp_links_shared_insert AFTER INSERT ON graph_links BEGIN "
    "UPDATE data_stamps SET n=n+1 WHERE name='links_shared'; END",
    "CREATE TRIGGER IF NOT EXISTS stamp_links_shared_update AFTER UPDATE ON graph_links WHEN old.a IS NOT new.a "
    "OR old.b IS NOT new.b OR old.kind IS NOT new.kind BEGIN UPDATE data_stamps SET n=n+1 WHERE name='links_shared'; END",
    "CREATE TRIGGER IF NOT EXISTS stamp_links_shared_delete AFTER DELETE ON graph_links BEGIN "
    "UPDATE data_stamps SET n=n+1 WHERE name='links_shared'; END",
)


def watch_graph_shared(db):
    """graph_shared's, graph_scores' and links_shared's counters and triggers (for the tables there are), once."""
    db.execute('CREATE TABLE IF NOT EXISTS data_stamps(name TEXT PRIMARY KEY,n INTEGER NOT NULL)')
    # only on tables with every column a trigger compares (a test's or an old database's smaller graph_nodes has none:
    # then stamp() gives None, and the publish reads every round)
    needs = {'graph_nodes': {'id', 'kind', 'name', 'last_at', 'info', 'strength'}, 'graph_links': {'a', 'b', 'kind'}}
    have = {t for t in needs if needs[t] <= {r[1] for r in db.execute(f'PRAGMA table_info({t})')}}
    for table, name, triggers in (('graph_nodes', 'graph_shared', GRAPH_SHARED), ('graph_nodes', 'graph_scores', GRAPH_SCORES),
                                  ('graph_links', 'links_shared', LINKS_SHARED)):
        if table in have:
            db.execute('INSERT OR IGNORE INTO data_stamps(name,n) VALUES(?,0)', (name,))
            for sql in triggers:
                db.execute(sql)


# events_shared: events as the Shared Graph's What's shared reads them (shared_graph_kept.overview): a message in, out, or
# changed in what it shows (its account, kind, time, title, body, metadata, or deleted or history). Not counted: the
# review's own bookkeeping on each message (analyzed_version, deferrals), which changes all the time and is never read there.
EVENTS_SHARED = (
    "CREATE TRIGGER IF NOT EXISTS stamp_events_shared_insert AFTER INSERT ON events BEGIN "
    "UPDATE data_stamps SET n=n+1 WHERE name='events_shared'; END",
    "CREATE TRIGGER IF NOT EXISTS stamp_events_shared_update AFTER UPDATE OF id,account_id,kind,occurred_at,title,body,metadata,"
    "deleted,history ON events BEGIN UPDATE data_stamps SET n=n+1 WHERE name='events_shared'; END",
    "CREATE TRIGGER IF NOT EXISTS stamp_events_shared_delete AFTER DELETE ON events BEGIN "
    "UPDATE data_stamps SET n=n+1 WHERE name='events_shared'; END",
)


def watch_events_shared(db):
    """events_shared's counter and triggers (when events exists), once."""
    if not db.execute("SELECT 1 FROM sqlite_master WHERE type='table' AND name='events'").fetchone():
        return
    db.execute('CREATE TABLE IF NOT EXISTS data_stamps(name TEXT PRIMARY KEY,n INTEGER NOT NULL)')
    db.execute("INSERT OR IGNORE INTO data_stamps(name,n) VALUES('events_shared',0)")
    for sql in EVENTS_SHARED:
        db.execute(sql)


# mail_moved: a mail already here that may match other people or another time than before: brought back, or with another
# From, To, account, kind or time. Not new mail (its id says so) and not a deleted one (whoever kept its id looks). Labels
# come and go all day and are not counted. For machine/fleet/company_mail.py, which keeps the mail with one company.
_WHO = "CASE WHEN json_valid({row}.metadata) THEN json_extract({row}.metadata,'$.{key}') END"
MAIL_MOVED = ("CREATE TRIGGER IF NOT EXISTS stamp_mail_moved_update AFTER UPDATE OF kind,account_id,occurred_at,deleted,metadata ON events "
              "WHEN new.kind='gmail.message' AND new.deleted=0 AND (old.kind IS NOT new.kind OR old.deleted IS NOT 0 "
              "OR old.account_id IS NOT new.account_id OR old.occurred_at IS NOT new.occurred_at OR "
              + ' OR '.join(f"{_WHO.format(row='old', key=k)} IS NOT {_WHO.format(row='new', key=k)}" for k in ('from', 'to'))
              + ") BEGIN UPDATE data_stamps SET n=n+1 WHERE name='mail_moved'; END")


def watch_mail_moved(db):
    """mail_moved's counter and trigger (when events exists), once."""
    if not db.execute("SELECT 1 FROM sqlite_master WHERE type='table' AND name='events'").fetchone():
        return
    db.execute('CREATE TABLE IF NOT EXISTS data_stamps(name TEXT PRIMARY KEY,n INTEGER NOT NULL)')
    db.execute("INSERT OR IGNORE INTO data_stamps(name,n) VALUES('mail_moved',0)")
    db.execute(MAIL_MOVED)


def mail_moved(db):
    """(the database file, the counter), or None when it isn't kept here or this connection has changes of its own open."""
    if db.in_transaction:
        return None
    n = counter(db, 'mail_moved')
    made = db.execute("SELECT 1 FROM sqlite_master WHERE type='trigger' AND name='stamp_mail_moved_update'").fetchone()
    path = next((r[2] for r in db.execute('PRAGMA database_list') if r[1] == 'main'), '')
    return (path, n) if n is not None and made and path else None


# events_moved: what changes how many messages a connection has other than a new one at the end: one deleted, moved to
# another connection or into the history, or put in under an earlier id. For machine/store/event_counts.py, which counts
# new ones on. Not a count but another random number each time: a backup put back while the service runs could bring a
# count to the same number over other messages.
_MOVED = "BEGIN UPDATE data_stamps SET n=random() WHERE name='events_moved'; END"
EVENTS_MOVED = (
    f'CREATE TRIGGER IF NOT EXISTS stamp_events_moved_insert AFTER INSERT ON events WHEN new.id<(SELECT max(id) FROM events) {_MOVED}',
    'CREATE TRIGGER IF NOT EXISTS stamp_events_moved_update AFTER UPDATE OF id,account_id,history ON events WHEN old.id IS NOT new.id '
    f'OR old.account_id IS NOT new.account_id OR old.history IS NOT new.history {_MOVED}',
    f'CREATE TRIGGER IF NOT EXISTS stamp_events_moved_delete AFTER DELETE ON events {_MOVED}',
)


def watch_events_moved(db):
    """events_moved's counter and triggers, once."""
    db.execute('CREATE TABLE IF NOT EXISTS data_stamps(name TEXT PRIMARY KEY,n INTEGER NOT NULL)')
    db.execute("INSERT OR IGNORE INTO data_stamps(name,n) VALUES('events_moved',random())")
    there = db.execute("SELECT count(*) FROM sqlite_master WHERE type='trigger' AND name GLOB 'stamp_events_moved_*'").fetchone()[0]
    for sql in EVENTS_MOVED:
        db.execute(sql)
    if there < len(EVENTS_MOVED):  # gone for a while (the events table made anew): what moved meanwhile wasn't seen
        db.execute("UPDATE data_stamps SET n=random() WHERE name='events_moved'")


# calendar_told: a meeting of the calendars that came, went or changed what it says, for what is kept about each
# (machine/shared_graph/series.py). A random number each time, as events_moved.
_CALENDAR = "BEGIN UPDATE data_stamps SET n=random() WHERE name='calendar_told'; END"
CALENDAR_TOLD = (
    f"CREATE TRIGGER IF NOT EXISTS stamp_calendar_told_insert AFTER INSERT ON events WHEN new.kind='calendar.event' {_CALENDAR}",
    "CREATE TRIGGER IF NOT EXISTS stamp_calendar_told_update AFTER UPDATE OF id,kind,metadata ON events "
    f"WHEN old.kind='calendar.event' OR new.kind='calendar.event' {_CALENDAR}",
    f"CREATE TRIGGER IF NOT EXISTS stamp_calendar_told_delete AFTER DELETE ON events WHEN old.kind='calendar.event' {_CALENDAR}",
)


def watch_calendar_told(db):
    """calendar_told's counter and triggers, once."""
    db.execute('CREATE TABLE IF NOT EXISTS data_stamps(name TEXT PRIMARY KEY,n INTEGER NOT NULL)')
    for sql in CALENDAR_TOLD:
        db.execute(sql)
    db.execute("INSERT INTO data_stamps(name,n) VALUES('calendar_told',random()) ON CONFLICT(name) DO UPDATE SET n=random()")


def calendar_told(db):
    """(the database file, the counter), or None when it isn't kept here."""
    n = counter(db, 'calendar_told')
    made = db.execute("SELECT count(*) FROM sqlite_master WHERE type='trigger' AND name GLOB 'stamp_calendar_told_*'").fetchone()[0]
    path = next((r[2] for r in db.execute('PRAGMA database_list') if r[1] == 'main'), '')
    return (path, n) if n is not None and made == len(CALENDAR_TOLD) and path else None


# events_told: what a message already here says or whom it is from, changed or gone, for what is kept about older messages
# (card_lead: who a to-do is about). A new message can't change that, unless it comes in under an earlier id (a backup put
# back, an import), and neither does the review's bookkeeping; both change events' own counter all day.
EVENTS_TOLD = (
    "CREATE TRIGGER IF NOT EXISTS stamp_events_told_insert AFTER INSERT ON events WHEN new.id<(SELECT max(id) FROM events) BEGIN "
    "UPDATE data_stamps SET n=n+1 WHERE name='events_told'; END",
    "CREATE TRIGGER IF NOT EXISTS stamp_events_told_update AFTER UPDATE OF id,kind,title,body,metadata ON events BEGIN "
    "UPDATE data_stamps SET n=n+1 WHERE name='events_told'; END",
    "CREATE TRIGGER IF NOT EXISTS stamp_events_told_delete AFTER DELETE ON events BEGIN "
    "UPDATE data_stamps SET n=n+1 WHERE name='events_told'; END",
)


def watch_events_told(db):
    """events_told's counter and triggers, once."""
    db.execute('CREATE TABLE IF NOT EXISTS data_stamps(name TEXT PRIMARY KEY,n INTEGER NOT NULL)')
    db.execute("INSERT OR IGNORE INTO data_stamps(name,n) VALUES('events_told',0)")
    for sql in EVENTS_TOLD:
        db.execute(sql)


# activity_opened: activity_seen as the status reads it, the owner's opens of a to-do (still_needed.last_touch). The
# rest of activity_seen (a page visit, the to-dos shown, the active hour) is written by the page's own load and poll and
# never read by the status, so each load made the next status build again in full.
ACTIVITY_OPENED = (
    "CREATE TRIGGER IF NOT EXISTS stamp_activity_opened_insert AFTER INSERT ON activity_seen WHEN new.kind='opened' BEGIN "
    "UPDATE data_stamps SET n=n+1 WHERE name='activity_opened'; END",
    "CREATE TRIGGER IF NOT EXISTS stamp_activity_opened_update AFTER UPDATE ON activity_seen WHEN old.kind='opened' "
    "OR new.kind='opened' BEGIN UPDATE data_stamps SET n=n+1 WHERE name='activity_opened'; END",
    "CREATE TRIGGER IF NOT EXISTS stamp_activity_opened_delete AFTER DELETE ON activity_seen WHEN old.kind='opened' BEGIN "
    "UPDATE data_stamps SET n=n+1 WHERE name='activity_opened'; END",
)


def watch_activity_opened(db):
    """activity_opened's counter and triggers (when activity_seen exists), once."""
    if not db.execute("SELECT 1 FROM sqlite_master WHERE type='table' AND name='activity_seen'").fetchone():
        return
    db.execute('CREATE TABLE IF NOT EXISTS data_stamps(name TEXT PRIMARY KEY,n INTEGER NOT NULL)')
    db.execute("INSERT OR IGNORE INTO data_stamps(name,n) VALUES('activity_opened',0)")
    for sql in ACTIVITY_OPENED:
        db.execute(sql)


# fleet_view: one counter for what the Fleet's view (fleet.Fleet.view, shared_view: api/fleet) reads, the fleet_ and
# network_ tables. The dashboard fetches api/fleet for the Fleet's to-dos only once the status says this changed, not every
# 20 seconds. Not counted: fleet_claims (the to-dos' claims, which the status itself carries), and fleet_meta's Team Graph
# round bookkeeping (graph_*) and answer receipts, which change every few minutes and are never shown.
FLEET_VIEW_QUIET_META = "NOT (new.key LIKE 'graph\\_%' ESCAPE '\\' OR new.key LIKE 'answer\\_receipt:%' ESCAPE '\\')"


def watch_fleet_view(db):
    """fleet_view's counter and its triggers on the fleet_ and network_ tables there are, once each."""
    db.execute('CREATE TABLE IF NOT EXISTS data_stamps(name TEXT PRIMARY KEY,n INTEGER NOT NULL)')
    db.execute("INSERT OR IGNORE INTO data_stamps(name,n) VALUES('fleet_view',0)")
    made = {r[0] for r in db.execute("SELECT name FROM sqlite_master WHERE type='trigger' AND name LIKE 'stamp\\_fleetview\\_%' ESCAPE '\\'")}
    tables = [r[0] for r in db.execute("SELECT name FROM sqlite_master WHERE type='table' AND (name LIKE 'fleet\\_%' ESCAPE '\\' "
                                       "OR name LIKE 'network\\_%' ESCAPE '\\') AND name<>'fleet_claims'")]
    for table in tables:
        if not IDENTIFIER.fullmatch(table):
            continue
        for op in ('insert', 'update', 'delete'):
            name = f'stamp_fleetview_{table}_{op}'
            if name in made:
                continue
            row = 'old' if op == 'delete' else 'new'
            when = (' WHEN ' + FLEET_VIEW_QUIET_META.replace('new.', row + '.')) if table == 'fleet_meta' else ''
            db.execute(f"CREATE TRIGGER {name} AFTER {op.upper()} ON {table}{when} BEGIN "
                       "UPDATE data_stamps SET n=n+1 WHERE name='fleet_view'; END")


def note(db, name, n):
    """A number to keep beside the counters (no trigger's): counter reads it."""
    db.execute('INSERT OR REPLACE INTO data_stamps(name,n) VALUES(?,?)', (name, n))


def counter(db, name):
    """One counter of data_stamps (fleet_view, graph_who), or None when it isn't kept here."""
    try:
        row = db.execute('SELECT n FROM data_stamps WHERE name=?', (name,)).fetchone()
    except sqlite3.Error:
        return None
    return row[0] if row else None


def fleet_view_stamp(db):
    """A small marker that changes whenever the Fleet's view (api/fleet) could: the fleet_view counter and the hour, for
    what only time changes (a free question's "no answer", a split's last day). The dashboard fetches api/fleet for the
    Fleet's to-dos when it changes. None when the counter isn't kept: the dashboard then fetches as before."""
    n = counter(db, 'fleet_view')
    return None if n is None else f"{n}.{timeutil.clock():%Y%m%d%H}"


def counts(db, names):
    """{counter: n} of these, also inside a transaction; None unless all are there."""
    try:
        found = dict(json.loads(db.execute('SELECT json_group_array(json_array(name,n)) FROM data_stamps WHERE name IN (SELECT value FROM json_each(?))',
                                           (json.dumps(sorted(names)),)).fetchone()[0]))
    except sqlite3.Error:
        return None
    return found if len(found) == len(set(names)) else None


def stamp(db, tables):
    """A value that changes with every committed change to any of these tables, or None when one of them is not watched
    or the connection is in a transaction (then nothing is kept). The database file is part of it, so two databases
    never share a kept answer."""
    tables = tuple(sorted(set(tables)))
    if db.in_transaction:  # its own changes not committed yet (they could still roll back): nothing kept from them
        return None
    try:
        names = '[' + ','.join('"' + t + '"' for t in tables) + ']'
        # each in one row: a row read lets the background work go first, and a list asks this for some fifty tables, twice
        rows = dict(json.loads(db.execute('SELECT json_group_array(json_array(name,n)) FROM data_stamps WHERE name IN (SELECT value FROM json_each(?))',
                                          (names,)).fetchone()[0]))
        # only these tables' triggers: every stamp trigger was some 350 rows, read on each status build
        made = set(json.loads(db.execute("SELECT json_group_array(name) FROM sqlite_master WHERE type='trigger' AND name IN "
                                         "(SELECT 'stamp_'||value||'_delete' FROM json_each(?))", (names,)).fetchone()[0]))
        path = next((r[2] for r in db.execute('PRAGMA database_list') if r[1] == 'main'), '')
    except sqlite3.Error:
        return None
    if not path or any(t not in rows or f'stamp_{t}_delete' not in made for t in tables):
        return None
    return (path, tuple(rows[t] for t in tables))


class Kept:
    """A few answers kept by key, each with the stamp it was worked out at: get() gives it back while the stamp is the
    same. The newest `size` keys are kept. Shared by threads; a value is handed out as is, so callers must not change it.
    word: what the slow-page log line calls it (timing.made_again), or True where each key starts with a fixed word of
    the code. A key can hold people's ids or addresses: without a word it is "other" there."""

    def __init__(self, size=8, word='other'):
        self.size, self.word, self.lock, self.items = size, word, threading.Lock(), collections.OrderedDict()

    def get(self, key, at, make, holds=None):
        """The value kept for key at stamp `at`, else make() (kept when `at` is not None). holds(its stamp, value): whether a
        value kept at an older stamp is still what make() would give (Reads.same); it is then kept at `at`."""
        if at is None:
            return make()
        with self.lock:
            hit = self.items.get(key)
            if hit and hit[0] == at:
                self.items.move_to_end(key)
                return hit[1]
        began = time.monotonic()
        value = hit[1] if hit and holds and holds(hit[0], hit[1]) else make()
        made_again((key if isinstance(key, str) else key[0]) if self.word is True else self.word, time.monotonic() - began)
        with self.lock:
            self.items[key] = (at, value)
            self.items.move_to_end(key)
            while len(self.items) > self.size:
                self.items.popitem(last=False)
        return value

    def clear(self):
        with self.lock:
            self.items.clear()


WORDS = re.compile(r'\w+')


class Reads:
    """What an answer read of the tables that change all day (`tables`: events), so a change there keeps the answer when
    those same reads still find the same: most new messages are on no to-do. noted(db) notes every read of these tables
    made on this connection inside its block; same(db) makes them again and compares, without opening a sealed value.

    Sound because the answer's reads follow from what the reads before them found: when each finds the same, so would
    the next. Only for an answer whose other reads are unchanged (its other tables' counters) and that reads these
    tables on this connection each time, never from a memory of its own."""

    def __init__(self, tables):
        self.tables, self.asked = frozenset(tables), {}

    @contextlib.contextmanager
    def noted(self, db):
        plain = db.execute

        def execute(sql, parameters=(), /):
            # an inner answer kept by one of these tables' counters (Kept) asks for it by name: that read counts too
            if self.tables.isdisjoint(WORDS.findall(f'{sql} {parameters}' if 'data_stamps' in sql else sql)):
                return plain(sql, parameters)
            if sql.lstrip()[:6].upper() != 'SELECT':  # a write or anything else: never made again
                self.asked = None
            if self.asked is None:
                return plain(sql, parameters)
            cursor, opened, rows = _raw(db, sql, parameters)
            digest = _digest(rows)
            if self.asked.setdefault((sql, repr(parameters)), (parameters, digest))[1] != digest:
                self.asked = None  # changed while the answer was worked out: part of it is from before
            return Found(cursor.description, [opened(cursor, r) for r in rows] if opened else rows)
        db.execute = execute  # this connection's alone, for the block
        try:
            yield self
        finally:
            del db.execute

    def joined(self, later):
        """These reads and later ones, for an answer partly made again: a change either would see is seen."""
        both = Reads(self.tables)
        both.asked = None if self.asked is None or later.asked is None or any(
            k in self.asked and self.asked[k][1] != v[1] for k, v in later.asked.items()) else {**self.asked, **later.asked}
        return both

    def same(self, db):
        return self.asked is not None and all(_digest(_raw(db, sql, parameters)[2]) == digest
                                              for (sql, _), (parameters, digest) in self.asked.items())


def _raw(db, sql, parameters):
    """(cursor, the connection's own way to read a row, all rows as stored)."""
    cursor = db.cursor()
    opened, cursor.row_factory = cursor.row_factory, None
    cursor.execute(sql, parameters)
    return cursor, opened, cursor.fetchall()


def _digest(rows):
    return hashlib.blake2b(repr(rows).encode('utf-8', 'surrogatepass'), digest_size=16).digest()


class Found:
    """The rows of a read made in full, as the cursor it stands in for gives them."""

    def __init__(self, description, rows):
        self.description, self.rows = description, iter(rows)

    def __iter__(self):
        return self.rows

    def fetchone(self):
        return next(self.rows, None)

    def fetchall(self):
        return list(self.rows)


_MADE = set()  # (name, database file, its inode, schema version) that once() made current


def _schema_key(db):
    try:
        path = next((r[2] for r in db.execute('PRAGMA database_list') if r[1] == 'main'), '')
        if not path:
            return None
        return (path, os.stat(path).st_ino, db.execute('PRAGMA schema_version').fetchone()[0])
    except (sqlite3.Error, OSError):
        return None


def once(db, name, make, sentinel):
    """make(db) (a module's CREATE ... IF NOT EXISTS and its column checks) once per database and schema version, not on
    each of the dozens of calls a request makes: again when the schema changed since or the sentinel (a table make
    creates) is missing, as in a new database at the same path. On a connection that made it current already at this
    schema version, one read: no schema change since means its tables are all still there (a status build asked 70 times,
    three reads each)."""
    current = getattr(db, '__dict__', {}).get('_once_made')
    if current and name in current:
        try:
            if db.execute('PRAGMA schema_version').fetchone()[0] == current[name]:
                return
        except sqlite3.Error:
            pass
    key = _schema_key(db)
    if key is not None and (name, *key) in _MADE and db.execute(
            "SELECT 1 FROM sqlite_master WHERE name=?", (sentinel,)).fetchone():
        _made_on(db, name, key[2])
        return
    make(db)
    key = _schema_key(db)  # its tables and triggers changed the schema version
    if key is not None:
        _MADE.add((name, *key))
        _made_on(db, name, key[2])


def _made_on(db, name, version):
    """Noted on the connection itself (the Store's, message_seal.Connection); a plain sqlite3 one keeps nothing. Only
    outside a transaction: one rolled back takes its tables with it and its schema version back."""
    if db.in_transaction:
        return
    try:
        db.__dict__.setdefault('_once_made', {})[name] = version
    except AttributeError:
        pass


def removed(db):
    """Something a running Graph build may have read is gone for good, beyond the messages watch_removals counts (work
    removal of an account with no messages): graph_edits moves, so that build never publishes it back (graph.build's
    publish fence). New mail stays out of it: it only makes the next build run (the events counter)."""
    try:
        db.execute('UPDATE graph_edits SET n=n+1 WHERE id=1')
    except sqlite3.OperationalError:  # no Graph built here yet
        pass


REMOVALS = ('graph_removed_events_delete', 'graph_removed_events_update')


def watch_removals(db, quiet_kinds):
    """A message gone for good, however it goes (deleted, or marked deleted: an exclusion, a deletion at its source, an
    undone to-do, a purge, any new path too) moves graph_edits, so a Graph build computing from an older read never
    publishes it back. quiet_kinds: kinds no build reads (the owner's browsing). Made after graph_edits (graph._watch)."""
    quiet = ','.join("'" + kind.replace("'", "''") + "'" for kind in quiet_kinds) or "''"  # fixed kind names, not values
    for name, when in ((REMOVALS[0], f'AFTER DELETE ON events WHEN old.deleted=0 AND old.kind NOT IN ({quiet})'),
                       (REMOVALS[1], f'AFTER UPDATE OF deleted ON events WHEN old.deleted=0 AND new.deleted!=0 AND old.kind NOT IN ({quiet})')):
        db.execute(f'CREATE TRIGGER IF NOT EXISTS {name} {when} BEGIN UPDATE graph_edits SET n=n+1 WHERE id=1; END')
