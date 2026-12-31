"""Details from the signatures people put under their own mails (docs/intelligence.md, "Email signatures"; config `signatures`, only
with `detail_sources` on). signature_block.py finds and reads a signature, this module says whose turn it is and keeps
what was read.

- One row per address someone writes from (signature_reads): waiting, or done with the fingerprint of the signature read last. Everyone
  who wrote is queued once; after that a new mail queues its sender. The newest mails are looked at again then, and only
  a signature that is not the one read before goes to the model.
- What is kept goes through detail_sources, as their own words, with the message it stands in: what the owner wrote wins, "Not right" stays,
  a deleted message takes its details along, and the newest signature takes the place of the one before it.
- A detail two people at one domain have in common is their organization's (signature_shared.py): each one's word for it is a row of
  the organization's, `ref` saying whose, and their own page no longer carries it.
- Small turns on the background model, BATCH signatures each, at most MOST in a run and MONTH in a calendar month (about 300 tokens each), so
  neither many contacts nor years of imported mail cost much at once. The people the owner writes to or meets go first, the closest first, then
  who wrote last (NEXT); a sender the Graph has as no person, or not yet, never. The rest wait. Never during a backup or in the fleet's busy hours."""
from __future__ import annotations

import datetime as dt
import json

import timeutil
from machine import feature_flags, forgotten_people, mail_senders, owner_identity, people_names, phone_numbers
from machine.people import signature_block, signature_shared
from machine.site_names import registrable
from machine.sources import detail_rules, detail_sources, enrichment

FLAG = 'signatures'
SOURCE = 'signature'
STATE = 'signatures'  # enrich_prefs: the last message looked at for a new sender
SPENT = 'signatures_month'  # enrich_prefs: the calendar month and how many the model read in it
OFF = 'off'  # there instead while what signatures gave is taken away
BATCH, MOST, MONTH, LOOK = 12, 48, 250, 300  # signatures a turn, a run and a month; addresses looked at in a run
NEW = 2000            # messages looked at for new senders in a run
MAILS, NEAR = 6, 40   # someone's latest mails read, of their latest messages
TRIES = 3
TIMEOUT = 120
BUSY = (dt.time(0, 30), dt.time(3, 30))  # UTC: the fleet's nightly work (machine/learning/private_out.py)
SCHEMA = ('CREATE TABLE IF NOT EXISTS signature_reads(identifier TEXT PRIMARY KEY,domain TEXT NOT NULL,at TEXT NOT NULL,event_id INTEGER,'
          "state TEXT NOT NULL DEFAULT 'wait',print TEXT,tries INTEGER NOT NULL DEFAULT 0)",
          "CREATE INDEX IF NOT EXISTS signature_reads_wait ON signature_reads(at) WHERE state='wait'",
          'CREATE INDEX IF NOT EXISTS signature_reads_event ON signature_reads(event_id) WHERE event_id IS NOT NULL')

# Who is next. `engaged`: the owner ever wrote to them or met them, imported history too (machine/graph/people.py)
WAITING = ("FROM signature_reads s JOIN graph_identifiers i ON i.identifier=s.identifier JOIN graph_nodes n ON n.id=i.node_id AND n.kind='person' "
           "WHERE s.state='wait'")
NEXT = (f"SELECT s.identifier,s.event_id,s.print {WAITING} ORDER BY coalesce(json_extract(n.info,'$.engaged'),0) DESC,"
        "CASE WHEN json_extract(n.info,'$.engaged') THEN n.strength END DESC,s.at DESC,s.identifier LIMIT ?")


def ensure(db):
    for sql in SCHEMA:
        db.execute(sql)


def _made(db):
    return db.execute("SELECT 1 FROM sqlite_master WHERE type='table' AND name='signature_reads'").fetchone()


def on(db, config):
    return feature_flags.on(config, FLAG) and enrichment.rules_on(db)


def _seen(db):
    """The last message looked at; '' before the first time, and once it was switched off."""
    return (enrichment.pref(db, STATE) or '').replace(OFF, '')


def _spent(db, current=None):
    """(this month, how many the model read in it)"""
    month = (current or timeutil.clock()).astimezone(dt.timezone.utc).strftime('%Y-%m')
    then, _, read_ = (enrichment.pref(db, SPENT) or '').partition(':')
    return month, int(read_) if then == month else 0


