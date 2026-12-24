"""The lists a build reads (machine/graph/fill.py) held against the messages: the same Graph made both ways from one read
snapshot, nothing published. What comes in meanwhile is in neither, so a Machine where a mail comes in every minute is checked too.

Compared is what each would write to the Graph as it was published, so rows an earlier build left wrong are found as well."""
import datetime as dt
import os
import sqlite3

from machine import own_addresses
from machine.graph import core as graph, fill, gather, publish, setup

TRIES = 50  # to have every message in the lists at the start of a snapshot
LOG_MOST = 500 * 2 ** 20  # bytes SQLite's log may grow meanwhile: it can't be used again while the snapshot is open


def both(db, config, now, team=(), kin=None):
    """{table: how many rows a build from the lists would write otherwise than one from the messages}, None when the lists are
    not filled, a message came in each time just before the snapshot, or too much is written meanwhile (LOG_MOST)."""
    temps = set(setup.temp_tables(db))
    try:
        if not _snapshot(db, config, now):
            return None
        too_long = _log_too_long(db)
        db.set_progress_handler(too_long, 100_000)  # every few milliseconds of SQL: what it stops may be taken for a missing table, so asked again below
        gathered = gather.Gathered(db)
        owner = fill.owner_of(db, config, gathered.evidence(db, config))
        made = lambda *side: graph._build_in(db, config, now, team, kin, False, history=True, snapshot=side)
        want = _would_write(db, made(*_from_messages(db, config, now), None), temps)
        have = _would_write(db, made(owner, None, gathered), temps)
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


def _from_messages(db, config, now):
    signals = graph._signals(db, (graph.parse_time(now) - dt.timedelta(days=graph.HORIZON_DAYS)).isoformat(), config)
    return fill.owner_of(db, config, own_addresses.evidence(config, signals)), signals


def _would_write(db, compared, temps):
    """{table: ({keys that go}, {key: row that comes or changes})}; the temporary tables go, the snapshot stays."""
    out = {table: (set(gone), {row[:publish.TABLES[table][0]]: row for row in (*there, *new)}) for table, (gone, there, new) in compared.items()}
    for table, gone, new in (('graph_events', 'SELECT node_id,event_id FROM temp.gone_graph_events', 'SELECT * FROM temp.new_graph_events'),
                             ('graph_history_events', 'SELECT node_id,event_id FROM temp.gone_history_events', 'SELECT * FROM temp.new_history_events')):
        out[table] = {tuple(r) for r in db.execute(gone)}, {tuple(r)[:2]: tuple(r) for r in db.execute(new)}
    setup.drop(db, [t for t in setup.temp_tables(db) if t not in temps])
    return out


def _differ(want, have):
    return len(want[0] ^ have[0]) + sum(1 for key in want[1].keys() | have[1].keys() if want[1].get(key) != have[1].get(key))
