"""History: older messages and meetings kept to search and read, never as signals (docs/help/history.md).

The line between history and signal is one column, events.history. A history row (1) is stored reviewed
(analyzed_version=version) and stays reviewed through later edits (assistant.Store.commit_page), so no review, first
look, to-do, promise or "new" count ever sees it. Only a live read whose event says `signal` (the owner's own fresh
edit of a Notion page that history brought in: connectors/notion.py) turns that row into a signal, reviewed as news. What reads signals by time instead of by review (the Graph, local
embeddings, bounces, Possibly slipped, the setup hints) reads only rows that match SIGNAL. Search, a thread, a message
and the Calendar read both. A model reads history only where a search finds it, for booking details (machine/knowledge/trip_notes.py), once for how the owner works
(the mail they wrote themselves, machine/learning/history_notes.py) and
in a meeting briefing (machine/briefings/prep.py, machine/briefings/earlier_notes.py); bringing it in is a plain read of the source.

The backfill's own place is history_backfill: one row per connection, with where its walk back in time is (`state`,
the source's cursor), how many rows it kept, the oldest one so far, and when it reached its depth (done_at). Each step
is small and repeatable: a row already here is never touched again, so a step replayed after a restart keeps nothing
twice.

How far back: config history_days for every connection (DEFAULT_DAYS when unset), and the owner's own choice per
connection on its card (depth_choice, with when it was made: choose), which wins. "all" goes as far back as the source
has (ALL_DAYS, never before FLOOR)."""
import datetime as dt
import json

from machine import services
from machine.kinds import CHAT, KINDS
from machine.sources import read_gaps

SIGNAL = 'history=0'  # in SQL on events: a signal, never history
DEFAULT_DAYS = 365  # how far back, per connection (config history_days); 0 turns the backfill off
ALL = 'all'
ALL_DAYS = 36500  # "all": as far back as the source has. The walk's target is never before FLOOR
MAX_DAYS = ALL_DAYS  # 730 until "all" (2026-11-29)
FLOOR = '1970-01-02T00:00:00+00:00'  # a positive epoch second for every reader's "after:" (Gmail, Outlook, IMAP, Slack)
OLD_CAP_DAYS = 730  # the depth before "all": a walk reads within it exactly as it did; past it, empty stretches go faster
CHOICES = ('0', '365', '730', ALL)  # what a connection's card offers (choose)
# LinkedIn and X are read through the owner's own signed-in browser, with no API: bulk reads could get the account
# restricted, so their history has its own, shorter depth (config social_history_days; 0 turns it off) and pace.
SOCIAL = ('linkedin', 'x')
SOCIAL_DAYS = 90
SOCIAL_MAX_DAYS = 365
# The services with history, by how it is read (machine/app/history.py history_<kind>)
MAIL, CALENDAR, WHATSAPP = ('gmail', 'outlook', 'imap'), ('calendar', 'outlook_calendar', 'icloud_calendar', 'caldav', 'proton_calendar', 'ics', 'exchange'), ('whatsapp',)
CONNECTOR_HISTORY = services.of(flag='history')  # a connector with its own history_page (connectors/teams.py, ...)


def kind(account, config=None):
    """How a connection's history is read ('mail', 'calendar', 'whatsapp', 'slack', 'connector'), None: it has none.
    Docs has history only while its documents are kept (config's doc_pages flag, doc_pages.enabled)."""
    from machine.sources import doc_pages  # noqa: PLC0415
    service = account.get('service', 'gmail')
    return ('mail' if service in MAIL else 'calendar' if service in CALENDAR else 'whatsapp' if service in WHATSAPP
            else 'slack' if service == 'slack' else 'connector' if service in CONNECTOR_HISTORY
            or service == 'docs' and doc_pages.enabled(config) else None)


# The chat messages the history notes read (history_notes.READS), as events_chat_rows has them: this exact text, so
# SQLite knows the index answers it.
CHAT_ROWS = 'kind IN (' + ','.join(f"'{k}'" for k, row in KINDS.items()
                                   if row['family'] == CHAT and row['service'] not in (None, 'intercom')) + ')'


def ensure(db):
    """The events.history column (0: a signal, 1: history), the backfill's table and the indexes."""
    if 'history' not in {r[1] for r in db.execute('PRAGMA table_info(events)')}:
        db.execute('ALTER TABLE events ADD COLUMN history INTEGER NOT NULL DEFAULT 0')
    db.execute('CREATE TABLE IF NOT EXISTS history_backfill(account_id TEXT PRIMARY KEY,state TEXT NOT NULL,'
               'kept INTEGER NOT NULL DEFAULT 0,oldest TEXT,done_at TEXT,depth_days INTEGER,updated_at TEXT NOT NULL)')
    columns = {r[1] for r in db.execute('PRAGMA table_info(history_backfill)')}
    if 'depth_choice' not in columns:  # the owner's own depth for this connection, and when (2026-11-29)
        db.execute('ALTER TABLE history_backfill ADD COLUMN depth_choice TEXT')
    if 'depth_choice_at' not in columns:
        db.execute('ALTER TABLE history_backfill ADD COLUMN depth_choice_at TEXT')
    ensure_moved(db)
    read_gaps.ensure(db)
    indexes(db)


