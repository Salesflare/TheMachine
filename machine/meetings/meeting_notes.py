"""A meeting's two records, kept apart: its Notes (a summary, decisions, action items; written by a person or an AI) and
its Transcript (the verbatim record of what was said). Each comes from the meeting app (connectors/zoom.py: the AI
Companion summary is Notes, the transcript is Transcript; connectors/google_meet.py: Gemini's notes are Notes, the
transcript is Transcript) or is added to the meeting itself (pasted or uploaded by the owner on the meeting in the
Calendar, or saved by a Do it run). The owner's and the app's never replace each other: when both are there, both
show, each with its source.

Added ones are a signal each (kind meeting.notes, meeting.transcript) on the meeting's own calendar account, so they
are Work or Personal as the meeting is, are reviewed like other notes, and go to the team only as the meeting does
(machine/shared_graph/core.py). They carry the meeting's guests, so sharing judges them by the same people. One of each per meeting
(source_id notes:<the meeting's event id>, transcript:<the meeting's event id>): saving again replaces it, or adds
below it. Text is never moved from one to the other on its own, except once for notes saved before the two were apart
(transcript_moves, at the start).

The app's are matched by plain code, never by a model: the calendar event the notes name (Granola and Fireflies give its event
id); the Zoom meeting ID or Google Meet link in the calendar event (its join link or "Meeting ID" in the location or
description), or the event series Fireflies names, at about the same time; else the time alone, all Google Meet gives (start within a few minutes, or mostly
overlapping), preferring the event the notes' host was in. Two events that fit equally well match neither: no notes is
better than another meeting's notes. What the notes say is read by the review, which judges it by meaning."""
from __future__ import annotations

import datetime as dt
import hashlib
import json
import re
import i18n
from machine import kinds as kind_rows, table_names
from machine.meetings.calendar_busy import LONGEST
from machine.owner_error import OwnerError
from machine.sources.calendar import shown_times

NOTES, TRANSCRIPT = 'meeting.notes', 'meeting.transcript'
ADDED = NOTES
FIELDS = {'notes': NOTES, 'transcript': TRANSCRIPT}  # the field's name in the API, and its kind
PREFIX = {NOTES: 'notes:', TRANSCRIPT: 'transcript:'}
# The Machine's own notes of a meeting (machine/briefings/writer.py): a notes signal of their own next to the owner's and the app's,
# never in their place (source_id machine-notes:<the meeting's event id>)
OURS = 'machine-notes:'
# Where the owner recorded a meeting themselves (machine/app/wear.py): their watch, the desktop app, or their phone. A
# step nobody else took on is theirs (meeting_writer._recorder), and its notes get a to-do that opens them (wear_notes_ready).
OWN_RECORDINGS = ('wear', 'desktop', 'phone')
ZOOM = {'notes': 'zoom.summary', 'transcript': 'zoom.transcript'}
GOOGLE_MEET = {'notes': 'google_meet.notes', 'transcript': 'google_meet.transcript'}
TEAMS = {'notes': 'teams.notes', 'transcript': 'teams.transcript'}  # Copilot's notes, Teams' transcript (connectors/teams.py)
GRANOLA = {'notes': 'granola.notes', 'transcript': 'granola.transcript'}  # Granola's notes and transcript (connectors/granola.py)
FIREFLIES = {'notes': 'fireflies.notes', 'transcript': 'fireflies.transcript'}  # Fireflies' summary and transcript (connectors/fireflies.py)
NOTION = {'notes': 'notion.notes', 'transcript': 'notion.transcript'}  # Notion AI meeting notes, a transcript page (connectors/notion.py)
# a meeting app's records of each field, by its key in read(): its service (machine/kinds.py)
SOURCES = {kind_rows.KINDS[app['notes']]['service']: app for app in (ZOOM, GOOGLE_MEET, TEAMS, GRANOLA, FIREFLIES, NOTION)}
KINDS = (NOTES, TRANSCRIPT, 'zoom.summary', 'google_meet.notes', 'teams.notes', 'granola.notes', 'fireflies.notes', 'notion.notes')  # a meeting's record for its follow-ups, in this order (for_event)
SOURCE = {'zoom.summary': 'Zoom', 'zoom.transcript': 'Zoom', 'google_meet.notes': 'Google Meet', 'google_meet.transcript': 'Google Meet',
          'teams.notes': 'Teams', 'teams.transcript': 'Teams', 'granola.notes': 'Granola', 'granola.transcript': 'Granola',
          'fireflies.notes': 'Fireflies', 'fireflies.transcript': 'Fireflies',
          'notion.notes': 'Notion', 'notion.transcript': 'Notion',
          NOTES: 'Meeting', TRANSCRIPT: 'Meeting'}
