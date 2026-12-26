"""One meeting, one record: its notes reach The Machine up to three ways, and they make one set of to-dos with the
meeting as their source ("Notes from Board meeting Q4 · Wed 28 Oct").

- The meeting app's own record (machine/meetings/meeting_notes.py): Zoom's AI Companion summary, Gemini's notes from Google Meet,
  Teams' notes, or notes added to the meeting.
- Its calendar event, edited once it began: notes a person or a notes app put in its description. A changed event is a
  new version of its signal, so the review reads it again after the meeting (calendar_notes).
- The same notes by mail: the meeting app sends its summary to the host (MAIL_FROM, the app's own sending address).

Which meeting a mail or a record is of is plain code, never a model: a record by meeting_notes.match; a mail by the
Zoom meeting ID it names, else by the meeting title it carries, else by when: the owner's meeting that ended just before
it came, when no other one ended near that time. No meeting is better than another meeting's.

The review is told the meeting and the open to-dos already made from it (hint), and a new to-do from one of them is held
until it says whether one of those is the same next step (same_meeting_cards, Store.suggest). The same notes arriving a
second way join that to-do quietly (joins_quietly): no second to-do, no second notification. Whatever came first, the
meeting leads its source line (lead)."""
from __future__ import annotations

import datetime as dt
import json
import re

from machine.meetings import meeting_notes
from machine import timeutil
from machine import table_names, todo_states

# The meeting apps' own sending address for their notes mail, read from the From address: a sender, never the words
MAIL_FROM = {'no-reply@zoom.us': 'Zoom', 'gemini-notes@google.com': 'Google Meet'}
MAIL_KINDS = ('gmail.message', 'ms_graph.message', 'outlook.message')
RECORDS = meeting_notes.KINDS + ('zoom.transcript', 'google_meet.transcript', 'teams.transcript', 'granola.transcript', 'fireflies.transcript', 'notion.transcript')
MAIL_AFTER_HOURS = 6  # a notes mail comes within hours of the meeting's end
MAIL_EARLY_MINUTES = 45  # a call can end before its calendar slot does
CLEAR_MINUTES = 30  # by time alone, the nearest ending meeting only when the next nearest is this much further
# Zoom's notes mail says when its meeting began, in the Zoom account's time zone (Zoom's own layout, US style)
TOLD = re.compile(r'\bTime:\s*(\d{1,2})/(\d{1,2})/(\d{4})\s+(\d{1,2}):(\d{2})\s*([AP]M)\b', re.I)
ZONES = (dt.timedelta(hours=-12), dt.timedelta(hours=14))  # the time zones a clock time can be in, from UTC
TOLD_SLACK = dt.timedelta(minutes=30)  # a call starts a while before or after its calendar slot
MAIL_NOTES_DAYS = 2  # a meeting's notes mail comes within this many days of its end (notes_mail_of)
ZOOM_SENDER = 'no-reply@zoom.us'
NAMES = re.compile(r'\bassets for .+ (?:are|is) ready\b', re.I)  # Zoom's subject naming the meeting's topic
OPEN = todo_states.OPEN  # review.CARD_OPEN, without importing the Store

MAIL_RULE = ('This mail is the meeting app\'s notes of a meeting: the same record as that meeting\'s notes on its '
             'calendar event. Make each next step one to-do led by the meeting: event_ids start with notes_event_id when '
             'there is one, else the meeting\'s event_id, then this mail. When an open to-do in todos already has that next '
             'step, suggest with its card_id instead; never a second to-do for it.')
RECORD_RULE = ('These open to-dos were already made from this meeting\'s notes (by mail, or another record of it). For a '
               'next step one of them has, suggest with its card_id and this signal first in event_ids: the meeting becomes '
               'its source. A new to-do only for a next step none of them has.')
CALENDAR_RULE = ('This meeting has ended, and its event was edited once it began. When its description now holds notes '
                 '(a summary, decisions, next steps, written by a person or a notes app), they are this meeting\'s record: '
                 'make its follow-ups from them as from meeting notes, each with this event as evidence. An agenda or the '
                 'invite text alone is no to-do.')


def _meta(row):
    m = row['metadata'] if isinstance(row['metadata'], dict) else json.loads(row['metadata'] or '{}')
    return m if isinstance(m, dict) else {}


def _sender(m):
    found = re.findall(r'(?<![^\s<>"\',;])[^\s<>"\',;]+@[^\s<>"\',;]+', str(m.get('from') or ''))
    return found[0].lower() if found else ''


def notes_mail(row):
    """Whether this signal is a meeting app's notes mail: mail that came from that app's own sending address."""
    if row['kind'] not in MAIL_KINDS:
        return False
    m = _meta(row)
    return _sender(m) in MAIL_FROM and 'SENT' not in (m.get('labels') or [])


