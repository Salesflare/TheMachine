"""The next step on a board: project evidence, its independent clock and the review's catch-up list."""
import collections
import datetime as dt
import json
import sys

from machine import change_log
from machine.graph import core as graph
from machine import i18n
from machine import locale_prefs
from machine.meetings import meeting_notes
from machine import timeutil
from machine import kinds
from machine.store import browsing_refs

MEETINGS = tuple(k for k in kinds.of(family=kinds.MEETING) if k.endswith('.event'))  # the calendars' own, not notes or transcripts
NOTES = tuple(meeting_notes.KINDS)
BATCH, TRIES = 6, 3

# Use indexes from the selected projects outward. The explicit labels are live even before a Graph rebuild. UNION: most
# messages are linked both ways, and each is a row of a very large table to read.
LINKED = """WITH picked AS (SELECT p.id,p.stage_event_id FROM json_each(?) j JOIN projects p ON p.id=j.value),
linked AS (
 SELECT p.id pid,e.event_id FROM picked p CROSS JOIN event_projects e ON e.project_id=p.id
 UNION SELECT p.id,g.event_id FROM picked p CROSS JOIN graph_events g ON g.node_id='project:'||p.id AND g.probable=0
 UNION SELECT id,stage_event_id FROM picked WHERE stage_event_id IS NOT NULL
)"""


_MEETINGS = {}  # {(a calendar event's id, a mark of it as stored): _meeting}: each is opened once, until it changes
MEETINGS_KEPT = 10_000


def _meeting(e, m):
    """What a board needs of a calendar event: (its identity, start, end, when it was booked, the domains of who else is
    on it), the last four None for one that is canceled or takes the whole day."""
    start = graph.parse_time(e['occurred_at'])
    key = (m.get('ical_uid') or e['source_id'], start)
    if m.get('status') in ('cancelled', 'canceled') or m.get('isCancelled') or m.get('all_day'):
        return key, None, None, None, ()
    attendees = m.get('attendees') or []
    self_emails = {a.get('email', '').lower() for a in attendees if a.get('self')}
    people = {a['email'].lower() for a in [*attendees, m.get('organizer') or {}]
              if a.get('email') and not (a.get('self') or a.get('resource') or a.get('responseStatus') == 'declined')}
    try:
        end = graph.parse_time(m.get('end_at'))
    except ValueError:
        end = start + dt.timedelta(hours=1)
    try:
        booked = graph.parse_time(m.get('created'))
    except ValueError:
        booked = graph.parse_time(e['ingested_at'])
    return key, start, end, booked, tuple({sys.intern(address.partition('@')[2]) for address in people - self_emails} - {''})


def _meetings(db, ids):
    """{event id: (its version, *_meeting)} of these calendar events."""
    cursor = db.cursor()
    cursor.row_factory = None  # as stored: nothing sealed is opened
    marks = {r[0]: (r[1], (r[0], hash(r[2:]))) for r in cursor.execute(
        'SELECT id,version,source_id,occurred_at,ingested_at,metadata FROM events WHERE id IN (SELECT value FROM json_each(?))', (json.dumps(ids),))}
    found = {i: made for i, (_, mark) in marks.items() if (made := _MEETINGS.get(mark))}
    if len(_MEETINGS) > MEETINGS_KEPT:
        _MEETINGS.clear()
    for e in db.execute('SELECT id,source_id,occurred_at,ingested_at,metadata FROM events WHERE id IN (SELECT value FROM json_each(?))',
                        (json.dumps([i for i in marks if i not in found]),)):
        found[e['id']] = _MEETINGS[marks[e['id']][1]] = _meeting(e, json.loads(e['metadata']))
    return {i: (marks[i][0], *made) for i, made in found.items()}


