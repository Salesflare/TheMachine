"""Task apps (Todoist, Microsoft To Do and Google Tasks): which task there is which to-do here.

One row of task_links ties a task in a task app to a to-do, for one connected account of that app:

    service        the app ('todoist', 'ms_todo' or 'google_tasks')
    account_id     the connected account it came in on
    external_id    the task's own id in that app; NEW + a uuid while The Machine's copy of a to-do is on its way there
                   (the outbox: the same uuid makes it once, also when an answer got lost, then the real id replaces it)
    list_id        its project or list there, as last seen (a move there keeps the link)
    suggestion_id  the to-do here
    origin         'owner': the owner's own task, brought in as their to-do; 'machine': a copy The Machine made there
                   of one of its to-dos (never brought in again as a task of the owner's)
    remote_version what the task said when it was last acted on here (its fingerprint, version_of), so a change is
                   acted on once and an Undo here holds until the task changes again
    pushed         what The Machine last did there for this tie, and when ('close:<decision id>@<at>', 'open:...@<at>'):
                   each is done once (to_push), and a change there older than it is not taken as the owner's answer
    unlinked_at    set when the tie ended: the task was deleted there, or the to-do went and the owner's task stays

A task never gets a second to-do: of_task finds the link, also an ended one, and a task The Machine made is never the
owner's. The rows hold ids and fingerprints only, never what a task says: that is in its events (connectors/<app>.py).

What surfaces (surfaces): an open task that is due today or was due in the last OVERDUE_DAYS days, or that was added in
the last RECENT_DAYS days. The rest of the backlog stays context: its events are kept for search and the Graph, and no
to-do is made from them. A backlog task that comes due later surfaces then.

The Machine's side (to_copy, to_push; connectors/<app>.py sends them): an open to-do of the connection's area gets a
copy there (one per to-do, ever, and only when its area is known for sure), and a to-do closed here, done or Not
needed, closes its task there (Undo here opens it again). A repeating task waits for the Undo: closing it moves it on.
Only decisions made since writing there was on count. Each app's connector turns close and reopen into its commands.

card_for: the to-do for a task id, for a browser button on the task app's page (the Chrome extension, later)."""
import datetime as dt
import hashlib
import json
import uuid

from machine import todo_states
from timeutil import local_tz, now
import todo_areas

SERVICES = ('todoist', 'ms_todo', 'google_tasks')
DISPLAY_NAMES = {'todoist': 'Todoist', 'ms_todo': 'Microsoft To Do', 'google_tasks': 'Google Tasks'}
IMPORTS = ('ms_todo', 'google_tasks')  # apps whose first sync brings in every open task (migrate_until), not only those that surface
ORIGINS = ('owner', 'machine')
RECENT_DAYS = 7     # a task added this recently surfaces, with or without a due date
OVERDUE_DAYS = 14   # one due longer ago than this is backlog: context only
ADOPT_MAX = 25      # owner tasks made into to-dos per pass: a first sync with many due tasks fills in over a few passes
COPY_MAX = 25       # copies of to-dos made there per pass
COPY_DAYS = 7       # at a connection's first pass, its area's open to-dos this recent get copies too
NEW = 'new:'


def ensure(db):
    db.execute('''CREATE TABLE IF NOT EXISTS task_links(
        service TEXT NOT NULL, account_id TEXT NOT NULL, external_id TEXT NOT NULL, list_id TEXT,
        suggestion_id TEXT NOT NULL, origin TEXT NOT NULL,
        remote_version TEXT, created_at TEXT NOT NULL, updated_at TEXT NOT NULL, unlinked_at TEXT,
        PRIMARY KEY(service, account_id, external_id))''')
    db.execute('CREATE INDEX IF NOT EXISTS task_links_card ON task_links(suggestion_id)')
    if 'pushed' not in {r[1] for r in db.execute('PRAGMA table_info(task_links)')}:
        db.execute('ALTER TABLE task_links ADD COLUMN pushed TEXT')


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


# ------------------------------------------------------------------------------------------- The Machine's side

