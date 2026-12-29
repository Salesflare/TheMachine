"""Take care of this, suggested where it fits (flag `care_hints`): one line on a to-do that has several people in it, or that was
snoozed again and again. Plain code decides (fits). It takes Try next's turn for the day (machine/app/try_next.py picks and logs it, as
CARE plus the to-do's id), so the two never show together, and one is shown at most once a week. Two times Not now, and it never
comes back.

With the same flag the form says what will happen and folds what few change under More."""
import datetime as dt
import json

from machine import feature_flags, kinds, todo_states
from machine.people import responsibilities
from machine.store.facts import suggestion_scope

FLAG = 'care_hints'
CARE = 'care:'     # a Try next row's id when it is this
WEEK_DAYS = 7      # at most one in this many days
NOT_NOW = 2        # this many times Not now: never again
PEOPLE = 3         # so many different people wrote in its messages
CAME_BACK = 3      # or it was snoozed this often
LOOKED = 200       # open to-dos looked at, newest first
MESSAGES = kinds.of(family=kinds.MAIL) + kinds.of(family=kinds.CHAT)


def ended(db):
    return db.execute("SELECT count(*) FROM try_log WHERE id LIKE 'care:%' AND answer='never'").fetchone()[0] >= NOT_NOW


def people_in(db, event_ids):
    """How many different people, not the owner, wrote in these messages."""
    found = set()
    for row in db.execute('SELECT kind,metadata FROM events WHERE id IN (SELECT value FROM json_each(?)) AND deleted=0', (event_ids or '[]',)):
        meta = json.loads(row['metadata'] or '{}')
        if row['kind'] in MESSAGES and not meta.get('from_me'):
            who = str(meta.get('sender_id') or meta.get('from') or '').strip().casefold()
            found.add(who.partition('<')[2].partition('>')[0] or who)
    return len(found - {''})


def pick(db, config, current, today):
    """(to-do id, why) of the to-do to suggest it on today, or None: 'people' or 'back'."""
    if not (feature_flags.on(config, FLAG) and feature_flags.on(config, 'goals')) or ended(db):
        return None
    last = db.execute("SELECT max(day) FROM try_log WHERE id LIKE 'care:%' AND shown_at IS NOT NULL").fetchone()[0]
    if last and (today - dt.date.fromisoformat(last)).days < WEEK_DAYS:
        return None
    accounts = config.get('accounts', [])
    sides = {responsibilities.side(a) for a in responsibilities.sources(config).values()}
    had = {r[0] for r in db.execute("SELECT id FROM try_log WHERE id LIKE 'care:%' AND shown_at IS NOT NULL")}
    rows = [dict(r) for r in db.execute(
        "SELECT id,event_ids,account_ids,area,(SELECT count(*) FROM decisions d WHERE d.suggestion_id=s.id AND d.choice='snooze') back FROM suggestions s "
        "WHERE status IN (SELECT value FROM json_each(?)) AND coalesce(origin,'')!='machine' ORDER BY created_at DESC LIMIT ?", (json.dumps(todo_states.WAITING_ON_OWNER), LOOKED))
        if CARE + r['id'] not in had and suggestion_scope(r['account_ids'], accounts, r['area']) in sides]
    planned = [{'id': r['id']} for r in rows]
    responsibilities.mark(db, planned)  # one a plan made is taken care of already
    rows = [r for r, p in zip(rows, planned) if not p.get('care_goal')]
    for why, fits in (('back', lambda r: r['back'] >= CAME_BACK), ('people', lambda r: people_in(db, r['event_ids']) >= PEOPLE)):
        found = next((r for r in rows if fits(r)), None)
        if found:
            return found['id'], why
    return None


def shown(db, row):
    """Today's row as the dashboard shows it: {'id', 'why'}, or None when its to-do is closed or snoozed by now."""
    sid = row['id'][len(CARE):]
    found = db.execute('SELECT status FROM suggestions WHERE id=?', (sid,)).fetchone()
    if not found or found[0] in todo_states.CLOSED or found[0] == 'snoozed':
        return None
    return {'id': sid, 'why': json.loads(row['view'] or '{}').get('why')}
