"""Do it result files kept as records (docs/intelligence.md, "Result files kept as records").

A Do it run writes its longer results (a draft with its sources, a plan, a report) as files in the AI's workspace under
memory/assistant/ (OpenClaw's, today), and its saved result links them; the dashboard opens them from there
(Store.result_document). The workspace is edited in place and can be replaced with the runtime, so until now an
earlier version was gone the moment it changed, and every version was gone with the workspace. This keeps them.

- `result_files`: one row per version seen of one file one to-do linked: the to-do (`suggestion_id`), the Do it run
  that saved it when known (`job_id`), the file's `path` under the workspace, `sha` (the first 16 hex characters of the
  SHA-256 of what is kept: the text, or the bytes when no text is), its `size` in bytes, `seen_at`, `how` it was seen
  (HOW) and the text. `path` and `text` are sealed at rest (message_seal.DERIVED): a file's name can name someone.
  A version is kept only when it differs from the last one kept of that file for that to-do, so A, B, A keeps three.
- `gap` says why a row has no text: `too_large` (over LIMIT bytes), `binary` (not UTF-8 text, a PDF say: its hash and
  size only, since a delete could not take a person's words out of it), `trimmed` (an older version past a budget:
  hash and size only), `redacted` (a delete took all its words). `mtime` is the file's change time (ns) when read,
  0 while it was too fresh to trust: a file with the size and time of its last version is taken as unchanged, unread.
- Only the kinds the dashboard opens (SUFFIXES) are kept, and never a key or credential: a file named like one
  (`credential_name`) is not read at all, and the text kept passes the same scrubber as run records (journal_scrub,
  unless that setting is off): a key, token or password in it is kept as `[redacted:secret]`.
- When: as a Do it run saves a result (prepare_action) and as it ends (preparation_run_step), for the files its to-do
  links (`links`). Once, the files linked before this existed (`backfill`, paced, read-only).

Read-only towards the workspace: a file is read, never written, moved or deleted; a link that leaves memory/assistant/
(a `..`, a symlink out) is not followed. Bounded (`_trim`, older text dropped first): LIMIT bytes of text a version;
the newest KEEP_FULL versions of a file keep their text, at most MAX_ROWS rows a file and TODO_ROWS a to-do; TODO_BUDGET
bytes of text a to-do and BUDGET a Machine. So whatever runs, one to-do holds at most 8 MB of text and 200 rows, and a
Machine at most 256 MB of text; a trimmed row is about 100 bytes. Nothing is pruned by time; with `keep_experience`
off nothing new is kept.

Deletion reaches it: the rows go with their to-do (inventory LINKS todo:suggestion_id, job:job_id), so Work Fleet
removal and every path that deletes a to-do take them; Delete permanently takes every line naming the person out of
every kept version (forget_mentions), as it does from the files themselves, and a row whose path names them goes;
text that names someone deleted before is never kept (run_import.names_gone). Account deletion deletes the database.
It stays on the Machine: in the owner's full export, not in the knowledge export, sharing or support reports. The
dashboard reads it to open a linked file the workspace no longer has (`kept`). The newest version a run produced
(its saved result links it) that is a report, research or plan is found by later work (machine/search/result_search.py: a later
preparation, a routine, Ask and, with Messages on, a connected AI), marked as an AI's conclusion; its parts go with
the version."""
from __future__ import annotations

import hashlib
import json
import logging
import os
from pathlib import Path
import re
import sqlite3
import time
from urllib.parse import unquote

from machine import journal_scrub
import timeutil

LOG = logging.getLogger('personal-assistant')

