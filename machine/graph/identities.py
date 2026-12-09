"""Who: the identifiers on each signal, as a Graph build (graph.build) reads them. Mailings, warm-up
traffic, meeting rooms and people the owner deleted drop out; names, organizations senders give and
where each identifier shows up are counted.

History (machine/store/graph_history.py) is read once, a row at a time, into the build's temporary tables
(machine/graph/fold.py, fold_history), before the signals: whom the owner wrote to and which mails were unsubscribes
are known only once all of it is read. After the signals, replay goes through those tables in the same order and
counts each history row the way the signals were counted, holding no history row in Python."""

import collections
import functools
import sys
import threading

import graph_joins
import mail_senders
import verified_sender
from graph import (
    FLOOR, FREEMAIL, GENERIC_NAMES, HALF_LIFE, UNDATED, account_side, forgotten, hidden, not_resources, org_from_name,
    parse_time, person_name, plain_name, received, relayed, resources, room_like, self_records, thread_key, touches,
)
from machine.graph import fold as folding
from machine.store import graph_history
from mail_senders import addresses, automated, list_unsubscribes, mass_mail, owner_kept, relay, unsubscribe_like

CRM_KINDS = ('salesflare.email', 'salesflare.meeting', 'salesforce.opportunity', 'salesforce.task', 'salesforce.activity')


def sent_to(kind, m, owner):
    """The addresses the owner wrote to in a message (read_identities' wrote_to), or None."""
    if (kind == 'gmail.message' and ('SENT' in (m.get('labels') or ()) or any(a in owner.emails for _, a in addresses(m.get('from'))[:1]))
            and not automated(m)):
        return tuple(a for _, a in addresses(m.get('to')) + addresses(m.get('cc')))
    return None


def said(kind, m, owner):
    """What a message says about someone besides its identities, in order: ('crm', domain, its name), ('appears',
    identifier, where they show up: a hint for a review, never a role) and ('paying', domain, the name it pays under)."""
    out = []
    crm = m.get('crm_account') if isinstance(m.get('crm_account'), dict) else None
    if crm and crm.get('domain') and crm.get('name') and '@' not in str(crm['name']):  # an address is no organization's name
        out.append(('crm', str(crm['domain']).lower(), str(crm['name'])))
    if kind in CRM_KINDS:
        for c in m.get('contacts') or ():
            if isinstance(c, dict) and '@' in str(c.get('email') or ''):
                out.append(('appears', 'email:' + str(c['email']).lower(),
                            f"a {kind.split('.')[0].title()} contact" + (' at ' + str(crm['name']) if crm and crm.get('name') else '')))
    elif kind in ('stripe.event', 'intercom.conversation'):
        billed = ' '.join(str(m.get('customer_name') or '').split()) if kind == 'stripe.event' else ''  # with "@": no name, no organization's
        for _, addr in addresses(relayed(kind, m).get('from'))[:1]:
            if addr.rsplit('@', 1)[1] in owner.domains or relay(addr):
                continue  # a teammate answering support or sending an invoice
            out.append(('appears', 'email:' + addr, ('billed through Stripe' + (' as ' + billed if billed and '@' not in billed else ''))
                        if kind == 'stripe.event' else 'wrote to support (Intercom)'))
            if billed and '@' not in billed and addr.rsplit('@', 1)[1] not in FREEMAIL:
                out.append(('paying', addr.rsplit('@', 1)[1], billed))
    return out


def x_name(kind, m, found):
    """(identifier, screen name) facts of an X message: the last one read names them."""
    return [('x', t[0], m['screen_name']) for t in found if t[0].startswith('x:') and m.get('screen_name') and not m.get('from_me')]


def headline(kind, m):
    """A LinkedIn conversation whose person has a headline (read at view time: it stays sealed in the signal)."""
    return kind == 'linkedin.message' and isinstance(m.get('headline'), str) and m['headline'].strip() and not m.get('group')


def vote(found, names, said_orgs):
    """The names a message gives its identities, and the organizations their names say ("Robin from Blue Harbor")."""
    for identifier, name, _, _ in found:
        if name and str(name).strip() and '@' not in str(name) and str(name).strip().casefold() not in GENERIC_NAMES:
            names[identifier][person_name(name)] += 1
            if identifier.startswith('email:') and (org := org_from_name(name, identifier.rsplit('@', 1)[1])):
                said_orgs[identifier.rsplit('@', 1)[1]][org] += 1


