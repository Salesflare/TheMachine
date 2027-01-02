"""A to-do with everything one change touches (machine/routines/consequences.py): a line per thing (findings.keep_parts), each
with the step that was prepared for it and its own approval. A step carries the id of its line (`part`), never its place.

Nothing here approves or sends. It keeps the steps and their lines together: a step is only for a line of this to-do that is
still open, a new preparation never loses what was prepared for the other lines, and the to-do is done once no line is open."""
import json
import sqlite3
import time

import i18n
from machine import locale_prefs, talk_live, todo_states
from machine.knowledge import trip_notes
from machine.owner_error import OwnerError
from machine.prompts.result_check import data as prompt_data
from machine.store import findings, outcomes, proposals
from machine.store.machine_cards import close_by_itself
from timeutil import now

READS = ('SELECT f.suggestion_id,p.id AS item,p.n,p.text,p.sure,p.state,p.at,p.ref FROM findings f CROSS JOIN finding_parts p ON p.finding_id=f.id '
         'WHERE f.suggestion_id IN (SELECT value FROM json_each(?)) ORDER BY p.n')
LEFT = ('open', 'waiting')  # a line that still needs something
# What the review of a step shows of it (todos-send.js sendShown has the same)
SHOWN = ('to', 'cc', 'bcc', 'subject', 'body', 'message', 'preview', 'description', 'title', 'when', 'notes', 'guests', 'removed')


def _lines(db, suggestion_id):
    try:
        return {r['item']: dict(r) for r in db.execute(READS, (json.dumps([suggestion_id]),))}
    except sqlite3.OperationalError:  # a database before these tables
        return {}


def is_matter(db, suggestion_id):
    return bool(_lines(db, suggestion_id))


def view(db, suggestion_id, rows=None):
    """What the to-do shows of its lines: [{id, text, ask, state, at, picks}], or None for any other to-do. ask: a question to the
    owner, not a step; picks: what they can choose there, where that isn't It's fine or Change it."""
    rows = _lines(db, suggestion_id) if rows is None else rows
    return {'parts': [{'id': r['item'], 'text': said.get('text') or '', 'ask': r['sure'] == 'maybe', 'state': r['state'], 'at': r['at'],
                       **({'picks': [{'label': p['label'], 'to': p['to']} for p in said['picks']]} if said.get('picks') else {})}
                      for r in sorted(rows.values(), key=lambda r: r['n']) for said in [json.loads(r['text'] or '{}')]]} if rows else None


def lines(db, suggestion_id):
    """[{'id', 'text', 'step', 'ask', 'state', 'ref'}] of this to-do, in their order."""
    return [{'id': r['item'], 'text': said.get('text') or '', 'step': said.get('step') or '', 'ask': r['sure'] == 'maybe', 'state': r['state'], 'ref': r['ref'], 'apart': bool(said.get('apart')), 'name': said.get('name') or '', 'picks': said.get('picks') or []}
            for r in sorted(_lines(db, suggestion_id).values(), key=lambda r: r['n']) for said in [json.loads(r['text'] or '{}')]]


def of_finding(db, finding):
    """(the to-do of this finding while it is open or None, its lines, also those of one that is closed)."""
    row = db.execute('SELECT s.id,s.status FROM findings f JOIN suggestions s ON s.id=f.suggestion_id WHERE f.id=?', (finding,)).fetchone()
    return (row['id'] if row['status'] in todo_states.OPEN else None, lines(db, row['id'])) if row else (None, [])


