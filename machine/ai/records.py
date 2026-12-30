"""What a connected AI reads beside the open lists (docs/ai-connections.md, "Settled promises and a person's record"):
promises that are settled, with how, and a person's or organization's kept summary and facts. Also how a connected
AI adds a record with its details and tags. No table of its own.

Nothing here widens what a connection sees. A promise, summary line or fact goes out only in the connection's area,
by the rule every other reader of it follows (machine.app.ai_access.ai_promise_ok, the sides a summary line keeps, facts.area_facts),
and then only when what it rests on may:
- a settled promise says who, what and due only when its own message isn't held back (_held, as a to-do's sources);
- words written from messages (why it is settled, a summary line, a note from the owner's own messages) go out only with
  Messages on, and only when every message they rest on is there and this connection may read it (_evidence);
- nothing kept about a record marked Keep private, or on an Only you project, goes out (_private).
With Messages off that leaves who settled a promise and when, and what the owner wrote in the Graph. Messages on also
adds the ids of the messages behind something, which read_thread opens; their text never goes out here. Text written
from messages, or by an AI, goes inside <untrusted>; the owner's own as it is."""
from __future__ import annotations

import datetime as dt
import json

from machine import ai_access
from machine.learning import ai_learnings
from machine.people import crm_fields
from machine.graph import doc_links
from machine import forgotten_people
from machine.graph import core as graph
from machine.graph import show as graph_show
from machine.learning import history_untie
import i18n
from machine.knowledge import core as knowledge
from machine.people import person_summary
from machine.projects import about as project_about
from machine import todo_states
from machine.store import action_outcomes, decision_rows, graph_promises
from machine.store import facts as fact_store
from machine.store import promises as promise_store
from timeutil import local_day_text, now

# What a connected AI may change in a record's details: never Work or Personal (side), the name, merges or sharing
DETAILS = {'person': ('title', 'location', 'linkedin_url', 'notes'), 'org': tuple(graph.ORG_FIELDS), 'project': ('about',)}
SETTLED_DAYS = 30  # how far back settled promises go
PERSON_SETTLED = 5  # of those, on one record
FACTS = 20  # of one record, the newest
SHOWN = 5  # messages named behind one thing
PEOPLE = 12  # of an organization or project, the closest
PROJECTS = 12  # of a person or organization, the open ones first
MEMBERS = 50  # of an organization, whose messages count as its own
CLOSED = ('kept', 'dropped', 'answered')
OUTCOME = {'kept': 'kept', 'answered': 'kept', 'dropped': 'dropped'}  # as close_promise names them
HISTORY = 'history:'  # facts.source and decision_id of a note from the owner's own messages (facts.history_fact)


def _ids(value):
    try:
        found = json.loads(value or '[]') if isinstance(value, str) else value or []
    except ValueError:
        return []
    return [int(i) for i in found if str(i).isdigit()]


def _messages(db, ids):
    return db.execute('SELECT id,kind,account_id,occurred_at,metadata FROM events WHERE deleted=0 AND id IN (SELECT value FROM json_each(?)) ORDER BY occurred_at',
                      (json.dumps(sorted(ids)),)).fetchall() if ids else []


def _held(db, rules, ids):
    """Why nothing that came with these messages goes out, judged by meaning as a to-do's sources are, or None. One
    kept private stays so when it is gone since."""
    if knowledge.private_gone(db, set(ids)):
        return 'It is kept private.'
    return next((why for why in (rules.hidden(r, by_account=False) for r in _messages(db, ids)) if why), None)


def _evidence(db, rules, ids):
    """The messages some words were written from, as this connection may know them (kind, time and, with Messages on,
    the id), or None when it may not read every one of them: one held back, on another account, or gone; or there is
    none to check."""
    ids = set(ids)
    rows = _messages(db, ids)
    if not ids or len(rows) < len(ids) or _held(db, rules, ids) or any(rules.hidden(r) for r in rows):
        return None
    return [{**({'id': r['id']} if rules.messages and r['kind'] in rules.channels else {}), 'kind': r['kind'], 'at': r['occurred_at']} for r in rows]


