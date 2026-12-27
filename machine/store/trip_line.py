"""Which trips' line above the to-dos the owner closed (machine/knowledge/trip_notes.py ahead, dashboard/todos-trips.js): on the
Machine, so it is gone on every device."""
import json

from timeutil import now

HIDDEN = 'trip_line_hidden'  # milestones: detail = the ids of those trips
KEPT = 50  # of them, the newest


def hidden(db):
    row = db.execute('SELECT detail FROM milestones WHERE name=?', (HIDDEN,)).fetchone()
    found = json.loads(row[0] or '[]') if row else []
    return found if isinstance(found, list) else []


def hide(db, node):
    ids = [x for x in hidden(db) if x != node] + [node]
    db.execute('INSERT OR REPLACE INTO milestones(name,at,detail) VALUES(?,?,?)', (HIDDEN, now(), json.dumps(ids[-KEPT:])))
