"""The Machine's own record of a piece of AI work: the run, each model try, what its prompt was given, and the visible
conversation (own_transcript).

Until now the prompt as sent, the model's replies and The Machine's side of a to-do's chat lived only in OpenClaw's
session store. These four tables hold them in The Machine's own database, written at the moment a run starts and a
reply comes in, so they outlive a change of runtime:

- `runs`: one row per piece of AI work (its id is the Gateway job id), with its kind, session, to-do and code version;
- `run_attempts`: one row per model try. What was asked for (`asked_*`) is apart from what the runner reported
  (`provider`, `model`, `effort`): unreported stays the word `unknown` (`basis`), never a guess, and a second model
  reported inside one run is a second attempt marked `fallback`;
- `run_inputs`: what the prompt was given, one row per reference with (kind, ref, version) columns: the to-do, the
  turn that started it, the to-do's messages at their version, and each part of the start message by name and hash.
  What it read of memory is in `memory_use` under the same run id, not repeated here: inputs() folds the two into
  one list, so "what did this run have" has one answer (without kind `said_in`: a message that went into it while it worked,
  which it may not have read). After 90 days an ended run's rows are packed into one row
  (pack, from retention.compact), losslessly; input_rows reads both forms;
- `run_turns`: the conversation in order: the start message as sent, the owner's chat messages, the replies, what
  the run asked, and a Stop. `text` passes journal_scrub as it is written and is sealed at rest. A turn without its text says why in
  `gap` (GAPS). There is no column for model reasoning, and none is ever written: only text the chat shows.

open_run and open_attempt are the one place a writer opens a run and a try; the functions under "Capture" call them
for Gateway runs, and later writers call them the same way. Capture, with the installed plugin as it is:
- a start the Gateway admitted (App.preparation_gateway): the run, its first attempt with what was asked, its inputs,
  the owner's messages not yet kept, and the start message (a to-do run's; other kinds keep its hash and size only,
  `not_yet`, until they name the messages they read);
- a result the run saved (the journaled `prepare` and `preparation_blocked` calls): the reply, or what it asked;
- a read of the session for the chat (App.card_chat): the free-text replies the chat shows of ended runs, and the
  provider, model and token counts the Gateway reports on them;
- Stop, with what the reply said so far; and the receipt that ends the run, with a to-do run's steps (ran).
Not captured without a newer plugin, and labeled so: see docs/intelligence.md, "The Machine's own record of a run".

Everything stays on this Machine: in the owner's full export, in no search, share or connected AI's read. The
knowledge export (machine/export/knowledge.py) carries, for each run a row it has names, the run's kind, code version,
times, status and model tries and the fixed prompt parts it started from; never its inputs or turns. Deletes
reach it (machine/runs/experience.py): Delete permanently, Forget, an exclusion, Work Fleet removal; forget_todos is for a delete
of a to-do or its chat. Rows stay while keep_experience is on, at every security level; with it off they go after
their days (nightly). Never raises into the run: capture() and the others log a code and go on."""
from __future__ import annotations

import datetime as dt
import hashlib
import json
import logging
import re
import sqlite3
import zlib

from machine import journal_scrub
from machine.runs import preparation_state

LOG = logging.getLogger('personal-assistant')

FLAG = 'own_transcript'
READS = 'own_transcript_reads'
KEEP_DAYS = 60    # with keep_experience off: as memory_use, whose lines link a start to what it read
SETTLE_DAYS = 2   # a run with no ending receipt after this long reads `unknown`, not `running`
KINDS = ('preparation', 'review', 'profile', 'skills', 'routine', 'page', 'connector', 'summary', 'photo', 'voice')  # the last three: direct model calls (run_stamp.direct)
SAID_IN = 'said_in'  # in run_inputs, not something the run was given: a message of the owner's that went into it while it worked (said_into), read or not
ROLES = ('start', 'owner', 'reply', 'asked', 'stopped')
# Why a turn has no text: the installed plugin doesn't report it; its days passed; a delete took it; nobody knows;
# there is none for this kind of turn; a later release will keep it.
GAPS = ('not_captured', 'expired', 'redacted', 'unknown', 'not_applicable', 'not_yet')
UNKNOWN = 'unknown'
# The Gateway session of each kind of run, as the runner names it (preparation-run.mjs): this prefix and the session's job id
SESSIONS = {'preparation': 'agent:main:assistant-review-preparation-', 'review': 'agent:main:assistant-review-signals-',
            'profile': 'agent:main:assistant-review-profile-', 'skills': 'agent:main:assistant-review-skills-',
            'routine': 'agent:main:assistant-review-routine-', 'page': 'agent:main:assistant-review-page-',
            'pagemaker': 'agent:main:assistant-review-pagemaker-', 'connector': 'agent:main:assistant-review-connector-',
            'finding': 'agent:main:assistant-review-finding-'}
TEXT_LIMIT = 400_000   # one turn's text at most (a start is under the runner's own limit already)
EVENTS_LIMIT = 200     # messages of one to-do linked as inputs
CODE = re.compile(r'[a-z0-9_.:-]{1,60}')

SCHEMA = '''
CREATE TABLE IF NOT EXISTS runs(
  id TEXT PRIMARY KEY,kind TEXT NOT NULL,session_key TEXT NOT NULL DEFAULT '',code_version TEXT NOT NULL DEFAULT 'unknown',
  suggestion_id TEXT NOT NULL DEFAULT '',decision_id TEXT NOT NULL DEFAULT '',started_at TEXT NOT NULL,finished_at TEXT,
  status TEXT NOT NULL DEFAULT 'running',heard_at TEXT);
CREATE INDEX IF NOT EXISTS runs_todo ON runs(suggestion_id);
CREATE INDEX IF NOT EXISTS runs_started ON runs(started_at);
CREATE TABLE IF NOT EXISTS run_attempts(
  run_id TEXT NOT NULL,attempt INTEGER NOT NULL,asked_provider TEXT NOT NULL DEFAULT 'default',asked_model TEXT NOT NULL DEFAULT 'default',
  asked_effort TEXT NOT NULL DEFAULT 'default',provider TEXT NOT NULL DEFAULT 'unknown',model TEXT NOT NULL DEFAULT 'unknown',
  effort TEXT NOT NULL DEFAULT 'unknown',basis TEXT NOT NULL DEFAULT 'unknown',fallback INTEGER,status TEXT NOT NULL DEFAULT 'running',
  fail_reason TEXT NOT NULL DEFAULT '',started_at TEXT NOT NULL,finished_at TEXT,tokens_in INTEGER,tokens_out INTEGER,
  PRIMARY KEY(run_id,attempt));
CREATE TABLE IF NOT EXISTS run_inputs(
  id INTEGER PRIMARY KEY,run_id TEXT NOT NULL,attempt INTEGER NOT NULL DEFAULT 1,kind TEXT NOT NULL,ref TEXT NOT NULL,
  version TEXT NOT NULL DEFAULT '',how TEXT NOT NULL DEFAULT '',chars INTEGER NOT NULL DEFAULT 0,event_id INTEGER,
  suggestion_id TEXT NOT NULL DEFAULT '',at TEXT NOT NULL);
CREATE INDEX IF NOT EXISTS run_inputs_run ON run_inputs(run_id);
CREATE INDEX IF NOT EXISTS run_inputs_event ON run_inputs(event_id);
CREATE TABLE IF NOT EXISTS run_turns(
  id INTEGER PRIMARY KEY,run_id TEXT NOT NULL,attempt INTEGER NOT NULL DEFAULT 1,n INTEGER NOT NULL,role TEXT NOT NULL,text TEXT,
  at TEXT NOT NULL,source TEXT NOT NULL DEFAULT '',ref TEXT NOT NULL,gap TEXT NOT NULL DEFAULT '',chars INTEGER NOT NULL DEFAULT 0,
  suggestion_id TEXT NOT NULL DEFAULT '',decision_id TEXT NOT NULL DEFAULT '',UNIQUE(run_id,ref));
CREATE INDEX IF NOT EXISTS run_turns_todo ON run_turns(suggestion_id);
'''
TABLES = ('run_turns', 'run_inputs', 'run_attempts', 'runs')