def to_copy(db, area, accounts, since, limit=COPY_MAX):
    """Open to-dos (awake) of one area made since `since` with no task anywhere yet: the ones to copy there. The area
    must be known for sure: pinned, or every account the to-do came in on is in it (todo_areas.sources_area); one the
    owner added that waits to be placed (owner_area_open) waits."""
    from machine.store.decisions import owner_area_open  # noqa: PLC0415 - the store imports this module
    out = []
    for r in db.execute(f'SELECT id,account_ids,area FROM suggestions s WHERE status IN {todo_states.sql(todo_states.OPEN_NOT_SNOOZED)} '
                        'AND created_at>=? AND NOT EXISTS (SELECT 1 FROM task_links l WHERE l.suggestion_id=s.id) ORDER BY created_at,id', (since,)):
        if len(out) >= limit:
            break
        found = r['area'] or todo_areas.sources_area(json.loads(r['account_ids'] or '[]'), accounts)
        if area and found == area and not owner_area_open(db, r['id']):
            out.append(r['id'])
    return out


def reserve(db, service, account_id, suggestion_id, at=None):
    """A copy of a to-do on its way (the outbox row, NEW + its uuid), unless the to-do has a task already. Its uuid."""
    key = str(uuid.uuid4())
    return key if link(db, service, account_id, NEW + key, suggestion_id, 'machine', at=at) else None


def pending(db, service, account_id):
    """Copies on their way, oldest first, with what they say: [{external_id, suggestion_id, title, due, due_at}]. One whose
    to-do closed before it went stays unsent."""
    return [dict(r) for r in db.execute('SELECT l.external_id,l.suggestion_id,s.title,s.due,s.due_at,s.area,s.account_ids FROM task_links l JOIN suggestions s '
                                        'ON s.id=l.suggestion_id WHERE l.service=? AND l.account_id=? AND l.unlinked_at IS NULL '
                                        f'AND l.external_id LIKE ? AND s.status IN {todo_states.sql(todo_states.OPEN)} ORDER BY l.created_at',
                                        (service, str(account_id), NEW + '%'))]


def made(db, service, account_id, key, external_id, at=None):
    """A copy got there: its real id replaces its outbox key."""
    db.execute('UPDATE task_links SET external_id=?,updated_at=? WHERE service=? AND account_id=? AND external_id=?',
               (str(external_id), at or now(), service, str(account_id), NEW + key))


def to_push(db, service, account_id, at, since):
    """What a to-do closed or reopened here since `since` (writing there turned on) asks of its task there, once each:
    [(link, 'close' or 'reopen', mark)]. Reopen: open again after The Machine closed it (not a repeating one, which
    moved on). Nothing for what came from there (done or deleted there), and the owner's own task is closed only by their
    own Done or Not needed (theirs, or a connected AI's for them), never by a to-do that closed by itself."""
    out = []
    for r in db.execute('SELECT l.*,s.status,s.closed_decision_id,s.undo_until,e.metadata AS task_meta,d.actor,d.created_at AS decided_at,'
                        '(SELECT max(created_at) FROM decisions WHERE suggestion_id=s.id) AS last_at FROM task_links l '
                        'JOIN suggestions s ON s.id=l.suggestion_id LEFT JOIN decisions d ON d.id=s.closed_decision_id JOIN events e ON e.account_id=l.account_id '
                        'AND e.source_id=?||l.external_id AND e.kind=? AND e.deleted=0 WHERE l.service=? AND l.account_id=? AND l.unlinked_at IS NULL '
                        'AND l.external_id NOT LIKE ?', (SOURCE, kind_of(service), service, str(account_id), NEW + '%')):
        meta, pushed = json.loads(r['task_meta'] or '{}'), (r['pushed'] or '').partition('@')[0]
        if r['status'] in todo_states.CLOSED:
            decided = str(r['closed_decision_id'] or r['status'])
            mark = 'close:' + decided
            if decided.startswith(('task-done:', 'task-deleted:')) or pushed == mark or meta.get('done') or str(r['decided_at'] or '') < since:
                continue
            if r['origin'] != 'machine' and not (r['actor'] == 'owner' or str(r['actor'] or '').startswith('ai:')):
                continue
            if meta.get('recurring') and (r['undo_until'] or '') > at:
                continue  # its Undo first: a repeating task moved on can't be taken back
            out.append((dict(r), 'close', mark))
        elif pushed.startswith('close:') and not meta.get('recurring') and str(r['last_at'] or '') >= since:
            out.append((dict(r), 'reopen', 'open:' + pushed[len('close:'):]))
    return out


