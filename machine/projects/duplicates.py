"""Board project identity: suggest from links, join only on the owner's decision, and keep enough to undo."""
import collections
import json

from machine.people import crm
from machine.graph import core as graph
from machine.projects import next as project_next
from machine.owner_error import OwnerError

RESULTS = 6
STAGE = ('stage', 'stage_by', 'stage_at', 'stage_reason', 'stage_event_id')
STEP = ('next_step', 'next_step_event_id', 'next_step_at', 'next_review_why')


def _meetings(db, rows):
    out, seen = collections.defaultdict(set), {}
    for e in rows:
        if e['id'] not in seen:
            seen[e['id']] = project_next.meeting_key(db, e, json.loads(e['metadata']))
        out[e['pid']].add(seen[e['id']])
    return out


def _from_ids(db, ids):
    args = (json.dumps(ids),)
    weight = dict(db.execute("SELECT g.node_id,count(*) FROM json_each(?) j CROSS JOIN graph_events g ON g.event_id=j.value "
                             "WHERE g.probable=0 GROUP BY g.node_id", args))
    meetings = _meetings(db, db.execute(
        'SELECT 0 pid,e.* FROM json_each(?) j CROSS JOIN events e ON e.id=j.value WHERE e.deleted=0 AND e.kind IN (SELECT value FROM json_each(?))',
        (*args, json.dumps(project_next.MEETINGS + project_next.NOTES))))
    return weight, meetings[0]


def _keys(db, projects, organizations, meetings=None, fresh=False):
    ids = json.dumps(list(projects))
    aliases = crm.aliases(db)
    keys = {pid: {('org', aliases.get('org:' + key, 'org:' + key)[4:])} if (key := organizations.get(pid)) else set() for pid in projects}
    for r in db.execute("""WITH picked AS (SELECT value pid FROM json_each(?)),
                          people AS (
                           SELECT p.pid,l.a person FROM picked p CROSS JOIN graph_links l ON l.b='project:'||p.pid AND l.kind='project'
                           UNION SELECT p.pid,m.node_id FROM picked p CROSS JOIN project_people m ON m.project_id=p.pid
                          )
                          SELECT p.pid,n.id FROM people p CROSS JOIN graph_nodes n ON n.id=p.person
                          WHERE n.kind='person' AND json_extract(n.info,'$.colleague') IS NOT 1""", (ids,)):
        keys[r['pid']].add(('person', r['id']))
    if fresh:  # a board placement may come before the project links have been rebuilt
        for r in db.execute("""SELECT p.value pid,n.id FROM json_each(?) p
                              CROSS JOIN event_projects e ON e.project_id=p.value
                              CROSS JOIN graph_events g ON g.event_id=e.event_id AND g.probable=0
                              CROSS JOIN graph_nodes n ON n.id=g.node_id
                              WHERE n.kind='person' AND json_extract(n.info,'$.colleague') IS NOT 1""", (ids,)):
            keys[r['pid']].add(('person', r['id']))
    if meetings is None:
        meetings = _meetings(db, db.execute(project_next.LINKED + """
            SELECT l.pid,e.* FROM linked l CROSS JOIN events e ON e.id=l.event_id
            WHERE e.deleted=0 AND e.kind IN (SELECT value FROM json_each(?))""", (ids, json.dumps(project_next.MEETINGS + project_next.NOTES))))
    for pid, meetings_ in meetings.items():
        keys[pid].update(('meeting', m) for m in meetings_)
    return keys


def candidates(db, board, row, ids, org=None):
    """Return open candidates on the target board, including just-labeled evidence before the next graph build."""
    rows = {p['id']: p for p in db.execute('SELECT * FROM projects WHERE board_id=? AND closed_at IS NULL AND outcome IS NULL',
                                         (board,)) if not row or p['id'] != row['id']}
    weight, meetings = _from_ids(db, ids)
    if row:
        old = [e['id'] for e in graph.project_events(db, row['id'], 60)]
        weight, meetings = _from_ids(db, list(dict.fromkeys(ids + old)))
    key = org or (row['org'] if row else None) or graph.org_from_people(db, weight)
    if not rows:
        return [], key
    outside = {r[0] for r in db.execute("SELECT id FROM graph_nodes WHERE id IN (SELECT key FROM json_each(?)) "
                                       "AND kind='person' AND json_extract(info,'$.colleague') IS NOT 1", (json.dumps(weight),))}
    want = {('person', n) for n in outside} | {('meeting', n) for n in meetings}
    if key:
        want.add(('org', crm.canonical_key(db, key)))
    cache = {}
    orgs = {pid: p['org'] or (graph.infer_org(db, pid, cache) if not p['org_by'] else None) for pid, p in rows.items()}
    keys = _keys(db, rows, orgs, fresh=True)
    apart = decisions(db) if row else set()
    return [{'id': f'project:{pid}', 'name': rows[pid]['name']} for pid in keys if keys[pid] & want and
            (not row or _pair(f"project:{row['id']}", f'project:{pid}') not in apart)][:RESULTS], key


def _pair(a, b):
    return tuple(sorted((a, b)))


def decisions(db):
    return {(r[0], r[1]) for r in db.execute("SELECT a,b FROM graph_merges WHERE a>='project:' AND a<'project;'")}


