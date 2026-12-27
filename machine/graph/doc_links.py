"""Documents where they matter: a kept document (docs.page, machine/sources/doc_pages.py) linked to the projects it belongs to, and the
documents a person's, an organization's or a project's page lists and a to-do's preparation reads.

- Exchanged (doc_mentions, shared): the documents linked in or attached to the messages with somebody, read from what
  is stored of each message (doc_shared.found): no access to the file, no model. Theirs is a document they sent, one
  the owner sent to them and at most FEW others (never a Cc), one Google's or Microsoft's mail says they shared, and
  one on a meeting they called or were one of FEW at; in a chat, one they posted or the owner sent them. A project has
  those in its messages. One row a file, at its latest; without a name of its own it goes by its message's subject or
  channel, and with neither it is left out.
- About (machine/graph/doc_about.py): kept documents and notes that are about the record, by their own words.

- People: the Graph links a document to who owns it and who edited it last (graph.touches, from doc_pages' `people`),
  and an organization has its people's documents. Nothing here: the Graph's own links (graph_events, and history's).
- Projects: a document goes on a project (event_projects, source DOC_LINK or DOC_TITLE) when one of the project's
  messages links it (a Google Doc's link; a Word file's sharing link doesn't name the file, so Word files go by title),
  or its title is the project's name exactly (case and spacing aside). Never across Work and Personal: the document's
  connection is on the side of the message that links it (on_side), or of the project (project_side). A document whose
  linking messages are gone leaves the project again. The messages are read
  once each (scan: the new ones, then the older ones back from there, a step at a time; a message that changed again),
  so a link sent before the document came in still counts once it does.
- Shown (for_record): newest first, DOCS_SHOWN a page, title, who shared it or when it was last edited, and its link; on a record's
  page only the documents on its side (a Work person's page never lists a Personal document; an organization is on
  its people's one side; a record on neither side yet lists them all). A message is on its connection's side, and only
  while its thread isn't read as the other's (on_side): a personal talk in a work mailbox is on neither page. The owner's own dashboard only: an agent's Graph reads (graph.detail) never list them, and the team's Graph leaves documents out
  (shared_graph_private: docs.page is no team item).
- A to-do's preparation (todo_docs): the documents on its people and its project, before the ones found by meaning,
  through the same area check as every note (ObsidianApp.note_rows): a Personal document never reaches a Work to-do.
- A document that goes (deleted, unshared) leaves every list with its row (events.deleted)."""
import json
import re
import sqlite3
import time

from machine import apart, mail_senders
from machine.graph import core as graph
from machine.kinds import of
from machine.sources import doc_shared
import timeutil

KIND = 'docs.page'
DOC_LINK, DOC_TITLE = 'doc_link', 'doc_title'  # event_projects.source of a document linked in a project's message, or named like it
SOURCES = (DOC_LINK, DOC_TITLE)
SHARED_KIND = 'docs.shared'  # a file somebody shared with the owner, as the Docs connector tells it
MESSAGE_KINDS = (*(k for group in ('email', 'meetings', 'intercom', 'chats') for k in of(timeline=group)), SHARED_KIND)
MENTION_BATCH = 5000  # events passed a step (only messages are opened)
PART = 500            # of them read and written at a time: the writer lock held a moment
WALK_SECONDS = 4      # a background step's reading, then the rest waits for the next (walk)
DOCS_SHOWN = 12
LOOKED = 400          # a record's latest messages with documents that its list is made from
AT_ONCE = 40          # of them opened at a time, until the list is full
SOURCE_MARK = {'google': 'google_doc_page', 'microsoft': 'word_page'}  # its row's source icon on the dashboard (todos-logos.js MONO): Google Docs or Word
TODO_DOCS = 6
FEW = doc_shared.FEW
AGAIN = ''            # doc_mentions.file_id of a message that changed: read it again
REPLY = re.compile(r'(?i)^\s*(?:(?:re|fw|fwd|aw|wg|sv|vs|tr|rv|antw|doorst|r|i)\s*:\s*)+')
SCHEMA = (
    'CREATE TABLE IF NOT EXISTS doc_mentions(event_id INTEGER NOT NULL,file_id TEXT NOT NULL,title TEXT,url TEXT,source TEXT,who TEXT,PRIMARY KEY(event_id,file_id))',
    'CREATE INDEX IF NOT EXISTS doc_mentions_file ON doc_mentions(file_id)',
    'CREATE TABLE IF NOT EXISTS doc_mention_mark(id INTEGER PRIMARY KEY CHECK(id=1),event_id INTEGER NOT NULL,low INTEGER)')
