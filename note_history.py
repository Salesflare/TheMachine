"""Earlier versions of the owner's notes files (docs/intelligence.md, "Notes files keep their history").

USER.md and MEMORY.md live in the AI's workspace (OpenClaw's, today). USER.md holds the owner's rules and profile and is
put in front of every review and to-do run (openclaw-plugin/review-recovery.ts, ownerContext); MEMORY.md is what the
owner's own chat noted, which bring_in.py turns into facts. Both are edited in place, by the owner, by the dashboard's
profile lines, by `assistant profile` and by their chat, so until now an earlier version was gone the moment it changed,
and no run said which version it was given. This keeps each version, so it outlives an edit and a change of runtime.

- `note_versions`: one row per version seen of one file (FILES): its name, the first 16 hex characters of its SHA-256,
  the text (sealed at rest, message_seal.DERIVED), its size, when it was seen and `actor`, who is known to have written
  it: `owner` (their edit of a profile line on the dashboard) or `seen` (found changed when a run started; who wrote it
  is not known). A version is kept only when it differs from the last one kept of that file, so A, B, A keeps three.
- `gap` says why a row has no text: `too_large` (over LIMIT characters; its hash and size stay), `missing` (the file
  is not there any more), `redacted` (a delete took its words).
- A run is told which version it was given: a review's and a to-do run's start names USER.md's version in its inputs
  (run_record `run_inputs`, kind `notes`, ref the file's name, version its hash), as it does a fixed prompt part.

Bounded: two files, a version only on a change, LIMIT characters at most each. Nothing is pruned by time; with
`keep_experience` off nothing new is kept. Deletion reaches it: Delete permanently takes every line naming the person
out of every kept version (forget_mentions), as it does from the notes under memory/; account deletion deletes the
database. It stays on the Machine: in the owner's full export, not in the knowledge export, search, sharing, support
reports or a connected AI's reads. Nothing reads it into a prompt."""
from __future__ import annotations

import hashlib
import logging
from pathlib import Path
import sqlite3

LOG = logging.getLogger('personal-assistant')

FILES = ('USER.md', 'MEMORY.md')
LIMIT = 200_000  # characters of one version kept as text; past it, its hash and size only
ACTORS = ('owner', 'seen')
GAPS = ('too_large', 'missing', 'redacted')
GIVEN = ('review', 'preparation')  # the runs the plugin puts USER.md in front of (review-recovery.ts, ownerContext)

SCHEMA = ('CREATE TABLE IF NOT EXISTS note_versions(id INTEGER PRIMARY KEY,name TEXT NOT NULL,sha TEXT NOT NULL,text TEXT,'
          "chars INTEGER NOT NULL DEFAULT 0,seen_at TEXT NOT NULL,actor TEXT NOT NULL,gap TEXT NOT NULL DEFAULT '')")
INDEX = 'CREATE INDEX IF NOT EXISTS note_versions_name ON note_versions(name,id)'


def ensure(db):
    db.execute(SCHEMA)
    db.execute(INDEX)


def on(config):
    """Kept unless the owner turned keep_experience off (docs/configuration.md)."""
    return (config or {}).get('keep_experience') is not False


def _has(db):
    return bool(db.execute("SELECT 1 FROM sqlite_master WHERE type='table' AND name='note_versions'").fetchone())


def _read(path):
    """(text, None) of a notes file, (None, 'missing') when it is not there or can't be read as text."""
    try:
        if path.is_symlink() or not path.is_file():
            return None, 'missing'
        return path.read_text(encoding='utf-8'), None
    except (OSError, UnicodeDecodeError):
        return None, 'missing'


def _last(db, name):
    return db.execute('SELECT sha,gap FROM note_versions WHERE name=? ORDER BY id DESC LIMIT 1', (name,)).fetchone()


def keep(db, workspace, at, actor='seen', config=None):
    """Keeps the current version of each notes file in workspace when it differs from the last one kept. A file that
    was never kept and is not there adds nothing, nor does a workspace that is not there. Returns the names of the files a version was kept for."""
    if not on(config) or actor not in ACTORS or not workspace or not Path(workspace).is_dir():
        return []  # no workspace (not set up, or not reachable): nothing is known about the files, so nothing is marked
    ensure(db)
    kept = []
    for name in FILES:
        text, gap = _read(Path(workspace) / name)
        last = _last(db, name)
        if gap == 'missing':
            if last and last[1] != 'missing':
                db.execute("INSERT INTO note_versions(name,sha,text,chars,seen_at,actor,gap) VALUES(?,'',NULL,0,?,?,'missing')", (name, at, actor))
                kept.append(name)
            continue
        sha = hashlib.sha256(text.encode()).hexdigest()[:16]
        if last and last[0] == sha and last[1] != 'missing':
            continue
        large = len(text) > LIMIT
        db.execute('INSERT INTO note_versions(name,sha,text,chars,seen_at,actor,gap) VALUES(?,?,?,?,?,?,?)',
                   (name, sha, None if large else text, len(text), at, actor, 'too_large' if large else ''))
        kept.append(name)
    return kept


def current(db, name='USER.md'):
    """The hash of the last version kept of a notes file, or None (none kept, or it is missing)."""
    if not _has(db):
        return None
    last = _last(db, name)
    return last[0] if last and last[1] != 'missing' and last[0] else None


def given(db, run_id, kind, at):
    """A run the plugin puts USER.md in front of names the version it was given (run_record `run_inputs`, kind `notes`),
    once. Only a run in the record. Returns True when it was named. Never raises into the run."""
    import run_record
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
    """[{id, sha, text, chars, seen_at, actor, gap}] of a notes file, oldest first: the owner's own Machine only."""
    if not _has(db):
        return []
    return [dict(zip(('id', 'sha', 'text', 'chars', 'seen_at', 'actor', 'gap'), r)) for r in db.execute(
        'SELECT id,sha,text,chars,seen_at,actor,gap FROM note_versions WHERE name=? ORDER BY id', (name,))]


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
            db.execute("UPDATE note_versions SET text=NULL,chars=0,gap='redacted' WHERE id=?", (row_id,))
        changed += 1
    return changed
