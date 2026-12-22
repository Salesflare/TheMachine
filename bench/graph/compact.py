"""The build's data kept small, with the same results (onepass.py's part 'compact'). Rows, order and rules are today's.

- signals: a mail keeps the fields a build reads (its other fields, and a copy of every field's name, go at once);
- one object per different contact, day and list of people, instead of one per message;
- a day's pairs of people under numbers, and a pair's running total instead of its days (relation_links);
- the publish reads what a table holds row by row, instead of beside the new rows."""
import collections
import datetime as dt
import json

import graph
import graph_publish
from graph import DAY_CAP, FLOOR, HALF_LIFE, UNDATED, fade
from machine.graph.units import FIXED, PAIR_UNIT, UNIT, day_age, units
from machine.kinds import BROWSING


def signals_reader(keys, opener):
    """graph._signals: the same rows in the same order."""
    keys = tuple(dict.fromkeys(keys))

    def _signals(db, horizon):
        raw, opened, same, out = db.cursor(), opener(db), {}.setdefault, []
        raw.row_factory = None
        for event_id, account, kind, at, text in raw.execute(
                'SELECT id,account_id,kind,occurred_at,metadata FROM events WHERE deleted=0 AND history=0 AND occurred_at>=? '
                f"AND kind NOT IN ({','.join('?' * len(BROWSING))}) ORDER BY occurred_at", (horizon, *BROWSING)):
            m = opened(text)
            if m is None:
                continue
            if kind == 'gmail.message':
                m = {k: same(v, v) if type(v) is str else v for k in keys if (v := m.get(k)) is not None}
            else:
                m = {same(k, k): same(v, v) if type(v) is str else v for k, v in m.items()}
            out.append((event_id, same(account, account), same(kind, kind), graph.parse_time(at), m))
        return out
    return _signals


def shared(touches):
    """graph.touches: equal contacts are one tuple."""
    same = {}.setdefault
    return lambda *args: [same(t, t) for t in touches(*args)]


class PairDays:
    """(a, b, day) -> units, as strength.weigh_contact counts them, under numbers."""

    def __init__(self):
        self.number, self.days = {}, {}

    def items(self):
        names = list(self.number)
        for day, pairs in self.days.items():
            for key, n in pairs.items():
                yield (names[key >> 32], names[key & 0xffffffff], day), n


