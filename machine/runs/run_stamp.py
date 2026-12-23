"""Run stamps: a row The Machine's AI writes names the run and the try that wrote it, and that run names the model, the
code version and the fixed prompt text it ran on (docs/intelligence.md, "Run stamps").

The run itself is machine/runs/run_record.py's: `runs` (kind, session, code version, status) and `run_attempts` (one row per model
try: what was asked, what the runner reported, a failure code). This module adds what makes a stamp resolve:

- `prompt_parts`: each fixed prompt text, kept once under its hash (the first 16 hex characters of its SHA-256, the
  same hash run_record.parts uses). Fixed text only, from the release itself: the signal review's instructions
  (machine/prompts/review.py, instructions) and the rule files the plugin puts in front of a run (AGENTS.md for a
  review, PREPARATION.md for a to-do's run; config.RULE_FILES), read from disk at the run's start, so a self-hosted
  owner's own edits to a rule file are kept as that file's text (the knowledge export marks it `rule_file`). Never
  anything about the owner's people or messages:
  USER.md, facts and messages are not fixed and never stored here, so no delete has anything to find in it. A run
  names the parts it was given in run_record's `run_inputs` (kind `instructions`, ref the part's name, version its
  hash): a reference is a row with (kind, id, version) columns, never a list in a text. The same text is one row,
  however many runs used it.
- The stamp: stamp(db) is (run id, attempt) of the run a write happens in, read at write time; (None, None) when no
  run is known. Old rows stay NULL: nothing is backfilled by guess. The attempt is the newest one known at that
  moment: a fallback the runner reports later is a later attempt, and a row written before it was known keeps the
  attempt it was written under.
- Which run: a review's or a to-do run's calls carry their session and run, set by the plugin from host context
  (openclaw-plugin/index.ts, `_session` and `_run`, never a model-supplied value); the web handler binds them for the
  call (bound). A signal review's run is the one its session names (review.service_run), and so is a profile,
  learning or skills turn's (OWN_SESSION_PREFIXES); another session's run is the one the plugin names. Either must be
  a run this Machine started (runs, review_runs, preparation_runs or profile_runs), or there is none. A call with
  neither (the owner's own chat, an older plugin) has no run: its rows stay NULL. Work done after a run, outside any
  call (a learning pass applied, learning_loop.apply), passes its run id. A direct model call with no Gateway job (a
  pass of person summaries, a photo's description) opens a run of its own (direct) with the model asked and, where
  the runner says it, the model that ran.
- The columns: each table with rows the AI writes has run_id and run_attempt (columns), filled by its owner.
- The model per try of a signal review, from OpenClaw's own record of its session (session_windows and the session's
  assistant messages, read-only, models): a different model inside one run is a second attempt (run_record.report).
- Why a try failed: the run's failure code goes on its last attempt (failed), not only into the log.

Nothing here is per person: ids, hashes, fixed words and code text. A `prompt_parts` row stays while a run names it and
goes in the nightly pass after its last run went (nightly); account deletion takes the whole Machine. The stamp
columns leave with the row they are on."""
from __future__ import annotations

import contextlib
import contextvars
import hashlib
import json
import logging
from pathlib import Path
import re
import sqlite3
import uuid

from machine.runs import run_record

LOG = logging.getLogger('personal-assistant')

SCHEMA = ('CREATE TABLE IF NOT EXISTS prompt_parts(hash TEXT PRIMARY KEY,name TEXT NOT NULL,text TEXT NOT NULL,'
          'chars INTEGER NOT NULL DEFAULT 0,first_at TEXT NOT NULL)')
NAME = re.compile(r'[a-z0-9_.:-]{1,80}', re.I)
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
MESSAGES_LIMIT = 4000  # assistant messages read from one review session at most (models)
WINDOWS_LIMIT = 8      # windows of one session (a compaction or reset opens a new one)

_CALL = contextvars.ContextVar('run_stamp_call', default=None)