def due(db, current=None):
    """Whether someone's signature may be read now."""
    at = (current or timeutil.clock()).astimezone(dt.timezone.utc).time()
    if BUSY[0] <= at < BUSY[1] or _spent(db, current)[1] >= MONTH:
        return False
    seen = _made(db) and _seen(db)
    return not seen or bool(db.execute(f'SELECT 1 {WAITING} LIMIT 1').fetchone()) \
        or db.execute('SELECT coalesce(max(id),0) FROM events').fetchone()[0] > int(seen)


def public(domain):
    """A mail provider's: its addresses are no colleagues."""
    return domain in people_names.FREEMAIL or bool(enrichment.FREEMAIL.match(domain))


def _wait(db, found):
    """Queues these senders: [(address, when, event id or None)]; one that is waiting for a later mail keeps that."""
    rows = [('email:' + a, registrable(a.rpartition('@')[2]), at, event) for a, at, event in found if signature_shared.a_person({'email': a})]
    db.executemany("INSERT INTO signature_reads(identifier,domain,at,event_id) VALUES(?,?,?,?) ON CONFLICT(identifier) DO UPDATE SET "
                   "at=excluded.at,event_id=excluded.event_id,state='wait',tries=0 WHERE excluded.at>=signature_reads.at", rows)


def queue(db, owner=None):
    """Who has something to read: everyone in the Graph the first time, then who wrote since."""
    ensure(db)
    seen, top = _seen(db), db.execute('SELECT coalesce(max(id),0) FROM events').fetchone()[0]
    if not seen:
        db.execute('DELETE FROM signature_reads')  # what is left when it was switched off halfway: everyone is read again
        _wait(db, [(i[6:], at or '', None) for i, at in db.execute(
            "SELECT i.identifier,n.last_at FROM graph_nodes n JOIN graph_identifiers i ON i.node_id=n.id WHERE n.kind='person' AND i.identifier GLOB 'email:*'").fetchall()])
        enrichment.set_pref(db, STATE, str(top))
        return
    primary = owner.mail_primaries if owner is not None else ()
    found, last = [], int(seen)
    for last, kind, at, metadata in db.execute('SELECT id,kind,occurred_at,metadata FROM events WHERE id>? ORDER BY id LIMIT ?', (int(seen), NEW)).fetchall():
        m = json.loads(metadata or '{}') if kind == 'gmail.message' else None
        if m and not mail_senders.owner_sent(m, primary) and not mail_senders.automatic_answer(m) and (address := mail_senders.header_address(m.get('from'))):
            found.append((mail_senders.untagged(address), at, last))
    _wait(db, found)
    enrichment.set_pref(db, STATE, str(max(last, int(seen))))


def mails(db, identifier, event=None):
    """Their latest mails that they wrote themselves, the newest first: [{'body', 'subject', 'thread', 'event', 'at', 'account', 'name'}]. event: one the
    Graph may not have yet."""
    node = db.execute('SELECT node_id FROM graph_identifiers WHERE identifier=?', (identifier,)).fetchone()  # by itself, so the next follows its index
    ids = {r[0] for r in db.execute('SELECT event_id FROM graph_events WHERE node_id=? ORDER BY at DESC,event_id DESC LIMIT ?', (node[0], NEAR))} if node else set()
    out = []
    for e, at, account, title, metadata in db.execute(
            "SELECT id,occurred_at,account_id,title,metadata FROM events WHERE id IN (SELECT value FROM json_each(?)) AND +kind='gmail.message' AND +deleted=0 ORDER BY +occurred_at DESC",
            (json.dumps(sorted(ids | ({event} if event else set()))),)).fetchall():
        m = json.loads(metadata or '{}')
        if mail_senders.wrote(m, {identifier[6:]}) and not m.get('list_unsubscribe'):
            name = next((n for n, a in mail_senders.addresses(m.get('from')) if mail_senders.untagged(a) == identifier[6:]), '')
            out.append({'event': e, 'at': at, 'account': account, 'subject': title or '', 'thread': m.get('thread_id') or e, 'name': name})
        if len(out) == MAILS:
            break
    bodies = dict(db.execute('SELECT id,body FROM events WHERE id IN (SELECT value FROM json_each(?))', (json.dumps([m['event'] for m in out]),)).fetchall())
    return [{**m, 'body': bodies.get(m['event']) or ''} for m in out]


