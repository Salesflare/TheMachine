"""What the dashboard's requests work out from the sharing tables, kept between requests until one of those tables
changes (machine/stamps.py): the Fleet marks, the hash index and the sharing rules (shared_graph.Scope)."""
import copy
import datetime as dt
import json
import sqlite3

from machine.graph import core as graph
from machine import stamps
from machine.shared_graph.private import conversation_of, thread_of
from machine.fleet import network_crypto as nc
import timeutil


# What sharing works out from on a person's page and the to-do list, kept between requests (machine/stamps.py):
# its tables carry change counters, so a kept answer is worked out again after any change to them
WATCHED = ('share_private', 'share_rules', 'share_threads', 'graph_nodes', 'projects', 'boards', 'board_suggestions', 'event_projects',
           'graph_events', 'slack_members', 'identity_names', 'team_records', 'team_sources', 'graph_merges', 'forgotten_people')

# What a Scope is made from (besides the time and the Slack checkpoints, read again for each request: renewed). graph_who:
# graph_nodes without what each graph build rewrites (strength, profile, live: stamps.GRAPH_WHO), which a Scope never reads
SCOPE_TABLES = ('share_private', 'share_rules', 'share_threads', 'graph_who', 'projects', 'boards', 'board_suggestions',
                'event_projects', 'graph_events', 'slack_members', 'identity_names',
                'graph_merges', 'forgotten_people')  # these two: whose addresses someone kept private has who is not in the Graph (private.left_the_graph)
KEPT = stamps.Kept(16, word=True)  # what the dashboard's requests work out from the sharing tables (WATCHED), by stamp

# What's shared for one Work Fleet (SharedGraph.graph_overview) reads every message of the Fleet's accounts and judges
# each (seconds on a big mailbox, on each open of the Fleet tab). Kept while nothing it reads changed: the tables of the
# sharing rules (SCOPE_TABLES), the messages as it reads them (events_shared: stamps.EVENTS_SHARED), the threads still
# in the hold, the Slack conversations shared with another company, and whether the first share went. By Fleet and by
# everything the rules are made for (accounts, the company's domains, the owner's addresses, who is private). At most
# four kept, each with lists of shared_graph.LISTED threads at most.
OVERVIEW_TABLES = SCOPE_TABLES + ('events_shared',)
OVERVIEWS = stamps.Kept(4)


def overview(db, fleet, scope, started, make, at):
    """make() (the overview of this Fleet's scope: a renewed Scope, current to the second), or the one kept from a
    request that read the same; each caller gets its own copy to change. at: stamps.stamp of OVERVIEW_TABLES, read
    before the scope was made, so a change meanwhile is never kept as older than it is."""
    key = ('overview', fleet, frozenset(scope.accounts), frozenset(scope.internal), frozenset(scope.mine),
           frozenset(scope.private), bool(started))
    at = None if at is None else (at, frozenset(scope.fresh), frozenset(scope.slack_connect))
    return copy.deepcopy(OVERVIEWS.get(key, at, make))


def fleet_marks(db, fleets):
    """graph.fleet_marks: the Fleet members kept until the graph's people or the directory change (a pass over every
    person's addresses, asked on each person's page and graph list), the people found on the Network read each time (a
    setting and a table of their own; who in the graph has their addresses kept with the people). Its marks are shared
    by every caller: copy them before changing them."""
    at = stamps.stamp(db, ('graph_who',))
    members = KEPT.get(('marks', json.dumps(fleets, sort_keys=True, default=str)), at, lambda: graph.fleet_marks(db, fleets, network=False))
    # who in the graph has the addresses and numbers found on the Network: two passes over every person (some 90 ms on
    # a big graph, on each person's page, the Graph tab and its search), kept until the graph's people change
    return graph.network_marks(db, members, fleets, people=lambda addresses, numbers: KEPT.get(
        ('network people', tuple(addresses), tuple(numbers)), at, lambda: graph.people_by_email(db, addresses) + graph.people_by_phone(db, numbers)))


# The hashes of the last index made, {keys: {address or domain: its hash per key}}: an address hashes the same each time,
# so the next index (after any change to the graph's people, every few minutes) hashes only the new ones, not every
# address again (some 60k HMACs on a big graph: most of a person page's first open after a change)
_HASHED = {}


_RECORDS = {}  # {the database: {rowid: (a mark of the row as stored, fleet, member, kind, the record, its picture's key)}}, of the last ask


