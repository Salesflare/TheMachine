"""Kept documents and notes on the pages of the people, organizations and projects they are about, by their own words
(machine/graph/about_rules.py: no model, no network). Every kind machine/kinds.py calls notes: a Google Doc or Word file's
text, a Notion page, an Obsidian note.

- Kept: doc_about, one row per document and record; doc_about_state, which version of a document was read, against which
  names, and which wait to be read (read_at ''): a new or changed one is put there as it comes in. Both follow their
  document (triggers on events, whoever writes). The names are the number of the last change in them (doc_names.py).
- Read in the background (step, every ten minutes from machine/app/workers.py): new and changed documents first, newest
  first, then those read against other names than the Graph has now, at most once in AGAIN_HOURS each: of these only
  the ones with the words of a name that changed are read again, the others keep their answer. STEP documents a
  step, so at most HOUR an hour, PART in one write and a pause between, and none while a Do it or a review runs: nothing waits for it.
  Reading them is seconds of Python, so the service has it done in a process of its own (machine/steps_apart.py) and only writes. A large vault takes
  a few hours the first time (evals/doc-about/README.md has the numbers).
- Names: everyone in the Graph but the owner's own records and what The Machine's own tools are called (fact_links).
  Two records of one name at one organization are taken for one: the document is on both.
- Shown (doc_links.for_record): on the owner's own page only, on the record's side only: a Personal note is never on a
  Work page. An organization has what is about it and its people. Never in an agent's Graph read or the team's Graph."""
import collections
import datetime as dt
import json
import time

from machine import apart, kinds, stamps
from machine.graph import about_rules, doc_names
from machine import timeutil

KINDS = kinds.of(flag='notes')  # written out in the SQL below (a test holds them equal)
STEP = 500
HOUR = STEP * 6
PART = 25
PAUSE = .05
AGAIN_HOURS = 12
RULES = '1'  # raised when about_rules changes: every document is read again
SCHEMA = (
    'CREATE TABLE IF NOT EXISTS doc_about(node_id TEXT NOT NULL,event_id INTEGER NOT NULL,PRIMARY KEY(node_id,event_id))',
    'CREATE INDEX IF NOT EXISTS doc_about_event ON doc_about(event_id)',
    'CREATE TABLE IF NOT EXISTS doc_about_state(event_id INTEGER PRIMARY KEY,version INTEGER NOT NULL,names_hash TEXT NOT NULL,read_at TEXT NOT NULL)',
    'CREATE INDEX IF NOT EXISTS doc_about_state_read ON doc_about_state(read_at,names_hash,event_id)',
    "CREATE TRIGGER IF NOT EXISTS doc_about_event_new AFTER INSERT ON events WHEN new.deleted=0 AND (new.kind='docs.page' OR new.kind='notion.page' OR new.kind='obsidian.note') BEGIN "
    "INSERT INTO doc_about_state(event_id,version,names_hash,read_at) VALUES(new.id,0,'','') ON CONFLICT(event_id) DO UPDATE SET version=0,names_hash='',read_at=''; END",
    "CREATE TRIGGER IF NOT EXISTS doc_about_event_changed AFTER UPDATE OF version,deleted ON events WHEN new.deleted=0 AND (new.kind='docs.page' OR new.kind='notion.page' OR new.kind='obsidian.note') "
    "AND (new.version<>old.version OR old.deleted=1) BEGIN "
    "INSERT INTO doc_about_state(event_id,version,names_hash,read_at) VALUES(new.id,0,'','') ON CONFLICT(event_id) DO UPDATE SET version=0,names_hash='',read_at=''; END",
    'CREATE TRIGGER IF NOT EXISTS doc_about_event_deleted AFTER UPDATE OF deleted ON events WHEN new.deleted=1 BEGIN '
    'DELETE FROM doc_about WHERE event_id=new.id; DELETE FROM doc_about_state WHERE event_id=new.id; END',
    'CREATE TRIGGER IF NOT EXISTS doc_about_event_gone AFTER DELETE ON events BEGIN '
    'DELETE FROM doc_about WHERE event_id=old.id; DELETE FROM doc_about_state WHERE event_id=old.id; END',
    *doc_names.SCHEMA)
# the documents kept before these tables, once: each kind by its own index
FIRST = """INSERT OR IGNORE INTO doc_about_state(event_id,version,names_hash,read_at)
 SELECT id,0,'','' FROM events WHERE kind='docs.page' AND deleted=0 UNION ALL SELECT id,0,'','' FROM events WHERE kind='notion.page' AND deleted=0
 UNION ALL SELECT id,0,'','' FROM events WHERE kind='obsidian.note' AND deleted=0"""
WAITING = "SELECT event_id FROM doc_about_state WHERE read_at='' AND names_hash='' ORDER BY event_id DESC LIMIT ?"
OLDEST = "SELECT event_id FROM doc_about_state WHERE read_at>'' AND read_at<? AND names_hash<>? ORDER BY read_at LIMIT ?"