MAX_CHARS = 400_000  # a long meeting's full transcript fits
READ_CHARS = 20_000  # one read of a field for a tool result; the rest with offset
SAME_ID_HOURS = 3  # a recurring Zoom meeting keeps its ID: the same ID only counts at about the same time
NEAR_MINUTES = 20
LINK = re.compile(r'zoom\.us/(?:j|w|s|wc/join)/(\d{9,12})\b', re.I)
SPOKEN = re.compile(r'Meeting\s+ID\s*:?\s*(\d{3}[\s-]?\d{3,4}[\s-]?\d{3,5})\b', re.I)
MEET = re.compile(r'meet\.google\.com/([a-z]{3}-[a-z]{4}-[a-z]{3})\b', re.I)


def stamp(value):
    try:
        parsed = dt.datetime.fromisoformat(str(value).replace('Z', '+00:00'))
    except (TypeError, ValueError):
        return None
    return parsed if parsed.tzinfo else parsed.replace(tzinfo=dt.timezone.utc)


def zoom_ids(*texts):
    """The Zoom meeting IDs a calendar event names, as digits."""
    found = set()
    for text in texts:
        text = str(text or '')
        found |= set(LINK.findall(text))
        found |= {re.sub(r'\D', '', m) for m in SPOKEN.findall(text)}
    return found


def _span(event):
    m = event['metadata'] if isinstance(event['metadata'], dict) else json.loads(event['metadata'] or '{}')
    start = stamp(event['occurred_at'])
    end = stamp(m.get('end_at')) or (start + dt.timedelta(hours=1) if start else None)
    return start, end, m


def _people(m):
    emails = {str((m.get('organizer') or {}).get('email') or '').lower()}
    emails |= {str(a.get('email') or '').lower() for a in m.get('attendees') or [] if isinstance(a, dict)}
    return emails - {''}


def candidates(db, start):
    """Calendar events around the notes' start (a day either side; times are compared parsed, not as text)."""
    rows = db.execute("SELECT id,source_id,title,body,occurred_at,metadata FROM events WHERE kind='calendar.event' AND deleted=0 "
                      'AND occurred_at>=? AND occurred_at<=?',
                      ((start - dt.timedelta(days=1)).isoformat(), (start + dt.timedelta(days=1)).isoformat())).fetchall()
    return [dict(r) for r in rows]


def match(db, notes, overlap_only=False, keep=None):
    """The calendar event (a dict with id, title, occurred_at, metadata) these notes are of, or None. overlap_only: for
    notes whose times are their only evidence (a watch recording): only a meeting they overlap counts, and only when
    exactly one of the likeliest does (_likelier: with someone else, then with a call link). keep: with overlap_only,
    which meetings count at all (keep(event)), so one the owner isn't going to never makes another one ambiguous."""
    if notes.get('kind') in PREFIX:  # added to the meeting itself: that meeting, while it is there
        found = meeting(db, _meeting_id(notes.get('source_id')))
        return dict(found) if found else None
    m = notes['metadata'] if isinstance(notes['metadata'], dict) else json.loads(notes['metadata'] or '{}')
    start = stamp(m.get('start_at')) or stamp(notes['occurred_at'])
    if not start:
        return None
    end = stamp(m.get('end_at')) or start + dt.timedelta(hours=1)
    meeting_id = re.sub(r'\D', '', str(m.get('meeting_id') or ''))
    meet = {c.lower() for c in MEET.findall(str(m.get('meeting_link') or ''))}  # the Google Meet a notes app names (Fireflies)
    series = str(m.get('calendar_series_id') or '')  # the event series it names: every occurrence has it, so only near its time
    host = str(m.get('host_email') or '').lower()
    named = str(m.get('calendar_event_id') or '')
    if m.get('start_guessed'):
        # Only when the record was made (a page a notes app wrote after the call), not when the meeting began: the one
        # meeting going on then, or just ended, and only when it is the only one; never one that starts at that moment
        going = [e for e in candidates(db, start) for begun, ended, em in [_span(e)]
                 if begun and ended and begun < start <= ended and em.get('status') != 'cancelled' and not em.get('all_day')]
        return going[0] if len(going) == 1 else None
    by_id, by_time = [], []
    for event in candidates(db, start):
        begun, ended, em = _span(event)
        if not begun or em.get('status') == 'cancelled':
            continue
        if named and event.get('source_id') == named:
            return event  # the calendar event the notes name, by its own id
        if em.get('all_day'):
            continue
        overlap = (min(end, ended) - max(start, begun)).total_seconds()
        same = (meeting_id and meeting_id in zoom_ids(em.get('location'), event.get('body'))
                or meet & {c.lower() for c in MEET.findall(' '.join(str(x or '') for x in (em.get('video'), em.get('location'), event.get('body'))))}
                or series and series in (em.get('recurring_event_id'), str(em.get('ical_uid') or '').removesuffix('@google.com')))
        if same and abs(begun - start) <= dt.timedelta(hours=SAME_ID_HOURS):
            # One ID can be on several invites (the owner's personal room): the one the meeting ran in comes first
            by_id.append(((overlap <= 0, abs(begun - start)), event))
            continue
        if overlap_only:
            if overlap > 0 and (keep is None or keep(event)):
                by_time.append((_likelier(em, event), event))
        elif abs(begun - start) <= dt.timedelta(minutes=NEAR_MINUTES) or overlap >= 0.5 * max(60, (end - start).total_seconds()):
            by_time.append((host in _people(em), event))
    if by_id:
        by_id.sort(key=lambda x: x[0])
        return by_id[0][1] if len(by_id) == 1 or by_id[0][0] < by_id[1][0] else None
    if overlap_only and by_time:  # of those it overlaps, only the likeliest (_likelier)
        best = max(rank for rank, _ in by_time)
        by_time = [x for x in by_time if x[0] == best]
    elif host and any(hosted for hosted, _ in by_time):
        by_time = [x for x in by_time if x[0]]
    return by_time[0][1] if len(by_time) == 1 else None


