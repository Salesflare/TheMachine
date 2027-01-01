"""What the owner changes on a record shows on its page at once, in the transaction of the change, written as a Graph
build writes it: so the answer needs no whole build first (on a big Graph that is some 16-22 s). The rest of the Graph
follows in the graph worker's next build (App.graph_later)."""
from __future__ import annotations

import collections
import datetime as dt
import json

from machine.sources import enrichment
from machine.graph import core as graph


def show_person_edit(db, node_id, changed):
    """Put a Save from a person's page on their page at once, in the transaction of the save: their name, details,
    contacts, Type and organization as a build writes them, so the answer needs no whole build first (on a big Graph
    that held a Save some 16 s). The rest of the Graph (lists, Same person?, an organization's own page) follows in
    the graph worker's next build. changed: the fields the owner saved."""
    row = db.execute("SELECT id,strength,info FROM graph_nodes WHERE id=? AND kind='person'", (str(node_id or ''),)).fetchone()
    if not row:
        return
    info = json.loads(row['info'] or '{}')
    group = sorted(set(info.get('identifiers') or ()) | {row['id']})
    marks = ','.join('?' for _ in group)
    looked_up = {r[0]: r[1] for r in db.execute(
        f"SELECT identifier,profile FROM person_profiles WHERE status='found' AND profile IS NOT NULL AND identifier IN ({marks})", group)}
    photos = {r[0]: r[1] for r in db.execute(f'SELECT identifier,key FROM person_photos WHERE identifier IN ({marks})', group)}
    edited = graph.person_edits_for(db, group)
    decide = enrichment.decider(db)
    profile, contacts = graph.person_shown(group, edited, looked_up, enrichment.people_facts(db, ids=group), photos, decide, enrichment.own_code(db))
    info.update(profile=profile, edited=graph.edited_fields(edited), notes=edited.get('notes'), **contacts)
    if edited.get('side'):
        info.update(side=edited['side'], side_by='owner', side_why='owner')
    elif 'side' in changed:
        info['side_by'] = None  # back to what The Machine knows of them: the next build works that out
    if 'org' in changed:
        said = db.execute('SELECT org,org_id,said_at FROM person_orgs WHERE identifier=?', (row['id'],)).fetchone()
        org = said['org'] if said else ''
        db.execute("DELETE FROM graph_links WHERE a=? AND kind='member'", (row['id'],))
        org_id = None
        if org:
            org_id = said['org_id'] if said['org_id'] and db.execute('SELECT 1 FROM graph_nodes WHERE id=?', (said['org_id'],)).fetchone() else None
            folded = graph.folded_words(org)
            org_id = org_id or next((r[0] for r in db.execute("SELECT id,name FROM graph_nodes WHERE kind='org' ORDER BY strength DESC")
                                     if folded and graph.folded_words(r[1]) == folded), None)
            if org_id:
                db.execute('INSERT OR REPLACE INTO graph_links(a,b,kind,strength,last_at) VALUES(?,?,?,?,NULL)', (row['id'], org_id, 'member', row['strength']))
            else:  # a new organization stands once the build makes it; its name shows on their page meanwhile
                org_id = graph.named_org(org) or None
        info.update(org=org_id, org_by='owner' if org_id else None, org_name=org or None, org_via=None, org_event_id=None,
                    org_at=said['said_at'] if org else None)
    db.execute('UPDATE graph_nodes SET info=? WHERE id=?', (json.dumps(info), row['id']))
    if 'name' in changed:
        named = db.execute("SELECT name FROM graph_names WHERE node_id=? AND name!=''", (row['id'],)).fetchone()
        if named:  # an empty name gives back the one from their messages: the next build reads it
            db.execute('UPDATE graph_nodes SET name=? WHERE id=?', (named['name'][:200], row['id']))


