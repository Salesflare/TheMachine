"""Daily activity counts for the hosted health report: how the owner keeps using The Machine after onboarding.

Plain integers per local day, the last DAYS days, nothing else: never a to-do's title, a name, an address, a subject or
an id. The control plane keeps them next to the setup milestones (first_cards_report) to see whether new owners come
back and get things done.

Per day:
- shown: to-dos on the dashboard's list the owner had open (distinct)
- opened: to-dos the owner opened on the dashboard (distinct)
- do_it: Do it pressed (and Do the next step)
- send: Send pressed
- sent: emails and messages the outbox delivered
- done: Mark done
- dismissed: Not needed
- snoozed: snoozed
- chat: Change and chat messages
- visits: dashboard page loads
- active_hours: hours with the dashboard open (distinct)
- closed_itself: to-dos The Machine closed without the owner (it looked done, it lapsed, its reply came)
- opened_again: of those, the ones the owner opened again, on the day they did: closed too early
- done_after_writing, open_after_writing: to-dos the owner closed, or left open, after writing in their conversation
  themselves: finished ones a review may have missed (machine/runs/after_writing.py)

Counted from what the app keeps anyway (decisions, the outbox) plus a small local table of distinct marks (seen) for
what it does not: which to-dos were on screen or opened, page loads and active hours. Those marks hold an id only
locally, for counting each once, and are dropped after KEEP_DAYS. Telegram presses count too; shown and opened are the
dashboard's.

With them, `owner` (owner_dates): two UTC times rounded down to the hour, nothing else.
- last_used_at: the owner's latest use: the dashboard on screen (in a browser, the phone or desktop app; the page asks
  for its list only while it is visible), a to-do opened, a press or chat message on any surface (Telegram, voice,
  notification buttons), a message in their own chat (Telegram or the web chat), a draft edited, or a call from one of their connected AIs.
- last_todo_handled_at: the latest Do it, Send, Mark done, Not needed or snooze by the owner (or their connected AI),
  or a draft they edited themselves on the dashboard.
The dashboard's moment and a message in their own chat are kept as one milestones row (USED, Store.note_used); the rest is read from what the app keeps anyway."""
from __future__ import annotations

import datetime as dt
import uuid
from machine import todo_states
from machine.kinds import SEND
from machine.runs import after_writing
from machine.store import decision_rows

DAYS = 7
KEEP_DAYS = 8
SEEN = ('shown', 'opened', 'visits', 'active_hours')
# Owner presses, by the decision they record
CHOICES = {'accept': 'do_it', 'prepare_next': 'do_it', 'send': 'send', 'complete': 'done', 'reject': 'dismissed',
           'snooze': 'snoozed', 'other': 'chat'}
OWNER_SOURCES = ('dashboard', 'telegram')
SEND_KINDS = SEND
KINDS = ('shown', 'opened', 'do_it', 'send', 'sent', 'done', 'dismissed', 'snoozed', 'chat', 'visits', 'active_hours', 'closed_itself', 'opened_again',
         'done_after_writing', 'open_after_writing')
SHOWN = f"status IN {todo_states.sql(todo_states.OPEN_NOT_SNOOZED)} AND (deliver_after IS NULL OR deliver_after<=?)"
USED = 'owner_used'  # milestones row: the hour the owner last had the dashboard on screen (Store.note_activity)
HANDLED = ('accept', 'prepare_next', 'send', 'complete', 'reject', 'snooze')
# A decision by the owner: a source decision_rows reads as theirs, or one of their connected AIs ('ai:<connection>')
BY_OWNER = '(source IN (%s) OR source LIKE \'ai:%%\')' % ','.join(
    repr(s) for s, (actor, _) in decision_rows.SOURCES.items() if actor == decision_rows.OWNER)

# What closed a to-do without anyone's word for it: not the owner's own in its chat (surface), nor a teammate or a connected AI
ITSELF = (decision_rows.RULE, decision_rows.MODEL, decision_rows.MACHINE)
CLOSES, OPENS = ('complete', 'reject'), ('undo', 'reopen')


def ensure(db):
    db.execute('CREATE TABLE IF NOT EXISTS activity_seen(day TEXT NOT NULL,kind TEXT NOT NULL,ref TEXT NOT NULL,PRIMARY KEY(day,kind,ref))')


def local(stamp, tz):
    return dt.datetime.fromisoformat(stamp).astimezone(tz)


def note(db, kind, refs, at, tz):
    """Mark refs (distinct per day) for one of SEEN at `at` (ISO, UTC). Drops marks older than KEEP_DAYS."""
    day = local(at, tz).date().isoformat()
    db.executemany('INSERT OR IGNORE INTO activity_seen(day,kind,ref) VALUES(?,?,?)', [(day, kind, str(r)) for r in refs])
    db.execute('DELETE FROM activity_seen WHERE day<?', ((local(at, tz).date() - dt.timedelta(days=KEEP_DAYS)).isoformat(),))


def note_dashboard(db, at, tz):
    """The dashboard asked for its list: the to-dos it shows and this hour as active."""
    ids = [r[0] for r in db.execute('SELECT id FROM suggestions WHERE ' + SHOWN, (at,))]
    note(db, 'shown', ids, at, tz)
    note(db, 'active_hours', [local(at, tz).strftime('%H')], at, tz)


