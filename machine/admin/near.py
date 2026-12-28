"""What comes near among Admin's rows, as quiet lines over the to-dos (dashboard/todos-near.js): never a to-do, a notification or a count.

- a last day to return it, RETURN days before; a voucher, 14; an inspection, 30; the last day to cancel, 14, unless they chose Keep or
  Cancel; the end of a warranty, 30, only while a to-do about that thing is open.
- MOST a day. The two are chosen once a day, the nearest first, and stay for that day. One that was on the screen (seen) or closed
  never comes back; one nobody saw does, while there is still time.

No table: admin_state's `near-lines` (today's) and `near-said` (what was shown, until its day is over). Ids, days and kinds, no words."""
import datetime as dt
import json

from machine import todo_states
from machine.admin import papers, subs

RETURN, VOUCHER, INSPECTION, NOTICE, WARRANTY = 3, 14, 30, 14, 30
MOST = 2
READ = 60
KINDS = {'return': 'back', 'warranty': 'kept', 'voucher': 'docs', 'inspection': 'docs', 'notice': 'subs'}  # the page's section it opens in


def _after(today, days):
    return (dt.date.fromisoformat(today) + dt.timedelta(days=days)).isoformat()


def _open_about(db, row):
    """Whether a to-do is open on one of this purchase's own messages, or on one that names the thing or its order."""
    names = [x for x in (row.get('number'), *(i['name'] for i in row.get('items', ())[:3])) if x and len(x) > 3]
    events = {p['event'] for p in row['papers']}
    for s in db.execute(f'SELECT title,event_ids FROM suggestions WHERE status NOT IN {todo_states.sql(todo_states.CLOSED)} ORDER BY created_at DESC LIMIT 400').fetchall():
        about = json.loads(s["event_ids"] or '[]')
        if events & {e for e in about if isinstance(e, int)} or any(n.casefold() in str(s['title']).casefold() for n in names):
            return True
    return False


def _day(kind, row):
    """The day a row has for this kind now, or None when it is over, taken off or decided."""
    if row.get('canceled') or KINDS[kind] in row.get('hide', ()):
        return None
    if kind in ('return', 'warranty'):
        return (row.get(kind) or {}).get('day')
    if kind == 'notice':
        return None if row.get('choice') else row.get('notice_by')
    return row.get('ends') if row.get('document') == kind else None


def due(db, today):
    """[(day, kind, row's id)], the nearest first."""
    out = []
    for kind, section, days in (('return', 'back', RETURN), ('warranty', 'kept', WARRANTY)):
        for r in db.execute('SELECT b.id,b.said FROM admin_lines l JOIN admin_buys b ON b.id=l.row_id WHERE l.section=? AND l.until BETWEEN ? AND ? ORDER BY l.until LIMIT ?',
                            (section, today, _after(today, days), READ)):
            row = json.loads(r['said'])
            if (day := _day(kind, row)) and today <= day and (kind == 'return' or _open_about(db, row)):
                out.append((day, kind, r['id']))
    for r in db.execute("SELECT id,said FROM admin_contracts WHERE kind='document' AND ends_on BETWEEN ? AND ? ORDER BY ends_on LIMIT ?", (today, _after(today, INSPECTION), READ)):
        for kind, days in (('voucher', VOUCHER), ('inspection', INSPECTION)):
            if (day := _day(kind, json.loads(r['said']))) and day <= _after(today, days):
                out.append((day, kind, r['id']))
    if db.execute('SELECT EXISTS(SELECT 1 FROM admin_contracts WHERE kind<>?)', ('document',)).fetchone()[0]:
        subs.subscriptions.ensure(db)
        out += [(day, 'notice', r['id']) for r in subs.running(db, today) if (day := _day('notice', r['row'])) and today <= day <= _after(today, NOTICE) and not subs.chosen(db, r)]
    return sorted(out)


def _held(db, name, empty):
    return json.loads(papers.state(db, name) or 'null') or empty


def pick(db, today):
    """The day's lines, filled up to MOST. In a write transaction."""
    now, said = _held(db, 'near-lines', {}), _held(db, 'near-said', {})
    if now.get('day') != today:
        said = {k: d for k, d in said.items() if d >= today}
        said.update({_name(x): x[0] for x in now.get('lines', ()) if now.get('seen')})
        now = {'day': today, 'lines': []}
        papers.state(db, 'near-said', json.dumps(said))
    taken = {_name(x) for x in now['lines']}
    for x in due(db, today) if len(now['lines']) < MOST else ():
        if _name(x) not in said and _name(x) not in taken and len(now['lines']) < MOST:
            now['lines'].append(x)
    papers.state(db, 'near-lines', json.dumps(now))


def _name(x):
    return f'{x[1]} {x[2]}'  # not its day: a corrected or later day is no second line about the same thing


def view(db, today):
    """[{id, kind, section, day, name, supplier, price, currency}]: today's lines that still hold."""
    now, out = _held(db, 'near-lines', {}), []
    said = _held(db, 'near-said', {})
    for x in now.get('lines', ()) if now.get('day') == today else ():
        _, kind, row_id = x
        held = _name(x) not in said and db.execute('SELECT said FROM admin_buys WHERE id=? UNION ALL SELECT said FROM admin_contracts WHERE id=?', (row_id, row_id)).fetchone()
        row = json.loads(held[0]) if held else {}
        if row and (day := _day(kind, row)) and day >= today:
            items = row.get('items') or [{}]
            out.append({'id': row_id, 'kind': kind, 'section': KINDS[kind], 'day': day, 'name': items[0].get('name') or row.get('plan') or row.get('supplier') or '',
                        **{k: row[k] for k in ('supplier', 'currency') if row.get(k)}, **({'price': row['price']} if kind == 'voucher' and row.get('price') else {}), 'side': row.get('side')})
    return out


def seen(db, today):
    """They were on the screen today: not again after it. In a write transaction."""
    now = _held(db, 'near-lines', {})
    if now.get('day') == today and not now.get('seen'):
        papers.state(db, 'near-lines', json.dumps({**now, 'seen': True}))


def hide(db, kind, row_id):
    """Closed: gone at once, for good. In a write transaction."""
    now, said = _held(db, 'near-lines', {}), _held(db, 'near-said', {})
    for x in now.get('lines', ()):
        if x[1:] == [kind, row_id]:
            papers.state(db, 'near-said', json.dumps({**said, _name(x): x[0]}))
