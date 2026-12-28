"""Days from a school, daycare, club or camp (flag school_days, docs/help/calendar.md "School days"): what of its mail is kept, and
which days stand now. Always Personal. No model here (machine/app/school_days.py asks it).

school_mail has one row per mail the first pass named (`wait`, then `read`), and per mail from a person it was asked about and
didn't name (`no`). `rows` is what the reading gave, sealed
(message_seal.DERIVED): its days, each with an id of its own, and the ids of the noted days it calls off.

standing() goes through the mails in the order they were read: a day that repeats or changes a noted one takes its place and its id,
one called off goes. The same day from two mails is one, also when the model didn't say so. A day whose mail was deleted goes with it."""
import datetime as dt
import json
import re

from machine.meetings.chat_plans import WEEKDAYS, day_in, says, short

SCHEMA = '''
CREATE TABLE IF NOT EXISTS school_mail(event_id INTEGER PRIMARY KEY,account_id TEXT NOT NULL,occurred_at TEXT NOT NULL,state TEXT NOT NULL,
  rows TEXT,tries INTEGER NOT NULL DEFAULT 0,at TEXT NOT NULL);
CREATE INDEX IF NOT EXISTS school_mail_state ON school_mail(state,at);
'''
WAIT, NO, READ = 'wait', 'no', 'read'
KINDS, PLACES = ('closed', 'activity'), ('school', 'daycare', 'club', 'camp')
TRIES = 3
DAYS_MAX, NEEDS_MAX = 20, 4  # of one mail, of one day
AHEAD_DAYS = 400
SHOW_DAYS = 7  # the line above the to-dos: this long before a day
STAYS = 7  # and this long into a holiday of weeks


def ensure(db):
    db.executescript(SCHEMA)


def mark(db, rows, state, at):
    """rows: [(event_id, account_id, occurred_at)]; one looked at before stays as it is."""
    db.executemany('INSERT OR IGNORE INTO school_mail(event_id,account_id,occurred_at,state,at) VALUES(?,?,?,?,?)', [(*row, state, at) for row in rows])


def of_state(db, state, limit):
    return db.execute('SELECT m.event_id,m.account_id,m.occurred_at,e.title,e.body,e.metadata,e.kind,e.id FROM school_mail m JOIN events e ON e.id=m.event_id '
                      'WHERE m.state=? AND e.deleted=0 ORDER BY m.occurred_at DESC LIMIT ?', (state, limit)).fetchall()


def read_since(db, since):
    return db.execute(f"SELECT count(*) FROM school_mail WHERE state='{READ}' AND at>=?", (since,)).fetchone()[0]


def parse(reply, mails, family=(), noted=()):
    """({mail id: its days}, the noted ids called off), or None when the reply is no answer. Plain code lets through a day that is well
    formed, whose weekday fits, and that was still ahead when its mail was sent."""
    from machine import model_reply
    try:
        said = model_reply.read(reply)
    except model_reply.Unreadable:
        return None
    if not isinstance(said, dict) or not isinstance(said.get('days'), list):
        return None
    by_id, known, out = {str(m['id']): m for m in mails}, {str(x['id']) for x in noted}, {m['id']: [] for m in mails}
    for x in said['days']:
        mail = by_id.get(str(x.get('mail')).strip()) or (mails[0] if len(mails) == 1 else None) if isinstance(x, dict) else None
        day = mail and checked(x, mail, family)
        if day and len(out[mail['id']]) < DAYS_MAX:
            was = str(x.get('noted') or '').strip()
            out[mail['id']].append({**day, 'noted': was if was in known else None})
    gone = said.get('gone') if isinstance(said.get('gone'), list) else []
    return out, [str(i) for i in gone if str(i) in known]