def _private(db):
    """The records nothing is told about: kept private by the owner, and projects the team doesn't see, as a result for
    a connected AI has it (result_search._ai_gate)."""
    kept = db.execute("SELECT 1 FROM sqlite_master WHERE name='share_private'").fetchone()
    return {'project:' + str(i) for i in graph.hidden_project_ids(db)} | ({r[0] for r in db.execute('SELECT node_id FROM share_private')} if kept else set())


def _by(actor):
    actor = str(actor or '')
    return 'owner' if actor == decision_rows.OWNER else 'a connected AI' if actor.startswith(decision_rows.AI) else \
        'a teammate' if actor == decision_rows.TEAMMATE else 'The Machine'


def _proof(outcome):
    return [int(x['id']) for x in outcome['links'] if x['kind'] == 'event']


def _closed_here(db, row):
    """How a promise closed on its own (promise_log): (when, who, why(): its words and the messages that showed it)."""
    log = db.execute(f"SELECT at,detail FROM promise_log WHERE promise_id=? AND kind IN ({','.join('?' * len(CLOSED))}) ORDER BY id DESC LIMIT 1",
                     (row['id'], *CLOSED)).fetchone()
    detail = str(log['detail'] or '') if log else ''

    def why():
        how, _, ref = detail.partition(':')
        if how in ('check', 'refund') and ref.isdigit():
            return row['note'], [int(ref)]
        # an outcome of this close only: one kept earlier, then reopened, proves nothing about this one
        return row['note'], [i for o in action_outcomes.of(db, 'promise', row['id']) if log and o['at'] == log['at'] for i in _proof(o)]
    return log['at'] if log else row['updated_at'], _by(decision_rows.OWNER if detail == 'dashboard' else detail), why


def _closed_on_todo(db, row, card):
    """The same for one that had become a to-do: how that to-do closed."""
    d = db.execute('SELECT d.* FROM decisions d JOIN suggestions s ON s.closed_decision_id=d.id WHERE s.id=?', (card['id'],)).fetchone()

    def why():
        try:
            hint = json.loads(card['handled_hint'] or 'null')
        except ValueError:
            hint = None
        if isinstance(hint, dict) and hint.get('reason'):
            return hint['reason'], _ids(hint.get('event_ids'))
        return next(((o['note'], _proof(o)) for o in action_outcomes.of(db, 'todo', card['id'])
                     if d and o['note'] and str(o['id']).endswith(':' + str(d['id']))), (None, []))
    return d['created_at'] if d else row['updated_at'], _by((d['actor'] or decision_rows.named(d['source'], d['id'])[0]) if d else None), why


def kept_note(page):
    """What a page of settled promises says with it when one was kept: done is no send."""
    return {'note': 'Kept means it was marked done. That does not show that a message was sent: `draft` of its to-do does.'} if any(p['outcome'] == 'kept' for p in page) else {}