def prepare(db, config=None):
    """{'batches': [{'prompt', 'items': {number: what was found}}], 'asked': signatures sent}: who is next (NEXT)."""
    queue(db, owner_identity.Owner(config or {}, db))
    db.commit()  # nobody waits for the reading below
    gone, items, same, home = forgotten_people.check(db), [], [], phone_numbers.region_of(config)
    most = min(MOST, MONTH - _spent(db)[1])
    for identifier, event, had in db.execute(NEXT, (LOOK,)).fetchall():
        if len(items) >= most:
            break
        found = None
        if not gone(identifier):
            theirs = mails(db, identifier, event)
            sender = {'name': next((m['name'] for m in theirs if m['name'] and '@' not in m['name']), ''), 'email': identifier[6:]}
            found = signature_block.newest(theirs, sender)
        if not found or found['print'] == had:
            same.append((identifier, event))
            continue
        items.append({**found, 'identifier': identifier, 'sender': sender, 'event': event, 'home': home})
    db.executemany("UPDATE signature_reads SET state='done',tries=0 WHERE identifier=? AND event_id IS ?", same)  # unless a mail came meanwhile
    batches = [items[at:at + BATCH] for at in range(0, len(items), BATCH)]
    return {'asked': len(items), 'batches': [{'items': dict(enumerate(part, 1)), 'prompt': signature_block.prompt(
        [signature_block.item(n, i, i['sender'], home) for n, i in enumerate(part, 1)])} for part in batches]}


def read(reply, batch):
    return signature_block.read(reply, batch['items'])


def conclude(db, state, replies):
    """Keeps what the turns said, each signature by itself; one without an answer is asked again later, TRIES times at most."""
    kept = theirs = 0
    gone = forgotten_people.check(db)
    month, before = _spent(db)
    enrichment.set_pref(db, SPENT, f"{month}:{before + sum(len(b['items']) for b, said in zip(state['batches'], replies) if said is not None)}")
    for n, batch in enumerate(state['batches']):
        said = read(replies[n], batch) if n < len(replies) else {}
        for number, i in batch['items'].items():
            row = db.execute('SELECT event_id,tries FROM signature_reads WHERE identifier=?', (i['identifier'],)).fetchone()
            if not row or gone(i['identifier']) or not db.execute('SELECT 1 FROM events WHERE id=? AND deleted=0', (i['mail']['event'],)).fetchone():
                continue  # they or the message went meanwhile
            if number not in (said or {}):
                if n < len(replies):  # a turn that never ran counts for nobody
                    db.execute("UPDATE signature_reads SET tries=tries+1,state=CASE WHEN tries+1>=? THEN 'done' ELSE 'wait' END WHERE identifier=?", (TRIES, i['identifier']))
                continue
            details = signature_block.details(i, said[number], i['sender'], i['home'], public(registrable(i['sender']['email'].rpartition('@')[2])))
            keep(db, i['identifier'], details, i['mail'])
            db.execute("UPDATE signature_reads SET print=?,tries=0,event_id=CASE WHEN event_id IS ? THEN ? ELSE event_id END,state=CASE WHEN event_id IS ? THEN 'done' ELSE state END "
                       'WHERE identifier=?', (i['print'], i['event'], i['mail']['event'], i['event'], i['identifier']))
            theirs, kept = theirs + bool(details), kept + 1
    return {'read': kept, 'theirs': theirs, **({'error': 'no_answer'} if state['batches'] and not kept else {})}


# --- keeping ------------------------------------------------------------------------------------------------------------

def _org(identifier):
    domain = registrable(identifier.rpartition('@')[2])
    return None if public(domain) else 'org:' + domain


def _offer(db, identifier, fields, event, at, account):
    enrichment.offer_facts(db, [([identifier], fields, enrichment.STATED, None, event)], SOURCE, at, account=account)


