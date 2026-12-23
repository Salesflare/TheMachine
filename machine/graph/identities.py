"""Who: the identifiers on each signal, as a Graph build (graph.build) reads them. Mailings, warm-up
traffic, meeting rooms and people the owner deleted drop out; names, organizations senders give and
where each identifier shows up are counted. Where one value of several is kept, the latest message's is, whatever order
they are read in."""

import collections
import itertools
import math

from machine.graph import join_keys as graph_joins
from machine import mail_senders
from machine.sources import verified_sender
from machine.graph.core import (
    FLOOR, FREEMAIL, GENERIC_NAMES, HALF_LIFE, SOURCE_NAMES, account_side, forgotten, hidden, not_resources, org_from_name,
    owner_tz, person_name, plain_name, relayed, resources, room_like, self_records, thread_key, touches,
)
from machine.mail_senders import addresses, automated, list_unsubscribes, mass_mail, owner_kept, relay, unsubscribe_like
from machine.graph.units import fade_day, faded_days, units

# What the passes after this one read of a history row's metadata (graph.thread_key, machine/graph/chat_proof.py,
# machine/graph/sides.py): a history row keeps only these, so its opened message goes with old (tests/test_history_graph.py)
LATER = ('thread_id', 'channel_id', 'thread_ts', 'message_ts', 'chat_id', 'conversation_id', 'repo', 'number',
         'recurring_event_id', 'issue_id', 'task_id', 'file_id', 'comment_id', 'headline', 'created', 'updated')
SOURCES = frozenset(n.casefold() for n in SOURCE_NAMES)

def owner_wrote(kind, m, owner):
    """Who wrote a message used as evidence on a person or project."""
    if kind == 'gmail.message':
        return mail_senders.owner_sent(m, owner.mail_primaries)
    return ('SENT' in (m.get('labels') or ()) or bool(m.get('from_me')) or m.get('user_id') in owner.slack
            or any(a in owner.emails for _, a in addresses(m.get('from'))[:1]))


def sent_to(kind, m, owner):
    """The addresses the owner wrote to in a message (read_identities' wrote_to), or None."""
    if (kind == 'gmail.message' and mail_senders.owner_sent(m, owner.mail_primaries)
            and not automated(m)):
        return tuple(a for _, a in addresses(m.get('to')) + addresses(m.get('cc')))
    return None


def history_rows(rows, owner, reader):
    """History rows as read_identities takes them: (event id, account, kind, at, metadata packed small, unsubscribe-like,
    sent to). A row is opened here only (reading.Reader): what the steps before read_identities' main loop read is taken
    now, and that loop takes the rest, one row at a time, so a year of metadata as dicts (hundreds of MB at 240k rows) is
    never held whole. A row whose metadata is no JSON is left out."""
    out, same = [], reader.same
    for event_id, account_id, kind, at, text in rows:
        m = reader.opened(text)
        if m is not None:
            out.append((event_id, same(account_id, account_id), same(kind, kind), at, reader.packed(kind, m), unsubscribe_like(kind, m, owner),
                        sent_to(kind, m, owner)))
    return out


