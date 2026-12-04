"""Task apps (Todoist and Microsoft To Do): which task there is which to-do here.

One row of task_links ties a task in a task app to a to-do, for one connected account of that app:

    service        the app ('todoist' or 'ms_todo')
    account_id     the connected account it came in on
    external_id    the task's own id in that app
    list_id        its project or list there, as last seen (a move there keeps the link)
    suggestion_id  the to-do here
    origin         'owner': the owner's own task, brought in as their to-do; 'machine': a copy The Machine made there
                   of one of its to-dos (never brought in again as a task of the owner's)
    remote_version what the task said when it was last acted on here (its fingerprint, version_of), so a change is
                   acted on once and an Undo here holds until the task changes again
    unlinked_at    set when the tie ended: the task was deleted there, or the to-do went and the owner's task stays

A task never gets a second to-do: of_task finds the link, also an ended one, and a task The Machine made is never the
owner's. The rows hold ids and fingerprints only, never what a task says: that is in its events (connectors/<app>.py).

What surfaces (surfaces): an open task that is due today or was due in the last OVERDUE_DAYS days, or that was added in
the last RECENT_DAYS days. The rest of the backlog stays context: its events are kept for search and the Graph, and no
to-do is made from them. A backlog task that comes due later surfaces then.

card_for: the to-do for a task id, for a browser button on the task app's page (the Chrome extension, later)."""
import datetime as dt
import hashlib
import json

from timeutil import local_tz, now

SERVICES = ('todoist', 'ms_todo')
DISPLAY_NAMES = {'todoist': 'Todoist', 'ms_todo': 'Microsoft To Do'}
ORIGINS = ('owner', 'machine')
RECENT_DAYS = 7     # a task added this recently surfaces, with or without a due date
OVERDUE_DAYS = 14   # one due longer ago than this is backlog: context only
ADOPT_MAX = 25      # owner tasks made into to-dos per pass: a first sync with many due tasks fills in over a few passes


def ensure(db):
    db.execute('''CREATE TABLE IF NOT EXISTS task_links(
        service TEXT NOT NULL, account_id TEXT NOT NULL, external_id TEXT NOT NULL, list_id TEXT,
        suggestion_id TEXT NOT NULL, origin TEXT NOT NULL,
        remote_version TEXT, created_at TEXT NOT NULL, updated_at TEXT NOT NULL, unlinked_at TEXT,
        PRIMARY KEY(service, account_id, external_id))''')
    db.execute('CREATE INDEX IF NOT EXISTS task_links_card ON task_links(suggestion_id)')


def kind_of(service):
    """The event kind a task app's tasks come in as ('todoist.task'), each with source id SOURCE + its id."""
    return service + '.task'


SOURCE = 'task:'


def version_of(title, meta):
    """A task's fingerprint as it matters here, field by field, as stored text: its title (hashed, never its words),
    due day and time, whether it is done, how often it was done (a repeating task's done moves its date on, so its
    count is the sign), its list. Changes are acted on by field (changed)."""
    return json.dumps({'title': hashlib.sha256(str(title or '').encode()).hexdigest()[:16], 'due': meta.get('due') or '',
                       'due_at': meta.get('due_at') or '', 'done': bool(meta.get('done')),
                       'count': int(meta.get('completions') or 0), 'list': str(meta.get('project_id') or '')},
                      sort_keys=True, separators=(',', ':'))


def due_moment(meta):
    """(due day, due_at) for a to-do from a task's due date: its time, when it has one, as a moment in UTC (a floating
    time is the owner's own time zone)."""
    day = meta.get('due') or None
    try:
        when = dt.datetime.fromisoformat(str(meta.get('due_at') or '').replace('Z', '+00:00')) if day and meta.get('due_at') else None
    except ValueError:
        when = None
    if when and when.tzinfo is None:
        when = when.replace(tzinfo=local_tz())
    return day, when and when.astimezone(dt.timezone.utc).isoformat(timespec='minutes')


def changed(before, after):
    """The fields that differ between two version_of texts; every field when there was none before."""
    try:
        old = json.loads(before) if before else {}
    except ValueError:
        old = {}
    new = json.loads(after)
    return {k for k in new if old.get(k) != new[k]}