def _likelier(m, event):
    """How likely a calendar meeting is the one a recording made during it is of: (someone besides the owner is in it,
    it has a Zoom, Meet or Teams link). A block the owner put on their calendar alone never makes a call with others at
    that time ambiguous, nor does a meeting in a room make a call ambiguous."""
    from machine.meetings import video_links
    organizer = m.get('organizer') or {}
    others = (any(isinstance(a, dict) and not a.get('self') and not a.get('resource') for a in m.get('attendees') or [])
              or bool(organizer.get('email')) and not organizer.get('self'))
    call = video_links.video_call(' '.join(str(x or '') for x in (m.get('location'), m.get('video'), event.get('body'))))
    return bool(others), bool(call)


def for_event(db, event_id, day, kinds=KINDS):
    """The record of calendar event `event_id` (its day as YYYY-MM-DD) for its follow-ups, or None: its added Notes,
    else its added Transcript, else the newest Zoom summary that matches it (kinds narrows that, in its own order)."""
    start = dt.date.fromisoformat(day)
    asked = json.dumps(list(kinds))
    rows = db.execute('SELECT id,kind,source_id,title,body,occurred_at,metadata FROM events WHERE kind IN (SELECT value FROM json_each(?)) AND deleted=0 '
                      f'AND account_id IN {table_names.ACCOUNTS} AND occurred_at>=? AND occurred_at<? ORDER BY (SELECT min(key) FROM json_each(?) WHERE value=events.kind),occurred_at DESC,id',
                      (asked, (start - dt.timedelta(days=1)).isoformat(), (start + dt.timedelta(days=2)).isoformat(), asked)).fetchall()
    for notes in rows:
        found = match(db, dict(notes))
        if found and found['id'] == event_id:
            return dict(notes)
    return None


# ------------------------------------------------------------------ notes and transcripts added to a meeting
def _meeting_id(source_id):
    m = re.fullmatch(r'(?:notes|transcript|machine-notes):(\d+)', str(source_id or ''))
    return int(m[1]) if m else None


def field_kind(field):
    """The kind of a field named in the API ('notes' or 'transcript'; notes when left out)."""
    kind = FIELDS.get(str(field or 'notes'))
    if not kind:
        raise ValueError('field is notes (a summary, decisions, action items) or transcript (what was said, word for word)')
    return kind


def meeting(db, event_id):
    """The calendar meeting with this events id, or None."""
    try:
        event_id = int(event_id)
    except (TypeError, ValueError):
        return None
    return db.execute("SELECT id,account_id,source_id,title,body,occurred_at,metadata FROM events WHERE id=? AND kind='calendar.event' AND deleted=0",
                      (event_id,)).fetchone()