def note_visit(db, at, tz):
    note(db, 'visits', [uuid.uuid4().hex], at, tz)


def note_opened(db, suggestion_id, at, tz):
    if suggestion_id:
        note(db, 'opened', [suggestion_id], at, tz)


def hour(stamp):
    """An ISO time as its UTC hour ('2026-12-14T09:00:00+00:00'), None when it isn't one. Without a zone: UTC."""
    try:
        at = dt.datetime.fromisoformat(str(stamp))
    except (TypeError, ValueError):
        return None
    at = at.replace(tzinfo=at.tzinfo or dt.timezone.utc).astimezone(dt.timezone.utc)
    return at.replace(minute=0, second=0, microsecond=0).isoformat()


def owner_dates(db, tables):
    """{'last_used_at', 'last_todo_handled_at'}: UTC hours (hour()) or None, never anything else (the module's docstring)."""
    latest = lambda sql, *args: [r[0] for r in db.execute(sql, args)]  # noqa: E731
    handled, used = [], []
    if 'decisions' in tables:
        handled += latest(f"SELECT max(created_at) FROM decisions WHERE {BY_OWNER} AND choice IN ({','.join('?' * len(HANDLED))})", *HANDLED)
        used += latest(f'SELECT max(created_at) FROM decisions WHERE {BY_OWNER}')
    if 'draft_edits' in tables:
        # their own edit on the dashboard only: not a generated alternative picked, an agent's, or a reply found elsewhere
        handled += latest("SELECT max(created_at) FROM draft_edits WHERE source='dashboard'")
    if 'milestones' in tables:
        used += latest('SELECT at FROM milestones WHERE name=?', USED)
    if 'ai_connections' in tables:
        used += latest('SELECT max(used_at) FROM ai_connections')
    pick = lambda stamps: max((h for h in map(hour, stamps) if h), default=None)  # noqa: E731
    return {'last_used_at': pick(used + handled), 'last_todo_handled_at': pick(handled)}


def closed_itself(db, since):
    """[(when, kind)] of closed_itself and opened_again since then. A to-do's last closing before it was opened again says who closed it."""
    out, last = [], {}
    marks = lambda values: ','.join('?' * len(values))  # noqa: E731
    for todo, choice, actor, surface, at in db.execute(
            f'SELECT suggestion_id,choice,actor,surface,created_at FROM decisions WHERE choice IN ({marks(CLOSES + OPENS)}) AND suggestion_id IN '
            f'(SELECT suggestion_id FROM decisions WHERE created_at>=? AND choice IN ({marks(CLOSES + OPENS)})) ORDER BY created_at,rowid', (*CLOSES, *OPENS, since, *CLOSES, *OPENS)):
        if choice in CLOSES:
            last[todo] = actor in ITSELF and surface != 'chat'
            if last[todo]:
                out.append((at, 'closed_itself'))
        elif last.pop(todo, False) and actor == decision_rows.OWNER:
            out.append((at, 'opened_again'))
    return out


def report(db, tz, current):
    """{'days': [{'day': 'YYYY-MM-DD', <kind>: int, ...}, ...], 'owner': owner_dates()}: the last DAYS local days up to
    today, oldest first."""
    today = local(current, tz).date()
    days = [(today - dt.timedelta(days=n)).isoformat() for n in range(DAYS - 1, -1, -1)]
    counts = {day: dict.fromkeys(KINDS, 0) for day in days}
    since = (dt.datetime.combine(today - dt.timedelta(days=DAYS), dt.time(), tz)).astimezone(dt.timezone.utc).isoformat()
    tables = {r[0] for r in db.execute("SELECT name FROM sqlite_master WHERE type='table'")}

    def add(stamp, kind):
        try:
            day = local(stamp, tz).date().isoformat()
        except (TypeError, ValueError):
            return
        if day in counts:
            counts[day][kind] += 1
    if 'decisions' in tables:
        for choice, at in db.execute('SELECT choice,created_at FROM decisions WHERE created_at>=? AND source IN (%s) AND choice IN (%s)'
                                     % (','.join('?' * len(OWNER_SOURCES)), ','.join('?' * len(CHOICES))), (since, *OWNER_SOURCES, *CHOICES)):
            add(at, CHOICES[choice])
        if {'actor', 'surface'} <= {r[1] for r in db.execute('PRAGMA table_info(decisions)')}:
            for at, kind in closed_itself(db, since):
                add(at, kind)
            if {'events', 'ref_suggestion_events', 'action_jobs'} <= tables:
                for at, kind in after_writing.counted(db, since, current):
                    add(at, kind)
    if 'action_jobs' in tables:
        for (at,) in db.execute("SELECT updated_at FROM action_jobs WHERE status='sent' AND updated_at>=? AND json_extract(payload,'$.kind') IN (%s)"
                                % ','.join('?' * len(SEND_KINDS)), (since, *SEND_KINDS)):
            add(at, 'sent')
    if 'activity_seen' in tables:
        for day, kind, n in db.execute('SELECT day,kind,count(*) FROM activity_seen WHERE day>=? GROUP BY day,kind', (days[0],)):
            if day in counts and kind in SEEN:
                counts[day][kind] = n
    return {'days': [{'day': day, **counts[day]} for day in days], 'owner': owner_dates(db, tables)}
