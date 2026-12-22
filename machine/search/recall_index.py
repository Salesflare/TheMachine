"""Recall: the owner's notes in the workspace (MEMORY.md, USER.md, memory/**/*.md) and what was said in earlier
conversations with The Machine (run_turns, talk_lines), found by words. What memory_search gives a run in our own engine
(machine/engine/tools/memory.py).

The index is in this process's memory only: it is made at the first search and brought up to date at each one, from the files
that changed and the lines that came or went. So nothing is written to the database while a run waits, no second copy of
private text is on disk, and what the owner deleted is gone from it at the next search. Split, matched and ranked as documents
are (machine/search/passages.py)."""
from __future__ import annotations

import datetime as dt
import sqlite3
import threading
from pathlib import Path

from machine.search import passages

NOTES = ('MEMORY.md', 'USER.md')
FILE_BYTES = 4_000_000   # a longer note file isn't searched
LINES = 50_000           # of conversation, the newest
TURNS = ("SELECT id FROM run_turns WHERE text IS NOT NULL AND role IN ('owner','reply','asked') ORDER BY id DESC LIMIT ?",
         'SELECT id,role,text,at,run_id FROM run_turns WHERE text IS NOT NULL AND id IN (SELECT value FROM json_each(?))')
TALK = ('SELECT id FROM talk_lines ORDER BY id DESC LIMIT ?',
        'SELECT id,role,text,at,talk_id FROM talk_lines WHERE id IN (SELECT value FROM json_each(?))')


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


class Index:
    def __init__(self, workspace, connect):
        self.workspace, self.connect, self.lock = workspace, connect, threading.Lock()
        self.db = sqlite3.connect(':memory:', check_same_thread=False)
        self.db.row_factory = sqlite3.Row
        self.db.executescript('''CREATE TABLE parts(id INTEGER PRIMARY KEY,source TEXT,doc TEXT,first INTEGER,last INTEGER,seq INTEGER,head TEXT,text TEXT,
            title TEXT,occurred_at TEXT,role TEXT);CREATE INDEX parts_doc ON parts(source,doc);CREATE VIRTUAL TABLE words USING fts5(head,body);''')
        self.files, self.said = {}, {}

    def _put(self, source, doc, title, at, role, parts):
        self._drop(source, doc)
        for seq, (first, last, head, text) in enumerate(parts):
            row = self.db.execute('INSERT INTO parts(source,doc,first,last,seq,head,text,title,occurred_at,role) VALUES(?,?,?,?,?,?,?,?,?,?)',
                                  (source, doc, first, last, seq, head, text, title, at, role)).lastrowid
            self.db.execute('INSERT INTO words(rowid,head,body) VALUES(?,?,?)', (row, passages.index_words(f'{title} {head}'), passages.index_words(text)))

    def _drop(self, source, doc):
        ids = [r[0] for r in self.db.execute('SELECT id FROM parts WHERE source=? AND doc=?', (source, doc))]
        for table, key in (('words', 'rowid'), ('parts', 'id')):
            self.db.executemany(f'DELETE FROM {table} WHERE {key}=?', [(i,) for i in ids])

    def refresh(self, conversations):
        now = {}
        for name, file in note_files(self.workspace).items():
            stat = file.stat()
            if stat.st_size <= FILE_BYTES:
                now[name] = (stat.st_mtime_ns, stat.st_size)
        for name in set(self.files) - set(now):
            self._drop('memory', name)
        for name, stamp in now.items():
            if self.files.get(name) != stamp:
                try:
                    text = (Path(self.workspace).expanduser() / name).read_text(encoding='utf-8', errors='replace')
                except OSError:  # gone or closed since it was listed: looked at again next time
                    self._drop('memory', name)
                    now[name] = None
                    continue
                self._put('memory', name, name, dt.datetime.fromtimestamp(stamp[0] / 1e9, dt.timezone.utc).isoformat(), '', paragraphs(text))
        self.files = now
        with self.connect() as db:
            there = {r[0] for r in db.execute("SELECT name FROM sqlite_master WHERE type='table' AND name IN ('run_turns','talk_lines')")}
            for table, (ids, rows) in (('run_turns', TURNS), ('talk_lines', TALK)):
                kept = {r[0] for r in db.execute(ids, (LINES,))} if conversations and table in there else set()
                had = self.said.get(table, set())
                for gone in had - kept:
                    self._drop('sessions', f'{table}:{gone}')
                fresh = sorted(kept - had)
                for start in range(0, len(fresh), 500):
                    for number, role, text, at, run in db.execute(rows, (str(fresh[start:start + 500]),)).fetchall():
                        self._put('sessions', f'{table}:{number}', run, at, role, [(1, 1, '', piece) for piece in passages.pieces(' '.join(str(text or '').split()))])
                self.said[table] = kept
        self.db.commit()

    def search(self, query, source, limit, conversations):
        """[(score, part)] best first. conversations: whether they may be searched at all; when not, none are held either."""
        with self.lock:
            self.refresh(conversations)
            asked, terms = passages.query_terms(query)
            if not terms:
                return []
            match = ' OR '.join(f'"{term}"' for term in terms)
            rows = [dict(row) for row in self.db.execute(
                "SELECT p.*,h.rank FROM (SELECT rowid,rank FROM words WHERE words MATCH ? AND rank MATCH 'bm25(2.0,1.0)') h JOIN parts p ON p.id=h.rowid "
                'WHERE p.source=? ORDER BY h.rank LIMIT ?', (match, source, passages.POOL))]
        return passages.ranked(rows, asked, 'doc', limit=limit)
