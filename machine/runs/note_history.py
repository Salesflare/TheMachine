"""Earlier versions of the owner's notes files (docs/intelligence.md, "Notes files keep their history").

USER.md and MEMORY.md live in the AI's workspace (OpenClaw's, today). USER.md holds the owner's rules and profile and is
put in front of every review and to-do run (openclaw-plugin/review-recovery.ts, ownerContext); MEMORY.md is what the
owner's own chat noted, which machine/learning/bring_in.py turns into facts. Both are edited in place, by the owner, by the dashboard's
profile lines, by `assistant profile` and by their chat, so until now an earlier version was gone the moment it changed,
and no run said which version it was given. This keeps each version, so it outlives an edit and a change of runtime.

- `note_versions`: one row per version seen of one file (FILES). `kind` is the file's name, `sha` the first 16 hex
  characters of the SHA-256 of its raw bytes, `text` what is kept of it (passed through journal_scrub as run records
  are, unless that is off; sealed at rest, message_seal.DERIVED), `chars` its size, `seen_at`, and `made_by`: `owner`
  (their edit of a profile line on the dashboard) or `seen` (found changed when a run started; who wrote it is not
  known). A version is kept only when it differs from the last one kept of that file, so A, B, A keeps three.
- `state` says why a row has no text: `too_large` (over LIMIT bytes: never read as text, its hash and size stay),
  `missing` (the file is not there any more), `redacted` (a delete took its words), `trimmed` (an older version past
  the budget below: its hash and size stay).
- A run is told which version it was given: a review's and a to-do run's start names USER.md's version in its inputs
  (run_record `run_inputs`, kind `notes`, ref the file's name, version its hash), as it does a fixed prompt part.

Bounded, per file: the newest KEEP_FULL versions keep their text while it fits TEXT_BUDGET characters together; older
ones keep their hash and size; past MAX_ROWS rows the oldest go. A file whose size and modification time did not
change since it was last read is not read again, and one over LIMIT bytes is hashed in chunks, never read whole.
With `keep_experience` off nothing new is kept and no run is named. Every column but `text` holds a code (a file name,
a hash, a number, a time, a fixed word), named so (tests/plain_columns.py CODE_NAME).

Deletion reaches it: Delete permanently takes every line naming the person out of every kept version (forget_mentions),
as it does from the notes under memory/; account deletion deletes the database. Exclusions and leaving a Work Fleet
do not reach it: the files are the owner's own notes, not a source's. It stays on the Machine: in the owner's full
export, not in the knowledge export, search, sharing, support reports or a connected AI's reads. Nothing reads it into
a prompt."""
from __future__ import annotations

import hashlib
import logging
from pathlib import Path
import sqlite3

from machine import journal_scrub

LOG = logging.getLogger('personal-assistant')

FILES = ('USER.md', 'MEMORY.md')
LIMIT = 200_000  # bytes of one version read and kept as text; past it, its hash and size only
KEEP_FULL = 50  # newest versions of a file that keep their text
TEXT_BUDGET = 2_000_000  # characters of text kept of one file, all its versions together
MAX_ROWS = 500  # rows of one file; past it the oldest go (hash-only rows are about 100 bytes)
MADE_BY = ('owner', 'seen')
STATES = ('too_large', 'missing', 'redacted', 'trimmed')
GIVEN = ('review', 'preparation')  # the runs the plugin puts USER.md in front of (review-recovery.ts, ownerContext)

SCHEMA = ('CREATE TABLE IF NOT EXISTS note_versions(id INTEGER PRIMARY KEY,kind TEXT NOT NULL,sha TEXT NOT NULL,text TEXT,'
          "chars INTEGER NOT NULL DEFAULT 0,seen_at TEXT NOT NULL,made_by TEXT NOT NULL,state TEXT NOT NULL DEFAULT '')")
INDEX = 'CREATE INDEX IF NOT EXISTS note_versions_kind ON note_versions(kind,id)'

_STAT = {}  # path -> (size, mtime_ns, sha) of the last read: an unchanged file is not read again


def ensure(db):
    db.execute(SCHEMA)
    db.execute(INDEX)


def on(config):
    """Kept unless the owner turned keep_experience off (docs/configuration.md)."""
    return (config or {}).get('keep_experience') is not False


def _has(db):
    return bool(db.execute("SELECT 1 FROM sqlite_master WHERE type='table' AND name='note_versions'").fetchone())


def _digest(path):
    """(sha, size) of a file read in chunks, never whole."""
    sha, size = hashlib.sha256(), 0
    with open(path, 'rb') as handle:
        while chunk := handle.read(1 << 16):
            sha.update(chunk)
            size += len(chunk)
    return sha.hexdigest()[:16], size


def _last(db, name):
    return db.execute('SELECT sha,state FROM note_versions WHERE kind=? ORDER BY id DESC LIMIT 1', (name,)).fetchone()


