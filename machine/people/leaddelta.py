"""LeadDelta connections: their email addresses, phone, title and company, onto the people already in the Graph.

The connector (connectors/leaddelta.py) reads the owner's whole LeadDelta list, GET only, about once a day, and keeps
it here as it reads it (leaddelta_people, one row per connection and account): the name, email addresses, phones,
title, company and location LeadDelta has, when the row was first and last seen, and when LeadDelta stopped listing it
(gone_at; the row stays, as it cannot be read again).

After each full pass, match() puts what it found on the people the owner already deals with, and never makes a new
person:
- By email first: the one person in the Graph who has one of the connection's addresses. A shared inbox's address
  (sales@, info@), one two connections list, or one two people in the Graph have, matches nobody.
- Else by name, only when exactly one person in the Graph and exactly one connection have that full name.
What matches is kept as facts on that person (enrichment.offer_facts, source leaddelta, rank RECORD: a record about
them, so what they say on their own profiles wins): title, company, location and phone. A new title or company is
the same line on their page as a LinkedIn job change (job_news.moved), never twice for one move.

Each Graph build joins the addresses of a connection match() accepted to its person (join_groups,
machine/graph/joins.py), so a later email from one of them is that person from the first message on; a connection it
didn't match, or LeadDelta no longer lists, joins nothing. People deleted permanently get nothing: their rows are
emptied down to a marker (account and LeadDelta's id, deleted_at), and that connection is never read in again (forget)."""
from __future__ import annotations

import json
import re

from machine.people import crm, job_news
from machine.sources import enrichment
from machine.graph import core as graph
from machine import mail_senders

SCHEMA = ('CREATE TABLE IF NOT EXISTS leaddelta_people(account_id TEXT NOT NULL,id TEXT NOT NULL,name TEXT,emails TEXT NOT NULL,'
          'phones TEXT NOT NULL,title TEXT,company TEXT,location TEXT,node TEXT,matched_by TEXT,moved_from TEXT,'
          'first_at TEXT NOT NULL,seen_at TEXT NOT NULL,gone_at TEXT,deleted_at TEXT,PRIMARY KEY(account_id,id))')
LIVE = 'gone_at IS NULL AND deleted_at IS NULL'
SOURCE = 'leaddelta'
EMAIL = re.compile(r'[A-Za-z0-9._%+\'-]{1,64}@[A-Za-z0-9.-]{1,190}\.[A-Za-z]{2,24}')
MAX_EMAILS, MAX_PHONES = 5, 3


def ensure(db):
    db.execute(SCHEMA)


def emails_of(values):
    """Lowercase, valid, without repeats, at most MAX_EMAILS."""
    out = []
    for value in values or ():
        address = str(value or '').strip().lower()
        if EMAIL.fullmatch(address) and address not in out:
            out.append(address)
    return out[:MAX_EMAILS]


def phones_of(values):
    out = []
    for value in values or ():
        phone = enrichment.clean_fact('phone', str(value or ''))
        if phone and phone not in out:
            out.append(phone)
    return out[:MAX_PHONES]


def keep(db, account_id, rows, now):
    """Keeps one page of connections as LeadDelta lists them ({'id', 'name', 'emails', 'phones', 'title', 'company',
    'location'}). A new title or company keeps the old ones in moved_from until match() has noted the move. Someone
    deleted permanently (this connection, or any of their addresses) is not kept. Returns how many rows it kept."""
    ensure(db)
    gone = graph.forgotten(db)
    kept = 0
    for row in rows:
        emails, phones = emails_of(row.get('emails')), phones_of(row.get('phones'))
        if any(gone('email:' + e) for e in emails):
            continue
        job = {k: ' '.join(str(row.get(k) or '').split())[:120] or None for k in ('title', 'company', 'location')}
        had = db.execute('SELECT title,company,moved_from,deleted_at FROM leaddelta_people WHERE account_id=? AND id=?', (account_id, row['id'])).fetchone()
        if had and had['deleted_at']:
            continue
        moved = had['moved_from'] if had else None
        if had and not moved and (had['title'] or had['company']) and (
                folded(had['title']) != folded(job['title']) or folded(had['company']) != folded(job['company'])):
            moved = json.dumps({k: had[k] for k in ('title', 'company') if had[k]})
        db.execute('INSERT INTO leaddelta_people(account_id,id,name,emails,phones,title,company,location,moved_from,first_at,seen_at) '
                   'VALUES(?,?,?,?,?,?,?,?,?,?,?) ON CONFLICT(account_id,id) DO UPDATE SET name=excluded.name,emails=excluded.emails,'
                   'phones=excluded.phones,title=excluded.title,company=excluded.company,location=excluded.location,'
                   'moved_from=excluded.moved_from,seen_at=excluded.seen_at,gone_at=NULL',
                   (account_id, row['id'], ' '.join(str(row.get('name') or '').split())[:200] or None, json.dumps(emails), json.dumps(phones),
                    job['title'], job['company'], job['location'], moved, now, now))
        kept += 1
    return kept