ROOT = 'memory/assistant'
SUFFIXES = ('.md', '.txt', '.pdf')  # the kinds the dashboard opens (Store.suggestion_result); no other file is kept
LIMIT = 256 * 1024          # bytes of one version kept as text; past it, its hash and size only
FILES_PER_TODO = 20         # files of one to-do looked at a time
KEEP_FULL = 10              # newest versions of one file of one to-do that keep their text
MAX_ROWS = 50               # rows of one file of one to-do; past it the oldest go
TODO_ROWS = 200             # rows of one to-do; past it the oldest go
TODO_BUDGET = 8 * 1024 * 1024    # bytes of text kept of one to-do, newest first; older text is trimmed
BUDGET = 256 * 1024 * 1024  # bytes of text kept on one Machine, newest first; older text is trimmed
FRESH = 2 * 10**9           # ns: a change time this close to the read is not trusted to tell a change (same tick)
FORGET_BATCH = 200          # versions a Delete permanently reads at a time
HOW = ('saved', 'finished', 'import')  # a result was saved, its run ended, the one import of the files from before
GAPS = ('too_large', 'binary', 'trimmed', 'redacted')
NAME = 'result-files-import'  # store_fixes: the one import of the files from before is over
BATCH = 25                  # to-dos a batch of that import
PAUSE = 2.0                 # seconds between its batches
_CREDENTIAL = re.compile(r'(?:^|[^a-z0-9])(?:env|dotenv|secrets?|credentials?|creds|tokens?|passwords?|passwd|htpasswd|netrc|'
                         r'npmrc|pgpass|pem|p12|pfx|kdbx|keystore|id_(?:rsa|dsa|ecdsa|ed25519)|ssh|'
                         r'(?:api|private|secret|access|ssh|signing)[^a-z0-9]?keys?)(?:[^a-z0-9]|$)')

SCHEMA = ('CREATE TABLE IF NOT EXISTS result_files(id INTEGER PRIMARY KEY,suggestion_id TEXT NOT NULL,job_id TEXT,'
          "path TEXT NOT NULL,sha TEXT NOT NULL,size INTEGER NOT NULL DEFAULT 0,mtime INTEGER NOT NULL DEFAULT 0,"
          "seen_at TEXT NOT NULL,how TEXT NOT NULL,text TEXT,gap TEXT NOT NULL DEFAULT '')")
INDEX = 'CREATE INDEX IF NOT EXISTS result_files_todo ON result_files(suggestion_id,id)'


def ensure(db):
    db.execute(SCHEMA)
    db.execute(INDEX)


def on(config):
    """Kept unless the owner turned keep_experience off (docs/configuration.md)."""
    return (config or {}).get('keep_experience') is not False


def _has(db):
    return bool(db.execute("SELECT 1 FROM sqlite_master WHERE type='table' AND name='result_files'").fetchone())


def _sha(data):
    return hashlib.sha256(data).hexdigest()[:16]


def links(texts):
    """The result files these texts link (machine.cards.RESULT_FILE, as the dashboard finds them), in order, once each:
    paths under memory/assistant/ with no `..`."""
    from machine.cards import RESULT_FILE
    found = []
    for text in texts:
        for match in RESULT_FILE.findall(str(text or '')):
            path = match.split('](')[0].rstrip('.,;]')  # [memory/assistant/a.md](memory/assistant/a.md)
            if '..' not in path.split('/') and path not in found:
                found.append(path)
    return found[:FILES_PER_TODO]


def unwritten(db, workspace, suggestion_id, texts):
    """What is wrong with a save that links result files nobody wrote, a line each: the to-do would offer a file that isn't
    there. Not for a file that was there before (its kept version is served), nor when the workspace can't be seen from here."""
    if not Path(workspace).is_dir():
        return []
    named = dict.fromkeys(unquote(re.split('[#?`*]', path)[0]) for path in links(texts))  # without what a link or Markdown adds
    return [f"{path} does not exist: write it first, or leave it out and don't say you made it"
            for path in named if missing(workspace, path) and not has(db, suggestion_id, path)]


def _file(workspace, path):
    """The file a link names, when it is a regular file inside memory/assistant/ of the workspace; else None."""
    try:
        base = (Path(workspace) / ROOT).resolve()
        candidate = (Path(workspace) / path).resolve()
        return candidate if candidate.is_relative_to(base) and candidate.is_file() else None
    except (OSError, ValueError):
        return None


def missing(workspace, path):
    """Whether nothing is at a linked path any more (no file, no link): only then is its kept version served. A path
    with `..` or outside memory/assistant/ never is."""
    parts = str(path).split('/')
    if '..' in parts or not str(path).startswith(ROOT + '/'):
        return False
    target = Path(workspace) / path
    return not target.exists() and not target.is_symlink()


