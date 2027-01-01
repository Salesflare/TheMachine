"""Recordings that are on no meeting, as the Calendar shows them: conversations the watch kept with Listen all day, and
a recording of the watch, the phone or the desktop app that matched no calendar event (machine/app/wear.py). Each is a
transcript (meeting.transcript, `<where it was made>:<its session>:transcript`) and, once written, its notes (the same
with `:notes`). One on a meeting is kept under the meeting's own id (meeting_notes.PREFIX) and is never one of these.

They are no events: nothing that reads calendars (free time, clashes, briefings, the widget, a team's or an AI's view)
reads this. Only the owner's own dashboard does."""
import json
import re

from machine.meetings import meeting_notes

KINDS = (meeting_notes.NOTES, meeting_notes.TRANSCRIPT)
# The time the title ends with ("Garden plans (Dec 07, 12:00)", machine/app/wear.py): the Calendar says it already
STAMPED = re.compile(r'[(（][A-Z][a-z]{2} \d\d, \d\d:\d\d件?[)）]$')


def _own(source_id):
    """(where it was made, its session) of a recording's own source id, or None for anything else."""
    via, _, rest = str(source_id or '').partition(':')
    session, _, field = rest.rpartition(':')
    return (via, session) if via in meeting_notes.OWN_RECORDINGS and session and field in ('notes', 'transcript') else None


def listed(db, start, end):
    """The conversations that began in [start, end) (UTC, ISO), soonest first: [{'id': its notes, or its transcript while
    it has none, 'title', 'start', 'end'}]."""
    rows = db.execute("SELECT t.id,t.source_id,t.title,t.occurred_at,t.metadata,n.id AS notes_id,n.title AS notes_title FROM events t "
                      "LEFT JOIN events n ON n.account_id=t.account_id AND n.source_id=replace(t.source_id,':transcript',':notes') AND n.deleted=0 "
                      "WHERE t.kind='meeting.transcript' AND t.deleted=0 AND t.occurred_at>=? AND t.occurred_at<? ORDER BY t.occurred_at,t.id", (start, end))
    return [{'id': r['notes_id'] or r['id'], 'title': STAMPED.sub('', r['notes_title'] or r['title'] or '').rstrip(), 'start': r['occurred_at'],
             'end': json.loads(r['metadata'] or '{}').get('end_at') or r['occurred_at']} for r in rows if _own(r['source_id'])]


def halves(db, event_id):
    """{'notes': row, 'transcript': row} (id, account_id, source_id) of the conversation this event is half of, without a half that
    isn't there; None when it is no such conversation."""
    row = db.execute('SELECT account_id,source_id,kind FROM events WHERE id=? AND deleted=0', (event_id,)).fetchone()
    own = _own(row['source_id']) if row and row['kind'] in KINDS else None
    if not own:
        return None
    found = {}
    for field in ('notes', 'transcript'):
        half = db.execute('SELECT id,account_id,source_id FROM events WHERE account_id=? AND source_id=? AND deleted=0',
                          (row['account_id'], ':'.join((*own, field)))).fetchone()
        if half:
            found[field] = half
    return found
