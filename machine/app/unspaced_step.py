"""Upkeep's step that finds messages written without spaces, and gives the ones there already their pairs of signs in the
word index, newest first (machine/unspaced.py says what they are and when they are written)."""
import time

import timeutil
from machine import message_seal, stamps, unspaced
from machine.app.history import free_disk
from machine.backup import core as backup

NIGHT = '01:30', '03:30'  # local time: the backup, the cleanup and the compaction
ROWS, SECONDS = 100, 2.0  # messages in one short transaction, and how long a step goes on
OLDER = 'SELECT id,title,body FROM events WHERE id<? ORDER BY id DESC LIMIT ?'
NEWER = 'SELECT id,title,body FROM events WHERE id>? ORDER BY id LIMIT ?'


def _look(db):
    """Whether a message in these scripts is among the next ones not looked at yet: new ones first, then older.
    None: all were looked at."""
    marks = dict(db.execute('SELECT name,n FROM data_stamps WHERE name IN (?,?)', (unspaced.LOOKED_TO, unspaced.LOOKED_FROM)).fetchall())
    if not marks:
        to = db.execute('SELECT coalesce(max(id),0) FROM events').fetchone()[0]
        marks = {unspaced.LOOKED_TO: to, unspaced.LOOKED_FROM: to + 1}
        for name, n in marks.items():
            stamps.put(db, name, n)
    if rows := db.execute(NEWER, (marks[unspaced.LOOKED_TO], ROWS)).fetchall():
        mark = unspaced.LOOKED_TO
    elif marks[unspaced.LOOKED_FROM]:
        rows, mark = db.execute(OLDER, (marks[unspaced.LOOKED_FROM], ROWS)).fetchall(), unspaced.LOOKED_FROM
    else:
        return None
    if any(unspaced.HAS(r['title'] or '') or unspaced.HAS(r['body'] or '') for r in rows):
        return True
    stamps.put(db, mark, rows[-1]['id'] if rows else 0)
    return False


def _back(db, since):
    """The next messages before this id, with their pairs."""
    rows = db.execute(OLDER, (since, ROWS)).fetchall()
    for r in rows:
        title, body = r['title'] or '', r['body'] or ''
        if unspaced.HAS(title) or unspaced.HAS(body):
            message_seal.index_again(db, r['id'], title, body)
    unspaced.reached(db, rows[-1]['id'] if rows else 0)


def step(store, stopping=lambda: False, seconds=SECONDS):
    """A few seconds of it, a short transaction at a time. Returns whether there is more. Not while a backup runs, at
    night (NIGHT) or with little room on the disk, and no further than the batch at hand once the app stops: each batch
    is kept with the mark of how far it came, so a restart goes on from there."""
    if not (store.sealer and store.protected):
        return False
    until = time.monotonic() + seconds
    while time.monotonic() < until:
        if stopping() or backup.RUNNING.locked() or NIGHT[0] <= f'{timeutil.clock().astimezone(timeutil.local_tz()):%H:%M}' < NIGHT[1]:
            return True
        with store.connect() as db:
            since = unspaced.on(db)
            if since == 0:
                return False
            if not free_disk(store.path):
                return True
            db.execute('BEGIN IMMEDIATE')  # nothing else writes between what is read here and the index
            since = unspaced.on(db)
            if since is not None:
                _back(db, since)
            elif (found := _look(db)) is None:
                return False
            elif found:
                message_seal.index_pairs(db)
    return True