def credential_name(path):
    """Whether a file's name says it holds a key or credential (.env, id_ed25519, api-key.txt, credentials.md, a
    hidden file): never kept, whatever is in it."""
    name = Path(str(path)).name.lower()
    return name.startswith('.') or bool(_CREDENTIAL.search(name))


def kind_kept(path):
    """Whether a linked file is of a kind kept: one the dashboard opens, not named like a key or credential."""
    return Path(str(path)).suffix.lower() in SUFFIXES and not credential_name(path)


def read(workspace, path, last=None):
    """{'sha', 'size', 'mtime', 'text', 'gap'} of a linked file as it is now, read once through one handle; None when
    it is not there or not of a kind kept (kind_kept). last: {'size', 'mtime'} of its last
    version kept; when the file still has both, it is taken as unchanged and not read: {'same': True, ...}."""
    if not kind_kept(path):
        return None
    found = _file(workspace, path)
    if found is None:
        return None
    try:
        with found.open('rb') as handle:
            info = os.fstat(handle.fileno())
            mtime = info.st_mtime_ns if info.st_mtime_ns < time.time_ns() - FRESH else 0
            if last and mtime and (last['size'], last['mtime']) == (info.st_size, mtime):
                return {'same': True, 'size': info.st_size, 'mtime': mtime}
            data = handle.read(LIMIT + 1)
            if len(data) > LIMIT:
                digest, size = hashlib.sha256(data), len(data)
                for chunk in iter(lambda: handle.read(1 << 20), b''):
                    digest.update(chunk)
                    size += len(chunk)
                return {'sha': digest.hexdigest()[:16], 'size': size, 'mtime': mtime, 'text': None, 'gap': 'too_large'}
    except OSError:
        return None
    try:
        text = data.decode('utf-8')
    except UnicodeDecodeError:
        text = None
    if text is None or '\x00' in text:
        return {'sha': _sha(data), 'size': len(data), 'mtime': mtime, 'text': None, 'gap': 'binary'}
    return {'sha': _sha(data), 'size': len(data), 'mtime': mtime, 'text': text, 'gap': ''}


def _without(text, names):
    """The text without the lines that name someone deleted permanently (names(line) -> True)."""
    lines = text.splitlines(keepends=True)
    left = [line for line in lines if not names(line)]
    return text if len(left) == len(lines) else ''.join(left)


def _trim(db, suggestion_id):
    """The budgets, newest first, older text dropped first (`trimmed`: hash and size stay): per file the newest
    KEEP_FULL versions keep their text and MAX_ROWS rows stay; per to-do TODO_BUDGET bytes of text and TODO_ROWS rows;
    per Machine BUDGET bytes of text. Reads ids, paths and sizes only, never text."""
    rows = db.execute('SELECT id,path,size,text IS NOT NULL FROM result_files WHERE suggestion_id=? ORDER BY id DESC',
                      (suggestion_id,)).fetchall()
    per_file, used, trim, drop = {}, 0, [], []
    for n, (row_id, path, size, has_text) in enumerate(rows):
        seen = per_file[path] = per_file.get(path, 0) + 1
        if n >= TODO_ROWS or seen > MAX_ROWS:
            drop.append(row_id)
        elif has_text:
            if seen <= KEEP_FULL and used + size <= TODO_BUDGET:
                used += size
            else:
                trim.append(row_id)
    db.executemany("UPDATE result_files SET text=NULL,gap='trimmed' WHERE id=?", [(i,) for i in trim])
    db.executemany('DELETE FROM result_files WHERE id=?', [(i,) for i in drop])
    if _used(db) > BUDGET:
        used, trim = 0, []
        for row_id, size in db.execute('SELECT id,size FROM result_files WHERE text IS NOT NULL ORDER BY id DESC'):
            if used + size <= BUDGET:
                used += size
            else:
                trim.append(row_id)
        db.executemany("UPDATE result_files SET text=NULL,gap='trimmed' WHERE id=?", [(i,) for i in trim])


