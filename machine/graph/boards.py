"""The Projects board view (graph.boards): every board with its stages and projects, read in a few queries.

It used to ask per project for its open to-dos, its messages (how long the other side hasn't answered), its owner
and its moves: some 2,400 queries for 600 projects on each Graph tab open. Those come in one query each now, for
all projects at once; what a tile says is the same."""
import json

from machine.graph import core as graph
from machine.graph import board_reviews as graph_board_reviews
from machine import timeutil
from machine.projects import duplicates as project_duplicates
from machine.projects import next as project_next
from machine import stamps

ORG_TABLES = ('graph_nodes', 'org_profiles', 'org_edits', 'org_aliases')  # what graph.project_org reads
ORGS = stamps.Kept(2, word='project_orgs')  # {organization key: its tile view}, until one of ORG_TABLES changes

_ASCII_LOWER = str.maketrans('ABCDEFGHIJKLMNOPQRSTUVWXYZ', 'abcdefghijklmnopqrstuvwxyz')


def _nocase(text):
    """SQLite's COLLATE NOCASE: only A to Z fold."""
    return str(text).translate(_ASCII_LOWER)


def _todos(db, projects):
    """{project node: [(id, title)], newest first}: the open to-dos on each project, by its name or (none named or
    picked by hand) one of its signals on it (graph.PROJECT_CARDS, for all projects at once)."""
    statuses, by = json.dumps(list(graph.OPEN_CARD)), graph._has_column(db, 'suggestions', 'project_by')
    rows = db.execute('SELECT id,title,project FROM suggestions WHERE status IN (SELECT value FROM json_each(?)) ORDER BY created_at DESC',
                      (statuses,)).fetchall()
    linked = {}
    # CROSS JOIN keeps the order: each open to-do's signals, then their graph rows by graph_events_event. Left to
    # itself SQLite built a temporary index over all of graph_events on every Graph load (50 ms on a big graph, now 3).
    # The + keeps it there: with a list of node ids it may look up each signal under every project instead (1.1 s for 1,320).
    for r in db.execute("SELECT DISTINCT s.id,g.node_id FROM suggestions s CROSS JOIN json_each(s.event_ids) j CROSS JOIN graph_events g ON g.event_id=j.value "
                        "WHERE s.status IN (SELECT value FROM json_each(?)) AND (s.project IS NULL OR s.project='') AND g.probable=0 "
                        "AND +g.node_id IN (SELECT value FROM json_each(?))" + (' AND s.project_by IS NULL' if by else ''),
                        (statuses, json.dumps(list(projects)))):
        linked.setdefault(r['node_id'], set()).add(r['id'])
    named, place = {}, {r['id']: (i, r['title']) for i, r in enumerate(rows)}
    for r in rows:
        if r['project'] is not None:
            named.setdefault(_nocase(r['project']), set()).add(r['id'])
    return {node: [(i, place[i][1]) for i in sorted((named.get(_nocase(name), set()) | linked.get(node, set())) & place.keys(), key=lambda i: place[i][0])]
            for node, name in projects.items()}


def _owners(db, nodes):
    """{node: {'owner', 'owner_name'}} for the records someone in the owner's Work Fleet owns (graph.owner_of)."""
    return {r['id']: {'owner': r['owner'], 'owner_name': r['name']} for r in db.execute(
        "SELECT id,json_extract(info,'$.owner') owner,json_extract(info,'$.owner_name') name FROM graph_nodes "
        "WHERE id IN (SELECT value FROM json_each(?))", (json.dumps(nodes),)) if r['owner']}


def _orgs(db, keys):
    """{key: graph.project_org} for these organization keys: each Graph load looked up all of them again (some 550
    organizations, 28 ms), kept now until an organization, its profile, the owner's edits or its websites change."""
    return ORGS.get(keys, stamps.stamp(db, ORG_TABLES), lambda: {k: graph.project_org(db, k) for k in keys})


