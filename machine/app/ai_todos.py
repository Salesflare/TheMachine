"""The connected AI's scoped to-do list (ai_app.py); rank before paging, with the dashboard's open order."""
import datetime as dt
import json
import sqlite3

import ai_access
import graph
import notify
import priority
import timeutil
from machine import todo_states
from machine.cards import looks_done


def ordered(app, db, status, ids, area):
    stamp = ai_access.stamp()
    statuses = (todo_states.SNOOZED,) if status == 'snoozed' else todo_states.OPEN_NOT_SNOOZED
    rows = [dict(r) for r in db.execute('SELECT * FROM suggestions WHERE status IN (SELECT value FROM json_each(?)) '
                                        'ORDER BY created_at DESC,id', (json.dumps(statuses),))
            if looks_done(dict(r)) == (status == 'done')]
    if status == 'done':
        since = (timeutil.clock() - dt.timedelta(days=30)).isoformat(timespec='seconds')
        rows.extend(map(dict, db.execute("SELECT s.*,coalesce(d.created_at,s.created_at) done_at FROM suggestions s "
                                        "LEFT JOIN decisions d ON d.id=s.closed_decision_id WHERE s.status='completed' "
                                        'AND coalesce(d.created_at,s.created_at)>=? ORDER BY done_at DESC,s.id', (since,))))
    found = [r for r in rows if not (r['deliver_after'] and r['deliver_after'] > stamp)
             and app.ai_visible(r['account_ids'], ids, area, r['area'])]
    if status == 'open':
        tz = timeutil.local_tz()
        back = priority.reopened(db, found)
        for row in found:
            row['reopened_at'] = back.get(row['id'])
            try:
                row['weight'] = graph.card_people(db, json.loads(row['event_ids'] or '[]'), limit=0, unlinked=True)[1]
            except (sqlite3.Error, TypeError, ValueError):
                pass
        priority.annotate(db, found, stamp, tz)
        app.goals_lift(db, found)
        ranked = notify.open_order(found, timeutil.clock(tz))
        # Only the AI list promotes stored urgency; retain dashboard order within each group.
        return sorted(ranked, key=lambda row: not row['urgent'])
    return found
