"""Where each detail about someone comes from (docs/intelligence.md, "Where each detail comes from"): with `detail_sources` on,
every value a source gives is kept with its source, also one that loses against another's and one there was no place for (a
second phone number, an address, whose picture it is). `person_facts` keeps the value that counts, by the rules of
machine/sources/detail_rules.py; a person's page says where a value comes from when asked (machine/people/detail_page.py).

One row per person, detail, value's source and place it was read: the connected account, its record there (`ref`, a contact
or list row) or the message (`event_id`). A source that says something else changes its own row, never another's.

- `value`: sealed at rest (message_seal.DERIVED). A picture's is a fingerprint of the saved file.
- An organization has rows too, only from its people's signatures (machine/people/signature_details.py): `ref` is whose.
- `place`: the source's own label (PLACES: work, mobile) or where in the message it stood.
- `how`: a field of the source, one that says itself it is new (moved), code that read a message (`reader`: that code's version), AI, or the owner.
- `rank`: as in person_facts: the owner 3, their own words 2, a record about them 1, a look-up 0.
- `first_at`, `changed_at`, `seen_at`, `days`: first given, last changed at this source, last read, and on how many days.
  `changed_at` is empty where the source brought nothing new: another had that value already.

A look-up's details and the owner's own edits stay in their own tables (person_profiles, org_profiles, person_edits,
org_edits), which already say whose they are.

Deletion: a message's rows go with it, a Work Fleet's by account, a person's with them (machine/export/inventory.py LINKS).
Disconnecting an account keeps its rows, as it keeps the rest it brought in. Kept before the table: an account or a message
that isn't known stays empty, never a guess, and such a row goes with the person. Switched off, the table is emptied (clear):
an older release doesn't know it."""
import hashlib
import json

from machine import change_log

FLAG = 'detail_sources'
SCHEMA = ('CREATE TABLE IF NOT EXISTS detail_sources(id INTEGER PRIMARY KEY,identifier TEXT NOT NULL,field TEXT NOT NULL,value TEXT NOT NULL,'
          'rank INTEGER NOT NULL,source TEXT NOT NULL,account_id TEXT,ref TEXT,event_id INTEGER,place TEXT,how TEXT NOT NULL,reader INTEGER,'
          'first_at TEXT NOT NULL,changed_at TEXT,seen_at TEXT NOT NULL,days INTEGER NOT NULL DEFAULT 1)')
INDEXES = ('CREATE INDEX IF NOT EXISTS detail_sources_of ON detail_sources(identifier,field)',
           'CREATE INDEX IF NOT EXISTS detail_sources_event ON detail_sources(event_id) WHERE event_id IS NOT NULL',
           "CREATE INDEX IF NOT EXISTS detail_sources_signed ON detail_sources(identifier) WHERE source='signature'")
MANY = {'phones': 'phone', 'addresses': 'address'}  # what an offer calls all of a source's values: the detail they are kept as
LISTS = frozenset(MANY.values())  # details someone has several of: each value is a row of its own
PICTURE, LINK = 'picture', 'picture_link'  # a saved picture (its fingerprint), and a link to one
PLACES = frozenset({'home', 'work', 'mobile', 'main', 'other'})  # a source's label, else none: its own words can be anything
HOW = {'owner': 'owner', 'notes': 'ai', 'signature': 'code', 'automatic_reply': 'ai'}  # a source not here gives a field of its own
UNKNOWN = 'unknown'  # a picture saved before its source was kept


def ensure(db):
    db.execute(SCHEMA)
    for sql in INDEXES:
        db.execute(sql)
    have = {r[1] for r in db.execute('PRAGMA table_info(person_facts)')}
    if have:  # the account and message the value that counts was read with: a Graph from before them
        if 'account_id' not in have:
            db.execute('ALTER TABLE person_facts ADD COLUMN account_id TEXT')
        if 'event_id' not in have:
            db.execute('ALTER TABLE person_facts ADD COLUMN event_id INTEGER')
        db.execute('CREATE INDEX IF NOT EXISTS person_facts_event ON person_facts(event_id) WHERE event_id IS NOT NULL')