def settled(db, rules, visible, direction=None, event_ids=None, skip=(), days=SETTLED_DAYS, limit=PERSON_SETTLED, offset=0):
    """(promises settled in the last days, the latest first, this page of them; how many there are): what list_promises
    gives, plus outcome, settled_at, who settled it and, with Messages on, how. visible: whether this connection sees a
    promise (its area). event_ids: only the promises on these messages (one record's), without skip (someone else's on
    the same message). A double folded into another promise, or one whose message is deleted, was never settled, so it
    isn't here."""
    since = (dt.datetime.fromisoformat(now()) - dt.timedelta(days=days)).isoformat()
    rows = db.execute(
        "SELECT p.*,e.occurred_at made_at FROM promises p JOIN events e ON e.id=p.event_id AND e.deleted=0 "
        f"WHERE ((p.status IN ({','.join('?' * len(CLOSED))}) AND p.updated_at>=?) OR (p.status='carded' AND EXISTS "
        f"(SELECT 1 FROM suggestions s WHERE s.id=p.suggestion_id AND s.status IN {todo_states.sql(todo_states.CLOSED)} "
        "AND (coalesce((SELECT d.created_at FROM decisions d WHERE d.id=s.closed_decision_id),p.updated_at)>=? "
        "OR EXISTS (SELECT 1 FROM decisions m WHERE m.suggestion_id=s.id AND m.choice='merge'))))) "  # merged: the other to-do says when
        "AND NOT EXISTS (SELECT 1 FROM promise_log l WHERE l.promise_id=p.id AND l.kind='merged') AND " + promise_store.NOT_ASIDE
        + ('' if event_ids is None else ' AND p.event_id IN (SELECT value FROM json_each(?))'),
        (*CLOSED, since, since, *(() if event_ids is None else (json.dumps(sorted(event_ids)),)))).fetchall()
    found = []
    for row in map(dict, rows):
        if (direction and row['direction'] != direction) or row['id'] in skip or not visible(row):
            continue
        outcome = OUTCOME.get(row['status'])
        if outcome:
            at, by, why = _closed_here(db, row)
        else:
            card = promise_store.promise_card(db, row['suggestion_id'])
            if not card or card['status'] not in todo_states.CLOSED:
                continue  # merged into a to-do that is still open
            outcome = 'kept' if card['status'] == todo_states.COMPLETED else 'dropped'
            at, by, why = _closed_on_todo(db, row, card)
        if at >= since:
            found.append((at, row['id'], row, {'id': row['id'], 'direction': row['direction'], 'outcome': outcome, 'settled_at': at, 'settled_by': by}, why))
    found.sort(key=lambda p: p[:2], reverse=True)
    return [_settled(db, rules, row, item, why) for _, _, row, item, why in found[offset:offset + limit]], len(found)


def _settled(db, rules, row, item, why):
    """One settled promise. An owner's or a teammate's words on a decision never go out (docs/ai-connections.md, Kept
    experience)."""
    held = _held(db, rules, [row['event_id']])
    if held:
        return {**item, 'withheld': held}
    item.update(together=bool(row['together']), who=promise_store.who_named(db, row['who']), what=rules.text(row['what'], 'messages'),
                due=row['due'], made_at=row['made_at'])
    if rules.messages and item['settled_by'] == 'The Machine':
        words, ids = why()
        shown = _evidence(db, rules, ids)
        if words and shown:
            item.update(how=rules.text(words, 'messages', 300), shown_by=shown[:SHOWN])
    return item


def _facts(db, rules, node_id, accounts):
    """The facts kept about a record that this connection may have, the newest first, each with its origin."""
    ids, private = person_summary.identifiers(db, node_id), _private(db)
    if private & set(ids):
        return []
    marks = ','.join('?' * len(ids))
    rows = [dict(r) for r in db.execute(
        f"SELECT f.* FROM facts f WHERE f.removed_at IS NULL AND f.only_you IS NULL AND f.kind='fact' "
        f'AND EXISTS (SELECT 1 FROM fact_about a WHERE a.fact_id=f.id AND a.removed_at IS NULL AND a.node_id IN ({marks})) '
        f'AND NOT EXISTS (SELECT 1 FROM fact_about a WHERE a.fact_id=f.id AND a.removed_at IS NOT NULL AND a.node_id IN ({marks})) '
        'ORDER BY f.created_at DESC,f.id DESC', (*ids, *ids))]
    today = local_day_text(now())
    rows = fact_store.area_facts(db, fact_store.with_about(db, [f for f in rows if not fact_store.fact_expired(f, today)]), rules.area, accounts)
    checked = history_untie.checked(db)
    return [f for f in rows if not private & set(f.get('about') or ()) and _fact_ok(db, rules, f, private, checked)]


def _fact_ok(db, rules, f, private, checked):
    """Whether this connection may have a fact, by where it came from. Sets its origin: a note from the owner's own
    messages is The Machine's reading of them, unless the owner kept it."""
    f['origin'] = ai_learnings.origin(f)
    key = str(f['decision_id'] or '')
    if key.startswith(HISTORY) or str(f['source'] or '').startswith(HISTORY):
        f['origin'] = f['origin'] or (None if f['kept_at'] else 'messages')
        return rules.messages and checked(f) and bool(_evidence(db, rules, _ids([key.rpartition(':')[2]])))
    if f['origin'] and not rules.messages:
        return False
    todo = db.execute('SELECT * FROM suggestions WHERE id=?', (f['suggestion_id'],)).fetchone() if f['suggestion_id'] else None
    return not todo or not (_held(db, rules, _ids(todo['event_ids'])) or private & set(doc_links.todo_records(db, todo)))


