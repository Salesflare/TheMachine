"""What a build publishes besides nodes and links: organizations folded into their parent (crm.decorate), each
node's signals and history, and unnamed work. The signals and history come as they are read, once: a node's own list goes
from the build's dictionary as its rows are made, so a year of them is never held twice."""

import json
import re


def event_and_unnamed_rows(db, nodes, links, kept, node_events, project_events, direct_people, history_events, unnamed):
    from machine.people.crm import decorate  # organizations folded into the one they are part of, and who owns each record
    nodes, links = decorate(db, nodes, links)
    kept |= {n[0] for n in nodes}
    names_of = {n[0]: n[2] for n in nodes}
    unnamed_rows = []
    for group, people, last in unnamed:
        unnamed_rows.append((min(group), json.dumps(sorted(group)), json.dumps([names_of[p] for p in people if p in names_of][:4]),
                             json.dumps(unnamed_titles(db, group)), len(group), last.isoformat()))
    return (nodes, links, kept, _event_rows(kept, node_events, project_events, direct_people),
            _history_rows(kept, history_events, direct_people), unnamed_rows)


def _event_rows(kept, node_events, project_events, direct_people):
    # Complete membership for old task evidence; only readers cap display lists.
    # direct: the person was in contact with the owner on it, not merely on it.
    for node in list(node_events):
        items = node_events.pop(node)
        if node in kept:
            for at, e in sorted(items):
                yield node, e, at.isoformat(), 0, int(node in direct_people.get(e, ()))
    for project, items in project_events.items():
        node = 'project:' + str(project)
        if node in kept:
            for at, e, guess in sorted(items):
                yield node, e, at.isoformat(), guess, int(node in direct_people.get(e, ()))


def _history_rows(kept, history_events, direct_people):
    for node in list(history_events):
        items = history_events.pop(node)
        if node in kept:
            for at, e in items:
                yield node, e, at.isoformat(), int(node in direct_people.get(e, ()))


def unnamed_titles(db, group):
    """The titles of unnamed work: its messages' subjects, newest first, without Re: and Fwd:, at most four."""
    if not group:
        return []
    marks = ','.join('?' for _ in group)
    return list(dict.fromkeys(re.sub(r'^(?:(?:re|fwd?|aw|tr)\s*:\s*)+', '', r[0], flags=re.I)[:80]
                              for r in db.execute(f'SELECT title FROM events WHERE id IN ({marks}) ORDER BY occurred_at DESC', list(group))))[:4]