def previous(store, service, account_id):
    """({key: its event's metadata}, {key: link}) of an account's tasks: stable keys and remote references, never what
    a task says. Read through the store's message protection."""
    with store.connect() as db:
        events = {r['source_id'][len(SOURCE):]: json.loads(r['metadata'] or '{}') for r in db.execute(
            'SELECT source_id,metadata FROM events WHERE account_id=? AND kind=? AND deleted=0', (account_id, kind_of(service)))}
        return events, linked(db, service, account_id)


def imported(store, service, account_id):
    """How many of the owner's tasks a first import tied to to-dos, or None while an open one still waits for its to-do
    (machine/app/task_sync.py adopt_tasks)."""
    with store.connect() as db:
        for row in db.execute("SELECT e.metadata FROM events e WHERE e.account_id=? AND e.kind=? AND e.deleted=0 "
                              "AND NOT EXISTS (SELECT 1 FROM task_links l "
                              "WHERE l.service=? AND l.account_id=e.account_id AND e.source_id=?||l.external_id)",
                              (account_id, kind_of(service), service, SOURCE)):
            meta = json.loads(row['metadata'] or '{}')  # sealed on a protected Machine: decided here, not in SQL
            if not meta.get('machine') and not meta.get('done'):
                return None
        return db.execute("SELECT count(*) FROM task_links WHERE service=? AND account_id=? AND origin='owner'",
                          (service, account_id)).fetchone()[0]


def outgoing(db, config, account, since, at, blocked, writable):
    """One write pass of a task app connection (connectors/<app>.write), inside the caller's transaction: copies
    reserved for new to-dos (to_copy, only from the area's oldest connection of that app with Can do things on, and not
    while its list for copies is blocked), the copies on their way, and the closes and reopens (to_push) of tasks
    still writable(meta); a tie whose task is not writable any more ends. Returns (news, [(link, meta, ask, mark)])."""
    import abilities  # noqa: PLC0415 - abilities imports this module
    service, mine, area = account['service'], account['id'], todo_areas.area_of_account(account)
    first = next((a for a in config.get('accounts', []) if a.get('service') == service
                  and abilities.actions_on(a) and todo_areas.area_of_account(a) == area), None)
    if (first or {}).get('id') == mine and not blocked:
        copy_since = (dt.datetime.fromisoformat(since) - dt.timedelta(days=COPY_DAYS)).isoformat()
        for sid in to_copy(db, area, config.get('accounts', []), copy_since):
            reserve(db, service, mine, sid, at=at)
    news, accounts = [], config.get('accounts', [])
    for row in [] if blocked else pending(db, service, mine)[:COPY_MAX]:
        if (row['area'] or todo_areas.sources_area(json.loads(row['account_ids'] or '[]'), accounts)) == area:
            news.append(row)
        else:  # moved to another area before its copy went: it never goes here
            unlink(db, service, mine, row['external_id'], at=at)
    pushes = []
    for row, ask, done in to_push(db, service, mine, at, since):
        meta = json.loads(row['task_meta'] or '{}')
        if writable(meta):
            pushes.append((row, meta, ask, done))
        else:
            unlink(db, service, mine, row['external_id'], at=at)  # its list is shared or gone: never written to
    return news, pushes


def mark(db, service, account_id, external_id, pushed, at=None):
    """What was done there for this tie (to_push's mark), and when."""
    at = at or now()
    db.execute('UPDATE task_links SET pushed=?,updated_at=? WHERE service=? AND account_id=? AND external_id=?',
               (f'{pushed}@{at}', at, service, str(account_id), str(external_id)))


def pushed_of(link):
    """(mark, when) of what The Machine last did there for a tie: ('', '') when nothing."""
    mark, _, at = str(link['pushed'] or '').partition('@')
    return mark, at