def record(db, rules, node_id, accounts, person=True):
    """What is kept about one record: (a person's summary (machine/people/person_summary.py), each line with who wrote it and the
    messages it rests on; its facts, as get_learnings gives a fact; how many facts there are). A line goes out only when
    every fact it cites is still this record's and may go out itself."""
    facts = _facts(db, rules, node_id, accounts)
    lines = _summary(db, rules, node_id, {f['id'] for f in facts}) if person and not _private(db) & set(person_summary.identifiers(db, node_id)) else []
    return lines, [{**ai_learnings.item(f, rules.text), 'said_at': f.get('confirmed_at') or f['created_at']} for f in facts[:FACTS]], len(facts)


def _summary(db, rules, node_id, facts, kinds=person_summary.KINDS):
    out = []
    for line, sources in person_summary.area_lines(db, node_id, rules.area):
        if line.get('kind') not in kinds:
            continue
        of = lambda kind: [s['id'] for s in sources if s['type'] == kind]  # noqa: B023, E731 (used in this turn only)
        own = bool(sources) and all(s['type'] == 'owner' for s in sources)
        events, promises = of('event'), of('promise')
        if (not own and not rules.messages) or set(of('fact')) - facts:
            continue
        behind = events + [r[0] for r in db.execute('SELECT event_id FROM promises WHERE id IN (SELECT value FROM json_each(?))', (json.dumps(promises),))]
        if behind and not _evidence(db, rules, behind):
            continue
        ai = any(s['type'] == 'ai' for s in sources) or bool(line.get('by'))
        shown = (_evidence(db, rules, events) or [])[:SHOWN]
        out.append({'text': rules.text(line['text'], None if own else 'ai' if ai else 'messages', 300),
                    'by': 'owner' if own else 'a connected AI' if ai else 'The Machine', **({'from': shown} if shown else {})})
    return out


def came_from(db, rules, todos):
    """{to-do id: who its first message is from, on which channel and when}, so a list says where each came from. Left out
    when it came from no message, or one held back from this connection (as get_todo's sources)."""
    events = {t['id']: _ids(t['event_ids']) for t in todos}
    rows = {r['id']: r for r in _messages(db, {i for ids in events.values() for i in ids})}
    out = {}
    for todo, ids in events.items():
        row = next((rows[i] for i in ids if i in rows and rows[i]['kind'] in rules.channels), None)
        if not row or rules.hidden(row, by_account=False):
            continue
        meta = json.loads(row['metadata'] or '{}')
        sent = 'SENT' in (meta.get('labels') or ()) or meta.get('from_me')  # the owner's own: who it went to
        who = (meta.get('chat_name') or ', '.join(graph.mail_senders.to_people(meta))) if sent else meta.get('sender_display') or meta.get('from')
        out[todo] = {'who': rules.text(who, rules.channels[row['kind']], 200),
                     'channel': rules.channels[row['kind']], 'at': row['occurred_at']}
    return out


def made(db, node_id):
    """What the owner or an AI gave a record added by hand, for the Undo of adding it: refused once anything was added to it."""
    return {table: [list(r) for r in db.execute(sql, (node_id,))] for table, sql in (
        ('manual_nodes', 'SELECT name FROM manual_nodes WHERE identifier=?'), ('graph_names', 'SELECT name FROM graph_names WHERE node_id=?'),
        ('person_orgs', 'SELECT org FROM person_orgs WHERE identifier=?'), ('person_edits', 'SELECT fields FROM person_edits WHERE identifier=?'),
        ('org_edits', "SELECT fields FROM org_edits WHERE 'org:'||domain=?1 OR domain=?1"), ('crm_values', 'SELECT field_id,value FROM crm_values WHERE node_id=?'), ('crm_tags', 'SELECT tag FROM crm_tags WHERE node_id=?'),
        ('facts', 'SELECT fact_id FROM fact_about WHERE removed_at IS NULL AND node_id=?'),
        ('members', "SELECT a FROM graph_links WHERE kind='member' AND b=?"))}


