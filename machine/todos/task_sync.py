"""Task apps (Todoist, TickTick, Microsoft To Do and Google Tasks): which task there is which to-do here.

One row of task_links ties a task in a task app to a to-do, for one connected account of that app:

    service        the app ('todoist', 'ticktick', 'ms_todo' or 'google_tasks')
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
    pushed_on      the version of the task's event read just before that write, when it showed The Machine's own
                   earlier date write there (stale): that reading is never the owner's move
    unlinked_at    set when the tie ended: the task was deleted there, or the to-do went and the owner's task stays

A task never gets a second to-do: of_task finds the link, also an ended one, and a task The Machine made is never the
owner's. The rows hold ids and fingerprints only, never what a task says: that is in its events (connectors/<app>.py).

What surfaces (surfaces): an open task that is due today or was due in the last OVERDUE_DAYS days, or that was added in
the last RECENT_DAYS days. The rest of the backlog stays context: its events are kept for search and the Graph, and no
to-do is made from them. A backlog task that comes due later surfaces then.

The Machine's side (to_copy, to_move, to_push; connectors/<app>.py sends them): every task-app connection that may
write (copiers: its Can do things is on) gets its own copy of each open to-do, once ever per connection; one that
already has a task there (the owner's own, or a copy ended there) gets none. A connection turned on later fills in
for the to-dos already copied elsewhere, COPY_MAX a pass. Copies go to two projects or lists of The Machine's own
(PLACES): Personal ones to "Personal - The Machine", the rest, every company and any whose area is unsure, to "Work -
The Machine". They are its own by the ids in the connection's checkpoint (adopt), so the owner may rename them freely.
A copy whose to-do later turns out to be, or is moved to, the other side moves there (to_move, in each app); one the
owner moved elsewhere stays. A copy's title follows its to-do's (to_retitle), unless the
owner changed it there since it was last followed: then theirs comes here. A to-do closed here, done or Not needed, closes its task in every app (Undo here opens
them again); one taken back by an Undo of its add closes them too, and their ties end. One closed from a task app (done or deleted there) closes the tasks in the other apps the same way,
never again in the app it came from, so it never comes back as a second decision. A repeating task waits for the
Undo: closing it moves it on. Only decisions made since writing there was on count. Every open to-do the owner sees
as open gets a copy (listed: Later and waiting ones too). A snoozed or waiting copy, or one held for notification,
stays open and moves to that date (to_push 'park', 'back'). Otherwise, a to-do that looks done is ticked off there
until it doesn't, which closes nothing here. Each app's connector turns these into its commands.

on_page: what the Tasks browser extension (extension/tasks/) shows on a task app's page for its task ids: the to-do a
task is tied to, or Hand to The Machine for an open task of the owner's own with none yet."""
import datetime as dt
import hashlib
import json
import re
import uuid

from machine import services as service_registry, todo_states
from machine.timeutil import WORK_HOURS, hour_minute, local_tz, now
from machine import todo_areas

SERVICES = service_registry.of(flag='both')  # the task apps: Work and Personal alike (machine/services.py, its one list)
EXTENSION_SERVICES = tuple(service for service in SERVICES if service != 'ticktick')
DISPLAY_NAMES = {s: service_registry.SERVICES[s]['name'] for s in SERVICES}
IMPORTS = ('ms_todo', 'google_tasks')  # apps whose first sync brings in every open task (migrate_until), not only those that surface
ORIGINS = ('owner', 'machine')
RECENT_DAYS = 7     # a task added this recently surfaces, with or without a due date
OVERDUE_DAYS = 14   # one due longer ago than this is backlog: context only
ADOPT_MAX = 25      # owner tasks made into to-dos per pass: a first sync with many due tasks fills in over a few passes
COPY_MAX = 25       # copies of to-dos made (or moved) there per pass: a first pass with many open to-dos fills in over a few
NEW = 'new:'
LOOKS_DONE = 'away:done'  # to_push's mark for a copy ticked off because its open to-do looks done (an 'away:' close: never an answer)
TAKEN_BACK = 'close:taken-back'  # to_push's mark for a copy whose to-do an Undo of its add took back
PLACES = {'work': 'Work - The Machine', 'personal': 'Personal - The Machine'}  # the names its own projects or lists get
FORMER = 'The Machine'  # the one project or list from before: renamed to the Work one, keeping its id and tasks


def for_you():
    """SQL for the ids of the to-dos in For you: open and awake, and neither waiting on others nor looking done
    (machine.cards: the rule the badge, digest and pushes use, as the dashboard's waitsOnOthers and looksDone). A copy
    whose to-do leaves For you moves to the day it comes back (to_push 'park')."""
    from machine.cards import NOT_FOR_OWNER_SQL  # noqa: PLC0415 - machine.cards' imports reach this module
    return f'(SELECT id FROM suggestions WHERE status IN {todo_states.sql(todo_states.OPEN_NOT_SNOOZED)} AND NOT {NOT_FOR_OWNER_SQL})'


