"""How strong: contact per person per day, capped, faded by age; and who was on each signal."""

import collections

from machine.graph.core import DAY_CAP, HALF_LIFE, UNDATED, fade
from machine.graph.units import FIXED, PAIR_UNIT, UNIT, day_age, fade_day, units

DAY = 20  # bits for a pair's last day, as its number since year 1 (date.toordinal: under 2 ** 20 until the year 2871)


class PairDays:
    """How much two people were on the same signals, per day: whole PAIR_UNITs. People go by a number and each day has
    its own small dict, as there are millions of pairs on a big mailbox and a tuple of two names and a day for each was
    the largest thing a build held."""

    def __init__(self):
        self.numbers, self.days = {}, {}  # person -> number; day -> {pair: units}

    def add(self, people, day, step):
        """Everyone in `people` with everyone else there, a pair at most PAIR_UNIT // 2 a day."""
        pairs, numbers = self.days.setdefault(day, {}), self.numbers
        ordered = [numbers.setdefault(p, len(numbers)) for p in sorted(people)]
        for i, a in enumerate(ordered):
            for b in ordered[i + 1:]:
                pair = a << 32 | b
                pairs[pair] = min(PAIR_UNIT // 2, pairs.get(pair, 0) + step)

    def items(self):
        """((a, b, day), units), a before b in name order."""
        names = list(self.numbers)
        for day, pairs in self.days.items():
            for pair, n in pairs.items():
                yield (*pair_names(names, pair), day), n


    def totals(self, age, half_life, kept):
        """[(a, b, faded total in FIXED steps, last day)] of the pairs both kept, a before b in name order. A day's pairs go
        as they are added up; a pair's total and its last day are one number (DAY), millions of them."""
        names, pairs = list(self.numbers), {}  # whole PAIR_UNITs, already capped per day
        inside = [name in kept for name in names]
        for day in sorted(self.days):
            f, last, steps = fade(1.0, age(day), half_life), day.toordinal(), {}  # once per day: n * f is what fade(n, ...) gives
            for pair, n in self.days.pop(day).items():
                if inside[pair >> 32] and inside[pair & 0xffffffff]:
                    step = steps.get(n)
                    if step is None:
                        step = steps[n] = round(n / PAIR_UNIT * f * FIXED)
                    pairs[pair] = (pairs.get(pair, 0) >> DAY) + step << DAY | last
        for pair, found in pairs.items():
            yield (*pair_names(names, pair), found >> DAY, found & (1 << DAY) - 1)


def pair_names(names, pair):
    return names[pair >> 32], names[pair & 0xffffffff]


def weigh_contact(per_event, union, current, tz, past):
    # How strong: per day, capped; faded by age.
    day_weight, live_weight = collections.defaultdict(dict), collections.defaultdict(dict)  # day -> node -> whole UNITs
    roles = collections.defaultdict(lambda: collections.defaultdict(set))
    live_roles = collections.defaultdict(lambda: collections.defaultdict(set))  # wrote, heard, met: what reviews read
    pair_day, same = PairDays(), {}.setdefault  # same: the same people on many signals are one tuple
    node_events = collections.defaultdict(list)
    event_people, direct_people = {}, {}
    next_meeting, accounts = {}, collections.defaultdict(set)
    history_events = collections.defaultdict(list)
    last_day = {}
    for event_id, (kind, at, account_id, m, found) in per_event.items():
        people, old = {}, event_id in past
        if at <= current:
            day = at.astimezone(tz).date()  # the owner's day: a message at 00:17 on Sunday is Sunday
            day = same(day, day)
            weights, live_weights = day_weight[day], None if old else live_weight[day]
        for identifier, _, weight, role in found:
            node = union.find(identifier)
            people[node] = max(people.get(node, 0), weight)
            if at > current:
                if role == 'met' and (node not in next_meeting or at < next_meeting[node]):
                    next_meeting[node] = at
                continue
            weights[node] = weights.get(node, 0) + units(weight)
            if kind not in UNDATED:  # last contact: what happened with them, never when a record about them was made
                last_day[node] = max(last_day.get(node, day), day)
            if not old:
                live_weights[node] = live_weights.get(node, 0) + units(weight)
                live_roles[node][role].add(day)
            roles[node][role].add(day)
            accounts[node].add(account_id)
        everyone, direct, entry = tuple(people), tuple(union.find(i) for i, _, weight, role in found if role != 'seen'), (at, event_id)
        event_people[event_id], direct_people[event_id] = same(everyone, everyone), same(direct, direct)
        for node in people:
            (history_events if old else node_events)[node].append(entry)
        if at <= current and 2 <= len(people) <= 8:
            pair_day.add(people, at.date(), units(0.2 / (len(people) - 1), PAIR_UNIT))

    today = fade_day(current, tz)

    def age(day):
        return day_age(today, day)

    cap, half_life = units(DAY_CAP), HALF_LIFE['person']
    strength, live = collections.defaultdict(float), collections.defaultdict(float)
    for by_day, out in ((day_weight, strength), (live_weight, live)):
        total = collections.defaultdict(int)  # FIXED steps: exact, so any order of rows gives the same strength
        for day, weights in by_day.items():
            f = fade(1.0, age(day), half_life)  # once per day: w * f is what fade(w, ...) gives
            for node, n in weights.items():
                total[node] += round(min(cap, n) / UNIT * f * FIXED)
        for node in sorted(total):  # in node order: what reads them in turn (same person, organizations) sees any rows alike
            out[node] = total[node] / FIXED
    signal_events = {e: v for e, v in per_event.items() if e not in past}  # projects and unnamed work: signals only
    return (roles, live_roles, pair_day, node_events, event_people, direct_people, next_meeting, accounts,
            history_events, last_day, age, strength, live, signal_events)