def add(db, config, connection_id, args, area, visible):
    """Add a person or organization through the Graph, with the Activity write for Undo in the same transaction."""
    kind = args.get('kind')
    if kind not in ('person', 'org'):
        raise ValueError('kind is person or org')
    details, tags = args.get('details') or {}, args.get('tags') or []
    if not isinstance(details, dict) or not isinstance(tags, list) or len(tags) > 10:
        raise ValueError('details is an object, tags a list of up to 10')
    wrong = [k for k in details if k not in DETAILS[kind]]
    if wrong:
        raise ValueError(f"Can't add {', '.join(map(str, wrong))[:80]} here. Details are: {', '.join(DETAILS[kind])}")
    if area == 'personal' and (kind == 'org' or args.get('org')):
        raise ValueError('Organizations are Work, and this connection sees only Personal')
    db.execute('BEGIN IMMEDIATE')
    if kind == 'person' and _forgotten(db, args):
        raise ValueError('The owner deleted this person for good. Only they can add them back, in the Graph.')
    new = graph.create_record(db, kind, args, ai_access.stamp(), graph.Owner(config, db))
    node, name = new['node_id'], new['name'][:60]
    if not new.get('created'):
        row = graph.resolve(db, node)
        view = graph.node_view(row) if row else None
        if new.get('yours') or not view or not visible(view):  # the same answer whether or not one is out of sight
            raise ValueError("Can't add that one here")
        return {'id': node, 'added': False, 'note': 'Already in the Graph. Nothing changed.'}, i18n.t('Nothing to change on {}', name)
    graph_show.show_new_record(db, new, kind)  # its page opens at once; the rest of the Graph in the worker
    if kind == 'person' and area:  # Work or Personal as the connection is, or it wouldn't see whom it added
        details = {**details, 'side': area}
    if details:
        actor = 'ai:' + connection_id
        if kind == 'person':
            graph.person_edit(db, node, details, ai_access.stamp(), actor=actor)
            graph_show.show_person_edit(db, node, set(details))
        else:
            graph.org_edit(db, node, details, ai_access.stamp(), actor=actor)
            graph_show.show_org_edit(db, node)
    for label in tags:
        crm_fields.tag(db, node, label, True)
    write = ai_access.note_write(db, connection_id, 'add_record', node, [
        {'part': 'record', 'before': None, 'after': made(db, node)}])
    return {'id': node, 'added': True, 'note': 'Added. The owner sees it in Activity and can undo it.'}, name, write


def _forgotten(db, args):
    """Whether a person an AI adds was deleted for good (forgotten_people): adding them back is the owner's alone."""
    email = str(args.get('email') or '').strip().lower()
    gone = forgotten_people.check(db)
    return any(gone(k) for k in ({'email:' + email} if email else graph.name_keys(' '.join(str(args.get('name') or '').split()))))


def within(db, view, ok):
    """(the people whose messages a record is about, the messages themselves, the promises on them that are someone
    else's). The Graph links a message to people and projects, never to an organization: an organization's are those of
    its people, the ones this connection may see (ok)."""
    people = [view['id']]
    if view['kind'] == 'org':
        people = [v['id'] for v in _members(db, "SELECT n.* FROM graph_links l JOIN graph_nodes n ON n.id=l.a WHERE l.b=? AND l.kind='member' "
                                                'ORDER BY n.strength DESC,n.id LIMIT ?', (view['id'], MEMBERS), ok)]
    mine, theirs = {}, {}
    for person in people:
        mine[person] = {r[0] for r in db.execute('SELECT event_id FROM graph_events WHERE node_id=?', (person,))}
        theirs[person] = set(graph_promises.of_others(db, person))
    on = dict(db.execute('SELECT id,event_id FROM promises WHERE id IN (SELECT value FROM json_each(?))', (json.dumps(sorted(set().union(*theirs.values()))),)))
    elses = {i for i, event in on.items() if not any(event in mine[p] and i not in theirs[p] for p in people)}
    return people, sorted(set().union(*mine.values())), elses


