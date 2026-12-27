"""One import of the past (own_transcript, docs/intelligence.md, "The runs from before"): a to-do's runs and signal
reviews that ran before The Machine kept its own record of them (machine/runs/run_record.py) get their start message, the replies
the chat shows and the model of each try from OpenClaw's own store. Once, in small batches, resumable.

- Read-only towards OpenClaw. Its agent database (config `agent_db`, else machine.browser.AGENT_DB) is opened with
  mode=ro: the windows of a run's session (session_windows), their events (transcript_events) and the transcripts it
  archived at a reset or a delete (session_transcript_archives). A window OpenClaw moved to cold storage keeps its
  events without their bodies; those come from its cold archive (session_transcript_cold_archives: in the database, or
  `cold/<archive name>` in the sessions folder), checked against its sha256. In the sessions folder next to it
  (OpenClaw's own rule: `agents/<id>/agent/` sits beside `agents/<id>/sessions/`) only the transcript files of those
  sessions are read: `<session id>.jsonl` and its archives `.jsonl.reset.<time>` and `.jsonl.deleted.<time>`, packed
  ones (`.zst`) with Python 3.14's zstd; an older sessions.json says which session an older key had. Nothing there is
  written, moved or deleted.
- Which runs: to-do runs (preparation_runs, not a fix the Machine made without a run) and signal reviews
  (review_runs) that started before the pass began (store_fixes BEGAN) and ended, or started SETTLE_DAYS ago. A run
  that starts later is captured as it runs. With keep_experience off, only runs inside run_record.KEEP_DAYS.
- What it writes, through run_record's writers and with their rules (scrubbed, sealed at rest, once per ref):
  the run and a first try when The Machine had none (asked `unknown`, never a guess), how it ended; a to-do run's
  start message as OpenClaw kept it (a review's: its hash and size only, `not_yet`, as when captured live); the
  replies the chat shows (machine.chat.chat_items: no thinking, no tool results, no working notes), under the refs the
  chat's own read uses (`history:<n>`), so neither adds one twice; the provider, model and token counts of each
  assistant message (run_record.report: another model is a fallback try), unless a try was already reported. Source
  `import`. `run_imports` keeps, per run looked at, where its transcript was found (FOUND) and how many turns came
  in: ids, a word and a number.
- Missing is labeled, never invented: a run whose messages aren't found gets no rows of its own (its run_imports row
  says `none`, `unmatched` or `unreadable`); one found without its start has its start `not_captured`. A reply
  nothing kept shows as `not_captured` in run_record.conversation. A to-do's session whose messages name no run (an
  older OpenClaw) is used only when that session had a single run.
- Deletion wins: what the owner deleted before the import stays deleted. A to-do run's start keeps its text only
  while the to-do and every message it was made from are still there (not deleted, excluded or deleted at the
  source); and no imported text that names someone deleted permanently (an address or a full name of theirs,
  graph.forgotten) is kept. Those turns read `redacted`. A run a delete took whole is never imported again: its
  run_imports row stays.
- Bounded: BATCH runs a batch, at most SESSION_EVENTS events of one session, archives and files up to ARCHIVE_BYTES,
  the sessions folder read once a pass up to LISTING names. OpenClaw's store is read outside any write lock; each
  batch is written in one short transaction, with PAUSE between batches. It never blocks sync.
- Twice gives the same rows: a run looked at has its run_imports row and is not looked at again; turns are once per
  ref; models only on a try not yet reported. Stopped halfway, the next start goes on from there. The pass is over
  (store_fixes NAME) when no run is left.
- A pass that ended before cold archives were read (NAME without COLD) looks once more at the runs it marked
  `unmatched`: they wrote no rows of their own, so their run_imports rows go (once, AGAIN) and the pass goes on for
  them alone, under the same rules (deletes made meanwhile still win), until COLD.
- After the pass the step lines of those runs are worked out once (old_steps, store_fixes STEPS), as for a run that ends
  today: from The Machine's own journal of their tool calls, nothing from OpenClaw. A run whose reply isn't kept, or that
  went well with nothing in the journal, keeps none: its chat reads OpenClaw's session while that is there."""
from __future__ import annotations

import contextlib
import datetime as dt
import hashlib
import json
import logging
import os
from pathlib import Path
import re
import sqlite3
import time
import unicodedata

