"""Whether an experiment over topics can tell anything, and what one told: plain code, no model, no other library.

The unit is a topic: tracked questions one page could answer together, so a new page's effect on its neighbors stays
inside the group. Which topics get the change is drawn at random (draw) before anything is written for them; the rest
are controls. A topic's change is its share of AI answers naming the brand after the change minus before. What counts is
how much more the changed topics moved than the controls. An AI provider's new model moves both.

judge() asks one question: had the lottery fallen another way, how often would the difference look at least this big?
(An exact randomization test.) It needs no assumption about how noisy answers are. Its range is every effect that
test wouldn't rule out. Only a randomized comparison may say "caused", and only for these questions.

feasible() asks beforehand, on this brand's own history: how big must an effect be to be seen 8 times in 10? Volumes,
base rates and noise come from what was measured, never from a guess; too little history or too few topics is "not yet".

A day or question without a reading is missing, never zero."""
from __future__ import annotations

import datetime as dt
import itertools
import math
import random
import secrets
from statistics import fmean, pstdev

SURE = .05       # how often chance alone may pass for an effect
POWER = .8       # how often a real one should be seen
BEFORE, SETTLE, AFTER = 28, 14, 28  # days: the baseline, the time a page gets to be found, and what is compared
MIN_HISTORY = 28
MIN_DRAWS = 40   # fewer possible draws than this can't get under SURE on both sides
DRAWS = 4000
COVERED = .8     # of a window's days (as this source reads them) a question needs
WORTH = .25      # an effect beyond this many points (0-1) isn't plausible from a page: don't run
TRIES = 300


def draw(topics, n, choose=None):
    """The topics that get the change, by lot. Called once, before any text is written; choose: a stand-in for tests."""
    return sorted((choose or secrets.SystemRandom().sample)(sorted(topics), n))


def _day(value):
    return dt.date.fromisoformat(value)