def _last(db, suggestion_id, path):
    """{'id', 'sha', 'size', 'mtime'} of the newest version kept of this to-do's file, or None (no text is read)."""
    for row in db.execute('SELECT id,path,sha,size,mtime FROM result_files WHERE suggestion_id=? ORDER BY id DESC', (suggestion_id,)):
        if row[1] == path:
            return {'id': row[0], 'sha': row[2], 'size': row[3], 'mtime': row[4]}
    return None


def lasts(db, suggestion_id, paths):
    """{path: _last} of a to-do's files, for read() to leave unchanged ones unread."""
    return {p: _last(db, suggestion_id, p) for p in paths} if _has(db) else {}


def _used(db):
    """Bytes of text kept on this Machine (sizes only: no text is read)."""
    return db.execute('SELECT COALESCE(SUM(size),0) FROM result_files WHERE text IS NOT NULL').fetchone()[0]


def record(db, suggestion_id, job_id, path, found, at, how, names=None, own=False):
    """Keeps one version of a to-do's file when it differs from the last one kept, then trims older ones to the budgets
    (_trim). found: read(). Its text passes journal_scrub (secrets become [redacted:secret]). names: a check for
    someone deleted permanently (run_import.names_gone); their lines are never kept. own: the version this run
    produced (its saved result links it, read as it saves): only such a version is found by later work
    (result_search.index). Returns whether a row was written."""
    if not found or found.get('same') or how not in HOW or not db.execute('SELECT 1 FROM suggestions WHERE id=?', (suggestion_id,)).fetchone():
        return False
    if names is not None and names(path):
        return False
    text, sha, gap = found['text'], found['sha'], found['gap']
    if text is not None and names is not None:
        clean = _without(text, names)
        if clean != text:
            text, sha = clean, _sha(clean.encode())
    if text is not None:
        scrubbed = journal_scrub.kept(db, text)
        if scrubbed != text:
            text, sha = scrubbed, _sha(scrubbed.encode())
    last = _last(db, suggestion_id, path)
    if last and last['sha'] == sha:
        if found['mtime'] and last['mtime'] != found['mtime']:  # the same, now with a time to trust: not read next time
            db.execute('UPDATE result_files SET mtime=?,size=? WHERE id=?', (found['mtime'], found['size'], last['id']))
        return False
    row_id = db.execute('INSERT INTO result_files(suggestion_id,job_id,path,sha,size,mtime,seen_at,how,text,gap) VALUES(?,?,?,?,?,?,?,?,?,?)',
                        (suggestion_id, job_id or None, path, sha, found['size'], found['mtime'], at, how, text, gap)).lastrowid
    from machine.search import result_search  # noqa: PLC0415 - the version its run produced is what later work finds (machine/search/result_search.py)
    if own:
        result_search.index(db, row_id, own=True)
    else:
        result_search.seen(db, row_id)
    _trim(db, suggestion_id)
    return True


def linked(db, suggestion_id):
    """The files a to-do links now: in its result, and in each result its chat saved (views.chat_linked_files)."""
    from machine.store.views import chat_linked_files  # imported late: the store's views import a lot
    row = db.execute('SELECT body FROM suggestions WHERE id=?', (suggestion_id,)).fetchone()
    return links([row[0] if row else ''] + [f['path'] for f in chat_linked_files(db, suggestion_id)])


def keep(connect, workspace, suggestion_id, job_id, at, how, config, texts=()):
    """Keeps the files a to-do links (and those `texts` link) as they are now. The files are read with no write lock
    held. Never raises into the run it is called for. Returns how many versions were kept. A file `texts` link, as a
    run (job_id) saves its result (`saved`), is that run's own (record's `own`); the to-do's other links, read again,
    may hold what another run wrote under the same name since."""
    if not on(config) or not suggestion_id or not workspace:
        return 0
    mine = set(links(texts)) if how == 'saved' and job_id else set()
    try:
        with connect() as db:
            paths = links(list(texts) + linked(db, suggestion_id))
            last = lasts(db, suggestion_id, paths)
        found = {p: read(workspace, p, last.get(p)) for p in paths}
        if not any(f and not f.get('same') for f in found.values()):
            return 0
        from machine.runs import run_import
        with connect() as db:
            db.execute('BEGIN IMMEDIATE')
            ensure(db)
            names = run_import.names_gone(db)
            return sum(record(db, suggestion_id, job_id, p, f, at, how, names, p in mine) for p, f in found.items())
    except (OSError, sqlite3.Error, ValueError) as error:
        LOG.error('result files error=%s', type(error).__name__)
        return 0