def show_org_edit(db, node_id):
    """An organization's page after the owner's details, name, picture or "wrong company", as a build writes it."""
    row = db.execute("SELECT id,info FROM graph_nodes WHERE id=? AND kind='org'", (str(node_id or ''),)).fetchone()
    if not row:
        return
    info = json.loads(row['info'] or '{}')
    domain = info.get('domain')
    got = db.execute('SELECT fields FROM org_edits WHERE domain=?', (domain or row['id'],)).fetchone()
    edits = json.loads(got['fields']) if got else {}
    if domain:
        found = db.execute('SELECT profile,status FROM org_profiles WHERE domain=?', (domain,)).fetchone()
        wrong = bool(found and found['status'] == 'wrong')
        looked = enrichment.usable(domain, json.loads(found['profile'])) if found and found['profile'] and not wrong else None
        profile = graph.org_shown({'website': enrichment.website(domain)}, looked, edits)
        logo = db.execute('SELECT key FROM person_photos WHERE identifier=?', ('logo:' + domain,)).fetchone()
        if logo and 'logo' not in edits:  # its own site's icon: the logo when the lookup has none, else for small sizes
            profile['icon' if 'logo' in profile else 'logo'] = 'api/person-photo?p=' + logo[0]
        info.update(profile=profile, wrong=wrong)
    else:
        info['profile'] = graph.org_shown({}, None, edits) or None
    info['edited'] = graph.edited_fields(edits)
    db.execute('UPDATE graph_nodes SET info=? WHERE id=?', (json.dumps(info), row['id']))
    show_name(db, row['id'])


def show_name(db, node_id):
    """A name the owner gave a person, organization or project, on its node. An emptied one (back to the name from
    their messages) waits for the build that works it out."""
    node_id = str(node_id or '')
    if node_id.startswith('project:'):
        named = db.execute('SELECT name FROM projects WHERE id=?', (node_id.split(':', 1)[1],)).fetchone()
    else:
        named = db.execute("SELECT name FROM graph_names WHERE node_id=? AND name!=''", (node_id,)).fetchone()
    if named:
        db.execute('UPDATE graph_nodes SET name=? WHERE id=?', (named[0][:200], node_id))


def show_rename(db, node_id):
    """After graph.rename: the new name on its node."""
    if db.execute("SELECT 1 FROM graph_nodes WHERE id=? AND kind='person'", (str(node_id),)).fetchone():
        show_person_edit(db, node_id, {'name'})
    else:
        show_name(db, node_id)


NEW_PERSON = 'INSERT OR REPLACE INTO graph_nodes(id,kind,name,strength,last_at,signals,gap_days,quiet,trend,info) VALUES(?,?,?,?,NULL,0,NULL,0,NULL,?)'


def new_person_info(node_id):
    """A person added by hand, before any message from them, as a build writes them."""
    return {'ids': [] if node_id.startswith('manual:') else [graph.shown_id(node_id, {})], 'org': None, 'org_by': None, 'has_headline': False,
            'wrote': 0, 'heard': 0, 'met': 0, 'accounts': [], 'next_meeting': None, 'colleague': False, 'role': None, 'role_by': None,
            'role_id': None, 'identifiers': [node_id], 'hints': [], 'seen_only': True, 'profile': None, 'edited': [], 'side': None,
            'side_by': None, 'side_why': None, 'manual': True, 'notes': None, 'emails': [], 'phones': []}


def show_new_people(db, made, edited):
    """Many people the owner added by hand at once, by name only (graph.create_record, no address or organization), each
    with the same details of the owner's (edited, as person_edits keeps them: a Type): on their own pages at once, in one
    write, as show_new_record and show_person_edit put one there. Facebook's Add button adds thousands."""
    rows = []
    for done in made:
        info = new_person_info(done['node_id'])
        profile, contacts = graph.person_shown([done['node_id']], edited, {}, {}, {})
        info.update(profile=profile, edited=graph.edited_fields(edited), notes=edited.get('notes'), **contacts)
        if edited.get('side'):
            info.update(side=edited['side'], side_by='owner', side_why='owner')
        rows.append((done['node_id'], 'person', done['name'][:200], graph.FLOOR, json.dumps(info)))
    db.executemany(NEW_PERSON, rows)