def team_records(db):
    """{'items': {kind: [(fleet, member, record)]}, 'pictures': {'png': {picture key: its row}, 'by_d': {domain hash: picture
    key}}} of what teammates shared of people, organizations and projects, kept until a record changes. Then only the
    changed ones are opened: a teammate's news is a few records, and opening them all took half a second for 15,000. The
    pictures themselves stay in the database (logos.photo reads the one asked for)."""
    from machine.shared_graph import logos  # noqa: PLC0415 - it imports this

    def build():
        path = next((r[2] for r in db.execute('PRAGMA database_list') if r[1] == 'main'), '')
        before = _RECORDS.get(path) or {}
        cursor = db.cursor()
        cursor.row_factory = None  # as stored: nothing sealed is opened
        marks = {r[0]: hash(r[1:]) for r in cursor.execute(
            "SELECT rowid,fleet,member,kind,body FROM team_records WHERE kind IN ('person','org','project') ORDER BY rowid")}
        now = {i: before[i] for i, mark in marks.items() if i in before and before[i][0] == mark}
        for r in db.execute('SELECT rowid i,fleet,member,kind,body FROM team_records WHERE rowid IN (SELECT value FROM json_each(?))',
                            (json.dumps([i for i in marks if i not in now]),)):
            record = json.loads(r['body'])
            picture = logos.picture_key(record) if r['kind'] != 'project' else None
            now[r['i']] = (marks[r['i']], r['fleet'], r['member'], r['kind'], logos.without_picture(record), picture)
        if path:
            _RECORDS.clear()
            _RECORDS[path] = now
        items, png, by_d = {'person': [], 'org': [], 'project': []}, {}, {}
        for i in marks:
            if i in now:
                _, fleet, member, kind, record, picture = now[i]
                items[kind].append((fleet, member, record))
                if picture:
                    png[picture] = i
                    for h in (record.get('d') or ()) if picture == record.get('logo_key') else ():
                        by_d.setdefault(h, picture)
        return {'items': items, 'pictures': {'png': png, 'by_d': by_d}}
    return KEPT.get(('team_records',), stamps.stamp(db, ('team_records',)), build)


_WHO = {}  # {the database: {rowid: (a mark of the row as stored, *what who gives)}}, of the last ask


def who(db):
    """[(a mark, id, kind, name, addresses, organization, domain, own life, who set its side)] of the graph's people and
    organizations: what the sharing rules (shared_graph.Scope) and the hash index are made from, kept until who one of
    them is changes. Then only the changed rows are opened: one new address made the next person's page open everyone
    again, twice. addresses: a person's, in small letters; name: an organization's. Not to be changed."""
    def build():
        path = next((r[2] for r in db.execute('PRAGMA database_list') if r[1] == 'main'), '')
        before = _WHO.get(path) or {}
        cursor = db.cursor()
        cursor.row_factory = None  # as stored: nothing sealed is opened
        marks = {r[0]: hash(r[1:]) for r in cursor.execute("SELECT rowid,id,kind,name,info FROM graph_nodes WHERE kind IN ('person','org')")}
        now = {i: before[i] for i, mark in marks.items() if i in before and before[i][0] == mark}
        for r in db.execute('SELECT rowid i,id,kind,name,info FROM graph_nodes WHERE rowid IN (SELECT value FROM json_each(?))',
                            (json.dumps([i for i in marks if i not in now]),)):
            info = json.loads(r['info'] or '{}')
            if r['kind'] == 'org':
                now[r['i']] = (marks[r['i']], r['id'], 'org', r['name'], (), None, info.get('domain'), False, None)
                continue
            mails = tuple(dict.fromkeys(i[6:].lower() for i in [r['id'], *info.get('identifiers', [])] if str(i).startswith('email:')))
            now[r['i']] = (marks[r['i']], r['id'], 'person', None, mails, info.get('org'), None, graph.own_life(info), info.get('side_by'))
        if path:
            _WHO.clear()
            _WHO[path] = now
        return [now[i] for i in marks if i in now]
    return KEPT.get(('who',), stamps.stamp(db, ('graph_who',)), build)


def hash_index(db, keys, keyed):
    """{hash: local node id} for these graph keys (SharedGraph.hash_index; keyed: shared_graph.keyed)."""
    keys = tuple(keys)
    index, before, hashed, raw = {}, _HASHED.get(keys) or {}, {}, [nc.unb64(key, 32) if isinstance(key, str) else key for key in keys]
    for _, node, kind, _, mails, _, domain, _, _ in who(db):
        values = ['email:' + a for a in mails] if kind == 'person' else ['domain:' + domain] if domain else []
        for v in values:
            if v not in hashed:
                hashed[v] = before.get(v) or tuple(keyed(key, v) for key in raw)
        for i in range(len(keys)):
            for v in values:
                index.setdefault(hashed[v][i], node)
    _HASHED.clear()  # only the latest keys: a key changed or dropped takes its hashes along
    _HASHED[keys] = hashed
    return index


