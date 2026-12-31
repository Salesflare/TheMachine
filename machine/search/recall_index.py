"""Recall: the owner's notes in the workspace (MEMORY.md, USER.md, memory/**/*.md) and what was said in earlier
conversations with The Machine (run_turns, talk_lines), found by words and, where the Machine has `embeddings` on, by meaning
with that same model. What memory_search gives a run in our own engine (machine/engine/tools/memory.py).

- `step` fills it, a little at a time, from a worker (machine/app/workers.py recall_worker), never while a run waits: files that
  changed and lines not in it yet, newest first. A write transaction holds PARTS parts of a file or CHUNK lines, split before
  it begins.
- `search` only reads.
- Stored: for each part where it is (its file or line, and its number there) and the words the index matches on
  (machine/search/passages.py index_words, hashed when message protection is on), and its vector. Never its text: that is read
  from the file or the line when a part is found, so what a run gets is what is there now.
- A line deleted, emptied or changed takes its parts out at once (triggers, whoever writes); a file at the next step."""
from __future__ import annotations

import datetime as dt
import heapq
import json
from pathlib import Path

from machine.search import embeddings, passages

NOTES = ('MEMORY.md', 'USER.md')
FILE_BYTES = 4_000_000  # a longer note file isn't searched
BATCH, CHUNK = 400, 20  # files and lines of one step, and lines of one write transaction
PARTS = 100             # of a file, in one write transaction
VECTORS = 32            # parts of one step that get their vector: small, the embedding server may be this same computer
PER_DOC = passages.PER_DOC
QUERY_SECONDS = 3       # the most a search waits for its question's vector; then by words only
# where a conversation's lines are: which count, and one by id, with whose it is and which conversation
LINES = {'turn': ("SELECT id FROM run_turns t WHERE text IS NOT NULL AND role IN ('owner','reply','asked') AND NOT EXISTS"
                  "(SELECT 1 FROM recall_passages WHERE source='turn' AND ref=t.id) ORDER BY id DESC LIMIT ?",
                  'SELECT id,text,role,at,run_id FROM run_turns WHERE text IS NOT NULL AND id IN (SELECT value FROM json_each(?))'),
         'talk': ("SELECT id FROM talk_lines t WHERE NOT EXISTS(SELECT 1 FROM recall_passages WHERE source='talk' AND ref=t.id) ORDER BY id DESC LIMIT ?",
                  'SELECT id,text,role,at,talk_id FROM talk_lines WHERE id IN (SELECT value FROM json_each(?))'),
         'chat': ("SELECT id FROM main_chat t WHERE who<>'event' AND via<>'voice' AND text<>'' AND NOT EXISTS(SELECT 1 FROM recall_passages WHERE source='chat' AND ref=t.id) ORDER BY id DESC LIMIT ?",
                  "SELECT id,text,CASE who WHEN 'machine' THEN 'assistant' ELSE 'user' END,at,'chat-'||substr(at,1,10) FROM main_chat WHERE text<>'' AND id IN (SELECT value FROM json_each(?))")}
SCHEMA = (
    'CREATE TABLE IF NOT EXISTS recall_files(id INTEGER PRIMARY KEY,path TEXT NOT NULL,stamp TEXT NOT NULL)',
    # source: file, turn or talk; ref: the id there; seq: which part of it
    'CREATE TABLE IF NOT EXISTS recall_passages(id INTEGER PRIMARY KEY,source TEXT NOT NULL,ref INTEGER NOT NULL,seq INTEGER NOT NULL,'
    'hwords TEXT NOT NULL,words TEXT NOT NULL,UNIQUE(source,ref,seq))',
    'CREATE TABLE IF NOT EXISTS recall_vectors(id INTEGER PRIMARY KEY,model TEXT NOT NULL,dims INTEGER NOT NULL,vector BLOB)',  # no vector: refused
    "CREATE VIRTUAL TABLE IF NOT EXISTS recall_search USING fts5(hwords,words,content='recall_passages',content_rowid='id')",
    'CREATE TRIGGER IF NOT EXISTS recall_insert AFTER INSERT ON recall_passages BEGIN '
    'INSERT INTO recall_search(rowid,hwords,words) VALUES(new.id,new.hwords,new.words); END',
    'CREATE TRIGGER IF NOT EXISTS recall_delete AFTER DELETE ON recall_passages BEGIN '
    "INSERT INTO recall_search(recall_search,rowid,hwords,words) VALUES('delete',old.id,old.hwords,old.words); "
    'DELETE FROM recall_vectors WHERE id=old.id; END',
    'CREATE TRIGGER IF NOT EXISTS recall_file_gone AFTER DELETE ON recall_files BEGIN '
    "DELETE FROM recall_passages WHERE source='file' AND ref=old.id; END",
    'CREATE TRIGGER IF NOT EXISTS recall_turn_gone AFTER DELETE ON run_turns BEGIN '
    "DELETE FROM recall_passages WHERE source='turn' AND ref=old.id; END",
    'CREATE TRIGGER IF NOT EXISTS recall_turn_changed AFTER UPDATE OF text ON run_turns BEGIN '
    "DELETE FROM recall_passages WHERE source='turn' AND ref=old.id; END",
    'CREATE TRIGGER IF NOT EXISTS recall_talk_gone AFTER DELETE ON talk_lines BEGIN '
    "DELETE FROM recall_passages WHERE source='talk' AND ref=old.id; END",
    'CREATE TRIGGER IF NOT EXISTS recall_talk_changed AFTER UPDATE OF text ON talk_lines BEGIN '
    "DELETE FROM recall_passages WHERE source='talk' AND ref=old.id; END",
    'CREATE TRIGGER IF NOT EXISTS recall_chat_gone AFTER DELETE ON main_chat BEGIN '
    "DELETE FROM recall_passages WHERE source='chat' AND ref=old.id; END",
    'CREATE TRIGGER IF NOT EXISTS recall_chat_changed AFTER UPDATE OF text ON main_chat BEGIN '
    "DELETE FROM recall_passages WHERE source='chat' AND ref=old.id; END",
)


