"""One change, one to-do (flag `consequences`, off): whether what somebody tells now is a change there is a to-do of already, told again, by somebody
else, on another channel or in other words. Plain code, no table: what it goes by is in `seen` (machine/app/consequences.py), as days, numbers of messages and
a hash of the new value, never words.

noted: what is kept of a change that got a to-do. of: the one a new change is, and how:
- `told`: the same news. Only what it adds goes into that to-do (new_rows), and nothing once the owner dealt with it.
- `moved`: the same thing changed once more, or a question got its answer. That to-do gets new words and lines.

Two changes are the same when they give the same new day or value, don't contradict each other on what it was, and are about the same: somebody hangs on
both, or the one is named in the message of the other. Two bookings, or two entries of the calendar, have keys of their own and are never joined."""
import hashlib
import json
import re

from machine.routines import said_changes

OFF = 'off'


def days(change):
    """(the day it was, the day or `off` it is now), '' where nobody said."""
    was, now = ((change[k] or {}).get('start', '')[:10] for k in ('was', 'now'))
    if change['kind'] == 'said_off':
        return now, OFF
    return was, now if change['now'] else OFF


def _value(text):
    words = ' '.join(re.findall(r'\w+', str(text or '').casefold()))
    return hashlib.sha256(words.encode()).hexdigest()[:12] if words else ''


def noted(change, before=None):
    """What to keep of a change with a to-do. before: what was kept of it, when it was told before."""
    was, now = days(change)
    ids = [change.get('other') or change['event_id'], *(change.get('with') or ())]
    weighed = {ref(r) for r in change['rows']}
    return {'kind': change['kind'], 'area': change['area'], 'apart': bool(change.get('apart')), 'was': was, 'now': now, 'value': _value(change.get('new')) if not change.get('apart') else '', 'at': change['at'],
            'told': sorted({*(before or {}).get('told', ()), *(i for i in ids if i)}), 'rows': sorted({*(before or {}).get('rows', ()), *weighed})}


def ref(row):
    return row.get('ref') or f"{row['what']}:{row['id']}"


def _hangs(rows, parts):
    """Whether somebody hangs on both: the same thing, or the same message."""
    return bool({ref(r) for r in rows} & {p['ref'] for p in parts} or {r.get('id') for r in rows if r.get('id')} & {p['event_id'] for p in parts})


def _named(db, change, about):
    """Whether what this change is about stands in a message that told the other one."""
    booking = change.get('booking') or {}
    topic = change.get('topic') or change.get('title') or booking.get('number') or booking.get('name') or booking.get('to') or ''
    told = db.execute('SELECT title,body FROM events WHERE deleted=0 AND id IN (SELECT value FROM json_each(?))', (json.dumps(about['told']),)).fetchall()
    return bool(topic) and any(said_changes.names(f"{r['title'] or ''}\n{r['body'] or ''}", topic) for r in told)


def _how(db, change, about, parts):
    said = change['kind'].startswith('said_') or change['kind'] == 'promise_moved'
    if about['area'] != change['area'] or about['apart'] != bool(change.get('apart')) or not said and not (about['kind'].startswith('said_') or about['kind'] == 'promise_moved'):
        return None
    (was, now), asks = days(change), change['kind'] in said_changes.UNSURE
    hangs, named = _hangs(change['rows'], parts), not change.get('apart') and _named(db, change, about)
    if any(r.get('conflict') and r.get('id') in about['told'] for r in change['rows']):  # what it contradicts is what that to-do is about
        return 'told'
    if not hangs and not named:
        return None
    if now == about['now'] and (now or about['value'] and about['value'] == _value(change.get('new'))):
        if was and about['was'] and was != about['was'] or now == OFF and was != about['was']:
            return None
        return 'moved' if about['kind'] in said_changes.UNSURE and not asks else 'told'
    if asks or not now or change['at'] < about['at']:
        return None
    if was and was in (about['was'], about['now']):
        return 'moved' if named or change.get('apart') else None
    return 'moved' if hangs and named and not (was and about['was']) and about['now'] not in ('', OFF) and now != OFF else None


def of(db, change, seen, known=None):
    """(the key of the change this one is, how) or (None, None). known: the to-do the model said is about this very change."""
    if change.get('twin') in seen:  # the finder is sure of it (consequences._twin)
        return change['twin'], 'told'
    kept = [(k, v) for k, v in seen.items() if v.get('about') and v.get('finding') and k != change['key']]
    for key, v in sorted(kept, key=lambda x: x[1]['about']['at'], reverse=True):
        row = db.execute('SELECT state,suggestion_id FROM findings WHERE id=?', (v['finding'],)).fetchone()
        if not row or row['state'] == 'dropped':
            continue
        parts = db.execute('SELECT ref,event_id FROM finding_parts WHERE finding_id=?', (v['finding'],)).fetchall()
        how = _how(db, change, v['about'], parts)
        if not how and known and row['suggestion_id'] == known and v['about']['area'] == change['area']:
            now = days(change)[1]
            how = 'moved' if change['kind'] not in said_changes.UNSURE and now and now != v['about']['now'] and change['at'] >= v['about']['at'] else 'told'
        if how:
            return key, how
    return None, None


def new_rows(db, change, about, finding):
    """The rows a retelling adds to the to-do: not what has a line, whoever has one, nor what was weighed for it before, unless only this message names them."""
    parts = db.execute('SELECT ref,event_id FROM finding_parts WHERE finding_id=?', (finding,)).fetchall()
    who = lambda r: str(r.get('who') or '').rpartition('<')[2].rstrip('>').casefold()  # noqa: E731
    had = {who(r) for r in change['rows'] if _hangs([r], parts)} - {''}
    before = ' '.join(f"{r['title'] or ''} {r['body'] or ''}" for r in db.execute('SELECT title,body FROM events WHERE id<>? AND id IN (SELECT value FROM json_each(?))', (change['event_id'], json.dumps(about['told'])))).casefold()
    words = str(change.get('words') or '').casefold()

    def named_here(row):
        name = re.findall(r'\w{3,}', str(row.get('who') or '').split(' <')[0].casefold())
        return any(re.search(rf'(?<!\w){re.escape(w)}(?!\w)', words) and w not in before for w in name)
    return [r for r in change['rows'] if not r.get('conflict') and not _hangs([r], parts) and who(r) not in had and r.get('id') not in about['told'] and (ref(r) not in about['rows'] or named_here(r))]