def ensure(db):
    db.executescript(SCHEMA)
    if 'packed' not in {r[1] for r in db.execute('PRAGMA table_info(run_inputs)')}:  # one row per old run (pack)
        db.execute('ALTER TABLE run_inputs ADD COLUMN packed BLOB')
    if 'steps' not in {r[1] for r in db.execute('PRAGMA table_info(runs)')}:  # a to-do run's step lines, as it ended (ran)
        db.execute('ALTER TABLE runs ADD COLUMN steps TEXT')


def on(config):
    """Whether The Machine keeps its own record of runs and their conversation (the default)."""
    return (config or {}).get(FLAG, True) is not False


def reads(config):
    """Whether a to-do's chat reads its ended runs from this record instead of OpenClaw's session (`own_transcript_reads`,
    on by default)."""
    return on(config) and (config or {}).get(READS, True) is not False


def asked(db, job_id):
    """The ids of the owner's messages this run has read."""
    return [r[0] for r in db.execute("SELECT decision_id FROM run_turns WHERE run_id=? AND role='owner'", (job_id,))] if _has(db) else []


def _has(db):
    return bool(db.execute("SELECT 1 FROM sqlite_master WHERE type='table' AND name='run_turns'").fetchone())


def _word(value, default):
    """A provider, model, effort or status as the runner gave it, when it is a plain code; else the default."""
    value = str(value or '').strip()
    return value if value and len(value) <= 120 and re.fullmatch(r'[A-Za-z0-9_.:/@+-]+', value) else default


# The run and its tries: the one place a writer opens them.

def open_run(db, run_id, kind, at, session_key='', code_version=None, suggestion_id='', decision_id=''):
    """Opens the run of one piece of AI work. True when it is new; a second call under the same id changes nothing."""
    return db.execute('INSERT OR IGNORE INTO runs(id,kind,session_key,code_version,suggestion_id,decision_id,started_at) VALUES(?,?,?,?,?,?,?)',
                      (str(run_id), str(kind), str(session_key or ''), _word(code_version, UNKNOWN), str(suggestion_id or ''),
                       str(decision_id or ''), at)).rowcount == 1


def open_attempt(db, run_id, at, asked=None, reported=None, fallback=None):
    """Opens the next model try of a run and returns its number. asked: {'provider', 'model', 'effort'} as the start
    asked (missing: `default`, the runtime's own pick). reported: the same keys as the runner says ran (missing:
    `unknown`). fallback: True or False when the runner says so, None when it doesn't."""
    asked, reported = asked or {}, reported or {}
    number = db.execute('SELECT coalesce(max(attempt),0)+1 FROM run_attempts WHERE run_id=?', (str(run_id),)).fetchone()[0]
    db.execute('INSERT INTO run_attempts(run_id,attempt,asked_provider,asked_model,asked_effort,provider,model,effort,basis,fallback,started_at) '
               'VALUES(?,?,?,?,?,?,?,?,?,?,?)',
               (str(run_id), number, *(_word(asked.get(k), 'default') for k in ('provider', 'model', 'effort')),
                *(_word(reported.get(k), UNKNOWN) for k in ('provider', 'model', 'effort')),
                'reported' if any(reported.get(k) for k in ('provider', 'model')) else UNKNOWN,
                None if fallback is None else int(bool(fallback)), at))
    return number


def read_in(usage):
    """The input tokens in a message's usage as OpenClaw writes it, without what came from the provider's cache. What was
    written to that cache is a count of its own there, but the model read it: it belongs here."""
    count, written = usage.get('input'), usage.get('cacheWrite')
    return count + written if type(count) is int and type(written) is int and written > 0 else count


def end_attempt(db, run_id, attempt, status, at, fail_reason='', reported=None, tokens_in=None, tokens_out=None):
    """One try of a run that makes its tries itself ended (a photo's routes, run_stamp.tried): its outcome, a fixed code
    when it failed, what the runner said ran and what it used. False for a try that isn't kept or had ended."""
    reported = reported or {}
    said = [_word(reported.get(k), UNKNOWN) for k in ('provider', 'model')]
    code = fail_reason if CODE.fullmatch(str(fail_reason or '')) else ('other' if fail_reason else '')
    done = db.execute("UPDATE run_attempts SET status=?,fail_reason=?,finished_at=?,"
                      "provider=CASE WHEN ?<>'unknown' THEN ? ELSE provider END,model=CASE WHEN ?<>'unknown' THEN ? ELSE model END,"
                      "basis=CASE WHEN ?<>'unknown' OR ?<>'unknown' THEN 'reported' ELSE basis END WHERE run_id=? AND attempt=? AND finished_at IS NULL",
                      (_word(status, UNKNOWN), code, at, said[0], said[0], said[1], said[1], *said, str(run_id), int(attempt))).rowcount == 1
    for sql, count in (('UPDATE run_attempts SET tokens_in=? WHERE run_id=? AND attempt=?', tokens_in),
                       ('UPDATE run_attempts SET tokens_out=? WHERE run_id=? AND attempt=?', tokens_out)):
        if done and isinstance(count, int) and not isinstance(count, bool) and count > 0:
            db.execute(sql, (count, str(run_id), int(attempt)))
    return done