def ensure(db):
    db.execute(SCHEMA)


def digest(text):
    return hashlib.sha256(text.encode()).hexdigest()[:16]


# Fixed prompt text -------------------------------------------------------------------------------------------------

def keep_part(db, name, text, at):
    """Fixed prompt text, kept once under its hash. Returns the hash, or None for an empty text or a bad name."""
    if not isinstance(text, str) or not text.strip() or not NAME.fullmatch(str(name)):
        return None
    ensure(db)
    key = digest(text)
    db.execute('INSERT OR IGNORE INTO prompt_parts(hash,name,text,chars,first_at) VALUES(?,?,?,?,?)', (key, str(name), text, len(text), at))
    return key


def rule_part(path):
    """(name, text) of a rule file the plugin puts in front of a run (config.RULE_FILES), or None when it can't be read."""
    try:
        return 'rules.' + Path(path).name, Path(path).read_text(encoding='utf-8')
    except (OSError, UnicodeDecodeError):
        return None


def fixed_parts(kind, message=''):
    """The fixed parts a run of this kind is given: a signal review its instructions (machine/prompts/review.py) and
    AGENTS.md, which the plugin puts in front of it; a to-do's run PREPARATION.md, which the plugin puts in front of it.
    message: what it was started with, which
    says which wording of the instructions it got. The rule files as the release has them (the plugin passes a review the lines meant for reviews); [] for other kinds."""
    from machine.config import RULE_FILES
    rules = {Path(path).name: path for path in RULE_FILES}
    if kind == 'review':
        from machine.prompts.review import DECIDE_EACH, instructions
        return [('review.instructions', instructions(who_next=DECIDE_EACH in message)), rule_part(rules['AGENTS.md'])]
    if kind == 'preparation':
        return [rule_part(rules['PREPARATION.md'])]
    return []


def started(db, request, receipt, at):
    """After a call to the Gateway's runner (App.preparation_gateway): an admitted start names the fixed parts its run
    was given (given). Returns how many were named. Never raises into the run."""
    if request.get('action') != 'start' or (receipt or {}).get('status') != 'admitted':
        return 0
    try:
        parts = fixed_parts(request.get('kind') or 'preparation', str(request.get('message') or ''))
    except (ImportError, KeyError) as error:
        LOG.error('run stamp error=%s at=parts', type(error).__name__)
        return 0
    return given(db, request.get('job_id'), parts, at)


def given(db, run_id, parts, at):
    """The fixed parts a run was given: each kept once in prompt_parts and named on the run (run_inputs, kind
    `instructions`). Only for a run in the record; a part already named on it is not named twice (a start sent again).
    Returns how many were named. Never raises into the run."""
    try:
        if not run_id or not db.execute('SELECT 1 FROM runs WHERE id=?', (str(run_id),)).fetchone():
            return 0
        named = {r[0] for r in db.execute("SELECT ref FROM run_inputs WHERE run_id=? AND kind='instructions'", (str(run_id),))}
        count = 0
        for part in parts or ():
            if not part or part[0] in named:
                continue
            key = keep_part(db, part[0], part[1], at)
            if key:
                run_record.add_input(db, run_id, 'instructions', part[0], at, key, chars=len(part[1]))
                named.add(part[0])
                count += 1
        return count
    except sqlite3.Error as error:
        LOG.error('run stamp error=%s at=given', type(error).__name__)
        return 0


def nightly(connect):
    """The nightly pass (retention.run), after run_record's: a text no run names any more (its runs went: deleted, or
    past their days with keep_experience off) goes too. Returns how many went."""
    with connect() as db:
        if not db.execute("SELECT 1 FROM sqlite_master WHERE type='table' AND name='prompt_parts'").fetchone():
            return 0
        # a run's packed inputs (run_record.pack) name their parts in the pack's version: a JSON list of hashes
        return db.execute("DELETE FROM prompt_parts WHERE hash NOT IN (SELECT version FROM run_inputs WHERE kind='instructions') "
                          "AND hash NOT IN (SELECT j.value FROM run_inputs i, json_each(CASE WHEN i.kind='packed' THEN i.version ELSE '[]' END) j "
                          "WHERE i.kind='packed')").rowcount


