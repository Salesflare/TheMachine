"""The open promises a teammate's meeting-context answer may count (fleet.meeting): only on the accounts the Fleet's
answer reads (the same ones its closeness and last contact come from), only from events the Team Graph shares when
that gate is on, and in a Work Fleet only Work ones. A promise is where the review placed it, else on its mailbox's
side (row_sides.promise_side), as a to-do's People lines judge it: one the review placed in Personal never reaches a
teammate, whatever mailbox it came on."""
from __future__ import annotations

from machine import todo_states
from machine.store import graph_promises, row_sides


def shared(db, node_id, accounts, ok=None, limit=3, area=None):
    """{'you_promised', 'they_promised'}: open promises with someone, as graph.open_between has them, but only on these
    accounts; ok(row): whether the Team Graph shares the event it sits on (None: no gate); area: (the configured
    accounts, the Fleet's side) or None for any side."""
    out = {'you_promised': [], 'they_promised': []}
    if not accounts:
        return out
    elses = graph_promises.of_others(db, node_id)
    for r in db.execute("SELECT p.id AS promise,p.direction,p.what,p.due,p.area,e.id,e.account_id,e.kind,e.metadata FROM promises p JOIN events e ON e.id=p.event_id "
                        "LEFT JOIN suggestions s ON s.id=p.suggestion_id WHERE (p.status='open' OR (p.status='carded' AND s.status IN "
                        f"{todo_states.sql(todo_states.OPEN)})) AND p.event_id IN (SELECT event_id FROM graph_events WHERE node_id=?) "
                        f"AND e.deleted=0 AND e.account_id IN ({','.join('?' * len(accounts))}) ORDER BY coalesce(p.due,p.check_at) LIMIT ?",
                        (node_id, *accounts, limit * 4 + len(elses))):
        if r['promise'] in elses:
            continue
        if area and row_sides.promise_side(r, area[0]) not in (None, area[1]):
            continue  # the other side's, by the review's word or its mailbox
        side = out['you_promised' if r['direction'] == 'mine' else 'they_promised']
        if len(side) < limit and (ok is None or ok(r)):
            side.append({'what': r['what'], 'due': r['due']})
    return out