def ensure(db):
    """After run_turns, talk_lines and main_chat."""
    for sql in SCHEMA:
        db.execute(sql)


def clear(db):
    """Message protection turned on or off: the words are made again, by the next steps."""
    db.execute('DELETE FROM recall_files')
    db.execute('DELETE FROM recall_passages')


def note_files(workspace):
    """{path in the workspace: file} of the notes; a link that leads out of the workspace is none of them."""
    root = Path(workspace).expanduser().resolve()
    found = [root / name for name in NOTES] + sorted((root / 'memory').rglob('*.md'))
    return {file.relative_to(root).as_posix(): file for file in found if file.is_file() and file.resolve().is_relative_to(root)}


def paragraphs(text):
    """[(first line, last line, heading, text)]: a part is at most PASSAGE_CHARS and never crosses a heading."""
    out, heading, start, lines, size = [], '', 1, [], 0

    def flush(last):
        if any(line.strip() for line in lines):
            out.append((start, last, heading, '\n'.join(lines).strip()))
    for number, line in enumerate(text.splitlines(), 1):
        named = passages.HEADING.match(line)
        if named or size + len(line) > passages.PASSAGE_CHARS and lines:
            flush(number - 1)
            start, lines, size = number, [], 0
        if named:
            heading = named[2][:passages.HEAD_CHARS]
        for piece in passages.pieces(line) or ['']:
            if size + len(piece) > passages.PASSAGE_CHARS and lines:
                flush(number)
                start, lines, size = number, [], 0
            lines.append(piece)
            size += len(piece) + 1
    flush(len(text.splitlines()))
    return out


def said(text):
    """A line of conversation as the same parts."""
    return [(1, 1, '', piece) for piece in passages.pieces(' '.join(str(text or '').split())) or ['']]


# ------------------------------------------------------------------------------------------------- filling

def step(connect, workspace, conversations, settings=None):
    """One small step. True while more waits. conversations: whether they may be searched at all; settings: embeddings'."""
    done = _files(connect, workspace)
    for source in LINES if conversations else ():
        while done < BATCH:
            took = _lines(connect, source)
            done += took
            if took < CHUNK:
                break
    more = done >= BATCH
    return (_vectors(connect, workspace, settings) or more) if settings else more


def _sealer(db):
    return getattr(db, 'sealer', None) if getattr(db, 'protected', False) else None


def _rows(source, ref, title, parts, sealer):
    return [(source, ref, seq, passages.index_words(f'{title} {head}', sealer), passages.index_words(text, sealer))
            for seq, (_, _, head, text) in enumerate(parts)]


PUT = 'INSERT OR REPLACE INTO recall_passages(source,ref,seq,hwords,words) VALUES(?,?,?,?,?)'


