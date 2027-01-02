"""Keeps the database and the local copies of it from growing without end.

Once a day, at a quiet hour (03:00-06:00 in the configured timezone, or the first chance after three days without a
run), the service:

- deletes sync history (`sync_activity`) older than 30 days, after adding it to per-source daily counts
  (`sync_daily`: syncs, failed, signals), which stay;
- keeps Do it tool calls, run evidence and the log of what prompts read of memory for good while `keep_experience` is
  on (the default, machine/runs/experience.py), at every security level; with it off, it:
- deletes the tool calls of preparations (`preparation_calls`) older than 90 days, except those of a run that hasn't
  ended and those of a card that is still open (not done or dismissed);
- clears the evidence a profile or learnings run read (`profile_runs.evidence`) 90 days after it ended (the run, its
  times and its result stay);
- deletes the log of what prompts read of memory (`memory_use`, ids and numbers only) older than 60 days;
- deletes The Machine's own record of runs (machine/runs/run_record.py: runs, attempts, inputs, turns) 60 days after a run started;
  either way a run in it with no ending after two days reads `unknown`;
- deletes a connected AI's activity detail (`ai_activity`, `ai_writes`) after 90 days; its content-free ledger lines
  (`ai_ledger`, machine/ai_access.py) stay;
- deletes a to-do session of our own engine (`runtime_items`, a working copy) 30 days after its last turn, once its
  to-do is closed; the working copy of a review a day after it;
- deletes procedures that wait for a learned skill's check (`learned_drafts`) after 7 days;
- compacts what it keeps, losslessly, once its run is done (compact_tick, never in the 01:30-03:30 window, paced and
  at most COMPACT_ROWS tool calls and PACK_RUNS runs a night): the bodies of tool calls older than 90 days whose run
  ended and whose to-do is closed are compressed in place (zlib, then sealed: message_seal.Sealer.seal_packed; only
  on a sealed database), and the inputs of such a run (run_record.pack) become one row. Every reader takes both forms
  and gets the same bytes back; the owner's deletes reach them as before. The first COMPACT_SOAK_DAYS after this
  release it only notes the date, so a quick rollback finds nothing compacted. `"compact_experience": false` turns
  it the other way: each night expands what was compacted, and `retention.py expand` does all of it at once, before
  going back to a release without compaction;
- gives the freed space back: the first time with one VACUUM, which also switches the database to incremental
  vacuuming, then each night `PRAGMA incremental_vacuum` in small steps. The VACUUM only runs when no review,
  preparation or profile run is going on, and deletes go in small batches, so the service keeps working meanwhile;
- rotates local copies of the database and of config.json (see rotate_backups);
- clears the work folders of Claude Code and Codex jobs nothing needs any more (machine/upkeep/agent_workspaces.py).
- removes the copies an OpenClaw update or going back left (machine/openclaw_update.py tidy) once it ended
  `openclaw_update_keep_days` ago (default 7); going back to the OpenClaw from before goes with them.

`python3 retention.py rotate-backups --data-dir <folder> [--dry-run]` runs the rotation on its own, for scripts that
make a copy before they change something. `python3 retention.py run --config <config.json> [--dry-run]` runs it all."""
from __future__ import annotations

import argparse
import contextlib
import datetime as dt
import json
import logging
import os
from pathlib import Path
import re
import sqlite3
import sys
import time

from machine import ai_access
from machine import change_log
from machine.runs import experience
from machine.skills import learned as learned_skills
from machine.learning import memory_use
from machine import message_seal
from machine.runs import preparation_state
from machine.runs import run_record
from machine.runs import run_stamp
from machine import todo_states
from machine.export import inventory
from machine.store import findings, runtime_items
import timeutil

LOG = logging.getLogger('personal-assistant')

