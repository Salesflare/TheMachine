"""What still has to be matched after messages went: the tool calls and run evidence that quote them.

A message deleted at its source, or taken out by an exclusion in a sync page, goes in the page's transaction; what quotes it
is matched after that commits (experience.forget_quoting), as matching takes seconds and holds up every other writer. So
that nothing stays behind when the app stops in between, or the database fails, the same transaction writes a note here (keep) and the note
goes once everything it names is gone (settle). What is left is picked up at the next start and every ten minutes
(settle_all, from retention_worker). Doing it twice does no harm: the second finds less, or nothing.

A note holds ids (the messages', their source, thread and Message-ID, and the jobs and runs tied to them), when the
oldest was sent, and hashed fingerprints of their text. No text: of a fingerprint's longest word, which says where to compare, only its
length is kept, as a hash of one word could be guessed. It is sealed at rest as message text is (message_seal.py)."""
from __future__ import annotations

import json
import logging
import sqlite3
import threading
import time

import timeutil
from machine.runs import experience

LOG = logging.getLogger('personal-assistant')
_LOCK = threading.Lock()
_BUSY = set()  # the notes a thread is settling now: the page that wrote one, or the round


def ensure(db):
    db.execute('CREATE TABLE IF NOT EXISTS quotes_left(id INTEGER PRIMARY KEY AUTOINCREMENT,at TEXT NOT NULL,what TEXT NOT NULL)')


def keep(db, found, tied):
    """The note for these messages (experience.forget_quoting's found and tied), in the transaction that removes them. Returns its id."""
    times = [f['since'] for f in found.values()]
    what = {'ids': sorted(found), 'names': sorted({n for f in found.values() for n in f['names']}), 'tied': sorted(tied),
            'since': min(times).isoformat() if times and all(times) else None,
            'prints': sorted({(size, digest, len(word), at) for f in found.values() for size, digest, word, at in f['prints']})}
    return db.execute('INSERT INTO quotes_left(at,what) VALUES(?,?)', (timeutil.stamp(), json.dumps(what))).lastrowid


def _read(text):
    what = json.loads(text)
    one = {'names': set(what['names']), 'since': experience._when(what['since']) if what['since'] else None,
           'prints': {tuple(p) for p in what['prints']}}
    return {i: one for i in what['ids']}, set(what['tied'])


def settle(store, note, found=None, tied=None):
    """Clear what quotes the messages of this note, then the note. found and tied: as given to keep, else read from the
    note. Returns forget_quoting's counts, or None when another thread is at it or it is done already."""
    from machine import steps_apart
    with _LOCK:
        if note in _BUSY:
            return None
        _BUSY.add(note)
    try:
        if found is None:
            with store.connect() as db:
                row = db.execute('SELECT what FROM quotes_left WHERE id=?', (note,)).fetchone()
            if row is None:
                return None
            found, tied = _read(row[0])
        done = experience.forget_quoting(store.connect, found, tied, apart=lambda *what: steps_apart.quoting(store, *what))
        with store.connect() as db:
            db.execute('DELETE FROM quotes_left WHERE id=?', (note,))
        return done
    finally:
        with _LOCK:
            _BUSY.discard(note)


def settle_all(store):
    """Every note left. One that fails stays for the next round and keeps no other waiting. Returns how many were settled."""
    with store.connect() as db:
        notes = [r[0] for r in db.execute('SELECT id FROM quotes_left ORDER BY id')]
    settled = 0
    for note in notes:
        began = time.monotonic()
        try:
            done = settle(store, note)
        except (sqlite3.Error, ValueError, KeyError, TypeError) as error:
            LOG.error('tool calls quoting messages that went not cleared, tried again in ten minutes error=%s', type(error).__name__)
            continue
        if done is not None:
            settled += 1
            LOG.info('messages gone, picked up again tool_calls=%d seconds=%.1f', done['calls'], time.monotonic() - began)
    return settled


def settle_soon(store):
    """At a start: what the last one left, on a thread of its own."""
    def run():
        try:
            settle_all(store)
        except sqlite3.Error as error:  # the round in ten minutes tries again
            LOG.warning('tool calls quoting messages that went error=%s', type(error).__name__)
    threading.Thread(target=run, name='quotes-left', daemon=True).start()