def kept(db):
    """Whether this database has the table, and the facts name their message."""
    return bool(db.execute("SELECT 1 FROM sqlite_master WHERE type='table' AND name='detail_sources'").fetchone()
                and db.execute("SELECT 1 FROM pragma_table_info('person_facts') WHERE name='event_id'").fetchone())


def read_in(db, events, accounts):
    """{identifier: {field}} of what was read in these messages (an index each) or with these accounts."""
    out = {}
    for ids, sql in ((events, 'SELECT identifier,field FROM detail_sources WHERE event_id IN (SELECT value FROM json_each(?1)) UNION '
                              'SELECT identifier,field FROM person_facts WHERE event_id IN (SELECT value FROM json_each(?1))'),
                     (accounts, 'SELECT identifier,field FROM detail_sources WHERE account_id IN (SELECT value FROM json_each(?1)) UNION '
                                'SELECT identifier,field FROM person_facts WHERE account_id IN (SELECT value FROM json_each(?1))')):
        for identifier, field in db.execute(sql, (json.dumps(sorted(ids)),)).fetchall() if ids else ():
            out.setdefault(identifier, set()).add(field)
    return out


def drop_read_in(db, events, accounts):
    # not a change: a deletion takes them, and the log's lines on them are emptied or go with it (change_log.empty_messages)
    db.execute('DELETE FROM detail_sources WHERE event_id IN (SELECT value FROM json_each(?))', (json.dumps(sorted(events)),))
    if accounts:
        # not a change: as above
        db.execute('DELETE FROM detail_sources WHERE account_id IN (SELECT value FROM json_each(?))', (json.dumps(sorted(accounts)),))


def fingerprint(data):
    return hashlib.blake2b(bytes(data), digest_size=16).hexdigest()


def address(line, **parts):
    """An address as kept: the line as the source has it, and its parts where the source gives them."""
    line = ', '.join(p for p in (' '.join(part.split()) for part in str(line or '').splitlines()) if p)[:300]
    parts = {k: ' '.join(str(v).split())[:120] for k, v in parts.items() if v}
    return json.dumps({'line': line, **parts}, sort_keys=True, ensure_ascii=False) if line else None


def same(field, a, b):
    """The same value, for a source that gives it again."""
    if field == 'phone':
        return ''.join(filter(str.isdigit, a)) == ''.join(filter(str.isdigit, b))
    if field == LINK:  # a signed link gets a new end at each read
        return a.partition('?')[0] == b.partition('?')[0]
    return a == b


def of(db, identifier, source=None):
    """{field: what every source says of it, or only this one, in the order it was first kept}."""
    cursor = db.execute('SELECT id,field,value,rank,source,account_id,ref,event_id,place,how,first_at,changed_at,seen_at,days FROM detail_sources '
                        'WHERE identifier=? AND (? IS NULL OR source=?) ORDER BY id', (identifier, source, source))
    names, out = [d[0] for d in cursor.description], {}
    for r in cursor:
        row = dict(zip(names, tuple(r)))
        out.setdefault(row['field'], []).append(row)
    return out


def said_of(db, identifier, source):
    """Every row of one source on someone or an organization."""
    return [r for found in of(db, identifier, source).values() for r in found]


def only_from(db, identifier, source, event, now, ref=None):
    """What a source said of someone in another message than this one goes (all of it without one), kept first in the log: the newest one says it
    all. ref: only the rows of that one. Returns their fields."""
    old = [r for r in said_of(db, identifier, source) if r['event_id'] != event and ref in (None, r['ref'])]
    for r in old:
        change_log.keep(db, 'detail_sources', {**r, 'identifier': identifier}, None, now, source, 'cleared')
    db.executemany('DELETE FROM detail_sources WHERE id=?', [(r['id'],) for r in old])
    return {r['field'] for r in old}


