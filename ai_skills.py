"""The installed skills a connected AI may read, as tool results or MCP prompts."""
import json

import ai_access
import graph
import knowledge
import security_levels
import skills
from machine.export.knowledge import scrub, skill_slug
from machine.store.facts import suggestion_scope


def _tasks(db, row):
    """The to-dos behind the current skill, including the notes an approved skill collected."""
    tasks = {row['task'], *json.loads(row['source_task_ids'] or '[]')}
    for note in db.execute("SELECT DISTINCT f.suggestion_id FROM skill_clusters c JOIN json_each(c.fact_ids) j "
                           "JOIN facts f ON f.id=j.value WHERE c.skill_id=? AND c.status='done'", (row['id'],)):
        tasks.add(note['suggestion_id'])
    return tasks - {None, ''}


def _area(db, row, tasks, accounts, fleets, hidden_projects, held):
    """The skill's set of sides (empty: unplaced, both needed); None when it must stay on the Machine."""
    if not tasks and row['origin'] == 'learned':
        return None  # older automatic skills did not keep their to-do; cannot tell what was private
    areas = set()
    if row['origin'] == 'shared':
        kind = fleets.get(row['fleet'], row['fleet'])
        if kind in ('work', 'family'):
            areas.add('work' if kind == 'work' else 'personal')
    for task in tasks:
        todo = db.execute('SELECT project,account_ids,area,event_ids FROM suggestions WHERE id=?', (task,)).fetchone()
        if not todo:
            return None  # a missing source is not permission
        project = graph.card_project_view(db, todo['project'])
        if project and int(project['node_id'][8:]) in hidden_projects:
            return None
        events = db.execute('SELECT id,kind,metadata FROM events WHERE id IN (SELECT value FROM json_each(?))',
                            (todo['event_ids'] or '[]',)).fetchall()
        if any(held(e) for e in events):
            return None
        ids = json.loads(todo['account_ids'] or '[]')
        if not todo['area'] and not any(a['id'] in ids for a in accounts):
            areas.update(('work', 'personal'))
        else:
            areas.add(suggestion_scope(ids, accounts, todo['area']))
    return areas


def _source(row, tasks):
    if row['imported']:
        return 'imported'
    if row['origin'] == 'mine':
        return 'proposed' if tasks else 'owner'
    return row['origin']


def visible(db, accounts, want, *, skill_id=None, prompt=None):
    """One read path for both MCP surfaces. No skill text or caller-supplied name goes into Activity."""
    rows = skills.active(db)
    if not rows:
        return []
    projects = graph.hidden_project_ids(db)
    private_names = {r['name'].casefold() for r in db.execute(
        "SELECT name FROM projects WHERE id IN (SELECT value FROM json_each(?)) "
        "UNION SELECT name FROM boards WHERE visibility IN ('only_you','people')", (json.dumps(sorted(projects)),))}
    fleets = {f.get('id') or f['kind']: f['kind'] for f in security_levels.directory(db) if f.get('kind')}
    held = knowledge.held_check(db, want)
    visible_rows = []
    for row in rows:
        if (skill_id is not None and row['id'] != skill_id) or row['name'].casefold() in private_names:
            continue
        key = skill_slug(row)
        if prompt is not None and key != prompt:
            continue
        tasks = _tasks(db, row)
        areas = _area(db, row, tasks, accounts, fleets, projects, held)
        if areas is None or (want and areas != {want}):
            continue
        source = _source(row, tasks)
        mark = lambda value: ai_access.untrusted(value, source) if source != 'owner' else value  # noqa: E731
        item = {'id': row['id'], 'prompt': key, 'name': mark(scrub(row['name'])), 'description': mark(scrub(row['description'])),
                'area': next(iter(areas)) if len(areas) == 1 else 'both', 'source': source}
        if skill_id is not None or prompt is not None:
            item['body'] = mark(scrub(row['body']))
        visible_rows.append(item)
    return visible_rows