def report(db, run_id, at, provider=None, model=None, tokens_in=None, tokens_out=None):
    """What the runner says ran. The first report fills the open attempt; a different provider or model after that is
    a new attempt, marked as a fallback. Returns the attempt it is on, or None for a run that isn't kept."""
    last = db.execute('SELECT attempt,provider,model,basis,asked_provider,asked_model,asked_effort FROM run_attempts WHERE run_id=? ORDER BY attempt DESC LIMIT 1',
                      (str(run_id),)).fetchone()
    if not last:
        return None
    number = last[0]
    said = (_word(provider, UNKNOWN), _word(model, UNKNOWN))
    if said != (UNKNOWN, UNKNOWN):
        if last[3] != 'reported':
            db.execute("UPDATE run_attempts SET provider=?,model=?,basis='reported' WHERE run_id=? AND attempt=?", (*said, str(run_id), number))
        elif (said[0] != UNKNOWN and said[0] != last[1]) or (said[1] != UNKNOWN and last[2] != UNKNOWN and said[1] != last[2]):
            db.execute("UPDATE run_attempts SET status='replaced',finished_at=coalesce(finished_at,?) WHERE run_id=? AND attempt=?", (at, str(run_id), number))
            number = open_attempt(db, run_id, at, dict(zip(('provider', 'model', 'effort'), last[4:7])), {'provider': said[0], 'model': said[1]}, True)
            # read after the run ended (the session's messages): the try that took over ended as the run did
            ended = db.execute('SELECT status,finished_at FROM runs WHERE id=? AND finished_at IS NOT NULL', (str(run_id),)).fetchone()
            if ended:
                db.execute('UPDATE run_attempts SET status=?,finished_at=? WHERE run_id=? AND attempt=?', (ended[0], ended[1], str(run_id), number))
        elif said[1] != UNKNOWN and last[2] == UNKNOWN:
            db.execute('UPDATE run_attempts SET model=? WHERE run_id=? AND attempt=?', (said[1], str(run_id), number))
    for sql, count in (('UPDATE run_attempts SET tokens_in=coalesce(tokens_in,0)+? WHERE run_id=? AND attempt=?', tokens_in),
                       ('UPDATE run_attempts SET tokens_out=coalesce(tokens_out,0)+? WHERE run_id=? AND attempt=?', tokens_out)):
        if isinstance(count, int) and not isinstance(count, bool) and count > 0:
            db.execute(sql, (count, str(run_id), number))
    return number


def finish(db, run_id, status, at, fail_reason=''):
    """The run ended, as its receipt says. Its open attempt ends with it. False for a run that isn't kept or had ended."""
    status = _word(status, UNKNOWN)
    if not db.execute('UPDATE runs SET status=?,finished_at=? WHERE id=? AND finished_at IS NULL', (status, at, str(run_id))).rowcount:
        return False
    # a receipt without a code keeps the one already known (run_stamp.failed: a preparation past its deadline)
    db.execute("UPDATE run_attempts SET status=?,fail_reason=CASE WHEN ?='' THEN fail_reason ELSE ? END,finished_at=? WHERE run_id=? AND finished_at IS NULL",
               (status, *[fail_reason if CODE.fullmatch(str(fail_reason or '')) else ('other' if fail_reason else '')] * 2, at, str(run_id)))
    return True


def failed(db, run_id, code):
    """Why a run failed, on its last attempt, when that attempt has no code yet (the receipt that ended it may carry
    none: a to-do's run past its deadline). Fixed codes only. Returns whether it was written."""
    code = str(code or '')
    if not run_id or not CODE.fullmatch(code) or not _has(db):
        return False
    return db.execute("UPDATE run_attempts SET fail_reason=? WHERE run_id=? AND fail_reason='' AND attempt=(SELECT max(attempt) FROM run_attempts WHERE run_id=?)",
                      (code, str(run_id), str(run_id))).rowcount == 1


def add_input(db, run_id, kind, ref, at, version='', how='', event_id=None, suggestion_id='', attempt=1, chars=0):
    """One thing the prompt was given: a reference as a row, never a list in a text."""
    db.execute('INSERT INTO run_inputs(run_id,attempt,kind,ref,version,how,chars,event_id,suggestion_id,at) VALUES(?,?,?,?,?,?,?,?,?,?)',
               (str(run_id), attempt, str(kind), str(ref), str(version if version is not None else ''), str(how or ''), int(chars or 0), event_id,
                str(suggestion_id or ''), at))


def add_turn(db, run_id, role, text, at, ref, source='', gap='', suggestion_id='', decision_id='', attempt=None):
    """One turn of a run's conversation, once per (run, ref). The text is cut at TEXT_LIMIT and passes journal_scrub as
    it is written (chars: its length as given); a turn without text carries its gap. True when it was added."""
    if role not in ROLES or gap not in GAPS + ('',):
        raise ValueError(f'{role}/{gap}')
    text = str(text)[:TEXT_LIMIT] if isinstance(text, str) and text.strip() and not gap else None
    if db.execute('SELECT 1 FROM run_turns WHERE run_id=? AND ref=?', (str(run_id), str(ref))).fetchone():
        return False
    if attempt is None:
        attempt = db.execute('SELECT coalesce(max(attempt),1) FROM run_attempts WHERE run_id=?', (str(run_id),)).fetchone()[0]
    number = db.execute('SELECT coalesce(max(n),0)+1 FROM run_turns WHERE run_id=?', (str(run_id),)).fetchone()[0]
    db.execute('INSERT INTO run_turns(run_id,attempt,n,role,text,at,source,ref,gap,chars,suggestion_id,decision_id) VALUES(?,?,?,?,?,?,?,?,?,?,?,?)',
               (str(run_id), attempt, number, role, journal_scrub.kept(db, text), at, str(source or ''), str(ref), gap if text is None else '', len(text or ''),
                str(suggestion_id or ''), str(decision_id or '')))
    return True


# Capture: what The Machine itself sees of a Gateway run, with the installed plugin as it is.

def parts(start, message):
    """The named parts of a start message that went out (machine/app/start_message.py), for request['_parts']:
    [[name, hash, characters]]. A block the message had no room for is not in it."""
    found = [('base', start.base)] + [(name, text) for name, text, _, _ in start.blocks] + [('tail', start.tail)]
    return [[str(name), hashlib.sha256(text.encode()).hexdigest()[:16], len(text)] for name, text in found if text and text in (message or '')]


def _todo(db, run_id):
    """(suggestion id, decision id) of a to-do run, from the service's own run rows; ('', '') for another kind."""
    row = db.execute('SELECT suggestion_id FROM preparation_runs WHERE job_id=?', (str(run_id),)).fetchone()
    if not row:
        return '', ''
    turn = db.execute('SELECT decision_id FROM preparations WHERE suggestion_id=? AND job_id=?', (row[0], str(run_id))).fetchone()
    return row[0], (turn[0] if turn and turn[0] else '')