class Parsed:
    """What folding a history row reads of it that depends on the row, the owner and the time zone alone (the rest,
    numbers and digests, is this build's), worked out once: kept with graph_history's opened row (parsed_rows), so a
    repeat build in this process works out only new or changed rows. The parsed metadata itself is never kept."""
    __slots__ = ('text', 'opened', 'm', 'ok', 'base', 'touches', 'list', 'extra')

    def __init__(self, text, opened):
        self.text, self.opened = text, opened
        self.m = self.ok = self.base = self.touches = self.list = self.extra = None

    def metadata(self):
        if self.m is None:
            self.m = self.opened(self.text)
        return self.m

    def get(self, key, work):
        """A rarer part (a mailing's verdict, an X name), by key: kept as pairs, as a row has one or two."""
        for k, value in self.extra or ():
            if k == key:
                return value
        value = work(self.metadata())
        self.extra = (*(self.extra or ()), (key, value))
        return value


_parsed, _parsed_lock = {}, threading.Lock()  # database file -> (owner and time zone, {event id: (opened row, Parsed)})


def parsed_rows(db, owner, tz, opened):
    """A history row's Parsed, as the last build in this process left it while the row, the owner and the time zone are
    the same (graph_history keeps an unchanged row as the same object), else new; and, at the build's end, keep(): this
    build's only (a deleted or changed row drops out), one database per process, as graph_history._opened."""
    key = (frozenset(owner.emails), frozenset(owner.team), frozenset(owner.domains), frozenset(owner.slack),
           frozenset(owner.handles), frozenset(owner.phones), str(tz))
    path = next((r[2] for r in db.execute('PRAGMA database_list') if r[1] == 'main'), '') if graph_history.KEEP else ''
    with _parsed_lock:
        last_key, last = _parsed.get(path, (None, {})) if path else (None, {})
    last = last if last_key == key else {}
    now = {}

    def parse(row):
        if not path:
            return Parsed(row[4], opened)  # a process that builds once (graph_apart's child): nothing kept
        hit = now.get(row[0]) or last.get(row[0])
        entry = hit if hit and hit[0] is row else (row, Parsed(row[4], opened))
        now[row[0]] = entry
        entry[1].opened = opened  # this build's parser, should a key be new
        return entry[1]

    def keep():
        if path:
            with _parsed_lock:
                _parsed.clear()
                _parsed[path] = (key, now)
    return parse, keep


def fold_history(fold, rows, owner, counted, kept, tz, parse, known, seen):
    """Each history row (graph_history.rows), parsed once, into the fold's tables (machine/graph/fold.py): its candidate
    identities as touches() gives them when the owner wrote to its sender (replay settles that), filtered as counted
    filters them, and what the passes after identities read of it, as numbers."""
    out, seq = fold.batch(), 0
    for row in rows:
        event_id = row[0]
        folded = fold_row(fold, row, p := parse(row), owner, counted, kept, tz, known, seen)
        p.m = None  # its parsed metadata goes with the row: only what the fold took of it stays
        if folded is None:
            continue  # no JSON: not counted
        seq += 1
        event, found, sent, facts = folded
        if sent:
            known.update(fold.words[a] for a in sent)
        seen.add(event[7])
        out['events'].append((seq, event_id, *event))
        out['touches'] += [(seq, pos, *t) for pos, t in enumerate(found)]
        out['sent'] += [(seq, a) for a in sent]
        out['facts'] += [(seq, pos, *f) for pos, f in enumerate(facts)]
        fold.flush(out)
    fold.flush(out, final=True)
    fold.read = seq


def refold(fold, db, owner, counted, kept, tz, parse, wrote_to):
    """Deferred mail (fold_row) whose sender the owner wrote to, read once more and folded in full, in place: the only
    history rows a build reads twice. How many: fold.reopened."""
    seqs = {event_id: seq for seq, event_id in fold.answered(wrote_to)}
    for row in graph_history.again(db, list(seqs)):
        fold.reopened += 1
        folded = fold_row(fold, row, p := parse(row), owner, counted, kept, tz, full=True)
        p.m = None
        if folded:
            fold.refilled(seqs[row[0]], folded)


def _shared(value):
    """One copy of a text kept for many rows (the same people and roles on row after row)."""
    if isinstance(value, str):
        return sys.intern(value)
    if isinstance(value, tuple):
        return tuple(map(_shared, value))
    return value