def activity(db, projects, now, identity=False):
    """Latest contact/message, review evidence and a project-linked calendar occurrence, in one pass."""
    if not projects:
        return {}
    out, held_by, notes_of = collections.defaultdict(dict), collections.defaultdict(list), collections.defaultdict(list)
    current, colleagues, domains = graph.parse_time(now), None, {}
    args = (json.dumps(projects), json.dumps(graph.MESSAGE_KINDS), now, json.dumps(MEETINGS), json.dumps(NOTES))
    for e in db.execute(LINKED + """,
        summary AS MATERIALIZED (
          SELECT l.pid,
                 max(CASE WHEN e.occurred_at<=?3 THEN e.occurred_at||'|'||printf('%020d',e.id) END) last,
                 max(CASE WHEN e.occurred_at<=?3 AND e.kind IN (SELECT value FROM json_each(?2))
                          THEN e.occurred_at||'|'||printf('%020d',e.id) END) message,
                 json_group_array(e.id) FILTER (WHERE e.kind IN (SELECT value FROM json_each(?4))) meetings,
                 json_group_array(e.id) FILTER (WHERE e.kind IN (SELECT value FROM json_each(?5))) notes
          FROM linked l CROSS JOIN events e ON e.id=l.event_id WHERE e.deleted=0 GROUP BY l.pid
        )
        SELECT s.pid,s.meetings,s.notes,e.id,e.occurred_at,e.version,
               (json_extract(e.metadata,'$.from_me') IS 1 OR EXISTS(
                SELECT 1 FROM json_each(e.metadata,'$.labels') WHERE value='SENT')) mine,
               CAST(substr(s.last,instr(s.last,'|')+1) AS INTEGER) last_id,substr(s.last,1,instr(s.last,'|')-1) last_at
        FROM summary s LEFT JOIN events e ON e.id=CAST(substr(s.message,instr(s.message,'|')+1) AS INTEGER)
        """, args).fetchall():
        for i in json.loads(e['meetings']):
            held_by[i].append(e['pid'])
        for i in json.loads(e['notes']):
            notes_of[i].append(e['pid'])
        if e['last_id']:
            p = out[e['pid']]
            p['last'] = (e['last_id'], e['last_at'])
            if e['id']:
                p['message'] = (e['occurred_at'], e['id'], e['mine'])
                p['review'] = (e['occurred_at'], e['id'], e['version'])
    for e in db.execute('SELECT id,kind,occurred_at,ingested_at,version,metadata,source_id,title,body FROM events WHERE id IN (SELECT value FROM json_each(?))',
                        (json.dumps(list(notes_of)),)):
        key = meeting_key(db, e, json.loads(e['metadata'])) if identity else None
        for pid in notes_of[e['id']]:
            p = out[pid]
            if identity:
                p.setdefault('meetings', set()).add(key)
            if e['occurred_at'] <= now:
                note = (max(e['occurred_at'], e['ingested_at']), e['id'], e['version'])
                p['note'] = max(p.get('note', note), note)
    for i, (version, key, start, end, booked, with_) in _meetings(db, list(held_by)).items():
        for pid in held_by[i] if identity else ():
            out[pid].setdefault('meetings', set()).add(key)
        if not with_:
            continue
        if colleagues is None:
            colleagues = graph.colleagues(db)
        for domain in with_:
            if domain not in domains:
                domains[domain] = graph.own_domain(db, domain, colleagues)
        if all(domains[domain] for domain in with_):
            continue
        for pid in held_by[i]:
            if end > current:
                out[pid].setdefault('calls', []).append((start, i, booked))
            else:
                held = (end.isoformat(), i, version)
                out[pid]['held'] = max(out[pid].get('held', held), held)
    return out


def meeting_key(db, event, metadata):
    if event['kind'] in NOTES:
        meeting = meeting_notes.match(db, {**dict(event), 'metadata': metadata})
        if not meeting:
            return ('signal', event['id'])
        event, metadata = meeting, json.loads(meeting['metadata'])
    return (metadata.get('ical_uid') or event['source_id'], graph.parse_time(event['occurred_at']))


def watermark(db, p):
    if p['next_step_at']:
        return p['next_step_at']
    if 'legacy_step_at' in p.keys():
        return p['legacy_step_at'] or ''
    if p['next_step_event_id']:
        e = db.execute('SELECT occurred_at FROM events WHERE id=?', (p['next_step_event_id'],)).fetchone()
        if e:
            return e[0]
    return ''


def waiting(signals):
    message = signals.get('message')
    return message[0] if message and message[2] else None


