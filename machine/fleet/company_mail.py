"""The owner's work mail with one company: which messages have an address at its domain in From or To. A team brief's line
asks for it on its to-do and in each brief round (brief_todos.py), and SQLite answers it by reading From and To of every
mail there is: one to two seconds of a core on a mailbox of some years, for each build of the to-do list.

Kept per company, and exact: a later look reads only the mail that came in since the last one (ids only
go up) and leaves out what was deleted. A mail from before that starts to match (brought back, other people or another
time on it) moves the counter stamps.MAIL_MOVED, and the company's mail is looked for from the start again.

Also saved in the database now and then (save: ids and times, in fleet_meta), so a start goes on from there. Without that,
the first to-do list after each start read every mail once per company, half a minute with the database not in memory."""
import collections
import hashlib
import json
import threading

from machine import stamps

SIZE = 64  # companies kept: the lines of the briefs there are now
CHUNK = 200
SAVE_EVERY = 1000  # new messages since the last save: the next start reads a few times that at most
SAVED = 'company_mail:'  # fleet_meta
_MATCH = ("SELECT occurred_at,id FROM events WHERE kind='gmail.message' AND deleted=0 AND account_id IN (SELECT value FROM json_each(?)) "
          "AND (instr(lower(json_extract(metadata,'$.from')),?)>0 OR instr(lower(json_extract(metadata,'$.to')),?)>0)")  # plain keys
_MATCH_TO = _MATCH + ' AND id<=?'
# the + keeps SQLite on the ids: it has no statistics and went through every mail for the few new ones
_MATCH_NEW = ("SELECT occurred_at,id FROM events WHERE id>? AND id<=? AND +kind='gmail.message' AND deleted=0 AND +account_id IN (SELECT value FROM json_each(?)) "
              "AND (instr(lower(json_extract(metadata,'$.from')),?)>0 OR instr(lower(json_extract(metadata,'$.to')),?)>0)")
_KEPT, _WRITTEN, _LOCK = collections.OrderedDict(), {}, threading.Lock()  # _WRITTEN: the counter and the last id of what is saved


def _found(db, accounts, domain, after=None, top=None):
    values = (json.dumps(list(accounts)), '@' + domain, '@' + domain)
    rows = (db.execute(_MATCH, values) if top is None else db.execute(_MATCH_NEW, (after, top, *values)) if after
            else db.execute(_MATCH_TO, (*values, top)))
    return [(r[0] or '', r[1]) for r in rows]


def _saved_as(accounts, domain):
    return SAVED + hashlib.sha256(json.dumps([sorted(accounts), domain]).encode()).hexdigest()[:32]


def _before(db, key):
    """(the counter, the last id read, its rows) of what is known of this company: kept, or saved before the last start."""
    with _LOCK:
        if key in _KEPT:
            return _KEPT[key]
    row = db.execute('SELECT value FROM fleet_meta WHERE key=?', (_saved_as(*key[1:]),)).fetchone()
    if not row:
        return None
    moved, top, rows = json.loads(row[0])
    _WRITTEN[key] = moved, top
    return moved, top, [tuple(r) for r in rows]


def save(db, wanted):
    """What is kept of these companies [(accounts, domain)] in the database, when it says enough more than what is there.
    The others' goes: no open line is about them. Reads no mail."""
    at = stamps.mail_moved(db)
    if at is None:
        return
    keys = {(at[0], tuple(sorted(a)), d) for a, d in wanted}
    new = {}
    for key in keys:
        with _LOCK:
            kept = _KEPT.get(key)
        there = _WRITTEN.get(key)
        if not kept or there and there[0] == kept[0] and there[1] <= kept[1] < there[1] + SAVE_EVERY:
            continue
        new[key] = kept
    from machine.fleet import core as fleet  # noqa: PLC0415 - it imports this, through brief_todos
    fleet.keep_company_mail(db, {_saved_as(*k[1:]): json.dumps(v) for k, v in new.items()}, [_saved_as(*k[1:]) for k in keys])
    _WRITTEN.update({k: v[:2] for k, v in new.items()})
    for key in _WRITTEN.keys() - keys:
        _WRITTEN.pop(key, None)