def finish(db, account_id, pass_at, now):
    """A full pass is in: rows it didn't see again are marked gone (LeadDelta no longer lists them). Returns that count."""
    ensure(db)
    return db.execute(f'UPDATE leaddelta_people SET gone_at=? WHERE account_id=? AND seen_at<? AND {LIVE}', (now, account_id, pass_at)).rowcount


def folded(text):
    return graph.folded_words(text or '')


def index(db):
    """The Graph's people: {'emails': {address: node ids}, 'names': {full name: node ids}}."""
    emails, names = {}, {}
    for r in db.execute("SELECT id,name,info FROM graph_nodes WHERE kind='person'"):
        try:
            info = json.loads(r['info'] or '{}')
        except ValueError:
            continue
        for identifier in info.get('identifiers') or [r['id']]:
            if str(identifier).startswith('email:'):
                emails.setdefault(str(identifier)[6:].lower(), set()).add(r['id'])
        full = graph.plain_name(r['name'])
        if full:
            names.setdefault(full, set()).add(r['id'])
    return {'emails': emails, 'names': names}


def shared(address):
    """A shared inbox's address (sales@, info@, the company's name), never one person's."""
    domain = address.rpartition('@')[2]
    return mail_senders.shared_address(address, (enrichment.registrable(domain) or domain).split('.')[0])


def personal(rows):
    """The addresses of each of these connections that can only be that one person ({(account, id): [address]}): not a
    shared inbox's, and listed by no other connection."""
    lists = {(r['account_id'], r['id']): _list(r['emails']) for r in rows}
    listed = {}
    for emails in lists.values():
        for address in set(emails):
            listed[address] = listed.get(address, 0) + 1
    return {key: [e for e in emails if listed[e] == 1 and not shared(e)] for key, emails in lists.items()}


def pick(found, emails, full, twins):
    """(node id, 'email' or 'name') for one connection, or (None, None). emails: its personal addresses only."""
    by_email = set().union(*(found['emails'].get(e, set()) for e in emails)) if emails else set()
    if by_email:
        return (next(iter(by_email)), 'email') if len(by_email) == 1 else (None, None)
    people = found['names'].get(full, set()) if full else set()
    return (next(iter(people)), 'name') if len(people) == 1 and twins == 1 else (None, None)


def match(connect, now):
    """Matches every listed connection to the one person in the Graph it is, if any, and keeps what LeadDelta says on
    them: worked out first, then kept in writes of their own (enrichment.writes). Returns {'matched', 'changed', 'noted'}."""
    with connect() as db:
        ensure(db)
        crm.ensure(db)
    with connect() as db:
        found = index(db)
        rows = db.execute(f'SELECT * FROM leaddelta_people WHERE {LIVE}').fetchall()
    own = personal(rows)
    fulls = [graph.plain_name(r['name']) for r in rows]
    twins = {}
    for full in fulls:
        if full:
            twins[full] = twins.get(full, 0) + 1
    matched = changed = noted = 0
    for some in enrichment.writes([(r, *pick(found, own[(r['account_id'], r['id'])], full, twins.get(full, 0))) for r, full in zip(rows, fulls)]):
        with connect() as db:
            db.execute('BEGIN IMMEDIATE')
            gone = graph.forgotten(db)  # deleted for good since they were read
            for r, node, how in some:
                if not db.execute(f'SELECT 1 FROM leaddelta_people WHERE account_id=? AND id=? AND {LIVE}', (r['account_id'], r['id'])).fetchone() or node and gone(node):
                    continue
                if node:
                    matched += 1
                    phones = json.loads(r['phones'] or '[]')
                    offer = {'name': r['name'] or '', 'title': r['title'] or '', 'company': r['company'] or '', 'location': r['location'] or '', 'phone': phones[0] if phones else '',
                             **({'phones': phones} if len(phones) > 1 else {})}
                    changed += enrichment.offer_facts(db, [([node], offer, enrichment.RECORD, r['id'])], SOURCE, now, account=r['account_id'])
                    if r['moved_from']:
                        new = {k: r[k] for k in ('title', 'company') if r[k]}
                        noted += bool(new) and job_news.moved(db, node, new, now, 'leaddelta', r['account_id'], old=json.loads(r['moved_from']), now=now) in ('new', 'older')
                db.execute('UPDATE leaddelta_people SET node=?,matched_by=?,moved_from=NULL WHERE account_id=? AND id=?', (node, how, r['account_id'], r['id']))
    return {'matched': matched, 'changed': changed, 'noted': noted}