def displayed(db, p, signals=None, now=None, dates=None):
    """(text, evidence ID). Readers with limited access must check that ID before revealing text."""
    if not p['board_id'] or p['closed_at'] or p['outcome']:
        return p['next_step'], p['next_step_event_id']
    signals = activity(db, [p['id']], now or timeutil.stamp()).get(p['id'], {}) if signals is None else signals
    calls = signals.get('calls')
    held = max((signals[k] for k in ('held', 'note') if k in signals), default=None)
    if calls or held:
        mark = watermark(db, p)
        call = min((c for c in calls or () if not mark or c[2] >= graph.parse_time(mark)), default=None)
        if call:
            day = call[0].astimezone(timeutil.local_tz()).date()
            dates = {} if dates is None else dates
            if day not in dates:
                dates[day] = i18n.t('Call on {}', locale_prefs.day_text(day))
            return dates[day], call[1]
        if held and (not mark or graph.parse_time(held[0]) > graph.parse_time(mark)):
            return None, None
    return p['next_step'], p['next_step_event_id']


def write(db, p, text, event_id, at, now, source, why=None):
    text = graph.one_line(text, 120)
    if text is None:
        raise ValueError('next: the owner\'s next step in a few words (up to 120 characters)')
    old = watermark(db, p)
    if old and (graph.parse_time(at), event_id) < (graph.parse_time(old), p['next_step_event_id'] or 0):
        return False
    update(db, p['id'], dict(next_step=text or None, next_step_event_id=event_id, next_step_at=at, next_review_why=why), now, source)
    return True


def update(db, project, fields, now=None, source=None):
    """Update the named fields only. A JSON null clears a value; a missing key leaves it alone."""
    if not fields:
        return
    if 'next_step' in fields:
        change_log.change(db, 'projects', (project,), fields, now, source, event_id=fields.get('next_step_event_id'))
    db.execute("""UPDATE projects SET
      board_id=CASE WHEN json_type(:v,'$.board_id') IS NOT NULL THEN json_extract(:v,'$.board_id') ELSE board_id END,
      sort_run=CASE WHEN json_type(:v,'$.sort_run') IS NOT NULL THEN json_extract(:v,'$.sort_run') ELSE sort_run END,
      sort_tries=CASE WHEN json_type(:v,'$.sort_tries') IS NOT NULL THEN json_extract(:v,'$.sort_tries') ELSE sort_tries END,
      stage=CASE WHEN json_type(:v,'$.stage') IS NOT NULL THEN json_extract(:v,'$.stage') ELSE stage END,
      stage_by=CASE WHEN json_type(:v,'$.stage_by') IS NOT NULL THEN json_extract(:v,'$.stage_by') ELSE stage_by END,
      stage_at=CASE WHEN json_type(:v,'$.stage_at') IS NOT NULL THEN json_extract(:v,'$.stage_at') ELSE stage_at END,
      stage_reason=CASE WHEN json_type(:v,'$.stage_reason') IS NOT NULL THEN json_extract(:v,'$.stage_reason') ELSE stage_reason END,
      stage_event_id=CASE WHEN json_type(:v,'$.stage_event_id') IS NOT NULL THEN json_extract(:v,'$.stage_event_id') ELSE stage_event_id END,
      next_step=CASE WHEN json_type(:v,'$.next_step') IS NOT NULL THEN json_extract(:v,'$.next_step') ELSE next_step END,
      next_step_event_id=CASE WHEN json_type(:v,'$.next_step_event_id') IS NOT NULL THEN json_extract(:v,'$.next_step_event_id') ELSE next_step_event_id END,
      next_step_at=CASE WHEN json_type(:v,'$.next_step_at') IS NOT NULL THEN json_extract(:v,'$.next_step_at') ELSE next_step_at END,
      next_review_why=CASE WHEN json_type(:v,'$.next_review_why') IS NOT NULL THEN json_extract(:v,'$.next_review_why') ELSE next_review_why END,
      org=CASE WHEN json_type(:v,'$.org') IS NOT NULL THEN json_extract(:v,'$.org') ELSE org END,
      org_by=CASE WHEN json_type(:v,'$.org_by') IS NOT NULL THEN json_extract(:v,'$.org_by') ELSE org_by END,
      visibility=CASE WHEN json_type(:v,'$.visibility') IS NOT NULL THEN json_extract(:v,'$.visibility') ELSE visibility END,
      closed_at=CASE WHEN json_type(:v,'$.closed_at') IS NOT NULL THEN json_extract(:v,'$.closed_at') ELSE closed_at END,
      merged_into=CASE WHEN json_type(:v,'$.merged_into') IS NOT NULL THEN json_extract(:v,'$.merged_into') ELSE merged_into END
      WHERE id=:project""", {'v': json.dumps(fields), 'project': project})


