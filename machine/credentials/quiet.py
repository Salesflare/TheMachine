"""When OpenClaw may be paused for a moment (a take-over, a hand-back, a rotation's copy): never while work runs on it.

Pausing OpenClaw stops its Gateway for a few seconds. Any time of day is fine, but never while a to-do run, a review or
a chat turn is under way: those would be cut off. `busy(config)` says why not now, or None when it is a quiet moment.
The slow check goes first and OpenClaw's own last, so the gap between the last look and the stop stays small
(Side.pause stops right after it):

- The app's own work, from the app's own gate: `assistant busy --json` (cli.py cmd_busy, action_runs.active_work: agent
  jobs, sends, confirmed steps and preparations, which are also each to-do's chat turns), the same check the port and
  update scripts use before a restart. An agent job it lists always counts: it already left out jobs whose worker is
  gone (agent_jobs.working: the heartbeat file, not the row's age, as a turn may run up to RUN_MAX). Of the sends,
  steps and preparations, only rows updated in the last APP_STALE count. A failure or timeout of that check counts as
  busy (fails closed).
- A recording the owner started (watch, phone, desktop) that sent a piece in the last RECORDING_QUIET seconds: the app
  touches a mark beside its database (recording_mark), as its pieces are only in its memory until the end.
- A review of new signals that runs (review_runs starting, running or recovering, updated in the last REVIEW_STALE).
- OpenClaw's own turns (the owner's chat on Telegram or the dashboard, its jobs), from its shared database read-only:
  a session that changed in the last SESSION_QUIET seconds, or a task run not ended that moved in the last TASK_STALE.
  An OpenClaw that keeps sessions as files instead: a transcript written in the last SESSION_QUIET seconds. With
  neither found (a state folder this can't see), it counts as busy: unknown is never quiet.

Stale rows (a run whose process died without ending it) stop counting after APP_STALE, REVIEW_STALE or TASK_STALE (an
agent job once its heartbeat stops), so
a leftover never holds a rotation back for good. A copy OpenClaw needs before its own ends is not held back by any of
it for long: broker.COPY_FORCE (Side.pause's `wait`)."""
from __future__ import annotations

import json
import os
import sqlite3
import subprocess
import sys
import time
from pathlib import Path

from machine.credentials.openclaw_side import state_dir

ROOT = Path(__file__).resolve().parents[2]
SESSION_QUIET = 300          # seconds without a change in any OpenClaw session before a pause
RECORDING_QUIET = 600        # seconds without a new piece before a recording no longer counts
TASK_STALE = 30 * 60         # an OpenClaw task run that has not moved for this long no longer counts
REVIEW_STALE = '-2 hours'    # a review row not updated for this long no longer counts (SQLite modifier)
APP_STALE = '-3 hours'       # a send, step or preparation not updated for this long no longer counts (SQLite modifier)
BUSY_SECONDS = 60            # the app's busy check gets this long; then it counts as busy
DONE = ('succeeded', 'failed', 'cancelled', 'canceled', 'timed_out', 'lost', 'error', 'completed')
LIVE_BY_HEARTBEAT = ('agent_jobs',)  # cmd_busy lists only those whose worker is alive: always busy, never aged out
APP_TABLES = (('action_jobs', 'id'), ('preparations', 'job_id'))  # cmd_busy's lists aged out by row, with their key


def _read(config):
    path = (config or {}).get('database')
    if not path or not Path(path).expanduser().exists():
        return None
    return sqlite3.connect(f'file:{Path(path).expanduser()}?mode=ro', uri=True, timeout=10)


def _fresh_app_work(config, found):
    """Whether `assistant busy` listed live work: any agent job (its worker is alive), or a send, step or preparation
    that moved in the last APP_STALE. True when that can't be told (also for a kind of work this does not know)."""
    known = {'busy', *(table for table, _ in APP_TABLES)}
    if any(rows for name, rows in found.items() if name not in known):  # agent jobs, and kinds this doesn't know
        return True
    try:
        db = _read(config)
        if db is None:
            return True
        try:
            for table, key in APP_TABLES:
                ids = [str(row.get('id')) for row in found.get(table) or [] if isinstance(row, dict)]
                if ids and db.execute(f'SELECT 1 FROM {table} WHERE {key} IN ({",".join("?" for _ in ids)}) '
                                      "AND julianday(updated_at) > julianday('now', ?) LIMIT 1", (*ids, APP_STALE)).fetchone():
                    return True
        finally:
            db.close()
    except sqlite3.Error:
        return True
    return False