def _files(connect, workspace):
    now = {}
    for name, file in note_files(workspace).items():
        stat = file.stat()
        if stat.st_size <= FILE_BYTES:
            now[name] = (file, f'{stat.st_mtime_ns}:{stat.st_size}')
    with connect() as db:
        had = {path: (number, stamp) for number, path, stamp in db.execute('SELECT id,path,stamp FROM recall_files')}
        sealer = _sealer(db)
    for name in [name for name in had if name not in now]:
        _emptied(connect, had[name][0])
        with connect() as db:
            db.execute('BEGIN IMMEDIATE')
            db.execute('DELETE FROM recall_files WHERE id=?', (had[name][0],))
    changed = [name for name in now if had.get(name, (0, ''))[1] != now[name][1]][:BATCH]
    for name in changed:
        file, stamp = now[name]
        try:
            parts = paragraphs(file.read_text(encoding='utf-8', errors='replace'))
        except OSError:  # gone since it was listed: the next step
            continue
        # its stamp goes in last: a file half in when the app ends is done again
        with connect() as db:
            db.execute('BEGIN IMMEDIATE')
            if name in had:
                ref = had[name][0]
                db.execute("UPDATE recall_files SET stamp='' WHERE id=?", (ref,))
            else:
                ref = db.execute("INSERT INTO recall_files(path,stamp) VALUES(?,'')", (name,)).lastrowid
        _emptied(connect, ref)
        rows = _rows('file', ref, name, parts, sealer)
        for start in range(0, len(rows), PARTS):
            with connect() as db:
                db.execute('BEGIN IMMEDIATE')
                db.executemany(PUT, rows[start:start + PARTS])
        with connect() as db:
            db.execute('BEGIN IMMEDIATE')
            db.execute('UPDATE recall_files SET stamp=? WHERE id=?', (stamp, ref))
    return len(changed)


def _emptied(connect, ref):
    """A file's parts gone, a few at a time."""
    gone = PARTS
    while gone == PARTS:
        with connect() as db:
            db.execute('BEGIN IMMEDIATE')
            gone = db.execute("DELETE FROM recall_passages WHERE id IN (SELECT id FROM recall_passages WHERE source='file' AND ref=? LIMIT ?)", (ref, PARTS)).rowcount


def _lines(connect, source):
    waiting, by_id = LINES[source]
    with connect() as db:
        ids = [r[0] for r in db.execute(waiting, (CHUNK,))]
        texts = [(r[0], r[1]) for r in db.execute(by_id, (json.dumps(ids),))] if ids else []
        sealer = _sealer(db)
    rows = [row for number, text in texts for row in _rows(source, number, '', said(text), sealer)]
    if rows:
        with connect() as db:
            db.execute('BEGIN IMMEDIATE')
            still = {r[0] for r in db.execute(by_id, (json.dumps(ids),))}  # one deleted in between is not put back
            db.executemany(PUT, [row for row in rows if row[1] in still])
    return len(ids)


def _vectors(connect, workspace, settings):
    model, dims = settings.get('model', ''), int(settings.get('dims', 256))
    with connect() as db:
        found = db.execute('SELECT p.id,p.source,p.ref,p.seq FROM recall_passages p LEFT JOIN recall_vectors v ON v.id=p.id '
                           'WHERE v.id IS NULL OR v.model<>? OR v.dims<>? ORDER BY p.id DESC LIMIT ?', (model, dims, VECTORS)).fetchall()
        parts = _texts(db, workspace, [tuple(r) for r in found])
    work = [(number, embeddings.document(part['title'] or part['head'] or 'none', part['text'])) for number, part in parts.items()]
    done, failed = embeddings.embed_isolating(settings, work, [text for _, text in work]) if work else ([], [])
    embeddings.blame(settings, done, failed)  # none went through: the program or the server, not these texts
    kept = [(row[0], model, dims, None) for row, _ in failed]
    kept += [(r[0], model, dims, None) for r in found if r[0] not in parts]  # its file changed: its new parts are on their way
    if kept or done:
        with connect() as db:
            db.execute('BEGIN IMMEDIATE')
            kept += [(row[0], model, dims, embeddings.stored(db, settings, vector)) for row, vector in done]
            db.executemany('INSERT OR REPLACE INTO recall_vectors(id,model,dims,vector) SELECT ?1,?2,?3,?4 WHERE EXISTS(SELECT 1 FROM recall_passages WHERE id=?1)', kept)
    return len(found) == VECTORS


def behind(db, workspace, conversations):
    """Whether something to find isn't in the index yet: a run is told so."""
    had = {path for path, stamp in db.execute('SELECT path,stamp FROM recall_files') if stamp}
    return any(name not in had and file.stat().st_size <= FILE_BYTES for name, file in note_files(workspace).items()) or (
        conversations and any(db.execute(waiting, (1,)).fetchone() for waiting, _ in LINES.values()))


