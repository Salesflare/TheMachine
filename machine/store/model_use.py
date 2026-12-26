"""What the AI work used, in counts: no text, no name, nothing of a message.

- `runtime_calls`: each model call and each tool call of a run in our own engine (machine/engine/runner.py), with its
  times. Gone after KEEP_DAYS; the run's own totals stay (run_attempts).
- `model_use`: one-shot calls (model_service.run) summed per day, purpose, way and model, whichever runtime made them.
  Only while `own_loop` is on. Stays: a few rows a day."""
from __future__ import annotations

import contextlib
import datetime as dt
import logging
import sqlite3
from pathlib import Path

from machine import timeutil
from machine import feature_flags

LOG = logging.getLogger('personal-assistant')
KEEP_DAYS = 90
SCHEMA = '''CREATE TABLE IF NOT EXISTS runtime_calls(
  id INTEGER PRIMARY KEY,run_id TEXT NOT NULL,at TEXT NOT NULL,tool TEXT NOT NULL DEFAULT '',provider TEXT,model TEXT,effort TEXT,error TEXT,
  input INTEGER,cached INTEGER,output INTEGER,first_ms INTEGER,whole_ms INTEGER);
CREATE INDEX IF NOT EXISTS runtime_calls_run ON runtime_calls(run_id);
CREATE INDEX IF NOT EXISTS runtime_calls_at ON runtime_calls(at);
CREATE TABLE IF NOT EXISTS model_use(
  day TEXT NOT NULL,purpose TEXT NOT NULL,way TEXT NOT NULL,provider TEXT NOT NULL,model TEXT NOT NULL,calls INTEGER NOT NULL,failed INTEGER NOT NULL,
  input INTEGER NOT NULL,cached INTEGER NOT NULL,output INTEGER NOT NULL,whole_ms INTEGER NOT NULL,PRIMARY KEY(day,purpose,way,provider,model));'''


def ensure(db):
    for statement in SCHEMA.split(';')[:-1]:
        db.execute(statement)


def asked(db, run_id, at, way, said):
    """One model call of a run, as the engine told it (engine/src/run.rs `asked`). `input` without what was cached, as everywhere."""
    used = said.get('usage') or {}
    cached = used.get('cached')
    whole = used.get('input')
    db.execute('INSERT INTO runtime_calls(run_id,at,provider,model,effort,error,input,cached,output,first_ms,whole_ms) VALUES(?,?,?,?,?,?,?,?,?,?,?)',
               (run_id, at, way.provider, said.get('model') or way.model, way.effort, said.get('error'), None if whole is None else max(0, whole - (cached or 0)), cached,
                used.get('output'), said.get('first_ms'), said.get('whole_ms')))


def called(db, run_id, at, tool, whole_ms, error=None):
    """One tool call. `held`: a save a look in code kept back once (machine/run_counts.py counts them)."""
    db.execute('INSERT INTO runtime_calls(run_id,at,tool,error,whole_ms) VALUES(?,?,?,?,?)', (run_id, at, tool, error, whole_ms))


def one_shot(config, purpose, way, ok, used, seconds):
    """One turn of model_service.run, which has no store. Never in the way of the answer: a busy database loses the count."""
    path = (config or {}).get('database')
    if not feature_flags.on(config, 'own_loop') or not path or not Path(path).expanduser().is_file():
        return
    used = used or {}
    try:
        with contextlib.closing(sqlite3.connect(Path(path).expanduser(), timeout=1)) as db, db:
            db.execute('INSERT INTO model_use VALUES(?,?,?,?,?,1,?,?,?,?,?) ON CONFLICT DO UPDATE SET calls=calls+1,failed=failed+excluded.failed,'
                       'input=input+excluded.input,cached=cached+excluded.cached,output=output+excluded.output,whole_ms=whole_ms+excluded.whole_ms',
                       (timeutil.clock().date().isoformat(), purpose or 'unnamed', way or '-', used.get('provider') or '-', used.get('model') or '-',
                        int(not ok), *(used.get(k) or 0 for k in ('input', 'cached', 'output')), int(seconds * 1000)))
    except sqlite3.Error as error:
        LOG.info('one-shot not counted error=%s', type(error).__name__)


def nightly(db, now):
    """The day before in the service log, by purpose, the most tokens first; and the old calls of runs go."""
    day = (now.astimezone(dt.timezone.utc) - dt.timedelta(days=1)).date().isoformat()
    for row in db.execute('SELECT purpose,sum(calls),sum(failed),sum(input),sum(cached),sum(output) FROM model_use WHERE day=? GROUP BY purpose '
                          'ORDER BY sum(input)+sum(output) DESC', (day,)):
        LOG.info('one-shots day=%s purpose=%s calls=%s failed=%s input=%s cached=%s output=%s', day, *row)
    return db.execute('DELETE FROM runtime_calls WHERE datetime(at)<datetime(?)', ((now - dt.timedelta(days=KEEP_DAYS)).isoformat(),)).rowcount
