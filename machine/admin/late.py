"""The one to-do Admin makes by itself: a parcel that is late. Plain code, only when the shop's own day passed by DAYS or more
and the shop wrote nothing since; at most one open at a time, and once per parcel. It closes by itself when the parcel
arrives or the shop writes."""
import datetime as dt
import json

import i18n
from machine import locale_prefs, todo_states
from machine.admin import lines, papers

KEY = 'admin-late:'
DAYS = 3        # this long after the day the shop gave
OLD_DAYS = 14   # one that is later still was there before the reading began, or doesn't come any more
WAITS = ('pickup', *lines.OVER)
READ = 100


def _past(day, days):
    return (dt.date.fromisoformat(day) + dt.timedelta(days=days)).isoformat()


def _silent(db, row, parcel):
    """Whether the shop wrote nothing after the day it gave: no paper of this purchase and none from the same shop."""
    day = _past(parcel['expected'], 1)
    if any(p['at'] >= day for p in row['papers']) or (parcel.get('at') or '') >= day:
        return False
    events = json.dumps([p['event'] for p in row['papers']])
    return not db.execute("SELECT EXISTS(SELECT 1 FROM admin_papers a JOIN admin_refs f ON f.paper_id=a.id JOIN admin_refs r ON r.ref_key=f.ref_key JOIN admin_papers p ON p.id=r.paper_id "
                       "WHERE a.event_id IN (SELECT value FROM json_each(?)) AND f.ref_key GLOB 's:*' AND p.occurred_at>=?)", (events, day)).fetchone()[0]


def _unread(db, parcel):
    """Whether mail from after that day still waits to be read: it may be the shop's."""
    return db.execute('SELECT EXISTS(SELECT 1 FROM admin_queue WHERE done_at IS NULL AND tries<? AND occurred_at>=?)', (papers.TRIES, _past(parcel['expected'], 1))).fetchone()[0]


def due(db, today):
    """The parcel to ask the shop about: {row, parcel, event}, or None. The one that is late longest goes first."""
    if db.execute(f"SELECT 1 FROM suggestions WHERE dedupe_key>=? AND dedupe_key<? AND status NOT IN {todo_states.sql(todo_states.CLOSED)} LIMIT 1", (KEY, KEY[:-1] + ';')).fetchone():
        return None
    found = []
    for r in db.execute("SELECT b.said FROM admin_lines l JOIN admin_buys b ON b.id=l.row_id WHERE l.section='way' AND l.until>=? ORDER BY l.until LIMIT ?", (today, READ)):
        row = json.loads(r['said'])
        for parcel in lines.coming(row) if row.get('supplier') else ():
            if parcel.get('state') not in WAITS and parcel.get('expected') and _past(today, -OLD_DAYS) <= parcel['expected'] <= _past(today, -DAYS):
                found.append((parcel['expected'], parcel.get('event') or row['papers'][0]['event'], row, parcel))
    for _, event, row, parcel in sorted(found, key=lambda x: x[:2]):
        if not any(db.execute('SELECT 1 FROM suggestions WHERE dedupe_key=?', (f"{KEY}{p['event']}",)).fetchone() for p in row['papers']) and _silent(db, row, parcel) and not _unread(db, parcel):
            return {'row': row, 'parcel': parcel, 'event': event}
    return None


def text(found):
    """(title, body) in the owner's language."""
    row = found['row']
    what = next((i['name'] for i in row.get('items', ())), '')
    title = i18n.t('Ask {} where {} is', row['supplier'][:40], what) if what else i18n.t('Ask {} where the parcel is', row['supplier'][:40])
    if len(title) > 90:
        title = i18n.t('Ask {} where the parcel is', row['supplier'][:40])
    day = locale_prefs.day_text(dt.date.fromisoformat(found['parcel']['expected']), weekday=True, year=False)
    return title, i18n.t('{} said it would arrive by {}. Nothing since.', row['supplier'], day)


def over(db, today):
    """[(open to-do, why it isn't needed any more)]."""
    out = []
    for s in db.execute(f"SELECT * FROM suggestions WHERE dedupe_key>=? AND dedupe_key<? AND status NOT IN {todo_states.sql(todo_states.CLOSED)} LIMIT 10", (KEY, KEY[:-1] + ';')).fetchall():
        held = db.execute('SELECT b.said FROM admin_uses u JOIN admin_buys b ON b.id=u.row_id WHERE u.event_id=? LIMIT 1', (int(s['dedupe_key'][len(KEY):]),)).fetchone()
        row = json.loads(held['said']) if held else None
        if not row:
            continue
        left = lines.coming(row)
        if not left:
            out.append((s, i18n.t('the parcel arrived') if any(i.get('state') == 'delivered' for i in row.get('parcels', ())) else i18n.t('the order is over')))
        elif {'way', 'maybe'} & set(row.get('hide', ())) or not any(i.get('expected') and i['expected'] < today and _silent(db, row, i) for i in left):
            out.append((s, i18n.t('the shop wrote about it')))
    return out
