"""Meeting notes as a connected AI reads them (docs/ai-connections.md, Messages): with the connection's Messages on, the
notes of a meeting are found and read like a message (search_messages, read_thread), and list_events names the ones a past
meeting has. Notes the owner added, the ones The Machine wrote, and a meeting app's own (meeting_notes.SOURCES). Never a
transcript: not its own kind, and not one that was pasted into the notes.

Notes pass the rules of any message (event_store.message_check, the connection's accounts), and so does their meeting: no
notes of a meeting on an Only you project, judged sensitive, kept private, excluded, outside the connection's area, or on
someone else's calendar. No table of its own."""
from __future__ import annotations

import datetime as dt
import json

from machine.graph import core as graph
from machine.meetings import meeting_notes
from machine.sources.calendar import calendar_owned
from machine import table_names

CHANNEL = 'meeting'  # what search_messages calls them
TURNS = 5  # lines of a transcript that make notes one, however much else is in them
KINDS = (meeting_notes.NOTES, *(app['notes'] for app in meeting_notes.SOURCES.values()))


def check(db, hidden, owner, accounts):
    """row -> whether notes stay here: a transcript's lines are in them, or their meeting is not one this connection may
    read. hidden: today's rules for a stored message (event_store.message_check), which the meeting has to pass too.
    Anything that is no meeting notes passes: its own rules are enough."""
    seen = {}  # one meeting can have several notes

    def meeting_of(event_id):
        """(the meeting, why its words may not be shown or None)"""
        if event_id not in seen:
            event = dict(db.execute('SELECT * FROM events WHERE id=?', (event_id,)).fetchone())
            seen[event_id] = event, hidden(event)
        return seen[event_id]

    def stays(row):
        if row['kind'] not in KINDS:
            return False
        if sum(bool(meeting_notes.TURN.match(line)) for line in str(row['body'] or '').splitlines()) >= TURNS:
            return True
        row = dict(row)
        found = meeting_notes.match(db, row)
        if found:
            meeting, why = meeting_of(found['id'])
            return bool(why) or meeting['account_id'] not in accounts or not calendar_owned(_meta(meeting), owner)
        return True  # notes of a meeting that is gone, or an app's that fit no one meeting: nothing to check them against
    return stays


def _meta(row):
    return row['metadata'] if isinstance(row['metadata'], dict) else json.loads(row['metadata'] or '{}')


def written_by(row):
    """Who wrote these notes: the meeting app, the owner or The Machine."""
    if row['kind'] != meeting_notes.NOTES:
        return meeting_notes.SOURCE[row['kind']]
    ours = str(row['source_id']).startswith(meeting_notes.OURS) or _meta(row).get('written_from')
    return 'The Machine' if ours else 'the owner'


def with_person(db, node_id, limit=20):
    """The notes of the meetings with someone, newest first, as their Graph page lists them (graph.timeline)."""
    if limit is None:
        meetings = graph.timeline(db, node_id, only_events='meetings') or set()
        direct = {r[0] for r in db.execute('SELECT id FROM events WHERE id IN (SELECT value FROM json_each(?)) '
                                          'AND kind IN (SELECT value FROM json_each(?))',
                                          (json.dumps(sorted(meetings)), json.dumps(KINDS)))}
        return direct | {n for values in of(db, meetings).values() for n in values}
    found = graph.timeline(db, node_id, ('meetings',), 0, 100)
    meetings = [i['id'] for i in (found or {}).get('items', ()) if i['type'] == 'event']
    listed = [i['id'] for i in (found or {}).get('items', ()) if i['type'] == 'event' and i.get('kind') in KINDS]
    return list(dict.fromkeys(listed + [n for ids in of(db, meetings).values() for n in ids]))[:limit]


def of(db, event_ids):
    """{calendar event id: [its notes' ids]}, the meeting's own first, then its app's."""
    out = {}
    rows = {r['id']: r for r in db.execute("SELECT id,occurred_at FROM events WHERE kind='calendar.event' AND deleted=0 AND id IN (SELECT value FROM json_each(?))",
                                           (json.dumps(list(event_ids)),))}
    days = [graph.parse_time(r['occurred_at']) for r in rows.values()]
    if not days:
        return out
    near = db.execute(f'SELECT id,kind,source_id,body,occurred_at,metadata FROM events WHERE account_id IN {table_names.ACCOUNTS} AND deleted=0 '
                      'AND kind IN (SELECT value FROM json_each(?)) AND occurred_at>=? AND occurred_at<=? ORDER BY id',
                      (json.dumps(KINDS), (min(days) - dt.timedelta(days=1)).isoformat(), (max(days) + dt.timedelta(days=2)).isoformat()))
    for note in sorted(near, key=lambda n: KINDS.index(n['kind'])):
        meeting = meeting_notes.match(db, dict(note))
        if meeting and meeting['id'] in rows:
            out.setdefault(meeting['id'], []).append(note['id'])
    return out