def latest_project_events(db, pids, until):
    """{project id: (event id, occurred_at)}: each project's latest message up to until, as project_events(db, pid, 1,
    until) finds it, for many projects in one query (a board's last contact on every tile)."""
    pids = [int(p) for p in pids]
    out = {}
    for r in db.execute("SELECT x.pid,e.id,e.occurred_at FROM (SELECT project_id pid,event_id FROM event_projects WHERE project_id IN (SELECT value FROM json_each(?)) "
                        "UNION SELECT CAST(substr(node_id,9) AS INTEGER),event_id FROM graph_events WHERE node_id IN (SELECT value FROM json_each(?)) AND probable=0) x "
                        "JOIN events e ON e.id=x.event_id WHERE e.deleted=0 AND e.occurred_at<=? ORDER BY e.occurred_at",
                        (json.dumps(pids), json.dumps(['project:' + str(p) for p in pids]), until)):
        out[r['pid']] = (r['id'], r['occurred_at'])
    return out


def project_org(db, key):
    """A project's organization for its page, row and tile: {id, name, domain, logo}; None when there is none."""
    if not key:
        return None
    from machine.people import crm
    key = crm.canonical_key(db, key)
    if key.startswith('named:'):
        row = db.execute("SELECT name FROM graph_nodes WHERE id=? AND kind='org'", ('org:' + key,)).fetchone()
        return {'id': 'org:' + key, 'name': row['name'], 'domain': None, 'logo': None} if row else None
    card = graph.org_card(db, key)
    return {'id': card['node_id'], 'name': card['name'], 'domain': key, 'logo': card['logo']}


def org_keys(db, node_id):
    """The project keys that point at an organization: its own, and those of the websites and organizations folded into it."""
    from machine.people import crm
    node_id = crm.canonical(db, str(node_id or ''))
    return [k for k in (graph.org_key(i) for i in [node_id, *(a for a, t in crm.aliases(db).items() if t == node_id)]) if k]


def org_projects(db, node_id, limit=30):
    """An organization's projects for its page: open ones first (the latest moved first), each with its board and stage."""
    keys = graph.org_keys(db, node_id)
    if not keys:
        return []
    rows = db.execute("SELECT p.id,p.name,p.stage,p.outcome,p.closed_at,p.org_by,b.name board FROM projects p LEFT JOIN boards b ON b.id=p.board_id "
                      "WHERE p.merged_into IS NULL AND p.org IN (SELECT value FROM json_each(?)) ORDER BY p.closed_at IS NOT NULL,p.outcome IS NOT NULL,"
                      "coalesce(p.stage_at,p.created_at) DESC,p.id DESC LIMIT ?", (json.dumps(keys), limit)).fetchall()
    return [{'id': 'project:' + str(r['id']), 'name': r['name'], 'board': r['board'], 'stage': r['stage'] if r['board'] else None,
             'open': not r['closed_at'] and not r['outcome'], **({'outcome': r['outcome']} if r['outcome'] else {}),
             **({'archived': True} if r['closed_at'] else {})} for r in rows]


def boards_brief(db, limit=150):
    """The boards and where each project on them stands, for a review to move them: [{board, stages, projects}]."""
    out = []
    for b in db.execute('SELECT * FROM boards ORDER BY id'):
        rows = db.execute('SELECT name,stage FROM projects WHERE board_id=? AND closed_at IS NULL ORDER BY coalesce(stage_at,created_at) DESC LIMIT ?',
                          (b['id'], limit)).fetchall()
        out.append({'board': b['name'], 'stages': graph.stage_names(b), 'projects': {r['name']: r['stage'] for r in rows},
                    **({'about': b['about']} if b['about'] else {})})
        done_when = {r['name']: r['condition'] for r in db.execute(  # each one's success condition (machine/projects/success.py)
            "SELECT p.name,s.condition FROM project_success s JOIN projects p ON p.id=s.project_id WHERE p.board_id=? AND p.closed_at IS NULL "
            "AND s.condition IS NOT NULL LIMIT ?", (b['id'], limit)) if r['condition'] and r['name'] in out[-1]['projects']}
        if done_when:
            out[-1]['done_when'] = done_when
    return out