def latest(db, view, events, offset):
    """The newest messages with a record, as its page has them: none for a record kept private, and for an organization
    only those of the people this connection may see (events, from within)."""
    if _private(db) & set(person_summary.identifiers(db, view['id'])):
        return {}, None
    candidates = set(events) if view['kind'] == 'project' else graph.timeline(db, view['id'], only_events='messages')
    if view['kind'] == 'org':
        candidates.intersection_update(events)
    rows = db.execute('SELECT id FROM events WHERE id IN (SELECT value FROM json_each(?)) AND deleted=0 AND occurred_at<=? '
                      'AND kind IN (SELECT value FROM json_each(?)) ORDER BY occurred_at DESC,id DESC LIMIT 101 OFFSET ?',
                      (json.dumps(list(candidates)), now(), json.dumps(graph.MESSAGE_KINDS), offset)).fetchall()
    return {r[0]: offset + i for i, r in enumerate(rows[:100])}, offset + 100 if len(rows) > 100 else None


def _members(db, sql, args, ok):
    """The people of an organization or project this connection may see, less those kept private."""
    private = _private(db)
    return [v for v in (graph.node_view(r) for r in db.execute(sql, args)) if v['kind'] == 'person' and ok(v) and not private & set(person_summary.identifiers(db, v['id']))]


def about(db, rules, view, accounts, ok):
    """Who or what a record is, as its Graph page has it: a person's title and where they work; an organization's people,
    with what each does, and its projects; a project's people, where it stands and its description; the owner's own
    notes, fields and tags. Nothing for a record kept private, or an Only you project."""
    if _private(db) & set(person_summary.identifiers(db, view['id'])):
        return {}
    kind, out, row = view['kind'], {}, db.execute('SELECT * FROM graph_nodes WHERE id=?', (view['id'],)).fetchone()
    for field in ('title', 'location', 'industry', 'size') if kind != 'project' else ():
        out[field] = _detail(rules, view, field)
    info = json.loads(row['info'] or '{}')
    out['notes'] = info.get('notes') or (view.get('profile') or {}).get('notes')
    out['fields'] = {f['name']: f['value'] for f in crm_fields.values_for(db, row)}  # an empty one too: update_record fills it by this name
    if kind == 'person':
        out['org_name'] = org_name(db, view)
        out['projects'] = _projects(db, [{'id': r[0]} for r in db.execute(
            "SELECT b FROM graph_links WHERE a=? AND kind='project' UNION SELECT 'project:'||project_id FROM project_people WHERE node_id=?", (view['id'],) * 2)], ok, rules)
    elif kind == 'org':
        people = _members(db, "SELECT n.* FROM graph_links l JOIN graph_nodes n ON n.id=l.a WHERE l.b=? AND l.kind='member' ORDER BY n.strength DESC,n.id LIMIT ?",
                          (view['id'], MEMBERS), ok)
        out['people'] = [_person(db, rules, v, accounts) for v in people[:PEOPLE]]
        if len(people) > PEOPLE:
            out['people_more'] = f'The {PEOPLE} closest. search_graph with the name has more.'
        out['projects'] = _projects(db, graph.org_projects(db, view['id']), ok, rules)
    else:
        card = graph.project_card(db, view['id'])
        out.update(_project(db, view['id'], rules), value=card['value'], close_date=card['close_date'], notes=card['notes'])
        if card['org_node'] and card['org_node']['id'] not in _private(db):
            out.update(org=card['org_node']['id'], org_name=card['org_node']['name'])
        out['people'] = [_person(db, rules, v, accounts) for v in _members(
            db, 'SELECT * FROM graph_nodes WHERE id IN (SELECT value FROM json_each(?)) ORDER BY strength DESC,id',
            (json.dumps([p['id'] for p in card['people']]),), ok)[:PEOPLE]]
        out['about'] = _description(db, rules, int(view['id'].split(':', 1)[1]), accounts)
    return {k: v for k, v in out.items() if v not in (None, '', [], {})}