def listed():
    """SQL for the ids of the to-dos the owner sees as open: For you, Later (snoozed) and waiting on others, not one
    that looks done (the dashboard lists that one under Done). Each gets a copy; one out of For you is dated for when
    it is back (to_push 'park'), and a copy whose to-do looks done is ticked off there until it doesn't (to_push)."""
    from machine.cards import LOOKS_DONE_SQL  # noqa: PLC0415 - machine.cards' imports reach this module
    return (f'(SELECT id FROM suggestions WHERE status IN {todo_states.sql(todo_states.OPEN)} '
            f"AND NOT (status<>'{todo_states.SNOOZED}' AND {LOOKS_DONE_SQL}))")


def ensure(db):
    db.execute('''CREATE TABLE IF NOT EXISTS task_links(
        service TEXT NOT NULL, account_id TEXT NOT NULL, external_id TEXT NOT NULL, list_id TEXT,
        suggestion_id TEXT NOT NULL, origin TEXT NOT NULL,
        remote_version TEXT, created_at TEXT NOT NULL, updated_at TEXT NOT NULL, unlinked_at TEXT,
        PRIMARY KEY(service, account_id, external_id))''')
    db.execute('CREATE INDEX IF NOT EXISTS task_links_card ON task_links(suggestion_id)')
    columns = {r[1] for r in db.execute('PRAGMA table_info(task_links)')}
    if 'pushed' not in columns:
        db.execute('ALTER TABLE task_links ADD COLUMN pushed TEXT')
    if 'pushed_on' not in columns:
        db.execute('ALTER TABLE task_links ADD COLUMN pushed_on INTEGER')


def kind_of(service):
    """The event kind a task app's tasks come in as ('todoist.task'), each with source id SOURCE + its id."""
    return service + '.task'


SOURCE = 'task:'


def version_of(title, meta):
    """A task's fingerprint as it matters here, field by field, as stored text: its title (hashed, never its words),
    due day and time, whether it is done, how often it was done (a repeating task's done moves its date on, so its
    count is the sign), its list. Changes are acted on by field (changed)."""
    return json.dumps({'title': title_print(title), 'due': meta.get('due') or '',
                       'due_at': meta.get('due_at') or '', 'done': bool(meta.get('done')),
                       'count': int(meta.get('completions') or 0), 'list': str(meta.get('project_id') or '')},
                      sort_keys=True, separators=(',', ':'))


def title_print(title):
    """A task title's fingerprint (version_of): hashed, never its words."""
    return hashlib.sha256(str(title or '').encode()).hexdigest()[:16]


def _due_time(value):
    """An explicitly timed date, interpreting a floating time in the owner's zone."""
    value = str(value or '')
    if len(value) <= 10:
        return None
    try:
        when = dt.datetime.fromisoformat(value)
    except ValueError:
        return None
    return when if when.tzinfo else when.replace(tzinfo=local_tz())


def _due_minute(when):
    return when.astimezone(dt.timezone.utc).isoformat(timespec='minutes')


def _same_due(a, b):
    """Compare dates the way task apps carry them. A midnight wrapper can carry a calendar day; a real time
    is compared to minute precision, whatever zone or offset it was written in."""
    if a == b:
        return True
    a_time, b_time = _due_time(a), _due_time(b)
    if a_time and b_time:
        return _due_minute(a_time) == _due_minute(b_time)
    day, when = (b, a_time) if a_time else (a, b_time)
    return bool(when and any(t.time() == dt.time.min and t.date().isoformat() == day
                             for t in (when, when.astimezone(local_tz()))))


def due_moment(meta):
    """(due day, due_at) for a to-do from a task's due date: its time, when it has one, as a moment in UTC (a floating
    time is the owner's own time zone). For a timed date, the day is the owner's local day."""
    when = _due_time(meta.get('due_at'))
    if when:
        return when.astimezone(local_tz()).date().isoformat(), _due_minute(when)
    return meta.get('due') or None, None


def same_moment(a, b):
    """Whether two ISO times are the same moment, whatever offset each is written in."""
    try:
        return dt.datetime.fromisoformat(str(a)) == dt.datetime.fromisoformat(str(b))
    except ValueError:
        return False


def changed(before, after):
    """The fields that differ between two version_of texts; every field when there was none before."""
    try:
        old = json.loads(before) if before else {}
    except ValueError:
        old = {}
    new = json.loads(after)
    fields = {k for k in new if old.get(k) != new[k]}
    if old and fields & {'due', 'due_at'} and _same_due(old.get('due_at') or old.get('due') or '', new['due_at'] or new['due']):
        fields -= {'due', 'due_at'}
    return fields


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


def migrate_ticktic(db, account, key, remote, event_id):
    """Adopt the link used by the old connector, or the to-do that already used the signal as evidence."""
    db.execute("UPDATE OR IGNORE task_links SET service='ticktick',external_id=? WHERE service='ticktic' AND account_id=? "
               "AND external_id IN (?,?)", (key, account, key, remote))
    if not of_task(db, 'ticktick', account, key):
        row = db.execute('SELECT s.id FROM suggestions s JOIN json_each(s.event_ids) e WHERE e.value=? '
                         'ORDER BY s.created_at,s.id LIMIT 1', (event_id,)).fetchone()
        if row:
            link(db, 'ticktick', account, key, row['id'], 'owner')