def _description(row):
    """The event's description: its body without the location and guest lines calendar_event adds."""
    m = _meta(row)
    lines = str(row.get('body') or '').split('\n')
    if lines and lines[-1].startswith('Participants: '):
        lines = lines[:-1]
    if lines and m.get('location') and lines[-1] == m['location']:
        lines = lines[:-1]
    return '\n'.join(lines).strip()


def calendar_notes(row, at=None):
    """Whether a calendar event may now carry its meeting's notes: it has ended, it was edited once it began, and it
    has a description. What the description says is the review's to judge (CALENDAR_RULE)."""
    if row['kind'] != 'calendar.event' or row.get('deleted'):
        return False
    m = _meta(row)
    start, end, edited = (meeting_notes.stamp(row['occurred_at']), meeting_notes.stamp(m.get('end_at')),
                          meeting_notes.stamp(m.get('updated')))
    at = at or timeutil.clock()
    return bool(start and end and edited and not m.get('all_day') and m.get('status') != 'cancelled'
                and end <= at and edited >= start and _description(row))


def _owned(m):
    from machine.sources.calendar import calendar_owned  # the Store's sources, loaded when needed (no import cycle)
    return calendar_owned(m)


def _plain(text):
    return ' '.join(re.sub(r'[^\w]+', ' ', str(text or '').lower()).split())


def told_time(row):
    """When a Zoom notes mail says its meeting began ("Time: 12/07/2026 09:03 AM"), as a clock time in the Zoom account's
    own time zone, which the mail doesn't name: a naive datetime, or None."""
    found = TOLD.search(str(row.get('body') or ''))
    if not found:
        return None
    month, day, year, hour, minute, half = found.groups()
    try:
        return dt.datetime(int(year), int(month), int(day), int(hour) % 12 + (12 if half.upper() == 'PM' else 0), int(minute))
    except ValueError:
        return None


def zoom_summary(body):
    """The meeting summary a Zoom notes mail carries in it: from its Meeting summary heading to its View in Zoom link
    (Zoom's own layout), or '' when it has none (a meeting the owner joined: its notes are only linked)."""
    lines = str(body or '').split('\n')
    head = next((n for n, line in enumerate(lines) if line.strip() == 'Meeting summary'), None)
    if head is None:
        return ''
    end = next((n for n in range(head + 1, len(lines)) if lines[n].strip() == 'View in Zoom'), None)
    return '\n'.join(lines[head + 1:end]).strip() if end else ''


def mail_meeting(db, row):
    """The owner's calendar meeting (a dict) a meeting app's notes mail is of, or None. A mail that names its meeting
    is matched by that name only, never another meeting by time: a Zoom mail that says when its meeting began
    (told_time), by Zoom meeting ID or title among the meetings that began then in any time zone (UTC-12 to UTC+14),
    so one that came hours later still finds it; one whose subject names its topic (NAMES) or with a Zoom meeting ID, by
    that among those that ended near when it came. Any other mail: by its title, else by when it came (the meeting
    that ended just before, alone)."""
    at = meeting_notes.stamp(row['occurred_at'])
    if not at:
        return None
    told = told_time(row)
    told = told.replace(tzinfo=dt.timezone.utc) if told and told <= at.replace(tzinfo=None) + ZONES[1] else None
    since = min(at - dt.timedelta(days=1), told - ZONES[1] - TOLD_SLACK) if told else at - dt.timedelta(days=1)
    found = []
    for event in db.execute("SELECT id,account_id,source_id,title,body,occurred_at,metadata FROM events WHERE kind='calendar.event' "
                            'AND deleted=0 AND occurred_at>=? AND occurred_at<=?',
                            (since.isoformat(), at.isoformat())):
        event = dict(event)
        start, end, m = meeting_notes._span(event)
        if not start or m.get('all_day') or m.get('status') == 'cancelled' or not _owned(m) or start > at:
            continue
        if told:
            if told - ZONES[1] - TOLD_SLACK <= start <= told - ZONES[0] + TOLD_SLACK:
                found.append((None, event, m))
        elif at - dt.timedelta(hours=MAIL_AFTER_HOURS) <= end <= at + dt.timedelta(minutes=MAIL_EARLY_MINUTES):
            found.append((abs((at - end).total_seconds()), event, m))
    if not found:
        return None
    named = _by_name(row, found)
    if named or told or NAMES.search(str(row.get('title') or '')) or meeting_notes.zoom_ids(row.get('title'), row.get('body')):
        return named
    found.sort(key=lambda x: x[0])
    if len(found) == 1 or found[1][0] - found[0][0] >= CLEAR_MINUTES * 60:
        return found[0][1]
    return None