def link(db, service, account_id, external_id, suggestion_id, origin, list_id=None, remote_version=None, at=None):
    """Tie a task to a to-do. A task already tied (also one whose tie ended) keeps its first to-do: False then."""
    if service not in SERVICES or origin not in ORIGINS:
        raise ValueError('unknown task app or origin')
    stamp = at or now()
    return bool(db.execute('INSERT OR IGNORE INTO task_links(service,account_id,external_id,list_id,suggestion_id,origin,remote_version,'
                           'created_at,updated_at) VALUES(?,?,?,?,?,?,?,?,?)',
                           (service, str(account_id), str(external_id), list_id, str(suggestion_id), origin, remote_version, stamp, stamp)).rowcount)


def of_task(db, service, account_id, external_id):
    """The link of one task, ended or not, as a dict; None when it never had a to-do."""
    row = db.execute('SELECT * FROM task_links WHERE service=? AND account_id=? AND external_id=?',
                     (service, str(account_id), str(external_id))).fetchone()
    return dict(row) if row else None


def of_card(db, suggestion_id):
    """The tasks a to-do is tied to now, as dicts."""
    return [dict(r) for r in db.execute('SELECT * FROM task_links WHERE suggestion_id=? AND unlinked_at IS NULL ORDER BY created_at',
                                        (str(suggestion_id),))]


def linked(db, service, account_id):
    """{external id: link} of an account's tasks tied now."""
    return {r['external_id']: dict(r) for r in db.execute('SELECT * FROM task_links WHERE service=? AND account_id=? AND unlinked_at IS NULL',
                                                          (service, str(account_id)))}


def card_for(db, service, external_id):
    """The to-do a task is tied to now (any account of that app), or None: what a button on the task app's page opens."""
    row = db.execute('SELECT suggestion_id FROM task_links WHERE service=? AND external_id=? AND unlinked_at IS NULL ORDER BY created_at LIMIT 1',
                     (service, str(external_id))).fetchone()
    return row[0] if row else None


def seen(db, service, account_id, external_id, remote_version, list_id=None, at=None):
    """What the task said when it was last acted on here (and its list, when it moved)."""
    db.execute('UPDATE task_links SET remote_version=?,list_id=coalesce(?,list_id),updated_at=? WHERE service=? AND account_id=? AND external_id=?',
               (remote_version, list_id, at or now(), service, str(account_id), str(external_id)))


def unlink(db, service, account_id, external_id, at=None):
    """End a tie: the task and the to-do each stay as they are, and the task is never brought in again."""
    stamp = at or now()
    db.execute('UPDATE task_links SET unlinked_at=coalesce(unlinked_at,?),updated_at=? WHERE service=? AND account_id=? AND external_id=?',
               (stamp, stamp, service, str(account_id), str(external_id)))


def stored(db, service, account_id, ids):
    """Which of these task ids already came in on this account (their events): a later delete or move out reaches them."""
    out = set()
    ids = [str(i) for i in ids]
    for start in range(0, len(ids), 500):
        part = [SOURCE + i for i in ids[start:start + 500]]
        out |= {r[0][len(SOURCE):] for r in db.execute(
            f'SELECT source_id FROM events WHERE account_id=? AND kind=? AND source_id IN ({",".join("?" * len(part))})',
            (str(account_id), kind_of(service), *part))}
    return out


def merged(db, from_id, into_id, at=None):
    """A to-do merged into another (Store.merge_answer): its tasks are now that one's, as its evidence is."""
    db.execute('UPDATE task_links SET suggestion_id=?,updated_at=? WHERE suggestion_id=? AND unlinked_at IS NULL',
               (into_id, at or now(), from_id))


def surfaces(task, today):
    """Whether an owner's open task becomes a to-do: due today or lately overdue, or newly added. today: a date."""
    if task.get('done') or task.get('deleted'):
        return False
    try:
        due = dt.date.fromisoformat(str(task.get('due') or '')[:10]) if task.get('due') else None
    except ValueError:
        due = None
    if due and today - dt.timedelta(days=OVERDUE_DAYS) <= due <= today:
        return True
    added = str(task.get('added_at') or '')[:10]
    try:
        return bool(added) and dt.date.fromisoformat(added) >= today - dt.timedelta(days=RECENT_DAYS)
    except ValueError:
        return False