def app_busy(config, run=subprocess.run):
    """'work_running' while the app's own work runs (cli.py busy exits 3, a row that moved lately), 'unknown' when that
    can't be told."""
    command = [sys.executable, str(ROOT / 'cli.py')]
    if (config or {}).get('_config_path'):
        command += ['--config', str(config['_config_path'])]
    try:
        result = run([*command, 'busy', '--json'], capture_output=True, text=True, timeout=BUSY_SECONDS, cwd=str(ROOT))
    except Exception:  # noqa: BLE001 - fail closed
        return 'unknown'
    if result.returncode == 0:
        return None
    if result.returncode != 3:
        return 'unknown'
    try:
        found = json.loads(result.stdout or '')
    except ValueError:
        return 'work_running'
    return 'work_running' if not isinstance(found, dict) or _fresh_app_work(config, found) else None


def recording_mark(config):
    """The empty file whose time says when a recording last sent a piece (machine/app/wear.py), or None."""
    path = (config or {}).get('database')
    return Path(path).expanduser().parent / 'recording-now' if path else None


def recording_busy(config, now=time.time):
    """'recording' while one goes on; None otherwise."""
    mark = recording_mark(config)
    try:
        return 'recording' if mark and mark.stat().st_mtime > now() - RECORDING_QUIET else None
    except FileNotFoundError:
        return None
    except OSError:
        return 'unknown'


def review_busy(config):
    """'review_running' while a review of new signals runs; None otherwise (also with no database or table yet)."""
    try:
        db = _read(config)
        if db is None:
            return None
        try:
            row = db.execute("SELECT 1 FROM review_runs WHERE status IN ('starting','running','recovering') "
                             "AND julianday(updated_at) > julianday('now', ?) LIMIT 1", (REVIEW_STALE,)).fetchone()
        finally:
            db.close()
    except sqlite3.OperationalError as error:
        return None if 'no such table' in str(error) else 'unknown'
    except sqlite3.Error:
        return 'unknown'
    return 'review_running' if row else None


def openclaw_busy(config, now=time.time):
    """'chat_turn' or 'task_run' while OpenClaw works on something, 'unknown' when that can't be told."""
    base = state_dir(config)
    shared = (config or {}).get('openclaw_state')
    path = Path(shared).expanduser() if shared else base / 'state' / 'openclaw.sqlite'
    now_ms = int(now() * 1000)
    if path.exists():
        try:
            db = sqlite3.connect(f'file:{path}?mode=ro', uri=True, timeout=10)
            try:
                tables = {r[0] for r in db.execute("SELECT name FROM sqlite_master WHERE type='table'")}
                if 'session_state_heads' in tables:
                    last = db.execute('SELECT max(updated_at) FROM session_state_heads').fetchone()[0]
                    if isinstance(last, (int, float)) and last > now_ms - SESSION_QUIET * 1000:
                        return 'chat_turn'
                if 'task_runs' in tables:
                    marks = ','.join('?' for _ in DONE)
                    running = db.execute(
                        f'SELECT 1 FROM task_runs WHERE ended_at IS NULL AND status NOT IN ({marks}) '
                        'AND coalesce(last_event_at, started_at, created_at) > ? LIMIT 1',
                        (*DONE, now_ms - TASK_STALE * 1000)).fetchone()
                    if running:
                        return 'task_run'
                if 'session_state_heads' in tables:
                    return None
            finally:
                db.close()
        except sqlite3.Error:
            return 'unknown'
    # an OpenClaw that keeps its sessions as files
    agents = base / 'agents'
    if not agents.is_dir():
        return 'unknown'  # no sessions found anywhere: this is not seeing OpenClaw, so not a quiet moment
    for transcript in agents.glob('*/sessions/*.jsonl'):
        try:
            if transcript.stat().st_mtime > now() - SESSION_QUIET:
                return 'chat_turn'
        except OSError:
            continue
    return None


def busy(config, run=subprocess.run, now=time.time):
    """Why OpenClaw must not be paused now ('recording', 'work_running', 'review_running', 'chat_turn', 'task_run',
    'unknown'), or
    None at a quiet moment. The slow check first, OpenClaw's own last: Side.pause stops right after it."""
    return recording_busy(config, now) or app_busy(config, run) or review_busy(config) or openclaw_busy(config, now)


def checker(config):
    """busy() bound to this config, with the config's own path (ASSISTANT_CONFIG) for the app's check."""
    path = os.environ.get('ASSISTANT_CONFIG')
    bound = {**(config or {}), **({'_config_path': path} if path else {})}
    return lambda: busy(bound)