def show_new_record(db, done, kind):
    """A person or organization the owner just added (graph.create_record) on its own page at once, as a build adds
    one with no messages yet: their name, address and organization, or its website."""
    if not done.get('created'):
        return
    node_id, name = done['node_id'], done['name']
    if kind == 'org':
        domain = None if node_id.startswith('org:named:') else node_id[4:]
        info = {'domain': domain, 'role': None, 'role_by': None, 'paying': False, 'edited': [], 'wrong': False, 'manual': True,
                'profile': {'website': enrichment.website(domain)} if domain else None, **({} if domain else {'stated': True})}
        db.execute('INSERT OR REPLACE INTO graph_nodes(id,kind,name,strength,last_at,signals,gap_days,quiet,trend,info) VALUES(?,?,?,?,NULL,0,NULL,0,NULL,?)',
                   (node_id, 'org', name[:200], 0, json.dumps(info)))
        show_org_edit(db, node_id)
        return
    db.execute(NEW_PERSON, (node_id, 'person', name[:200], graph.FLOOR, json.dumps(new_person_info(node_id))))
    if db.execute('SELECT 1 FROM person_orgs WHERE identifier=?', (node_id,)).fetchone():
        show_person_edit(db, node_id, {'org'})
    else:
        show_person_edit(db, node_id, set())
        domain = node_id.rsplit('@', 1)[1] if node_id.startswith('email:') else None
        if domain and db.execute("SELECT 1 FROM graph_nodes WHERE id=? AND kind='org'", ('org:' + domain,)).fetchone():  # their work address says it
            db.execute("INSERT OR REPLACE INTO graph_links(a,b,kind,strength,last_at) VALUES(?,?,'member',?,NULL)", (node_id, 'org:' + domain, graph.FLOOR))
            db.execute("UPDATE graph_nodes SET info=json_set(info,'$.org',?,'$.org_by','email') WHERE id=?", ('org:' + domain, node_id))


def drop_people(db, ids):
    """People added by hand that went again (an Undo): off the Graph at once, with their links, as the next build has it."""
    ids = json.dumps(sorted(ids))
    db.execute('DELETE FROM graph_links WHERE a IN (SELECT value FROM json_each(?)) OR b IN (SELECT value FROM json_each(?))', (ids, ids))
    db.execute("DELETE FROM graph_nodes WHERE kind='person' AND id IN (SELECT value FROM json_each(?))", (ids,))


def drop_records(db, ids):
    """As drop_people, an organization added by hand too, off the people said to work there."""
    ids = list(ids)
    drop_people(db, ids)
    db.execute("DELETE FROM graph_nodes WHERE kind='org' AND id IN (SELECT value FROM json_each(?))", (json.dumps(ids),))


def show_relation(db, a, b):
    """A relation the owner took off (graph.relate with no relation), off both their pages."""
    for node in (str(a), str(b)):
        row = db.execute('SELECT info FROM graph_nodes WHERE id=?', (node,)).fetchone()
        if row:
            info = json.loads(row['info'] or '{}')
            info['relations'] = [r for r in info.get('relations') or () if {r.get('a'), r.get('b')} != {str(a), str(b)}]
            db.execute('UPDATE graph_nodes SET info=? WHERE id=?', (json.dumps(info), node))
    db.execute("DELETE FROM graph_links WHERE kind='relation' AND ((a=? AND b=?) OR (a=? AND b=?))", (str(a), str(b), str(b), str(a)))