from machine.graph import core as graph
from machine.runs import preparation_state
from machine.runs import run_record
from machine.runs import run_stamp
import timeutil

LOG = logging.getLogger('personal-assistant')

NAME = 'transcript-import'           # store_fixes: the pass is over
BEGAN = 'transcript-import-began'    # store_fixes: when it began; runs that started later are captured live
COLD = 'transcript-import-cold'      # store_fixes: a pass that read cold archives is over
AGAIN = 'transcript-import-again'    # store_fixes: an earlier pass's `unmatched` runs are being looked at again
STEPS = 'transcript-old-steps'       # store_fixes: old runs have their step lines too (old_steps)
BATCH = 20                           # runs a batch
PAUSE = 2.0                          # seconds between batches
SESSION_EVENTS = 20_000              # events read of one session at most, all its windows and archives together
ARCHIVE_BYTES = 64 << 20             # an archive or a transcript file larger than this (unpacked) is not read
LISTING = 200_000                    # names read of the sessions folder, once a pass
LEGACY_BYTES = 32 << 20              # an older sessions.json larger than this is not read
FOUND = ('live', 'cold', 'archive', 'file', 'none', 'unreadable', 'unmatched')  # unmatched: its session holds no message of this run
KINDS = ('preparation', 'review')
SCHEMA = ('CREATE TABLE IF NOT EXISTS run_imports(run_id TEXT PRIMARY KEY,kind TEXT NOT NULL,found TEXT NOT NULL,'
          'turns INTEGER NOT NULL DEFAULT 0,at TEXT NOT NULL)')
EMAIL = re.compile(r'[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\.[A-Za-z]{2,}')
FILE = re.compile(r'(?P<id>[A-Za-z0-9_.-]+?)\.jsonl(?:\.(?:reset|deleted)\.[0-9TZ:.-]+(?:\.[A-Za-z0-9_-]+)?)?(?P<zst>\.zst)?')
COLD_FILE = re.compile(r'[A-Za-z0-9_-][A-Za-z0-9_.-]{0,200}')  # a cold archive's name, a plain file in cold/
ZSTD_MAGIC = b'\x28\xb5\x2f\xfd'


def ensure(db):
    run_record.ensure(db)
    db.execute(SCHEMA)


# OpenClaw's store, read-only ------------------------------------------------------------------------------------

def _text(content):
    """The text parts of a message's content (a string, or a list of parts), joined."""
    if isinstance(content, str):
        return content
    parts = [p.get('text') for p in content if isinstance(p, dict) and p.get('type') == 'text' and isinstance(p.get('text'), str)] \
        if isinstance(content, list) else []
    return '\n'.join(parts)


def _unpack(data, packed):
    """Transcript bytes as text: zstd-packed (Python 3.14) or plain, at most ARCHIVE_BYTES. None when it can't be read."""
    if packed:
        try:
            from compression import zstd
            reader = zstd.ZstdDecompressor()
            data = reader.decompress(data, max_length=ARCHIVE_BYTES)
            if not reader.eof:
                return None  # bigger than we read, or cut short
        except Exception:
            return None
    if len(data) > ARCHIVE_BYTES:
        return None
    try:
        return data.decode('utf-8')
    except UnicodeDecodeError:
        return None


def _lines(text):
    """The events of a transcript file or archive (JSON lines; the session's header and damaged lines skipped)."""
    out = []
    for line in text.splitlines():
        found = run_stamp.event(line, None) if line.strip() else None
        if found:
            out.append(found)
    return out