def window(days, first, last):
    """The mean share over [first, last], or None with under COVERED of its days read. days: {day: share}. A source read
    less often than daily is held to its own rhythm: the days it reads at all (days['every'] apart)."""
    found = [share for day, share in days['read'].items() if first <= _day(day) <= last]
    expected = max(1, ((last - first).days + 1) // days['every'])
    return fmean(found) if len(found) >= COVERED * expected else None


def series(rows):
    """{question: {'read': {day: share}, 'every': days between readings}} from (question, day, share) rows."""
    out = {}
    for question, day, share in rows:
        if share is not None:
            out.setdefault(question, {'read': {}})['read'][day] = float(share)
    for days in out.values():
        on = sorted(_day(d) for d in days['read'])
        gaps = sorted((b - a).days for a, b in zip(on, on[1:]))
        days['every'] = max(1, gaps[len(gaps) // 2]) if gaps else 1
    return out


def changes(found, topics, before, after):
    """{topic: change} for the topics with at least half their questions read in both windows. before, after: (first,
    last) dates; topics: {question: topic}."""
    per, asked = {}, {}
    for question, topic in topics.items():
        asked[topic] = asked.get(topic, 0) + 1
        days = found.get(question)
        was, now = (window(days, *before), window(days, *after)) if days else (None, None)
        if was is not None and now is not None:
            per.setdefault(topic, []).append(now - was)
    return {topic: fmean(v) for topic, v in per.items() if len(v) * 2 >= asked[topic]}


def _draws(k, n, seed):
    """The ways the lottery could have fallen: all of them, or DRAWS at random (the same for the same seed)."""
    if math.comb(k, n) <= DRAWS:
        return list(itertools.combinations(range(k), n)), True
    pick = random.Random(seed)
    return [tuple(pick.sample(range(k), n)) for _ in range(DRAWS)], False


def compare(moved, changed, seed=0):
    """{'effect', 'low', 'high', 'p'} of {topic: change} with the topics in `changed`. effect: how much more the changed
    ones moved; low to high: the effects this lottery doesn't rule out."""
    names = sorted(moved)
    values = [moved[t] for t in names]
    mine = {i for i, t in enumerate(names) if t in changed}
    k, n = len(names), len(mine)
    if not 0 < n < k:
        return None
    total = sum(values)
    ways, exact = _draws(k, n, seed)
    # Under "the effect is d", taking d off the changed topics leaves what they'd have done anyway. Each draw's gap is
    # then a straight line in d, so its sums are taken once.
    lines = []
    for way in ways:
        mass, hit = sum(values[i] for i in way), sum(i in mine for i in way)
        lines.append((mass / n - (total - mass) / (k - n), hit / n - (n - hit) / (k - n)))
    effect = sum(values[i] for i in mine) / n - (total - sum(values[i] for i in mine)) / (k - n)

    def p(d):
        seen = abs(effect - d)
        hits = sum(abs(a - d * b) >= seen - 1e-12 for a, b in lines)
        return hits / len(lines) if exact else (hits + 1) / (len(lines) + 1)

    def edge(sign):
        inside, outside = effect, effect + sign * 2.0
        if p(outside) > SURE:
            return outside
        for _ in range(24):
            middle = (inside + outside) / 2
            inside, outside = (middle, outside) if p(middle) > SURE else (inside, middle)
        return inside
    return {'effect': effect, 'low': edge(-1), 'high': edge(1), 'p': p(0.0)}


def judge(rows, topics, changed, live, seed=0, today=None):
    """What a finished experiment told. {'result': 'win', 'loss', 'inconclusive' or 'invalid', 'why', the numbers and each
    topic's change}. live: the day the change went live; AFTER days are compared once SETTLE passed. None before the end."""
    live = _day(live)
    after = (live + dt.timedelta(days=SETTLE), live + dt.timedelta(days=SETTLE + AFTER - 1))
    if today and _day(today) <= after[1]:
        return None
    moved = changes(series(rows), topics, (live - dt.timedelta(days=BEFORE), live - dt.timedelta(days=1)), after)
    out = {'topics': {t: round(v, 4) for t, v in sorted(moved.items())}, 'changed': sorted(changed)}
    drawn, kept = set(topics.values()), set(moved)
    lost = {side: 1 - len(kept & side_topics) / max(1, len(side_topics)) for side, side_topics in (('changed', set(changed)), ('controls', drawn - set(changed)))}
    if max(lost.values()) > 1 - COVERED or not possible(len(kept), len(kept & set(changed))):
        return {**out, 'result': 'invalid', 'why': 'missing'}  # too much was never read
    found = compare(moved, set(changed), seed)
    out.update({name: round(value, 4) for name, value in found.items()})
    return {**out, 'result': 'win' if found['low'] > 0 else 'loss' if found['high'] < 0 else 'inconclusive', 'why': None}


def harmed(rows, topics, changed, live, today, seed=0):
    """Stop early? Only for harm, never for a win: the last two weeks' changed topics fell clearly more than the
    controls (a much stricter line than SURE, as this is asked more than once)."""
    live, today = _day(live), _day(today)
    if (today - live).days < SETTLE:
        return False
    moved = changes(series(rows), topics, (live - dt.timedelta(days=BEFORE), live - dt.timedelta(days=1)),
                    (today - dt.timedelta(days=SETTLE), today - dt.timedelta(days=1)))
    if not possible(len(moved), len(set(moved) & set(changed))):
        return False
    found = compare(moved, set(changed), seed)
    return found['effect'] < 0 and found['p'] <= SURE / 5


def possible(k, n):
    """Whether a lottery of n out of k topics has enough ways to fall to tell anything."""
    return 1 < n < k and math.comb(k, n) >= MIN_DRAWS


def noise(rows, topics):
    """(how far topics drift apart by themselves, the days between the windows that was read over), from the history;
    None with too little. Two equal windows as far apart as the history allows, up to a real experiment's."""
    found = series(rows)
    on = [_day(d) for days in found.values() for d in days['read']]
    if not on or (max(on) - min(on)).days + 1 < MIN_HISTORY:
        return None
    first, last = min(on), max(on)
    have = (last - first).days + 1
    width = min(BEFORE, have // 2)
    moved = changes(found, topics, (last - dt.timedelta(days=min(have, BEFORE + SETTLE + AFTER) - 1),
                                    last - dt.timedelta(days=min(have, BEFORE + SETTLE + AFTER) - width)),
                    (last - dt.timedelta(days=width - 1), last))
    if len(moved) < 3:
        return None
    return list(moved.values()), min(have, BEFORE + SETTLE + AFTER) - width


def feasible(rows, topics, seed=0):
    """{'ok', 'why', 'topics', 'change', 'smallest', 'baseline'}. change: how many topics to change, the fewest that can show
    an effect a page may plausibly have. smallest: the smallest rise seen POWER of the time. why: 'history', 'topics' or
    'noise' when it can't."""
    k = len(set(topics.values()))
    out = {'ok': False, 'why': None, 'topics': k, 'change': None, 'smallest': None, 'baseline': None}
    found = noise(rows, topics)
    if found is None:
        return {**out, 'why': 'history'}
    moved, apart = found
    k = len(moved)  # only topics that are really read count
    out['topics'] = k
    recent = [share for days in series(rows).values() for share in days['read'].values()]
    out['baseline'] = round(fmean(recent), 4)
    if not any(possible(k, n) for n in range(2, k // 2 + 1)):
        return {**out, 'why': 'topics'}
    # Read over a shorter time than an experiment takes: drift grows with time, at most as its square root
    stretch = max(1.0, math.sqrt((SETTLE + AFTER) / apart))
    middle = fmean(moved)
    spread = [(v - middle) * stretch for v in moved]
    best = None
    for n in range(2, k // 2 + 1):
        if possible(k, n):
            size = smallest(spread, n, seed)
            if best is None or size < best[1]:
                best = (n, size)
            if size <= WORTH * .6:  # good enough: fewer pages to write beats a finer reading
                break
    out.update(change=best[0], smallest=round(best[1], 3))
    return {**out, 'ok': best[1] <= WORTH, 'why': None if best[1] <= WORTH else 'noise'}


def smallest(spread, n, seed=0):
    """The smallest effect a lottery of n of these topics shows POWER of the time, each trial with drift drawn from what
    these topics did themselves."""
    k, pick = len(spread), random.Random(seed)
    ways, _ = _draws(k, n, seed)
    ways = ways if len(ways) <= 400 else pick.sample(ways, 400)
    wide = math.sqrt(k / (k - 1))  # a sample's own spread reads a little narrow
    needs = []
    for _ in range(TRIES):
        values = [pick.choice(spread) * wide for _ in range(k)]
        total, mine = sum(values), set(range(n))
        lines = []
        for way in ways:
            mass, hit = sum(values[i] for i in way), sum(i in mine for i in way)
            lines.append((mass / n - (total - mass) / (k - n), hit / n - (n - hit) / (k - n)))
        base = sum(values[:n]) / n - (total - sum(values[:n])) / (k - n)

        def seen(d):
            return sum(abs(a + d * b) >= abs(base + d) - 1e-12 for a, b in lines) / len(lines) <= SURE and base + d > 0
        low, high = 0.0, 2.0
        for _ in range(12):
            middle = (low + high) / 2
            low, high = (low, middle) if seen(middle) else (middle, high)
        needs.append(high)
    needs.sort()
    return needs[math.ceil(POWER * len(needs)) - 1] if pstdev(spread) else 0.01