def of_card(db, suggestion_id):
    """The tasks a to-do is tied to now, as dicts."""
    return [dict(r) for r in db.execute('SELECT * FROM task_links WHERE suggestion_id=? AND unlinked_at IS NULL ORDER BY created_at',
                                        (str(suggestion_id),))]


def made_copies(db, suggestion_id):
    """The copies made there of a to-do (not those still on their way), as dicts: what an Undo of its add keeps
    (keep_copies) when the to-do goes, so to_push closes them there."""
    return [dict(r) for r in db.execute("SELECT * FROM task_links WHERE suggestion_id=? AND origin='machine' AND unlinked_at IS NULL "
                                        'AND external_id NOT LIKE ?', (str(suggestion_id), NEW + '%'))]


def keep_copies(db, rows):
    """Puts back made_copies' rows after a deletion took them with their to-do."""
    db.executemany('INSERT OR IGNORE INTO task_links(service,account_id,external_id,list_id,suggestion_id,origin,remote_version,'
                   'created_at,updated_at,unlinked_at,pushed) VALUES(?,?,?,?,?,?,?,?,?,?,?)',
                   [(r['service'], r['account_id'], r['external_id'], r['list_id'], r['suggestion_id'], r['origin'], r['remote_version'],
                     r['created_at'], r['updated_at'], r['unlinked_at'], r['pushed']) for r in rows])


def linked(db, service, account_id):
    """{external id: link} of an account's tasks tied now."""
    return {r['external_id']: dict(r) for r in db.execute('SELECT * FROM task_links WHERE service=? AND account_id=? AND unlinked_at IS NULL',
                                                          (service, str(account_id)))}


def open_links(db, service, account_id):
    """The task and list ids of the account's open to-dos, for a lightweight completion check."""
    return dict(db.execute('SELECT l.external_id,l.list_id FROM task_links l JOIN suggestions s ON s.id=l.suggestion_id '
                           'WHERE l.service=? AND l.account_id=? AND l.unlinked_at IS NULL AND l.list_id IS NOT NULL '
                           'AND s.status IN ' + todo_states.sql(todo_states.OPEN), (service, account_id)))


def card_for(db, service, external_id):
    """The to-do a task is tied to now (any account of that app), or None: what a button on the task app's page opens."""
    row = db.execute('SELECT suggestion_id FROM task_links WHERE service=? AND external_id=? AND unlinked_at IS NULL ORDER BY created_at LIMIT 1',
                     (service, str(external_id))).fetchone()
    return row[0] if row else None


PAGE_IDS_MAX = 100  # task ids one look from a task app's page asks about
# Apps whose page may show another id than the task's key: its id now after a move between lists (remote_id), or the
# one in its web address (source_url). Their tasks' events are read for it, newest first, at most SCAN_MAX.
ALIASED = ('ms_todo', 'google_tasks')
SCAN_MAX = 5000


def _page_ids(meta):
    """The ids a task app's page may show for a task besides its key."""
    out = {str(meta.get('remote_id') or '')}
    url = str(meta.get('source_url') or '')
    if '/task/' in url:
        out.add(url.split('/task/', 1)[1].split('?')[0].split('#')[0].strip('/'))
    return out - {''}


def on_page(db, service, account_ids, ids):
    """What a task app's page (the Tasks browser extension, extension/tasks/) may show for each of these task ids, from
    the events of these accounts: {id: {'card': to-do id}} for a task tied to a to-do; {id: {'hand': event row}} for an
    open task of the owner's own with no to-do yet (never one The Machine made, a done one, or one whose tie ended);
    nothing for any other id. Reads ids and metadata, never what a task says."""
    ids = list(dict.fromkeys(str(i) for i in ids))[:PAGE_IDS_MAX]
    accounts = [str(a) for a in account_ids]
    if not ids or not accounts or service not in SERVICES:
        return {}
    within = json.dumps(accounts)
    rows = {r['source_id'][len(SOURCE):]: r for r in db.execute(
        'SELECT id,account_id,source_id,kind,title,metadata FROM events WHERE deleted=0 AND kind=? AND account_id IN (SELECT value FROM json_each(?)) '
        'AND source_id IN (SELECT value FROM json_each(?))', (kind_of(service), within, json.dumps([SOURCE + i for i in ids])))}
    found = {i: rows[i] for i in ids if i in rows}
    if service in ALIASED and len(found) < len(ids):
        for row in db.execute('SELECT id,account_id,source_id,kind,title,metadata FROM events WHERE deleted=0 AND kind=? AND account_id IN (SELECT value FROM json_each(?)) '
                              'ORDER BY id DESC LIMIT ?', (kind_of(service), within, SCAN_MAX)):
            for alias in _page_ids(json.loads(row['metadata'] or '{}')) & (set(ids) - set(found)):
                found[alias] = row
    out = {}
    for page_id, row in found.items():
        tie = of_task(db, service, row['account_id'], row['source_id'][len(SOURCE):])
        meta = json.loads(row['metadata'] or '{}')
        if tie and not tie['unlinked_at']:
            out[page_id] = {'card': tie['suggestion_id']}
        elif not tie and meta.get('from_me') and not meta.get('machine') and not meta.get('done') and str(row['title'] or '').strip():
            out[page_id] = {'hand': row}
    return out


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

