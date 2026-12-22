"""One day of history as the Graph counts it: rows in, a compact summary out. The border the experiment measures: this
Python and the Rust in rust/ take the same input and give the same summary, so "do less" (reuse a day's summary,
days.py) and "Rust" (make a summary faster) are measured apart.

open_day(rows, opened) -> Day: the day's rows, opened once.
Day.scan(owner)        -> what other days need to know of it: {'msg': [[event, message-id]], 'wrote': [addresses the owner
                          wrote to], 'unsub': [event ids that could be unsubscribes]}
Day.sums(ctx)          -> the summary (plain lists, dicts, strings and whole numbers: JSON), people by their place in 'ids'

The rules are today's (graph.touches, mail_senders, graph_joins.Keys.see); the loop is identities.read_identities' own,
for history rows. ctx carries what a row's meaning depends on beyond the row and the owner."""
import datetime as dt

import graph
import mail_senders
import verified_sender
from graph import FREEMAIL, GENERIC_NAMES, UNDATED, org_from_name, person_name, plain_name, relayed, room_like, thread_key, touches
from graph_joins import CRM_KINDS, LIST_ID
from mail_senders import addresses, automated, mass_mail, relay, unsubscribe_like
from machine.graph.identities import LATER, SOURCES, sent_to
from machine.graph.units import PAIR_UNIT, units

EPOCH = dt.datetime(1970, 1, 1, tzinfo=dt.timezone.utc)
MICRO = dt.timedelta(microseconds=1)


class Everything:
    def __contains__(self, item):
        return True


class Context:
    """What decides a row's meaning besides the row. Its days compare only the part that touches them (days.py)."""

    def __init__(self, owner, wrote_to, kept, rooms, people_kept, warmup, gone, current, tz, side_of_account):
        self.owner, self.wrote_to, self.kept, self.rooms, self.people_kept = owner, wrote_to, kept, rooms, people_kept
        self.warmup, self.gone, self.current, self.tz, self.side_of_account = warmup, gone, current, tz, side_of_account


