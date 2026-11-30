"""When OpenClaw may be paused for a moment (a take-over, a hand-back, a rotation's copy): never while work runs on it.

Pausing OpenClaw stops its Gateway for a few seconds. Any time of day is fine, but never while a to-do run, a review or
a chat turn is under way: those would be cut off. `busy(config)` says why not now, or None when it is a quiet moment:

- The app's own work, from the app's own gate: `assistant busy` (cli.py cmd_busy, action_runs.active_work: agent jobs,
  sends, confirmed steps and preparations, which are also each to-do's chat turns), the same check the port and update
  scripts use before a restart. A failure or timeout of that check counts as busy (fails closed).
- A review of new signals that runs (review_runs starting, running or recovering, updated in the last REVIEW_STALE).
- OpenClaw's own turns (the owner's chat on Telegram or the dashboard, its jobs), from its shared database read-only:
  a session that changed in the last SESSION_QUIET seconds, or a task run not ended that moved in the last TASK_STALE.
  An OpenClaw that keeps sessions as files instead: a transcript written in the last SESSION_QUIET seconds.

Stale rows (a run whose process died without ending it) stop counting after REVIEW_STALE or TASK_STALE, so a leftover
never holds a rotation back for good; until then the service's `openclaw_behind` alert says the copy waits."""
from __future__ import annotations

import os
import sqlite3
import subprocess
import sys
import time
from pathlib import Path

from machine.credentials.openclaw_side import state_dir

ROOT = Path(__file__).resolve().parents[2]
SESSION_QUIET = 300          # seconds without a change in any OpenClaw session before a pause
TASK_STALE = 30 * 60         # an OpenClaw task run that has not moved for this long no longer counts
REVIEW_STALE = '-2 hours'    # a review row not updated for this long no longer counts (SQLite modifier)
BUSY_SECONDS = 60            # the app's busy check gets this long; then it counts as busy
DONE = ('succeeded', 'failed', 'cancelled', 'canceled', 'timed_out', 'lost', 'error', 'completed')


def app_busy(config, run=subprocess.run):
    """'work_running' while the app's own work runs (cli.py busy exits 3), 'unknown' when that can't be told."""
    command = [sys.executable, str(ROOT / 'cli.py')]
    if (config or {}).get('_config_path'):
        command += ['--config', str(config['_config_path'])]
    try:
        result = run([*command, 'busy'], capture_output=True, text=True, timeout=BUSY_SECONDS, cwd=str(ROOT))
    except Exception:  # noqa: BLE001 - fail closed
        return 'unknown'
    return None if result.returncode == 0 else 'work_running' if result.returncode == 3 else 'unknown'


def review_busy(config):
    """'review_running' while a review of new signals runs; None otherwise (also with no database or table yet)."""
    path = (config or {}).get('database')
    if not path or not Path(path).expanduser().exists():
        return None
    try:
        db = sqlite3.connect(f'file:{Path(path).expanduser()}?mode=ro', uri=True, timeout=10)
        try:
            row = db.execute("SELECT 1 FROM review_runs WHERE status IN ('starting','running','recovering') "
                             'AND julianday(updated_at) > julianday(\'now\', ?) LIMIT 1', (REVIEW_STALE,)).fetchone()
        finally:
            db.close()
    except sqlite3.OperationalError as error:
        return None if 'no such table' in str(error) else 'unknown'
    except sqlite3.Error:
        return 'unknown'
    return 'review_running' if row else None


def openclaw_busy(config, now=time.time):
    """'chat_turn' or 'task_run' while OpenClaw works on something, 'unknown' when its database can't be read."""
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
    for transcript in (base / 'agents').glob('*/sessions/*.jsonl'):
        try:
            if transcript.stat().st_mtime > now() - SESSION_QUIET:
                return 'chat_turn'
        except OSError:
            continue
    return None


def busy(config, run=subprocess.run, now=time.time):
    """Why OpenClaw must not be paused now ('work_running', 'review_running', 'chat_turn', 'task_run', 'unknown'), or
    None at a quiet moment. The cheap checks go first."""
    return openclaw_busy(config, now) or review_busy(config) or app_busy(config, run)


def checker(config):
    """busy() bound to this config, with the config's own path (ASSISTANT_CONFIG) for the app's check."""
    path = os.environ.get('ASSISTANT_CONFIG')
    bound = {**(config or {}), **({'_config_path': path} if path else {})}
    return lambda: busy(bound)