def annotate(db, cards):
    """card['clash'] on a to-do whose plan something on the other side, Work or Personal, ran into: what that is, for the owner's own dashboard, as
    calendar_clashes.annotate does. Read here and never stored on the to-do, so a Fleet, a handoff or its preparation doesn't see it."""
    live = {c['id']: c for c in cards if c.get('status') in todo_states.OPEN}
    apart = [x for x in json.loads(findings.state(db, 'consequences', 'seen') or '{}').values() if x.get('other') and x.get('now') and x.get('finding')] if live else ()
    of = {r['id']: r['suggestion_id'] for r in db.execute('SELECT id,suggestion_id FROM findings WHERE id IN (SELECT value FROM json_each(?))', (json.dumps([x['finding'] for x in apart]),))} if apart else {}
    for kept in apart:
        sid, now = of.get(kept['finding']), kept['now']
        row = sid in live and db.execute('SELECT b.rows FROM trip_bookings b JOIN events e ON e.id=b.event_id AND e.deleted=0 WHERE b.event_id=?', (kept['other'],)).fetchone()
        booked = next((b for b in json.loads(row['rows']) if b.get('start') == now['start']), None) if row else None
        if booked:
            title = ', '.join(x for x in (booked.get('number') or booked.get('by'), booked.get('to')) if x)
            live[sid]['clash'] = {'title': title, 'start': now['start'], 'end': now['end'] or now['start'], 'side': ''}
        elif sid in live and not row:  # somebody's message moved something to that day: what it is called, and the day
            said = db.execute('SELECT title,metadata FROM events WHERE id=? AND deleted=0', (kept['other'],)).fetchone()
            day, sender = trip_notes._at(now['start']), said and json.loads(said['metadata'] or '{}')
            if said and day:
                title = said['title'] or str(sender.get('chat_name') or '')
                live[sid]['clash'] = {'title': title[:80], 'start': now['start'], 'end': now['start'], 'when': locale_prefs.day_text(day, weekday=False), 'side': ''}


def brief(db, suggestion_id):
    """What a preparation is told of the lines, '' for any other to-do."""
    here = [x for x in lines(db, suggestion_id) if x['state'] == 'waiting' or x['state'] == 'open' and not x['ask']]
    if not here:
        return ''
    row = db.execute('SELECT next_action FROM suggestions WHERE id=?', (suggestion_id,)).fetchone()
    ready = {s.get('part') for s in _steps(json.loads(row['next_action']) if row and row['next_action'] else None)}
    told = '\n'.join(f"- part {x['id']}{' (has its step already: leave it out, unless the owner asked to change it)' if x['id'] in ready else ''}: {prompt_data(x['text'], 140)}" + (f" Prepare: {prompt_data(x['step'], 220)}" if x['step'] else '') for x in here)
    quiet = '\nA message or body here only says that this time no longer works and asks for another. Give no reason, and none of the kind that hints at one: not that something came up, not that it is private or for work.' if any(x['apart'] for x in here) else ''
    return f'''
One change touches several things, and this to-do has a line for each. Prepare one next action for every line here, with "part" set to the id of its line (up to 8 in all, instead of at most 3):
{told}
Each is shown on its own line and approved there by itself. So each message has one recipient, the new time and only what concerns them: never what else changes, and nobody else's name. What has to change in the owner's calendar is a calendar step, a page only the owner can finish is a link. Write in the conversation they have with that person already when there is one. Look up what you need for the step (until when a change is free, what it costs), and never promise a cost for the owner.
A line you can't prepare stays without a step: save the others, and don't ask about it. Prepare nothing for a line that isn't here: the owner answers those first. The to-do keeps its own title and text, so body is one short sentence.{quiet}'''


def _steps(action):
    action = json.loads(action) if isinstance(action, str) else action
    return list(action['actions']) if action and action.get('kind') == 'menu' else [action] if action else []


def prepared(db, suggestion_id, made, body, row, job, finished):
    """(the steps, the to-do's text) a preparation leaves (steps below). A to-do with lines keeps its own text: its lines say the rest."""
    made = steps(db, suggestion_id, made, row['next_action'] if row else None, job, finished)
    if not row or not is_matter(db, suggestion_id):
        return made, body
    _answers(db, suggestion_id, _steps(made))
    return made, row['body']


def _asked(steps):
    """Who these steps ask something."""
    return list(dict.fromkeys(str(s.get('to_name') or ', '.join(s.get('to') or ()) or s.get('chat_name') or '')[:60] for s in steps if s.get('part') and '?' in str(s.get('body') or '')))