def added(db, event, kind=NOTES):
    """The notes (or, with kind TRANSCRIPT, the transcript) added to this meeting (a row of `meeting`), or None."""
    return db.execute('SELECT id,title,body,occurred_at,metadata,ingested_at FROM events WHERE account_id=? AND source_id=? AND kind=? AND deleted=0',
                      (event['account_id'], PREFIX[kind] + str(event['id']), kind)).fetchone()


def recorded(row):
    """The ids of the recordings a transcript (a row of `added`, or None) was joined from."""
    return list(json.loads(row['metadata'] or '{}').get('pieces') or []) if row else []


def added_for(db, event_ids):
    """{meeting event id: {'notes': {by, at, chars}, 'transcript': {...}}} for those of these meetings that have notes
    or a transcript added (each key only when it has that): the Calendar's marker."""
    ids = sorted({int(i) for i in event_ids})
    if not ids:
        return {}
    out = {}
    # on the meeting's own account, where they are kept (plan): each found by its account and id, not looked for in every account
    for kind, field, sql in ((NOTES, 'notes', "SELECT n.source_id,n.body,n.metadata FROM json_each(?2) j CROSS JOIN events m ON m.id=j.value CROSS JOIN events n "
                                              "ON n.account_id=m.account_id AND n.source_id=?1||j.value WHERE n.kind='meeting.notes' AND n.deleted=0"),
                             (TRANSCRIPT, 'transcript', "SELECT n.source_id,n.body,n.metadata FROM json_each(?2) j CROSS JOIN events m ON m.id=j.value CROSS JOIN events n "
                                                        "ON n.account_id=m.account_id AND n.source_id=?1||j.value WHERE n.kind='meeting.transcript' AND n.deleted=0")):
        for r in db.execute(sql, (PREFIX[kind], json.dumps(ids))):
            m = json.loads(r['metadata'] or '{}')
            out.setdefault(_meeting_id(r['source_id']), {})[field] = {'by': m.get('added_by') or 'owner', 'at': m.get('added_at'),
                                                                       'chars': len(r['body'] or '')}
    return out


def clean(text):
    """The text as given: line endings made plain and the ends trimmed; Markdown stays as it is."""
    text = str(text or '').replace('\r\n', '\n').replace('\r', '\n').replace('\x00', '')
    return text.strip('\n').rstrip()


def _people_meta(em):
    people = lambda a: {k: a[k] for k in ('email', 'displayName', 'self', 'resource', 'responseStatus') if k in a}
    return {**({'organizer': people(em['organizer'])} if isinstance(em.get('organizer'), dict) else {}),
            'attendees': [people(a) for a in em.get('attendees') or [] if isinstance(a, dict)][:200]}


def plan(db, event_id, text, by, at, append=False, field='notes', written_from=None, via=None, heard=False, recording=None):
    """What saving a meeting's notes (or its transcript: field) changes: (result, write). Adds it, or replaces the one it
    has (append: below it); empty text removes it. Only that field: the other is never touched, whatever the text
    looks like. by: 'owner' or 'machine'; written_from: 'transcript' when The Machine wrote the notes from the
    meeting's transcript (machine/briefings/writer.py), shown as such. via: one of OWN_RECORDINGS for a recording the owner made
    on their watch or the desktop app (machine/app/wear.py), kept with it; heard: Listen all day heard it in passing
    (not a recording the owner chose), so the meeting app's own transcript, when it has one, comes first
    (meeting_writer.source); recording: its own id, kept in the transcript's `pieces`, so a finish asked again is known
    (recorded). write is None (nothing changes), ('remove', id), ('update', id, row) or
    ('insert', row): Store.save_meeting_notes makes it, as only assistant.py writes events (sealed). It becomes a new
    version of its signal, so the next review reads it."""
    kind = field_kind(field)
    event = meeting(db, event_id)
    if not event:
        raise ValueError('No meeting with that event_id. Find it with day (and query) first')
    text = clean(text)
    old = added(db, event, kind)
    if append and old and text:
        text = old['body'].rstrip() + '\n\n' + text
    if len(text) > MAX_CHARS:
        if kind == TRANSCRIPT:
            raise OwnerError(f'A transcript can be up to {MAX_CHARS:,} characters')
        raise OwnerError(f'Notes can be up to {MAX_CHARS:,} characters')
    source_id = PREFIX[kind] + str(event['id'])
    result = {'event_id': event['id'], 'title': event['title'], 'field': 'transcript' if kind == TRANSCRIPT else 'notes'}
    if not text:
        return {**result, 'removed': bool(old)}, ('remove', old['id']) if old else None
    em = json.loads(event['metadata'] or '{}')
    pieces = [*(recorded(old) if append else []), *([recording] if recording else [])]
    meta = {'event_id': event['id'], 'start_at': event['occurred_at'], 'end_at': em.get('end_at'), 'format': 'markdown', 'field': result['field'],
            'added_by': 'owner' if by == 'owner' else 'machine', 'added_at': at,
            **({'written_from': 'transcript'} if written_from == 'transcript' and by != 'owner' else {}),
            **({'via': via} if via else {}), **({'heard': True} if heard else {}), **({'pieces': pieces} if pieces else {}), **_people_meta(em)}  # the meeting's people, so sharing judges it by the same people as the meeting
    digest = hashlib.sha256(text.encode()).hexdigest()
    row = db.execute('SELECT id,content_hash,deleted FROM events WHERE account_id=? AND source_id=?', (event['account_id'], source_id)).fetchone()
    result['chars'] = len(text)
    if row and row['content_hash'] == digest and not row['deleted']:
        return {**result, 'notes_id': row['id'], 'unchanged': True}, None
    record = {'account_id': event['account_id'], 'source_id': source_id, 'kind': kind, 'occurred_at': event['occurred_at'], 'title': event['title'],
              'body': text, 'metadata': json.dumps(meta), 'content_hash': digest, 'ingested_at': at}
    return ({**result, **({'replaced': True} if old and not append else {}), **({'appended': True} if old and append else {})},
            ('update', row['id'], record) if row else ('insert', record))