def kept(db, suggestion_id, path):
    """{'text', 'sha', 'size', 'seen_at'} of the newest version kept with text of a to-do's file, or None."""
    if not _has(db):
        return None
    for row in db.execute('SELECT path,text,sha,size,seen_at FROM result_files WHERE suggestion_id=? AND text IS NOT NULL ORDER BY id DESC',
                          (suggestion_id,)):
        if row[0] == path and isinstance(row[1], str):
            return {'text': row[1], 'sha': row[2], 'size': row[3], 'seen_at': row[4]}
    return None


def has(db, suggestion_id, path):
    """Whether a version with text is kept of a to-do's file: for the to-do's view, which reads no text."""
    return _has(db) and any(r[0] == path for r in db.execute(
        'SELECT path FROM result_files WHERE suggestion_id=? AND text IS NOT NULL', (suggestion_id,)))


class Kept:
    """A kept version served as the workspace file would be (Store.result_document): name, suffix and its bytes."""

    def __init__(self, path, text):
        self.name, self.suffix, self._text = Path(path).name, Path(path).suffix, text

    def read_text(self, *_args, **_kwargs):
        return self._text

    def read_bytes(self):
        return self._text.encode('utf-8')


def versions(db, suggestion_id):
    """[{id, job_id, path, sha, size, seen_at, how, text, gap}] of a to-do, oldest first: the owner's own Machine only."""
    if not _has(db):
        return []
    keys = ('id', 'job_id', 'path', 'sha', 'size', 'seen_at', 'how', 'text', 'gap')
    return [dict(zip(keys, r)) for r in db.execute(f"SELECT {','.join(keys)} FROM result_files WHERE suggestion_id=? ORDER BY id", (suggestion_id,))]


def forget_mentions(db, about):
    """Delete permanently: every line that names the person (about(line) -> True) goes from every kept version, as from
    the files under memory/ (graph_actions.forget_in_notes); a version left without text says `redacted`, and a version
    whose path names them goes. The texts are sealed at rest, so they are read through this connection and tested
    here, FORGET_BATCH versions at a time, so no more than that is in memory at once. Returns how many versions
    changed."""
    if not _has(db):
        return 0
    changed, after = 0, 0
    while rows := _forget_batch(db, after):
        after = rows[-1][0]
        changed += _forget_rows(db, rows, about)
    return changed


def todos_gone(db, suggestion_ids):
    """Delete data (machine/connection_data.py): the results of these to-dos say what went, so every version kept of them goes, and what
    later work finds of them by trigger. Returns the paths of their files, to `remove` once this committed: not one another to-do has too."""
    if not _has(db):
        return []
    ids = json.dumps(sorted(suggestion_ids))
    paths = {p for sid in suggestion_ids for p in linked(db, sid)}
    paths |= {r[0] for r in db.execute('SELECT path FROM result_files WHERE suggestion_id IN (SELECT value FROM json_each(?))', (ids,))}
    if not paths:
        return []
    db.execute('DELETE FROM result_files WHERE suggestion_id IN (SELECT value FROM json_each(?))', (ids,))
    return sorted(paths - {r[0] for r in db.execute('SELECT path FROM result_files')})


def remove(workspace, paths):
    """These result files go from the workspace, with their lines in the index of results (README.md, which stays)."""
    index = Path(workspace) / ROOT / 'README.md'
    names = set()
    for path in paths:
        found = _file(workspace, path)
        if found is None or found.name.lower() == 'readme.md' or found.suffix.lower() not in SUFFIXES:
            continue
        found.unlink(missing_ok=True)
        names.add(found.name)
    if names and index.is_file() and not index.is_symlink():
        try:
            lines = index.read_text(encoding='utf-8').splitlines(keepends=True)
            left = [line for line in lines if not any(n in line for n in names)]
            if left != lines:
                index.write_text(''.join(left), encoding='utf-8')
        except (OSError, UnicodeDecodeError) as error:
            LOG.warning('result index error=%s', type(error).__name__)