LATER = (
    'CREATE INDEX IF NOT EXISTS doc_mentions_who ON doc_mentions(who) WHERE who IS NOT NULL',
    # a message deleted at its source (by any path) or removed takes its documents along; one that changed is read again
    'CREATE TRIGGER IF NOT EXISTS doc_mentions_event_deleted AFTER UPDATE OF deleted ON events WHEN new.deleted=1 BEGIN '
    'DELETE FROM doc_mentions WHERE event_id=new.id; END',
    'CREATE TRIGGER IF NOT EXISTS doc_mentions_event_gone AFTER DELETE ON events BEGIN '
    'DELETE FROM doc_mentions WHERE event_id=old.id; END',
    "CREATE TRIGGER IF NOT EXISTS doc_mentions_event_changed AFTER UPDATE OF version ON events WHEN new.version<>old.version AND new.deleted=0 "
    "AND new.kind NOT LIKE 'android.%' BEGIN INSERT OR IGNORE INTO doc_mentions(event_id,file_id) VALUES(new.id,''); END")


def ensure(db):
    for sql in SCHEMA:
        db.execute(sql)
    have = {r[1] for r in db.execute('PRAGMA table_info(doc_mentions)')}
    if 'title' not in have:  # before 2026-12-24 only which Google file a message links: every message is read again for the rest
        db.execute('ALTER TABLE doc_mentions ADD COLUMN title TEXT')
        db.execute('ALTER TABLE doc_mentions ADD COLUMN url TEXT')
        db.execute('ALTER TABLE doc_mentions ADD COLUMN source TEXT')
        db.execute('ALTER TABLE doc_mentions ADD COLUMN who TEXT')
        db.execute('ALTER TABLE doc_mention_mark ADD COLUMN low INTEGER')
        db.execute('UPDATE doc_mention_mark SET low=event_id')
    for sql in LATER:
        db.execute(sql)


def name_key(text):
    return ' '.join(str(text or '').split()).casefold()


def sides(config):
    """{account id: 'work' or 'personal'} as its to-dos are labeled (graph.account_side)."""
    return {a.get('id'): graph.account_side(a) for a in (config or {}).get('accounts', []) if a.get('id')}


def project_side(db, pid, account_sides):
    """A project's side as the Graph reads it (machine/graph/sides.py): Work on a board, else the one side its messages
    came from; None when they came from both or it has none. Its documents aside."""
    row = db.execute('SELECT board_id FROM projects WHERE id=?', (pid,)).fetchone()
    if not row:
        return None
    if row['board_id'] is not None:
        return 'work'
    found = {account_sides.get(r[0]) for r in db.execute(
        f"SELECT DISTINCT account_id FROM events WHERE deleted=0 AND kind<>? AND id IN (SELECT event_id FROM event_projects WHERE project_id=? "
        f"AND source NOT IN ({','.join('?' * len(SOURCES))}) UNION SELECT event_id FROM graph_events WHERE node_id=? AND probable=0)",
        (KIND, pid, *SOURCES, 'project:' + str(pid)))} - {None}
    return found.pop() if len(found) == 1 else None


def on_side(db, account_sides, side):
    """row (id, kind, account_id, metadata) -> whether it may be on a record of this side: its connection is, and its
    thread isn't read as the other side's, either way (knowledge.held_check). Everything, for a record on neither."""
    if side not in ('work', 'personal'):
        return lambda r: True
    from machine.knowledge import core as knowledge  # noqa: PLC0415 - it reads the Graph
    others = knowledge.held_check(db, side, few=True, own=())  # the owner's own page: only the other side's threads are held
    return lambda r: account_sides.get(r['account_id']) == side and not others(r)


