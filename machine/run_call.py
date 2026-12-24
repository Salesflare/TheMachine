"""Which run a write is in: the run the plugin names on a call, and the stamp (run id, attempt) of what is written during it
(machine/runs/run_stamp.py has the rest of the stamps)."""
from __future__ import annotations

import contextlib
import contextvars
import re
import sqlite3

LAYER = 0  # the run of the current call, read from the runs tables (a leaf)

RUN = re.compile(r'[A-Za-z0-9_.:-]{1,80}')
REVIEW_PREFIX = 'agent:main:assistant-review-signals-'  # machine/store/review.py REVIEW_SESSION_PREFIX
# Sessions named after their own run: a signal review's, and a profile, learning or skills turn's (profile_runs: its
# run id is the job id, machine/app/profile.py). A to-do's run has a session of its own; the plugin names its run.
OWN_SESSION_PREFIXES = (REVIEW_PREFIX, 'agent:main:assistant-review-profile-', 'agent:main:assistant-review-skills-')

STAMP_COLUMNS = ('run_id TEXT', 'run_attempt INTEGER')  # on each table whose rows the AI writes (columns)
# The tables that carry them (columns): a new one is added here, so no table name from a caller reaches the SQL
STAMPED_TABLES = ('facts', 'promises', 'person_roles', 'person_orgs', 'graph_relations', 'person_summaries', 'skills',
                  'whatsapp_photos', 'whatsapp_voice_notes')
_COLUMN_SQL = {table: (f'PRAGMA table_info("{table}")',
                       tuple((column.split()[0], f'ALTER TABLE "{table}" ADD COLUMN {column}') for column in STAMP_COLUMNS))
               for table in STAMPED_TABLES}

_CALL = contextvars.ContextVar('run_stamp_call', default=None)


@contextlib.contextmanager
def bound(args):
    """For one action call from the Gateway: its session and run as the plugin set them (`_session`, `_run`), taken
    out of args so no action sees them. Anything else binds nothing."""
    call = None
    if isinstance(args, dict):
        session, run = args.pop('_session', None), args.pop('_run', None)
        session = session if isinstance(session, str) and len(session) <= 200 else None
        run = run if isinstance(run, str) and RUN.fullmatch(run) else None
        call = (session, run) if session or run else None
    token = _CALL.set(call)
    try:
        yield call
    finally:
        _CALL.reset(token)


def _known(db, run_id):
    for sql in ('SELECT 1 FROM runs WHERE id=?', 'SELECT 1 FROM review_runs WHERE run_id=?', 'SELECT 1 FROM preparation_runs WHERE job_id=?',
                'SELECT 1 FROM profile_runs WHERE run_id=?'):
        try:
            if db.execute(sql, (run_id,)).fetchone():
                return True
        except sqlite3.OperationalError:  # a bare database without that table
            continue
    return False


def current(db):
    """The run the bound call belongs to, when this Machine started it; else None."""
    call = _CALL.get()
    if not call:
        return None
    session, run = call
    named = next((p for p in OWN_SESSION_PREFIXES if session and session.startswith(p)), None)
    if named:
        run = session[len(named):]  # every turn in such a session works for the run it names (review.service_run, profile_step)
    return run if run and RUN.fullmatch(run) and _known(db, run) else None


def stamp(db, run_id=None):
    """(run id, attempt) for a row written now: run_id, or the bound call's run. The attempt is the newest try the
    record knows of that run, None when the record has none (own_transcript off, or a run it never saw)."""
    run_id = str(run_id) if run_id else current(db)
    if not run_id:
        return None, None
    try:
        row = db.execute('SELECT max(attempt) FROM run_attempts WHERE run_id=?', (run_id,)).fetchone()
    except sqlite3.OperationalError:
        row = None
    return run_id, (row[0] if row else None)


def columns(db, *tables):
    """The stamp columns (run_id, run_attempt) on tables whose rows the AI writes, added once; old rows stay NULL. A
    table that isn't there is skipped. Its owner fills them as it writes a row (stamp). Only the tables in
    STAMPED_TABLES: the statements are fixed text built from that list, never from the caller's string."""
    for table in tables:
        try:
            info, adds = _COLUMN_SQL[table]
        except (KeyError, TypeError):
            raise ValueError(repr(table)) from None  # not in STAMPED_TABLES
        have = {r[1] for r in db.execute(info)}
        for name, sql in adds:
            if have and name not in have:
                db.execute(sql)
