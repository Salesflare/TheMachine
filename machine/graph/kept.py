"""What a Graph build keeps for the next one, so a rebuild redoes only what changed (machine/graph/projects.py).

graph_probable: per signal with labeled look-alike candidates, the projects its vector matched (cosine >= PROBABLE) and
a mark of everything that answer was computed from: its own vector, and each candidate's vector and open projects. A
later build compares again only where the mark differs (a new label, a vector made again, someone joined or told
apart, a project closed). Only event and project ids and digests: no text, no identities. A row leaves at the
publish of the first build that no longer has its event as a candidate (deleted, labeled, out of the horizon).

Once a week every row counts as stale (fresh_since): the first build after Sunday 04:00 in the owner's time zone,
after the night's heavy hours, computes everything again, as a build without anything kept does."""
import datetime as dt
import hashlib
import json
import sqlite3

REFRESH_WEEKDAY, REFRESH_HOUR = 6, 4  # Sunday 04:00, the owner's time


def fresh_since(current, tz):
    """The moment of the weekly full rebuild before `current`, in epoch seconds: a row kept from before it is stale."""
    local = current.astimezone(tz)
    start = local.replace(hour=REFRESH_HOUR, minute=0, second=0, microsecond=0) - dt.timedelta(days=(local.weekday() - REFRESH_WEEKDAY) % 7)
    return int((start if start <= local else start - dt.timedelta(days=7)).timestamp())


def digest(*parts):
    return hashlib.blake2b(repr(parts).encode(), digest_size=16).digest()


def probable(db, since):
    """{event_id: (mark, project ids, at)} kept by earlier builds, fresh since `since` only."""
    try:
        rows = db.execute('SELECT event_id,mark,projects,at FROM graph_probable WHERE at>=?', (since,)).fetchall()
    except sqlite3.OperationalError:  # before the first publish made it
        return {}
    return {r[0]: (bytes(r[1]), set(json.loads(r[2])), r[3]) for r in rows}


def publish_probable(db, rows):
    """This build's rows ({event_id: (mark, project ids, at)}) in place of the last ones (graph.SCHEMA made the table);
    only what changed is written."""
    had = {r[0]: (bytes(r[1]), r[2], r[3]) for r in db.execute('SELECT event_id,mark,projects,at FROM graph_probable')}
    wanted = {e: (mark, json.dumps(sorted(ids)), at) for e, (mark, ids, at) in rows.items()}
    db.executemany('DELETE FROM graph_probable WHERE event_id=?', [(e,) for e in had if e not in wanted])
    db.executemany('INSERT OR REPLACE INTO graph_probable(event_id,mark,projects,at) VALUES(?,?,?,?)',
                   [(e, *v) for e, v in wanted.items() if had.get(e) != v])
