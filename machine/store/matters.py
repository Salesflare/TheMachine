"""A to-do with everything one change touches (machine/routines/consequences.py): a line per thing (findings.keep_parts), each
with the step that was prepared for it and its own approval. A step carries the id of its line (`part`), never its place.

Nothing here approves or sends. It keeps the steps and their lines together: a step is only for a line of this to-do that is
still open, a new preparation never loses what was prepared for the other lines, and the to-do is done once no line is open."""
import json

import i18n
from machine import todo_states
from machine.owner_error import OwnerError
from machine.store import findings
from machine.store.machine_cards import close_by_itself
from timeutil import now

READS = ('SELECT f.suggestion_id,p.id AS item,p.n,p.text,p.sure,p.state,p.at FROM findings f CROSS JOIN finding_parts p ON p.finding_id=f.id '
         'WHERE f.suggestion_id IN (SELECT value FROM json_each(?)) ORDER BY p.n')
LEFT = ('open', 'waiting')  # a line that still needs something


def _lines(db, suggestion_id):
    return {r['item']: dict(r) for r in db.execute(READS, (json.dumps([suggestion_id]),))}


def is_matter(db, suggestion_id):
    return bool(_lines(db, suggestion_id))


def view(db, suggestion_id, rows=None):
    """What the to-do shows of its lines: [{id, text, ask, state, at}], or None for any other to-do. ask: a question to the owner, not a step."""
    rows = _lines(db, suggestion_id) if rows is None else rows
    return {'parts': [{'id': r['item'], 'text': said.get('text') or '', 'ask': r['sure'] == 'maybe', 'state': r['state'], 'at': r['at']}
                      for r in sorted(rows.values(), key=lambda r: r['n']) for said in [json.loads(r['text'] or '{}')]]} if rows else None


def _steps(action):
    action = json.loads(action) if isinstance(action, str) else action
    return list(action['actions']) if action and action.get('kind') == 'menu' else [action] if action else []


def steps(db, suggestion_id, made, before, job=None, finished=False):
    """The steps to save for this to-do, out of what was prepared now (`made`) and what it had (`before`): each belongs to an open line of it,
    and an open line that got none now keeps the one it had. job, finished: the run's confirmed final step went through, so its line is done."""
    lines = _lines(db, suggestion_id)
    new = _steps(made)
    if not lines:
        if any(s.get('part') for s in new):
            raise ValueError('part is only for a to-do with a line for each thing that changed')
        return made
    if finished and job and job['action_id']:
        ran = db.execute('SELECT payload FROM action_jobs WHERE id=?', (job['action_id'],)).fetchone()
        part = json.loads(ran['payload']).get('part') if ran else None
        if part in lines and findings.part_state(db, part, 'done'):
            lines[part]['state'] = 'done'
    for step in new:
        line = lines.get(step.get('part'))
        if step.get('part') and not line:
            raise ValueError('part is the id of one of this to-do’s lines')
        if line and line['sure'] == 'maybe' and line['state'] == 'open':
            raise ValueError('That line is a question to the owner: nothing is prepared for it until they answer')
    new = [s for s in new if not s.get('part') or lines[s['part']]['state'] in LEFT]
    have = {s.get('part') for s in new}
    new += [s for s in _steps(before) if s.get('part') in lines and s['part'] not in have and lines[s['part']]['state'] in (*LEFT, 'sent')]
    new.sort(key=lambda s: lines[s['part']]['n'] if s.get('part') else 99)
    return {'kind': 'menu', 'actions': new} if len(new) > 1 else new[0] if new else None


def refuse(db, action):
    """Raises for a step whose line the owner put aside, or that is settled already."""
    if not action.get('part'):
        return
    row = db.execute('SELECT state FROM finding_parts WHERE id=?', (action['part'],)).fetchone()
    if not row or row['state'] in ('skipped', 'done'):
        raise OwnerError('This result changed or is no longer ready. Use its current buttons.', field='todo_changed')


def sent(db, suggestion_id, job_id):
    """What was approved for a line went out: that line is sent. True while another line still needs something, so the to-do stays."""
    row = db.execute('SELECT payload FROM action_jobs WHERE id=?', (job_id,)).fetchone()
    part = json.loads(row['payload']).get('part') if row else None
    lines = _lines(db, suggestion_id)
    if part in lines and lines[part]['state'] in LEFT:
        findings.part_state(db, part, 'sent')
        lines[part]['state'] = 'sent'
    return any(r['state'] in LEFT for r in lines.values())


def open_steps(db, suggestion_id, actions):
    """These steps without the ones of a line that is settled: they no longer hold the to-do open."""
    lines = _lines(db, suggestion_id)
    return [a for a in actions if a.get('part') not in lines or lines[a['part']]['state'] in LEFT]


def settle(db, suggestion_id):
    """Closes the to-do when it has lines and none needs anything. True when it closed."""
    lines = _lines(db, suggestion_id)
    row = db.execute('SELECT status,next_action FROM suggestions WHERE id=?', (suggestion_id,)).fetchone()
    if not lines or not row or row['status'] not in (todo_states.PENDING, todo_states.PREPARED) or any(r['state'] in LEFT for r in lines.values()):
        return False
    if db.execute("SELECT 1 FROM action_jobs WHERE suggestion_id=? AND status IN ('queued','sending','uncertain')", (suggestion_id,)).fetchone():
        return False  # something is still on its way
    close_by_itself(db, suggestion_id, i18n.t('Everything this change touched is settled.'), now())
    return True


def answer(app, suggestion_id, part_id, to):
    """The owner's word on one line: 'skipped' (Not needed), 'done' (a question: it is fine as it is) or 'open' (taken back).
    Cancels nothing that went out and approves nothing."""
    with app.store.connect() as db:
        line = _lines(db, suggestion_id).get(part_id)
        row = db.execute('SELECT status FROM suggestions WHERE id=?', (suggestion_id,)).fetchone()
    if not line or to not in ('skipped', 'done', 'open') or to == 'done' and line['sure'] != 'maybe':
        raise ValueError('suggestion_id, part and to: skipped, done or open')
    if row['status'] in todo_states.CLOSED or line['state'] not in ({'open': ('skipped', 'done')}.get(to) or ('open',)) or to == 'open' and line['state'] == 'done' and line['sure'] != 'maybe':
        raise OwnerError('This to-do changed. Use its current buttons.', field='todo_changed')
    if to == 'skipped':
        findings.skip_part(app, part_id)
    with app.store.connect() as db:
        db.execute('BEGIN IMMEDIATE')
        if to != 'skipped':
            findings.part_state(db, part_id, to)
        return {'state': to, 'closed': settle(db, suggestion_id)}