SYNC_DAYS = 30
PREPARATION_DAYS = 90
PROFILE_EVIDENCE_DAYS = 90
BACKUP_ALL_DAYS = 7          # every local copy from the last 7 days stays
BACKUP_DAYS = 30             # then the newest copy of each database per day, up to 30 days; older ones go
KEEP_BEFORE = 3              # copies made before a change (an update, a port, a fix): the newest 3 of each kind
QUIET_HOURS = (3, 6)         # local time, from 03:00 until 06:00
OVERDUE_HOURS = 72           # a Machine that sleeps at night runs it at the first chance after this long
BATCH = 2000                 # rows per short write transaction
PAUSE = 0.05                 # between batches, so other writers get their turn
VACUUM_MAX_BYTES = 2 * 1024 ** 3   # a bigger database would hold the write lock too long for one VACUUM
INCREMENTAL_PAGES = 2000     # pages given back per step of the nightly incremental vacuum
CLOSED_CARDS = todo_states.CLOSED
COMPACT_FLAG = 'compact_experience'
COMPACT_DAYS = 90            # tool calls and runs older than this, ended, on a closed to-do, are compacted
COMPACT_MIN = 512            # bytes: a shorter sealed body stays as it is
COMPACT_ROWS = 5000          # tool calls compacted (or expanded) in one night at most; the rest the next night
PACK_RUNS = 2000             # runs whose inputs are packed (or unpacked) in one night at most
COMPACT_BATCH = 100          # rows or runs per short write transaction
COMPACT_SCAN = 1000          # tool calls looked at per query while picking a batch (only their first bytes and size)
COMPACT_SOAK_DAYS = 7        # after this code first ran: nothing is compacted before, so a rollback finds none
HEAVY = ((1, 30), (3, 30))   # local time: no compaction in this window (nightly setup timings run then)

SQLITE_HEADER = b'SQLite format 3\x00'
COMPANIONS = ('-wal', '-shm', '-journal')
# Older copies next to the database (events.sqlite.bak-20261020, events.sqlite.before-merge, events-before-port-….sqlite,
# events-pre-fix.db, …), by the one pattern the export shares; the copy message protection keeps while it switches
# (.before-protection) has its own life and is left alone.
COPY_NAME = inventory.COPY_NAME
OWN_COPIES = re.compile(r'\.before-protection')
# Folders of copies next to the database: backups/, backups-manual/, repair-backups/, deployment-backup/, …
BACKUP_FOLDER = inventory.BACKUP_FOLDER
# A copy made before a change: `before`/`pre` as a word of its name or of a folder it is in (events-before-release-…,
# events.sqlite.pre-fix-…, before-port-…/events.sqlite, backup-…-pre1909/config.json); not `prepared`, `preview`.
BEFORE_CHANGE = re.compile(r'(?:^|[-._/ ])(?:before|pre)(?=[-._ ]|\d)', re.I)
CONFIG_COPY = re.compile(r'config\b.*\.json$', re.I)  # config.json, config-before-….json
# Folders with rules of their own: work removal deletes its copies after 7 days; agents-md-backups holds no database.
OTHER_RULES = ('work-removal-backups', 'agents-md-backups')


def utc_now():
    return timeutil.clock()


def _iso(when):
    return when.astimezone(dt.timezone.utc).isoformat()


def _tables(db):
    return {r[0] for r in db.execute("SELECT name FROM sqlite_master WHERE type='table'")}


def initialize(db):
    db.executescript('''
      CREATE TABLE IF NOT EXISTS sync_daily(
        account_id TEXT NOT NULL,day TEXT NOT NULL,syncs INTEGER NOT NULL DEFAULT 0,failed INTEGER NOT NULL DEFAULT 0,
        signals INTEGER NOT NULL DEFAULT 0,PRIMARY KEY(account_id,day));
      CREATE TABLE IF NOT EXISTS retention_runs(at TEXT PRIMARY KEY,report TEXT NOT NULL);
    ''')


def _batches(connect, select, params, work, pause=PAUSE):
    """Runs `work(db, rowids)` on batches of the rows `select` finds, one short transaction each. Returns the count."""
    done = 0
    while True:
        with connect() as db:
            ids = [r[0] for r in db.execute(select + f' LIMIT {BATCH}', params)]
            if ids:
                work(db, json.dumps(ids))
        done += len(ids)
        if len(ids) < BATCH:
            return done
        time.sleep(pause)


