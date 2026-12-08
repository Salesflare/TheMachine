"""How strong: contact per person per day, capped, faded by age; and who was on each signal.

History comes from the build's temporary tables (machine/graph/fold.py), grouped in SQL by node and day, and added
where today's code added it: after the signals, in the order it was read. A day's weight and a pair's day are summed
in that order before their cap, so the numbers are the ones a build that held every history row would get."""

import collections
import datetime as dt

from graph import DAY_CAP, HALF_LIFE, UNDATED, fade
from machine.graph import fold as folding

TALK = ('owner', 'them', 'met')
LAST_DAYS = 9  # of each talk role's days, what a person node reads (machine/graph/people.py: the last 8 gaps, at least 2 written)


def weigh_contact(per_event, union, current, tz, fold):
    fold.place(union)  # history's identifiers by their node, now that the joins are done (machine/graph/fold.py)
    # How strong: per day, capped; faded by age.
    day_weight = collections.defaultdict(float)
    roles = collections.defaultdict(lambda: collections.defaultdict(set))
    live_roles = collections.defaultdict(lambda: collections.defaultdict(set))  # wrote, heard, met: what reviews read
    pair_day = collections.defaultdict(float)
    node_events = collections.defaultdict(list)
    event_people, direct_people = {}, {}
    next_meeting, accounts = {}, collections.defaultdict(set)
    last_day = {}
    for event_id, (kind, at, account_id, m, found) in per_event.items():
        people = {}
        for identifier, _, weight, role in found:
            node = union.find(identifier)
            people[node] = max(people.get(node, 0), weight)
            if at > current:
                if role == 'met' and (node not in next_meeting or at < next_meeting[node]):
                    next_meeting[node] = at
                continue
            day = at.astimezone(tz).date()  # the owner's day: a message at 00:17 on Sunday is Sunday
            day_weight[(node, day)] += weight
            if kind not in UNDATED:  # last contact: what happened with them, never when a record about them was made
                last_day[node] = max(last_day.get(node, day), day)
            live_roles[node][role].add(day)
            roles[node][role].add(day)
            accounts[node].add(account_id)
        event_people[event_id] = list(people)
        direct_people[event_id] = [union.find(i) for i, _, weight, role in found if role != 'seen']
        for node in people:
            node_events[node].append((at, event_id))
        if at <= current and 2 <= len(people) <= 8:
            ordered = sorted(people)
            for i, a in enumerate(ordered):
                for b in ordered[i + 1:]:
                    pair_day[(a, b, at.date())] = min(0.5, pair_day[(a, b, at.date())] + 0.2 / (len(people) - 1))

    def age(day):
        return (current - dt.datetime.combine(day, dt.time(12), dt.timezone.utc)).total_seconds() / 86400

    live = collections.defaultdict(float)  # from signals alone
    for (node, day), weight in day_weight.items():
        live[node] += fade(min(DAY_CAP, weight), age(day), HALF_LIFE['person'])
    history, first_seen = {}, {}  # node -> history rows it is on, and when it first showed up in them
    now = folding.instant(current)[0]
    strength = _strength(fold, day_weight, age, now)
    _roles(fold, roles, last_day, accounts, next_meeting, now)
    for n, count, first in fold.walk('SELECT n.node,COUNT(DISTINCT f.seq),MIN(e.at_us) FROM temp.fold_found f JOIN temp.fold_events e '
                                     'ON e.seq=f.seq JOIN temp.fold_node n ON n.ident=f.ident GROUP BY n.node'):
        history[fold.nodes[n]], first_seen[fold.nodes[n]] = count, folding.at(first, 0)
    pairs, pair_last = _pairs(fold, pair_day, age, now)
    return (roles, live_roles, pairs, pair_last, node_events, event_people, folding.Direct(direct_people, fold), next_meeting,
            accounts, history, first_seen, last_day, age, strength, live)


def _days(rows):
    """Group a stream of (group, day, value, first) rows ordered by group: (group, first, [(day, values)])."""
    group, first, days = None, None, {}
    for key, day, value, at in rows:
        if key != group:
            if group is not None:
                yield group, first, days
            group, first, days = key, at, {}
        days.setdefault(day, []).append(value)
    if group is not None:
        yield group, first, days


def _strength(fold, day_weight, age, now):
    """Each node's closeness, signals and history: a day's weights added in the order read (signals first) before the
    day's cap, and a node's days summed in the order they were first met."""
    signal_days = collections.defaultdict(dict)
    for (node, day), weight in day_weight.items():
        signal_days[node][day] = weight
    total = {}
    later = []  # nodes history alone brings, by their first touch
    rows = fold.walk(
        'SELECT n.node,e.lday,f.weight,f.seq*65536+f.pos FROM temp.fold_found f JOIN temp.fold_events e ON e.seq=f.seq JOIN temp.fold_node n ON '
        'n.ident=f.ident WHERE e.at_us<=? ORDER BY n.node,f.seq,f.pos', (now,))
    for number, first, days in _days(rows):
        node = fold.nodes[number]
        own, extra = dict(signal_days.get(node, {})), {}
        for ordinal, weights in days.items():
            day = dt.date.fromordinal(ordinal)
            value = own[day] if day in own else extra.get(day, 0.0)
            for weight in weights:
                value += weight
            (own if day in own else extra)[day] = value
        value = 0.0
        for day, weight in (*own.items(), *extra.items()):
            value += fade(min(DAY_CAP, weight), age(day), HALF_LIFE['person'])
        total[node] = value
        if node not in signal_days:
            later.append((first, node))
    strength = collections.defaultdict(float)
    for node, days in signal_days.items():
        if node in total:
            strength[node] = total[node]
        else:
            for day, weight in days.items():
                strength[node] += fade(min(DAY_CAP, weight), age(day), HALF_LIFE['person'])
    for _, node in sorted(later):
        strength[node] = total[node]
    return strength


