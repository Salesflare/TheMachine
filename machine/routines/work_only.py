"""Work that comes back is taken over for Work only (flag `takeover`, off): what counts as Work here, in code, so nothing else is ever read, sorted,
kept, counted, offered or used for a draft (machine/routines/takeover.py, takeover_offer.py, takeover_follow.py, drains.py, twice.py).

- A connection is Work by its label of today (graph.account_side). Personal, never placed, or no longer connected: not Work.
- A to-do is Work when it isn't pinned Personal, and every connection it has and every message it came from is Work. One mixed in is enough to leave
  it out. Elsewhere in the app such a to-do counts as Work (facts.suggestion_scope): here it doesn't.

The ids of the Work connections go with each query as :work, one JSON list. Without them nothing is Work."""
from __future__ import annotations

import json

from machine.store import row_sides

SIDE = 'work'
# s: suggestions
TODO = ("(s.area IS NULL OR s.area<>'personal') AND coalesce(json_array_length(s.account_ids),0)>0 "
        'AND NOT EXISTS(SELECT 1 FROM json_each(s.account_ids) own WHERE own.value NOT IN (SELECT value FROM json_each(:work))) '
        'AND NOT EXISTS(SELECT 1 FROM ref_suggestion_events from_ CROSS JOIN events m ON m.id=from_.ref WHERE from_.suggestion_id=s.id '
        'AND m.account_id NOT IN (SELECT value FROM json_each(:work)))')
# t: time_drain_times
TIME = ('(t.event_id IS NULL OR t.account_id IN (SELECT value FROM json_each(:work))) '
        f'AND (t.suggestion_id IS NULL OR EXISTS(SELECT 1 FROM suggestions s WHERE s.id=t.suggestion_id AND {TODO}))')
# k: work_kinds. Its name is a few words out of messages and to-dos too (takeover.py 'n:' and 's:'): all of them Work
KIND = ("k.area='work' AND NOT EXISTS(SELECT 1 FROM work_kind_items n CROSS JOIN events m ON m.id=CAST(substr(n.ref,3) AS INTEGER) WHERE n.kind_id=k.id AND substr(n.ref,1,2)='n:' "
        'AND m.account_id NOT IN (SELECT value FROM json_each(:work))) '
        "AND NOT EXISTS(SELECT 1 FROM work_kind_items n CROSS JOIN suggestions s ON s.id=substr(n.ref,3,length(n.ref)-length(n.kind_id)-3) WHERE n.kind_id=k.id AND substr(n.ref,1,2)='s:' "
        f'AND NOT ({TODO}))')


def accounts(configured):
    """The ids of the Work connections among these, sorted."""
    from machine.graph import core as graph  # noqa: PLC0415 - it imports the store's modules
    return sorted(str(a['id']) for a in configured or () if isinstance(a, dict) and a.get('id') and graph.account_side(a) == SIDE)


def here(db):
    """The same for the connections this Machine has now, as its database connection knows them (row_sides.known); [] when it knows none."""
    return accounts(row_sides.known(db))


def todo(db, suggestion_id, work=None):
    """Whether this to-do is Work and nothing else."""
    return bool(db.execute(f'SELECT 1 FROM suggestions s WHERE s.id=:id AND {TODO}', {'id': suggestion_id, 'work': json.dumps(here(db) if work is None else work)}).fetchone())
