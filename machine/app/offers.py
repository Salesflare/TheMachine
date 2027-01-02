"""What The Machine could suggest to its owner in a conversation with a connected AI, and one memory of what they said to
it (docs/ai-connections.md, Suggestions). pick() gives at most one, worked out in plain code from what this Machine
already has; the AI in the conversation judges whether it helps with what the owner asked, and the owner decides.

What can be picked, strongest first:
- after the first look: a connection that stopped, no calendar, a source with evidence, and else WhatsApp, once, when
  the first look found to-dos or promises;
- in use: a source the request needed and that isn't connected (`wanted`), a setup that didn't finish, a source with
  evidence, then a mail cleanup (machine/routines/offers.py) or a routine with its preview ready (machine/routines/patterns.py).
Never Stay in touch (NEVER), and nothing without a reason.

When:
- one at a time, and never the same one twice in a conversation. Not every AI's app says which conversation a call is
  from: without that, what it was given in the last CONVERSATION hours counts as this one;
- "no" is final, in every AI and on the dashboard, until the owner brings it up themselves (raised());
- "not now" comes back only with new evidence (grew());
- no other cap: whether it helps now is the AI's to judge, and the owner's no ends it.

One memory: a no given on the dashboard (a row of the setup to-do closed with its ×, No thanks on a cleanup or a
routine) is read from where the dashboard keeps it, and a no given here is written there too, through that module's
own functions. An AI limited to Work or Personal gets only what its own area's accounts say (`accounts`), and no
routines (it can't list them); a no counts for both.

Keys name the thing, not its words: source:whatsapp, fix:<account id>, routine:newsletters, routine:<id>. Tables (this
module owns them): offers, what the owner said, and offers_shown, what each AI was given when and the count it rested
on. No message text, name or address in either."""
from __future__ import annotations

import datetime as dt
import hashlib

import json
from machine import own_addresses
from machine.routines import lookups_again, offers as routine_offers
from machine.routines import core as routines
from machine import services
from machine.app import setup_nudge
from machine.sources.suggest import suggestions
from machine.store.first_look import setup_closed

NEVER = ('touch',)  # routine templates never offered in a conversation: the owner finds them under Routines
MOMENTS = ('first_look', 'use')
CONVERSATION = dt.timedelta(hours=24)  # without a conversation id: what this AI was given since counts as the same one
MORE = 3  # new evidence: at least this many more signals than at "not now", and half as many again
STEPS = {'whatsapp': 'whatsapp', 'calendar': 'calendar'}  # sources with a row of their own on the setup to-do


def ensure(db):
    db.execute('CREATE TABLE IF NOT EXISTS offers(key TEXT PRIMARY KEY,state TEXT NOT NULL,kind TEXT,n INTEGER NOT NULL DEFAULT 0,'
               'via TEXT,at TEXT NOT NULL)')
    db.execute('CREATE TABLE IF NOT EXISTS offers_shown(key TEXT NOT NULL,via TEXT NOT NULL,conversation TEXT NOT NULL,kind TEXT NOT NULL,'
               'n INTEGER NOT NULL,at TEXT NOT NULL)')


def stamp(current):
    return current.astimezone(dt.timezone.utc).isoformat()


def marked(conversation):
    """The conversation's id as it is kept: a hash, '' when the AI's app gives none."""
    return hashlib.sha256(str(conversation).encode()).hexdigest()[:24] if conversation else ''


# --- what the owner said ------------------------------------------------------------------------------------------------

def rows_of(source):
    """The setup to-do's rows about a source (machine/app/setup_card.py): its own, its suggestion and its hint."""
    return ([STEPS[source]] if source in STEPS else []) + [f'hint-nudge-{source}', f'hint-nudge-retry-{source}', f'hint-source-{source}']


def dashboard_no(db, key):
    """When the owner said no to this on the dashboard, or None."""
    what, _, name = key.partition(':')
    if what == 'source':
        rows = ['setup:' + r for r in rows_of(name)]
        return db.execute("SELECT max(at) FROM milestones WHERE name IN (SELECT value FROM json_each(?))", (json.dumps(list(rows)),)).fetchone()[0]
    if what == 'routine' and name in routine_offers.KEYS:
        routine_offers.ensure(db)
        row = db.execute("SELECT coalesce(decided_at,updated_at) FROM routine_offers WHERE key=? AND status='declined'", (name,)).fetchone()
        return row[0] if row else None
    return None  # a routine's No thanks ends its suggestion: it isn't a candidate anymore