def _answers(db, suggestion_id, steps):
    """A question that goes out isn't the end of it: the to-do is done once they answered (outcomes.py), and comes back when nobody does."""
    over = {k for k, x in _lines(db, suggestion_id).items() if x['state'] in ('skipped', 'done')}
    who = [w for w in _asked([s for s in steps if s.get('part') not in over]) if w]
    outcomes.set_done_when(db, suggestion_id, i18n.t('An answer from {}', ', '.join(who))[:outcomes.MAX] if who else '', 'run')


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


def stale(store, db, suggestion_id):
    """The matter changed again: what was prepared and not sent is about the old time, so it goes. What went out stays as it was sent."""
    here = _lines(db, suggestion_id)
    row = db.execute('SELECT next_action,event_ids FROM suggestions WHERE id=?', (suggestion_id,)).fetchone()
    kept = [s for s in _steps(row['next_action']) if s.get('part') in here and here[s['part']]['state'] == 'sent']
    left = {'kind': 'menu', 'actions': kept} if len(kept) > 1 else kept[0] if kept else None
    store.step_news(db, suggestion_id, left, json.loads(row['event_ids'] or '[]'))


def busy(db, suggestion_id):
    """Whether a run works on it or something of it is on its way: then a change waits."""
    return bool(db.execute("SELECT 1 FROM preparations WHERE suggestion_id=? AND status IN ('queued','starting','running')", (suggestion_id,)).fetchone()
                or db.execute("SELECT 1 FROM action_jobs WHERE suggestion_id=? AND status IN ('queued','sending','uncertain','local_preparation')", (suggestion_id,)).fetchone())


def unsettled(db):
    """The open to-dos with lines of which none needs anything any more."""
    return [r[0] for r in db.execute("SELECT DISTINCT f.suggestion_id FROM findings f JOIN finding_parts p ON p.finding_id=f.id JOIN suggestions s ON s.id=f.suggestion_id "
                                     "WHERE s.status IN (SELECT value FROM json_each(?)) AND NOT EXISTS(SELECT 1 FROM finding_parts q WHERE q.finding_id=f.id AND q.state IN ('open','waiting'))", (json.dumps(todo_states.WAITING_ON_OWNER),))]


def words(action):
    """All that a step says and to whom, as its review shows it."""
    files = [str(f.get('name') or '') for f in action.get('attachments') or () if isinstance(f, dict)]
    return {**{k: action[k] for k in SHOWN if action.get(k)}, **({'files': files} if files else {})}


def saw(db, suggestion_id, revision, shown):
    """The dashboard had this step open for review and says what it showed: kept as seen only when that is all of the step as it is now."""
    row = db.execute('SELECT next_action FROM suggestions WHERE id=?', (suggestion_id,)).fetchone()
    action = next((a for a in _steps(row['next_action']) if a.get('revision') == revision), None) if row and row['next_action'] else None
    if action and action.get('part') and shown == words(action):
        talk_live.saw(db, suggestion_id, revision, talk_live.digest(action), int(time.time() * 1000), proposals.presented(db, suggestion_id, revision))


def refuse(db, suggestion_id, action, source, later=None):
    """Raises for a step whose line the owner put aside, or that is settled already, and for one whose text and recipient were never shown to them in
    full: its line only says what it is about. Wherever the yes comes from, this is the one way into the outbox. later: picked for another time,
    which would put the other lines away with it."""
    if not action.get('part'):
        return
    if later:
        raise OwnerError(i18n.t('This one goes now or not yet: the other lines of the to-do stay with you.'))
    row = db.execute('SELECT state FROM finding_parts WHERE id=?', (action['part'],)).fetchone()
    if not row or row['state'] in ('skipped', 'done'):
        raise OwnerError('This result changed or is no longer ready. Use its current buttons.', field='todo_changed')
    if source == 'assistant' and action['kind'] == 'doc_write' and action.get('op') == 'create':
        return  # a new private doc of their own: it reaches nobody
    if not db.execute('SELECT 1 FROM draft_seen WHERE suggestion_id=? AND revision=?', (suggestion_id, action['revision'])).fetchone():
        raise OwnerError(i18n.t('Open this message first and read it, then send it from there.'))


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