def ensure_moved(db):
    """moved_in: one row per import (machine/export/hold.py), with the export's moment (`since`)."""
    db.execute('CREATE TABLE IF NOT EXISTS moved_in(at TEXT NOT NULL,since TEXT NOT NULL,source TEXT)')


def record_move(db, at, since, source=None):
    """An import (machine/export/hold.py) at `at` of an export made at `since`: the history line from then on."""
    ensure_moved(db)
    db.execute('INSERT INTO moved_in(at,since,source) VALUES(?,?,?)', (at, since, source))


def moved_line(db):
    """The moment of the latest export this Machine was imported from, as a datetime, else None. What happened
    before it and comes in only now (a source read again after the move) is history, never a signal."""
    try:
        row = db.execute('SELECT max(since) FROM moved_in').fetchone()
    except Exception:  # a database from before moved_in
        return None
    return _moment(row[0]) if row and row[0] else None


def _moment(text):
    try:
        found = dt.datetime.fromisoformat(str(text).replace('Z', '+00:00'))
    except ValueError:
        return None
    return found if found.tzinfo else found.replace(tzinfo=dt.timezone.utc)


def from_before(occurred_at, line):
    """Whether a row happened before the move's line (moved_line); never for a row without a readable time."""
    found = line and _moment(occurred_at)
    return bool(found and found < line)


def indexes(db):
    """Signals by account and time without the history next to them, and the reviewable ones, so what setup,
    Connected and reviews read stays as fast with a year of history (tests/history_measure.py)."""
    db.execute('CREATE INDEX IF NOT EXISTS events_signal_time ON events(account_id,occurred_at) WHERE history=0')
    db.execute('CREATE INDEX IF NOT EXISTS events_pending_time ON events(account_id,occurred_at) WHERE analyzed_version<version')
    db.execute('CREATE INDEX IF NOT EXISTS events_history_time ON events(occurred_at) WHERE history=1')  # Graph passes over history
    # whether a connection has any chat message (history_notes.since): of a mailbox, a pass over all its mail without it
    db.execute(f'CREATE INDEX IF NOT EXISTS events_chat_rows ON events(account_id) WHERE {CHAT_ROWS}')


def first_import_done(db, account_id):
    """Whether a connection's own first import (its first week) is all in: its milestone (machine/store/first_look.py),
    or for one from before those, a successful read whose cursor left bootstrap. A connection added later waits too."""
    marks = {r[0] for r in db.execute('SELECT name FROM milestones WHERE name IN (?,?)', ('first_import:' + account_id, 'first_page:' + account_id))}
    if 'first_import:' + account_id in marks:
        return True
    row = db.execute('SELECT state,last_success FROM checkpoints WHERE account_id=?', (account_id,)).fetchone()
    if 'first_page:' + account_id in marks or not row or not row[1]:
        return False  # started here and not in yet, or never read
    try:
        state = json.loads(row[0] or '{}')
    except ValueError:
        return False
    return isinstance(state, dict) and state.get('mode') not in ('bootstrap', 'resync') and not state.get('page_token')


def depth(config, account=None, choice=None):
    """How many days back history goes: the connection's own choice (choose; `choice` as choices() has it), else config
    history_days (0 to MAX_DAYS, or "all": ALL_DAYS), DEFAULT_DAYS when unset or not a number. For a LinkedIn or X
    connection: config social_history_days (0 to SOCIAL_MAX_DAYS), SOCIAL_DAYS by default; their cards offer no choice."""
    social = (account or {}).get('service') in SOCIAL
    key, default, most = ('social_history_days', SOCIAL_DAYS, SOCIAL_MAX_DAYS) if social else ('history_days', DEFAULT_DAYS, MAX_DAYS)
    value = (config or {}).get(key, default) if social or choice is None else choice
    if str(value).strip().lower() == ALL:
        return most
    try:
        value = int(value)
    except (TypeError, ValueError):
        return default
    return max(0, min(value, most))


def target(stamp, days):
    """Where a walk of `days` from `stamp` stops: `days` before it, never before FLOOR."""
    found = dt.datetime.fromisoformat(stamp) - dt.timedelta(days=days)
    return max(found, dt.datetime.fromisoformat(FLOOR)).isoformat()


def wide(stamp, at):
    """Whether `at` lies past the old cap (OLD_CAP_DAYS before `stamp`), where a walk may skip empty stretches faster."""
    found = _moment(at)
    return bool(found) and found < dt.datetime.fromisoformat(stamp) - dt.timedelta(days=OLD_CAP_DAYS)