def ours(db, event):
    """The Machine's own notes of this meeting (a row of `meeting`), or None."""
    return db.execute("SELECT id,body,metadata,ingested_at FROM events WHERE account_id=? AND source_id=? AND kind='meeting.notes' AND deleted=0",
                      (event['account_id'], OURS + str(event['id']))).fetchone()


def plan_ours(db, event_id, text, at, written_from, extra=None):
    """What saving The Machine's own notes of a meeting changes (machine/briefings/writer.py): a write for
    Store.save_meeting_notes, or None when they are the same. A notes signal of their own (OURS), so the owner's notes
    and the app's stay as they are; with the meeting's people, so sharing judges them as the meeting. written_from:
    'transcript' or 'notes', what they were written from; extra: more metadata (the files they were checked against)."""
    event = meeting(db, event_id)
    text = clean(text)[:MAX_CHARS]
    if not event or not text:
        return None
    em = json.loads(event['metadata'] or '{}')
    meta = {'event_id': event['id'], 'start_at': event['occurred_at'], 'end_at': em.get('end_at'), 'format': 'markdown', 'field': 'notes',
            'added_by': 'machine', 'added_at': at, 'written_from': written_from, 'with_context': True, **(extra or {}), **_people_meta(em)}
    digest = hashlib.sha256(text.encode()).hexdigest()
    source_id = OURS + str(event['id'])
    row = db.execute('SELECT id,content_hash,deleted,metadata FROM events WHERE account_id=? AND source_id=?', (event['account_id'], source_id)).fetchone()
    if row and row['content_hash'] == digest and not row['deleted'] and json.loads(row['metadata'] or '{}').get('written_from') == written_from:
        return None  # the same notes from the same record (a transcript after notes always counts: meeting_writer.due)
    record = {'account_id': event['account_id'], 'source_id': source_id, 'kind': NOTES, 'occurred_at': event['occurred_at'], 'title': event['title'],
              'body': text, 'metadata': json.dumps(meta), 'content_hash': digest, 'ingested_at': at}
    return ('update', row['id'], record) if row else ('insert', record)


# A transcript line: a timestamp and a speaker, in either order ("[0:01] Speaker 1: ...", "00:01:02 Dana: ...",
# "Dana (00:01): ...", "Dana  0:01" with the words on the next lines), or a WebVTT cue timing. Structure only, never words.
TIME = r'[\[(]?(?:\d{1,2}:)?\d{1,2}:\d{2}(?:[.,]\d{1,3})?[\])]?'
TURN = re.compile(r'^\s*(?:[-*]\s+)?(?:' + TIME + r'\s*[-–|]?\s*[^\s:][^:\n]{0,60}:(?:\s|$)'
                  r'|[^\s:\[(][^:\n]{0,60}?[\s,–-]+' + TIME + r'\s*(?::\s|$)'
                  r'|(?:\d{1,2}:)?\d{1,2}:\d{2}[.,]\d{3}\s+-->\s)')