def _owner_turns(db, run_id, suggestion_id, at):
    """The owner's chat messages on this to-do that no run has kept yet, oldest first, on the run that starts now. Not one sent
    while its start was put together: that one isn't in it, and the run that replaces this one is told (unread)."""
    kept = {r[0] for r in db.execute("SELECT ref FROM run_turns WHERE suggestion_id=? AND role='owner'", (suggestion_id,))}
    for row in db.execute("SELECT id,feedback,source,created_at FROM decisions WHERE suggestion_id=? AND choice='other' AND source IN ('dashboard','telegram') "
                          "AND created_at<=coalesce((SELECT started_at FROM preparation_runs WHERE job_id=?),'9') ORDER BY rowid", (suggestion_id, str(run_id))).fetchall():
        if 'decision:' + row[0] not in kept:
            add_turn(db, run_id, 'owner', row[1], row[3] or at, 'decision:' + row[0], row[2], '' if str(row[1] or '').strip() else 'not_applicable',
                     suggestion_id, row[0])


def unread(db, suggestion_id):
    """The owner's messages on this to-do that no run was given yet, oldest first: (id, their words, when). Not one that was taken back
    or replaced. One a run had saved after counts as dealt with: it is from before this record was kept."""
    kept = {r[0] for r in db.execute("SELECT ref FROM run_turns WHERE suggestion_id=? AND role='owner'", (suggestion_id,))}
    return [tuple(r) for r in db.execute("""SELECT id,feedback,created_at FROM decisions WHERE suggestion_id=? AND choice='other' AND source IN ('dashboard','telegram')
        AND trim(feedback)<>'' AND id NOT IN (SELECT decision_id FROM decision_annotations)
        AND created_at>coalesce((SELECT max(saved_at) FROM preparation_runs WHERE suggestion_id=?),'') ORDER BY created_at,rowid""",
                                         (suggestion_id, suggestion_id)) if 'decision:' + r[0] not in kept]


def said_into(db, run_id, decision_id, suggestion_id, at):
    """In the transaction of the message itself: it goes into this run (machine/store/steering.py takes)."""
    add_input(db, run_id, SAID_IN, 'decision:' + str(decision_id), at, suggestion_id=suggestion_id)


def unheard(db, run_id):
    """The messages that went into this run and that no run was given yet, oldest first: (id, their words). None that did not go in."""
    if not _has(db):
        return []
    into = dict(db.execute('SELECT ref,suggestion_id FROM run_inputs WHERE run_id=? AND kind=?', (str(run_id), SAID_IN)).fetchall())
    return [row[:2] for row in unread(db, next(iter(into.values()))) if 'decision:' + row[0] in into] if into else []


def unread_before(db, suggestion_id):
    """Those of them from before the owner's newest words on it, which every start has as latest_feedback."""
    newest = db.execute("SELECT id FROM decisions WHERE suggestion_id=? AND trim(feedback)<>'' AND source IN ('telegram','dashboard') "
                        'AND id NOT IN (SELECT decision_id FROM decision_annotations) ORDER BY created_at DESC,rowid DESC LIMIT 1', (suggestion_id,)).fetchone()
    return [row for row in unread(db, suggestion_id) if not newest or row[0] != newest[0]]


def _started(db, request, code_version, at):
    run_id, kind = str(request['job_id']), request.get('kind') or 'preparation'
    suggestion_id, decision_id = _todo(db, run_id) if kind == 'preparation' else ('', '')
    session = SESSIONS.get(kind, 'agent:main:assistant-review-' + kind + '-') + str(request.get('session_job_id') or run_id)
    if not open_run(db, run_id, kind, at, session, code_version, suggestion_id, decision_id):
        return False  # a start sent again under the same id: kept the first time
    open_attempt(db, run_id, at, {'provider': request.get('provider'), 'model': request.get('model'), 'effort': request.get('thinking')})
    message = request.get('message') if isinstance(request.get('message'), str) else ''
    add_input(db, run_id, 'prompt', 'start', at, hashlib.sha256(message.encode()).hexdigest()[:16], chars=len(message))
    for part in request.get('_parts') or ():
        if isinstance(part, (list, tuple)) and len(part) == 3:
            add_input(db, run_id, 'prompt_part', part[0], at, part[1], chars=part[2] if isinstance(part[2], int) else 0)
    if suggestion_id:
        add_input(db, run_id, 'todo', suggestion_id, at, suggestion_id=suggestion_id)
        if decision_id:
            add_input(db, run_id, 'decision', decision_id, at, suggestion_id=suggestion_id)
        row = db.execute('SELECT event_ids FROM suggestions WHERE id=?', (suggestion_id,)).fetchone()
        try:
            events = [int(i) for i in json.loads(row[0] or '[]')][:EVENTS_LIMIT] if row else []
        except (TypeError, ValueError):
            events = []
        versions = dict(db.execute(f"SELECT id,version FROM events WHERE id IN ({','.join('?' * len(events))})", events).fetchall()) if events else {}
        for event in events:
            add_input(db, run_id, 'event', event, at, versions.get(event) or '', 'todo', event, suggestion_id)
        _owner_turns(db, run_id, suggestion_id, at)
        add_turn(db, run_id, 'start', message, at, 'start', 'service', '' if message.strip() else 'not_captured', suggestion_id, decision_id)
    else:  # a review, profile, skills or routine start: its hash and size above; its text once it names what it read
        add_turn(db, run_id, 'start', None, at, 'start', 'service', 'not_yet')
    return True


def _adopt(db, run_id, at):
    """A to-do run that started before this record was kept (an older release, or the flag was off): opened now from
    the service's own run row, its start labeled not_captured. True when the run is kept (now or already)."""
    if db.execute('SELECT 1 FROM runs WHERE id=?', (str(run_id),)).fetchone():
        return True
    row = db.execute('SELECT suggestion_id,session_job_id,started_at FROM preparation_runs WHERE job_id=?', (str(run_id),)).fetchone()
    if not row:
        return False
    open_run(db, run_id, 'preparation', row[2] or at, SESSIONS['preparation'] + str(row[1] or run_id), None, row[0],
             _todo(db, run_id)[1])
    open_attempt(db, run_id, row[2] or at, {'provider': UNKNOWN, 'model': UNKNOWN, 'effort': UNKNOWN})
    add_turn(db, run_id, 'start', None, row[2] or at, 'start', 'service', 'not_captured', row[0])
    return True


def _saved(db, run_id, call, at):
    """A result the run saved, from its journaled call: the reply it wrote, or what it stopped to ask."""
    try:
        params = json.loads(call['params']) if isinstance(call['params'], str) else call['params']
    except (TypeError, ValueError):
        return False
    args = params.get('args') if isinstance(params, dict) and isinstance(params.get('args'), dict) else None
    if args is None or params.get('action') not in ('prepare', 'preparation_blocked'):
        return False
    suggestion_id = db.execute('SELECT suggestion_id FROM runs WHERE id=?', (str(run_id),)).fetchone()[0]
    if args.get('suggestion_id') != suggestion_id:
        return False
    ref = 'call:' + preparation_state.call_ref({'job_id': str(run_id), 'call_id': call['call_id']})[:24]
    if params['action'] == 'prepare':
        text = args.get('reply') if str(args.get('reply') or '').strip() else args.get('body')
        return add_turn(db, run_id, 'reply', text if isinstance(text, str) else '', call['started_at'] or at, ref, 'result',
                        '' if isinstance(text, str) and text.strip() else 'not_applicable', suggestion_id)
    asked = [str(args.get(k)) for k in ('reason', 'details') if isinstance(args.get(k), str) and args[k].strip()]
    questions = args.get('questions') if isinstance(args.get('questions'), list) else []
    asked += [str(q.get('question') if isinstance(q, dict) else q) for q in questions[:3] if (q.get('question') if isinstance(q, dict) else q)]
    return add_turn(db, run_id, 'asked', '\n'.join(asked), call['started_at'] or at, ref, 'result', '' if asked else 'not_applicable', suggestion_id)