class Rules:
    """What, besides the message itself, decides who counts on it: people deleted for good, rooms, warm-up traffic, and
    who the owner's word or work is on. One reading for a full build and a touched one (machine/graph/lists.py)."""

    def __init__(self, db, owner):
        self.owner = owner
        self.kept = owner_kept(db)  # whoever the owner's word or work is on stays a person, whatever their mail looks like
        self.warmup = hidden(db)  # addresses there are a warm-up tool's traffic: nobody in the graph
        self.rooms = resources(db)  # meeting rooms and other things booked on invites: never people
        self.people_kept = not_resources(db)
        # A room by its address, or by the name kept for it (graph_names): its person leaves the graph at this build
        named_rooms = {r[0] for r in db.execute('SELECT node_id,name FROM graph_names') if str(r[0]).startswith('email:') and room_like('', r[1])}
        self.rooms |= {i for i in named_rooms if i not in self.people_kept}
        self.gone = forgotten(db)  # people the owner deleted permanently: never added again
        folded = set(self_records(db, owner))  # into About you at this build's publish: read as done, never joining anyone
        if folded:
            self.gone = (lambda forgot: lambda identifier: identifier in folded or forgot(identifier))(self.gone)

    def left_out(self, identifier, name):
        return (self.gone(identifier) or identifier in self.rooms or identifier.startswith('email:') and (
            identifier.rsplit('@', 1)[1] in self.warmup or identifier not in self.people_kept and room_like(identifier[6:], name)))

    def says(self, kind, m):
        """What a message says of people and companies besides who is on it: [(what, key, value)]. 'crm' and 'paying':
        a domain's name, as the CRM or Stripe has it; 'appears': where an address shows up, a hint for a review."""
        out = []
        crm = m.get('crm_account') if isinstance(m.get('crm_account'), dict) else None
        if crm and crm.get('domain') and crm.get('name') and '@' not in str(crm['name']):  # an address is no organization's name
            out.append(('crm', str(crm['domain']).lower(), str(crm['name'])))
        if kind in ('salesflare.email', 'salesflare.meeting', 'salesforce.opportunity', 'salesforce.task', 'salesforce.activity'):
            for c in m.get('contacts') or ():
                if isinstance(c, dict) and '@' in str(c.get('email') or ''):
                    out.append(('appears', 'email:' + str(c['email']).lower(),
                                f"a {kind.split('.')[0].title()} contact" + (' at ' + str(crm['name']) if crm and crm.get('name') else '')))
        elif kind in ('stripe.event', 'intercom.conversation'):
            billed = ' '.join(str(m.get('customer_name') or '').split()) if kind == 'stripe.event' else ''  # with "@": no name, no organization's
            for _, addr in addresses(relayed(kind, m).get('from'))[:1]:
                if addr.rsplit('@', 1)[1] in self.owner.domains or relay(addr):
                    continue  # a teammate answering support or sending an invoice
                out.append(('appears', 'email:' + addr, ('billed through Stripe' + (' as ' + billed if billed and '@' not in billed else ''))
                            if kind == 'stripe.event' else 'wrote to support (Intercom)'))
                if billed and '@' not in billed and addr.rsplit('@', 1)[1] not in FREEMAIL:
                    out.append(('paying', addr.rsplit('@', 1)[1], billed))
        return out

    def on(self, event_id, kind, m, wrote_to):
        """(who is on it as touches() gives them, why its sender is a mailing's or '', what else it says): the sender
        comes first when why says so. wrote_to: the addresses the owner wrote to."""
        facts = {}
        if kind == 'gmail.message':
            sender = next((a for _, a in addresses(m.get('from'))[:1]), None)
            if sender and not mail_senders.owner_sent(m, self.owner.mail_primaries):
                facts['sender'] = facts['from'] = 'email:' + sender
            if sender and (m.get('list_unsubscribe') or m.get('list_id') or automated(m)):
                facts['sender'], facts['listed'] = 'email:' + sender, True
        found = [t for t in touches(kind, m, self.owner, wrote_to) if not self.left_out(*t[:2])]
        why = ''
        if kind == 'gmail.message' and found and found[0][3] in ('them', 'seen') and not {event_id, found[0][0]} & self.kept:
            why = mass_mail(m, found[0][0][6:], found[0][1], org_from_name(found[0][1], found[0][0].rsplit('@', 1)[1]), wrote_to)
        if kind == 'linkedin.message' and isinstance(m.get('headline'), str) and m['headline'].strip() and not m.get('group'):
            facts['headline'] = True
        return found, why, facts


def count_name(names, said_orgs, identifier, name, times=1):
    """A name an identifier goes by in a message, and the company that name says ("Robin from Blue Harbor")."""
    if name and str(name).strip() and '@' not in str(name) and str(name).strip().casefold() not in GENERIC_NAMES:
        if person_name(name).casefold() not in SOURCES:  # "LinkedIn", "Slack": a channel's name, never a person's
            names[identifier][person_name(name)] += times
        if identifier.startswith('email:') and (org := org_from_name(name, identifier.rsplit('@', 1)[1])):
            said_orgs[identifier.rsplit('@', 1)[1]][org] += times