def choose(db, account_id, choice, at):
    """The owner's depth for one connection: one of CHOICES, kept with when. Deeper walks on from where it stopped, a
    shallower one keeps what came in. Returns the choice."""
    choice = str(choice)
    if choice not in CHOICES:
        raise ValueError(choice)  # never reaches the owner: history_depth_action asks for one of CHOICES first
    db.execute("INSERT INTO history_backfill(account_id,state,depth_choice,depth_choice_at,updated_at) VALUES(?,'{}',?,?,'') "
               'ON CONFLICT(account_id) DO UPDATE SET depth_choice=excluded.depth_choice,depth_choice_at=excluded.depth_choice_at',
               (account_id, choice, at))
    return choice


def choices(db):
    """{account id: its owner's depth choice} for the connections that have one."""
    return dict(db.execute('SELECT account_id,depth_choice FROM history_backfill WHERE depth_choice IS NOT NULL').fetchall())


def get(db, account_id):
    """{'state', 'kept', 'oldest', 'done_at', 'depth_days', 'updated_at'} of a connection's backfill, None before its
    first step (a row only holding the owner's choice reads as not started)."""
    row = db.execute('SELECT state,kept,oldest,done_at,depth_days,updated_at FROM history_backfill WHERE account_id=?', (account_id,)).fetchone()
    if not row or not row[5]:
        return None
    return {'state': json.loads(row[0]), 'kept': row[1], 'oldest': row[2], 'done_at': row[3], 'depth_days': row[4], 'updated_at': row[5]}


def save(db, account_id, state, at, kept=0, oldest=None, done=False, depth_days=None):
    """One step's end: the cursor, the rows it kept and the oldest one, and done_at once the walk reached its depth."""
    db.execute('INSERT INTO history_backfill(account_id,state,kept,oldest,done_at,depth_days,updated_at) VALUES(?,?,?,?,?,?,?) '
               'ON CONFLICT(account_id) DO UPDATE SET state=excluded.state,kept=kept+excluded.kept,'
               'oldest=CASE WHEN excluded.oldest IS NOT NULL AND (oldest IS NULL OR excluded.oldest<oldest) THEN excluded.oldest ELSE oldest END,'
               'done_at=excluded.done_at,depth_days=coalesce(excluded.depth_days,depth_days),updated_at=excluded.updated_at',
               (account_id, json.dumps(state, sort_keys=True), int(kept), oldest, at if done else None, depth_days, at))


def set_state(db, account_id, state):
    """A finished walk's state changed by work after it (its bookings pass, HistoryApp.history_bookings): the rest as it is."""
    db.execute('UPDATE history_backfill SET state=? WHERE account_id=?', (json.dumps(state, sort_keys=True), account_id))


def progress(db, account_ids):
    """{account id: {'back_to': 'YYYY-MM' (the oldest month it reaches), 'done': bool, 'kept': n}} for the cards, only
    for connections whose backfill started."""
    if not account_ids:
        return {}
    return {r[0]: {'back_to': str(r[2])[:7] if r[2] else None, 'done': bool(r[3]), 'kept': r[1]} for r in db.execute(
        "SELECT account_id,kept,oldest,done_at FROM history_backfill WHERE updated_at<>'' AND account_id IN (SELECT value FROM json_each(?))",
        (json.dumps(list(account_ids)),))}


def card(config, account, choice):
    """A card's History choice: {'choice': what the owner picked (None: the setting's), 'days': the depth in force,
    'choices': CHOICES}. None for a connection without history, or LinkedIn and X (their own slow setting)."""
    if not kind(account, config) or account.get('service') in SOCIAL or account.get('shared'):
        return None
    return {'choice': choice, 'days': depth(config, account, choice), 'all': ALL_DAYS, 'choices': list(CHOICES)}


def calendar_start(db, account_ids):
    """The first day calendar history reaches, as an ISO date, once every one of these calendars finished its backfill;
    else None (the Calendar keeps its first-read start). A walk to "all" (its target the FLOOR) reaches its oldest row."""
    if not account_ids:
        return None
    rows = db.execute("SELECT done_at,state,oldest FROM history_backfill WHERE updated_at<>'' AND account_id IN (SELECT value FROM json_each(?))",
                      (json.dumps(list(account_ids)),)).fetchall()
    if len(rows) < len(set(account_ids)) or any(not r[0] for r in rows):
        return None
    targets = [json.loads(r[1]).get('target') for r in rows]
    targets = [r[2] if t and t[:10] == FLOOR[:10] else t for r, t in zip(rows, targets)]  # "all" with none kept: no start
    return max(t for t in targets if t)[:10] if all(targets) else None


def calendar_coming(db, account_ids):
    """True while one of these calendars' backfill started and hasn't reached its depth."""
    if not account_ids:
        return False
    return bool(db.execute("SELECT 1 FROM history_backfill WHERE done_at IS NULL AND updated_at<>'' AND account_id IN (SELECT value FROM json_each(?))",
                           (json.dumps(list(account_ids)),)).fetchone())


def before(text, days):
    """An ISO time `days` before another one."""
    return (dt.datetime.fromisoformat(text) - dt.timedelta(days=days)).isoformat()