STAMP = re.compile(r'(?<![\d:])(?:(\d{1,2}):)?(\d{1,2}):(\d{2})(?![\d:])')


def looks_like_transcript(text):
    """Whether timestamped speaker turns are the text's dominant structure: at least 5 turns, holding most of its text
    (a turn's words may follow on the next lines). A summary that quotes a few timestamps is not one."""
    lines = [line for line in clean(text).split('\n')]
    total = sum(len(line.strip()) for line in lines)
    turns = covered = 0
    inside = False
    for line in lines:
        bare = line.strip()
        if not bare:
            inside = False
            continue
        if TURN.match(line):
            turns, inside = turns + 1, True
            covered += len(bare)
        elif inside:
            covered += len(bare)
    return turns >= 5 and total > 0 and covered >= 0.6 * total


def spoken_minutes(text):
    """How long the transcript runs, in minutes, from its last timestamp; None when it has none."""
    for line in reversed(clean(text)[-4000:].split('\n')):
        if TURN.match(line):
            found = STAMP.search(line)
            if found:
                h, m, s = (int(found[1] or 0), int(found[2]), int(found[3]))
                return round(h * 60 + m + s / 60) if found[1] else round(m + s / 60)
    return None


def _minutes(event):
    start, end, _ = _span(event)
    return round((end - start).total_seconds() / 60) if start and end and end > start else None


def _page(body, offset, limit):
    end = offset + max(1, int(limit))
    return {'text': body[offset:end], 'chars': len(body), 'next_offset': end if end < len(body) else None}


def read(db, event_id, offset=0, limit=READ_CHARS, field=None):
    """A meeting and its two records: notes and transcript, each the one added to it ({text, by, at, chars,
    next_offset}, and written_from when The Machine wrote the notes from the transcript, via 'wear' for the owner's watch recording; the transcript also with minutes, how long it runs) or None, and the meeting app's that match it
    under zoom, google_meet, teams, granola, fireflies and notion ({notes, transcript, url}, each item with its own url, or None). field ('notes' or 'transcript') reads only that one, from offset.
    Without Zoom's own notes, Zoom's verified notes mail of the meeting (meeting_mail.zoom_mail_notes): its summary as zoom's
    notes (mail: True), or with only a link, notes_link {app, url}."""
    event = meeting(db, event_id)
    if not event:
        raise ValueError('No meeting with that event_id')
    only = field_kind(field) if field else None
    offset = max(0, int(offset or 0))
    em = json.loads(event['metadata'] or '{}')
    out = {'event_id': event['id'], 'title': event['title'], 'start': event['occurred_at'], 'end': em.get('end_at') or event['occurred_at'],
           'notes': None, 'transcript': None, **{name: None for name in SOURCES}, 'machine': None}
    meeting_minutes = _minutes(dict(event))
    mine = ours(db, event) if only != TRANSCRIPT else None
    if mine:  # The Machine's own, next to the others (plan_ours)
        m = json.loads(mine['metadata'] or '{}')
        out['machine'] = {'notes': {'id': mine['id'], **_page(mine['body'] or '', offset, limit), 'by': 'machine', 'at': m.get('added_at') or mine['ingested_at'],
                                    'written_from': m.get('written_from') or 'transcript'}, 'transcript': None, 'url': None}
    for kind, key in ((NOTES, 'notes'), (TRANSCRIPT, 'transcript')):
        if only and kind != only:
            continue
        row = added(db, event, kind)
        if row:
            m, body = json.loads(row['metadata'] or '{}'), row['body'] or ''
            out[key] = {'id': row['id'], **_page(body, offset, limit), 'by': m.get('added_by') or 'owner', 'at': m.get('added_at') or row['ingested_at'],
                        **({'written_from': m['written_from']} if m.get('written_from') == 'transcript' else {}),
                        **({'via': m['via']} if m.get('via') in OWN_RECORDINGS else {}), **({'heard': True} if m.get('heard') else {}),
                        **({'minutes': spoken_minutes(body) or meeting_minutes} if kind == TRANSCRIPT else {})}
    start = stamp(event['occurred_at'])
    for name, kinds in SOURCES.items():
        if not start:
            break
        found_any, url = {}, None
        for key, kind in kinds.items():
            if only and FIELDS[key] != only:
                continue
            found = for_event(db, event['id'], start.date().isoformat(), (kind,))
            if not found:
                continue
            sm = found['metadata'] if isinstance(found['metadata'], dict) else json.loads(found['metadata'] or '{}')
            body = str(found.get('body') or '')
            if not body.strip():
                continue
            link = sm.get('source_url')
            link = link if isinstance(link, str) and link.startswith('https://') else None
            url = url or link
            found_any[key] = {'id': found['id'], 'title': found['title'], 'url': link, **_page(body, offset, limit),
                              **({'minutes': spoken_minutes(body) or _span_minutes(sm) or meeting_minutes, 'truncated': bool(sm.get('truncated'))}
                                 if key == 'transcript' else {})}
        if found_any:
            out[name] = {'notes': found_any.get('notes'), 'transcript': found_any.get('transcript'), 'url': url}
    if start and only != TRANSCRIPT and not (out['zoom'] or {}).get('notes'):
        from machine.meetings import meeting_mail  # it imports this module
        mail = meeting_mail.zoom_mail_notes(db, event)
        if mail and mail['text']:  # Zoom's own record isn't here (yet): the summary its notes mail carries
            zoom = out['zoom'] or {'transcript': None, 'url': None}
            out['zoom'] = {**zoom, 'notes': {'id': mail['id'], 'title': mail['title'], 'url': mail['url'], 'mail': True,
                                             **_page(mail['text'], offset, limit)}, 'url': zoom['url'] or mail['url']}
        elif mail:  # only linked (a meeting the owner joined): where the notes are
            out['notes_link'] = {'app': 'Zoom', 'url': mail['url']}
    return out


