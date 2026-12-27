"""The connected AI's scoped to-do list (machine/app/ai_access.py); rank before paging, with the dashboard's open order."""
import datetime as dt
import json
import sqlite3

from machine import ai_access
from machine.graph import core as graph
from machine import notify
from machine.todos import priority
import timeutil
from machine import todo_states
from machine.cards import looks_done_at, todo_section
from machine.sources.coding_chats import ACCOUNT_IDS


SECTIONS = {'open': ('foryou', 'waiting'), 'snoozed': ('later',), 'done': ('done',)}


class ListResult(dict):
    """The tool's JSON plus section data, passed in process to the card's _meta."""
    def __init__(self, result, status, found, page):
        super().__init__(result)
        self.sections = dict.fromkeys(SECTIONS[status], 0)
        for row in found:
            self.sections[row['section']] += 1
        self.page_sections = {row['id']: row['section'] for row in page}


def ordered(app, db, status, ids, area):
    stamp = ai_access.stamp()
    statuses = (todo_states.SNOOZED,) if status == 'snoozed' else todo_states.OPEN_NOT_SNOOZED
    rows = map(dict, db.execute('SELECT * FROM suggestions WHERE status IN (SELECT value FROM json_each(?)) '
                                'ORDER BY created_at DESC,id', (json.dumps(statuses),)))
    # A card can be moved to a different account after it was saved.
    private = {str(r[0]) for r in db.execute('SELECT id FROM events WHERE account_id IN (SELECT value FROM json_each(?))', (json.dumps(sorted(ACCOUNT_IDS)),))}
    def visible(row):
        # one held for later (deliver_after) too, as on the dashboard: the hold is only about notifications
        return (app.ai_sees(db, row, ids, area)
                and not private.intersection(str(i) for i in json.loads(row['event_ids'] or '[]')))

    found = [row for row in rows if visible(row)]
    for row in found:
        row['section'] = todo_section(row)
    found = [row for row in found if row['section'] in SECTIONS[status]]
    if status == 'snoozed':
        return sorted(found, key=lambda row: row['snoozed_until'] or '')
    if status == 'done':
        since = (timeutil.clock() - dt.timedelta(days=30)).isoformat(timespec='seconds')
        for row in found:
            row['done_at'] = looks_done_at(db, row)
        found.extend({**row, 'section': 'done'} for row in map(dict, db.execute(
            "SELECT s.*,coalesce(d.created_at,s.created_at) done_at FROM suggestions s "
            "LEFT JOIN decisions d ON d.id=s.closed_decision_id WHERE s.status='completed' "
            'AND coalesce(d.created_at,s.created_at)>=?', (since,))) if visible(row))
        return sorted(found, key=lambda row: (row['done_at'], row['id']), reverse=True)
    ranked = open_order(app, db, found, stamp)
    return [row for section in SECTIONS[status] for row in ranked if row['section'] == section]


def open_order(app, db, rows, stamp):
    if not rows:
        return []
    tz = timeutil.local_tz()
    back = priority.reopened(db, rows)
    for row in rows:
        row['reopened_at'] = back.get(row['id'])
        try:
            row['weight'] = graph.card_people(db, json.loads(row['event_ids'] or '[]'), limit=0, unlinked=True, card=dict(row))[1]
        except (sqlite3.Error, TypeError, ValueError):
            pass
    priority.annotate(db, rows, stamp, tz)
    app.goals_lift(db, rows)
    return notify.open_order(rows, timeutil.clock(tz))