def _by_name(row, found):
    """Of these meetings, the one the mail names by its Zoom meeting ID, else by its title, or None."""
    ids = meeting_notes.zoom_ids(row.get('title'), row.get('body'))
    named = [e for _, e, m in found if ids & meeting_notes.zoom_ids(m.get('location'), e.get('body'))]
    if len(named) == 1:
        return named[0]
    subject = _plain(row.get('title'))
    titled = [e for _, e, _ in found if len(_plain(e['title'])) >= 4 and _plain(e['title']) in subject]
    return titled[0] if len(titled) == 1 else None


def zoom_mail_notes(db, event):
    """The Zoom notes mail of this calendar meeting (a row of meeting_notes.meeting), for its Notes while Zoom's own record
    of it isn't here: {'id', 'title', 'text': the summary in it or '', 'url': its link to the notes in Zoom or None},
    the one with a summary first, else the newest; both from that one mail; or None. Only a mail whose sender was
    verified (verified_sender.KEY: it passed its DKIM or DMARC check) counts as Zoom's: any other stays a mail.
    Matched as any notes mail is (mail_meeting)."""
    start, end, _ = meeting_notes._span(dict(event))
    if not start:
        return None
    best = None
    for row in db.execute("SELECT id,kind,title,body,occurred_at,metadata FROM events WHERE deleted=0 AND kind IN (SELECT value FROM json_each(?)) "
                          f"AND account_id IN {table_names.ACCOUNTS} AND occurred_at>=? AND occurred_at<=? AND instr(lower(json_extract(metadata,'$.from')),?) ORDER BY occurred_at,id",
                          (json.dumps(MAIL_KINDS), (end - dt.timedelta(minutes=MAIL_EARLY_MINUTES)).isoformat(),
                           (end + dt.timedelta(days=MAIL_NOTES_DAYS)).isoformat(), ZOOM_SENDER)).fetchall():
        row, m = dict(row), _meta(row)
        if not notes_mail(row) or _sender(m) != ZOOM_SENDER or m.get('verified_sender') is not True:
            continue
        link = m.get('notes_url')
        link = link if isinstance(link, str) and re.match(r'https://([a-z0-9-]+\.)*zoom\.us/', link) else None
        text = zoom_summary(row['body'])
        if (text or link) and (not best or text or not best['text']) and (mail_meeting(db, row) or {}).get('id') == event['id']:
            best = {'id': row['id'], 'title': row['title'], 'text': text, 'url': link}
    return best


def _full(db, event_id):
    row = db.execute('SELECT id,account_id,source_id,kind,title,body,occurred_at,metadata,deleted FROM events WHERE id=?', (event_id,)).fetchone()
    return dict(row) if row else None


def meeting_of(db, event_id, at=None):
    """(the meeting's calendar event as a dict, how this signal is of it: 'record', 'event' or 'mail'), or (None, None)."""
    row = _full(db, event_id)
    if not row or row.get('deleted'):
        return None, None
    if row['kind'] in RECORDS:
        found = meeting_notes.match(db, row)
        return (dict(found), 'record') if found else (None, None)
    if row['kind'] == 'calendar.event':
        return (row, 'event') if calendar_notes(row, at) else (None, None)
    if notes_mail(row):
        found = mail_meeting(db, row)
        return (found, 'mail') if found else (None, None)
    return None, None


def _meetings(db, event_ids, at=None, events=False):
    """{event id: (meeting id, how)} for those of these signals that are of a meeting. events: a calendar event counts
    as its own meeting even with no notes in it."""
    out = {}
    for i in event_ids:
        if isinstance(i, int) and not isinstance(i, bool):
            found, how = meeting_of(db, i, at)
            if not found and events:
                row = _full(db, i)
                found, how = (row, 'plain') if row and row['kind'] == 'calendar.event' and not row['deleted'] else (None, None)
            if found:
                out[i] = (found['id'], how)
    return out


def _candidates(db, ids):
    """Of these event ids, those that may be of a meeting, by kind (a cheap pass before matching each)."""
    ids = sorted({i for i in ids if isinstance(i, int) and not isinstance(i, bool)})
    if not ids:
        return set()
    kinds = (*RECORDS, 'calendar.event', *MAIL_KINDS)
    return {r[0] for r in db.execute("SELECT id FROM events WHERE deleted=0 AND kind IN (SELECT value FROM json_each(?)) "
                                     "AND id IN (SELECT value FROM json_each(?))", (json.dumps(kinds), json.dumps(ids)))}


