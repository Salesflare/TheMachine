"""The lists a build reads (machine/graph/fill.py) held against the messages: the same Graph made both ways from one read
snapshot, nothing published. What comes in meanwhile is in neither, so a Machine where a mail comes in every minute is checked too.

Compared is what each would write to the Graph as it was published, so rows an earlier build left wrong are found as well."""
import datetime as dt
import os
import sqlite3

from machine import own_addresses
from machine.graph import core as graph, fill, gather, part, publish, setup

TRIES = 50  # to have every message in the lists at the start of a snapshot
LOG_MOST = 500 * 2 ** 20  # bytes SQLite's log may grow meanwhile: it can't be used again while the snapshot is open


def both(db, config, now, team=(), kin=None, some=False):
    """{table: how many rows a build from the lists would write otherwise than one from the messages}, None when the lists are
    not filled, a message came in each time just before the snapshot, or too much is written meanwhile (LOG_MOST). some: a build
    of only the people a change concerns (machine/graph/part.py), held against one over everyone, both from the lists."""
    temps = set(setup.temp_tables(db))
    try:
        if not _snapshot(db, config, now):
            return None
        too_long = _log_too_long(db)
        db.set_progress_handler(too_long, 100_000)  # every few milliseconds of SQL: what it stops may be taken for a missing table, so asked again below
        clean = lambda: setup.drop(db, [t for t in setup.temp_tables(db) if t not in temps])

        def side(lists, some=False, every=False):
            def make(wider):
                gathered = gather.Gathered(db, every=every) if lists else None
                signals = None if lists else graph._signals(db, (graph.parse_time(now) - dt.timedelta(days=graph.HORIZON_DAYS)).isoformat(), config)
                owner = fill.owner_of(db, config, gathered.evidence(db, config) if lists else own_addresses.evidence(config, signals))
                compared, kept = graph._build_in(db, config, now, team, kin, False, True, wider=wider, snapshot=(owner, signals, gathered))
                return _would_write(db, {**compared, **({'graph_person': part.would_keep(gathered, *kept[:2])} if kept else {})})
            made = part.widening(make, clean, some)
            clean()
            return made
        want, have = side(some, every=True), side(True, some)
        return None if too_long() else {table: n for table in want if (n := _differ(want[table], have[table]))}
    except graph.Outdated:  # the messages say another address is the owner's than the lists do
        return None
    except sqlite3.OperationalError as error:
        if getattr(error, 'sqlite_errorcode', None) != sqlite3.SQLITE_INTERRUPT:
            raise
        return None
    finally:
        db.set_progress_handler(None, 0)
        setup.end(db, temps)


def _snapshot(db, config, now):
    """Opens the read transaction, on a moment when the lists have every message. False when there was none."""
    for _ in range(TRIES):  # a few milliseconds each, so mail that comes in all the time leaves a gap
        if not fill.catch_up(fill.on(db), config, now):
            return False
        db.execute('BEGIN')
        if not db.execute('SELECT 1 FROM graph_touched LIMIT 1').fetchone():
            return True
        db.execute('ROLLBACK')
    return False


def _log_too_long(db):
    log = next(r[2] for r in db.execute('PRAGMA database_list') if r[1] == 'main') + '-wal'
    size = lambda: os.path.getsize(log) if os.path.exists(log) else 0
    most = size() + LOG_MOST
    return lambda: size() > most


def _would_write(db, compared):
    """{table: ({keys that go}, {key: row that comes or changes})}."""
    out = {table: (set(gone), {row[:publish.TABLES.get(table, (1,))[0]]: row for row in (*there, *new)}) for table, (gone, there, new, *_) in compared.items()}
    for table, gone, new in (('graph_events', 'SELECT node_id,event_id FROM temp.gone_graph_events', 'SELECT * FROM temp.new_graph_events'),
                             ('graph_history_events', 'SELECT node_id,event_id FROM temp.gone_history_events', 'SELECT * FROM temp.new_history_events')):
        out[table] = {tuple(r) for r in db.execute(gone)}, {tuple(r)[:2]: tuple(r) for r in db.execute(new)}
    return out


def _differ(want, have):
    return len(want[0] ^ have[0]) + sum(1 for key in want[1].keys() | have[1].keys() if want[1].get(key) != have[1].get(key))