def scan(db, limit=MENTION_BATCH):
    """One step of reading messages for the documents they carry (doc_mentions): those that changed, the new ones, then
    the older ones, newest first. Returns how many events were passed; 0 when all are read."""
    mark = db.execute('SELECT event_id,low FROM doc_mention_mark WHERE id=1').fetchone()
    if not mark:
        top = db.execute('SELECT max(id) FROM events').fetchone()[0] or 0
        mark = {'event_id': top, 'low': top}
    high, low = mark['event_id'], mark['low'] or 0
    again = [r[0] for r in db.execute("SELECT event_id FROM doc_mentions WHERE file_id='' LIMIT ?", (limit,))]
    passed = [(r['id'], r['kind']) for r in db.execute('SELECT id,kind FROM events WHERE id>? ORDER BY id LIMIT ?', (high, limit))]
    high = passed[-1][0] if passed else high
    if len(passed) < limit and low:
        older = [(r['id'], r['kind']) for r in db.execute('SELECT id,kind FROM events WHERE id<=? ORDER BY id DESC LIMIT ?', (low, limit - len(passed)))]
        low = older[-1][0] - 1 if older else 0
        passed += older
    wanted = sorted({*again, *(i for i, kind in passed if kind in MESSAGE_KINDS)})  # only messages are opened
    rows, read = [], {}
    for r in db.execute('SELECT id,version,kind,title,body,metadata FROM events WHERE deleted=0 AND id IN (SELECT value FROM json_each(?))', (json.dumps(wanted),)):
        read[r['id']] = r['version']
        if r['kind'] in MESSAGE_KINDS:
            rows += [(r['id'], *f) for f in _carried(db, r)]
    db.execute('INSERT OR REPLACE INTO doc_mention_mark(id,event_id,low) VALUES(1,?,?)', (high, low))  # first: from here on nobody else writes
    if wanted:
        # deleted while it was read: nothing of it is kept. Changed: its mark to be read again stays
        now = {r[0]: r[1] for r in db.execute('SELECT id,version FROM events WHERE deleted=0 AND id IN (SELECT value FROM json_each(?))', (json.dumps(wanted),))}
        settled = [i for i in wanted if now.get(i) == read.get(i)]
        db.execute('DELETE FROM doc_mentions WHERE event_id IN (SELECT value FROM json_each(?))', (json.dumps(settled),))
        db.executemany('INSERT OR REPLACE INTO doc_mentions(event_id,file_id,title,url,source,who) VALUES(?,?,?,?,?,?)', [r for r in rows if now.get(r[0]) == read[r[0]]])
    return len(passed) + len(again)


def read_again(db, event_id):
    """A message whose documents got their names after it was stored (Store.commit_page): the next scan reads it."""
    db.execute("INSERT OR IGNORE INTO doc_mentions(event_id,file_id) VALUES(?,'')", (event_id,))


def _carried(db, r):
    meta = doc_shared.loads(r['metadata'])
    if r['kind'] == SHARED_KIND:  # the Docs connector's own word: the file, its title and who shared it
        url = str(meta.get('source_url') or '')
        sender = [a for _, a in mail_senders.addresses(meta.get('from'))][:1]
        return [(str(meta['file_id']), str(meta.get('doc_title') or '')[:200] or None, url if url.startswith('https://') else None,
                 SOURCE_MARK.get(meta.get('provider'), 'google_doc_page'), 'email:' + sender[0] if sender else None)] if meta.get('file_id') else []
    return doc_shared.found(db, r['kind'], r['title'], r['body'], meta)


def walk(store, config, seconds=WALK_SECONDS):
    """The background step (machine/app/workers.py, every ten minutes): older messages, PART at a time, each in its own
    transaction, for a few seconds and never while a Do it or a review runs. Returns how many events were passed."""
    until, count = time.monotonic() + seconds, 0
    while True:
        with store.connect() as db:
            done = 0 if apart.running(db, config) else scan(db, PART)
        count += done
        if not done or time.monotonic() > until:
            return count
        time.sleep(.05)