class Store:
    """OpenClaw's store for one pass: its agent database and the sessions folder beside it, read-only."""

    def __init__(self, agent_db):
        self.path = Path(agent_db).expanduser()
        parent = self.path.parent
        self.folder = parent.parent / 'sessions' if parent.name == 'agent' else parent
        self._files, self._legacy = None, None

    def exists(self):
        return self.path.exists()

    def files(self):
        """{session id: [file names]} of the transcript files in the sessions folder (LISTING names at most)."""
        if self._files is None:
            self._files = {}
            try:
                with os.scandir(self.folder) as names:
                    for n, entry in enumerate(names):
                        if n >= LISTING:
                            break
                        match = FILE.fullmatch(entry.name)
                        if match and entry.is_file(follow_symlinks=False):
                            self._files.setdefault(match['id'], []).append(entry.name)
            except OSError:
                pass
        return self._files

    def legacy(self):
        """{session key: session id} from an older OpenClaw's sessions.json, when there is one."""
        if self._legacy is None:
            self._legacy = {}
            path = self.folder / 'sessions.json'
            try:
                if path.is_file() and path.stat().st_size <= LEGACY_BYTES:
                    found = json.loads(path.read_text(encoding='utf-8'))
                    if isinstance(found, dict):
                        self._legacy = {k: str(v['sessionId']) for k, v in found.items()
                                        if isinstance(v, dict) and isinstance(v.get('sessionId'), str)}
            except (OSError, ValueError):
                pass
        return self._legacy

    def _file(self, session_id):
        """The events of a session's transcript files, oldest archive first; (events, unreadable)."""
        names = sorted(self.files().get(session_id, ()), key=lambda n: (n.endswith('.jsonl'), n))
        events, unreadable = [], False
        for name in names:
            path = self.folder / name
            try:
                if not name.endswith('.zst') and path.stat().st_size > ARCHIVE_BYTES:
                    unreadable = True
                    continue
                text = _unpack(path.read_bytes(), name.endswith('.zst'))
            except OSError:
                text = None
            if text is None:
                unreadable = True
                continue
            events += _lines(text)
        return events, unreadable

    def _cold(self, db, session_id):
        """{seq: event} of a window OpenClaw moved to cold storage (its events kept without bodies): its cold archive, in
        the database or a plain file `cold/<archive name>` in the sessions folder, whole and matching its sha256, at
        most ARCHIVE_BYTES packed and unpacked. None when there is none or it can't be read."""
        try:
            row = db.execute("SELECT archive_name,archive_sha256,raw_bytes,archive_bytes,storage,CASE WHEN storage='sqlite' THEN archive_blob END "
                             'FROM session_transcript_cold_archives WHERE session_id=?', (session_id,)).fetchone()
        except sqlite3.Error:
            return None  # an OpenClaw without cold storage
        if not row or max(row[2] or 0, row[3] or 0) > ARCHIVE_BYTES:
            return None
        name, digest, storage, data = str(row[0] or ''), str(row[1] or ''), row[4], row[5]
        if storage == 'file':
            path = self.folder / 'cold' / name
            try:
                if not COLD_FILE.fullmatch(name) or not path.is_file() or path.is_symlink() or path.stat().st_size > ARCHIVE_BYTES:
                    return None
                data = path.read_bytes()
            except OSError:
                return None
        if data is None:
            return None
        data = bytes(data)
        if hashlib.sha256(data).hexdigest() != digest.lower():
            return None
        text = _unpack(data, data[:4] == ZSTD_MAGIC)
        if text is None:
            return None
        events = {}
        for line in _lines(text):  # {"kind": "event", "row": {"seq", "event_json", ...}}; its other kinds are OpenClaw's indexes
            row = line.get('row')
            if line.get('kind') != 'event' or not isinstance(row, dict) or not isinstance(row.get('seq'), int):
                continue
            body = row.get('event_json')
            event = body if isinstance(body, dict) else run_stamp.event(body, None) if isinstance(body, str) else None
            if event:
                events[row['seq']] = event
        return events

    def read(self, key):
        """(messages in order, found) of one session key: its live windows, its archives, then its files."""
        events, found, seen, unreadable = [], set(), set(), False
        sessions = []
        if self.exists():
            try:
                with contextlib.closing(sqlite3.connect(f'file:{self.path}?mode=ro', uri=True, timeout=1)) as db:
                    tables = {r[0] for r in db.execute("SELECT name FROM sqlite_master WHERE type='table'")}
                    parts = []
                    if 'session_windows' in tables:
                        parts += [(r[1] or 0, 'live', r[0]) for r in db.execute(
                            'SELECT session_id,created_at FROM session_windows WHERE session_key=? ORDER BY created_at LIMIT ?', (key, run_stamp.WINDOWS_LIMIT))]
                    if 'session_transcript_archives' in tables:
                        parts += [(r[1] or 0, 'archive', r[0], r[2], r[3], r[4]) for r in db.execute(
                            'SELECT session_id,created_at,generation,encoding,length(archive_blob) FROM session_transcript_archives '
                            'WHERE session_key=? ORDER BY created_at LIMIT ?', (key, run_stamp.WINDOWS_LIMIT))]
                    for part in sorted(parts, key=lambda p: (p[0], p[1] == 'live')):
                        left = SESSION_EVENTS - len(events)
                        if left <= 0:
                            break
                        session_id = part[2]
                        sessions.append(session_id)
                        if part[1] == 'live' and 'transcript_events' in tables:
                            rows = db.execute('SELECT seq,event_json,event_zstd FROM transcript_events WHERE session_id=? ORDER BY seq LIMIT ?',
                                              (session_id, left)).fetchall()
                            bare = [r[0] for r in rows if r[1] is None and r[2] is None]  # moved to cold storage
                            cold = (self._cold(db, session_id) if 'session_transcript_cold_archives' in tables else None) if bare else {}
                            if cold is None or any(seq not in cold for seq in bare):
                                unreadable = True  # a window only half there is not read at all
                                continue
                            got = {seq: run_stamp.event(t, p) for seq, t, p in rows if t is not None or p is not None}
                            unreadable |= any(g is None for g in got.values())
                            ordered = [got.get(seq) or cold.get(seq) for seq in sorted(set(got) | set(cold))][:left]
                            if any(ordered):
                                events += [g for g in ordered if g]
                                found.add('cold' if any(not got.get(seq) for seq in cold) else 'live')
                                seen.add(session_id)
                        elif part[1] == 'archive' and session_id not in seen:
                            if (part[5] or 0) > ARCHIVE_BYTES:
                                unreadable = True
                                continue
                            blob = db.execute('SELECT archive_blob FROM session_transcript_archives WHERE session_id=? AND generation=?',
                                              (session_id, part[3])).fetchone()
                            text = _unpack(bytes(blob[0]), part[4] == 'zstd') if blob and blob[0] is not None else None
                            if text is None:
                                unreadable = True
                                continue
                            events += _lines(text)[:left]
                            found.add('archive')
                            seen.add(session_id)
            except sqlite3.Error:
                unreadable = True
        legacy = self.legacy().get(key)
        for session_id in dict.fromkeys(sessions + ([legacy] if legacy else [])):
            if session_id in seen or len(events) >= SESSION_EVENTS:
                continue
            got, bad = self._file(session_id)
            unreadable |= bad
            if got:
                events += got[:SESSION_EVENTS - len(events)]
                found.add('file')
                seen.add(session_id)
        messages = [e['message'] for e in events if isinstance(e.get('message'), dict) and e.get('type', 'message') == 'message']
        word = next((w for w in ('cold', 'live', 'archive', 'file') if w in found),'unreadable' if unreadable else 'none')
        return messages, word