def _all(db, accounts, domain):
    """Every (time, id) of it, newest first; some may be deleted since (live)."""
    # the counter before the rows: a change in between is counted later than what is kept, and read again next time
    at = stamps.mail_moved(db)
    if at is None:  # no counter, or inside someone's own transaction: read, not kept
        return sorted(_found(db, accounts, domain), reverse=True)
    key = (at[0], tuple(sorted(accounts)), domain)
    before = _before(db, key)
    top = db.execute('SELECT coalesce(max(id),0) FROM events').fetchone()[0]
    if before and before[0] == at[1] and before[1] <= top:
        new = _found(db, accounts, domain, before[1], top) if before[1] < top else []
        rows = sorted([*before[2], *new], reverse=True) if new else before[2]
    else:
        rows = sorted(_found(db, accounts, domain, 0, top), reverse=True)
    with _LOCK:
        _KEPT[key] = (at[1], top, rows)
        _KEPT.move_to_end(key)
        while len(_KEPT) > SIZE:
            _KEPT.popitem(last=False)
    return rows


def prepare(db, accounts, domains):
    """Several companies at once, before a round asks about each: those not kept yet are looked for in one read of the
    mail, where each took its own. The answers are _all's; without this call it finds them by itself."""
    accounts, at = tuple(sorted(accounts)), stamps.mail_moved(db)
    if at is None or not accounts:
        return
    missing = [d for d in sorted({str(d).lower() for d in domains if d}) if (_before(db, (at[0], accounts, d)) or (None,))[0] != at[1]][:SIZE]
    if len(missing) < 2:
        return
    top = db.execute('SELECT coalesce(max(id),0) FROM events').fetchone()[0]
    found = {d: [] for d in missing}
    # OFFSET 0 keeps this a read of its own: From and To are opened once for each mail, not once for each company
    for when, event_id, who in db.execute(
            "SELECT occurred_at,id,who FROM (SELECT occurred_at,id,lower(coalesce(json_extract(metadata,'$.from'),'')||char(10)||coalesce(json_extract(metadata,'$.to'),'')) who "
            f"FROM events WHERE kind='gmail.message' AND deleted=0 AND account_id IN ({','.join('?' * len(accounts))}) AND id<=? LIMIT -1 OFFSET 0) "
            'WHERE ' + ' OR '.join(['instr(who,?)>0'] * len(missing)), (*accounts, top, *('@' + d for d in missing))):
        for domain in missing:
            if '@' + domain in who:
                found[domain].append((when or '', event_id))
    with _LOCK:
        for domain, rows in found.items():
            _KEPT[at[0], accounts, domain] = (at[1], top, sorted(rows, reverse=True))
            _KEPT.move_to_end((at[0], accounts, domain))
        while len(_KEPT) > SIZE:
            _KEPT.popitem(last=False)


def _live(db, rows):
    here = {r[0] for r in db.execute("SELECT id FROM events WHERE id IN (SELECT value FROM json_each(?)) AND deleted=0 AND +kind='gmail.message'",
                                     (json.dumps([i for _, i in rows]),))}
    return [r for r in rows if r[1] in here]


def newest(db, accounts, domain, limit):
    """The ids of the newest `limit` mails with this company, newest first."""
    rows, found = _all(db, accounts, domain), []
    for n in range(0, len(rows), CHUNK):
        found += _live(db, rows[n:n + CHUNK])
        if len(found) >= limit:
            break
    return [i for _, i in found[:limit]]


def days(db, accounts, domain, since):
    """The days (YYYY-MM-DD) with mail with this company after `since`, in order."""
    rows = [r for r in _all(db, accounts, domain) if r[0] > since]
    return sorted({at[:10] for at, _ in _live(db, rows)})