def documents(db):
    """[(event id, account id, file id, title)] of every kept document."""
    return [(r['id'], r['account_id'], r['source_id'][len('page:'):], r['title'])
            for r in db.execute("SELECT id,account_id,source_id,title FROM events WHERE kind='docs.page' AND deleted=0")]  # KIND, written out for its index


# The projects of these messages, documents' own labels aside: each branch by its event
PROJECTS_OF = """SELECT event_id,project_id FROM event_projects WHERE event_id IN (SELECT value FROM json_each(:events)) AND source NOT IN ('doc_link','doc_title')
 UNION SELECT event_id,CAST(substr(node_id,9) AS INTEGER) FROM graph_events WHERE event_id IN (SELECT value FROM json_each(:events)) AND node_id LIKE 'project:%' AND probable=0"""


def link(db, config, now):
    """Documents onto projects: linked in one of a project's messages (on the message's side), or titled with an open
    project's name (on the project's side); one whose linking messages are gone leaves it. Everything is read before the
    first write. Returns how many links were added."""
    docs = documents(db)
    if not docs:
        return 0
    account_sides, rows = sides(config), []
    by_file = {}
    for event_id, account_id, file_id, _ in docs:
        by_file.setdefault(file_id, []).append((event_id, account_id))
    mentions = db.execute('SELECT file_id,event_id FROM doc_mentions WHERE file_id IN (SELECT value FROM json_each(?))', (json.dumps(list(by_file)),)).fetchall()
    on, fits = {}, {}
    for r in db.execute(PROJECTS_OF, {'events': json.dumps(sorted({m['event_id'] for m in mentions}))}):
        on.setdefault(r['event_id'], []).append(r['project_id'])
    linking = {r['id']: r for r in db.execute('SELECT id,kind,account_id,metadata FROM events WHERE deleted=0 AND id IN (SELECT value FROM json_each(?))',
                                              (json.dumps(sorted(on)),))}
    for m in mentions:
        message = linking.get(m['event_id'])
        side = account_sides.get(message['account_id']) if message else None
        if side and side not in fits:
            fits[side] = on_side(db, account_sides, side)
        if side and fits[side](message):
            rows += [(d, pid, DOC_LINK) for pid in on[m['event_id']] for d, a in by_file[m['file_id']] if account_sides.get(a) == side]
    open_ = {r['id']: r['name'] for r in db.execute('SELECT id,name FROM projects WHERE closed_at IS NULL')}
    names, seen = {name_key(n): pid for pid, n in open_.items()}, {}
    for event_id, account_id, _, title in docs:
        pid = names.get(name_key(title))
        if pid is None:
            continue
        if pid not in seen:
            seen[pid] = project_side(db, pid, account_sides)
        if seen[pid] and account_sides.get(account_id) == seen[pid]:
            rows.append((event_id, pid, DOC_TITLE))
    have = {(r[0], r[1]) for r in db.execute('SELECT event_id,project_id FROM event_projects WHERE event_id IN (SELECT value FROM json_each(?))',
                                             (json.dumps([d[0] for d in docs]),))}
    stands = {(event_id, pid) for event_id, pid, _ in rows}
    left = [(r[0], r[1]) for r in db.execute("SELECT event_id,project_id FROM event_projects WHERE source='doc_link' AND event_id IN (SELECT value FROM json_each(?))",
                                             (json.dumps([d[0] for d in docs]),)) if r[1] in open_ and (r[0], r[1]) not in stands]
    db.executemany("DELETE FROM event_projects WHERE source='doc_link' AND event_id=? AND project_id=?", left)
    new = {}
    for event_id, pid, source in rows:
        if (event_id, pid) not in have and pid in open_:
            new.setdefault((pid, source), set()).add(event_id)
    for (pid, source), ids in new.items():  # through the Graph's one writer of labels, by its open project's name
        graph.label(db, sorted(ids), open_[pid], source, now)
    return sum(len(ids) for ids in new.values())