def waiting_ids(db, now):
    """The open projects on a board, outside Stalled, whose other side hasn't answered the owner for STUCK_DAYS or
    more: the ones a board counts as "with no reply in 10+ days" (boards: stuck), for the No reply filter."""
    from machine.projects import next as project_next
    found = set()
    signals = project_next.activity(db, [r[0] for r in db.execute('SELECT id FROM projects WHERE board_id IS NOT NULL AND closed_at IS NULL')], now)
    for b in db.execute('SELECT * FROM boards').fetchall():
        names = graph.stage_names(b)
        for p in db.execute('SELECT id,stage FROM projects WHERE board_id=? AND closed_at IS NULL', (b['id'],)).fetchall():
            stage = p['stage'] if p['stage'] in names else names[0]
            since = None if stage == graph.STALLED else project_next.waiting(signals.get(p['id'], {}))
            if since and timeutil.days_since(since, now) >= graph.STUCK_DAYS:
                found.add('project:' + str(p['id']))
    return found


def owner_of(db, node_id):
    """{'owner', 'owner_name'} when someone in the owner's Work Fleet owns the record, else {}."""
    return _owners(db, [node_id]).get(node_id, {})


def project_moves(db, node_id, limit=8):
    """A project's board, stage and its latest moves (newest first), for its page."""
    row = db.execute('SELECT p.*,b.name board,b.visibility board_visibility FROM projects p LEFT JOIN boards b ON b.id=p.board_id WHERE p.id=?',
                     (str(node_id).split(':', 1)[1],)).fetchone()
    if not row or not row['board_id']:
        return None
    moves = [dict(r) for r in db.execute('SELECT stage,reason,event_id,source,at FROM project_moves WHERE project_id=? ORDER BY at DESC,id DESC LIMIT ?',
                                         (row['id'], limit))]
    board = db.execute('SELECT * FROM boards WHERE id=?', (row['board_id'],)).fetchone()
    from machine.projects import success as project_success  # done when, its proof, and what stands in its way
    success = project_success.view(db, row['id'], row['stage'], [s['name'] for s in json.loads(board['stages'])], row['stage_by'], row['outcome'])
    from machine.projects.next import displayed
    return {'board': row['board'], 'stage': row['stage'], 'next': displayed(db, row)[0], 'moves': moves, 'visibility': row['visibility'],
            'board_visibility': row['board_visibility'] or 'team', 'stages': graph.stage_names(board), **({'success': success} if success else {})}


