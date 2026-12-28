"""Projects: labels spread to the rest of their threads, probable ones, their heat and who is on them; and
unnamed work."""

import array
import collections
import datetime as dt
import functools
import hashlib
import itertools
import math

from machine.graph.core import HALF_LIFE, Union, cosine, fade, load_vectors, most_seen, owner_tz
from machine.graph import kept as kept_rows
from machine.search import embeddings

# Cosine between local embeddings (see machine/search/embeddings.py). Meaning alone groups by genre (every partnership
# email reads alike), so a probable link also needs a shared person; tried on live data, 2026-10-18.
PROBABLE = 0.72
UNNAMED = 0.75
UNNAMED_DAYS = 45
BATCH = 500  # vectors in memory at a time, beside those of the labeled signals
UNNAMED_KINDS = {'gmail.message', 'calendar.event', 'salesflare.email', 'salesflare.meeting', 'intercom.conversation', 'github.notification'}


def probable_projects(labelled, messages, load, current, open_projects, kept=None, at=0):
    """Signals that read like a labeled one (cosine >= PROBABLE) and share a person with it:
    ({event_id: {project ids}}, rows to keep). Only for open projects and signals no label reached, and not for
    meetings: a bare calendar title reads like every other one with the same people. kept: an earlier build's rows
    (machine/graph/kept.py): a signal whose own vector and whose candidates (their vectors and open projects) are
    the same keeps its answer without a comparison; rows: {event_id: (mark, project ids, at)} of every signal with
    candidates, `at` when its answer was computed. load: {event_id: vector} of the ids it is given."""
    vectors = load([e for e, ids in labelled.items() if ids & open_projects and messages.people(e)])
    by_person = collections.defaultdict(list)
    for event_id, ids in labelled.items():
        if event_id in vectors:
            for node in messages.people(event_id):
                by_person[node].append((event_id, ids & open_projects))
    found, rows = {}, {}

    def digest(vector):
        return hashlib.blake2b(vector.tobytes(), digest_size=8).digest()
    signs = {event_id: digest(vector) for event_id, vector in vectors.items()}
    opened = functools.lru_cache(maxsize=2048)(lambda event_id: tuple(vectors[event_id]))  # 8 KB each: the same few are compared again and again
    alike = [e for e in messages.with_any(by_person.keys(), current) if e not in labelled]
    for batch in itertools.batched(alike, BATCH):
        own = load(batch)
        for event_id in batch:
            if event_id not in own:
                continue
            candidates = {other: ids for node in messages.people(event_id) for other, ids in by_person.get(node, ())}
            mark = kept_rows.digest(digest(own[event_id]), sorted((signs[other], sorted(ids)) for other, ids in candidates.items()))
            hit = (kept or {}).get(event_id)
            if hit and hit[0] == mark:
                best, made = hit[1], hit[2]
            else:
                vector, best, made = tuple(own[event_id]), set(), at
                for other, ids in candidates.items():
                    if not ids <= best and cosine(vector, opened(other)) >= PROBABLE:
                        best |= ids
            rows[event_id] = (mark, best, made)
            if best:
                found[event_id] = best
    return found, rows


def unnamed_work(messages, labelled, load, current):
    """Threads from the last weeks that read alike and share a person, with no project: possibly one
    piece of work nobody named. [(event ids, people by weight, last time)]. Chats are left out (they
    read alike per person, whatever the topic), and so are groups of only meetings (a calendar reads
    alike too); the owner must have written or met in at least one."""
    since = current - dt.timedelta(days=UNNAMED_DAYS)
    threads, meetings, mine, times = collections.defaultdict(list), set(), set(), {}
    for event_id, talk, meeting, at, owners in sorted(messages.recent(UNNAMED_KINDS, since, current)):
        if event_id not in labelled:
            threads[talk or ('event', event_id)].append(event_id)
            times[event_id] = at
            if meeting:
                meetings.add(event_id)
            if owners:
                mine.add(event_id)
    units = []
    for batch in itertools.batched(threads.values(), BATCH):
        vectors = load([e for ids in batch for e in ids])
        for ids in batch:
            ids = [e for e in ids if e in vectors]
            if not ids:
                continue
            total = [sum(values) for values in zip(*(vectors[e] for e in ids))]
            size = math.sqrt(sum(v * v for v in total)) or 1.0
            people = {p for e in ids for p in messages.people(e)}
            units.append({'ids': ids, 'vector': array.array('d', [v / size for v in total]), 'people': people,
                          'meeting': meetings.issuperset(ids), 'mine': not mine.isdisjoint(ids)})
    opened = functools.lru_cache(maxsize=2048)(lambda index: tuple(units[index]['vector']))
    by_person = collections.defaultdict(list)
    for index, unit in enumerate(units):
        for node in unit['people']:
            by_person[node].append(index)
    union = Union()
    compared = set()
    for indexes in by_person.values():
        if len(indexes) > 150:
            continue  # someone on everything says nothing about which work
        for i, a in enumerate(indexes):
            for b in indexes[i + 1:]:
                if (a, b) not in compared:
                    compared.add((a, b))
                    if cosine(opened(a), opened(b)) >= UNNAMED:
                        union.join(str(a), str(b))
    groups = collections.defaultdict(list)
    for index in range(len(units)):
        groups[union.find(str(index))].append(units[index])
    out = []
    for members in groups.values():
        if len(members) < 3 or sum(not u['meeting'] for u in members) < 2 or not any(u['mine'] for u in members):
            continue
        ids = sorted(e for u in members for e in u['ids'])
        weight = collections.Counter(p for e in ids for p in messages.people(e))
        out.append((ids, most_seen(weight), max(times[e] for e in ids)))
    return sorted(out, key=lambda g: (g[2], g[0]), reverse=True)