# ------------------------------------------------------------------ one row per recording in a list
FIELD_OF = {NOTES: 'notes', TRANSCRIPT: 'transcript', **{kind: field for app in SOURCES.values() for field, kind in app.items()}}
_FIELD_WORD = re.compile(r'(?<![a-z])(?:notes|summary|transcript)(?![a-z])')


def record_key(row):
    """((account, app, recording), field) of a meeting's notes or transcript, the same recording for both, or None for
    anything else. A recording is the meeting it was added to (notes:<id>), Google Meet's conference, else its source
    id with the field's word left out: a watch's wear:<session>:notes, Zoom's summary:<uuid>, Teams' teams-notes:<id>,
    Granola's notes:<id>, each with its transcript's."""
    field = FIELD_OF.get(row.get('kind'))
    if not field:
        return None
    m = row.get('metadata') if isinstance(row.get('metadata'), dict) else json.loads(row.get('metadata') or '{}')
    added_to = _meeting_id(row.get('source_id')) if row['kind'] in PREFIX else None
    recording = ('meeting', added_to) if added_to else ('conference', m['conference']) if m.get('conference') else \
        ('source', _FIELD_WORD.sub('*', str(row.get('source_id') or ''), count=1))
    return (row.get('account_id'), row['kind'].split('.')[0], recording), field


def fold(db, rows):
    """A list of messages (best first) with one row per meeting recording, in the place of the first of its rows: the
    calendar meeting it is of (match) when that is in the list too, else its notes, else its transcript. Such a row has
    record: {notes, transcript: their event ids (None when not in the list), meeting: the calendar meeting's id, else
    None, open: what the viewer opens without a meeting, "transcript,notes" (the newest last: the notes on top, the
    transcript below) or the one there is, label: what it holds, in the owner's language}."""
    keyed, found = [record_key(r) for r in rows], {}
    for r, k in zip(rows, keyed):
        if k:
            found.setdefault(k[0], {}).setdefault(k[1], r)
    listed = {r['id']: r for r in rows if r.get('kind') == 'calendar.event'}
    meeting_of = {}
    for key, both in found.items():
        meeting = match(db, both.get('notes') or both['transcript'])
        meeting_of[key] = meeting['id'] if meeting else None

    def unit(r, k):  # what a row is one of: a listed meeting (with its recordings), a recording, else only itself
        if k:
            return ('calendar', meeting_of[k[0]]) if meeting_of[k[0]] in listed else ('record', k[0])
        return ('calendar', r['id']) if r['id'] in listed else None
    out, shown = [], set()
    for r, k in zip(rows, keyed):
        u = unit(r, k)
        if u in shown:
            continue
        recordings = [key for key in found if u and (u == ('record', key) or u == ('calendar', meeting_of[key]))]
        if not recordings:  # anything else, and a meeting with no recording in the list
            out.append(r)
            continue
        shown.add(u)
        both = {}
        for key in recordings:
            for field, x in found[key].items():
                both.setdefault(field, x)
        row = listed[u[1]] if u[0] == 'calendar' else both.get('notes') or both['transcript']
        notes, said = (both[f]['id'] if f in both else None for f in ('notes', 'transcript'))
        out.append({**row, 'record': {'notes': notes, 'transcript': said, 'meeting': meeting_of[recordings[0]],
                                      'open': f'{said},{notes}' if notes and said else str(notes or said),
                                      'label': i18n.t('Notes and transcript') if notes and said else i18n.t('Notes') if notes else i18n.t('Transcript')}})
    return out