def org_name(db, view):
    """Where someone works, by name: their record has the organization's id."""
    if view['kind'] != 'person' or view.get('org') in _private(db):
        return None
    row = db.execute("SELECT name FROM graph_nodes WHERE id=? AND kind='org'", (view.get('org'),)).fetchone()
    said = None if row else db.execute("SELECT json_extract(info,'$.org_name') name FROM graph_nodes WHERE id=?", (view['id'],)).fetchone()  # just named: its own record comes with the next build
    return (row or said)['name']


def brief(db, view, rules=None):
    """What a search result says beside the record itself: where someone works, or a project's board and stage."""
    if view['id'] in _private(db):
        return {}
    return {k: v for k, v in (_project(db, view['id'], rules) if view['kind'] == 'project' else {'org_name': org_name(db, view)}).items() if v}


def _detail(rules, view, field):
    """A detail of a profile: the owner's own as it is, one looked up or imported marked."""
    value = (view.get('profile') or {}).get(field)
    return value if not value or field in (view.get('edited') or ()) else rules.text(str(value), 'web', 200)


def _person(db, rules, view, accounts):
    """One of an organization's or project's people: their role and title, and the line of their summary that says who they are."""
    facts = {f['id'] for f in _facts(db, rules, view['id'], accounts)}
    who = [line['text'] for line in _summary(db, rules, view['id'], facts, ('who',))]
    item = {'id': view['id'], 'name': view['name'], 'role': view.get('role'), 'title': _detail(rules, view, 'title'), 'who': who[0] if who else None,
            'last_at': view['last_at']}
    return {k: v for k, v in item.items() if v}


def _project(db, node_id, rules=None):
    row = db.execute('SELECT p.*,b.name board FROM projects p LEFT JOIN boards b ON b.id=p.board_id WHERE p.id=?',
                     (int(node_id.split(':', 1)[1]),)).fetchone()
    if not row:
        return {}
    out = {'board': row['board'], 'stage': row['stage'] if row['board'] else None, 'outcome': row['outcome'], **({'archived': True} if row['closed_at'] else {})}
    if rules and rules.messages:
        from machine.projects.next import displayed
        step, event = displayed(db, row)
        if step and event and any('id' in ref for ref in _evidence(db, rules, {event}) or ()):
            out['next'] = rules.text(step, 'messages', 120)
    return out


def _projects(db, found, ok, rules=None):
    """Projects by their id, each with its board and stage, as this connection may see them: Work, and none Only you."""
    private, out = _private(db), []
    for p in found:
        row = db.execute("SELECT * FROM graph_nodes WHERE id=? AND kind='project'", (p['id'],)).fetchone()
        if row and p['id'] not in private and ok(graph.node_view(row)):
            out.append({'id': p['id'], 'name': row['name'], **{k: v for k, v in _project(db, p['id'], rules).items() if v}})
    return sorted(out, key=lambda p: bool(p.get('archived') or p.get('outcome')))[:PROJECTS]


def _description(db, rules, pid, accounts):
    """A project's description: the owner's own as it is; The Machine's with Messages on, when this connection may read
    everything it was written from (project_about.SOURCE)."""
    said = project_about.view(db, pid)
    if not said or said['by'] == 'owner':
        return said and said['text']
    row = db.execute('SELECT about_sources,stage_event_id,next_step_event_id FROM projects WHERE id=?', (pid,)).fetchone()
    events, facts = set(), None
    for source in json.loads(row['about_sources'] or '[]'):
        kind, n = str(source)[:1], str(source)[1:].lstrip(':')
        if kind == 'E':
            events.add(int(n))
        elif kind == 'P':
            events |= {r[0] for r in db.execute('SELECT event_id FROM promises WHERE id=?', (n,))} or {0}
        elif kind == 'T':
            events |= {i for r in db.execute('SELECT event_ids FROM suggestions WHERE id=?', (n,)) for i in _ids(r[0])} or {0}
        elif kind == 'F':
            facts = {f['id'] for f in _facts(db, rules, f'project:{pid}', accounts)} if facts is None else facts
            if int(n) not in facts:
                return None
        elif kind in 'MN':
            events |= {i for i in (row['stage_event_id' if kind == 'M' else 'next_step_event_id'],) if i}
    if not rules.messages or (events and not _evidence(db, rules, events)):
        return None
    return rules.text(said['text'], 'messages', 600)