_RECORD_KEYS = {}  # {graph secret: {node id: the hash its record goes by}}, of the last ask: a node hashes the same each time


def record_keys(db, secret, keyed):
    """{node id: the hash its record is published by} (share_out's key) for the whole graph, kept until its nodes change;
    then only the new ones are hashed. Not to be changed."""
    def build():
        before, raw = _RECORD_KEYS.get(secret) or {}, nc.unb64(secret, 32) if isinstance(secret, str) else secret
        found = {r[0]: before.get(r[0]) or keyed(raw, 'record|' + r[0]) for r in db.execute('SELECT id FROM graph_nodes')}
        _RECORD_KEYS.clear()
        _RECORD_KEYS[secret] = found
        return found
    return KEPT.get(('record_keys', secret), stamps.stamp(db, ('graph_who',)), build)


def renewed(scope, db, memo, hold, private=None):
    """A copy of this shared_graph.Scope for another request on its connection: what depends on the time (the hold on threads the
    review just called) and the Slack conversations (from the sync checkpoints, which change all the time) read again,
    and the parts worked out on demand left to work out again. memo: {thread: automated} shared by the scopes of
    one read-only request (automated_only); private: {unit: its answers}, the same for private_among."""
    out = copy.copy(scope)
    out._db, out._automated, out._team_items, out._private_events, out._items_asked = db, None, None, None, frozenset()
    out._automated_memo = memo
    out._private_found, out._private_memo = {}, private  # read from the messages, which change all the time
    out._signals = {}  # the messages themselves too (Scope.signals)
    out.hold = (timeutil.clock() - dt.timedelta(seconds=hold)).isoformat(timespec='seconds')
    out.fresh = {r[0] for r in db.execute('SELECT thread FROM share_threads WHERE hand IS NULL AND sorted_at>?', (out.hold,))}
    out._slack_load(db)
    return out


def slack_places(db, accounts):
    """(outside, connect, email, inside) of the Slack on these connections: the members outside the company's own Slack
    (another company's member or a guest) and those inside it, as users.info said (slack_members); the conversations
    shared with another company (Slack Connect, marked when the conversations are listed); each member's email."""
    outside, inside, connect, email = set(), set(), set(), {}
    try:
        for user, out in db.execute('SELECT user_id,outside FROM slack_members'):
            (outside if out else inside).add(user)
        email = {r[0][6:]: str(r[1]).lower() for r in db.execute(
            "SELECT identifier,email FROM identity_names WHERE identifier LIKE 'slack:%' AND email LIKE '%@%'")}
        for (state,) in db.execute('SELECT state FROM checkpoints WHERE account_id IN (SELECT value FROM json_each(?))',
                                   (json.dumps(sorted(accounts)),)):
            try:
                channels = (json.loads(state or '{}') or {}).get('channels') or []
            except (ValueError, AttributeError):
                continue
            connect |= {str(c.get('id')) for c in channels if isinstance(c, dict) and c.get('external')}
    except sqlite3.OperationalError:
        pass  # no Slack read yet
    return outside, connect, email, inside


_THREADS = {}  # {(the database, the accounts): {message id: (a mark of it as stored, its thread, its conversation)}}, of each one's last ask


def threads(db, accounts, since):
    """[(message id, thread_of, conversation_of)] of the accounts' messages since then, oldest first. A message is opened
    once, until what is stored of it changes; only those of the last ask are remembered."""
    path = next((r[2] for r in db.execute('PRAGMA database_list') if r[1] == 'main'), '')
    key = (path, tuple(accounts))
    before = _THREADS.get(key) or {}
    cursor = db.cursor()
    cursor.row_factory = None  # as stored: nothing sealed is opened
    marks = {r[0]: hash(r[1:]) for r in cursor.execute(
        'SELECT id,kind,metadata FROM events WHERE deleted=0 AND history=0 AND occurred_at>=? AND account_id IN (SELECT value FROM json_each(?)) '
        'ORDER BY occurred_at', (since, json.dumps(accounts)))}
    now = {i: before[i] for i, mark in marks.items() if i in before and before[i][0] == mark}
    for r in db.execute('SELECT id,kind,metadata FROM events WHERE id IN (SELECT value FROM json_each(?))', (json.dumps([i for i in marks if i not in now]),)):
        metadata = json.loads(r['metadata'] or '{}')
        now[r['id']] = (marks[r['id']], thread_of(r['kind'], metadata, r['id']), conversation_of(r['kind'], metadata))
    if path:
        if len(_THREADS) > 7 and key not in _THREADS:
            _THREADS.clear()
        _THREADS[key] = now
    return [(i, *now[i][1:]) for i in marks if i in now]