def prune_sync(connect, now):
    """Sync history older than SYNC_DAYS goes; each day's counts per source stay in sync_daily first."""
    cutoff = _iso(now - dt.timedelta(days=SYNC_DAYS))

    def work(db, ids):
        db.execute('''INSERT INTO sync_daily(account_id,day,syncs,failed,signals)
                      SELECT account_id,substr(at,1,10),count(*),sum(status='failed'),coalesce(sum(signals),0)
                      FROM sync_activity WHERE rowid IN (SELECT value FROM json_each(?)) GROUP BY 1,2
                      ON CONFLICT(account_id,day) DO UPDATE SET syncs=syncs+excluded.syncs,
                      failed=failed+excluded.failed,signals=signals+excluded.signals''', (ids,))
        db.execute('DELETE FROM sync_activity WHERE rowid IN (SELECT value FROM json_each(?))', (ids,))
    return _batches(connect, 'SELECT rowid FROM sync_activity WHERE at<?', (cutoff,), work)


def _prune_days(connect, config, default):
    """Days a Do it run's tool calls, a run's evidence and memory use are kept, or None for good (machine/runs/experience.py)."""
    with connect() as db:
        return experience.prune_days(db, config, default)


def prune_preparations(connect, now, days=PREPARATION_DAYS):
    """Tool calls of preparations older than `days` go, unless their run is still going or their card is still open."""
    cutoff = _iso(now - dt.timedelta(days=days))
    with connect() as db:
        if not {'preparation_calls', 'preparation_runs'} <= _tables(db):
            return 0
    return _batches(connect, 'SELECT c.rowid FROM preparation_calls c WHERE ' + OLD_CALLS, (cutoff, cutoff),
                    lambda db, ids: db.execute('DELETE FROM preparation_calls WHERE rowid IN (SELECT value FROM json_each(?))', (ids,)))


_CLOSED = ','.join(f"'{s}'" for s in CLOSED_CARDS)
# Tool calls (c) that started before a cutoff (the first ?) whose run ended before it (the second ?) and whose to-do
# is closed: what prune_preparations deletes with keep_experience off, and what compaction compresses with it on.
OLD_CALLS = f'''c.started_at<?
    AND NOT EXISTS(SELECT 1 FROM preparation_runs r WHERE (r.job_id=c.job_id OR r.session_job_id=c.job_id)
                   AND (r.finished_at IS NULL OR r.finished_at>=?))
    AND NOT EXISTS(SELECT 1 FROM preparations p WHERE (p.job_id=c.job_id OR p.session_job_id=c.job_id)
                   AND p.status IN ('starting','running'))
    AND NOT EXISTS(SELECT 1 FROM preparation_runs r JOIN suggestions s ON s.id=r.suggestion_id
                   WHERE (r.job_id=c.job_id OR r.session_job_id=c.job_id) AND s.status NOT IN ({_CLOSED}))
    AND NOT EXISTS(SELECT 1 FROM preparations p JOIN suggestions s ON s.id=p.suggestion_id
                   WHERE (p.job_id=c.job_id OR p.session_job_id=c.job_id) AND s.status NOT IN ({_CLOSED}))'''


def prune_profile_evidence(connect, now, days=PROFILE_EVIDENCE_DAYS):
    """What a profile or learnings run read is cleared `days` after it ended; the run stays."""
    cutoff = _iso(now - dt.timedelta(days=days))
    with connect() as db:
        if 'evidence' not in {r[1] for r in db.execute('PRAGMA table_info(profile_runs)')}:
            return 0
    return _batches(connect, "SELECT rowid FROM profile_runs WHERE evidence IS NOT NULL AND finished_at IS NOT NULL AND finished_at<? "
                             "AND status NOT IN ('starting','running','recovering')", (cutoff,),
                    lambda db, ids: db.execute('UPDATE profile_runs SET evidence=NULL WHERE rowid IN (SELECT value FROM json_each(?))', (ids,)))


def clear_evidence(db, rowids=None):
    """An owner's delete reaches run evidence (machine/runs/experience.py): these runs', or with None every run's that isn't going
    (the run, its times and its result stay). Returns how many."""
    if 'evidence' not in {r[1] for r in db.execute('PRAGMA table_info(profile_runs)')}:
        return 0
    if rowids is None:
        return db.execute("UPDATE profile_runs SET evidence=NULL WHERE evidence IS NOT NULL "
                          "AND status NOT IN ('starting','running','recovering')").rowcount
    return db.execute('UPDATE profile_runs SET evidence=NULL WHERE rowid IN (SELECT value FROM json_each(?))', (json.dumps(sorted(rowids)),)).rowcount