def stands_for(union):
    """identifier -> who it is now: someone the owner put on a project is kept there under the id they had then."""
    return lambda i: union.find(i) if i in union.parent or hasattr(union, 'part') else i  # part: a build of some, which looks the others up


def place_on_projects(db, messages, config, current, age, union):
    # Projects: labels, spread to the rest of their threads.
    projects = {r['id']: dict(r) for r in db.execute('SELECT id,name,created_at,closed_at,board_id,stage,made_by FROM projects WHERE merged_into IS NULL')}
    labelled = collections.defaultdict(set)
    for r in db.execute('SELECT event_id,project_id FROM event_projects'):
        if r['project_id'] in projects:
            labelled[r['event_id']].add(r['project_id'])
    spread = over_threads(messages, labelled)
    meaning = embeddings.settings(config)
    load = lambda ids: load_vectors(db, messages.signals_only(ids), meaning) if meaning else {}  # signals only, never history
    kept = kept_rows.probable(db, kept_rows.fresh_since(current, owner_tz(config))) if meaning else {}
    probable, probable_rows = probable_projects(spread, messages, load, current, {pid for pid, p in projects.items() if not p['closed_at']},
                                                kept, int(current.timestamp())) if meaning else ({}, {})
    weighed = weigh_projects(db, messages, projects, spread, probable, current, age, stands_for(union))
    unnamed = unnamed_work(messages, set(spread) | set(probable), load, current) if meaning else []
    return (projects, spread, probable, *weighed, unnamed, probable_rows)


def over_threads(messages, labelled):
    """{signal: its project ids}: the labels ({signal: project ids}), and what the rest of their threads get from them."""
    spread = {e: set(p) for e, p in labelled.items()}
    for members in messages.talks(labelled):
        tagged = [(at, labelled[e]) for at, e, _ in members if e in labelled]
        for at, event_id, exact in members:
            for tagged_at, ids in tagged:
                if exact or abs((at - tagged_at).total_seconds()) <= 2 * 86400:
                    spread.setdefault(event_id, set()).update(ids)
    return spread


def weigh_projects(db, messages, projects, spread, probable, current, age, who):
    """(heat per project and day, each project's signals, the people on it, when each was last on it). who: stands_for."""
    # Counted in halves (a probable one counts half until a review confirms it), so any order adds up to the same
    halves, person_halves = collections.Counter(), collections.defaultdict(collections.Counter)
    project_events = collections.defaultdict(list)
    project_people_last = {}
    times = messages.times({*spread, *probable})
    for event_id, ids, guess in [(e, ids, 0) for e, ids in spread.items()] + [(e, ids, 1) for e, ids in probable.items()]:
        at = times.get(event_id)
        if at is None:
            continue
        for pid in ids:
            project_events[pid].append((at, event_id, guess))
            if at <= current:
                halves[(pid, at.date())] += 1 if guess else 2
                for node in messages.people(event_id):
                    key = (node, pid)
                    person_halves[key][age(at.date())] += 1 if guess else 2
                    project_people_last[key] = max(project_people_last.get(key, at), at)
    heat_day = collections.defaultdict(float, {key: 0.1 * n for key, n in halves.items()})
    project_people = collections.defaultdict(float, {
        key: math.fsum(fade(0.15 * n, days, HALF_LIFE['project_person']) for days, n in by_age.items()) for key, by_age in person_halves.items()})
    for r in db.execute('SELECT project_id,node_id FROM project_people'):  # people the owner put on a project themselves
        if r['project_id'] in projects:
            key = (who(r['node_id']), r['project_id'])
            project_people[key] = max(project_people[key], 0.5)
            project_people_last.setdefault(key, current)
    return heat_day, project_events, project_people, project_people_last