def boards(db, now):
    """graph.boards: every board with its stages and projects, for the Projects board view."""
    out, org_cache, dates = [], {}, {}
    today = graph.parse_time(now)
    boards_rows = db.execute('SELECT * FROM boards ORDER BY is_default DESC,id').fetchall()
    projects = {b['id']: db.execute('SELECT p.*,e.occurred_at legacy_step_at FROM projects p LEFT JOIN events e ON e.id=p.next_step_event_id '
                                    'WHERE p.board_id=? AND p.closed_at IS NULL ORDER BY coalesce(p.stage_at,p.created_at) DESC',
                                    (b['id'],)).fetchall() for b in boards_rows}
    every = {'project:' + str(p['id']): p for rows in projects.values() for p in rows}
    nodes = list(every)
    todos, owners = _todos(db, {n: p['name'] for n, p in every.items()}), _owners(db, nodes)
    moved = {r[0] for r in db.execute('SELECT project_id FROM project_moves WHERE project_id IN (SELECT value FROM json_each(?)) '
                                      'GROUP BY project_id HAVING count(*)>1', (json.dumps([p['id'] for p in every.values()]),))}
    # each project's organization: the one set, or what fill_orgs will set
    org_keys = {node: p['org'] or (graph.infer_org(db, p['id'], org_cache) if not p['org_by'] else None) for node, p in every.items()}
    orgs = _orgs(db, frozenset(k for k in org_keys.values() if k))
    activity = project_next.activity(db, [p['id'] for p in every.values()], now, identity=True)
    duplicates = project_duplicates.offers(db, every.values(), {p['id']: org_keys[n] for n, p in every.items()}, activity)
    for b in boards_rows:
        names, items = graph.stage_names(b), []
        for p in projects[b['id']]:
            node = 'project:' + str(p['id'])
            org = orgs.get(org_keys[node])
            signals = activity.get(p['id'], {})
            step, next_source = project_next.displayed(db, p, signals, dates=dates)
            mine_since = project_next.waiting(signals)
            since = graph.parse_time(p['stage_at'] or p['created_at'])
            last = signals.get('last')
            found = todos[node]
            card = found[0] if found else None
            items.append({'id': node, 'name': p['name'], 'stage': p['stage'] if p['stage'] in names else names[0], 'reason': p['stage_reason'],
                          'by': p['stage_by'], **graph_board_reviews.sort_view(db, p), 'at': p['stage_at'], 'since': p['stage_at'] or p['created_at'], 'event_id': p['stage_event_id'], 'next': step, 'next_event_id': next_source,
                          'first': p['id'] not in moved, 'days': timeutil.days_since(since, now), 'closed': bool(p['closed_at']),
                          'visibility': p['visibility'], 'no_reply_days': timeutil.days_since(mine_since, now) if mine_since else None,
                          'org': {**org, 'node_id': org['id']} if org else None, 'card': {'id': card[0], 'title': card[1]} if card else None,
                          'todos': len(found),
                          **({'same': duplicates[p['id']]} if p['id'] in duplicates else {}),
                          **({'last_at': last[1], 'last_event_id': last[0]} if last else {}),
                          **({'value': p['value']} if p['value'] is not None else {}), **({'close_date': p['close_date']} if p['close_date'] else {}),
                          **({'outcome': p['outcome']} if p['outcome'] else {}), **owners.get(node, {})})
        out.append({'id': b['id'], 'name': b['name'], 'about': b['about'], 'side': bool(b['side']), 'visibility': b['visibility'] or 'team',
                    'stages': json.loads(b['stages']) + ([{'name': graph.STALLED, 'side': True}] if b['side'] else []), 'projects': items,
                    'stuck': sum(1 for i in items if (i['no_reply_days'] or 0) >= graph.STUCK_DAYS and i['stage'] != graph.STALLED),
                    'sorting': sum(1 for i in items if i['sorting']), 'default': bool(b['is_default']), 'maybes': graph_board_reviews.board_maybes(db, b['id'])})
        out[-1]['backfill'] = graph_board_reviews.backfill_view(db, b['id'], now, out[-1]['maybes'])
    return out


def board_list(db):
    """Every board without its projects, in the same order as boards(): what a picker or a filter shows. deal: a project
    on it has a value or an expected close date."""
    return [{'id': b['id'], 'name': b['name'], 'side': bool(b['side']), 'visibility': b['visibility'] or 'team', 'default': bool(b['is_default']),
             'stages': json.loads(b['stages']) + ([{'name': graph.STALLED, 'side': True}] if b['side'] else []), 'deal': bool(b['deal'])} for b in db.execute(
                 'SELECT *,EXISTS(SELECT 1 FROM projects p WHERE p.board_id=boards.id AND p.closed_at IS NULL AND (p.value IS NOT NULL OR p.close_date IS NOT NULL '
                 "AND p.close_date<>'')) deal FROM boards ORDER BY is_default DESC,id")]


def project_names(db):
    """The open projects by name, for the board editor's picker."""
    return [{'id': 'project:' + str(r['id']), 'name': r['name'], 'board_id': r['board_id']} for r in db.execute(
        'SELECT id,name,board_id FROM projects WHERE closed_at IS NULL ORDER BY name COLLATE NOCASE LIMIT 2000')]


def person_names(db):
    """The closest people by name, for the project dialog's picker and Same person."""
    return [{'id': r['id'], 'name': r['name']} for r in db.execute(
        "SELECT id,name FROM graph_nodes WHERE kind='person' AND name<>'' ORDER BY strength DESC LIMIT 1500")]