def show_project_save(db, done, args):
    """A project the owner saved (graph.save_project) on its page and its board at once: a new one gets its node, a
    renamed one its name, and the people on it are linked to it."""
    node, pid = done['node_id'], int(done['node_id'].split(':', 1)[1])
    project = db.execute('SELECT * FROM projects WHERE id=?', (pid,)).fetchone()
    if not db.execute('SELECT 1 FROM graph_nodes WHERE id=?', (node,)).fetchone():
        info = {'closed_at': project['closed_at'], 'created_at': project['created_at'], 'probable': 0, 'board_id': project['board_id'],
                'stage': project['stage'], 'next_meeting': None}
        db.execute('INSERT INTO graph_nodes(id,kind,name,strength,last_at,signals,gap_days,quiet,trend,info) VALUES(?,?,?,0,NULL,0,NULL,0,NULL,?)',
                   (node, 'project', project['name'], json.dumps(info)))
    else:
        db.execute("UPDATE graph_nodes SET name=?,info=json_set(info,'$.board_id',?,'$.stage',?) WHERE id=?",
                   (project['name'], project['board_id'], project['stage'], node))
    if 'people' in args:
        for person in [str(x) for x in args.get('people') or [] if str(x).strip()]:
            db.execute("INSERT OR IGNORE INTO graph_links(a,b,kind,strength,last_at) VALUES(?,?,'project',?,NULL)", (person, node, graph.FLOOR))


def _plain(db):
    """For ids, times, kinds and numbers, of which none is sealed: thousands of rows in half the time."""
    cursor = db.cursor()
    cursor.row_factory = None
    return cursor


class _Shown:
    """The messages of some projects, as weigh_projects and over_threads ask about them (machine/graph/messages.py), from what is in the Graph."""

    def __init__(self, db, events, now):
        from machine.graph import fill, lists
        self.at, threads, self.on = {}, collections.defaultdict(list), collections.defaultdict(list)
        asked, plain = json.dumps(sorted(events)), _plain(db)
        # their conversation is in the lists builds read from (machine/graph/fill.py): opening thousands of messages to find it takes
        # a second. Not for one that came or changed since: that one is opened
        listed = {e: (talk, exact) for e, talk, exact in plain.execute(
            'SELECT m.event_id,m.talk,m.exact FROM json_each(?) j CROSS JOIN graph_message m ON m.event_id=j.value '
            'WHERE NOT EXISTS (SELECT 1 FROM graph_touched t WHERE t.event_id=m.event_id)', (asked,))} if fill.readable(db) else {}
        mark, seen = lists.Who(db).mark, []
        horizon = (graph.parse_time(now) - dt.timedelta(days=graph.HORIZON_DAYS)).isoformat()
        for event_id, account, kind, at in plain.execute(
                'SELECT e.id,e.account_id,e.kind,e.occurred_at FROM json_each(?) j CROSS JOIN events e ON e.id=j.value '
                'WHERE e.deleted=0 AND e.history=0 AND e.occurred_at>=?', (asked, horizon)):
            if kind not in graph.BROWSING:
                self.at[event_id] = graph.parse_time(at)
                seen.append((event_id, account, kind))
        for event_id, account, kind in seen:
            if event_id in listed:
                talk, exact = listed[event_id]
            else:
                metadata = db.execute('SELECT metadata FROM events WHERE id=?', (event_id,)).fetchone()[0]
                key, exact = graph.thread_key(kind, json.loads(metadata or '{}'))
                talk = mark(key or f'ev:{event_id}')  # as the lists have it (lists.py)
            threads[(account, talk)].append((self.at[event_id], event_id, bool(exact)))
        self.threads = list(threads.values())
        for event_id, node in plain.execute("SELECT g.event_id,g.node_id FROM json_each(?) j CROSS JOIN graph_events g ON g.event_id=j.value "
                                            "WHERE NOT (g.node_id>='project:' AND g.node_id<'project;')", (asked,)):
            self.on[event_id].append(node)

    def talks(self, labelled):
        return [members for members in self.threads if any(e in labelled for _, e, _ in members)]

    def times(self, events):
        return {e: self.at[e] for e in events if e in self.at}

    def people(self, event_id):
        return self.on.get(event_id, ())


