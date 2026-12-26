"""The installed skills a connected AI may read, as tool results or MCP prompts."""
import json

from machine import ai_access
from machine.graph import core as graph
from machine.knowledge import core as knowledge
from machine import security_levels
from machine.skills import core as skills
from machine.export.knowledge import scrub, skill_slug
from machine.store.facts import suggestion_scope


def _area(db, row, accounts, sides, allowed, fleets, projects, boards, held):
    """Every side the skill rests on, or None when its evidence must stay on the Machine."""
    if row['input_event_ids'] is None:
        return None
    events = set(json.loads(row['input_event_ids']))
    tasks = set(json.loads(row['source_task_ids'] or '[]'))
    if row['task']:
        tasks.add(row['task'])
    areas = set()
    if len(tasks) > skills.MAX_SOURCE_EVENTS:
        return None
    if row['origin'] == 'shared':
        kind = fleets.get(row['fleet'], row['fleet'])
        if kind in ('work', 'family'):
            areas.add('work' if kind == 'work' else 'personal')
        elif kind != 'friends':
            return None
    for task in tasks:
        todo = db.execute('SELECT * FROM suggestions WHERE id=?', (task,)).fetchone()
        if not todo:
            return None
        project_id = todo['project_id'] if 'project_id' in todo.keys() else None
        follow_up = db.execute('SELECT project_id,board_id FROM follow_up_cards WHERE suggestion_id=?', (task,)).fetchone()
        if ((project_id is not None and project_id not in projects)
                or (follow_up and (follow_up['project_id'] not in projects or follow_up['board_id'] not in boards))
                or (todo['project'] and project_id is None and not follow_up)):
            return None  # a display name no longer proves which project or board supplied the text
        ids = json.loads(todo['event_ids'])
        if not ids:
            return None
        events.update(ids)
        if len(events) > skills.MAX_SOURCE_EVENTS:
            return None
        areas.add(suggestion_scope(todo['account_ids'], accounts, todo['area']))
    if len(events) > skills.MAX_SOURCE_EVENTS or knowledge.private_gone(db, events):
        return None
    live = db.execute('SELECT id,kind,metadata,account_id,side FROM events WHERE deleted=0 AND id IN (SELECT value FROM json_each(?))',
                      (json.dumps(sorted(events)),)).fetchall()
    if len(live) != len(events):
        return None
    for event in live:
        account_id = event['account_id']
        if account_id not in allowed or held(event):
            return None
        # A card's label can't move its sources. Keep both the account's current side and the event's stored side.
        for side in (sides[account_id], event['side']):
            if side:
                areas.add(side)
        if not (sides[account_id] or event['side']):
            areas.update(('work', 'personal'))
    return areas


def _source(row):
    if row['imported']:
        return 'imported'
    if row['origin'] == 'mine':
        return 'owner' if row['body_by'] == 'owner' else 'proposed'
    return row['origin']


def visible(db, accounts, allowed, want, *, skill_id=None, prompt=None):
    """One read path for both MCP surfaces. No skill text or caller-supplied name goes into Activity."""
    rows = skills.active(db)
    if not rows:
        return []
    sides = {a['id']: graph.account_side(a) for a in accounts}
    hidden = graph.hidden_project_ids(db)
    projects = {r[0] for r in db.execute('SELECT id FROM projects')} - hidden
    boards = graph.team_board_ids(db) | {None}  # a follow-up may belong to an unboarded project
    fleets = {f.get('id') or f['kind']: f['kind'] for f in security_levels.directory(db) if f.get('kind')}
    held = knowledge.held_check(db, want)
    visible_rows = []
    for row in rows:
        if skill_id is not None and row['id'] != skill_id:
            continue
        key = skill_slug(row)
        if prompt is not None and key != prompt:
            continue
        areas = _area(db, row, accounts, sides, allowed, fleets, projects, boards, held)
        if areas is None or (want and areas != {want}):
            continue
        source = _source(row)
        mark = lambda value: ai_access.untrusted(value, source) if source != 'owner' else value  # noqa: E731
        item = {'id': row['id'], 'prompt': key, 'name': mark(scrub(row['name'])), 'description': mark(scrub(row['description'])),
                'area': next(iter(areas)) if len(areas) == 1 else 'both', 'source': source}
        if skill_id is not None or prompt is not None:
            item['body'] = mark(scrub(row['body']))
        visible_rows.append(item)
    return visible_rows