def step(store, config, now):
    """The step the Graph worker takes before a build (GraphActions.doc_links_step): two short transactions."""
    with store.connect() as db:
        ensure(db)
        read = scan(db, PART)
    with store.connect() as db:
        return {'read': read, 'linked': link(db, config, now)}


# ------------------------------------------------------------------------------------------------ shown and read

def _ids(db, node):
    """The ids of the documents on a record: a person's (the Graph's links to their identities, history's too), an
    organization's (its people's) or a project's (on it, or linked by the Graph)."""
    row = graph.resolve(db, node)
    if not row:
        return []
    if row['kind'] == 'project':
        pid = int(row['id'].split(':', 1)[1])
        sql = ('SELECT json_group_array(event_id) FROM (SELECT event_id FROM event_projects WHERE project_id=? '
               'UNION SELECT event_id FROM graph_events WHERE node_id=? AND probable=0)')
        return json.loads(db.execute(sql, (pid, row['id'])).fetchone()[0])
    people = [row['id']] if row['kind'] == 'person' else [r[0] for r in db.execute(
        "SELECT a FROM graph_links WHERE b=? AND kind='member'", (row['id'],))] if row['kind'] == 'org' else []
    out = []
    # each list in one row: a close contact has thousands, and each row read waits for the other work in the process
    for sql in ('SELECT json_group_array(event_id) FROM graph_events WHERE node_id IN (SELECT value FROM json_each(?))',
                'SELECT json_group_array(event_id) FROM graph_history_events WHERE node_id IN (SELECT value FROM json_each(?))'):
        try:
            out += json.loads(db.execute(sql, (json.dumps(people),)).fetchone()[0])
        except sqlite3.OperationalError:
            continue  # no history table on a bare graph
    return out


def record_side(db, node, account_sides):
    row = graph.resolve(db, node)
    if not row:
        return None
    if row['kind'] == 'project':
        return project_side(db, int(row['id'].split(':', 1)[1]), account_sides)
    if row['kind'] == 'org':  # the one side its people are on
        found = {json.loads(r[0] or '{}').get('side') for r in db.execute(
            "SELECT n.info FROM graph_links l JOIN graph_nodes n ON n.id=l.a WHERE l.b=? AND l.kind='member'", (row['id'],))} - {None}
        return found.pop() if len(found) == 1 else None
    return (json.loads(row['info'] or '{}') or {}).get('side')


def kept(db, ids, account_sides, side):
    """{file id: its row} of the kept documents among these events, on a record's side."""
    out, fits = {}, on_side(db, account_sides, side)
    # the kind written out: from the documents' own small index (events_kind_docs_page), not each of the record's messages
    for r in db.execute("SELECT id,kind,account_id,source_id,occurred_at,title,metadata FROM events WHERE id IN (SELECT id FROM events WHERE kind='docs.page') AND deleted=0 "
                        "AND +id IN (SELECT value FROM json_each(?)) ORDER BY occurred_at DESC,id", (json.dumps(sorted(ids)),)):
        if not fits(r):
            continue
        meta = doc_shared.loads(r['metadata'])
        url = str(meta.get('source_url') or '')
        out.setdefault(r['source_id'].removeprefix('page:'), {
            'id': r['id'], 'title': ' '.join(str(r['title'] or '').split())[:200], 'at': r['occurred_at'],
            'url': url if url.startswith('https://') else None, 'source': SOURCE_MARK.get(meta.get('provider'), 'google_doc_page')})
    return out


# A record's messages that carry a document, latest first: from the Graph's own links (history's too), the shares by name
# (who) and a project's. Each branch by its own index, and only events ids and times: the messages are opened after.
CARRYING = """SELECT event_id FROM (
 SELECT g.event_id,g.at FROM graph_events g WHERE g.node_id IN (SELECT value FROM json_each(:nodes)) AND g.probable=0
  AND EXISTS(SELECT 1 FROM doc_mentions d WHERE d.event_id=g.event_id AND d.file_id<>'')
 UNION ALL SELECT g.event_id,g.at FROM graph_history_events g WHERE g.node_id IN (SELECT value FROM json_each(:nodes))
  AND EXISTS(SELECT 1 FROM doc_mentions d WHERE d.event_id=g.event_id AND d.file_id<>'')
 UNION ALL SELECT d.event_id,e.occurred_at FROM doc_mentions d CROSS JOIN events e ON e.id=d.event_id
  WHERE d.who IN (SELECT value FROM json_each(:names))
 UNION ALL SELECT p.event_id,e.occurred_at FROM event_projects p CROSS JOIN events e ON e.id=p.event_id WHERE p.project_id=:project
  AND EXISTS(SELECT 1 FROM doc_mentions d WHERE d.event_id=p.event_id AND d.file_id<>''))
 GROUP BY event_id ORDER BY max(at) DESC LIMIT :most"""