def compact(connect, now, config=None, cap_rows=COMPACT_ROWS, cap_runs=PACK_RUNS):
    """Old run detail compacted in place, losslessly (see the module's docstring): tool call bodies compressed, a run's
    inputs packed into one row. With compact_experience off, the other way: what was compacted is expanded again.
    Returns {'calls': values changed, 'runs': runs changed}, each bounded by its cap."""
    on = (config or {}).get(COMPACT_FLAG, True) is not False
    cutoff = _iso(now - dt.timedelta(days=COMPACT_DAYS))
    report = {}
    with connect() as db:
        tables = _tables(db)
    if {'preparation_calls', 'preparation_runs'} <= tables:
        if on:  # sealed bodies (MAGIC) of at least COMPACT_MIN bytes; compact_calls checks each one again
            find = lambda db, after, limit: _calls(db, after, limit, OLD_CALLS, (cutoff, cutoff),
                                                   lambda head, size: head == message_seal.MAGIC and size >= COMPACT_MIN)
            work = lambda db, ids: preparation_state.compact_calls(db, json.dumps(ids), COMPACT_MIN)
        else:
            find = lambda db, after, limit: _calls(db, after, limit, '1', (), lambda head, size: head == message_seal.PACKED_MAGIC)
            work = lambda db, ids: preparation_state.expand_calls(db, json.dumps(ids))
        report['calls'] = _paced(connect, find, work, cap_rows)
    if 'run_inputs' in tables:
        if on:
            find = lambda db, after, limit: run_record.packable(db, cutoff, CLOSED_CARDS, after or '', limit)
            work = lambda db, ids: sum(1 for run in ids if run_record.pack(db, run))
        else:
            find = lambda db, after, limit: run_record.packed_runs(db, after or '', limit)
            work = lambda db, ids: run_record.unpack(db, ids) and len(ids)  # runs, not rows
        report['runs'] = _paced(connect, find, work, cap_runs)
    return report


def _calls(db, after, limit, where, params, pick):
    """Up to `limit` tool call rowids after `after`, in order, matching `where`, with a body whose first bytes and size
    pass `pick(head, size)`. The heads are compared here, not in SQL: SQL never compares a sealed text
    (tests/test_message_seal.py)."""
    cursor = db.cursor()
    cursor.row_factory = None  # the raw heads, not opened
    width = len(message_seal.MAGIC)
    sql = (f'SELECT c.rowid,substr(c.params,1,{width}),length(c.params),substr(c.result,1,{width}),length(c.result) '
           f'FROM preparation_calls c WHERE c.rowid>? AND {where} ORDER BY c.rowid LIMIT ?')
    found, after = [], after or 0
    while True:
        rows = cursor.execute(sql, (after, *params, COMPACT_SCAN)).fetchall()
        for rowid, head, size, other, other_size in rows:
            if pick(head, size) or pick(other, other_size):
                found.append(rowid)
                if len(found) >= limit:
                    return found
        if len(rows) < COMPACT_SCAN:
            return found
        after = rows[-1][0]


def _paced(connect, find, work, cap):
    """`work(db, ids)` on what `find(db, after, limit)` returns (keys in order, after the last batch's), COMPACT_BATCH
    at a time, each in a short transaction with a pause between, at most `cap` in all. Returns what work counted."""
    seen = changed = 0
    after = None
    while seen < cap:
        with connect() as db:
            ids = find(db, after, min(COMPACT_BATCH, cap - seen))
            if ids:
                changed += work(db, ids)
        seen += len(ids)
        if len(ids) < COMPACT_BATCH:
            break
        after = ids[-1]
        time.sleep(PAUSE)
    return changed


def heavy(now, zone):
    """Whether it is the 01:30-03:30 window (HEAVY) in local time, when compaction waits."""
    local = now.astimezone(zone)
    return HEAVY[0] <= (local.hour, local.minute) < HEAVY[1]


def soaked(connect, now):
    """Whether compaction may run: COMPACT_SOAK_DAYS have passed since a night's report first said anything of it."""
    with connect() as db:
        first = db.execute("SELECT min(at) FROM retention_runs WHERE instr(report,'\"compaction\"')").fetchone()[0]
    return bool(first) and now - dt.datetime.fromisoformat(first) >= dt.timedelta(days=COMPACT_SOAK_DAYS)


