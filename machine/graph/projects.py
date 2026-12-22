"""Projects: labels spread to the rest of their threads, probable ones, their heat and who is on them; and
unnamed work."""

import collections
import datetime as dt
import hashlib
import math

from machine.graph.core import HALF_LIFE, Union, cosine, fade, load_vectors, owner_tz, thread_key
from machine.graph import kept as kept_rows

# Cosine between local embeddings (see machine/search/embeddings.py). Meaning alone groups by genre (every partnership
# email reads alike), so a probable link also needs a shared person; tried on live data, 2026-10-18.
PROBABLE = 0.72
UNNAMED = 0.75
UNNAMED_DAYS = 45
UNNAMED_KINDS = {'gmail.message', 'calendar.event', 'salesflare.email', 'salesflare.meeting', 'intercom.conversation', 'github.notification'}


def probable_projects(labelled, event_people, vectors, times, current, open_projects, kinds=None, kept=None, at=0):
    """Signals that read like a labeled one (cosine >= PROBABLE) and share a person with it:
    ({event_id: {project ids}}, rows to keep). Only for open projects and signals no label reached, and not for
    meetings: a bare calendar title reads like every other one with the same people. kept: an earlier build's rows
    (machine/graph/kept.py): a signal whose own vector and whose candidates (their vectors and open projects) are
    the same keeps its answer without a comparison; rows: {event_id: (mark, project ids, at)} of every signal with
    candidates, `at` when its answer was computed."""
    by_person = collections.defaultdict(list)
    for event_id, ids in labelled.items():
        ids = ids & open_projects
        if ids and event_id in vectors:
            for node in event_people.get(event_id, ()):
                by_person[node].append((event_id, ids))
    signs, opened, found, rows = {}, {}, {}, {}

    def sign(event_id):  # a vector's digest, once per build
        if event_id not in signs:
            signs[event_id] = hashlib.blake2b(vectors[event_id].tobytes(), digest_size=8).digest()
        return signs[event_id]
    for event_id, people in event_people.items():
        if event_id in labelled or event_id not in vectors or times.get(event_id, current) > current or (kinds or {}).get(event_id) == 'calendar.event':
            continue
        candidates = {other: ids for node in people for other, ids in by_person.get(node, ())}
        if not candidates:
            continue
        mark = kept_rows.digest(sign(event_id), sorted((sign(other), sorted(ids)) for other, ids in candidates.items()))
        hit = (kept or {}).get(event_id)
        if hit and hit[0] == mark:
            best, made = hit[1], hit[2]
        else:  # each candidate's vector opened once for every signal it is compared with
            vector, best, made = tuple(vectors[event_id]), set(), at
            for other, ids in candidates.items():
                if not ids <= best and cosine(vector, opened.get(other) or opened.setdefault(other, tuple(vectors[other]))) >= PROBABLE:
                    best |= ids
        rows[event_id] = (mark, best, made)
        if best:
            found[event_id] = best
    return found, rows


def unnamed_work(per_event, event_people, owner_events, labelled, vectors, current):
    """Threads from the last weeks that read alike and share a person, with no project: possibly one
    piece of work nobody named. [(event ids, people by weight, last time)]. Chats are left out (they
    read alike per person, whatever the topic), and so are groups of only meetings (a calendar reads
    alike too); the owner must have written or met in at least one."""
    since = current - dt.timedelta(days=UNNAMED_DAYS)
    threads = collections.defaultdict(list)
    for event_id, (kind, at, account_id, m, _) in per_event.items():
        if kind in UNNAMED_KINDS and since <= at <= current and event_id not in labelled and event_id in vectors:
            key, exact = thread_key(kind, m)
            threads[(account_id, key) if key and exact else ('event', event_id)].append(event_id)
    units = []
    for key, ids in threads.items():
        total = [sum(values) for values in zip(*(vectors[e] for e in ids))]
        size = math.sqrt(sum(v * v for v in total)) or 1.0
        people = {p for e in ids for p in event_people.get(e, ())}
        units.append({'ids': ids, 'vector': [v / size for v in total], 'people': people,
                      'meeting': all(per_event[e][0] == 'calendar.event' for e in ids), 'mine': any(e in owner_events for e in ids)})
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
                    if cosine(units[a]['vector'], units[b]['vector']) >= UNNAMED:
                        union.join(str(a), str(b))
    groups = collections.defaultdict(list)
    for index in range(len(units)):
        groups[union.find(str(index))].append(units[index])
    out = []
    for members in groups.values():
        if len(members) < 3 or sum(not u['meeting'] for u in members) < 2 or not any(u['mine'] for u in members):
            continue
        ids = sorted(e for u in members for e in u['ids'])
        weight = collections.Counter(p for e in ids for p in event_people.get(e, ()))
        out.append((ids, [p for p, _ in weight.most_common()], max(per_event[e][1] for e in ids)))
    return sorted(out, key=lambda g: g[2], reverse=True)