def _saved_all(db, run_id, at):
    for call in db.execute("SELECT call_id,params,started_at FROM preparation_calls WHERE job_id=? AND tool='assistant_signals' AND error IS NULL "
                           'ORDER BY started_at', (str(run_id),)).fetchall():
        _saved(db, run_id, call, at)


def _guarded(what, work):
    try:
        return work()
    except Exception as error:  # the record never costs a run its start, its result or its chat
        LOG.error('run record error=%s at=%s', type(error).__name__, what)
        return None


def capture(db, config, request, receipt, code_version, at):
    """After a call to the Gateway's runner (App.preparation_gateway), on its connection: a start that was admitted
    (or refused with a final answer) opens the run and keeps its start; a final receipt ends it. Never raises."""
    if not on(config) or not isinstance(receipt, dict):
        return

    def work():
        status = receipt.get('status')
        if request.get('action') == 'start' and (status == 'admitted' or status in preparation_state.TERMINAL):
            _started(db, request, code_version, at)
        if status in preparation_state.TERMINAL:
            run_id = str(request['job_id'])
            if (request.get('kind') or 'preparation') == 'preparation' and _adopt(db, run_id, at):
                _saved_all(db, run_id, at)
                ran(db, run_id)
            finish(db, run_id, status, at, receipt.get('error') or '')
    _guarded('gateway', work)


def ran(db, run_id):
    """A to-do's run ended: its steps as the chat says them (machine.chat.chat_steps_item: each line once with how
    many times, and how many steps in all), from The Machine's own journal of its tool calls (preparation_calls), on
    the run. Lines and counts only, never a call's arguments. Older runs have none and read their steps from the session."""
    from machine.chat import chat_add_step, chat_steps_item  # machine.chat reads this module's scrubber
    run = {'steps': [], 'step_keys': {}, 'step_count': 0, 'sites': {}}
    for tool, params in db.execute("SELECT tool,params FROM preparation_calls WHERE job_id=? AND tool!='browser_route' ORDER BY started_at,rowid", (run_id,)):
        try:
            chat_add_step(run, tool, json.loads(params))
        except (TypeError, ValueError):
            chat_add_step(run, tool, {})
    item = chat_steps_item(run)
    db.execute('UPDATE runs SET steps=? WHERE id=?', (json.dumps({'count': item['count'], 'steps': item['steps']}, ensure_ascii=False), str(run_id)))


def journaled(db, config, args, at):
    """After a tool call's result is journaled (App.preparation_tool_action): a saved result is the run's reply."""
    if not on(config) or args.get('error'):
        return

    def work():
        call = db.execute("SELECT call_id,params,started_at FROM preparation_calls WHERE job_id=? AND call_id=? AND tool='assistant_signals'",
                          (args['job_id'], args['call_id'])).fetchone()
        if call and _adopt(db, args['job_id'], at):
            _saved(db, args['job_id'], call, at)
    _guarded('journal', work)


def _stamp(ms, at):
    try:
        return dt.datetime.fromtimestamp(ms / 1000, dt.timezone.utc).isoformat() if ms and ms > 0 else at
    except (TypeError, ValueError, OverflowError, OSError):
        return at


def heard(db, config, suggestion_id, messages, complete, at):
    """After the chat read the session (App.card_chat): the free-text replies the chat shows of this to-do's ended
    runs, and the provider, model and token counts their messages carry. Once per run. Only what chat_items shows as a
    reply is kept: no thinking, no tool results, no working notes. A run the read didn't reach waits for the next
    read, unless the read was the whole session (complete). Returns how many runs it took in. Never raises."""
    if not on(config):
        return 0

    def work():
        waiting = [r[0] for r in db.execute("SELECT id FROM runs WHERE suggestion_id=? AND kind='preparation' AND finished_at IS NOT NULL AND heard_at IS NULL",
                                            (suggestion_id,))]
        if not waiting:
            return 0
        from machine.chat import chat_items, chat_run_keys  # machine.chat reads this module's scrubber
        rows = [m for m in messages if isinstance(m, dict)] if isinstance(messages, list) else []
        by_run = {}
        for message, key in zip(rows, chat_run_keys(rows)):
            by_run.setdefault(key, []).append(message)
        taken = 0
        for run_id in waiting:
            own = by_run.get(run_id)
            if own is None and not complete:
                continue
            for message in own or ():
                if message.get('role') != 'assistant' or isinstance(message.get('openclawStreamFallback'), dict):
                    continue
                usage = message.get('usage') if isinstance(message.get('usage'), dict) else {}
                report(db, run_id, at, message.get('provider'), message.get('model'), read_in(usage), usage.get('output'))
            for n, item in enumerate(i for i in chat_items(own or [], [], {}) if i.get('kind') == 'reply' and str(i.get('text') or '').strip()):
                add_turn(db, run_id, 'reply', item['text'], _stamp(item.get('at'), at), f'history:{n}', 'history', '', suggestion_id)
            db.execute('UPDATE runs SET heard_at=? WHERE id=?', (at, run_id))
            taken += 1
        return taken
    return _guarded('history', work) or 0


def stopped(db, config, run_id, suggestion_id, text, via, at):
    """The owner pressed Stop (App.chat_stop): what the reply had said so far, as the chat keeps it. Never raises."""
    if on(config):
        _guarded('stop', lambda: _adopt(db, run_id, at) and add_turn(
            db, run_id, 'stopped', text or '', at, 'stop', 'browser' if via == 'browser' else 'chat', '' if str(text or '').strip() else 'not_applicable', suggestion_id))