# Which run a write is in -------------------------------------------------------------------------------------------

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


def direct(db, config, kind, at, code_version, asked=None, reported=None):
    """The run of one direct model call that has no Gateway job of its own (a pass of person summaries, a photo's
    description), opened in run_record with what was asked and what the runner reported: (run id, attempt), the stamp
    of what it writes. (None, None) with own_transcript off, as for every run. Never raises into the caller."""
    if not run_record.on(config):
        return None, None
    run_id = f'{kind}-{uuid.uuid4().hex}'
    try:
        run_record.open_run(db, run_id, kind, at, '', code_version)
        return run_id, run_record.open_attempt(db, run_id, at, asked, reported)
    except sqlite3.Error as error:
        LOG.error('run stamp error=%s at=direct', type(error).__name__)
        return None, None


def opened(db, config, kind, at, code_version):
    """The run of direct model calls that make their tries themselves (a photo's routes, one after another): opened
    before the first try, so a crash mid-call still shows. Its run id, or None with own_transcript off. Never raises."""
    if not run_record.on(config):
        return None
    run_id = f'{kind}-{uuid.uuid4().hex}'
    try:
        run_record.open_run(db, run_id, kind, at, '', code_version)
        return run_id
    except sqlite3.Error as error:
        LOG.error('run stamp error=%s at=opened', type(error).__name__)
        return None


def tried(db, run_id, at, asked=None):
    """One try of an opened run, before it is made: what was asked ({'provider', 'model'}; None: the runner's own
    pick). Its number, or None. Never raises."""
    if not run_id:
        return None
    try:
        return run_record.open_attempt(db, run_id, at, asked)
    except sqlite3.Error as error:
        LOG.error('run stamp error=%s at=tried', type(error).__name__)
        return None


def try_ended(db, run_id, attempt, status, at, code='', reported=None):
    """A try made (tried): ok or failed with a fixed code, what the runner said ran and what it used (reported:
    provider, model, tokens_in, tokens_out). Never raises."""
    if not run_id or not attempt:
        return False
    reported = reported or {}
    try:
        return run_record.end_attempt(db, run_id, attempt, status, at, code, reported, reported.get('tokens_in'), reported.get('tokens_out'))
    except sqlite3.Error as error:
        LOG.error('run stamp error=%s at=try_ended', type(error).__name__)
        return False


def ended(db, run_id, status, at, code=''):
    """A direct run ended (direct): ok, or failed with a code. Never raises."""
    if not run_id:
        return False
    try:
        return run_record.finish(db, run_id, status, at, code)
    except sqlite3.Error as error:
        LOG.error('run stamp error=%s at=ended', type(error).__name__)
        return False


# What a run ran on, and why it failed ------------------------------------------------------------------------------

def failed(db, run_id, code):
    """Why a run failed, on its last try (run_record.failed). Never raises into the caller's own bookkeeping."""
    try:
        return run_record.failed(db, run_id, code)
    except sqlite3.Error as error:
        LOG.error('run stamp error=%s at=failed', type(error).__name__)
        return False