def _forget_batch(db, after):
    return db.execute('SELECT id,path,text FROM result_files WHERE id>? ORDER BY id LIMIT ?', (after, FORGET_BATCH)).fetchall()


def _forget_rows(db, rows, about):
    changed = 0
    for row_id, path, text in rows:
        if about(path):
            db.execute('DELETE FROM result_files WHERE id=?', (row_id,))
            changed += 1
            continue
        if not isinstance(text, str):
            continue
        rest = _without(text, about)
        if rest == text:
            continue
        if rest.strip():  # its hash is the text's now, as the scrubbed file's in the workspace: not kept again
            db.execute('UPDATE result_files SET text=?,sha=? WHERE id=?', (rest, _sha(rest.encode()), row_id))
            from machine.search import result_search  # noqa: PLC0415 - what later work finds of it: what is left (machine/search/result_search.py)
            if result_search.found_in(db, row_id):
                result_search.index(db, row_id)
        else:
            db.execute("UPDATE result_files SET text=NULL,sha=?,gap='redacted' WHERE id=?", (_sha(rest.encode()), row_id))
        changed += 1
    return changed


# The one import of the files from before ------------------------------------------------------------------------

def step(store, workspace, config, at, after, batch=BATCH):
    """One batch: the next `batch` to-dos after rowid `after`, their linked files read with no lock held, then kept
    in one short transaction. Returns (the last rowid looked at, to-dos looked at, versions kept); rowid None when
    none is left."""
    from machine.runs import run_import
    with store.connect() as db:
        todos = db.execute('SELECT rowid,id FROM suggestions WHERE rowid>? ORDER BY rowid LIMIT ?', (after, batch)).fetchall()
        paths = {sid: linked(db, sid) for _, sid in todos}
        last = {sid: lasts(db, sid, ps) for sid, ps in paths.items()}
    if not todos:
        return None, 0, 0
    found = {sid: {p: read(workspace, p, last[sid].get(p)) for p in ps} for sid, ps in paths.items()}
    written = 0
    if any(f and not f.get('same') for files in found.values() for f in files.values()):
        with store.connect() as db:
            db.execute('BEGIN IMMEDIATE')
            ensure(db)
            names = run_import.names_gone(db)
            for sid, files in found.items():
                written += sum(record(db, sid, None, p, f, at, 'import', names) for p, f in files.items())
    return todos[-1][0], len(todos), written


def backfill(store, workspace, config, stop=None, now=None, batch=BATCH, pause=None, batches=None):
    """Once: the files every to-do links, as they are now, in paced batches. Twice keeps nothing twice (a version is
    kept only on a change). Returns {'state', 'todos', 'kept'}: 'done' (marked in store_fixes), 'off' (keep_experience
    off), 'waiting' (no workspace here) or 'stopped'; None when it was over before this call."""
    if store.fix_done(NAME):
        return None
    if not on(config):
        return {'state': 'off', 'todos': 0, 'kept': 0}
    if not workspace or not (Path(workspace) / ROOT).is_dir():
        return {'state': 'waiting', 'todos': 0, 'kept': 0}
    pause = PAUSE if pause is None else pause
    after, ran, todos, kept_n, state = 0, 0, 0, 0, 'stopped'
    while not (stop is not None and stop.is_set()) and (batches is None or ran < batches):
        last, looked, written = step(store, workspace, config, now or timeutil.now(), after, batch)
        ran += 1
        if last is None:
            store.mark_fix_done(NAME)
            state = 'done'
            break
        after, todos, kept_n = last, todos + looked, kept_n + written
        if pause:
            stop.wait(pause) if stop is not None else time.sleep(pause)
    return {'state': state, 'todos': todos, 'kept': kept_n}