def said(db, config, args, at):
    """The plugin's report as a to-do's run ends a model call (llm_output, preparation_run_said): the provider, model,
    effort and token counts of that call, and the reply the chat shows from the run's last message (machine.chat.chat_items:
    no thinking, no working notes; the plugin sends text parts only). The reply goes under the ref the chat's own read
    uses (`history:0`), and the run counts as heard, so the chat's read, run_stamp.models and the import add nothing
    twice. An older plugin sends nothing: the run's reply stays `not_captured` until the chat is opened. Never raises."""
    if not on(config):
        return {'ok': True, 'kept': False}

    def work():
        run_id = str(args.get('job_id') or '')
        if not run_id or not _adopt(db, run_id, at):
            return False
        row = db.execute("SELECT suggestion_id FROM runs WHERE id=? AND kind='preparation'", (run_id,)).fetchone()
        if not row:
            return False
        tokens = [args.get(k) if isinstance(args.get(k), int) and not isinstance(args.get(k), bool) else None for k in ('tokens_in', 'tokens_out')]
        number = report(db, run_id, at, args.get('provider'), args.get('model'), *tokens)
        effort = _word(args.get('effort'), UNKNOWN)
        if number and effort != UNKNOWN:
            db.execute("UPDATE run_attempts SET effort=? WHERE run_id=? AND attempt=? AND effort='unknown'", (effort, run_id, number))
        parts = args.get('text') if isinstance(args.get('text'), list) else []
        content = [{'type': 'text', 'text': p['text'], **({'textSignature': p['signature']} if isinstance(p.get('signature'), str) else {})}
                   for p in parts[:50] if isinstance(p, dict) and isinstance(p.get('text'), str)]
        if content:
            from machine.chat import chat_items  # machine.chat reads this module's scrubber
            message = {'role': 'assistant', 'content': content, '__openclaw': {'runId': run_id}}
            for n, item in enumerate(i for i in chat_items([message], [], {}) if i.get('kind') == 'reply' and str(i.get('text') or '').strip()):
                add_turn(db, run_id, 'reply', item['text'], at, f'history:{n}', 'plugin', '', row[0])
        heard_at(db, run_id, at)
        return True
    return {'ok': True, 'kept': bool(_guarded('said', work))}


def filled(db, turn_id, text, gap, source):
    """A start kept `not_captured` gets what a later read found (machine/runs/run_import.py): the text, scrubbed, or why not."""
    text = str(text)[:TEXT_LIMIT] if text else None
    return db.execute("UPDATE run_turns SET text=?,gap=?,chars=?,source=? WHERE id=? AND gap='not_captured'",
                      (journal_scrub.kept(db, text), '' if text else gap, len(text or ''), source, turn_id)).rowcount


def heard_at(db, run_id, at):
    """A run's replies and models were taken in (heard, machine/runs/run_import.py): not again."""
    db.execute('UPDATE runs SET heard_at=? WHERE id=?', (at, run_id))


def renamed_reviews(db):
    """A review's run named before its session key matched the runner's (SESSIONS) gets the runner's."""
    old = 'agent:main:assistant-review-review-'
    db.execute("UPDATE runs SET session_key=?||substr(session_key,?) WHERE kind='review' AND session_key LIKE ?",
               (SESSIONS['review'], len(old) + 1, old + '%'))


# Reading it back.

def conversation(db, suggestion_id, starts=False):
    """A to-do's conversation from these rows alone, in order: [{'run_id', 'role', 'text', 'at', 'source', 'gap'}].
    As in the chat, a run's free text shows only when it saved no result. A run with no reply kept says why: `not_yet`
    while it runs, `not_captured` once it ended. starts: also each run's start message."""
    runs = {r[0]: r for r in db.execute('SELECT id,started_at,finished_at,status FROM runs WHERE suggestion_id=?', (suggestion_id,))}
    turns = [dict(zip(('run_id', 'role', 'text', 'at', 'source', 'gap', 'id'), r)) for r in db.execute(
        'SELECT run_id,role,text,at,source,gap,id FROM run_turns WHERE suggestion_id=? ORDER BY at,id', (suggestion_id,))]
    saved = {t['run_id'] for t in turns if t['source'] == 'result' and t['role'] in ('reply', 'asked')}
    out = [t for t in turns if (starts or t['role'] != 'start') and not (t['source'] in ('history', 'import', 'plugin') and t['run_id'] in saved)]
    answered = {t['run_id'] for t in out if t['role'] in ('reply', 'asked', 'stopped')}
    for run_id, run in runs.items():
        if run_id not in answered:
            out.append({'run_id': run_id, 'role': 'reply', 'text': None, 'at': run[2] or run[1], 'source': '',
                        'gap': 'not_captured' if run[2] else ('unknown' if run[3] == UNKNOWN else 'not_yet'), 'id': 0})
    out.sort(key=lambda t: (t['at'], t['id'] or 1 << 62))
    return [{k: v for k, v in t.items() if k != 'id'} for t in out]


def chat_messages(db, suggestion_id):
    """A to-do's ended runs as the chat reads a session (machine.chat.chat_items), from these rows alone: each kept
    free-text reply as an assistant message of its run. Saved results and the owner's own notes and taps come from the
    service as before. A run's steps (ran), as one message of its own that chat_items reads as they are."""
    out = []
    for run_id, started, steps in db.execute("SELECT id,started_at,steps FROM runs WHERE suggestion_id=? AND steps IS NOT NULL", (suggestion_id,)):
        steps = json.loads(steps)
        if steps['count']:
            out.append({'role': 'assistant', 'content': [], 'ownSteps': steps, 'timestamp': _ms(started), '__openclaw': {'runId': run_id}})
    for turn in conversation(db, suggestion_id):
        if turn['role'] == 'reply' and turn['text'] and turn['source'] in ('history', 'import', 'plugin'):
            out.append({'role': 'assistant', 'content': [{'type': 'text', 'text': turn['text']}], 'timestamp': _ms(turn['at']), '__openclaw': {'runId': turn['run_id']}})
    return out


def _ms(at):
    try:
        return int(dt.datetime.fromisoformat(at).timestamp() * 1000)
    except (TypeError, ValueError):
        return 0


def covered(db, suggestion_id, going=''):
    """Whether every run of this to-do has its steps here (ran), but for the one going on: a run from before reads the session for them."""
    return not db.execute('SELECT 1 FROM preparation_runs p LEFT JOIN runs r ON r.id=p.job_id WHERE p.suggestion_id=? AND p.job_id!=? AND r.steps IS NULL LIMIT 1',
                          (suggestion_id, going)).fetchone()


def with_ours(db, suggestion_id, messages):
    """What OpenClaw has of a to-do's session, and after it the runs it has nothing of: those in our own engine. Each run once."""
    from machine.chat import chat_run_keys  # machine.chat reads this module's scrubber
    rows = [m for m in messages or () if isinstance(m, dict)]
    there = set(chat_run_keys(rows))
    return rows + [m for m in chat_messages(db, suggestion_id) if m['__openclaw']['runId'] not in there]