class Day:
    def __init__(self, rows):
        self.rows = rows  # [(event id, account, kind, at, time as stored, metadata dict)], in the build's order

    def scan(self, owner):
        msg, wrote, unsub = [], [], []
        for event_id, _, kind, _, _, m in self.rows:
            if kind == 'gmail.message':
                if m.get('message-id'):
                    msg.append([event_id, m['message-id']])
                if unsubscribe_like(kind, m, owner):
                    unsub.append(event_id)
                to = sent_to(kind, m, owner)
                if to:
                    wrote.append([event_id, list(to)])
        return {'msg': msg, 'wrote': wrote, 'unsub': unsub}

    def sums(self, ctx, skip):
        """skip: event ids that count for nothing here (the same email counted already elsewhere, unsubscribes)."""
        owner, wrote_to, everything = ctx.owner, ctx.wrote_to, Everything()
        place, ids, extra, seen = {}, [], {}, set()
        names, orgs, x_names, crm, paying, appears = {}, {}, {}, {}, {}, []
        listed, headlines, called, elsewhere = {}, {}, {}, {}
        sides, lists, carried, groups, threads, named = {}, {}, {}, [], {}, []
        wrote, mailings = {}, {}
        days, roles, last, accounts, coming = {}, {}, {}, {}, {}
        pairs, big, events, future = {}, [], [], False
        mailers, mailer_events = {}, []  # senders of mail that looks like a mailing: only for them the owner's word (kept) decides

        def at_place(identifier):
            i = place.get(identifier)
            if i is None:
                i = place[identifier] = len(ids)
                ids.append(identifier)
            return i
        for event_id, account, kind, at, _, m in self.rows:
            mail = kind == 'gmail.message'
            if mail and m.get('message-id'):
                if m['message-id'] in seen or event_id in skip.get('copy', ()):
                    continue
                seen.add(m['message-id'])
            c = m.get('crm_account') if isinstance(m.get('crm_account'), dict) else None
            if c and c.get('domain') and c.get('name') and '@' not in str(c['name']):
                crm[str(c['domain']).lower()] = str(c['name'])
            if kind in ('salesflare.email', 'salesflare.meeting', 'salesforce.opportunity', 'salesforce.task', 'salesforce.activity'):
                for one in m.get('contacts') or ():
                    if isinstance(one, dict) and '@' in str(one.get('email') or ''):
                        appears.append(['email:' + str(one['email']).lower(),
                                        f"a {kind.split('.')[0].title()} contact" + (' at ' + str(c['name']) if c and c.get('name') else '')])
            elif kind in ('stripe.event', 'intercom.conversation'):
                billed = ' '.join(str(m.get('customer_name') or '').split()) if kind == 'stripe.event' else ''
                for _, addr in addresses(relayed(kind, m).get('from'))[:1]:
                    if addr.rsplit('@', 1)[1] in owner.domains or relay(addr):
                        continue
                    appears.append(['email:' + addr, ('billed through Stripe' + (' as ' + billed if billed and '@' not in billed else ''))
                                    if kind == 'stripe.event' else 'wrote to support (Intercom)'])
                    if billed and '@' not in billed and addr.rsplit('@', 1)[1] not in FREEMAIL:
                        paying.setdefault(addr.rsplit('@', 1)[1], billed)
            if event_id in skip.get('unsub', ()):
                continue
            sender = addresses(m.get('from'))[:1] if mail else ()
            if mail and (m.get('list_unsubscribe') or m.get('list_id') or automated(m)) and sender:
                listed['email:' + sender[0][1]] = 1
            all_touched = touches(kind, m, owner, wrote_to)
            if mail and not all_touched:  # bulk mail nobody answered: it would count once the owner writes to them
                for t in touches(kind, m, owner, everything):
                    extra[t[0]] = 1
            found = []
            for t in all_touched:
                i = t[0]
                if (i.startswith('email:') and i.rsplit('@', 1)[1] in ctx.warmup or i in ctx.rooms or ctx.gone(i)
                        or i.startswith('email:') and i not in ctx.people_kept and room_like(i[6:], t[1])):
                    extra[i] = 1
                    continue
                if i.startswith('email:') and i in ctx.people_kept and room_like(i[6:], t[1]):
                    extra[i] = 1
                found.append(t)
            why = mass_mail(m, found[0][0][6:], found[0][1], org_from_name(found[0][1], found[0][0].rsplit('@', 1)[1]), wrote_to) \
                if mail and found and found[0][3] in ('them', 'seen') else ''
            if why:
                mailers[found[0][0]] = 1
                mailer_events.append(event_id)
            if why and not {event_id, found[0][0]} & ctx.kept:
                name, when = found[0][1] or '', at.isoformat()
                row = mailings.setdefault(found[0][0], [0, {}, ['', ''], None])
                extra[found[0][0]] = 1
                row[0] += 1
                day = at.astimezone(ctx.tz).date().isoformat()
                row[1][day] = row[1].get(day, 0) + units(found[0][2])
                row[2] = max(row[2], [when, why])
                if name:
                    row[3] = max(row[3] or ['', ''], [when, name])
                found = found[1:]
            if not found:
                continue
            if kind == 'linkedin.message' and isinstance(m.get('headline'), str) and m['headline'].strip() and not m.get('group'):
                headlines['li:' + str(m['conversation_id'])] = 1
            at_places = [at_place(t[0]) for t in found]
            key, exact = thread_key(kind, m)
            # graph_joins.Keys.see
            list_id = str(m.get('list_id') or '').strip().lower()
            list_id = (LIST_ID.search(list_id).group(1) if LIST_ID.search(list_id) else list_id).strip('.')
            side = 'work' if kind.startswith(CRM_KINDS) else ctx.side_of_account.get(account)
            here, thread = {}, None
            if key:
                thread = threads.get((account, key))
                if thread is None:
                    thread = threads[(account, key)] = [account, key, []]
            for i, (identifier, name, _, _) in zip(at_places, found):
                if side:
                    sides.setdefault(i, {})[side] = 1
                if list_id and identifier.startswith('email:') and identifier[6:].replace('@', '.') == list_id:
                    lists[i] = 1
                full = plain_name(name) if name and '@' not in str(name) else None
                if full and full not in owner.names:
                    carried.setdefault(i, {})[full] = 1
                    here.setdefault(full, {})[i] = 1
                    if key and exact and [full, i] not in thread[2]:
                        if not thread[2]:
                            named.append(thread)  # in the order they first show a name: Keys.together joins in that order
                        thread[2].append([full, i])
            if any(len(g) > 1 for g in here.values()):
                groups.append([event_id, [[full, list(g)] for full, g in here.items()]])
            # who wrote, and names
            if mail and found[0][3] in ('them', 'seen') and at <= ctx.current and sender[0][1] == found[0][0][6:]:
                t = (at - EPOCH) // MICRO
                row = wrote.setdefault(at_places[0], [t, None])
                row[0] = max(row[0], t)
                if m.get(verified_sender.KEY) is True:
                    row[1] = max(row[1] or t, t)
            for i, (identifier, name, _, _) in zip(at_places, found):
                (called if kind == 'android.call' else elsewhere)[i] = 1
                if name and str(name).strip() and '@' not in str(name) and str(name).strip().casefold() not in GENERIC_NAMES:
                    clean = person_name(name)
                    if clean.casefold() not in SOURCES:
                        counts = names.setdefault(i, {})
                        counts[clean] = counts.get(clean, 0) + 1
                    if identifier.startswith('email:') and (org := org_from_name(name, identifier.rsplit('@', 1)[1])):
                        counts = orgs.setdefault(identifier.rsplit('@', 1)[1], {})
                        counts[org] = counts.get(org, 0) + 1
                if identifier.startswith('x:') and m.get('screen_name') and not m.get('from_me'):
                    x_names[identifier] = m['screen_name']
            # strength.weigh_contact, by identifier
            when = at.isoformat()
            if at > ctx.current:
                future = True
                for i, (_, _, _, role) in zip(at_places, found):
                    if role == 'met' and (i not in coming or at < graph.parse_time(coming[i])):
                        coming[i] = when
            else:
                day = at.astimezone(ctx.tz).date().isoformat()
                for i, (_, _, weight, role) in zip(at_places, found):
                    by_day = days.setdefault(i, {})
                    by_day[day] = by_day.get(day, 0) + units(weight)
                    roles.setdefault(i, {}).setdefault(role, {})[day] = 1
                    if kind not in UNDATED:
                        last[i] = max(last.get(i, day), day)
                    accounts.setdefault(i, {})[account] = 1
            people = list(dict.fromkeys(at_places))
            if at <= ctx.current and len(people) > 1:
                if len(people) <= 8:
                    step = units(0.2 / (len(people) - 1), PAIR_UNIT)
                    for x, a in enumerate(people):
                        for b in people[x + 1:]:
                            pair = (a, b) if a < b else (b, a)
                            pairs[pair] = pairs.get(pair, 0) + step
                else:
                    big.append(people)
            events.append([event_id, when, kind, account, {'thread_id': m['thread_id']} if mail and m.get('thread_id') else {} if mail else {k: m[k] for k in LATER if k in m},
                           [[i, t[3]] for i, t in zip(at_places, found)]])
        counts = {}
        for e in events:
            for i in {i for i, _ in e[5]}:
                counts[i] = counts.get(i, 0) + 1
        first = {}
        for e in events:
            for i, _ in e[5]:
                first.setdefault(i, e[1])  # in time's order
        flat = lambda d: sorted([k, list(v)] for k, v in d.items())
        return {
            'ids': ids, 'extra': sorted(set(extra) - set(ids)), 'mailers': sorted(mailers), 'mailer_events': mailer_events, 'names': [[i, list(c.items())] for i, c in sorted(names.items())],
            'orgs': [[d, list(c.items())] for d, c in orgs.items()], 'x_names': list(x_names.items()), 'crm': list(crm.items()),
            'paying': list(paying.items()), 'appears': appears, 'listed': sorted(listed), 'headlines': sorted(headlines),
            'called': sorted(called), 'elsewhere': sorted(elsewhere), 'sides': flat(sides), 'lists': sorted(lists), 'carried': flat(carried),
            'groups': groups, 'threads': named + [t for t in threads.values() if not t[2]], 'wrote': sorted([i, *w] for i, w in wrote.items()),
            'mailings': [[i, n, sorted(d.items()), latest, named] for i, (n, d, latest, named) in mailings.items()],
            'days': [[i, sorted(d.items())] for i, d in sorted(days.items())],
            'roles': [[i, [[role, sorted(d)] for role, d in sorted(r.items())]] for i, r in sorted(roles.items())],
            'last': sorted(last.items()), 'accounts': flat(accounts), 'coming': sorted(coming.items()),
            'pairs': [[a, b, n] for (a, b), n in sorted(pairs.items())], 'big': big, 'counts': sorted(counts.items()), 'first': sorted(first.items()),
            'future': future, 'events': events}