def drop_value(db, identifier, field, source, value, now):
    """One value a source gave of someone goes: it is kept for another now. Returns whether there was one."""
    old = [r for r in rows(db, identifier, field) if r['source'] == source and same(field, r['value'], value)]
    for r in old:
        change_log.keep(db, 'detail_sources', {**r, 'identifier': identifier}, None, now, source, 'cleared')
    db.executemany('DELETE FROM detail_sources WHERE id=?', [(r['id'],) for r in old])
    return bool(old)


def rows(db, identifier, field):
    return everyone(db, [identifier], (field,)).get(field) or []


def said_by(db, field, source, only=None):
    """[(identifier, when, value)] of what this source says of one field, about everyone or `only` one identifier."""
    if not kept(db):
        return []
    return db.execute('SELECT identifier,seen_at,value FROM detail_sources WHERE field=?1 AND source=?2 AND (?3 IS NULL OR identifier=?3)', (field, source, only)).fetchall()


def by_person(db, identifiers, source):
    """{identifier: {field: what this source says of it}} for a JSON list of identifiers."""
    cursor = db.execute('SELECT id,identifier,field,value,rank,source,account_id,ref,event_id,place,how,first_at,changed_at,seen_at,days FROM detail_sources '
                        'WHERE identifier IN (SELECT value FROM json_each(?)) AND source=? ORDER BY id', (identifiers, source))
    names, out = [d[0] for d in cursor.description], {}
    for r in cursor:
        row = dict(zip(names, tuple(r)))
        out.setdefault(row['identifier'], {}).setdefault(row['field'], []).append(row)
    return out


def everyone(db, identifiers, fields=None):
    """{field: rows} of a person by all their identifiers, or of many people for some fields; each row with its identifier."""
    cursor = db.execute('SELECT id,identifier,field,value,rank,source,account_id,ref,event_id,place,how,first_at,changed_at,seen_at,days FROM detail_sources '
                        'WHERE identifier IN (SELECT value FROM json_each(?)) AND (? IS NULL OR field IN (SELECT value FROM json_each(?))) ORDER BY id',
                        (json.dumps(sorted(identifiers)), *[None if fields is None else json.dumps(list(fields))] * 2))
    names, out = [d[0] for d in cursor.description], {}
    for r in cursor:
        row = dict(zip(names, tuple(r)))
        out.setdefault(row['field'], []).append(row)
    return out


def chosen(found, fact):
    """The row behind the value that counts, fact: person_facts' (value, source). None without one."""
    return max((r for r in found if fact and (r['source'], r['value']) == (fact[1], fact[0])), key=lambda r: (r['rank'], r['seen_at'], r['id']), default=None)


def _add(db, identifier, field, value, rank, source, first_at, changed_at, seen_at, account=None, ref=None, place=None, event=None, how=None):
    db.execute('INSERT INTO detail_sources(identifier,field,value,rank,source,account_id,ref,event_id,place,how,first_at,changed_at,seen_at) '
               'VALUES(?,?,?,?,?,?,?,?,?,?,?,?,?)',
               (identifier, field, value, int(rank), source, account, ref, event, place, how or HOW.get(source, 'field'), first_at, changed_at, seen_at))