def said(db, key):
    """(state, kind, n) of the owner's last word on this: 'no', 'later', or None (never asked, or they raised it since)."""
    row = db.execute('SELECT state,kind,n,at FROM offers WHERE key=?', (key,)).fetchone()
    state, kind, n, at = tuple(row) if row else (None, None, 0, '')
    closed = dashboard_no(db, key)
    if closed and (state != 'raised' or dt.datetime.fromisoformat(closed) > dt.datetime.fromisoformat(at)):
        return 'no', kind, n
    return (None if state == 'raised' else state), kind, n


def grew(kind, n, was_kind, was_n):
    """Whether there is new evidence since a "not now" that rested on (was_kind, was_n)."""
    if kind == 'wanted':  # the owner's own request needs it again
        return True
    if kind == 'broken':  # n: when it stopped
        return n != was_n
    return n >= was_n + max(MORE, was_n // 2)


def answer(db, key, choice, via, current):
    """The owner's "no" (for good, here and on the dashboard) or "later" (until there is new evidence), said to the AI
    `via` (its connection's id)."""
    if choice not in ('no', 'later') or key.partition(':')[0] not in ('source', 'fix', 'routine') or not key.partition(':')[2]:
        raise ValueError('Unknown suggestion')
    ensure(db)
    shown = db.execute('SELECT kind,n FROM offers_shown WHERE key=? ORDER BY at DESC LIMIT 1', (key,)).fetchone()
    if choice == 'later' and said(db, key)[0] == 'no':
        return  # a no stays a no
    kind, n = tuple(shown) if shown else (None, 0)
    db.execute('INSERT OR REPLACE INTO offers(key,state,kind,n,via,at) VALUES(?,?,?,?,?,?)', (key, choice, kind, n, via, stamp(current)))
    if choice == 'no':
        tell_dashboard(db, key, current)


def tell_dashboard(db, key, current):
    """The no, where the dashboard keeps its own."""
    what, _, name = key.partition(':')
    if what == 'source':
        for row in rows_of(name):
            setup_closed(db, row, at=stamp(current))
    elif what == 'routine' and name in routine_offers.KEYS:
        routine_offers.decline(db, name, stamp(current))
    elif what == 'routine' and db.execute("SELECT 1 FROM routines WHERE id=? AND state='suggested'", (name,)).fetchone():
        routines.set_state(db, name, 'stopped', current, stamp(current))


def raised(db, key, current):
    """The owner brought it up themselves: an earlier no or "not now" no longer holds."""
    ensure(db)
    if said(db, key)[0]:
        db.execute("INSERT OR REPLACE INTO offers(key,state,kind,n,via,at) VALUES(?,'raised',NULL,0,NULL,?)", (key, stamp(current)))


def restored(db, step, current):
    """A closed row of the setup to-do is back (Undo, Show hidden): the owner brought its source up. 'all': every one."""
    ensure(db)
    for (key,) in db.execute("SELECT key FROM offers WHERE state IN ('no','later') AND key LIKE 'source:%'").fetchall():
        if step == 'all' or step in rows_of(key.partition(':')[2]):
            raised(db, key, current)


def declined_sources(db):
    """The sources the owner said no to in a conversation, for + Add's Suggested for you and the first look's ending."""
    ensure(db)
    return {key.partition(':')[2] for (key,) in db.execute("SELECT key FROM offers WHERE state='no' AND key LIKE 'source:%'")}


# --- what could be offered ----------------------------------------------------------------------------------------------

def offer(key, kind, n=0, **more):
    return {'key': key, 'kind': kind, 'n': n, **more}


def sources_with_evidence(db, tiles, accounts, failed, current, visible=None):
    """Sources not connected that this Machine has a signal for: a setup that didn't finish, then by how many signals."""
    open_ = [t for t in tiles if not t.get('connected')]
    names = {t['name'] for t in open_}
    out = [offer('source:' + name, 'unfinished', source=name) for name in failed if name in names]
    found = [(s['count'], s['name'], s['why']) for s in suggestions(db, open_, (), current, accounts, visible=visible)]
    if 'whatsapp' in names:
        mails = setup_nudge.whatsapp_mails(db, stamp(current - dt.timedelta(days=setup_nudge.DAYS)), accounts, visible=visible)
        if mails >= setup_nudge.ENOUGH:
            found.append((mails, 'whatsapp', 'mentions'))
    return out + [offer('source:' + name, why, n, source=name) for n, name, why in sorted(found, key=lambda f: (-f[0], f[1])) if name not in failed]


def routine_candidates(db, accounts, current, visible):
    """A mail cleanup whose counts hold, then routines whose preview is ready."""
    cleanup = routine_offers.view(db)
    if cleanup and visible is not None:
        counts = routine_offers.count(db, accounts, accounts, current, visible=visible, revisit=True)  # open only where offered
        n = routine_offers.worth(cleanup['key'], counts)
        cleanup = {**cleanup, 'n': n} if n else None
    out = [offer('routine:' + cleanup['key'], 'cleanup', cleanup['n'], routine=cleanup['key'])] if cleanup else []
    for row in db.execute("SELECT id,origin FROM routines WHERE state='suggested' ORDER BY updated_at").fetchall():
        if lookups_again.is_ours(row[1]):
            continue  # from the owner's searches: in their own app only
        out.append(offer('routine:' + row[0], 'routine', origin=str(row[1] or '')))
    return [o for o in out if o.get('routine') not in NEVER and o.get('origin', '').removeprefix('template:') not in NEVER]


def candidates(db, config, moment, current, tiles, accounts, broken, failed, found, wanted, visible, evidence_ids):
    """Every offer there is a reason for now, the strongest first (pick)."""
    by_name = {t['name']: t for t in tiles}
    out = []
    if moment == 'first_look':
        out += [offer('fix:' + account, 'broken', int(since.timestamp()) if since else 0, account=account, state=state) for account, state, since in broken]
        have = {a.get('service', 'gmail') for a in own_addresses.own_accounts(config)
                if evidence_ids is None or a['id'] in evidence_ids}
        if not have & set(services.of(group=services.CALENDAR)):
            outlook = 'outlook' in have and 'gmail' not in have
            name = next((n for n in (('outlook_calendar', 'calendar') if outlook else ('calendar', 'outlook_calendar')) if n in by_name), None)
            if name:
                out.append(offer('source:calendar', 'missing', source=name))
    elif wanted in by_name and not by_name[wanted].get('connected'):
        out.append(offer('source:' + wanted, 'wanted', source=wanted))
    out += sources_with_evidence(db, tiles, evidence_ids, () if accounts is not None else failed, current, visible)
    if moment == 'use':
        return out + (routine_candidates(db, evidence_ids, current, visible) if accounts is None else [])
    whatsapp = by_name.get('whatsapp')
    if whatsapp and not whatsapp.get('connected') and any((found or {}).values()):
        out.append(offer('source:whatsapp', 'first_look', source='whatsapp', found=dict(found)))
    return out


def may_offer(db, o, via, conversation, current):
    """Whether the owner's last word and this conversation leave room for it."""
    state, kind, n = said(db, o['key'])
    if state == 'no' or state == 'later' and not grew(o['kind'], o['n'], kind, n):
        return False
    if o['kind'] == 'first_look' and db.execute('SELECT 1 FROM offers_shown WHERE key=? LIMIT 1', (o['key'],)).fetchone():
        return False  # without evidence of its own: once
    mark = marked(conversation)
    if mark:
        return not db.execute('SELECT 1 FROM offers_shown WHERE key=? AND via=? AND conversation=? LIMIT 1', (o['key'], via, mark)).fetchone()
    return not db.execute('SELECT 1 FROM offers_shown WHERE key=? AND via=? AND at>? LIMIT 1',
                          (o['key'], via, stamp(current - CONVERSATION))).fetchone()


def pick(db, config, moment, current, *, via, tiles, conversation=None, accounts=None, broken=(), failed=(), found=None,
         wanted=None, visible=None, evidence_ids=None):
    """The one offer for this moment, or None: {key, kind, n, ...}. Nothing is written: shown() keeps that it was given.

    via: the AI's connection; conversation: its app's own id for this one, when it gives one. tiles: the sources this
    Machine can add ({name, label, connected}, as + Add lists them). accounts: the account ids of the AI's area, None
    when it sees both. broken: [(account id, state, since)] of connections the owner has to fix; failed: sources whose
    setup didn't finish; found: what the first look found in the AI's area ({'todos', 'promises'}); wanted: the source a
    request needed. visible and evidence_ids apply the connected AI's read rules, including when it sees both areas."""
    if moment not in MOMENTS:
        raise ValueError('Unknown moment')
    ensure(db)
    evidence_ids = accounts if evidence_ids is None else evidence_ids
    return next((o for o in candidates(db, config, moment, current, tiles, accounts, broken, failed, found, wanted, visible, evidence_ids)
                 if may_offer(db, o, via, conversation, current)), None)


def forget_shown(db, key, via):
    """It helped: the same one is welcome there again one day."""
    db.execute('DELETE FROM offers_shown WHERE key=? AND via=?', (key, via))


def shown(db, o, via, conversation, current):
    """This offer went to the AI `via`, in this conversation."""
    ensure(db)
    db.execute('INSERT INTO offers_shown(key,via,conversation,kind,n,at) VALUES(?,?,?,?,?,?)',
               (o['key'], via, marked(conversation), o['kind'], o['n'], stamp(current)))