# ------------------------------------------------------------------------------------------------- finding

def _texts(db, workspace, rows):
    """{part id: {'source', 'doc', 'first', 'last', 'seq', 'head', 'title', 'text', 'role', 'occurred_at'}} of (id, source, ref, seq),
    read from where they are; a part that isn't there any more is left out."""
    held, out = {}, {}
    refs = {source: sorted({r[2] for r in rows if r[1] == source}) for source in ('file', *LINES)}
    if refs['file']:
        there = note_files(workspace)
        for number, path in db.execute('SELECT id,path FROM recall_files WHERE id IN (SELECT value FROM json_each(?))', (json.dumps(refs['file']),)):
            try:
                file = there[path]
                at = dt.datetime.fromtimestamp(file.stat().st_mtime, dt.timezone.utc).isoformat()
                held['file', number] = (path, path, '', at, paragraphs(file.read_text(encoding='utf-8', errors='replace')))
            except (KeyError, OSError):
                continue
    for source, (_, by_id) in LINES.items():
        for number, text, role, at, whole in db.execute(by_id, (json.dumps(refs[source]),)) if refs[source] else ():
            held[source, number] = (whole, '', role, at, said(text))
    for number, source, ref, seq in rows:
        doc, title, role, at, parts = held.get((source, ref), ('', '', '', '', ()))
        if seq < len(parts):
            first, last, head, text = parts[seq]
            out[number] = {'id': number, 'source': source, 'doc': doc, 'first': first, 'last': last, 'seq': seq, 'head': head, 'title': title,
                           'text': text, 'role': role, 'occurred_at': str(at or '')}
    return out


def question(settings, query):
    """The question's vector, or None: no model here, or it didn't answer in time."""
    try:
        return embeddings.embed(settings, [embeddings.QUERY_PREFIX + query], timeout=QUERY_SECONDS)[0] if settings else None
    except embeddings.EmbeddingError:
        return None


def search(db, workspace, query, sources, limit, asked_vector=None, settings=None):
    """The parts of these sources ('file', 'turn', 'talk') that answer, best first, at most PER_DOC of one file or conversation:
    by words, and by meaning when the question's vector is given, joined by their places in both lists (embeddings.fuse)."""
    asked, terms = passages.query_terms(query, _sealer(db))
    named, rows, near = json.dumps(list(sources)), {}, {}
    if terms:
        match = ' OR '.join('"' + term.replace('"', '""') + '"' for term in terms)
        for r in db.execute("SELECT p.id,p.source,p.ref,p.seq,h.rank FROM (SELECT rowid,rank FROM recall_search WHERE recall_search MATCH ? AND rank MATCH "
                            "'bm25(2.0,1.0)' ORDER BY rank LIMIT -1) h CROSS JOIN recall_passages p ON p.id=h.rowid WHERE p.source IN (SELECT value FROM json_each(?)) LIMIT ?",
                            (match, named, passages.POOL)):
            rows[r[0]] = tuple(r)
    if asked_vector:
        # one after another from the disk: nothing of it stays in memory
        scored = ((embeddings.closeness(asked_vector, r[1]), r[0]) for r in db.execute(
            'SELECT v.id,v.vector FROM recall_vectors v JOIN recall_passages p ON p.id=v.id WHERE v.model=? AND v.dims=? AND v.vector IS NOT NULL '
            'AND p.source IN (SELECT value FROM json_each(?))', (settings.get('model', ''), len(asked_vector), named)))
        floor = float(settings.get('query_floor', embeddings.QUERY_FLOOR))
        near = {number: score for score, number in heapq.nlargest(passages.POOL, scored) if score >= floor}
        fresh = json.dumps([number for number in near if number not in rows])
        for r in db.execute('SELECT id,source,ref,seq FROM recall_passages WHERE id IN (SELECT value FROM json_each(?))', (fresh,)):
            rows[r[0]] = (*tuple(r), None)
    parts = _texts(db, workspace, [r[:4] for r in rows.values()])
    worded = [{**part, 'rank': rows[number][4]} for number, part in parts.items() if rows[number][4] is not None]
    by_words = [part['id'] for _, part in passages.ranked(worded, asked, 'doc', per_doc=len(worded), limit=len(worded))]
    by_meaning = sorted((number for number in near if number in parts), key=lambda number: -near[number])
    out, per = [], {}
    for number in embeddings.fuse([by_words, by_meaning], near):
        doc = parts[number]['doc']
        per[doc] = per.get(doc, 0) + 1
        if per[doc] <= PER_DOC:
            out.append(parts[number])
    return out[:limit]