def checked(x, mail, family):
    start, sent = day_in(x.get('start')), mail['sent'].date()
    end, clock, what = day_in(x.get('end')) or start, str(x.get('time') or ''), short(x.get('what'), 60)
    if (not start or end < start or end < sent or start > sent + dt.timedelta(days=AHEAD_DAYS) or x.get('kind') not in KINDS or not what
            or str(x.get('weekday') or '').casefold()[:3] != WEEKDAYS[start.weekday()]):
        return None
    who = short(x.get('who'), 40) or None
    if who and not says(who, ' '.join([mail['title'], mail['text'], *family])):
        who = None  # a class or a child nobody named
    needs = [{'what': short(n['what'], 70), 'by': by.isoformat() if (by := day_in(n.get('by'))) and by <= end else None}
             for n in (x.get('needs') if isinstance(x.get('needs'), list) else []) if isinstance(n, dict) and str(n.get('what') or '').strip()][:NEEDS_MAX]
    return {'kind': x['kind'], 'place': x.get('place') if x.get('place') in PLACES else 'school', 'what': what, 'who': who, 'start': start.isoformat(), 'end': end.isoformat(),
            'time': clock if re.fullmatch(r'([01]\d|2[0-3]):[0-5]\d', clock) else None, 'needs': needs}


def keep(db, mails, found, at):
    """What a reading gave, on its mails; None (no answer): each is read again later, up to TRIES times."""
    if found is None:
        db.executemany(f"UPDATE school_mail SET tries=tries+1,state=CASE WHEN tries+1>={TRIES} THEN '{NO}' ELSE state END,at=? WHERE event_id=?", [(at, m['id']) for m in mails])
        return
    days, gone = found
    for m in mails:
        rows = {'days': [{**d, 'id': f"{m['id']}-{n}"} for n, d in enumerate(days[m['id']])], 'gone': gone if m is mails[-1] else []}
        db.execute(f"UPDATE school_mail SET state='{READ}',rows=?,at=? WHERE event_id=?", (json.dumps(rows), at, m['id']))


def _same(a, b):
    """Whether two entries are one day: the same moment for the same people, and one matter where it isn't a closing."""
    if (a['kind'], a['start'], a['end']) != (b['kind'], b['start'], b['end']) or a['time'] and b['time'] and a['time'] != b['time']:
        return False
    if a['who'] and b['who'] and a['who'].casefold() != b['who'].casefold():
        return False
    return a['kind'] == 'closed' and a['place'] == b['place'] or bool(_words(a['what']) & _words(b['what']))


def _words(text):
    return {w for w in re.findall(r'\w+', text.casefold()) if len(w) > 3 or not w.isascii()}


def standing(db, today):
    """The days that hold and aren't over, the first one first: each with its id, and event_id and account_id of the mail that says it now."""
    out = {}
    for r in db.execute(f"SELECT m.event_id,m.account_id,m.rows FROM school_mail m JOIN events e ON e.id=m.event_id WHERE m.state='{READ}' AND m.rows IS NOT NULL "
                        'AND e.deleted=0 ORDER BY m.at,m.occurred_at,m.event_id'):
        rows = json.loads(r['rows'])
        for i in rows['gone']:
            out.pop(i, None)
        for day in rows['days']:
            was = day['noted'] if day['noted'] in out else next((i for i, o in out.items() if _same(o, day)), None)
            old = out.get(was) or {}
            needs = day['needs'] or old.get('needs') or []  # a reminder often leaves out what to bring
            out[was or day['id']] = {**day, 'id': was or day['id'], 'who': day['who'] or old.get('who'), 'needs': needs,
                                     'time': day['time'] or (old.get('time') if old.get('start') == day['start'] else None),
                                     'event_id': r['event_id'], 'account_id': r['account_id']}
    return sorted((x for x in out.values() if x['end'] >= today), key=lambda x: (x['start'], x['time'] or '', x['id']))


def ahead(days, today, hidden=()):
    """Those the line above the to-dos is about."""
    first, last = today - dt.timedelta(days=STAYS), today + dt.timedelta(days=SHOW_DAYS)
    return [x for x in days if first.isoformat() <= x['start'] <= last.isoformat() and node(x) not in hidden]


def node(day):
    """A day as × closes it: one that moved shows again."""
    return f"school:{day['id']}:{day['start']}"
