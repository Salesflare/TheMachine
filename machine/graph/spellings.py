"""The same person under another spelling of their name (feature flag careful_names; docs/intelligence.md, Another script or order):
another script (김민준, Minjun Kim), another order (Kim Min-jun) or other letters (Jørgen, Joergen), as machine/spelled.py reads them.

The spelling alone never makes two people one. They are joined when nothing speaks against it and one thing more agrees
(by_name.ByName.sign: more when a namesake is about), and only when that says it of nobody else of that name on the same channel.
Else, when those two are the only ones of that name, it is a question, asked under the same limit as a name alone
(doubles.with_open_todos).

Which other scripts there are among the names decides under which keys a Latin name is kept (scripts): most Machines have none, and
then nothing is kept for them."""
import collections
import itertools

from machine import spelled
from machine.graph.join_keys import channel

WHY = 'spelling'  # why two identities are one (core.JOINED_WHY)
ASKED, SAME, FULL = 'Another spelling of the same name', 'Same name', ''
OTHERS = (spelled.KOREAN, spelled.CHINESE, spelled.CYRILLIC, spelled.GREEK)


def scripts(names):
    """The scripts besides the Latin one that these names are in."""
    return {said[0] for name in names if name and not name.isascii() and (said := spelled.words(name)) and said[0] != spelled.LATIN}


def keys(name, there):
    """What a name is found by, by who else may be called that. there: scripts, of everyone."""
    said = spelled.words(name) if name else None
    if not said:
        return frozenset()
    return spelled.own(name).union(*(spelled.other(name, s) for s in (there if said[0] == spelled.LATIN else (said[0],))))


def marks(names, there):
    """The marks somebody is kept under (part.describe): their names' keys, and which other scripts those are in."""
    return {'p:' + k for name in names for k in keys(name, there)} | {'P:' + s for s in scripts(names)}


def _alike(names, there):
    """[(name, name)] of these that are one name written in two ways, in order, and those with themselves. One written as a single
    word (김민준) always: the rules for the same full name know names of two words (people_names.plain_name)."""
    by_key, latin, out = collections.defaultdict(list), {}, set()
    for name in names:
        if found := keys(name, there):
            latin[name] = spelled.words(name)[0] == spelled.LATIN
            if ' ' not in name:
                out.add((name, name))
            for key in found:
                by_key[key].append(name)
    for key, group in by_key.items():
        across = not key.startswith(spelled.LATIN + ':') and '=' not in key  # two in one other script are held against each other in their own letters
        out |= {tuple(sorted(pair)) for pair in itertools.combinations(group, 2) if not across or latin[pair[0]] != latin[pair[1]]}
    return sorted(out | {(name, name) for pair in out for name in pair})


def _full(plain, a, b):
    """One full name, maybe in two ways: the other rules had their say, but who has it may fit as well."""
    return bool(plain(a)) and plain(a) == plain(b)


def join(db, union, known, best, keys_, held):
    """Joins who is one, and returns {(identity, identity): why} of those to ask about."""
    of, plain = collections.defaultdict(list), keys_.plain_name
    for identifier in sorted(known):
        name = best(identifier)
        if name and '@' not in name and plain(name) not in keys_.owner.names and not keys_.shared(identifier):
            of[name].append(identifier)
    there, mine = scripts(of), {n for n in keys_.owner.names if n}
    pairs, near, agree = _alike({*of, *mine}, there), collections.defaultdict(set), set()
    word = {}  # of a pair, what it is asked as
    owners = {n for pair in pairs if mine & set(pair) for n in pair}  # the owner's own name, written otherwise
    for a, b in sorted(pairs, key=lambda pair: _full(plain, *pair)):  # the full ones last: they decide
        if a in owners or b in owners:
            continue
        for one, other in itertools.product(of[a], of[b]):
            x, y = sorted((union.find(one), union.find(other)))
            if one != other:  # also when an earlier build made them one, so that it says the same
                held.spelled |= {one, other}
            if x != y:
                near[x].add(y)
                near[y].add(x)
                word[x, y] = FULL if _full(plain, a, b) else SAME if a == b else word.get((x, y), ASKED)
    ids = lambda root: union.members[root]
    for x, y in sorted({tuple(sorted((x, y))) for x, others in near.items() for y in others}):
        if not union.kept_apart(x, y) and not held.sign(ids(x), ids(y), only=len(near[x]) == len(near[y]) == 1):
            agree.add((x, y))
    signs = collections.defaultdict(set)
    for x, y in agree:
        signs[x].add(y)
        signs[y].add(x)
    on = lambda root: {channel(i) for i in ids(root)}
    several = {x for x, others in signs.items() if any(on(a) & on(b) for a, b in itertools.combinations(sorted(others), 2))}
    first = {root: min(ids(root)) for root in near}  # who is the root goes by the order of joins
    for x, y in sorted(agree, key=lambda pair: sorted((first[pair[0]], first[pair[1]]))):
        if x not in several and y not in several and word[x, y] != FULL:
            union.join(first[x], first[y], WHY)
    alone = {(x, *others) for x, others in near.items() if len(others) == 1}
    return {(x, y): word[x, y] for x, y in alone if word.get((x, y), FULL) != FULL and x < y and (y, x) in alone and union.find(first[x]) != union.find(first[y])}