# Which messages are whose ----------------------------------------------------------------------------------------

def split(messages, kind):
    """{run id or '': (start message or None, [its messages])} of one session. A review's session is its run's alone
    (key ''); a to-do's session holds each of its runs, told apart as the chat tells them (machine.chat.chat_run_keys).
    A run's start is the prompt OpenClaw kept just before its first message, or one it names the run on. A session
    whose messages name no run at all (an older OpenClaw) is key '' too: step uses it only for a session of one run."""
    from machine.chat import chat_run_keys
    keys = chat_run_keys(messages)
    if kind == 'review' or not any(keys):  # an older store names no run: the session's alone, if it had one run
        start = next((m for m in messages if m.get('role') == 'user'), None)
        return {'': (start, messages)}
    starts, own, pending = {}, {}, None
    for message, key in zip(messages, keys):
        if message.get('role') == 'user':
            if key:
                starts.setdefault(key, message)
            pending = None if key else message
            continue
        if key:
            own.setdefault(key, []).append(message)
            if key not in starts and pending is not None:
                starts[key] = pending
            pending = None
    return {key: (starts.get(key), own.get(key, [])) for key in set(starts) | set(own)}


# Deletion wins ---------------------------------------------------------------------------------------------------

def names_gone(db):
    """A check, text -> True when it names someone deleted permanently: one of their addresses, or a full name of
    theirs (two to four words in a row, folded as graph.name_words folds them). Cheap when nobody was."""
    if not graph.anyone_forgotten(db):
        return lambda text: False
    gone = graph.forgotten(db)

    def names(text):
        if any(gone('email:' + address.lower()) for address in EMAIL.findall(text)):
            return True
        words = re.findall(r'[a-z]+', unicodedata.normalize('NFKD', text).encode('ascii', 'ignore').decode().casefold())
        return any(gone('name:' + ' '.join(words[i:i + n])) for n in (2, 3, 4) for i in range(len(words) - n + 1))
    return names


