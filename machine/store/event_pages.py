"""A page of `events` read before the write lock, checked again under it (machine/people/bounces.py, action_outcomes.py)."""
import json


def still_current(db, rows):
    """Recheck a cursor page by event ID. Its cursor must not pass a reading that changed after the probe."""
    pairs = [(r['id'], r['version']) for r in rows]
    if not pairs:
        return True
    return not db.execute("SELECT 1 FROM json_each(?) j LEFT JOIN events e ON e.id=json_extract(j.value,'$[0]') "
                          "WHERE e.id IS NULL OR e.deleted<>0 OR e.version<>json_extract(j.value,'$[1]') LIMIT 1",
                          (json.dumps(pairs),)).fetchone()