def read_identities(db, signals, old, owner, current, config, past):
    unsubscribes = list_unsubscribes(db, signals, owner, [r[0] for r in old if r[5]])
    rules = Rules(db, owner)
    tz = owner_tz(config)
    today = fade_day(current, tz)
    mailings = mail_senders.Hidden(FLOOR, lambda at: at.astimezone(tz).date(), units,  # the senders it leaves out
                                   lambda days: faded_days(days, today, HALF_LIFE['person'], math.inf))
    listed, wrote_to = set(), set()  # listed: addresses that sent mail a mailing system sent (List-Unsubscribe, List-Id, Precedence bulk): a shared inbox's sign
    sent = ((r[0], sent_to(r[2], r[4], owner)) for r in signals)
    for event_id, to in itertools.chain(sent, ((r[0], r[6]) for r in old)):
        if to is not None and event_id not in unsubscribes:
            wrote_to.update(to)

    # Who: identifiers per signal, joined into people.
    seen_message_ids = set()
    per_event, names, x_names = {}, collections.defaultdict(collections.Counter), {}
    crm_names, paying_names = {}, {}

    def latest(store, key, value, when):
        if key not in store or store[key][0] <= when:
            store[key] = (when, value)
    said_orgs = collections.defaultdict(collections.Counter)  # domain -> names its senders give it ("Robin from Blue Harbor")
    appears = collections.defaultdict(set)  # identifier -> where they show up: a hint for a review, never a role
    owner_events = set()
    headlines = set()  # LinkedIn conversations whose person has a headline (read at view time: it stays sealed in the signal)
    keys = graph_joins.Keys(config, owner, plain_name, account_side, FREEMAIL)  # which identities a name may join: never a shared address
    senders = collections.defaultdict(list)  # email identifier -> [(at, event id)] of mail it wrote: its own text may carry its number
    wrote = {}  # email identifier -> [last mail it wrote, last one whose sender its mail service checked or None]: which company they are at now
    same = {}.setdefault  # equal contacts are one tuple: the same person at the same weight, thousands of times
    called, elsewhere = set(), set()  # identifiers on the phone's calls, and on anything else: a number only calls show stays on the Machine
    for event_id, account_id, kind, at, m in itertools.chain(signals, ((*r[:4], r[4].take()) for r in old)):  # signals first: the same email as a signal and history counts as the signal
        if kind == 'gmail.message' and m.get('message-id'):
            if m['message-id'] in seen_message_ids:
                continue  # the same email in two mailboxes counts once
            seen_message_ids.add(m['message-id'])
        for what, key, value in rules.says(kind, m):
            if what == 'appears':
                appears[key].add(value)
            else:
                latest(crm_names if what == 'crm' else paying_names, key, value, (at, event_id))
        if event_id in unsubscribes:
            continue
        found, why, facts = rules.on(event_id, kind, m, wrote_to)
        if facts.get('listed'):
            listed.add(facts['sender'])
        found = [same(t, t) for t in found]
        if why:
            found = mailings.add(found, why, at)  # a mailing: its sender is no person, until the owner writes to them or shows them
        if not found:
            continue
        if facts.get('headline'):
            headlines.add('li:' + str(m['conversation_id']))
        per_event[event_id] = (kind, at, account_id, {k: m[k] for k in LATER if k in m} if event_id in past else m, found)
        (called if kind == 'android.call' else elsewhere).update(t[0] for t in found)
        keys.see(event_id, account_id, kind, m, found, *thread_key(kind, m))
        if kind == 'gmail.message' and found[0][3] in ('them', 'seen') and found[0][0].startswith('email:') and event_id not in past:
            senders[found[0][0]].append((at, event_id))
        if kind == 'gmail.message' and found[0][3] in ('them', 'seen') and at <= current and facts.get('from') == found[0][0]:
            last = wrote.setdefault(found[0][0], [at, None])
            last[0] = max(last[0], at)
            if m.get(verified_sender.KEY) is True:
                last[1] = max(last[1] or at, at)
        if any(role in ('owner', 'met') for _, _, _, role in found):
            owner_events.add(event_id)
        for identifier, name, _, _ in found:
            count_name(names, said_orgs, identifier, name)
            if identifier.startswith('x:') and m.get('screen_name') and not m.get('from_me'):
                latest(x_names, identifier, str(m['screen_name']), (at, event_id))
    mailings.settle()
    x_names, crm_names, paying_names = ({k: v for k, (_, v) in store.items()} for store in (x_names, crm_names, paying_names))
    return (rules.kept, mailings, listed, rules.warmup, rules.gone, per_event, names, x_names, crm_names, paying_names, said_orgs,
            appears, owner_events, headlines, keys, senders, wrote, called - elsewhere)