def ensure(db):
    new = not db.execute("SELECT 1 FROM sqlite_master WHERE name='doc_about_state'").fetchone()
    for sql in SCHEMA:
        db.execute(sql)
    if new:
        db.execute(FIRST)


def records(db, config):
    """([about_rules.Record], {id: every node id it stands for}) of the Graph's people, organizations and projects."""
    from machine.people import fact_links  # noqa: PLC0415 - it reads the Graph
    rows = db.execute("SELECT id,kind,name,info FROM graph_nodes WHERE kind IN ('person','org','project') ORDER BY id").fetchall()
    skip, tools = fact_links.own(db, config, rows), fact_links.tools()
    at = {r[0]: r[1] for r in db.execute("SELECT a,b FROM graph_links WHERE kind='member'")}
    team = collections.defaultdict(list)
    for r in db.execute('SELECT project_id,node_id FROM project_people'):
        team['project:' + str(r[0])].append(r[1])
    orgs = {'project:' + str(r[0]): 'org:' + r[1] for r in db.execute('SELECT id,org FROM projects WHERE org IS NOT NULL')}
    out, same, stands = [], {}, {}
    for r in rows:
        if r['id'] in skip or ' '.join(str(r['name'] or '').split()).casefold() in tools:
            continue
        ids = [r['id'], *(str(i) for i in json.loads(r['info'] or '{}').get('identifiers') or ())]
        emails = tuple(dict.fromkeys(i[6:].lower() for i in ids if i.startswith('email:')))
        domain = r['id'][4:] if r['kind'] == 'org' and '.' in r['id'] and not r['id'].startswith('org:named:') else ''
        record = about_rules.Record(r['id'], r['kind'], r['name'], emails, (domain,) if domain else (), at.get(r['id']),
                                    tuple(sorted(team.get(r['id'], ()))), (orgs[r['id']],) if r['id'] in orgs else ())
        key = (about_rules.key_of(record), record.org)
        if r['kind'] == 'person' and all(key) and key in same:  # one name at one organization: one person, known twice
            n = same[key]
            out[n] = out[n]._replace(addresses=out[n].addresses + emails)
            stands[out[n].id].append(r['id'])
            continue
        same[key] = len(out)
        stands[r['id']] = [r['id']]
        out.append(record)
    return out, stands


def read_at_change(mark):
    """The change of names (doc_names.py) a document was read at, or None: never, or by other rules."""
    rules, _, change = str(mark or '').partition('.')
    return int(change) if rules == RULES and change.isdecimal() else None


GRAPH_READ = ('graph_who', 'links_shared', 'project_people', 'projects')  # the counters (machine/stamps.py) of what records reads
LOOK_AGAIN = 3600  # seconds: the owner's own addresses and accounts, which records leaves out, have no counter
_nothing = {}  # {database: (the counters, the names' mark, when)} at the last look that found no document to read again


def look(db, config, todo, before, limit):
    """What a step finds, only reading: the waiting documents (todo) and, up to limit, those last read before `before` against
    other names, held against the names the Graph has now. In plain values, as it can come from another process
    (machine/steps_apart.py): the names' mark and the rows of them to write, {'about': [(document, version, record ids)],
    'same': [(document, version)] that keep their answer}. It ends early when a Do it or a review starts."""
    found, stands = records(db, config)
    names = about_rules.Names(found)
    change, rows = doc_names.changed(db, doc_names.looks(names, stands))
    mark, about, same = f'{RULES}.{change}', [], []
    if len(todo) < limit:
        todo = todo + [r[0] for r in db.execute(OLDEST, (before, mark, limit - len(todo)))]
    since = [read_at_change(r[0]) for r in db.execute('SELECT names_hash FROM doc_about_state WHERE event_id IN (SELECT value FROM json_each(?))', (json.dumps(todo),))]
    since = [n for n in since if n is not None]
    changes = doc_names.Changes(db, min(since), rows) if since else None
    for n in range(0, len(todo), PART):
        if n and apart.running(db, config):
            break
        for r in db.execute('SELECT e.id,e.version,e.title,e.body,e.metadata,s.version was,s.names_hash FROM events e LEFT JOIN doc_about_state s ON s.event_id=e.id '
                            'WHERE e.deleted=0 AND e.id IN (SELECT value FROM json_each(?))', (json.dumps(todo[n:n + PART]),)).fetchall():
            at = read_at_change(r['names_hash']) if r['was'] == r['version'] else None
            if at is not None and changes and not changes.touch(at, *words_in(r)):
                same.append((r['id'], r['version']))
            else:
                about.append((r['id'], r['version'], [i for record in read(names, r) for i in stands[record]]))
    return {'mark': mark, 'names': rows, 'about': about, 'same': same, 'none': not todo}


def look_here(store, *given):
    with store.connect() as db:
        return look(db, *given)