def project_signals(db, pids):
    """The messages on these projects in the Graph: {project id: {message: probable}}."""
    return {pid: dict(_plain(db).execute('SELECT event_id,probable FROM graph_events WHERE node_id=?', (f'project:{pid}',))) for pid in pids}


def show_projects(db, before, pids, now, config=None):
    """These projects, whose messages, people or existence changed: on their pages, the boards and the lists at once, with
    their messages, their people and how active they are, by the same sums as a build (machine/graph/projects.py), so the
    answer needs no whole build first. before: project_signals of every one a message can have come from. The next build
    adds what only a whole build finds: more messages that are probably part of one."""
    from machine.graph import org_nodes, projects as graph_projects, publish, units
    from machine.people import crm, fact_links
    pids, asked = set(pids), json.dumps(sorted(pids))
    projects = {r['id']: dict(r) for r in db.execute('SELECT id,name,created_at,closed_at,board_id,stage,made_by FROM projects '
                                                     'WHERE merged_into IS NULL AND id IN (SELECT value FROM json_each(?))', (asked,))}
    labelled = collections.defaultdict(set)
    for event_id, pid in db.execute('SELECT event_id,project_id FROM event_projects WHERE project_id IN (SELECT value FROM json_each(?))', (asked,)):
        if pid in projects:
            labelled[event_id].add(pid)
    current, tz = graph.parse_time(now), graph.owner_tz(config or {})
    messages = _Shown(db, set(labelled).union(*before.values()), now)
    spread = graph_projects.over_threads(messages, labelled)
    probable = collections.defaultdict(set)
    for pid, signals in before.items():
        for event_id, guess in signals.items():
            if guess and pid in projects and not projects[pid]['closed_at'] and event_id not in spread:
                probable[event_id].add(pid)
    today = units.fade_day(current, tz)
    age = lambda day: units.day_age(today, day)
    now_ids = fact_links.now_ids(db, [r[0] for r in db.execute('SELECT node_id FROM project_people WHERE project_id IN (SELECT value FROM json_each(?))', (asked,))])
    heat, signals, people, last = graph_projects.weigh_projects(db, messages, projects, spread, probable, current, age, lambda i: now_ids.get(i, i))
    people = {key: value for key, value in people.items() if key[1] in pids}
    on = json.dumps(sorted({node for node, _ in people}))
    kept = {r[0] for r in db.execute("SELECT id FROM graph_nodes WHERE kind='person' AND id IN (SELECT value FROM json_each(?))", (on,))}
    nodes, links = [], []
    org_nodes.org_and_project_nodes(heat, {}, {}, {}, {}, [], nodes, {}, {}, {}, links, {}, {}, {}, {}, None, (), (), current, projects, signals, tz, age,
                                    kept, people, last)
    nodes, links = crm.decorate(db, nodes, links)
    made = {n[0] for n in nodes}
    rows = [(f'project:{pid}', e, at.isoformat(), guess, 0) for pid, items in signals.items() if f'project:{pid}' in made for at, e, guess in sorted(items)]
    theirs = json.dumps([f'project:{pid}' for pid in sorted(pids)])
    for table, select, new in (
            ('graph_nodes', 'SELECT id,kind,name,strength,last_at,signals,gap_days,quiet,trend,info FROM graph_nodes WHERE id IN (SELECT value FROM json_each(?))', nodes),
            ('graph_links', "SELECT a,b,kind,strength,last_at FROM graph_links WHERE kind='project' AND b IN (SELECT value FROM json_each(?))", links),
            ('graph_events', 'SELECT node_id,event_id,at,probable,direct FROM graph_events WHERE node_id IN (SELECT value FROM json_each(?))', rows)):
        publish.write(db, table, publish.changes(table, new, (db if table == 'graph_nodes' else _plain(db)).execute(select, (theirs,))))