def place_of(name):
    """Which of The Machine's own projects or lists a name says it is: 'work', 'personal', 'former' (FORMER), or None.
    Only adopt goes by it, once."""
    name = ' '.join(str(name or '').split())
    return next((side for side, own in PLACES.items() if own == name), None) or ('former' if name == FORMER else None)


def adopt(state, keys, named):
    """{id: 'work' or 'personal'} of The Machine's own projects or lists: the ids in its checkpoint (state; keys: {side:
    its key there}), whatever they are called later, so a renamed one keeps its copies and is never renamed back. A name
    counts only once, on the first pass (named: {id: place_of its name} of the owner's private ones): one with a side's
    name (PLACES) is taken as it, and the one from before (FORMER) as Work, renamed once (state['rename'])."""
    if not state.get('adopted'):
        for side, key in keys.items():
            found = [i for i, n in named.items() if n == side or (side, n) == ('work', 'former')]
            if found and not state.get(key):
                state[key] = sorted(found, key=lambda i: named[i] == 'former')[0]
        if state.get(keys['work']) and named.get(state[keys['work']]) == 'former':
            state['rename'] = state[keys['work']]
        state['adopted'] = True
    return {state[key]: side for side, key in keys.items() if state.get(key)}


def area_of(db, todo, accounts):
    """A to-do's area when it is known for sure, else None: pinned, or every account it came in on is in it
    (todo_areas.sources_area); one the owner added that waits to be placed (owner_area_open) is unsure. todo: its row
    (id, area, account_ids)."""
    from machine.store.decisions import owner_area_open  # noqa: PLC0415 - the store imports this module
    if owner_area_open(db, todo['id']):
        return None
    return todo['area'] or todo_areas.sources_area(json.loads(todo['account_ids'] or '[]'), accounts)


def side_of(area):
    """The Machine's project or list a to-do of this area goes to (PLACES): Personal, else Work (unsure ones too)."""
    return 'personal' if area == todo_areas.PERSONAL else 'work'


def copiers(accounts):
    """The task-app connections (their ids) that get a copy of every open to-do, across every task app: each whose Can
    do things is on."""
    from machine import abilities  # noqa: PLC0415 - abilities imports this module
    return [str(a['id']) for a in accounts or () if a.get('service') in SERVICES and abilities.actions_on(a)]


def to_copy(db, account_id, accounts, limit=COPY_MAX):
    """Open to-dos (listed: For you, Later and waiting) with no task on this connection yet, when it copies (copiers):
    the ones to copy there, oldest first. Every one, also from before the connection or already copied to another app: limit keeps a
    pass small."""
    if str(account_id) not in copiers(accounts):
        return []
    return [r[0] for r in db.execute(f'SELECT id FROM suggestions s WHERE id IN {listed()} AND NOT EXISTS '
                                     '(SELECT 1 FROM task_links l WHERE l.suggestion_id=s.id AND l.account_id=?) ORDER BY created_at,id LIMIT ?',
                                     (str(account_id), limit))]


def to_move(db, service, account_id, accounts, places, limit=COPY_MAX):
    """Copies The Machine made on this connection that sit in its project or list for the other side: [(link, side)],
    with the to-do's title and due date. places: {project or list id: 'work' or 'personal'} of The Machine's own there.
    A copy the owner moved elsewhere stays, and so do all while this connection doesn't copy (copiers)."""
    out = []
    if str(account_id) not in copiers(accounts):
        return out
    for r in db.execute('SELECT l.*,s.id,s.area,s.account_ids,s.title,s.due,s.due_at,e.metadata AS task_meta FROM task_links l '
                        'JOIN suggestions s ON s.id=l.suggestion_id JOIN events e ON e.account_id=l.account_id AND e.source_id=?||l.external_id '
                        "AND e.kind=? AND e.deleted=0 WHERE l.service=? AND l.account_id=? AND l.origin='machine' AND l.unlinked_at IS NULL "
                        f'AND l.external_id NOT LIKE ? AND s.status IN {todo_states.sql(todo_states.OPEN)} ORDER BY l.created_at',
                        (SOURCE, kind_of(service), service, str(account_id), NEW + '%')):
        if len(out) >= limit:
            break
        where = places.get(str(json.loads(r['task_meta'] or '{}').get('project_id') or ''))
        area = area_of(db, r, accounts)
        if where and where != side_of(area):
            out.append((dict(r), side_of(area)))
    return out