def pending(db, now, limit=BATCH):
    rows = db.execute('SELECT p.*,e.occurred_at legacy_step_at FROM projects p LEFT JOIN events e ON e.id=p.next_step_event_id '
                      'WHERE p.board_id IS NOT NULL AND p.closed_at IS NULL AND p.outcome IS NULL').fetchall()
    found = []
    signals = activity(db, [p['id'] for p in rows], now)
    for p in rows:
        s = signals.get(p['id'], {})
        if not s:
            continue
        evidence = max((s[k] for k in ('held', 'note', 'review') if k in s), default=None)
        mark = watermark(db, p) if evidence else ''
        if not evidence or (mark and graph.parse_time(evidence[0]) <= graph.parse_time(mark)):
            continue
        at, event, version = evidence
        key = f'{event}:{version}:{at}'
        if key == p['next_review_key'] and p['next_review_tries'] >= TRIES:
            continue
        found.append((p, key, 'held' in s and (not mark or graph.parse_time(s['held'][0]) > graph.parse_time(mark))))
    return sorted(found, key=lambda item: (not item[2], item[0]['id']))[:limit]


def claim(db, run, now):
    if existing := claimed(db, run, now):
        return existing
    for rank, (p, key, _) in enumerate(pending(db, now)):
        tries = p['next_review_tries'] + 1 if p['next_review_key'] == key else 1
        if p['next_review_run'] != run or p['next_review_key'] != key:
            db.execute('UPDATE projects SET next_review_run=?,next_review_key=?,next_review_tries=?,next_review_rank=? WHERE id=?',
                       (run, key, tries, rank, p['id']))
    return claimed(db, run, now)


def claimed(db, run, now):
    return [{'project': f"project:{p['id']}", 'name': p['name'], 'next': p['next_step'],
             'event_ids': list(dict.fromkeys([int(p['next_review_key'].split(':', 1)[0])] +
                                            [e['id'] for e in graph.project_events(db, p['id'], 5, now)]))}
            for p in db.execute('SELECT * FROM projects WHERE next_review_run=? ORDER BY next_review_rank LIMIT ?', (run, BATCH))]


def answer(db, run, answers, now):
    if not run:
        return
    asked = db.execute('SELECT * FROM projects WHERE next_review_run=? AND closed_at IS NULL AND outcome IS NULL', (run,)).fetchall()
    if not asked:
        return
    if answers is not None and (not isinstance(answers, list) or not all(isinstance(a, dict) for a in answers)):
        raise ValueError('next_steps is [{"project": "project:<id>", "next": "...", "why": "..."}]')
    got = {a.get('project'): a for a in answers or []}
    for p in asked:
        ref = f"project:{p['id']}"
        event, version, at = p['next_review_key'].split(':', 2)
        event, version = int(event), int(version)
        e = db.execute('SELECT account_id FROM events WHERE id=? AND version=? AND deleted=0', (event, version)).fetchone()
        if not e or (p['next_step_at'] and graph.parse_time(p['next_step_at']) >= graph.parse_time(at)):
            pass
        else:
            a = got.get(ref, {})
            why = graph.one_line(a.get('why'), 160)
            if not why or ('next' not in a and a.get('stands') is not True):
                from machine.store.review import NotFinished
                raise NotFinished(f'Next steps to check: answer for {ref} in finish_analysis next_steps')
            browsing_refs.refuse(db, [event])
            if a.get('stands') is True:
                # An affirmation doesn't make a private step shareable on the strength of a different source.
                db.execute('UPDATE projects SET next_step_at=?,next_review_why=? WHERE id=?', (at, why, p['id']))
            else:
                write(db, p, a['next'], event, at, now, 'review', why)
        db.execute('UPDATE projects SET next_review_run=NULL WHERE id=?', (p['id'],))