CARRIED = """SELECT m.file_id,m.title,m.url,m.source,m.who,e.id,e.kind,e.account_id,e.occurred_at,e.title AS subject,e.metadata
 FROM doc_mentions m CROSS JOIN events e ON e.id=m.event_id AND e.deleted=0
 WHERE m.event_id IN (SELECT value FROM json_each(?)) AND m.file_id<>'' ORDER BY e.occurred_at DESC,m.rowid"""


def _names(db, row):
    """({every identifier: name} of a person, or of an organization's people; {the same: node id})."""
    nodes = [row['id']] if row['kind'] == 'person' else [r[0] for r in db.execute(
        "SELECT a FROM graph_links WHERE b=? AND kind='member'", (row['id'],))] if row['kind'] == 'org' else []
    names = {}
    for r in db.execute('SELECT id,name,info FROM graph_nodes WHERE id IN (SELECT value FROM json_each(?))', (json.dumps(nodes),)):
        for i in {r['id'], *(doc_shared.loads(r['info']).get('identifiers') or ())}:
            names[i] = r['name']
    return names, nodes


def _exchanged(r, meta, names, owner):
    """Whether a message's document is one of these people's: (it is, who sent it: '' for the owner, None unknown)."""
    kind = r['kind']
    if r['who']:
        return r['who'] in names, names.get(r['who'])
    if kind in of(timeline='email'):
        sender = next((a for _, a in mail_senders.addresses(meta.get('from'))), '')
        if 'email:' + sender in names:
            return True, names['email:' + sender]
        to = [a for _, a in mail_senders.addresses(meta.get('to')) if not owner.mine(a)]
        mine = mail_senders.owner_sent(meta, owner.mail_primaries) or owner.mine(sender)
        return mine and len(to) <= FEW and any('email:' + a in names for a in to), ''
    if kind == 'calendar.event':
        organizer = meta.get('organizer') if isinstance(meta.get('organizer'), dict) else {}
        by = str(organizer.get('email') or '').lower()
        others = [str(a.get('email') or '').lower() for a in meta.get('attendees') or () if isinstance(a, dict) and not a.get('self') and not a.get('resource')]
        others = [a for a in others if a and not owner.mine(a)]
        who = names.get('email:' + by)
        return who is not None or len(others) <= FEW and any('email:' + a in names for a in others), '' if organizer.get('self') or owner.mine(by) else who
    if _mine(r, meta, owner):
        return True, ''
    return True, next((names[i] for i in ('slack:' + str(meta.get('user_id') or ''), 'email:' + str(meta.get('from_email') or '')) if i in names),
                      next(iter(names.values())) if len(set(names.values())) == 1 else None)


def _mine(r, meta, owner):
    return (meta.get('from_me') is True or r['kind'] == 'slack.message' and meta.get('user_id') in owner.slack
            or r['kind'] in of(timeline='email') and mail_senders.owner_sent(meta, owner.mail_primaries))


def _sender(db, r, meta, owner):
    """Who sent a project's document, by name; '' for the owner, None when the message doesn't say."""
    if _mine(r, meta, owner):
        return ''
    ident = r['who'] or (r['kind'] == 'slack.message' and 'slack:' + str(meta.get('user_id') or ''))
    organizer = meta.get('organizer') if isinstance(meta.get('organizer'), dict) else {}
    if organizer.get('self'):
        return ''
    if organizer.get('email'):
        ident = 'email:' + str(organizer['email']).lower()
    node = graph.resolve(db, ident) if ident else None
    if node or ident:
        return node['name'] if node else None
    name, address = next(iter(mail_senders.addresses(meta.get('from'))), ('', ''))
    return name or (None if '@' in str(meta.get('from') or '') else meta.get('from')) or address or None