def session_models(session_key, agent_db):
    """[(provider, model, tokens in, tokens out)] of a session's assistant messages in order, from OpenClaw's own
    database, read-only: its windows (session_windows) and their messages. Best effort: [] when it can't be read."""
    path = Path(agent_db)
    if not path.exists():
        return []
    found = []
    try:
        with contextlib.closing(sqlite3.connect(f'file:{path}?mode=ro', uri=True, timeout=1)) as db:
            windows = [r[0] for r in db.execute('SELECT session_id FROM session_windows WHERE session_key=? ORDER BY created_at LIMIT ?',
                                                (session_key, WINDOWS_LIMIT))]
            for window in windows:
                try:
                    rows = db.execute("SELECT event_json,event_zstd FROM transcript_events WHERE session_id=? AND message_role='assistant' ORDER BY seq LIMIT ?",
                                      (window, MESSAGES_LIMIT - len(found))).fetchall()
                except sqlite3.OperationalError:  # an older OpenClaw without message_role: every event, read in turn
                    rows = db.execute('SELECT event_json,event_zstd FROM transcript_events WHERE session_id=? ORDER BY seq LIMIT ?',
                                      (window, MESSAGES_LIMIT * 4)).fetchall()
                for text, packed in rows:
                    message = _message(text, packed)
                    if message:
                        usage = message.get('usage') if isinstance(message.get('usage'), dict) else {}
                        found.append((message.get('provider'), message.get('model'), run_record.read_in(usage), usage.get('output')))
                    if len(found) >= MESSAGES_LIMIT:
                        return found
    except sqlite3.Error:
        return found
    return found


def event(text, packed):
    """One event of OpenClaw's transcript as it stores it (plain, or packed with zstd), as a dict; None when it can't
    be read (no zstd before Python 3.14, damaged)."""
    if text is None and packed is not None:
        try:
            from compression import zstd
            text = zstd.decompress(packed).decode()
        except Exception:
            return None
    try:
        found = json.loads(text) if text else None
    except ValueError:
        return None
    return found if isinstance(found, dict) else None


def _message(text, packed):
    found = event(text, packed)
    message = found.get('message') if found and isinstance(found.get('message'), dict) else None
    return message if message and message.get('role') == 'assistant' else None


def models(db, run_id, session_key, agent_db, at):
    """After a run ended: the model of each of its tries as OpenClaw recorded them for its session (run_record.report:
    the first fills the open attempt, another model a fallback attempt). Once per run: a run whose last attempt is
    already reported is left alone. Returns how many messages were read. Never raises."""
    try:
        last = db.execute('SELECT basis FROM run_attempts WHERE run_id=? ORDER BY attempt DESC LIMIT 1', (str(run_id),)).fetchone()
        if not last or last[0] == 'reported':
            return 0
        said = session_models(session_key, agent_db)
        for provider, model, tokens_in, tokens_out in said:
            run_record.report(db, run_id, at, provider, model, tokens_in, tokens_out)
        return len(said)
    except sqlite3.Error as error:
        LOG.error('run stamp error=%s at=models', type(error).__name__)
        return 0


def resolve(db, run_id, attempt):
    """What a stamp says, from the rows alone: the run (kind, code version, status), the attempt (asked and reported
    model, effort, failure code), the fixed prompt parts it was given with their text, and everything else it was given
    (run_record.inputs: its references and the memory it read). None when the run is not
    in the record."""
    run = db.execute('SELECT id,kind,code_version,status,started_at,finished_at FROM runs WHERE id=?', (str(run_id),)).fetchone()
    if not run:
        return None
    keys = ('attempt', 'asked_provider', 'asked_model', 'asked_effort', 'provider', 'model', 'effort', 'basis', 'fallback', 'status', 'fail_reason')
    try_row = db.execute(f"SELECT {','.join(keys)} FROM run_attempts WHERE run_id=? AND attempt=?", (str(run_id), attempt)).fetchone()
    named = [r for r in run_record.input_rows(db, run_id) if r['kind'] == 'instructions']  # packed or not
    texts = dict(db.execute(f"SELECT hash,text FROM prompt_parts WHERE hash IN ({','.join('?' * len(named))})", [r['version'] for r in named]).fetchall()) if named else {}
    parts = [{'name': r['ref'], 'hash': r['version'], 'text': texts.get(r['version'])} for r in named]
    return {'run': dict(zip(('id', 'kind', 'code_version', 'status', 'started_at', 'finished_at'), run)),
            'attempt': dict(zip(keys, try_row)) if try_row else None, 'instructions': parts, 'inputs': run_record.inputs(db, run_id)}