def to_retitle(db, service, account_id, accounts, limit=COPY_MAX):
    """Copies The Machine made on this connection whose open to-do got a new title here: [(link, title)], the title
    to write there. Last change wins: only while the task's title there is still the one last followed (its
    fingerprint in remote_version), so an edit there since wins and comes here instead (Store.follow_tasks). Read
    back, the new title there is the to-do's own already: nothing changes here. None while this connection doesn't
    copy (copiers)."""
    out = []
    if str(account_id) not in copiers(accounts):
        return out
    for r in db.execute('SELECT l.*,s.title,e.title AS task_title,e.metadata AS task_meta FROM task_links l '
                        'JOIN suggestions s ON s.id=l.suggestion_id JOIN events e ON e.account_id=l.account_id AND e.source_id=?||l.external_id '
                        "AND e.kind=? AND e.deleted=0 WHERE l.service=? AND l.account_id=? AND l.origin='machine' AND l.unlinked_at IS NULL "
                        f'AND l.external_id NOT LIKE ? AND s.status IN {todo_states.sql(todo_states.OPEN)} ORDER BY l.created_at',
                        (SOURCE, kind_of(service), service, str(account_id), NEW + '%')):
        if len(out) >= limit:
            break
        title = ' '.join(str(r['title'] or '').split())[:500]
        try:
            followed = (json.loads(r['remote_version'] or '{}') or {}).get('title')
        except ValueError:
            followed = None
        if title and title != ' '.join(str(r['task_title'] or '').split()) and followed == title_print(r['task_title']):
            out.append((dict(r), title))
    return out


def reserve(db, service, account_id, suggestion_id, at=None):
    """A copy of a to-do on its way (the outbox row, NEW + its uuid), unless the to-do has a task already. Its uuid."""
    key = str(uuid.uuid4())
    return key if link(db, service, account_id, NEW + key, suggestion_id, 'machine', at=at) else None


def pending(db, service, account_id, accounts):
    """Copies on their way, oldest first, with what they say and where they go: [{external_id, suggestion_id, title,
    due, due_at, side}] (side_of its area now). One whose to-do closed before it went stays unsent; one whose to-do
    looks done waits until it doesn't (listed)."""
    return [{**dict(r), 'side': side_of(area_of(db, r, accounts))} for r in db.execute(
        'SELECT l.external_id,l.suggestion_id,s.id,s.area,s.account_ids,s.title,s.due,s.due_at FROM task_links l JOIN suggestions s '
        'ON s.id=l.suggestion_id WHERE l.service=? AND l.account_id=? AND l.unlinked_at IS NULL '
        f'AND l.external_id LIKE ? AND s.id IN {listed()} ORDER BY l.created_at', (service, str(account_id), NEW + '%'))]


def made(db, service, account_id, key, external_id, at=None):
    """A copy got there: its real id replaces its outbox key."""
    db.execute('UPDATE task_links SET external_id=?,updated_at=? WHERE service=? AND account_id=? AND external_id=?',
               (str(external_id), at or now(), service, str(account_id), NEW + key))


WAITING = 'waiting'                 # Todoist's label from before on a copy whose to-do waits on others: its section says it now
WAITING_CATEGORY = 'Waiting'        # Microsoft To Do's category for the same
WAITING_LINE = 'Waiting on others'  # Google Tasks' line in its notes for the same
DEADLINE = 'deadline='              # in a mark's added: the Todoist deadline The Machine set ('deadline=2026-12-10')
FRESH_MAX = 25                      # notes read fresh before a move, per pass: the rest wait for the next
NOTE_LABEL = 'Open in The Machine'
LEGACY_NOTE = re.compile(r'^tm:([0-9a-f-]{36})\r?$', re.M)


def copy_note(url, key):
    """Google Tasks notes are plain text. The link's existing card fragment doubles as the recovery key."""
    return f'{NOTE_LABEL}: {url}' if url else f'tm:{key}'


def tidy_note(text, before=(), key=None, url=None):
    """Remove recorded headings from the top and this copy's exact old marker, preserving every other byte."""
    clean = noted(text, [], [line for line in before if not line.startswith(DEADLINE)])
    if key and url:
        line = f'{NOTE_LABEL}: {url}'
        clean = re.sub(r'^tm:' + re.escape(key) + r'(?:\r?\n|$)',
                       (lambda m: '' if line in clean.splitlines() else line + m[0][len(m[0].rstrip('\r\n')):]), clean, flags=re.M)
    return clean


def tidy_copies(store, service, account, state, update):
    """One bounded sweep of existing copies, resumable at the last inspected provider key."""
    if state.get('notes_v2') is True:
        return 0
    with store.connect() as db:
        rows = db.execute('SELECT l.*,e.metadata AS task_meta FROM task_links l JOIN events e '
                          'ON e.account_id=l.account_id AND e.kind=? AND e.source_id=?||l.external_id AND e.deleted=0 '
                          "WHERE l.service=? AND l.account_id=? AND l.origin='machine' AND l.unlinked_at IS NULL "
                          'AND l.external_id>? ORDER BY l.external_id LIMIT ?',
                          (kind_of(service), SOURCE, service, account, state.get('notes_v2') or '', FRESH_MAX)).fetchall()
    writes = 0
    for row in rows:
        done = update(dict(row), json.loads(row['task_meta']))
        if done is None:  # rate budget reached
            return writes
        writes += done
        state['notes_v2'] = row['external_id']
    if len(rows) < FRESH_MAX:
        state['notes_v2'] = True
    return writes