def step(store, config, limit=STEP, pause=PAUSE, look=look_here):
    """One background step. Returns how many documents were read, or keep their answer. look: who does the looking, None
    from it is nothing this time (the service's is steps_apart.documents_about: seconds of Python, so in a process of its own)."""
    before = (timeutil.clock() - dt.timedelta(hours=AGAIN_HOURS)).isoformat()
    with store.connect() as db:
        todo = [r[0] for r in db.execute(WAITING, (limit,))]
        due = db.execute("SELECT 1 FROM doc_about_state WHERE read_at>'' AND read_at<? LIMIT 1", (before,)).fetchone()
        if not todo and not due or apart.running(db, config) or not db.execute('SELECT 1 FROM graph_nodes LIMIT 1').fetchone():
            return 0
        counters, (last, mark, at) = stamps.stamp(db, GRAPH_READ), _nothing.get(str(store.path), (None, '', 0.0))
        if not todo and counters and counters == last and time.monotonic() - at < LOOK_AGAIN and not db.execute(OLDEST, (before, mark, 1)).fetchone():
            return 0  # the same names, and every document due was read against them: working them out took a second each time
    found = look(store, config, todo, before, limit)
    if found is None:
        return 0
    mark, about, same = found['mark'], found['about'], found['same']
    doc_names.keep(store.connect, found['names'])  # first: an answer is only worth something beside the names it was read against
    if found['none']:
        with store.connect() as db:
            doc_names.tidy(db, RULES + '.')
        _nothing[str(store.path)] = counters, mark, time.monotonic()
        return 0
    for n in range(0, max(len(about), len(same)), PART):
        with store.connect() as db:
            db.execute('BEGIN IMMEDIATE')
            now = timeutil.stamp()
            # one that changed meanwhile waits to be read again: its version there is 0 (the triggers above)
            db.executemany("UPDATE doc_about_state SET names_hash=?,read_at=? WHERE event_id=? AND version=? AND read_at>''", [(mark, now, i, version) for i, version in same[n:n + PART]])
            for event_id, version, nodes in about[n:n + PART]:
                if not db.execute('SELECT 1 FROM events WHERE id=? AND version=? AND deleted=0', (event_id, version)).fetchone():
                    continue  # deleted while it was read, or changed: it waits to be read again
                db.execute('DELETE FROM doc_about WHERE event_id=?', (event_id,))
                db.executemany('INSERT OR IGNORE INTO doc_about(node_id,event_id) VALUES(?,?)', [(i, event_id) for i in nodes])
                db.execute('INSERT OR REPLACE INTO doc_about_state(event_id,version,names_hash,read_at) VALUES(?,?,?,?)', (event_id, version, mark, now))
        time.sleep(pause)
    return len(about) + len(same)


def words_in(row):
    """(title, text, folder): the words of a document that say what it is about."""
    meta = json.loads(row['metadata'] or '{}') if isinstance(row['metadata'], str) else row['metadata'] or {}
    return meta.get('doc_title') or row['title'], row['body'], str(meta.get('folder') or '')


def read(names, row):
    return about_rules.judge(names, *words_in(row))


def of(db, row):
    """The event ids of what is about a record (graph.resolve's row): a person under any id they had, an organization with
    its people, a project."""
    ids = [row['id']]
    if row['kind'] == 'org':
        ids += [r[0] for r in db.execute("SELECT a FROM graph_links WHERE b=? AND kind='member'", (row['id'],))]
    elif row['kind'] == 'person':
        ids += json.loads(row['info'] or '{}').get('identifiers') or []
    return [r[0] for r in db.execute('SELECT DISTINCT event_id FROM doc_about WHERE node_id IN (SELECT value FROM json_each(?))', (json.dumps(ids),))]


MOST = 60  # a record's newest documents looked at for its page


def rows(db, ids, account_sides, side):
    """{file id: a page's row} of these documents, on a record's side, newest first."""
    out = {}
    if not ids:
        return out
    from machine.graph import doc_links  # noqa: PLC0415 - it reads this module
    fits = doc_links.on_side(db, account_sides, side)
    for r in db.execute('SELECT id,kind,account_id,source_id,occurred_at,title,metadata FROM events WHERE deleted=0 AND id IN (SELECT value FROM json_each(?)) '
                        'AND account_id IN (SELECT value FROM json_each(?)) ORDER BY occurred_at DESC,id LIMIT ?',
                        (json.dumps(ids), json.dumps([a for a, s in account_sides.items() if side not in ('work', 'personal') or s == side]), MOST)):
        if not fits(r):
            continue
        meta = json.loads(r['metadata'] or '{}') if isinstance(r['metadata'], str) else r['metadata'] or {}
        url = str(meta.get('source_url') or '')
        service = kinds.KINDS[r['kind']]['service']
        key, source = f"note:{r['id']}", service
        if service == 'docs':
            key, source = r['source_id'].removeprefix('page:'), 'word_page' if meta.get('provider') == 'microsoft' else 'google_doc_page'
        elif service == 'notion':
            key = r['source_id'].replace('-', '')
        title = ' '.join(str(meta.get('doc_title') or r['title'] or '').split())[:200]
        if title:
            out.setdefault(key, {'id': r['id'], 'title': title, 'at': r['occurred_at'], 'url': url if url.startswith('https://') else None, 'source': source})
    return out