def _base(kind, occurred_at, owner, tz):
    """A row's own part of its fold: (its time as numbers, sender, message-id, thread key and whether exact, verified,
    listed, unsubscribe, recurring, created, updated, headline, sent, said)."""
    def work(m):
        at = parse_time(occurred_at)
        mail, calendar = kind == 'gmail.message', kind == 'calendar.event'
        listed = mail and (m.get('list_unsubscribe') or m.get('list_id') or automated(m))
        return (*folding.instant(at), at.astimezone(tz).date().toordinal(), at.date().toordinal(),
                _shared(received(m, owner)) if mail else None, m.get('message-id') if mail else None, *_shared(thread_key(kind, m)),
                int(m.get(verified_sender.KEY) is True),
                _shared(next(('email:' + a for _, a in addresses(m.get('from'))[:1]), None)) if listed else None,
                int(unsubscribe_like(kind, m, owner)), int(calendar and bool(m.get('recurring_event_id'))),
                folding.stamp(m.get('created'), parse_time) if calendar else (None, None),
                folding.stamp(m.get('updated'), parse_time) if calendar else (None, None),
                m['headline'] if isinstance(m.get('headline'), str) and m['headline'].strip() else None,
                tuple(map(_shared, sent_to(kind, m, owner) or ())), tuple(said(kind, m, owner)))
    return work


def _list(p):
    if p.list is None:
        p.list = (graph_joins.list_of(p.metadata()),)
    return p.list[0]


def fold_row(fold, row, p, owner, counted, kept, tz, known=frozenset(), seen=frozenset(), full=False):
    """One history row as numbers: (its fold_events columns after seq and event_id, its touches', sent's and facts'
    after seq and pos), or None for one that does not count. p: its Parsed (parsed_rows).

    A gated mail (a Promotions tab's, a bulk sender's) counts for nobody unless the owner wrote to its sender, which is
    known in full only after the stream: unless its sender is one the owner wrote to before it (known), its touches wait
    (deferred), and refold folds it in full (full) once its sender turns out to be one. Parsing every recipient of every
    such mail was most of a busy mailbox's build. A copy of a message met before (seen: the signals' message-ids, then
    history's as it is read) counts for nothing (fold.settle's dup): its touches wait too, until it turns out not to be."""
    event_id, account_id, kind, occurred_at, _ = row
    if p.ok is None:
        p.ok = p.metadata() is not None
    if not p.ok:
        return None
    number, digest = fold.number, fold.digest
    if p.base is None:
        p.base = _base(kind, occurred_at, owner, tz)(p.metadata())
    at_us, off, lday, sday, sender, message_id, key, exact, verified, listed, unsub, recurring, created, updated, \
        headline_text, sent_to_them, says = p.base
    mail = kind == 'gmail.message'
    msgid = digest(message_id) if mail else None
    deferred = 0 if full else 2 if msgid and msgid in seen else 1 if sender and sender[1] and sender[0] not in known else 0
    if not deferred and p.touches is None:
        p.touches = tuple(tuple(map(_shared, t)) for t in touches(kind, p.metadata(), owner, {sender[0]} if sender else frozenset()))
    found = [] if deferred else counted(p.touches)
    mass = ''
    if mail and found and found[0][3] in ('them', 'seen') and not {event_id, found[0][0]} & kept:
        mass = p.get(('mass', found[0][0], found[0][1]), lambda m: mass_mail(
            m, found[0][0][6:], found[0][1], org_from_name(found[0][1], found[0][0].rsplit('@', 1)[1]), frozenset()))
    event = (
        number(account_id), number(kind), at_us, off, lday, sday,
        int(kind in UNDATED), msgid, digest(key), int(exact),
        number('email:' + sender[0]) if sender else 0, verified, int(bool(sender and sender[1])),
        number(mass) if mass else 0, number(listed) if listed else 0, unsub,
        number(_list(p)) if found else 0, recurring, *created, *updated,
        number(headline_text) if headline_text else 0, deferred)
    me = 'email:' + sender[0] if sender else None
    touched = [(number(t[0]), number(t[1]), t[2], number(t[3]), int(t[0] == me)) for t in found]
    sent = [number(a) for a in sent_to_them]
    facts = list(says)
    if found and not mail:  # only mail is settled later: these count as soon as anyone on them does
        facts += p.get(('x', tuple(t[0] for t in found)), lambda m: x_name(kind, m, found) + (
            [('headline', 'li:' + str(m['conversation_id']), None)] if headline(kind, m) else []))
    return event, touched, sent, [(number(f), number(k), number(v)) for f, k, v in facts]