def noted(text, lines, before=()):
    """A copy's description or notes, read fresh and whole, with The Machine's lines on top: `before`, the ones it
    put there last time (written), go first, only while the top lines are exactly those; everything else stays as
    it is, byte for byte (its own line breaks too)."""
    text = str(text or '')
    nl = '\r\n' if '\r\n' in text else '\n'
    rest = text.split(nl) if text else []
    for line in before:
        if not rest or rest[0] != line:
            break
        rest.pop(0)
    return nl.join([*lines, *rest])


def due_line(day, time=None):
    """The to-do's own due date, kept in a copy's notes while the copy's date says when it is back: 'Due 2026-12-10'."""
    return f'Due {day}' + (f' {time[11:16]}' if time else '')


def local_due(due, due_at):
    """(day, local time 'YYYY-MM-DDTHH:MM:SS' or None) of a to-do's due date, as a task app shows it."""
    if due_at:
        try:
            when = dt.datetime.fromisoformat(str(due_at)).astimezone(local_tz())
            return when.date().isoformat(), when.strftime('%Y-%m-%dT%H:%M:%S')
        except ValueError:
            pass
    return (str(due)[:10], None) if due else (None, None)


def landing(until):
    """(day, local time or None) a copy is moved to while its to-do is away until `until`: the day alone when it lands
    at the owner's "Snoozes land at" time, as a snooze of a day or more does."""
    local = dt.datetime.fromisoformat(str(until)).astimezone(local_tz())
    if (local.hour, local.minute) == hour_minute(WORK_HOURS['morning']):
        return local.date().isoformat(), None
    return local.date().isoformat(), local.strftime('%Y-%m-%dT%H:%M:%S')


def away_of(row, at, digest_at='08:30'):
    """When to date an open copy: {'waiting', 'until', 'key'}, or None.
    Snoozed: until its snooze ends. Waiting on others: until it is time to chase them
    (outcome until), else when a waiting to-do comes back by default (wait_until), else 3 days out at the "Snoozes
    land at" time. Otherwise, use a future notification time. key: what the copy was last moved for (to_push's mark)."""
    from machine.cards import snooze_time, waits_on_others  # noqa: PLC0415 - machine.cards' imports reach this module
    if row['status'] == todo_states.SNOOZED:
        return {'waiting': False, 'until': row['snoozed_until'], 'key': 's:' + str(row['snoozed_until'])} if row['snoozed_until'] else None
    if not waits_on_others(dict(row)):
        if (held := row['deliver_after']) and held > at:
            return {'waiting': False, 'until': held, 'key': 'h:' + held}
        return None
    until = str((json.loads(row['outcome'] or '{}') or {}).get('until') or '')
    if until:
        return {'waiting': True, 'until': until, 'key': 'w:' + until}
    from machine.store.cards import wait_until  # noqa: PLC0415 - the store imports this module
    try:
        until = wait_until(row['due'], digest_at, due_at=row['due_at'])
    except ValueError:
        until = snooze_time('3d')
    return {'waiting': True, 'until': until, 'key': 'w:'}  # worked out once: the same while it waits