def same_meeting_cards(db, event_ids, limit=4, at=None):
    """Open to-dos already made from the same meeting as these signals, by another of its records: a to-do from its
    notes mail for its Zoom summary, and the other way round. [{'id', 'title', 'status'}]."""
    mine = _meetings(db, _candidates(db, event_ids), at)
    if not mine:
        return []
    meetings = {meeting for meeting, _ in mine.values()}
    cards = db.execute("SELECT id,title,status,event_ids FROM suggestions WHERE status IN (SELECT value FROM json_each(?)) "
                       'ORDER BY created_at DESC LIMIT 200', (json.dumps(OPEN),)).fetchall()
    held = {c['id']: [i for i in json.loads(c['event_ids'] or '[]') if i not in mine] for c in cards}
    maybe = _candidates(db, {i for ids in held.values() for i in ids})
    theirs = _meetings(db, maybe, at)
    found = []
    for card in cards:
        if any(i in theirs and theirs[i][0] in meetings for i in held[card['id']]) and not set(event_ids) <= set(json.loads(card['event_ids'] or '[]')):
            found.append({'id': card['id'], 'title': card['title'], 'status': card['status']})
        if len(found) >= limit:
            break
    return found


def joins_quietly(db, old_ids, added_ids, at=None):
    """Whether the signals added to a to-do are only the same meeting's notes again, by another way (its record, its
    event or its notes mail), for a meeting the to-do is already from: they join it without bringing it back."""
    if not added_ids:
        return False
    new = _meetings(db, added_ids, at, events=True)
    if len(new) != len(set(added_ids)) or all(how == 'plain' for _, how in new.values()):
        return False  # something else, or only the meeting's event: news the review judged as such
    old = {m for m, _ in _meetings(db, _candidates(db, old_ids), at).values()}
    return all(m in old for m, _ in new.values())


def lead(db, rows, at=None):
    """The source line's rows, the meeting first when a notes mail would lead it, and the meeting's title when the line
    names the meeting's notes ("notes from <title>"), else None."""
    if not rows or db is None:
        return rows, None
    first = rows[0]
    if first['kind'] in MAIL_KINDS and notes_mail(_full(db, first['id']) or first):
        mail = _meetings(db, [first['id']], at).get(first['id'])
        if mail:
            # its own record of that meeting first (Zoom's notes), else the meeting's event
            same = [(0 if how == 'record' else 1, n, r) for n, r in enumerate(rows[1:])
                    for found, how in [meeting_of(db, r['id'], at)] if found and found['id'] == mail[0]]
            if not same:
                same = [(1, n, r) for n, r in enumerate(rows[1:]) if r['id'] == mail[0]]
            if same:
                _, _, chosen = min(same, key=lambda x: x[:2])
                rows = [chosen, *[r for r in rows if r['id'] != chosen['id']]]
                if chosen['id'] == mail[0]:  # the meeting's own event, notes in it or not: the mail's notes are of it
                    return rows, ' '.join(str((_full(db, mail[0]) or {}).get('title') or '').split()) or None
    first = rows[0]
    if first['kind'] in RECORDS or first['kind'] == 'calendar.event':
        found, _ = meeting_of(db, first['id'], at)
        if found:
            return rows, ' '.join(str(found['title'] or '').split()) or None
    if first['kind'] == 'calendar.event':
        # The meeting's event leads (as MAIL_RULE asks) with no notes in it: its notes that came with it, its own record or
        # its notes mail, make the line the meeting's notes, its own record leading (Zoom's notes)
        notes = [(0 if how == 'record' else 1, n, r) for n, r in enumerate(rows[1:])
                 if r['kind'] in RECORDS or r['kind'] in MAIL_KINDS
                 for found, how in [meeting_of(db, r['id'], at)] if found and found['id'] == first['id']]
        if notes:
            rank, _, chosen = min(notes, key=lambda x: x[:2])
            if rank == 0:
                rows = [chosen, *[r for r in rows if r['id'] != chosen['id']]]
            return rows, ' '.join(str((_full(db, first['id']) or {}).get('title') or '').split()) or None
    return rows, None


def hint(db, row, at=None):
    """What a review is told on a signal that is of a meeting: the meeting, its record, and the open to-dos already
    made from it, with the rule. None for other signals."""
    if row['kind'] not in RECORDS and row['kind'] != 'calendar.event' and not notes_mail(row):
        return None
    found, how = meeting_of(db, row['id'], at)
    if not found:
        return None
    todos = same_meeting_cards(db, [row['id']], at=at)
    out = {'event_id': found['id'], 'title': found['title']}
    if how == 'mail':
        day = (meeting_notes.stamp(found['occurred_at']) or timeutil.clock()).date().isoformat()
        record = meeting_notes.for_event(db, found['id'], day)
        return {**out, **({'notes_event_id': record['id']} if record else {}), **({'todos': todos} if todos else {}), 'rule': MAIL_RULE}
    rules = [CALENDAR_RULE] if how == 'event' else []
    if todos:
        rules.append(RECORD_RULE)
    return {**out, **({'todos': todos} if todos else {}), 'rule': ' '.join(rules)} if rules else None