def offered(db, identifier, field, values, rank, source, now, account=None, ref=None, picked=False, own=None, event=None):
    """What one source says now of one detail, all of it: [(value, its label or None)], [] when it says nothing any more.
    picked: the owner just chose these values. own: this source's rows of it, when the caller has them (of). event: the
    message it was read in, the latest one that says it; one message doesn't have all of someone's numbers. Call it before
    person_facts changes (change_log.says_again). Returns whether it said anything else than before."""
    other = False
    own, account, ref = of(db, identifier, source).get(field) or [] if own is None else own, account or None, str(ref) if ref else None
    mine = [r for r in own if (r['account_id'], r['ref']) == (account, ref)]
    # Kept before its account or record was known (fill): the same value is this one
    loose = [r for r in own if (r['account_id'], r['ref'], r['event_id']) == (None, None, None)] if account or ref else []
    if not values and not ref:
        mine += loose  # the source has one record of them, and it says nothing
    for value, place in values:
        place = place if place in PLACES else None
        row = next((r for r in mine + loose if same(field, r['value'], value)), None)
        if row or (mine and field not in LISTS):
            again, row = bool(row), row or mine[0]
            changed = now if picked or not again else row['changed_at']
            how = HOW.get(source) or ('picked' if picked else row['how'] if again else 'field')
            state = (value if not again or field == LINK else row['value'], int(rank), account, ref, event, place, how, changed)
            another = row['seen_at'][:10] != now[:10]
            if not again and field != LINK:  # what this source said before, kept first, also where another's counts
                change_log.keep(db, 'detail_sources', {**row, 'identifier': identifier}, value, now, source, event_id=event, rule='picked' if picked else None, account_id=account)
            if state != (row['value'], row['rank'], row['account_id'], row['ref'], row['event_id'], row['place'], row['how'], row['changed_at']):
                other = other or not again or (state[1], how, changed) != (row['rank'], row['how'], row['changed_at'])
                db.execute('UPDATE detail_sources SET value=?,rank=?,account_id=?,ref=?,event_id=?,place=?,how=?,changed_at=?,seen_at=?,days=? WHERE id=?',
                           (*state, now, row['days'] + another if again else 1, row['id']))
            elif another:  # the same again, which nearly every read is: the value isn't sealed anew
                db.execute('UPDATE detail_sources SET seen_at=?,days=days+1 WHERE id=?', (now, row['id']))
            mine, loose = [r for r in mine if r is not row], [r for r in loose if r is not row]
            continue
        known = any(r['rank'] >= rank and same(field, r['value'], value) for r in rows(db, identifier, field)) or change_log.says_again(db, identifier, field, source, value, rank)
        _add(db, identifier, field, value, rank, source, now, now if picked or not known else None, now, account, ref, place, event, 'picked' if picked and source not in HOW else None)
        other = True
    if mine and not (event and field in LISTS):
        for r in mine if field != LINK else ():
            change_log.keep(db, 'detail_sources', {**r, 'identifier': identifier}, None, now, source, 'cleared')
        db.executemany('DELETE FROM detail_sources WHERE id=?', [(r['id'],) for r in mine])
        other = True
    return other


def moved(db, identifier, field, source, at, account=None):
    """The item this source's value was just read in (offered) says itself that it is new: it changed that day."""
    # not a change: the value stays, only when and how it came
    db.execute("UPDATE detail_sources SET how='moved',changed_at=? WHERE identifier=? AND field=? AND source=? AND account_id IS ?",
               (at, identifier, field, source, account))


def gone(db, identifiers, field, source, now, keep=None):
    """A source's values of a detail are taken back under these identifiers (all but keep): an Undo, a cleared import."""
    change_log.keep_rows(db, 'detail_sources', db.execute(
        'SELECT * FROM detail_sources WHERE identifier IN (SELECT value FROM json_each(?)) AND field=? AND source=? AND identifier IS NOT ?',
        (json.dumps(sorted(identifiers)), field, source, keep)), now, source, 'undo')
    db.execute('DELETE FROM detail_sources WHERE identifier IN (SELECT value FROM json_each(?)) AND field=? AND source=? AND identifier IS NOT ?',
               (json.dumps(sorted(identifiers)), field, source, keep))


# --- what was kept before ---------------------------------------------------------------------------------------------

NEXT = ('SELECT identifier FROM (SELECT DISTINCT identifier FROM person_facts WHERE identifier>? ORDER BY identifier LIMIT ?) UNION '
        'SELECT identifier FROM (SELECT identifier FROM contact_photo_links WHERE identifier>? ORDER BY identifier LIMIT ?) UNION '
        'SELECT identifier FROM (SELECT identifier FROM person_photos WHERE identifier>? ORDER BY identifier LIMIT ?) ORDER BY 1 LIMIT ?')