def settle(db, suggestion_id, emptied=False):
    """Closes the to-do when it has lines and none needs anything. emptied: all its lines just went. True when it closed."""
    lines = _lines(db, suggestion_id)
    row = db.execute('SELECT * FROM suggestions WHERE id=?', (suggestion_id,)).fetchone()
    if not (lines or emptied) or not row or row['status'] not in (todo_states.PENDING, todo_states.PREPARED) or any(r['state'] in LEFT for r in lines.values()):
        return False
    if db.execute("SELECT 1 FROM action_jobs WHERE suggestion_id=? AND status IN ('queued','sending','uncertain')", (suggestion_id,)).fetchone():
        return False  # something is still on its way
    if row['done_when'] and any(r['state'] == 'sent' for r in lines.values()) and not outcomes.result_reached(db, row):
        if outcomes._outcome(row).get('state') not in ('waiting', 'still_waiting'):  # its last open line was put aside, and somebody still has to answer
            outcomes.wait_for_result(db, row, '', now())
        return False
    close_by_itself(db, suggestion_id, i18n.t('Everything this change touched is settled.'), now())
    return True


def _chosen(db, part_id, pick):
    """What they chose on a question, kept as what to prepare for it: their words for the chat."""
    finding = db.execute('SELECT finding_id FROM finding_parts WHERE id=?', (part_id,)).fetchone()[0]
    rows = [{**dict(r), 'text': json.loads(r['text'] or '{}')} for r in db.execute('SELECT id,text,sure,event_id,ref FROM finding_parts WHERE finding_id=? ORDER BY n', (finding,))]
    mine = next(r for r in rows if r['id'] == part_id)['text']
    picks = mine.get('picks')
    if not picks:
        return f"{mine.get('text') or ''} {i18n.t('Change it')}"
    if type(pick) is not int or not 0 <= pick < len(picks) or picks[pick]['to'] != 'waiting':
        raise ValueError('pick')
    mine['step'] = picks[pick]['say']
    findings.keep_parts(db, finding, rows)
    return f"{mine['text']} {picks[pick]['label']}"


def answer(app, suggestion_id, part_id, to, pick=None):
    """The owner's word on one line: 'skipped' (Not needed), 'done' (a question: it is fine as it is), 'waiting' (a question: prepare the change)
    or 'open' (taken back). pick: which of the line's own choices, when it has them.
    Cancels nothing that went out and approves nothing."""
    with app.store.connect() as db:
        line = _lines(db, suggestion_id).get(part_id)
        row = db.execute('SELECT status FROM suggestions WHERE id=?', (suggestion_id,)).fetchone()
    if not line or to not in ('skipped', 'done', 'waiting', 'open') or to in ('done', 'waiting') and line['sure'] != 'maybe':
        raise ValueError('suggestion_id, part and to: skipped, done, waiting or open')
    if row['status'] in todo_states.CLOSED or line['state'] not in ({'open': ('skipped', 'done')}.get(to) or ('open',)) or to == 'open' and line['state'] == 'done' and line['sure'] != 'maybe':
        raise OwnerError('This to-do changed. Use its current buttons.', field='todo_changed')
    if to == 'skipped':
        findings.skip_part(app, part_id)
    with app.store.connect() as db:
        db.execute('BEGIN IMMEDIATE')
        said = {'said': _chosen(db, part_id, pick)} if to == 'waiting' else {}
        if to != 'skipped':
            findings.part_state(db, part_id, to)
        steps = _steps(db.execute('SELECT next_action FROM suggestions WHERE id=?', (suggestion_id,)).fetchone()[0])
        if steps and to != 'waiting':
            _answers(db, suggestion_id, steps)
        return {'state': to, 'closed': settle(db, suggestion_id), **said}