def join_groups(db):
    """[(name, node, [email identifiers])] for a Graph build to join (machine/graph/joins.py): only connections LeadDelta
    still lists that match() put on one person (node), by an address of theirs and not by their name alone, who has an address that isn't a shared inbox's, with their
    personal addresses (personal) that no other person in the Graph has (graph_identifiers). [] before the first read."""
    if not db.execute("SELECT 1 FROM sqlite_master WHERE type='table' AND name='leaddelta_people'").fetchone():
        return []
    rows = db.execute(f"SELECT account_id,id,name,node,emails FROM leaddelta_people WHERE {LIVE} AND coalesce(matched_by,'')<>'name' ORDER BY account_id,id").fetchall()
    if not any(r['node'] for r in rows):
        return []
    own, out = personal(rows), []

    def owners(identifier):
        return {x[0] for x in db.execute('SELECT node_id FROM graph_identifiers WHERE identifier=?', (identifier,))}

    for r in rows:
        theirs = [x[0] for x in db.execute('SELECT identifier FROM graph_identifiers WHERE node_id=?', (r['node'],))]
        if not r['node'] or all(i.startswith('email:') and shared(i[6:]) for i in theirs):
            continue  # not matched, or matched to a shared inbox's record: nothing joins it
        ids = ['email:' + e for e in own[(r['account_id'], r['id'])] if owners('email:' + e) <= {r['node']}]
        if ids:
            out.append((r['name'], r['node'], ids))
    return out


def counts(db, account_id):
    """For the connection's card: how many connections it lists, and how many are people in the Graph."""
    ensure(db)
    row = db.execute(f'SELECT count(*),count(node) FROM leaddelta_people WHERE account_id=? AND {LIVE}', (account_id,)).fetchone()
    return {'connections': row[0], 'people': row[1]}


def _list(text):
    try:
        found = json.loads(text or '[]')
    except ValueError:
        return []
    return [x for x in found if isinstance(x, str)] if isinstance(found, list) else []


def forget(db, ids, now):
    """Delete permanently (graph.delete_person): the rows of this person, by their match or an address of theirs only
    that one contact lists, emptied down to a marker (the account, LeadDelta's id for them and deleted_at), so keep never reads them in again."""
    if not db.execute("SELECT 1 FROM sqlite_master WHERE type='table' AND name='leaddelta_people'").fetchone():
        return 0
    ids = set(ids)
    emails = {i[6:].lower() for i in ids if i.startswith('email:')}
    rows = db.execute('SELECT account_id,id,node,emails FROM leaddelta_people WHERE deleted_at IS NULL').fetchall()
    own = personal(rows)  # an address another contact lists too says nothing about whose contact this is
    drop = [(r['account_id'], r['id']) for r in rows if r['node'] in ids or emails & set(own[(r['account_id'], r['id'])])]
    when = str(now)
    db.executemany("UPDATE leaddelta_people SET name=NULL,emails='[]',phones='[]',title=NULL,company=NULL,location=NULL,node=NULL,"
                   'matched_by=NULL,moved_from=NULL,first_at=?,seen_at=?,deleted_at=? WHERE account_id=? AND id=?',
                   [(when, when, when, *key) for key in drop])
    return len(drop)