def place_on_projects(db, signals, config, signal_events, event_people, current, age, owner_events):
    # Projects: labels, spread to the rest of their threads.
    projects = {r['id']: dict(r) for r in db.execute('SELECT id,name,created_at,closed_at,board_id,stage,made_by FROM projects WHERE merged_into IS NULL')}
    labelled = collections.defaultdict(set)
    for r in db.execute('SELECT event_id,project_id FROM event_projects'):
        if r['project_id'] in projects:
            labelled[r['event_id']].add(r['project_id'])
    threads = collections.defaultdict(list)
    for event_id, account_id, kind, at, m in signals:
        key, exact = thread_key(kind, m)
        if key:
            threads[(account_id, key)].append((at, event_id, exact))
    spread = {e: set(p) for e, p in labelled.items()}
    for members in threads.values():
        tagged = [(at, labelled[e]) for at, e, _ in members if e in labelled]
        if not tagged:
            continue
        for at, event_id, exact in members:
            for tagged_at, ids in tagged:
                if exact or abs((at - tagged_at).total_seconds()) <= 2 * 86400:
                    spread.setdefault(event_id, set()).update(ids)
    times = {event_id: at for event_id, _, _, at, _ in signals}
    vectors = load_vectors(db, set(signal_events), config['embeddings']) if isinstance(config.get('embeddings'), dict) and config['embeddings'].get('enabled') is not False else {}
    kept = kept_rows.probable(db, kept_rows.fresh_since(current, owner_tz(config))) if vectors else {}
    probable, probable_rows = probable_projects(spread, event_people, vectors, times, current, {pid for pid, p in projects.items() if not p['closed_at']},
                                                {e: v[0] for e, v in signal_events.items()}, kept, int(current.timestamp()))
    heat_day = collections.defaultdict(float)
    project_events = collections.defaultdict(list)
    project_people = collections.defaultdict(float)
    project_people_last = {}
    for event_id, ids, guess in [(e, ids, 0) for e, ids in spread.items()] + [(e, ids, 1) for e, ids in probable.items()]:
        at = times.get(event_id)
        if at is None:
            continue
        for pid in ids:
            project_events[pid].append((at, event_id, guess))
            if at <= current:
                # A probable one counts half until a review confirms it.
                heat_day[(pid, at.date())] += 0.1 if guess else 0.2
                for node in event_people.get(event_id, ()):
                    key = (node, pid)
                    project_people[key] += fade(0.15 if guess else 0.3, age(at.date()), HALF_LIFE['project_person'])
                    project_people_last[key] = max(project_people_last.get(key, at), at)
    for r in db.execute('SELECT project_id,node_id FROM project_people'):  # people the owner put on a project themselves
        if r['project_id'] in projects:
            key = (r['node_id'], r['project_id'])
            project_people[key] = max(project_people[key], 0.5)
            project_people_last.setdefault(key, current)
    unnamed = unnamed_work(signal_events, event_people, owner_events, set(spread) | set(probable), vectors, current)
    return (projects, spread, probable, heat_day, project_events, project_people, project_people_last, unnamed, probable_rows)