def _roles(fold, roles, last_day, accounts, next_meeting, now):
    """What history adds to a node's contact roles (of each talk role its last LAST_DAYS days: all a person node
    reads), its last contact, its accounts and its next meeting."""
    nodes, words, ids = fold.nodes, fold.words, fold.ids
    talk = [ids.get(r, -1) for r in TALK]
    for node, role, day in fold.walk(
            'SELECT node,role,lday FROM (SELECT n.node,f.role,e.lday,ROW_NUMBER() OVER (PARTITION BY n.node,f.role ORDER BY e.lday DESC) k '
            'FROM temp.fold_found f JOIN temp.fold_events e ON e.seq=f.seq JOIN temp.fold_node n ON n.ident=f.ident WHERE e.at_us<=? AND f.role IN (?,?,?) '
            'GROUP BY n.node,f.role,e.lday) WHERE k<=?', (now, *talk, LAST_DAYS)):
        roles[nodes[node]][words[role]].add(dt.date.fromordinal(day))
    for node, day in fold.walk('SELECT n.node,MAX(e.lday) FROM temp.fold_found f JOIN temp.fold_events e ON e.seq=f.seq JOIN temp.fold_node n ON '
                               'n.ident=f.ident WHERE e.at_us<=? AND e.undated=0 GROUP BY n.node', (now,)):
        day = dt.date.fromordinal(day)
        last_day[nodes[node]] = max(last_day.get(nodes[node], day), day)
    for node, account in fold.walk('SELECT DISTINCT n.node,e.account FROM temp.fold_found f JOIN temp.fold_events e ON e.seq=f.seq JOIN temp.fold_node n '
                                   'ON n.ident=f.ident WHERE e.at_us<=?', (now,)):
        accounts[nodes[node]].add(words[account])
    for node, at_us, off in fold.walk(
            'SELECT node,at_us,off FROM (SELECT n.node,e.at_us,e.off,ROW_NUMBER() OVER (PARTITION BY n.node ORDER BY e.at_us,e.seq) k '
            'FROM temp.fold_found f JOIN temp.fold_events e ON e.seq=f.seq JOIN temp.fold_node n ON n.ident=f.ident WHERE e.at_us>? AND f.role=?) WHERE k=1',
            (now, ids.get('met', -1))):
        node, at = nodes[node], folding.at(at_us, off)
        if node not in next_meeting or at < next_meeting[node]:
            next_meeting[node] = at


def _pairs(fold, pair_day, age, now):
    """(pair -> how much they were seen together, faded, pair -> the last day): of each event with two to eight people,
    signals and history, a pair's day capped after all its events are added in the order read (signals first)."""
    signal_days = collections.defaultdict(dict)
    for (a, b, day), weight in pair_day.items():
        signal_days[(a, b)][day] = weight

    def total(days):
        """(faded total, last day) of a pair's capped days, added in order."""
        value, last = 0.0, None
        for day, weight in days:
            value += fade(weight, age(day), HALF_LIFE['pair'])
            last = day if last is None else max(last, day)
        return value, last
    totals = {}  # pair -> (value, last day, its first history row): two numbers a pair, as the rows stream
    nodes = fold.nodes
    rows = fold.walk(
        'WITH ev AS (SELECT DISTINCT f.seq,n.node,e.sday FROM temp.fold_found f JOIN temp.fold_events e ON e.seq=f.seq JOIN temp.fold_node n '
        'ON n.ident=f.ident WHERE e.at_us<=?), sized AS (SELECT seq,node,sday,COUNT(*) OVER (PARTITION BY seq) size FROM ev) '
        'SELECT a.node*1048576+b.node,a.sday,a.size,a.seq FROM sized a JOIN sized b ON b.seq=a.seq AND b.node>a.node '
        'WHERE a.size BETWEEN 2 AND 8 ORDER BY a.node,b.node,a.seq', (now,))
    for key, first, days in _days(rows):
        pair = (nodes[key // 1048576], nodes[key % 1048576])
        own, extra = dict(signal_days.get(pair, {})), {}
        for ordinal, sizes in days.items():
            day = dt.date.fromordinal(ordinal)
            value = own[day] if day in own else extra.get(day, 0.0)
            for size in sizes:
                value = min(0.5, value + 0.2 / (size - 1))
            (own if day in own else extra)[day] = value
        totals[pair] = (*total((*own.items(), *extra.items())), first)
    pairs, pair_last = {}, {}  # signals' pairs first, then those history alone brings by their first row: today's order
    for pair, days in signal_days.items():
        pairs[pair], pair_last[pair] = totals.pop(pair)[:2] if pair in totals else total(days.items())
    del signal_days
    for pair in sorted(totals, key=lambda p: (totals[p][2], p)):
        pairs[pair], pair_last[pair], _ = totals.pop(pair)
    return pairs, pair_last