def compact_tick(connect, now, zone, config=None):
    """After tonight's run (the service checks every ten minutes): compaction once, in its report, outside the HEAVY
    window. A run in the last 20 hours whose report has no `compaction` yet gets it. Returns what it did, or None."""
    with connect() as db:
        if 'retention_runs' not in _tables(db):
            return None
        row = db.execute('SELECT at,report FROM retention_runs WHERE report!=? ORDER BY at DESC LIMIT 1', (WAITING,)).fetchone()
    if not row or now - dt.datetime.fromisoformat(row[0]) >= dt.timedelta(hours=20) or heavy(now, zone):
        return None
    report = json.loads(row[1])
    if 'compaction' in report:
        return None
    on = (config or {}).get(COMPACT_FLAG, True) is not False
    try:
        done = compact(connect, now, config) if soaked(connect, now) or not on else 'soak'
    except sqlite3.Error as error:  # tried again tomorrow
        done = {'failed': type(error).__name__}
    with connect() as db:
        db.execute('UPDATE retention_runs SET report=? WHERE at=?', (json.dumps({**report, 'compaction': done}), row[0]))
    return done


def give_back_space(connect, database, busy=None):
    """Free pages go back to the file system. The first time a VACUUM (which also turns on incremental vacuuming), only
    when nothing runs and the database isn't huge; after that small incremental steps. Returns what it did."""
    with connect() as db:
        mode = db.execute('PRAGMA auto_vacuum').fetchone()[0]
        free = db.execute('PRAGMA freelist_count').fetchone()[0]
        pages = db.execute('PRAGMA page_count').fetchone()[0]
        size = pages * db.execute('PRAGMA page_size').fetchone()[0]
        if mode != 2:
            if busy is None:
                from machine import message_seal
                busy = message_seal.work_running(database)
            if busy != 0:
                return {'vacuum': 'skipped', 'reason': 'work is running'}
            if size > VACUUM_MAX_BYTES:
                return {'vacuum': 'skipped', 'reason': 'database too large for one VACUUM'}
            db.isolation_level = None
            db.execute('PRAGMA auto_vacuum=INCREMENTAL')
            db.execute('VACUUM')  # in WAL mode readers keep reading; writers wait (their busy timeout) for a few seconds
            with contextlib.suppress(sqlite3.Error):
                db.execute('PRAGMA wal_checkpoint(TRUNCATE)')
            return {'vacuum': 'full', 'free_pages': free}
        given = 0
        db.isolation_level = None
        while free > 0:
            step = min(free, INCREMENTAL_PAGES)
            db.execute(f'PRAGMA incremental_vacuum({step})').fetchall()
            given += step
            left = db.execute('PRAGMA freelist_count').fetchone()[0]
            if left >= free:
                break
            free = left
            time.sleep(PAUSE)
        with contextlib.suppress(sqlite3.Error):
            db.execute('PRAGMA wal_checkpoint(TRUNCATE)')
        return {'vacuum': 'incremental', 'free_pages': given}


def _is_sqlite(path):
    try:
        with open(path, 'rb') as handle:
            return handle.read(16) == SQLITE_HEADER
    except OSError:
        return False


def _which_database(path):
    """Which database a copy is of, so each one keeps its own copy per day: 'events' for the main database (it has
    events and suggestions), else the first word of its name."""
    try:
        uri = 'file:' + str(path).replace('?', '%3f').replace('#', '%23') + '?mode=ro&immutable=1'
        with contextlib.closing(sqlite3.connect(uri, uri=True, timeout=1)) as db:
            if {'events', 'suggestions'} <= _tables(db):
                return 'events'
    except sqlite3.Error:
        pass
    match = re.match(r'[A-Za-z]+', path.name)
    return match[0].lower() if match else path.name


def before_change(path, data_dir):
    """Whether a copy was made before a change, by its name or the folders it is in (BEFORE_CHANGE)."""
    return bool(BEFORE_CHANGE.search(Path(path).relative_to(data_dir).as_posix()))


