"""The calendar changes of one to-do, approved with one press (up to calendar_writes.MAX_STEPS)."""
from __future__ import annotations

import next_actions
from machine.owner_error import OwnerError
from machine.sending import calendar_writes


def confirm(store, suggestion_id, revisions, approval_id, source):
    """All of them are in the outbox or none is, so a restart halfway goes on with the rest. Each is a send of its own (its own event
    id), so none goes out twice, one that fails leaves the others alone, and pressing again only does what is left."""
    if not isinstance(revisions, list) or not 2 <= len(revisions) <= calendar_writes.MAX_STEPS or len({str(r) for r in revisions}) != len(revisions):
        raise ValueError('revisions is a list of the calendar steps that were shown')
    with store.connect() as db:
        db.execute('BEGIN IMMEDIATE')
        row = db.execute('SELECT next_action FROM suggestions WHERE id=?', (suggestion_id,)).fetchone()
        steps = [next_actions.selected(row['next_action'], r) if row and row['next_action'] else None for r in revisions]
        if any(not s or s['kind'] != 'calendar' or s.get('part') for s in steps):  # a line's step has its own approval
            raise OwnerError('This result changed or is no longer ready. Use its current buttons.', field='todo_changed')
        results = [store.confirm_action(suggestion_id, r, f'{approval_id}:{at}', source, within=db) for at, r in enumerate(revisions, 1)]
    return {'status': 'queued', 'steps': results}