def _span_minutes(m):
    start, end = stamp(m.get('start_at')), stamp(m.get('end_at'))
    return round((end - start).total_seconds() / 60) if start and end and end > start else None


MOVES = ('CREATE TABLE IF NOT EXISTS meeting_moves(event_id INTEGER PRIMARY KEY,old_kind TEXT NOT NULL,old_source_id TEXT NOT NULL,'
         'new_kind TEXT NOT NULL,new_source_id TEXT NOT NULL,moved_at TEXT NOT NULL)')


def transcript_moves(db):
    """Once, for notes saved before Notes and Transcript were apart: each added notes row whose dominant structure is
    timestamped speaker turns (looks_like_transcript) becomes that meeting's transcript, when it has none yet. Only rows
    without a field (saved before) are looked at, so what the owner puts in Notes after this stays there. The row keeps
    its id, text and people; its kind and source_id change (Store.move_meeting_transcripts makes it, keeping what they
    were in meeting_moves). [(notes id, old source_id, new source_id, new metadata)]. Rows it can't read (sealed,
    without the key) are left for a start that can."""
    out = []
    for r in db.execute('SELECT id,account_id,source_id,body,metadata FROM events WHERE kind=? AND deleted=0', (NOTES,)).fetchall():
        body, meta, meeting_id = r['body'], r['metadata'], _meeting_id(r['source_id'])
        if not isinstance(body, str) or not isinstance(meta, str) or meeting_id is None:
            continue
        try:
            m = json.loads(meta or '{}')
        except ValueError:
            continue
        if not isinstance(m, dict) or 'field' in m or not looks_like_transcript(body):
            continue
        target = PREFIX[TRANSCRIPT] + str(meeting_id)
        if db.execute('SELECT 1 FROM events WHERE account_id=? AND source_id=?', (r['account_id'], target)).fetchone():
            continue
        out.append((r['id'], r['source_id'], target, json.dumps({**m, 'field': 'transcript', 'moved_from': 'notes'})))
    return out


def meetings_on(db, account_ids, day, tz, query='', ahead=None):
    """The meetings on one day (YYYY-MM-DD, in the owner's time zone tz), for finding the one notes belong to:
    [{event_id, title, start, end, has_notes, has_transcript}], optionally only those whose title has `query`. start and
    end are in the owner's own time (calendar.shown_times). One that began days ago and still runs is on it too. ahead: what
    was read live of a day past what is stored (calendar_ahead.Found)."""
    first = dt.datetime.combine(dt.date.fromisoformat(str(day)), dt.time(), tz)
    last = first + dt.timedelta(days=1)
    utc = lambda at: at.astimezone(dt.timezone.utc).isoformat()  # noqa: E731
    if not account_ids:
        return []
    rows = db.execute("SELECT id,account_id,source_id,title,occurred_at,metadata FROM events WHERE kind='calendar.event' AND deleted=0 "
                      'AND +account_id IN (SELECT value FROM json_each(?)) AND occurred_at>=? AND occurred_at<? '
                      "AND (occurred_at>=? OR CAST(json_extract(metadata,'$.end_at') AS TEXT)>?) ORDER BY occurred_at,id LIMIT 200",
                      (json.dumps(sorted(account_ids)), utc(first - LONGEST), utc(last), utc(first), utc(first))).fetchall()
    words = str(query or '').casefold().split()
    rows = [{**dict(r), 'metadata': json.loads(r['metadata'] or '{}')} for r in rows]
    rows = ahead.join(rows) if ahead else rows
    out = []
    for r in rows:
        start, m = stamp(r['occurred_at']), r['metadata']
        end = stamp(m.get('end_at')) or start
        if not start or not (start < last and (end > first or start >= first)) or m.get('status') == 'cancelled':
            continue
        if words and not all(w in str(r['title'] or '').casefold() for w in words):
            continue
        out.append({'event_id': r['id'], 'title': r['title'], **shown_times(r['occurred_at'], m)})
    have = added_for(db, [o['event_id'] for o in out])
    for o in out:
        o['has_notes'] = 'notes' in have.get(o['event_id'], {})
        o['has_transcript'] = 'transcript' in have.get(o['event_id'], {})
    return out