def inputs(db, run_id):
    """Everything a run was given, as one list of references: its own rows (run_inputs), then what its prompt read of memory (memory_use under the same run id, kind `memory.<kind>`: a fact, a rule, a
    promise, a record, a message...). memory_use stays the one log of memory reads, which every reader of "was this
    ever read" uses; this is the one answer to "what did this run have". [{'kind', 'ref', 'version', 'how', 'chars',
    'at', 'score'}]."""
    out = [{**{k: r[k] for k in ('kind', 'ref', 'version', 'how', 'chars', 'at')}, 'score': None} for r in input_rows(db, run_id) if r['kind'] != SAID_IN]
    if db.execute("SELECT 1 FROM sqlite_master WHERE type='table' AND name='memory_use'").fetchone():
        out += [{'kind': 'memory.' + r[0], 'ref': r[1], 'version': '', 'how': r[2], 'chars': r[3], 'at': r[4], 'score': r[5]}
                for r in db.execute("SELECT kind,row_id,how,chars,at,score FROM memory_use WHERE run_id=? AND run_id!='' ORDER BY id", (str(run_id),))]
    return out


# Packing: an old run's inputs as one row (retention.compact), lossless. The packed row has kind `packed`; its `packed`
# column holds zlib-compressed JSON {"v": 1, "columns": PACK_COLUMNS, "rows": [[...], ...]}: every row as it was, in
# order, with its own id. So that deletes still find it in SQL, the row keeps in the clear only codes: `ref` the JSON
# list of the message ids it holds, `version` the JSON list of the prompt-part hashes it names (run_stamp keeps those
# texts while a run names them), `suggestion_id` the one to-do its rows name, `chars` how many rows it holds. Every
# reader goes through input_rows, which takes both forms; unpack turns a pack back into its rows, byte for byte.
PACKED = 'packed'
PACK_COLUMNS = ('id', 'attempt', 'kind', 'ref', 'version', 'how', 'chars', 'event_id', 'suggestion_id', 'at')
PACK_MIN = 3  # a run with fewer rows stays as it is: a pack would not be smaller


def _unpacked(blob):
    data = json.loads(zlib.decompress(blob))
    if data.get('v') != 1 or tuple(data.get('columns') or ()) != PACK_COLUMNS:
        raise ValueError('unknown pack')
    return [dict(zip(PACK_COLUMNS, row)) for row in data['rows']]


def input_rows(db, run_id):
    """A run's rows in run_inputs, packed or not, in the order they were written: [{column: value}] (PACK_COLUMNS)."""
    if not _has(db):
        return []
    out, cursor = [], db.execute('SELECT * FROM run_inputs WHERE run_id=? ORDER BY id', (str(run_id),))
    names = [d[0] for d in cursor.description]
    for row in (dict(zip(names, r)) for r in cursor.fetchall()):
        out += _unpacked(row['packed']) if row['kind'] == PACKED and row.get('packed') else [{k: row[k] for k in PACK_COLUMNS}]
    return sorted(out, key=lambda r: r['id'])


def pack(db, run_id):
    """This run's rows as one packed row; rows packed before and loose ones written since go in together. Returns how
    many rows it holds, or 0 when the run stays as it is (fewer than PACK_MIN rows, or rows that name two to-dos)."""
    rows = input_rows(db, run_id)
    loose = db.execute('SELECT count(*) FROM run_inputs WHERE run_id=? AND kind!=?', (str(run_id), PACKED)).fetchone()[0]
    todos = {r['suggestion_id'] for r in rows} - {''}
    if len(rows) < PACK_MIN or not loose or len(todos) > 1:
        return 0
    blob = zlib.compress(json.dumps({'v': 1, 'columns': PACK_COLUMNS, 'rows': [[r[c] for c in PACK_COLUMNS] for r in rows]},
                                    ensure_ascii=False, separators=(',', ':')).encode(), 9)
    if _unpacked(blob) != rows:  # lossless, checked before the rows go
        return 0
    events = sorted({r['event_id'] for r in rows if isinstance(r['event_id'], int)})
    parts = sorted({r['version'] for r in rows if r['kind'] == 'instructions' and r['version']})
    db.execute('DELETE FROM run_inputs WHERE run_id=?', (str(run_id),))
    db.execute('INSERT INTO run_inputs(run_id,attempt,kind,ref,version,how,chars,event_id,suggestion_id,at,packed) VALUES(?,1,?,?,?,?,?,NULL,?,?,?)',
               (str(run_id), PACKED, json.dumps(events), json.dumps(parts), 'zlib', len(rows), next(iter(todos), ''), min(r['at'] for r in rows), blob))
    return len(rows)


def unpack(db, run_ids):
    """These runs' packs back into their rows, each with its own id where that id is free. Returns how many rows."""
    count = 0
    for run_id in sorted({str(r) for r in run_ids or ()}):
        packs = db.execute('SELECT id,packed FROM run_inputs WHERE run_id=? AND kind=? AND packed IS NOT NULL', (run_id, PACKED)).fetchall()
        for pack_id, blob in packs:
            rows = _unpacked(blob)
            db.execute('DELETE FROM run_inputs WHERE id=?', (pack_id,))
            for row in rows:
                taken = db.execute('SELECT 1 FROM run_inputs WHERE id=?', (row['id'],)).fetchone()
                columns = PACK_COLUMNS[1:] if taken else PACK_COLUMNS
                db.execute(f"INSERT INTO run_inputs(run_id,{','.join(columns)}) VALUES(?{',?' * len(columns)})", (run_id, *(row[c] for c in columns)))
            count += len(rows)
    return count


def _packs(db, column, values):
    """Runs with a pack that names one of these to-dos (column suggestion_id) or messages (column event_id)."""
    if column == 'event_id':
        sql = ("SELECT DISTINCT i.run_id FROM run_inputs i, json_each(CASE WHEN i.kind='packed' THEN i.ref ELSE '[]' END) j "
               "WHERE i.kind='packed' AND j.value IN (SELECT value FROM json_each(?))")
    else:
        sql = "SELECT DISTINCT run_id FROM run_inputs WHERE kind='packed' AND suggestion_id IN (SELECT value FROM json_each(?))"
    return _ids(db, sql, values)


def packable(db, cutoff, closed, after='', limit=100):
    """Runs to pack tonight, by id after `after`: started before `cutoff`, ended, of no to-do or of a closed one
    (`closed`: its states), with rows not packed yet."""
    if not _has(db):
        return []
    return [r[0] for r in db.execute(
        """SELECT r.id FROM runs r WHERE r.id>? AND r.started_at<? AND (r.finished_at IS NOT NULL OR r.status!='running')
            AND (r.suggestion_id='' OR EXISTS(SELECT 1 FROM suggestions s WHERE s.id=r.suggestion_id AND s.status IN (SELECT value FROM json_each(?))))
            AND EXISTS(SELECT 1 FROM run_inputs i WHERE i.run_id=r.id AND i.kind!='packed') ORDER BY r.id LIMIT ?""",
        (str(after), cutoff, json.dumps(list(closed)), int(limit)))]


def packed_runs(db, after='', limit=100):
    """Runs with a pack, by id after `after` (to unpack them all: compact_experience off)."""
    if not _has(db):
        return []
    return [r[0] for r in db.execute("SELECT DISTINCT run_id FROM run_inputs WHERE kind='packed' AND run_id>? ORDER BY run_id LIMIT ?", (str(after), int(limit)))]