def backup_copies(data_dir, live=(), configs=False):
    """Every local copy of a database the rotation looks after: SQLite files named as a copy next to the database,
    and SQLite files anywhere in a backup folder next to it. Live databases and their companions never count.
    `configs`: also config.json copies made before a change in a backup folder (they go by KEEP_BEFORE only)."""
    data_dir = Path(data_dir).expanduser()
    keep = {Path(p).expanduser().resolve() for p in live}
    found = []
    if not data_dir.is_dir():
        return found

    def take(path, folder=False):
        if path.is_symlink() or not path.is_file() or path.name.endswith(COMPANIONS) or path.resolve() in keep:
            return
        if _is_sqlite(path) or (configs and folder and CONFIG_COPY.match(path.name) and before_change(path, data_dir)):
            found.append(path)

    for item in sorted(data_dir.iterdir()):
        if item.name.startswith('.') or item.is_symlink():
            continue
        if item.is_file() and COPY_NAME.search(item.name) and not OWN_COPIES.search(item.name):
            take(item)
        elif item.is_dir() and BACKUP_FOLDER.search(item.name) and item.name not in OTHER_RULES:
            for folder, dirs, files in os.walk(item):
                dirs[:] = sorted(d for d in dirs if not d.startswith('.') and d not in OTHER_RULES
                                 and not os.path.islink(os.path.join(folder, d)))
                for name in sorted(files):
                    take(Path(folder) / name, folder=True)
    return found


def _kind(path):
    """Which kind of copy for KEEP_BEFORE: 'config', or the database it is a copy of."""
    return 'config' if CONFIG_COPY.match(path.name) and not _is_sqlite(path) else _which_database(path)


def rotate_backups(data_dir, now=None, live=(), dry_run=False, local_tz=None):
    """Copies made before a change (BEFORE_CHANGE): the newest KEEP_BEFORE of each kind (each database, config.json)
    stay, whatever their age, and the others go. Other copies: every one from the last 7 days stays; from 7 to 30
    days old, the newest copy of each database per day (in local time); anything older than 30 days goes. A copy's age
    is its file's modification time. Its -wal, -shm and -journal files go with it. Only SQLite files and config.json
    copies made before a change are removed: notes and other files copied beside them stay."""
    now = now or utc_now()
    zone = local_tz or timeutil.clock(None).astimezone().tzinfo
    data_dir = Path(data_dir).expanduser()
    copies = []
    for path in backup_copies(data_dir, live, configs=True):
        try:
            stamp = dt.datetime.fromtimestamp(path.stat().st_mtime, dt.timezone.utc)
        except OSError:
            continue
        copies.append((stamp, path))
    copies.sort(reverse=True)  # newest first
    newest_of_day, before, gone, kept, freed = set(), {}, [], 0, 0
    for stamp, path in copies:
        age = now - stamp
        if before_change(path, data_dir):
            kind = _kind(path)
            before[kind] = before.get(kind, 0) + 1
            if before[kind] <= KEEP_BEFORE:
                kept += 1
                continue
        elif age <= dt.timedelta(days=BACKUP_ALL_DAYS):
            kept += 1
            continue
        elif age <= dt.timedelta(days=BACKUP_DAYS):
            key = (_which_database(path), stamp.astimezone(zone).date())
            if key not in newest_of_day:
                newest_of_day.add(key)
                kept += 1
                continue
        for item in [path] + [path.with_name(path.name + end) for end in COMPANIONS]:
            with contextlib.suppress(OSError):
                if item.is_file() and not item.is_symlink():
                    freed += item.stat().st_size
                    if not dry_run:
                        item.unlink()
        gone.append(str(path.relative_to(data_dir)))
        if not dry_run:  # folders the rotation emptied go too, never the backup folder itself
            folder = path.parent
            while folder != data_dir and folder.parent != data_dir:
                try:
                    folder.rmdir()
                except OSError:
                    break
                folder = folder.parent
    return {'kept': kept, 'removed': len(gone), 'freed_bytes': freed, 'removed_files': gone, 'dry_run': dry_run}


def quiet(now, zone, last_at):
    """Whether tonight's run is due: once a day at the quiet hour, or at once after OVERDUE_HOURS without one."""
    last = dt.datetime.fromisoformat(last_at) if last_at else None
    if last and now - last < dt.timedelta(hours=20):
        return False
    if last and now - last >= dt.timedelta(hours=OVERDUE_HOURS):
        return True
    return QUIET_HOURS[0] <= now.astimezone(zone).hour < QUIET_HOURS[1]


