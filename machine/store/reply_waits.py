"""When they reply, in a to-do's Snooze menu: it goes under Waiting on others without a reminder (the wait a run saves with
outcome waiting and no_reminder) and a message in its conversation brings it back, as any new message does (update_card).
Offered only where its first message is from, or to, someone who can answer. No table: how the to-do was before stands in
the wait's own outcome (before), so Unsnooze puts it back."""
import json

from machine import reply_target, todo_states
from machine.kinds import KINDS
from machine.mail_senders import owner_sent, recipients
from machine.owner_error import OwnerError
from machine.store import decision_rows, outcomes, review_wait, todo_moves
from machine.text import encoded
from timeutil import now

OPTION = 'reply'


def _name(kind, account_id, meta, title, accounts):
    """Who can answer this message, by name, or '': nobody behind a system's mail, nor behind the owner's own to themselves."""
    if not (KINDS.get(kind) or {}).get('send'):
        return ''
    own = {str(a.get('email') or '').lower() for a in accounts} - {''}
    mail = kind == 'gmail.message'
    mine = owner_sent(meta, own) if mail else bool(meta.get('from_me')) or 'SENT' in (meta.get('labels') or ())
    if mail and not mine and review_wait.mail_wait(meta, '', None) not in (None, 'category'):
        return ''
    found = reply_target.target(kind, account_id, meta, title, mine, accounts)
    if not found or mail and set(found.get('to') or ()) <= own:
        return ''
    first = next(iter(recipients(found['people']['to'])), '') if mail else found.get('name')
    return ' '.join(str(first or '').partition('<')[0].replace('"', ' ').split() or str(first or '').strip('<> ').split())[:100]


def names(db, cards, accounts, known=None):
    """{to-do id: who can answer its first message} for the open ones where someone can. known: a dict the caller keeps, so the next
    time only a message that is new or changed is read."""
    first = {}
    for card in cards:
        if card['status'] not in todo_states.OPEN:
            continue
        ids = card['event_ids'] if isinstance(card['event_ids'], list) else json.loads(card['event_ids'] or '[]')
        if ids:
            first[card['id']] = ids[0]
    if not first:
        return {}
    known, whose = {} if known is None else known, encoded(accounts)
    now_there = {r['id']: (r['version'], whose) for r in db.execute(
        'SELECT id,version FROM events WHERE deleted=0 AND id IN (SELECT value FROM json_each(?))', (json.dumps(list(set(first.values()))),))}
    kept = {i: was for i, mark in now_there.items() if (was := known.get(i)) and was[0] == mark}
    if fresh := [i for i in now_there if i not in kept]:
        for r in db.execute('SELECT id,account_id,kind,title,metadata FROM events WHERE id IN (SELECT value FROM json_each(?))', (json.dumps(fresh),)):
            kept[r['id']] = now_there[r['id']], _name(r['kind'], r['account_id'], json.loads(r['metadata'] or '{}'), r['title'], accounts)
    known.update(kept)
    for gone in set(known) - set(kept):  # only what is open now; another status may be built beside this one
        known.pop(gone, None)
    return {sid: kept[i][1] for sid, i in first.items() if i in kept and kept[i][1]}


def before(row):
    """How a to-do that waits for their reply by the owner's own choice was before, or None for any other."""
    outcome = outcomes._outcome(row) or {}
    return outcome.get('before') if row['status'] == todo_states.PREPARED and outcome.get('state') == 'waiting' else None


def start(db, row, accounts, decision_id, source):
    who = names(db, [row], accounts).get(row['id'])
    if not who:
        raise OwnerError('Choose one of the snooze times')
    was = before(row)
    if not was:
        status = row['resume_status'] if row['status'] == todo_states.SNOOZED else row['status']
        was = {'status': status if status in todo_states.OPEN_NOT_SNOOZED else todo_states.PENDING, 'outcome': outcomes._outcome(row) or None}
    stamp = now()
    db.execute('UPDATE suggestions SET outcome=?,snoozed_until=NULL,resume_status=NULL,handled_hint=NULL,early=0,deliver_after=NULL,feedback_until=NULL WHERE id=?',
               (encoded({'state': 'waiting', 'waiting_on': who, 'no_reminder': True, 'before': was}), row['id']))
    todo_moves.transition(db, row['id'], todo_states.PREPARED, 'wait_for_reply', at=stamp)
    decision_rows.write(db, decision_id, row['id'], 'snooze', '', source, stamp, who=decision_rows.AS_NAMED)
    db.execute("UPDATE action_jobs SET status='cancelled',updated_at=? WHERE suggestion_id=? AND status IN ('queued','blocked')", (stamp, row['id']))
    db.execute("UPDATE preparations SET status='cancelled',updated_at=? WHERE suggestion_id=? AND status!='done'", (stamp, row['id']))
    db.execute("UPDATE deliveries SET status='cancelled',reminder=0 WHERE suggestion_id=? AND status='queued'", (row['id'],))
    db.execute('UPDATE deliveries SET needs_edit=1 WHERE suggestion_id=? AND message_id IS NOT NULL', (row['id'],))
    return {'status': todo_states.PREPARED, 'snoozed_until': None, 'waiting_on': who}


def put_back(db, row, was):
    """Out of the wait, as it was before it."""
    db.execute('UPDATE suggestions SET outcome=? WHERE id=?', (encoded(was['outcome']) if was.get('outcome') else None, row['id']))
    todo_moves.transition(db, row['id'], was['status'], 'unsnooze')
    db.execute('UPDATE deliveries SET needs_edit=1 WHERE suggestion_id=? AND message_id IS NOT NULL', (row['id'],))
    return db.execute('SELECT * FROM suggestions WHERE id=?', (row['id'],)).fetchone()


def decide(store, db, row, choice, option, decision_id, feedback, source):
    """(the to-do's row, the decision's answer) when this is about waiting for a reply: into it, or out of it with Unsnooze.
    The answer is None when the decision goes on as any other, as a time picked instead of the wait does."""
    if choice == 'snooze' and option == OPTION:
        from machine.store.decisions import pause_idle_steps  # which imports this module
        waits = start(db, row, store.accounts, decision_id, source)
        pause_idle_steps(db, row['id'])
        return row, waits
    was = before(row) if choice in ('accept', 'snooze') else None
    if not was:
        return row, None
    row = put_back(db, row, was)
    if choice == 'snooze':
        return row, None
    decision_rows.write(db, decision_id, row['id'], choice, feedback[:decision_rows.SAID_MAX], source, now(), who=decision_rows.AS_NAMED)
    if row['status'] in todo_states.PREPARING:
        store.queue_preparation(db, row['id'], decision_id, resume_action=True)
    return row, {'status': row['status'], 'snoozed_until': None, 'unsnoozed': True}
