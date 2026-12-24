"""Kept documents and notes on the pages of the people, organizations and projects they are about, by their own words
(machine/graph/about_rules.py: no model, no network). Every kind machine/kinds.py calls notes: a Google Doc or Word file's
text, a Notion page, an Obsidian note.

- Kept: doc_about, one row per document and record; doc_about_state, which version of a document was read, against which
  names. Both go with their document (triggers on events, whoever writes).
- Read in the background (step, every ten minutes from machine/app/workers.py): new and changed documents first, newest
  first, then those read against other names than the Graph has now, at most once in AGAIN_HOURS each. STEP documents a
  step, so at most HOUR an hour, PART in one write and a pause between: the app never waits for it. A large vault takes
  a few hours the first time (evals/doc-about/README.md has the numbers).
- Names: everyone in the Graph but the owner's own records and what The Machine's own tools are called (fact_links).
  Two records of one name at one organization are taken for one: the document is on both.
- Shown (doc_links.for_record): on the owner's own page only, on the record's side only: a Personal note is never on a
  Work page. An organization has what is about it and its people. Never in an agent's Graph read or the team's Graph."""
import collections
import datetime as dt
import hashlib
import json
import time

from machine import kinds
from machine.graph import about_rules
import timeutil

KINDS = kinds.of(flag='notes')  # written out in the SQL below, each by its own index (a test holds them equal)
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
    'CREATE TRIGGER IF NOT EXISTS doc_about_event_deleted AFTER UPDATE OF deleted ON events WHEN new.deleted=1 BEGIN '
    'DELETE FROM doc_about WHERE event_id=new.id; DELETE FROM doc_about_state WHERE event_id=new.id; END',
    'CREATE TRIGGER IF NOT EXISTS doc_about_event_gone AFTER DELETE ON events BEGIN '
    'DELETE FROM doc_about WHERE event_id=old.id; DELETE FROM doc_about_state WHERE event_id=old.id; END')
NEW = """SELECT e.id,e.version FROM (
 SELECT id FROM events WHERE kind='docs.page' UNION ALL SELECT id FROM events WHERE kind='notion.page' UNION ALL SELECT id FROM events WHERE kind='obsidian.note') k
 CROSS JOIN events e ON e.id=k.id LEFT JOIN doc_about_state s ON s.event_id=e.id
 WHERE e.deleted=0 AND (s.event_id IS NULL OR s.version<>e.version) ORDER BY e.id DESC LIMIT ?"""
OLDEST = 'SELECT event_id FROM doc_about_state WHERE names_hash<>? AND read_at<? ORDER BY read_at LIMIT ?'


def ensure(db):
    for sql in SCHEMA:
        db.execute(sql)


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


def names_hash(found):
    return hashlib.sha256((RULES + repr(found)).encode()).hexdigest()[:16]


def step(store, config, limit=STEP, pause=PAUSE):
    """One background step. Returns how many documents were read."""
    before = (timeutil.clock() - dt.timedelta(hours=AGAIN_HOURS)).isoformat()
    with store.connect() as db:
        todo = [(r[0], r[1]) for r in db.execute(NEW, (limit,))]
        due = db.execute('SELECT 1 FROM doc_about_state WHERE read_at<? LIMIT 1', (before,)).fetchone()
        if not todo and not due or not db.execute('SELECT 1 FROM graph_nodes LIMIT 1').fetchone():
            return 0
        found, stands = records(db, config)
        mark = names_hash(found)
        if len(todo) < limit and due:
            ids = [r[0] for r in db.execute(OLDEST, (mark, before, limit - len(todo)))]
            todo += [(r[0], r[1]) for r in db.execute('SELECT id,version FROM events WHERE deleted=0 AND id IN (SELECT value FROM json_each(?))', (json.dumps(ids),))]
    names = about_rules.Names(found)
    for n in range(0, len(todo), PART):
        versions = dict(todo[n:n + PART])
        with store.connect() as db:
            rows = db.execute('SELECT id,version,title,body,metadata FROM events WHERE deleted=0 AND id IN (SELECT value FROM json_each(?))',
                              (json.dumps(list(versions)),)).fetchall()
        about = [(r['id'], r['version'], [i for record in read(names, r) for i in stands[record]]) for r in rows]
        with store.connect() as db:
            now = timeutil.stamp()
            for event_id, version, nodes in about:
                if not db.execute('SELECT 1 FROM events WHERE id=? AND deleted=0', (event_id,)).fetchone():
                    continue  # deleted while it was read
                db.execute('DELETE FROM doc_about WHERE event_id=?', (event_id,))
                db.executemany('INSERT OR IGNORE INTO doc_about(node_id,event_id) VALUES(?,?)', [(i, event_id) for i in nodes])
                db.execute('INSERT OR REPLACE INTO doc_about_state(event_id,version,names_hash,read_at) VALUES(?,?,?,?)', (event_id, version, mark, now))
        time.sleep(pause)
    return len(todo)


def read(names, row):
    meta = json.loads(row['metadata'] or '{}') if isinstance(row['metadata'], str) else row['metadata'] or {}
    return about_rules.judge(names, meta.get('doc_title') or row['title'], row['body'], str(meta.get('folder') or ''))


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
    for r in db.execute('SELECT id,kind,account_id,source_id,occurred_at,title,metadata FROM events WHERE deleted=0 AND id IN (SELECT value FROM json_each(?)) '
                        'AND account_id IN (SELECT value FROM json_each(?)) ORDER BY occurred_at DESC,id LIMIT ?',
                        (json.dumps(ids), json.dumps([a for a, s in account_sides.items() if side not in ('work', 'personal') or s == side]), MOST)):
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