def to_push(db, service, account_id, at, since, digest_at='08:30'):
    """What a to-do closed or reopened here since `since` (writing there turned on) asks of its task there, once each:
    [(link, ask, mark)]. 'close' and 'reopen': reopen is open again after The Machine closed it (not a repeating one,
    which moved on). Nothing for what came from this app (done or deleted in it): a close from another app goes on to
    this one's tasks. The owner's own task is closed only by their own Done or Not needed (theirs, a connected AI's for
    them, or a task of it ticked off in another app), never by a to-do that closed by itself.
    A snoozed, waiting or held copy stays open: 'park' moves its date (link['away']: away_of), keeping its deadline
    and marking it waiting when it waits on others. 'back' restores its date and marks.
    Each connector adds the day it wrote to the mark
    ('<mark>|<date>|<added>': wrote), so reading that date back is never taken as the owner's move (Store.follow_tasks). A copy closed
    for this before ('away:', by an older version) opens again with it (link['reopen']), once. A copy whose open to-do
    looks done (listed under Done here) is ticked off there ('close', marked LOOKS_DONE, so reading it back closes
    nothing here), and opens again the same way once it doesn't. The owner's own tasks never move for this."""
    from machine.cards import looks_done  # noqa: PLC0415 - machine.cards' imports reach this module
    out = []
    for r in db.execute('SELECT l.*,s.status,s.closed_decision_id,s.undo_until,e.metadata AS task_meta,d.actor,'
                        's.due,s.due_at,s.snoozed_until,s.outcome,s.handled_hint,s.deliver_after,e.body AS task_body,'
                        'd.source AS decided_by,d.created_at AS decided_at,'
                        '(SELECT max(created_at) FROM decisions WHERE suggestion_id=s.id) AS last_at FROM task_links l '
                        'JOIN suggestions s ON s.id=l.suggestion_id LEFT JOIN decisions d ON d.id=s.closed_decision_id JOIN events e ON e.account_id=l.account_id '
                        'AND e.source_id=?||l.external_id AND e.kind=? AND e.deleted=0 WHERE l.service=? AND l.account_id=? AND l.unlinked_at IS NULL '
                        'AND l.external_id NOT LIKE ?', (SOURCE, kind_of(service), service, str(account_id), NEW + '%')):
        meta, pushed = json.loads(r['task_meta'] or '{}'), written(r)[0]
        if r['status'] in todo_states.CLOSED:
            decided = str(r['closed_decision_id'] or r['status'])
            mark = 'close:' + decided
            there = decided.startswith(('task-done:', 'task-deleted:'))  # closed from a task app: decided_by is which
            if there and r['decided_by'] == service or pushed == mark or meta.get('done') or str(r['decided_at'] or '') < since:
                continue
            if r['origin'] != 'machine' and not (r['actor'] == 'owner' or str(r['actor'] or '').startswith('ai:') or decided.startswith('task-done:')):
                continue
            if meta.get('recurring') and (r['undo_until'] or '') > at:
                continue  # its Undo first: a repeating task moved on can't be taken back
            out.append((dict(r), 'close', mark))
        elif r['origin'] == 'machine' and (away := away_of(r, at, digest_at)):
            if pushed != 'park:' + away['key']:
                reopen = bool(meta.get('done')) and pushed.startswith(('away:', 'close:'))
                out.append(({**dict(r), 'away': away, 'reopen': reopen}, 'park', 'park:' + away['key']))
        elif r['origin'] == 'machine' and looks_done(dict(r)):
            if not pushed.startswith(LOOKS_DONE) and not meta.get('done'):  # listed under Done here: ticked off there too
                out.append((dict(r), 'close', f'{LOOKS_DONE}:{at}'))
        elif r['origin'] == 'machine' and pushed.startswith(('away:', 'park:')):
            out.append(({**dict(r), 'reopen': bool(meta.get('done')) and pushed.startswith('away:')}, 'back', 'back:' + at))
        elif pushed.startswith('close:') and not meta.get('recurring') and str(r['last_at'] or '') >= since:
            out.append((dict(r), 'reopen', 'open:' + pushed[len('close:'):]))
    # A copy whose to-do was taken back (an Undo of its add: Store.take_back_owner_card): the to-do is gone, so it
    # closes there once, as a Not needed would; its tie ends once that went (mark)
    for r in db.execute("SELECT l.*,e.metadata AS task_meta,e.body AS task_body FROM task_links l JOIN events e ON e.account_id=l.account_id "
                        'AND e.source_id=?||l.external_id AND e.kind=? AND e.deleted=0 WHERE l.service=? AND l.account_id=? '
                        "AND l.origin='machine' AND l.unlinked_at IS NULL AND l.external_id NOT LIKE ? "
                        'AND NOT EXISTS (SELECT 1 FROM suggestions s WHERE s.id=l.suggestion_id)',
                        (SOURCE, kind_of(service), service, str(account_id), NEW + '%')):
        if json.loads(r['task_meta'] or '{}').get('done'):
            unlink(db, service, account_id, r['external_id'], at=at)  # closed there already
        else:
            out.append((dict(r), 'close', TAKEN_BACK))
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


def mark(db, service, account_id, external_id, pushed, at=None):
    """What was done there for this tie (to_push's mark), and when. pushed_on: the version of the task's event when
    the task as read just before this write showed The Machine's own earlier date there (stale), else none."""
    at = at or now()
    tie = (service, str(account_id), str(external_id))
    before = db.execute('SELECT pushed FROM task_links WHERE service=? AND account_id=? AND external_id=?', tie).fetchone()
    event = db.execute('SELECT version,metadata FROM events WHERE account_id=? AND kind=? AND source_id=?',
                       (str(account_id), kind_of(service), SOURCE + str(external_id))).fetchone()
    echo = before and event and wrote_due({'pushed': before['pushed']}, json.loads(event['metadata'] or '{}'))
    db.execute('UPDATE task_links SET pushed=?,updated_at=?,pushed_on=? WHERE service=? AND account_id=? AND external_id=?',
               (f'{pushed}@{at}', at, event['version'] if echo else None, *tie))
    if pushed.startswith(TAKEN_BACK):  # its to-do is gone: the tie ends with the close
        unlink(db, service, account_id, external_id, at=at)


def notes_wanted(link, ask, waiting_line=False):
    """Whether moving a copy ('park', 'back') touches its notes (or Todoist deadline): the to-do's own due date to keep
    there, a WAITING_LINE (waiting_line: an app that marks waiting in its notes), or what The Machine added before to
    take away. Those notes are read fresh, whole, first."""
    real = local_due(link['due'], link['due_at'])[0]
    day = landing(link['away']['until'])[0] if ask == 'park' else real
    waiting = ask == 'park' and waiting_line and link['away']['waiting']
    return bool(ask == 'park' and real and real != day or waiting or written(link)[2])


def wrote(mark, due, added=()):
    """A 'park' or 'back' mark with what The Machine wrote there: the date the task shows now (its time too, when it
    has one, as the app's own due_of gives it) and what it added (its lines in the notes, a Todoist deadline)."""
    return f"{mark}|{due or ''}|{';'.join(added)}"