WAITING = json.dumps({'waiting': True})


def last_run(connect):
    """(last real run, first check) as ISO times, None where there is none."""
    with connect() as db:
        if 'retention_runs' not in _tables(db):
            return None, None
        row = db.execute('SELECT max(CASE WHEN report!=? THEN at END),min(at) FROM retention_runs', (WAITING,)).fetchone()
        return row[0], row[1]


def due(connect, now, zone):
    """quiet() with the last run from the database. The first check ever only notes the time, so a Machine that is
    never on at night still gets its first run OVERDUE_HOURS later, and none starts in the middle of the day right
    after an update."""
    last, first = last_run(connect)
    if first is None:
        with connect() as db:
            initialize(db)
            db.execute('INSERT OR IGNORE INTO retention_runs VALUES(?,?)', (_iso(now), WAITING))
        first = _iso(now)
    if last is None:
        return (QUIET_HOURS[0] <= now.astimezone(zone).hour < QUIET_HOURS[1]
                or now - dt.datetime.fromisoformat(first) >= dt.timedelta(hours=OVERDUE_HOURS))
    return quiet(now, zone, last)


def run(connect, database, now=None, live=(), rotate=True, busy=None, local_tz=None, config=None):
    """Tonight's retention: old log rows go, the space goes back, local copies rotate. Returns the report. config: the
    service's, for keep_experience (machine/runs/experience.py); a store kept for good reports 'kept'."""
    now = now or utc_now()
    with connect() as db:
        initialize(db)
    report = {'sync_activity': prune_sync(connect, now)}
    for name, prune, default in (('preparation_calls', prune_preparations, PREPARATION_DAYS),
                                 ('profile_evidence', prune_profile_evidence, PROFILE_EVIDENCE_DAYS)):
        days = _prune_days(connect, config, default)
        report[name] = 'kept' if days is None else prune(connect, now, days)
    try:  # what prompts read of what was learned: ids and numbers, kept for good or memory_use.KEEP_DAYS
        days = _prune_days(connect, config, memory_use.KEEP_DAYS)
        report['memory_use'] = 'kept' if days is None else memory_use.prune(connect, now, days)
    except sqlite3.Error as error:  # tried again tomorrow
        report['memory_use'] = {'failed': type(error).__name__}
    try:  # The Machine's own record of runs (machine/runs/run_record.py): kept for good, or its days; a run that never ended reads unknown
        report['run_record'] = run_record.nightly(connect, now, _prune_days(connect, config, run_record.KEEP_DAYS))
        report['prompt_parts'] = run_stamp.nightly(connect)  # a fixed prompt text no run names any more (machine/runs/run_stamp.py)
    except sqlite3.Error as error:  # tried again tomorrow
        report['run_record'] = {'failed': type(error).__name__}
    try:  # sessions of our own engine, runtime_items.KEEP_DAYS after a closed to-do's last turn (the run's record stays)
        report['runtime_items'] = runtime_items.prune(connect, now, CLOSED_CARDS)
    except sqlite3.Error as error:  # tried again tomorrow
        report['runtime_items'] = {'failed': type(error).__name__}
    try:  # what a to-do, note, promise, skill or project was before, once that record is gone (machine/change_log.py)
        with connect() as db:
            report['changes'] = change_log.prune(db)
    except sqlite3.Error as error:  # tried again tomorrow
        report['changes'] = {'failed': type(error).__name__}
    try:  # a connected AI's activity detail, 90 days (ai_access.KEEP_DAYS); its content-free ledger lines stay
        with connect() as db:
            report['ai_activity'] = ai_access.prune(db, now)
    except sqlite3.Error as error:  # tried again tomorrow
        report['ai_activity'] = {'failed': type(error).__name__}
    try:  # what the proactive work found, and the noes it remembers (machine/store/findings.py)
        with connect() as db:
            findings.prune(db)
    except sqlite3.Error as error:  # tried again tomorrow
        report['findings'] = {'failed': type(error).__name__}
    try:  # procedures that wait for a learned skill's check, a few days at most
        report['learned_drafts'] = learned_skills.prune(connect, now)
    except sqlite3.Error as error:  # tried again tomorrow
        report['learned_drafts'] = {'failed': type(error).__name__}
    try:  # Work or Personal on rows written before they were stamped, a few batches a night (machine/store/row_sides.py)
        from machine.store import row_sides
        report['row_sides'] = row_sides.backfill(connect, (config or {}).get('accounts'))
    except sqlite3.Error as error:  # tried again tomorrow
        report['row_sides'] = {'failed': type(error).__name__}
    try:
        report['space'] = give_back_space(connect, database, busy)
    except sqlite3.Error as error:  # tried again tomorrow
        report['space'] = {'vacuum': 'failed', 'reason': type(error).__name__}
    if rotate:
        rotated = rotate_backups(Path(database).expanduser().parent, now, live=[database, *live], local_tz=local_tz)
        report['backups'] = {k: v for k, v in rotated.items() if k != 'removed_files'}
    from machine.upkeep import agent_workspaces
    try:
        cleared = agent_workspaces.prune(connect, Path(database).expanduser().parent / 'agent-jobs', now)
        report['agent_workspaces'] = {'cleared': len(cleared['cleared']), 'freed_bytes': cleared['freed_bytes']}
    except (OSError, sqlite3.Error) as error:  # tried again tomorrow
        report['agent_workspaces'] = {'failed': type(error).__name__}
    from machine import openclaw_update
    try:  # the copies an OpenClaw update or back left, once it ended `openclaw_update_keep_days` ago
        days = (config or {}).get('openclaw_update_keep_days', openclaw_update.KEEP_DAYS)
        report['openclaw_update'] = openclaw_update.tidy(days if isinstance(days, int) and days >= 0 else openclaw_update.KEEP_DAYS)
    except OSError as error:  # tried again tomorrow
        report['openclaw_update'] = {'failed': type(error).__name__}
    with connect() as db:
        db.execute('INSERT OR REPLACE INTO retention_runs VALUES(?,?)', (_iso(now), json.dumps(report)))
        db.execute('DELETE FROM retention_runs WHERE at<?', (_iso(now - dt.timedelta(days=BACKUP_DAYS)),))
    return report