def replay(fold, wrote_to, mailings, keys, names, said_orgs, wrote, called, elsewhere, current):
    """History's rows that count, through what the signals went through, in the order read: whom the owner wrote to
    settled, mailings left out, then their names and joins counted. What remains of each goes to fold_found."""
    w, them, now = fold.words, fold.ids.get('them', -1), folding.instant(current)[0]
    rows = []
    for event, candidates in fold.candidates():
        seq, event_id, account, kind, at_us, off, key, exact, sender, verified, gated, mass, mailing_list = event
        answered = bool(sender) and w[sender][6:] in wrote_to
        if gated and not answered:
            continue  # a mailing system's mail: nobody, until the owner writes to its sender
        if sender and not answered:
            candidates =[(i, n, 0.15 if s and r == them else weight, r, s) for i, n, weight, r, s in candidates]
        found = [(w[i], w[n], weight, w[r]) for i, n, weight, r, _ in candidates]
        if mass and found[0][0][6:] not in wrote_to:
            found = mailings.add(found, w[mass], folding.at(at_us, off))  # a mailing: its sender is no person, until the owner writes to them or shows them
            candidates = candidates[1:]  # the touches after its sender
        if not found:
            continue
        kind = w[kind]
        (called if kind == 'android.call' else elsewhere).update(t[0] for t in found)
        keys.see(event_id, w[account], kind, w[mailing_list] or '', found, key, bool(exact))
        if kind == 'gmail.message' and sender == candidates[0][0] and found[0][3] in ('them', 'seen') and at_us <= now:
            at = folding.at(at_us, off)
            last = wrote.setdefault(found[0][0], [at, None])
            last[0] = max(last[0], at)
            if verified:
                last[1] = max(last[1] or at, at)
        vote(found, names, said_orgs)
        rows += [(seq, pos, *t[:4]) for pos, t in enumerate(candidates)]
        if len(rows) >= folding.BATCH:
            fold.found(rows)
            rows = []
    fold.found(rows, last=True)