def offers(db, projects, organizations, activity):
    live = {p['id']: p for p in projects if not p['outcome']}
    groups, offered = collections.defaultdict(list), {}
    if len(live) < 2:
        return offered
    apart = decisions(db)
    meetings = {pid: activity[pid]['meetings'] for pid in live if 'meetings' in activity.get(pid, {})}
    for pid, keys in _keys(db, live, organizations, meetings).items():
        p = live[pid]
        for key in sorted(keys, key=lambda k: k[0]):
            peers = groups[p['board_id'], key]
            other = next((v for v in peers if _pair(f'project:{v}', f'project:{pid}') not in apart), None)
            if other is not None:
                offered.setdefault(pid, {'id': f'project:{other}', 'name': live[other]['name']})
            peers.append(pid)
    return offered


def remember(db, a, b, same, now, why=None, undo=None):
    graph.project_pair_word(db, a, b, same, now, why, undo)


def decide(db, a, b, same, now):
    left, right = graph.project_row(db, a), graph.project_row(db, b)
    if a == b or any(p['closed_at'] or p['outcome'] for p in (left, right)) or not left['board_id'] or left['board_id'] != right['board_id']:
        raise OwnerError('Pick two open projects on the same board')
    if not same:
        remember(db, a, b, False, now)
        return {'kept': True}
    board = db.execute('SELECT * FROM boards WHERE id=?', (left['board_id'],)).fetchone()
    stages = graph.stage_names(board)
    rank = lambda p: (p['stage_by'] == 'owner', stages.index(p['stage']) if p['stage'] in stages and p['stage'] != graph.STALLED else -1,
                      p['stage_at'] or '')
    old, keep = left['id'], right['id']
    changes = {}
    if rank(left) > rank(right):
        changes.update((c, left[c]) for c in STAGE)
    def step_rank(p):
        at = project_next.watermark(db, p)
        return (bool(at), graph.parse_time(at) if at else None, p['next_step_event_id'] or 0)

    if step_rank(left) > step_rank(right):
        changes.update((c, left[c]) for c in STEP)
    if not right['org_by'] or (left['org_by'] == 'owner' and right['org_by'] != 'owner'):
        changes.update(org=left['org'] or right['org'], org_by=left['org_by'] or right['org_by'])
    if any((p['visibility'] or board['visibility']) in ('only_you', 'people') for p in (left, right)):
        changes['visibility'] = 'only_you'
    events = [r[0] for r in db.execute("SELECT event_id FROM event_projects WHERE project_id=? "
                                      "UNION SELECT event_id FROM graph_events WHERE node_id=? AND probable=0 "
                                      "EXCEPT SELECT event_id FROM event_projects WHERE project_id=?", (old, a, keep))]
    people = [r[0] for r in db.execute("SELECT node_id FROM project_people WHERE project_id=? "
                                      "UNION SELECT a FROM graph_links WHERE b=? AND kind='project' "
                                      "EXCEPT SELECT node_id FROM project_people WHERE project_id=?", (old, a, keep))]
    card_refs = any(c[1] == 'project_id' for c in db.execute('PRAGMA table_info(suggestions)'))
    cards = [r[0] for r in db.execute(
        'SELECT id FROM suggestions WHERE project_id=? OR (project_id IS NULL AND project=? COLLATE NOCASE)' if card_refs else
        'SELECT id FROM suggestions WHERE project=? COLLATE NOCASE', (old, left['name']) if card_refs else (left['name'],))]
    moves = [r[0] for r in db.execute('SELECT id FROM project_moves WHERE project_id=?', (old,))]
    related = dict(events=events, people=people, cards=cards, moves=moves)
    # Keep private goes along too: what the owner kept from their team stays kept
    kept_private = {r[0] for r in db.execute('SELECT node_id FROM share_private WHERE node_id IN (?,?)', (a, b))} if graph._table(db, 'share_private') else set()
    private = a in kept_private and b not in kept_private
    if private:
        from machine.shared_graph import core as shared_graph  # noqa: PLC0415 - it imports the boards, which import this
        shared_graph.keep_private(db, b)
    graph.project_pair_links(db, left, right, related, now)
    project_next.update(db, keep, changes, now, 'owner')
    project_next.update(db, old, {'closed_at': now, 'merged_into': keep})
    remember(db, a, b, True, now, undo={'old': old, 'keep': keep, 'fields': {k: right[k] for k in changes},
                                       'after': changes, 'private': private, **related})
    return {'node_id': b, 'undo': a}


def undo(db, node, now):
    row = db.execute('SELECT a,b,project_undo,created_at FROM graph_merges WHERE (a=? OR b=?) AND same=1 AND project_undo IS NOT NULL '
                     'ORDER BY created_at DESC LIMIT 1', (node, node)).fetchone()
    if not row:
        raise OwnerError('That merge is no longer available')
    saved = json.loads(row['project_undo'])
    left, right = [graph.project_row(db, f"project:{saved[k]}") for k in ('old', 'keep')]
    if left['merged_into'] != right['id'] or right['merged_into']:
        raise OwnerError('Undo the newer merge first')
    project_next.update(db, right['id'], {k: v for k, v in saved['fields'].items() if right[k] == saved['after'][k]}, now, 'owner')
    if saved.get('private'):
        from machine.shared_graph import core as shared_graph  # noqa: PLC0415
        shared_graph.keep_private(db, f"project:{right['id']}", False)
    graph.project_pair_links(db, right, left, saved, row['created_at'], undo=True)
    project_next.update(db, left['id'], {'closed_at': None, 'merged_into': None})
    remember(db, row['a'], row['b'], None, now)
    return {'undone': True}
