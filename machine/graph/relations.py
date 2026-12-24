"""The links between people: seen together, and relations a review or the owner read in the messages."""

import datetime as dt
import json

from machine.graph.core import FLOOR, HALF_LIFE
from machine.graph.units import FIXED


def _day(ordinal):
    return dt.date.fromordinal(ordinal).isoformat()


def relation_links(pair_day, age, related, union, kept, links, nodes, part=None):
    """pair_day: strength.PairDays, or the lists' own (machine/graph/gather.py): totals."""
    # Relations a review or the owner read in the messages ("assistant of", "sister of", "introduced by").
    relations = {}
    for r in related if part is None else [r for r in related if r['a'] in part.fresh or r['b'] in part.fresh]:
        a, b = union.find(r['a']), union.find(r['b'])
        if a != b and a in kept and b in kept:
            relations[tuple(sorted((a, b)))] = (a, b, r['relation'], 'owner' if r['source'] == 'owner' else 'review')
    together = {}
    for a, b, total, last in pair_day.totals(age, HALF_LIFE['pair'], kept):
        if (a, b) in relations:
            together[(a, b)] = (total / FIXED, _day(last))
        elif (value := total / FIXED) >= FLOOR:
            links.append((a, b, 'together', round(value, 4), _day(last)))
    by_node = {n[0]: i for i, n in enumerate(nodes)}
    for pair, (a, b, relation, by) in relations.items():
        if not relation:
            continue  # a deliberate removal stays removed, including after identity merges
        value, last = together.get(pair, (0, None))
        links.append((*pair, 'relation', round(max(0.5, value), 4), last))
        for node in (a, b):
            row = list(nodes[by_node[node]])
            info = json.loads(row[9])
            info.setdefault('relations', []).append({'a': a, 'a_name': nodes[by_node[a]][2], 'relation': relation, 'b': b, 'b_name': nodes[by_node[b]][2], 'by': by})
            row[9] = json.dumps(info)
            nodes[by_node[node]] = tuple(row)