def _trim(db, name):
    """The budget: text for the newest KEEP_FULL versions while it fits TEXT_BUDGET, at most MAX_ROWS rows."""
    rows = db.execute('SELECT id,chars,text IS NOT NULL FROM note_versions WHERE kind=? ORDER BY id DESC', (name,)).fetchall()
    used = full = 0
    for row_id, chars, has_text in rows:
        if not has_text:
            continue
        if full < KEEP_FULL and used + chars <= TEXT_BUDGET:
            used, full = used + chars, full + 1
        else:
            db.execute("UPDATE note_versions SET text=NULL,state='trimmed' WHERE id=?", (row_id,))
    if len(rows) > MAX_ROWS:
        db.execute('DELETE FROM note_versions WHERE kind=? AND id<=?', (name, rows[MAX_ROWS][0]))


def keep(db, workspace, at, made_by='seen', config=None):
    """Keeps the current version of each notes file in workspace when it differs from the last one kept. A file that
    was never kept and is not there adds nothing, nor does a workspace that is not there. Returns the names of the
    files a version was kept for."""
    if not on(config) or made_by not in MADE_BY or not workspace or not Path(workspace).is_dir():
        return []  # no workspace (not set up, or not reachable): nothing is known about the files, so nothing is marked
    ensure(db)
    kept = []
    for name in FILES:
        path = Path(workspace) / name
        last = _last(db, name)
        try:
            if path.is_symlink() or not path.is_file():
                raise FileNotFoundError(name)
            stat = path.stat()
        except OSError:
            _STAT.pop(str(path), None)
            if last and last[1] != 'missing':
                db.execute("INSERT INTO note_versions(kind,sha,text,chars,seen_at,made_by,state) VALUES(?,'',NULL,0,?,?,'missing')", (name, at, made_by))
                kept.append(name)
            continue
        seen = _STAT.get(str(path))
        if seen and seen[:2] == (stat.st_size, stat.st_mtime_ns) and last and last[0] == seen[2] and last[1] != 'missing':
            continue  # not changed since it was last read
        try:
            if stat.st_size > LIMIT:
                sha, size = _digest(path)
                text, chars, state = None, size, 'too_large'
            else:
                raw = path.read_bytes()
                sha = hashlib.sha256(raw).hexdigest()[:16]
                text = raw.decode('utf-8')
                chars, state = len(text), ''
        except (OSError, UnicodeDecodeError):
            continue  # unreadable now: tried again at the next run
        _STAT[str(path)] = (stat.st_size, stat.st_mtime_ns, sha)
        if last and last[0] == sha and last[1] != 'missing':
            continue
        db.execute('INSERT INTO note_versions(kind,sha,text,chars,seen_at,made_by,state) VALUES(?,?,?,?,?,?,?)',
                   (name, sha, journal_scrub.kept(db, text) if text is not None else None, chars, at, made_by, state))
        _trim(db, name)
        kept.append(name)
    return kept


def current(db, name='USER.md'):
    """The hash of the last version kept of a notes file, or None (none kept, or it is missing)."""
    if not _has(db):
        return None
    last = _last(db, name)
    return last[0] if last and last[1] != 'missing' and last[0] else None


def given(db, run_id, kind, at, config=None):
    """A run the plugin puts USER.md in front of names the version it was given (run_record `run_inputs`, kind `notes`),
    once. Only a run in the record, and only while versions are kept (with keep_experience off the last one kept may
    be old). Returns True when it was named. Never raises into the run."""
    from machine.runs import run_record
    if not on(config):
        return False
    try:
        sha = current(db) if kind in GIVEN else None
        if not sha or not run_id or not db.execute('SELECT 1 FROM runs WHERE id=?', (str(run_id),)).fetchone():
            return False
        if db.execute("SELECT 1 FROM run_inputs WHERE run_id=? AND kind='notes' AND ref='USER.md'", (str(run_id),)).fetchone():
            return False
        run_record.add_input(db, run_id, 'notes', 'USER.md', at, version=sha)
        return True
    except sqlite3.Error as error:
        LOG.error('note history error=%s at=given', type(error).__name__)
        return False


def versions(db, name):
    """[{id, sha, text, chars, seen_at, made_by, state}] of a notes file, oldest first: the owner's own Machine only."""
    if not _has(db):
        return []
    return [dict(zip(('id', 'sha', 'text', 'chars', 'seen_at', 'made_by', 'state'), r)) for r in db.execute(
        'SELECT id,sha,text,chars,seen_at,made_by,state FROM note_versions WHERE kind=? ORDER BY id', (name,))]


def forget_mentions(db, about):
    """Delete permanently: every line that names the person (about(line) -> True) goes from every kept version, as from
    the notes under memory/; a version left without text says `redacted`. The texts are sealed at rest, so they are read
    through this connection and tested here. Returns how many versions changed."""
    if not _has(db):
        return 0
    changed = 0
    for row_id, text in db.execute('SELECT id,text FROM note_versions WHERE text IS NOT NULL').fetchall():
        if not isinstance(text, str):
            continue
        lines = text.splitlines(keepends=True)
        left = [line for line in lines if not about(line)]
        if len(left) == len(lines):
            continue
        rest = ''.join(left)
        if rest.strip():
            db.execute('UPDATE note_versions SET text=?,chars=? WHERE id=?', (rest, len(rest), row_id))
        else:
            db.execute("UPDATE note_versions SET text=NULL,chars=0,state='redacted' WHERE id=?", (row_id,))
        changed += 1
    return changed