def given_gone(db, suggestion_id):
    """True when a to-do is gone, or a message it was made from is (deleted, excluded, or deleted at its source)."""
    row = db.execute('SELECT event_ids FROM suggestions WHERE id=?', (suggestion_id,)).fetchone()
    if not row:
        return True
    try:
        ids = sorted({int(i) for i in json.loads(row[0] or '[]')})[:run_record.EVENTS_LIMIT]
    except (TypeError, ValueError):
        return True
    if not ids:
        return False
    have = db.execute(f"SELECT count(*) FROM events WHERE deleted=0 AND id IN ({','.join('?' * len(ids))})", ids).fetchone()[0]
    return have != len(ids)


# The pass --------------------------------------------------------------------------------------------------------

def _candidates(db, began, settled, since, limit):
    """[(kind, run id, to-do, session key, started, finished, status)] not looked at yet, to-dos first, oldest first."""
    tables = {r[0] for r in db.execute("SELECT name FROM sqlite_master WHERE type='table'")}
    out = []
    if 'preparation_runs' in tables:
        out += [('preparation', r[0], r[1], run_record.SESSIONS['preparation'] + (r[2] or r[0]), r[3], r[4], r[5]) for r in db.execute(
            "SELECT job_id,suggestion_id,session_job_id,started_at,finished_at,status FROM preparation_runs p WHERE started_at<? AND started_at>=? "
            "AND status!='machine_fix' AND (finished_at IS NOT NULL OR started_at<?) AND NOT EXISTS(SELECT 1 FROM run_imports i WHERE i.run_id=p.job_id) "
            'ORDER BY started_at,job_id LIMIT ?', (began, since, settled, limit))]
    if 'review_runs' in tables and len(out) < limit:
        out += [('review', r[0], '', run_record.SESSIONS['review'] + r[0], r[1], r[2], r[3]) for r in db.execute(
            'SELECT run_id,started_at,finished_at,status FROM review_runs r WHERE started_at<? AND started_at>=? '
            'AND (finished_at IS NOT NULL OR started_at<?) AND NOT EXISTS(SELECT 1 FROM run_imports i WHERE i.run_id=r.run_id) '
            'ORDER BY started_at,run_id LIMIT ?', (began, since, settled, limit - len(out)))]
    return out


def _start(db, run, start, clean, gone, at):
    """The run's start turn: added, or a `not_captured` one filled. Returns how many turns came in (0 or 1)."""
    kind, run_id, todo, started = run[0], run[1], run[2], run[4]
    text = _text(start.get('content')) if start else ''
    kept = db.execute("SELECT id,gap FROM run_turns WHERE run_id=? AND ref='start'", (run_id,)).fetchone()
    if kept and kept[1] != 'not_captured':
        return 0  # captured as it ran, or labeled already
    if text.strip() and not db.execute("SELECT 1 FROM run_inputs WHERE run_id=? AND kind='prompt'", (run_id,)).fetchone():
        run_record.add_input(db, run_id, 'prompt', 'start', at, hashlib.sha256(text.encode()).hexdigest()[:16], 'import', chars=len(text))
        if todo:  # what reaches the start when one of them goes (run_record.forget_events)
            run_record.add_input(db, run_id, 'todo', todo, at, how='import', suggestion_id=todo)
            row = db.execute('SELECT event_ids FROM suggestions WHERE id=?', (todo,)).fetchone()
            try:
                events = [int(i) for i in json.loads(row[0] or '[]')][:run_record.EVENTS_LIMIT] if row else []
            except (TypeError, ValueError):
                events = []
            for event in events:
                run_record.add_input(db, run_id, 'event', event, at, '', 'import', event, todo)
    if kind != 'preparation':
        gap = 'not_yet' if text.strip() else 'not_captured'
        text = None
    elif not text.strip():
        gap, text = 'not_captured', None
    elif not clean or gone(text):
        gap, text = 'redacted', None
    else:
        gap = ''
    if kept:
        if text is None and gap == 'not_captured':
            return 0
        return run_record.filled(db, kept[0], text, gap, 'import')
    return int(run_record.add_turn(db, run_id, 'start', text, started or at, 'start', 'import', gap, todo))


