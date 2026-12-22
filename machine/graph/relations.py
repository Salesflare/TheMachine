"""The links between people: seen together, and relations a review or the owner read in the messages."""

import collections
import json

from machine.graph.core import FLOOR, HALF_LIFE, fade
from machine.graph.units import FIXED, PAIR_UNIT


def relation_links(pair_day, age, related, union, kept, links, nodes):
    # Each pair's days faded, then added up in FIXED steps: exact, so the same days give the same total in any order.
    pairs, pair_last, faded = collections.defaultdict(int), {}, {}
    for (a, b, day), n in pair_day.items():  # whole PAIR_UNITs, already capped per day
        f = faded.get(day)
        if f is None:
            f = faded[day] = fade(1.0, age(day), HALF_LIFE['pair'])  # once per day: n * f is what fade(n, ...) gives
        pairs[(a, b)] += round(n / PAIR_UNIT * f * FIXED)
        last = pair_last.get((a, b))
        if last is None or day > last:
            pair_last[(a, b)] = day
    for pair, n in pairs.items():
        pairs[pair] = n / FIXED
    # Relations a review or the owner read in the messages ("assistant of", "sister of", "introduced by").
    relations = {}
    for r in related:
        a, b = union.find(r['a']), union.find(r['b'])
        if a != b and a in kept and b in kept:
            relations[tuple(sorted((a, b)))] = (a, b, r['relation'], 'owner' if r['source'] == 'owner' else 'review')
    for (a, b), value in pairs.items():
        if value >= FLOOR and a in kept and b in kept and (a, b) not in relations:
            links.append((a, b, 'together', round(value, 4), pair_last[(a, b)].isoformat()))
    by_node = {n[0]: i for i, n in enumerate(nodes)}
    for pair, (a, b, relation, by) in relations.items():
        if not relation:
            continue  # a deliberate removal stays removed, including after identity merges
        links.append((*pair, 'relation', round(max(0.5, pairs.get(pair, 0)), 4), pair_last[pair].isoformat() if pair in pair_last else None))
        for node in (a, b):
            row = list(nodes[by_node[node]])
            info = json.loads(row[9])
            info.setdefault('relations', []).append({'a': a, 'a_name': nodes[by_node[a]][2], 'relation': relation, 'b': b, 'b_name': nodes[by_node[b]][2], 'by': by})
            row[9] = json.dumps(info)
            nodes[by_node[node]] = tuple(row)