def main(argv=None):
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    sub = parser.add_subparsers(dest='command', required=True)
    rotate = sub.add_parser('rotate-backups', help='rotate local copies of the database')
    rotate.add_argument('--data-dir', default='~/.local/share/personal-assistant')
    rotate.add_argument('--dry-run', action='store_true')
    rotate.add_argument('--list', action='store_true', help='also list what goes')
    every = sub.add_parser('run', help='prune old log rows, give space back and rotate copies, now')
    every.add_argument('--config', default='~/.local/share/personal-assistant/config.json')
    expand = sub.add_parser('expand', help='expand everything compaction compacted (before going back to a release without it)')
    expand.add_argument('--config', default='~/.local/share/personal-assistant/config.json')
    args = parser.parse_args(argv)
    if args.command == 'rotate-backups':
        data_dir = Path(args.data_dir).expanduser()
        live = []
        config = data_dir / 'config.json'
        with contextlib.suppress(OSError, ValueError):
            live.append(json.loads(config.read_text())['database'])
        live += [data_dir / 'events.sqlite', data_dir / 'assistant.sqlite']
        result = rotate_backups(data_dir, live=live, dry_run=args.dry_run)
        if not args.list:
            result.pop('removed_files')
        print(json.dumps(result, indent=1))
        return 0
    config = json.loads(Path(args.config).expanduser().read_text())
    database = str(Path(config['database']).expanduser())
    sys.path.insert(0, str(Path(__file__).resolve().parent))
    from machine.main import Store  # the service's own connection: sealed columns stay sealed
    store = Store(database)
    if args.command == 'expand':  # all of it, in the same paced batches
        print(json.dumps(compact(store.connect, utc_now(), {**config, COMPACT_FLAG: False}, cap_rows=10 ** 12, cap_runs=10 ** 12), indent=1))
        return 0
    zone = timeutil.zone(config.get('timezone') or 'Europe/Amsterdam')
    print(json.dumps(run(store.connect, database, local_tz=zone, config=config), indent=1))
    return 0


if __name__ == '__main__':
    sys.exit(main())