def _keep(db, run, messages, gone, at):
    """What one run gets from its own messages in its session. Returns how many turns came in."""
    kind, run_id, todo, key, started, finished, status = run
    start, own = messages
    if not db.execute('SELECT 1 FROM runs WHERE id=?', (run_id,)).fetchone():
        decision = run_record._todo(db, run_id)[1] if kind == 'preparation' else ''
        run_record.open_run(db, run_id, kind, started or at, key, None, todo, decision)
        run_record.open_attempt(db, run_id, started or at, {'provider': run_record.UNKNOWN, 'model': run_record.UNKNOWN, 'effort': run_record.UNKNOWN})
    if finished and status in preparation_state.TERMINAL:
        run_record.finish(db, run_id, status, finished)
    clean = kind != 'preparation' or not given_gone(db, todo)
    turns = _start(db, run, start, clean, gone, at)
    if db.execute('SELECT heard_at FROM runs WHERE id=?', (run_id,)).fetchone()[0]:
        return turns  # the chat's own read took its replies and models already
    last = db.execute('SELECT basis FROM run_attempts WHERE run_id=? ORDER BY attempt DESC LIMIT 1', (run_id,)).fetchone()
    if not last or last[0] != 'reported':
        for message in own:
            if message.get('role') == 'assistant' and not isinstance(message.get('openclawStreamFallback'), dict):
                usage = message.get('usage') if isinstance(message.get('usage'), dict) else {}
                run_record.report(db, run_id, at, message.get('provider'), message.get('model'), run_record.read_in(usage), usage.get('output'))
    from machine.chat import chat_items
    for n, item in enumerate(i for i in chat_items(own, [], {}) if i.get('kind') == 'reply' and str(i.get('text') or '').strip()):
        text = item['text'] if clean and not gone(item['text']) else None
        turns += run_record.add_turn(db, run_id, 'reply', text, run_record._stamp(item.get('at'), finished or at), f'history:{n}', 'import',
                                     '' if text else 'redacted', todo)
    run_record.heard_at(db, run_id, at)
    return turns


def begin(store):
    """The pass's start time, once (store_fixes BEGAN); and the session key a review's run was given before it was
    named as the runner names it (run_record.SESSIONS) put right."""
    store.mark_fix_done(BEGAN)
    with store.connect() as db:
        db.execute('BEGIN IMMEDIATE')
        ensure(db)
        run_record.renamed_reviews(db)
        return db.execute('SELECT at FROM store_fixes WHERE name=?', (BEGAN,)).fetchone()[0]


def again(store):
    """Once, after a pass that ended before cold archives were read (store_fixes NAME without COLD): the runs it marked
    `unmatched` (no rows of their own) are looked at again (AGAIN), and the pass goes on until COLD. Returns how many."""
    if not store.fix_done(NAME) or store.fix_done(COLD) or store.fix_done(AGAIN):
        return 0
    with store.connect() as db:
        db.execute('BEGIN IMMEDIATE')
        ensure(db)
        gone = db.execute("DELETE FROM run_imports WHERE found='unmatched' AND turns=0").rowcount
    store.mark_fix_done(AGAIN)  # stopped before this: the same runs again, nothing else
    return gone


def _one_run(db, session_key):
    """Whether a to-do's session was used by one run only (an older store's messages name none)."""
    session = session_key[len(run_record.SESSIONS['preparation']):]
    return db.execute('SELECT count(*) FROM preparation_runs WHERE coalesce(nullif(session_job_id,\'\'),job_id)=?', (session,)).fetchone()[0] == 1