def size(db):
    """Bytes of text kept in turns, and how many runs, for the storage estimate."""
    chars, turns = db.execute('SELECT coalesce(sum(chars),0),count(*) FROM run_turns').fetchone()
    return {'chars': chars, 'turns': turns, 'runs': db.execute('SELECT count(*) FROM runs').fetchone()[0]}


# Time and deletes. Each returns how many rows went or lost their text.

def _marks(db, sql, values):  # sql: a fixed statement that reads the values as one bound JSON list
    values, count = sorted({v for v in values or () if v not in (None, '')}, key=str), 0
    for i in range(0, len(values), 500):
        part = values[i:i + 500]
        count += db.execute(sql, (json.dumps(part),)).rowcount
    return count


def _ids(db, sql, values):
    values, found = sorted({v for v in values or () if v not in (None, '')}, key=str), set()
    for i in range(0, len(values), 500):
        part = values[i:i + 500]
        found |= {r[0] for r in db.execute(sql, (json.dumps(part),))}
    return found


def nightly(connect, when, days):
    """The nightly pass (retention.run): a run left `running` with no ending receipt for SETTLE_DAYS reads `unknown`;
    with `days` (keep_experience off) runs that started longer ago go, all four tables. Returns
    'kept' or how many rows went."""
    with connect() as db:
        if not _has(db):
            return 'kept' if days is None else 0
        settle = (when.astimezone(dt.timezone.utc) - dt.timedelta(days=SETTLE_DAYS)).isoformat()
        db.execute("UPDATE run_attempts SET status='unknown' WHERE status='running' AND run_id IN (SELECT id FROM runs WHERE status='running' AND started_at<?)", (settle,))
        db.execute("UPDATE runs SET status='unknown' WHERE status='running' AND started_at<?", (settle,))
        if days is None:
            return 'kept'
        cutoff = (when.astimezone(dt.timezone.utc) - dt.timedelta(days=days)).isoformat()
        gone = [r[0] for r in db.execute('SELECT id FROM runs WHERE started_at<?', (cutoff,))]
        return forget_runs(db, gone)


def forget_runs(db, run_ids):
    """These runs go whole: turns, inputs, attempts and the run."""
    if not _has(db):
        return 0
    return sum(_marks(db, f'DELETE FROM {table} WHERE {"id" if table == "runs" else "run_id"} IN (SELECT value FROM json_each(?))', run_ids) for table in TABLES)


def forget_todos(db, suggestion_ids):
    """A to-do or its chat was deleted: its runs go whole, and any turn or input row that names it."""
    if not _has(db):
        return 0
    gone = forget_runs(db, _ids(db, 'SELECT id FROM runs WHERE suggestion_id IN (SELECT value FROM json_each(?))', suggestion_ids))
    unpack(db, _packs(db, 'suggestion_id', suggestion_ids))  # a pack that names them: its rows, so only theirs go
    return gone + sum(_marks(db, f'DELETE FROM {table} WHERE suggestion_id IN (SELECT value FROM json_each(?))', suggestion_ids) for table in ('run_turns', 'run_inputs'))


REDACT = {  # the turns that lose their text, by run (only its start) or by turn id; the ids are bound, never in the text
    'starts': "UPDATE run_turns SET text=NULL,gap='redacted',chars=0 WHERE text IS NOT NULL AND role='start' AND run_id IN (SELECT value FROM json_each(?))",
    'turns': "UPDATE run_turns SET text=NULL,gap='redacted',chars=0 WHERE text IS NOT NULL AND id IN (SELECT value FROM json_each(?))",
}


def _redact(db, which, values):
    return _marks(db, REDACT[which], values)


def _readers(db, kinds, row_ids):
    """The runs whose start read these rows of memory (memory_use, by its run id)."""
    if not db.execute("SELECT 1 FROM sqlite_master WHERE type='table' AND name='memory_use'").fetchone():
        return set()
    ids, found = sorted({str(i) for i in row_ids or ()}), set()
    for i in range(0, len(ids), 500):
        part = ids[i:i + 500]
        found |= {r[0] for r in db.execute('SELECT DISTINCT run_id FROM memory_use WHERE kind IN (SELECT value FROM json_each(?)) '
                                           'AND row_id IN (SELECT value FROM json_each(?))', (json.dumps(list(kinds)), json.dumps(part))) if r[0]}
    return found


def given(db, event_ids=(), facts=()):
    """The runs whose start was given these messages (as its to-do's, or read as related ones) or read these notes."""
    if not _has(db):
        return set()
    ids = {int(i) for i in event_ids or () if str(i).lstrip('-').isdigit()}
    packed = _ids(db, 'SELECT DISTINCT run_id FROM run_inputs WHERE event_id IN (SELECT value FROM json_each(?))', ids) | set(_packs(db, 'event_id', ids))
    return packed | _readers(db, ['signal'], ids) | _readers(db, ['fact', 'rule'], facts)


def forget_events(db, event_ids):
    """Messages that were deleted or excluded: the rows that link a run to them go, and the start message of every run
    that was given them (as its to-do's messages, or read as related ones) loses its text. Call before the memory-use
    lines of those messages go."""
    if not _has(db):
        return 0
    ids = {int(i) for i in event_ids or () if str(i).lstrip('-').isdigit()}
    unpack(db, _packs(db, 'event_id', ids))  # a pack that holds them: its rows, so the links below go and the rest stay
    runs = _ids(db, 'SELECT DISTINCT run_id FROM run_inputs WHERE event_id IN (SELECT value FROM json_each(?))', ids) | _readers(db, ['signal'], ids)
    return _marks(db, 'DELETE FROM run_inputs WHERE event_id IN (SELECT value FROM json_each(?))', ids) + _redact(db, 'starts', runs)


def forget_starts(db, run_ids):
    """The start messages of these runs lose their text: they repeat a lookup that goes (experience._handed)."""
    return _redact(db, 'starts', run_ids) if run_ids and _has(db) else 0


def forget_facts(db, fact_ids):
    """Notes that were deleted or forgotten: the start message of every run that read them loses its text. Call before
    the memory-use lines of those notes go."""
    if not _has(db):
        return 0
    return _redact(db, 'starts', _readers(db, ['fact', 'rule'], fact_ids))


def forget_mentions(db, about, cards=None):
    """Turns that name what was deleted lose their text. about(text) -> True when a text names it; cards:
    {suggestion_id: about} for to-dos about it, whose turns go on that looser test too. The texts are sealed at rest,
    so they are read through this connection and tested here."""
    if not _has(db):
        return 0
    cards, gone = cards or {}, []
    for row in db.execute('SELECT id,suggestion_id,text FROM run_turns WHERE text IS NOT NULL').fetchall():
        test = cards.get(row[1])
        if isinstance(row[2], str) and (about(row[2]) or (test and test(row[2]))):
            gone.append(row[0])
    return _redact(db, 'turns', gone)