def written(link):
    """(mark, the date The Machine wrote, [what it added]) of a tie's last change there (wrote); ('', '', []) when
    nothing, and no date or added for a mark without them."""
    mark = pushed_of(link)[0]
    head, _, rest = mark.partition('|')
    due, _, added = rest.partition('|')
    return head, due, [x for x in added.split(';') if x]


def wrote_due(link, meta):
    """Whether a task's date is the one The Machine last wrote there ('park' or 'back'), to the time when the app
    gives one: its own move read back, never the owner's. Another time on the same day is the owner's."""
    mark, due, _ = written(link)
    return (mark.startswith(('park:', 'back:')) and '|' in pushed_of(link)[0]
            and _same_due(due, meta.get('due_at') or meta.get('due') or ''))


def stale(link, version):
    """Whether a task's event (its version) is the task as read just before The Machine last wrote its date there
    ('park', 'back'), showing the date of its write before that one: its own earlier move read back, never the owner's.
    Each sync reads, then writes: a second write before the first was read back would otherwise read the first one's
    date as the owner's, and the apps would echo the two dates back and forth. An owner's date read then is no echo."""
    return written(link)[0].startswith(('park:', 'back:')) and link['pushed_on'] is not None and link['pushed_on'] == version


def pushed_of(link):
    """(mark, when) of what The Machine last did there for a tie: ('', '') when nothing."""
    mark, _, at = str(link['pushed'] or '').partition('@')
    return mark, at


# ------------------------------------------------------------------------------------------- order and groups

# The groups a copy stands in, top to bottom, with the names Todoist's sections get: in For you ("Needs you"), waiting
# on others, then snoozed. Each app shows them its own way (connectors/<app>.py arrange).
GROUPS = {'needs': 'Needs you', 'waiting': 'Waiting', 'later': 'Later'}
ARRANGE_MAX = 50  # tasks one pass moves or changes to put them in order: the rest the next


def layout(db, service, account_id, places, digest_at='08:30'):
    """The Machine's copies in its own projects or lists, in the dashboard's order: {place id: {group: [{external_id,
    meta}]}} (GROUPS). Needs you as For you lists them (notify.open_order); Waiting and Later by when each is back,
    the date its copy shows (to_push 'park'). A copy whose to-do looks done, is closed, or is done there stands in
    none: it stays where it is. places: {project or list id: side} of The Machine's own there. Ids and metadata only."""
    from machine import notify  # noqa: PLC0415 - notify's imports reach this module
    out = {}
    rows = db.execute(f'SELECT l.external_id,s.id,s.status,s.due,s.due_at,s.created_at,s.snoozed_until,s.outcome,s.handled_hint,s.deliver_after,'
                      f's.id IN {for_you()} AS for_you,e.metadata AS task_meta FROM task_links l JOIN suggestions s ON s.id=l.suggestion_id '
                      'JOIN events e ON e.account_id=l.account_id AND e.source_id=?||l.external_id AND e.kind=? AND e.deleted=0 '
                      "WHERE l.service=? AND l.account_id=? AND l.origin='machine' AND l.unlinked_at IS NULL AND l.external_id NOT LIKE ? "
                      f'AND s.status IN {todo_states.sql(todo_states.OPEN)}', (SOURCE, kind_of(service), service, str(account_id), NEW + '%'))
    stamp = now()
    for r in rows:
        meta = json.loads(r['task_meta'] or '{}')
        place = str(meta.get('project_id') or '')
        if meta.get('done') or place not in places:
            continue
        away = away_of(r, stamp, digest_at)
        if not r['for_you'] and not away:
            continue
        group = ('waiting' if away['waiting'] else 'later') if away else 'needs'
        out.setdefault(place, {}).setdefault(group, []).append({**dict(r), 'meta': meta, 'until': away and away['until']})
    current = dt.datetime.fromisoformat(stamp).astimezone(local_tz())
    for groups in out.values():
        for group, items in groups.items():
            groups[group] = [{'external_id': r['external_id'], 'meta': r['meta']} for r in (
                notify.open_order(items, current) if group == 'needs' else sorted(items, key=lambda r: (str(r['until']), str(r['created_at']), r['id'])))]
    return out


def in_order(groups):
    """A place's copies top to bottom, across its groups: [{external_id, meta}]."""
    return [item for group in GROUPS for item in groups.get(group, ())]


def moves_for(current, wanted):
    """The moves that put `wanted` (keys, top to bottom) in that order, from `current`, the order last written there
    (keys; ones not in it are unknown and moved): [(key, the key it goes after, or None for the top)]. Only those
    whose place differs move; a list already in order gives none."""
    sim = [k for k in current if k in set(wanted)]
    out = []
    for i, key in enumerate(wanted):
        before = wanted[i - 1] if i else None
        at = sim.index(key) if key in sim else -1
        if at >= 0 and (sim[at - 1] if at else None) == before:
            continue
        if at >= 0:
            sim.pop(at)
        sim.insert(sim.index(before) + 1 if before else 0, key)
        out.append((key, before))
    return out