def _where(r, meta):
    """What a document without a name goes by: the subject of its mail or meeting, or its channel or group; None when
    that says nothing either."""
    if r['kind'] == 'slack.message':
        return '#' + meta['channel_name'] if meta.get('channel_name') and meta.get('conversation_type') in ('channel', 'public_channel', 'private_channel', 'group') else None
    if r['kind'] in of(timeline='chats'):
        return str(meta.get('chat_name') or '').strip()[:200] or None if meta.get('chat_kind') in ('group', 'channel') or str(meta.get('chat_id') or '').endswith('@g.us') else None
    subject = ' '.join(REPLY.sub('', str(r['subject'] or '')).split())[:200]
    return subject if doc_shared.named(subject) and subject != '(no subject)' else None


def shared(db, row, config, account_sides, side, limit=DOCS_SHOWN):
    """{file id: its row} of the documents exchanged with a record's people, or in a project's messages, each at its latest."""
    from machine.store import graph_history  # noqa: PLC0415 - the store imports the Graph
    graph_history.ensure(db)
    names, nodes = _names(db, row)
    project = row['kind'] == 'project'
    ids = [r[0] for r in db.execute(CARRYING, {'nodes': json.dumps([row['id']] if project else nodes), 'names': json.dumps(sorted(names)),
                                               'project': int(row['id'].split(':', 1)[1]) if project else -1, 'most': LOOKED})]
    out, said, owner, fits = {}, set(), None, on_side(db, account_sides, side)
    for n in range(0, len(ids), AT_ONCE):
        for r in db.execute(CARRIED, (json.dumps(ids[n:n + AT_ONCE]),)).fetchall():
            if not fits(r):
                continue
            attached = r['file_id'].startswith('file:')
            key = 'file:' + str(r['title']).casefold() if attached else r['file_id']
            if key in out and out[key]['title']:
                continue
            meta = doc_shared.loads(r['metadata'])
            owner = owner or graph.Owner(config, db)
            ours, by = (True, _sender(db, r, meta, owner)) if project else _exchanged(r, meta, names, owner)
            if not ours:
                continue
            title = r['title'] if not attached or doc_shared.named(r['title']) else None
            if key in out:  # listed at its latest, named by an earlier message
                out[key]['title'] = title
                continue
            if not attached and _gone(db, r['file_id']):
                continue
            title = title or (None if attached else _named_elsewhere(db, r, account_sides))
            where = None if title else _where(r, meta)
            out[key] = {'id': r['id'], 'title': title, 'in': where, 'at': _when(r, meta), 'url': r['url'] if str(r['url'] or '').startswith('https://') else None,
                        'source': r['source'] or 'source', 'by': by}
        if sum(1 for d in out.values() if d['title'] or d['in']) >= limit:
            break
    for key, d in list(out.items()):  # without a name or a subject it says nothing; one row for one subject
        if not d['title'] and (not d['in'] or d['in'] in said):
            del out[key]
        elif not d['title']:
            said.add(d['in'])
    return out


def _gone(db, file_id):
    """Whether a kept document was deleted or is no longer shared: its link in an old message leads nowhere."""
    return db.execute("SELECT min(deleted) FROM events WHERE kind='docs.page' AND source_id='page:'||?", (file_id,)).fetchone()[0] == 1


def _named_elsewhere(db, r, account_sides):
    """A file's title from another message, or the kept document itself, on this one's side."""
    side = account_sides.get(r['account_id'])
    fits = on_side(db, account_sides, side)
    for t in db.execute("SELECT m.title,e.account_id,e.id,e.kind,e.metadata FROM doc_mentions m CROSS JOIN events e ON e.id=m.event_id AND e.deleted=0 WHERE m.file_id=:file AND m.title IS NOT NULL "
                        "UNION ALL SELECT title,account_id,id,kind,metadata FROM events WHERE kind='docs.page' AND source_id='page:'||:file AND deleted=0", {'file': r['file_id']}):
        if t['title'] and account_sides.get(t['account_id']) == side and fits(t) == fits(r):
            return t['title']
    return None