def step(store, openclaw, config, now, began, batch=BATCH):
    """One batch: read the sessions of up to `batch` runs (no lock held), then keep what they hold in one short
    transaction. Returns how many runs were looked at; 0 once none is left."""
    when = dt.datetime.fromisoformat(now)
    settled = (when - dt.timedelta(days=run_record.SETTLE_DAYS)).isoformat()
    since = '' if (config or {}).get('keep_experience', True) is not False else (when - dt.timedelta(days=run_record.KEEP_DAYS)).isoformat()
    with store.connect() as db:
        runs = _candidates(db, began, settled, since, batch)
    if not runs:
        return 0
    sessions = {}
    for run in runs:
        if run[3] not in sessions:
            sessions[run[3]] = openclaw.read(run[3])
    with store.connect() as db:
        db.execute('BEGIN IMMEDIATE')
        gone = names_gone(db)
        for run in runs:
            if db.execute('SELECT 1 FROM run_imports WHERE run_id=?', (run[1],)).fetchone():
                continue  # another pass took it meanwhile
            messages, found = sessions[run[3]]
            parts = split(messages, run[0]) if messages else {}
            mine = parts.get(run[1]) if run[0] == 'preparation' else parts.get('')
            if mine is None and run[0] == 'preparation' and set(parts) == {''} and _one_run(db, run[3]):
                mine = parts['']
            turns = _keep(db, run, mine, gone, now) if mine else 0
            db.execute('INSERT INTO run_imports(run_id,kind,found,turns,at) VALUES(?,?,?,?,?)',
                       (run[1], run[0], found if mine or found in ('none', 'unreadable') else 'unmatched', turns, now))
    return len(runs)


def run(store, config, stop=None, now=None, agent_db=None, batch=BATCH, pause=None, batches=None):
    """The pass, from where it was. Returns {'state', 'runs', 'turns'}: state is 'done' (now), 'off' (own_transcript
    off), 'waiting' (no OpenClaw store here yet) or 'stopped' (the service is stopping, or `batches` ran). None when
    it was over before this call."""
    if store.fix_done(NAME) and store.fix_done(COLD):
        return None
    if not run_record.on(config):
        return {'state': 'off', 'runs': 0, 'turns': 0}
    if agent_db is None:
        from machine.browser import AGENT_DB
        agent_db = (config or {}).get('agent_db') or AGENT_DB
    openclaw = Store(agent_db)
    if not openclaw.exists() and not openclaw.folder.exists():
        return {'state': 'waiting', 'runs': 0, 'turns': 0}
    pause = PAUSE if pause is None else pause
    again(store)
    began = begin(store)
    ran, state = 0, 'stopped'
    while not (stop is not None and stop.is_set()) and (batches is None or ran < batches):
        took = step(store, openclaw, config, now or timeutil.now(), began, batch)
        ran += 1
        if not took:
            store.mark_fix_done(NAME)
            store.mark_fix_done(COLD)
            state = 'done'
            break
        if pause:
            stop.wait(pause) if stop is not None else time.sleep(pause)
    return {'state': state, **progress(store)}


def old_steps(store, config, stop=None, batch=BATCH, pause=None):
    """Once, after the pass: the step lines of to-do runs that ended before those were kept, so their chats need no OpenClaw.
    How many runs got theirs; None when it was done before, or the record is off."""
    if store.fix_done(STEPS) or not run_record.on(config):
        return None
    after, filled = '', 0
    while not (stop is not None and stop.is_set()):
        with store.connect() as db:
            ids = [row[0] for row in db.execute(
                "SELECT r.id FROM runs r JOIN preparation_runs p ON p.job_id=r.id WHERE r.id>? AND r.steps IS NULL AND p.finished_at IS NOT NULL AND (p.status!='ok' OR ("
                "EXISTS(SELECT 1 FROM run_turns t WHERE t.run_id=r.id AND t.role IN ('reply','asked')) AND EXISTS(SELECT 1 FROM preparation_calls c WHERE c.job_id=r.id))) "
                'ORDER BY r.id LIMIT ?', (after, batch))]
            for run_id in ids:
                run_record.ran(db, run_id)
        if not ids:
            store.mark_fix_done(STEPS)
            return filled
        after, filled = ids[-1], filled + len(ids)
        if stop is not None:
            stop.wait(PAUSE if pause is None else pause)
    return filled


def progress(store):
    """{'runs', 'turns', 'found': {word: runs}} of the pass so far."""
    with store.connect() as db:
        if not db.execute("SELECT 1 FROM sqlite_master WHERE type='table' AND name='run_imports'").fetchone():
            return {'runs': 0, 'turns': 0, 'found': {}}
        runs, turns = db.execute('SELECT count(*),coalesce(sum(turns),0) FROM run_imports').fetchone()
        return {'runs': runs, 'turns': turns, 'found': dict(db.execute('SELECT found,count(*) FROM run_imports GROUP BY found').fetchall())}