def read_identities(db, signals, history, owner, current, config, tz, fold, opened):
    kept = owner_kept(db)  # whoever the owner's word or work is on stays a person, whatever their mail looks like
    warmup = hidden(db)  # addresses there are a warm-up tool's traffic: nobody in the graph
    rooms = resources(db)  # meeting rooms and other things booked on invites: never people
    people_kept = not_resources(db)
    # A room by its address, or by the name kept for it (graph_names): its person leaves the graph at this build
    named_rooms = {r[0] for r in db.execute('SELECT node_id,name FROM graph_names') if str(r[0]).startswith('email:') and room_like('', r[1])}
    rooms |= {i for i in named_rooms if i not in people_kept}
    gone = forgotten(db)  # people the owner deleted permanently: never added again
    folded = set(self_records(db, owner))  # into About you at this build's publish: read as done, never joining anyone
    if folded:
        gone = (lambda forgot: lambda identifier: identifier in folded or forgot(identifier))(gone)

    @functools.lru_cache(maxsize=65536)  # the same people come back on row after row (group mail)
    def counts(identifier, name):
        return not (identifier.startswith('email:') and identifier.rsplit('@', 1)[1] in warmup) and identifier not in rooms and not gone(identifier) \
            and not (identifier.startswith('email:') and identifier not in people_kept and room_like(identifier[6:], name))

    def counted(found):
        return [t for t in found if counts(t[0], t[1])]

    known, seen = set(), set()  # whom the owner wrote to so far and message-ids met: the signals', then history's (fold_row)
    for _, _, kind, _, m in signals:
        known.update(sent_to(kind, m, owner) or ())
        if kind == 'gmail.message':
            seen.add(fold.digest(m.get('message-id')))
    parse, keep = parsed_rows(db, owner, tz, opened)
    fold_history(fold, history, owner, counted, kept, tz, parse, known, seen)
    del known, seen
    unsubscribes = list_unsubscribes(db, signals, owner, fold.unsubscribe_like())
    fold.signal_ids(m['message-id'] for _, _, kind, _, m in signals if kind == 'gmail.message' and m.get('message-id'))
    fold.settle(unsubscribes)  # copies of one message, and unsubscribes
    mailings = mail_senders.Hidden(current, HALF_LIFE['person'], FLOOR)  # the senders it leaves out
    listed, wrote_to = set(), fold.sent(unsubscribes)  # listed: addresses that sent mail a mailing system sent (List-Unsubscribe, List-Id, Precedence bulk): a shared inbox's sign
    for event_id, _, kind, _, m in signals:
        to = sent_to(kind, m, owner)
        if to is not None and event_id not in unsubscribes:
            wrote_to.update(to)
    refold(fold, db, owner, counted, kept, tz, parse, wrote_to)
    keep()

    # Who: identifiers per signal, joined into people.
    seen_message_ids = set()
    per_event, names, x_names = {}, collections.defaultdict(collections.Counter), {}
    crm_names, paying_names = {}, {}
    said_orgs = collections.defaultdict(collections.Counter)  # domain -> names its senders give it ("Robin from Blue Harbor")
    appears = collections.defaultdict(set)  # identifier -> where they show up: a hint for a review, never a role
    owner_events = set()
    headlines = set()  # LinkedIn conversations whose person has a headline (read at view time: it stays sealed in the signal)
    keys = graph_joins.Keys(config, owner, plain_name, account_side, FREEMAIL)  # which identities a name may join: never a shared address
    senders = collections.defaultdict(list)  # email identifier -> [(at, event id)] of mail it wrote: its own text may carry its number
    wrote = {}  # email identifier -> [last mail it wrote, last one whose sender its mail service checked or None]: which company they are at now
    called, elsewhere = set(), set()  # identifiers on the phone's calls, and on anything else: a number only calls show stays on the Machine

    def take(facts):
        for field, key, value in facts:
            if field == 'crm':
                crm_names[key] = value
            elif field == 'appears':
                appears[key].add(value)
            elif field == 'paying':
                paying_names.setdefault(key, value)
            elif field == 'x':
                x_names[key] = value
            elif field == 'headline':
                headlines.add(key)

    for event_id, account_id, kind, at, m in signals:  # signals first: the same email as a signal and history counts as the signal
        if kind == 'gmail.message' and m.get('message-id'):
            if m['message-id'] in seen_message_ids:
                continue  # the same email in two mailboxes counts once
            seen_message_ids.add(m['message-id'])
        take(said(kind, m, owner))
        if event_id in unsubscribes:
            continue
        if kind == 'gmail.message' and (m.get('list_unsubscribe') or m.get('list_id') or automated(m)):
            listed |= {'email:' + a for _, a in addresses(m.get('from'))[:1]}
        found = counted(touches(kind, m, owner, wrote_to))
        if kind == 'gmail.message' and found and found[0][3] in ('them', 'seen') and not {event_id, found[0][0]} & kept and (why := mass_mail(
                m, found[0][0][6:], found[0][1], org_from_name(found[0][1], found[0][0].rsplit('@', 1)[1]), wrote_to)):
            found = mailings.add(found, why, at)  # a mailing: its sender is no person, until the owner writes to them or shows them
        if not found:
            continue
        if headline(kind, m):
            headlines.add('li:' + str(m['conversation_id']))
        per_event[event_id] = (kind, at, account_id, m, found)
        (called if kind == 'android.call' else elsewhere).update(t[0] for t in found)
        keys.see(event_id, account_id, kind, graph_joins.list_of(m), found, *fold.thread(thread_key(kind, m)))
        if kind == 'gmail.message' and found[0][3] in ('them', 'seen') and found[0][0].startswith('email:'):
            senders[found[0][0]].append((at, event_id))
        if kind == 'gmail.message' and found[0][3] in ('them', 'seen') and at <= current and addresses(m.get('from'))[0][1] == found[0][0][6:]:
            last = wrote.setdefault(found[0][0], [at, None])
            last[0] = max(last[0], at)
            if m.get(verified_sender.KEY) is True:
                last[1] = max(last[1] or at, at)
        if any(role in ('owner', 'met') for _, _, _, role in found):
            owner_events.add(event_id)
        vote(found, names, said_orgs)
        take(x_name(kind, m, found))
    del seen_message_ids
    # History, after the signals and in the order it was read (fold_history): what it says, then who is on it
    take(fold.facts())
    listed |= fold.listed()
    replay(fold, wrote_to, mailings, keys, names, said_orgs, wrote, called, elsewhere, current)
    return (kept, mailings, listed, warmup, gone, per_event, names, x_names, crm_names, paying_names, said_orgs,
            appears, owner_events, headlines, keys, senders, wrote, called - elsewhere)