ASKED = {'whatsapp': 'SELECT 1 FROM whatsapp_photo_asks WHERE identifier=? AND asked_at=?',
         'telegram': 'SELECT 1 FROM telegram_photo_asks WHERE identifier=? AND asked_at=?'}


def clear(db, limit=5000):
    """Switched off: empties the table, `limit` rows a write. Returns how many went."""
    # not a change: the table is given up whole
    return db.execute('DELETE FROM detail_sources WHERE id IN (SELECT id FROM detail_sources LIMIT ?)', (limit,)).rowcount


def fill(db, after, limit):
    """Rows for what was kept before the table, the next `limit` identifiers after `after`: each fact with its source,
    what another source's value replaced (`changes`), and saved pictures. Only adds what is missing: a row a source has
    already stays as it is. In a write of its own from its first read, so nobody deleted meanwhile comes back. Returns the
    last identifier, or None when there are no more."""
    if not db.in_transaction:
        db.execute('BEGIN IMMEDIATE')
    ids = [r[0] for r in db.execute(NEXT, (after, limit, after, limit, after, limit, limit))]
    tables = {r[0] for r in db.execute("SELECT name FROM sqlite_master WHERE type='table'")}
    for identifier in ids:
        if identifier.startswith(('logo:', 'pic:')):  # an organization's icon from its own site; a picture the owner set
            continue
        lost = _lost(db, identifier) if 'changes' in tables else {}
        for field, value, rank, source, seen_at in db.execute(
                'SELECT field,value,rank,source,seen_at FROM person_facts WHERE identifier=? ORDER BY field', (identifier,)).fetchall():
            others, at = lost.get(field) or ({}, None)
            have = rows(db, identifier, field)
            for other, (old, old_rank, old_seen, replaced) in others.items():
                if other != source and not any(r['source'] == other for r in have):
                    _add(db, identifier, field, old, old_rank, other, old_seen, min(old_seen, replaced), old_seen)
            if not any(r['source'] == source and same(field, r['value'], value) for r in have):
                _add(db, identifier, field, value, rank, source, at or seen_at, at or seen_at, seen_at)
        link = db.execute('SELECT url,chosen,source,seen_at,tried_at FROM contact_photo_links WHERE identifier=?', (identifier,)).fetchone()
        if link and not rows(db, identifier, LINK):
            _add(db, identifier, LINK, link[0], 1 + int(link[1]), link[2], link[3], link[3], link[3])
        photo = db.execute('SELECT data,saved_at FROM person_photos WHERE identifier=?', (identifier,)).fetchone()
        if photo and not rows(db, identifier, PICTURE):
            if link and link[4] == photo[1]:  # saved in the pass that tried this link
                source, rank = link[2], 1 + int(link[1])
            else:
                source, rank = next((s for s, sql in ASKED.items() if f'{s}_photo_asks' in tables and db.execute(sql, (identifier, photo[1])).fetchone()), UNKNOWN), 1
            _add(db, identifier, PICTURE, fingerprint(photo[0]), rank, source, photo[1], photo[1], photo[1])
    return ids[-1] if ids else None


def _lost(db, identifier):
    """{field: ({source: (its last value, rank, when read, when replaced)}, when the present value came)} from the kept
    changes: a value a source cleared itself is not among them."""
    out = {}
    for field, new, old_row, at in db.execute("SELECT field,new,old_row,at FROM changes WHERE node_id=? AND tbl='person_facts' ORDER BY id", (identifier,)):
        before = json.loads(old_row)
        others, _ = out.get(field) or ({}, None)
        if new is None:
            others.pop(before['source'], None)
        elif before['value']:
            others[before['source']] = (before['value'], before['rank'], before['seen_at'], at)
        out[field] = (others, at if new is not None else None)
    return out