def _when(r, meta):
    """When it was shared: a meeting still to come has its invite's day."""
    if r['kind'] != 'calendar.event':
        return r['occurred_at']
    made = str(meta.get('created') or '')
    if made and made < r['occurred_at']:
        return made
    return r['occurred_at'] if r['occurred_at'] < timeutil.clock().isoformat() else ''


def for_record(db, node, config, limit=DOCS_SHOWN):
    """The documents a record's page lists, newest first: [{'id', 'title', 'at', 'url', 'source'}] of the kept ones, and of
    the exchanged ones with 'by' (who shared it, '' the owner) and 'in' (what one without a name goes by), and of one that is there
    by meaning only 'why' (doc_meaning.why). A Work or
    Personal record lists only the documents on its side; one that is neither yet (both, or nothing to go on) all."""
    row = graph.resolve(db, node)
    if not row:
        return []
    account_sides = sides(config)
    side = record_side(db, node, account_sides)
    exchanged = shared(db, row, config, account_sides, side, limit)
    from machine.graph import doc_about, doc_meaning  # noqa: PLC0415 - they read this module's sides
    about = doc_about.of(db, row)
    certain = {**kept(db, {*_ids(db, node)}, account_sides, side), **doc_about.rows(db, about, account_sides, side)}
    near = doc_meaning.of(db, row, config)
    guessed = {k: d for k, d in doc_about.rows(db, list(near), account_sides, side).items() if k not in certain and k not in exchanged} if near else {}
    if guessed:
        doc_meaning.why(db, row, list(guessed.values()), near)
    for file_id, d in {**certain, **guessed}.items():
        have = exchanged.get(file_id)
        if have and have['at'] >= d['at']:
            have.update(title=d['title'] or have['title'], url=d['url'] or have['url'])  # its own title today
        else:
            exchanged[file_id] = d
    return sorted(exchanged.values(), key=lambda d: (d['at'], d['id']), reverse=True)[:limit]


def event_ids(value):
    """A to-do's event ids from its column, as ints ([] when unreadable)."""
    try:
        return [int(i) for i in json.loads(value or '[]')]
    except (TypeError, ValueError):
        return []


def todo_records(db, row):
    """The people and project a to-do is on (row: its event_ids and project): its signals' records, then its named
    project. Graph node ids, in order, once each."""
    nodes = [r[0] for r in db.execute("SELECT DISTINCT n.id FROM graph_events g JOIN graph_nodes n ON n.id=g.node_id "
                                      "WHERE g.event_id IN (SELECT value FROM json_each(?)) AND g.probable=0 AND n.kind IN ('person','project')",
                                      (json.dumps(event_ids(row['event_ids'])),))]
    if row['project']:
        named = db.execute('SELECT id FROM projects WHERE name=? COLLATE NOCASE', (row['project'],)).fetchone()
        nodes += ['project:' + str(named[0])] if named else []
    return list(dict.fromkeys(nodes))


def todo_docs(db, suggestion_id, limit=TODO_DOCS):
    """The documents on a to-do's people and its project (its signals' records, its named project), newest edit first:
    event ids for its preparation, whose area check (ObsidianApp.note_rows) decides which it may read."""
    row = db.execute('SELECT event_ids,project FROM suggestions WHERE id=?', (suggestion_id,)).fetchone()
    if not row:
        return []
    own = event_ids(row['event_ids'])
    ids = {i for n in todo_records(db, row) for i in _ids(db, n)} - set(own)
    if not ids:
        return []
    return [r[0] for r in db.execute("SELECT id FROM events WHERE kind=? AND deleted=0 AND id IN (SELECT value FROM json_each(?)) "
                                     "ORDER BY occurred_at DESC LIMIT ?", (KIND, json.dumps(sorted(ids)), limit))]
