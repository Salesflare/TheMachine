"""The links between people: seen together, and relations a review or the owner read in the messages."""

import datetime as dt
import json

from machine.graph.core import FLOOR, HALF_LIFE, fade
from machine.graph.strength import pair_names
from machine.graph.units import FIXED, PAIR_UNIT

DAY = 20  # bits for a pair's last day, as its number since year 1 (date.toordinal: under 2 ** 20 until the year 2871)


def _day(found):
    return dt.date.fromordinal(found & (1 << DAY) - 1).isoformat()


def relation_links(pair_day, age, related, union, kept, links, nodes):
    # Each pair's days faded, then added up in FIXED steps: exact, so the same days give the same total in any order.
    # pairs: a pair's total and its last day in one number (DAY), millions of them. A day's pairs go as they are added up.
    names, numbers, pairs = list(pair_day.numbers), pair_day.numbers, {}  # whole PAIR_UNITs, already capped per day
    inside = [name in kept for name in names]
    for day in sorted(pair_day.days):
        f, last, steps = fade(1.0, age(day), HALF_LIFE['pair']), day.toordinal(), {}  # once per day: n * f is what fade(n, ...) gives
        for pair, n in pair_day.days.pop(day).items():
            if inside[pair >> 32] and inside[pair & 0xffffffff]:
                step = steps.get(n)
                if step is None:
                    step = steps[n] = round(n / PAIR_UNIT * f * FIXED)
                pairs[pair] = (pairs.get(pair, 0) >> DAY) + step << DAY | last
    # Relations a review or the owner read in the messages ("assistant of", "sister of", "introduced by").
    relations = {}
    for r in related:
        a, b = union.find(r['a']), union.find(r['b'])
        if a != b and a in kept and b in kept:
            relations[tuple(sorted((a, b)))] = (a, b, r['relation'], 'owner' if r['source'] == 'owner' else 'review')
    for pair, found in pairs.items():
        if (value := (found >> DAY) / FIXED) >= FLOOR and (names_of := pair_names(names, pair)) not in relations:
            links.append((*names_of, 'together', round(value, 4), _day(found)))
    by_node = {n[0]: i for i, n in enumerate(nodes)}
    for pair, (a, b, relation, by) in relations.items():
        if not relation:
            continue  # a deliberate removal stays removed, including after identity merges
        found = pairs.get(numbers[pair[0]] << 32 | numbers[pair[1]]) if pair[0] in numbers and pair[1] in numbers else None
        links.append((*pair, 'relation', round(max(0.5, (found >> DAY) / FIXED if found else 0), 4), found and _day(found)))
        for node in (a, b):
            row = list(nodes[by_node[node]])
            info = json.loads(row[9])
            info.setdefault('relations', []).append({'a': a, 'a_name': nodes[by_node[a]][2], 'relation': relation, 'b': b, 'b_name': nodes[by_node[b]][2], 'by': by})
            row[9] = json.dumps(info)
            nodes[by_node[node]] = tuple(row)