def keep(db, identifier, details, mail):
    """What someone's newest signature says, in the place of what the one before it said."""
    event, at, account = mail['event'], mail['at'], mail['account']
    org, touched, mine = _org(identifier), [], signature_shared.values(details)
    code = enrichment.own_code(db)
    if org:
        before = [r for r in detail_sources.said_of(db, org, SOURCE) if r['ref'] == identifier]
        for field in signature_shared.FIELDS:
            values = [(v, place) for f, v, place in mine if f == field]
            own = [r for r in before if r['field'] == field]
            detail_sources.offered(db, org, field, values, enrichment.STATED, SOURCE, at, account, identifier, own=own, event=event)
        detail_sources.only_from(db, org, SOURCE, event, at, ref=identifier)
        touched = [(r['field'], r['value']) for r in before] + [(f, v) for f, v, _ in mine]
    rows = [(r['ref'], r['field'], r['value']) for r in detail_sources.said_of(db, org, SOURCE)] if org else []
    theirs = {(f, v) for f, v, _ in mine if len(signature_shared.shared(f, v, rows, code)) > 1}
    _offer(db, identifier, {
        'title': details.get('title') or '', 'company': details.get('company') or '', 'linkedin_url': details.get('linkedin_url') or '',
        'website': '' if ('website', details.get('website')) in theirs else details.get('website') or '',
        'phones': [p for p in details.get('phones') or () if ('phone', p[0]) not in theirs],
        'addresses': [(v, place) for f, v, place in mine if f == 'address' and (f, v) not in theirs]}, event, at, account)
    left = detail_sources.only_from(db, identifier, SOURCE, event, at)
    enrichment.settle(db, identifier, sorted(left), at)
    _colleague(db, org, identifier, touched, code)


def _colleague(db, org, identifier, touched, code):
    """Where a detail became the organization's with this signature, or is no longer, the one other person who has it follows: with
    two or more others it already was, and stays."""
    done = []
    for field, value in touched:
        if any(f == field and detail_rules.same(field, value, v, code) for f, v in done):
            continue
        done.append((field, value))
        rows = [r for r in detail_sources.said_of(db, org, SOURCE) if r['field'] == field and detail_rules.same(field, value, r['value'], code)]
        others = {r['ref'] for r in rows if r['ref'] != identifier}
        if len(others) != 1:
            continue
        other, row = others.pop(), next(r for r in rows if r['ref'] != identifier)
        if any(r['ref'] == identifier for r in rows):
            if detail_sources.drop_value(db, other, field, SOURCE, row['value'], row['seen_at']):
                enrichment.settle(db, other, [field], row['seen_at'])
        else:
            many = {'phone': 'phones', 'address': 'addresses'}.get(field)
            _offer(db, other, {many: [(row['value'], row['place'])]} if many else {field: row['value']}, row['event_id'], row['seen_at'], row['account_id'])


def of_org(db, node_id, wrong=None):
    """{'phone', 'address', 'website': [{'value', 'place', 'rows'}]} an organization's people have in common in their signatures, what most of
    them have first. wrong: what the owner said "Not right" to."""
    if not detail_sources.kept(db):
        return {}
    code, out = enrichment.own_code(db), {}
    rows = [r for r in detail_sources.said_of(db, node_id, SOURCE) if not detail_rules.not_right(r['field'], r['value'], (wrong or {}).get(r['field']) or (), code)]
    for field in signature_shared.FIELDS:
        groups = [g for g in detail_rules.groups(field, [r for r in rows if r['field'] == field], code) if len({r['ref'] for r in g}) > 1]
        for g in sorted(groups, key=lambda g: (-len({r['ref'] for r in g}), g[0]['value'])):
            best = max(g, key=lambda r: (str(r['seen_at']), r['id']))
            out.setdefault(field, []).append({'value': best['value'], 'place': next((r['place'] for r in g if r['place']), None), 'rows': g})
    return out


def clear(db, limit=150):
    """Switched off: what signatures gave goes, some people a write. Returns how many went; 0 when nothing is left."""
    if not _made(db) or not enrichment.pref(db, STATE):
        return 0
    ids = [r[0] for r in db.execute("SELECT DISTINCT identifier FROM detail_sources WHERE source='signature' LIMIT ?", (limit,))] if detail_sources.kept(db) else []
    now = timeutil.stamp()
    enrichment.set_pref(db, STATE, OFF)
    for identifier in ids:
        fields = detail_sources.only_from(db, identifier, SOURCE, None, now)
        if not identifier.startswith('org:') and enrichment.rules_on(db):
            enrichment.settle(db, identifier, sorted(fields), now)
    if not ids and not db.execute('DELETE FROM signature_reads WHERE identifier IN (SELECT identifier FROM signature_reads LIMIT ?)', (limit,)).rowcount:
        enrichment.set_pref(db, STATE, '')
    return len(ids)