def weigh_contact(per_event, union, current, tz, past):
    day_weight, live_weight = collections.defaultdict(dict), collections.defaultdict(dict)  # day -> node -> whole UNITs
    roles = collections.defaultdict(lambda: collections.defaultdict(set))
    live_roles = collections.defaultdict(lambda: collections.defaultdict(set))
    node_events, history_events = collections.defaultdict(list), collections.defaultdict(list)
    event_people, direct_people, next_meeting, last_day = {}, {}, {}, {}
    accounts, pair_day, one = collections.defaultdict(set), PairDays(), {}
    same, number, worth, steps = one.setdefault, pair_day.number, {}, {n: units(0.2 / (n - 1), PAIR_UNIT) for n in range(2, 9)}
    for event_id, (kind, at, account_id, _, found) in per_event.items():
        people, old, coming = {}, event_id in past, at > current
        if not coming:
            day = at.astimezone(tz).date()
            day = same(day, day)
            weights, live_weights = day_weight[day], None if old else live_weight[day]
        for identifier, _, weight, role in found:
            node = union.find(identifier)
            people[node] = max(people.get(node, 0), weight)
            if coming:
                if role == 'met' and (node not in next_meeting or at < next_meeting[node]):
                    next_meeting[node] = at
                continue
            n = worth.get(weight)
            if n is None:
                n = worth[weight] = units(weight)
            weights[node] = weights.get(node, 0) + n
            if kind not in UNDATED:
                last_day[node] = max(last_day.get(node, day), day)
            if not old:
                live_weights[node] = live_weights.get(node, 0) + n
                live_roles[node][role].add(day)
            roles[node][role].add(day)
            accounts[node].add(account_id)
        everyone, direct = tuple(people), tuple(union.find(i) for i, _, _, role in found if role != 'seen')
        event_people[event_id], direct_people[event_id] = same(everyone, everyone), same(direct, direct)
        entry = (at, event_id)
        for node in people:
            (history_events if old else node_events)[node].append(entry)
        if not coming and 2 <= len(people) <= 8:
            date = at.date()
            pairs = pair_day.days.get(date)
            if pairs is None:
                pairs = pair_day.days[date] = {}
            step, ordered = steps[len(people)], [number.setdefault(p, len(number)) for p in sorted(people)]
            for i, a in enumerate(ordered):
                for b in ordered[i + 1:]:
                    key = a << 32 | b
                    pairs[key] = same(n := min(PAIR_UNIT // 2, pairs.get(key, 0) + step), n)

    def age(day):
        return day_age(current, day)
    cap, out = units(DAY_CAP), []
    for by_day in (day_weight, live_weight):
        total, weighed = collections.defaultdict(int), collections.defaultdict(float)
        for day, weights in by_day.items():
            f = fade(1.0, age(day), HALF_LIFE['person'])
            for node, n in weights.items():
                total[node] += round(min(cap, n) / UNIT * f * FIXED)
        for node in sorted(total):
            weighed[node] = total[node] / FIXED
        out.append(weighed)
    signal_events = {e: v for e, v in per_event.items() if e not in past}
    return (roles, live_roles, pair_day, node_events, event_people, direct_people, next_meeting, accounts,
            history_events, last_day, age, *out, signal_events)


def relation_links(today):
    def run(pair_day, age, related, union, kept, links, nodes):
        if type(pair_day) is not PairDays:
            return today(pair_day, age, related, union, kept, links, nodes)
        names, number = list(pair_day.number), pair_day.number
        inside, totals, dates = [n in kept for n in names], {}, sorted(pair_day.days)
        for index, day in enumerate(dates):  # in the days' order, so the last day of a pair is the last one seen
            f, step = fade(1.0, age(day), HALF_LIFE['pair']), {}
            for key, n in pair_day.days.pop(day).items():
                if not (inside[key >> 32] and inside[key & 0xffffffff]):
                    continue
                x = step.get(n)
                if x is None:
                    x = step[n] = round(n / PAIR_UNIT * f * FIXED)
                totals[key] = (totals.get(key, 0) >> 12) + x << 12 | index
        wanted = set()  # pairs with a relation: their total is shown however small
        for r in related:
            a, b = (number.get(union.find(r[k])) for k in 'ab')
            if a is not None and b is not None:
                wanted.add(a << 32 | b if names[a] < names[b] else b << 32 | a)
        low, days = int(FLOOR * FIXED * 0.999), _Totals()
        for key, v in totals.items():
            if v >> 12 >= low or key in wanted:
                days.rows.append((names[key >> 32], names[key & 0xffffffff], dates[v & 4095], _Total(v >> 12)))
        del totals
        return today(days, age, related, union, kept, links, nodes)
    return run


class _Totals:
    def __init__(self):
        self.rows = []

    def items(self):
        return (((a, b, day), n) for a, b, day, n in self.rows)


class _Total(int):
    """A pair's total, already faded: today's function reads it as one day that comes out as it is."""

    def __truediv__(self, other):
        return self

    __mul__ = __truediv__


def replace(db, table, rows):
    """graph_publish.replace: the same writes in the same order."""
    if table == 'graph_events':
        return graph_publish._staged_events(db, rows)
    keyed, select, delete, insert = graph_publish.TABLES[table]
    new = {}
    for row in rows:
        row = tuple(int(v) if v is True or v is False else v for v in row)
        new[row[:keyed]] = row
    gone, there = [], set()
    for r in db.execute(select):
        r = tuple(r)
        key = r[:keyed]
        row = new.get(key)
        if row is None:
            gone.append(key)
        elif row == r:
            del new[key]
        else:
            there.add(key)
    db.executemany(delete, gone)
    changed, update = list(new.values()), graph_publish.UPDATES.get(table)
    if update:
        db.executemany(update, [(*row[keyed:], *row[:keyed]) for row in changed if row[:keyed] in there])
        db.executemany(insert, [row for row in changed if row[:keyed] not in there])
    else:
        db.executemany(insert, changed)
    return len(gone) + len(changed)


def install(swap, keys, opener):
    from machine.graph import relations, strength
    graph._signals = signals_reader(keys, opener)
    swap(graph.touches, shared(graph.touches))
    strength.weigh_contact = weigh_contact
    relations.relation_links = relation_links(relations.relation_links)
    graph_publish.replace = replace
