"""When a run is over: its result is saved and what the save answered leaves the model nothing to do or say. Without this
every run pays for one more model call, with its whole session, to hear "saved" back."""
from __future__ import annotations

import json

from machine.runs import preparation_state
from machine.knowledge import page_making, page_work
from machine.routines import finding_run
from machine.sources import connector_builds

# What a save answers when it went through as asked. A field, status or note that isn't here (a title that stayed, a change
# not applied, words the owner must be told, a check's remark) goes to the model, as in OpenClaw.
FIELDS = {'status', 'note', 'title', 'applied', 'returns_at', 'snoozed_until', 'reported', 'reason', 'questions'}
REVIEWED = {'status', 'stages', 'replayed'}  # of finish_analysis; `not_saved` is for the model to read
SAVED = {'prepared', 'snoozed', 'blocked', 'completed'}
NOTES = ('', 'Result saved. The service itself executed nothing.',
         'Result saved and the to-do is snoozed until then. Do not also add an automation or reminder for it.',
         'Check scheduled. The to-do comes back with the result. Do not also add an automation or reminder for it.',
         'Result saved; the confirmed step went through, so the card is done.')
# What a save says of something it did beside it, word for word (machine/app/card_actions.py); any other words, as of one not kept, are read
DONE_TOO = {'procedure': 'kept: after a check it becomes a skill for later tasks on this site or workflow',
            'method': 'saved: the to-do shows it with Edit and Undo, and the next one follows it',
            'doc_created': 'being made now in the owner’s own Drive, private to them; the to-do shows its link'}


def action(arguments):
    try:
        return json.loads(arguments or '{}').get('action')
    except (ValueError, AttributeError):
        return None


def waits(arguments, output):
    """Whether this save leaves the owner something to do, perhaps on a page the run has open (its tabs stay). None: not a save."""
    try:
        asked, answer = json.loads(arguments or '{}'), json.loads(output)
        args = asked.get('args') or {}
        if asked.get('action') not in ('prepare', 'preparation_blocked') or answer.get('error'):
            return None
        steps = args.get('next_actions') or [args.get('next_action')]
        return (asked['action'] == 'preparation_blocked' or args.get('outcome') in ('your_step', 'needs_you')
                or any(isinstance(s, dict) and s.get('kind') == 'finish' for s in steps))
    except (ValueError, AttributeError, TypeError):
        return None


def left_open(kind, db, job):
    """What a run that stopped is told when its kind must end with a save and it hasn't: the claim and its signals still open.
    Empty when nothing is, also when it never claimed any. A to-do's run: that nothing is saved, by the app's own test."""
    if not kind.must_end:
        return ''
    if kind.name == 'preparation':
        return kind.must_end if preparation_state.waits_for_result(db, job) else ''
    if kind.name == 'page':
        page = page_work.of_job(db, job)
        return kind.must_end.format(ids=', '.join(b['key'] for b in page_work.waits(page))) if page and page_work.waits(page) else ''
    if kind.name == 'pagemaker':
        return kind.must_end.format(ids='hand_in') if page_making.waits(job) else ''
    if kind.name == 'connector':
        return '' if connector_builds.result(job) else kind.must_end.format(ids=', '.join(connector_builds.written(job)) or 'nothing is written')
    if kind.name == 'finding':
        return kind.must_end.format(ids='finding_result') if finding_run.waits(job) else ''
    row = db.execute("SELECT id,items FROM analyses WHERE owner_run=? AND status IN ('running','retryable') LIMIT 1", (job,)).fetchone()
    return row and kind.must_end.format(id=row[0], ids=', '.join(str(i['id']) for i in json.loads(row[1] or '[]') if not i.get('excluded'))) or ''


def told_open(kind, items):
    """How often these items of a run have that already, so it is counted over a restart too."""
    begins = kind.must_end.split('{', 1)[0]
    return sum(bool(begins) and i.get('type') == 'message' and i.get('role') == 'user' and str(i.get('text')).startswith(begins) for i in items)


def ends(kind, arguments, output):
    """True: the run is finished with this call. False: the model must read the answer first. None: a lookup, neither."""
    try:
        answer = json.loads(output)
    except ValueError:
        return False  # words after the answer: a remark, or cut
    if not isinstance(answer, dict) or answer.get('error'):
        return False
    if kind.name == 'page':  # a tool of its own: with rows left out it can give them better, and a table that waits is still to do
        return answer == {'saved': True, 'left': []} if 'saved' in answer and 'left' in answer else None
    if kind.name == 'pagemaker':
        return answer == {'made': True}
    if kind.name == 'connector':
        return answer in ({'placed': True}, {'asked': True})
    if kind.name == 'finding':
        return answer == {'kept': True}
    if action(arguments) not in kind.ends_with:
        return None
    if kind.name == 'review':
        return set(answer) <= REVIEWED and answer.get('status') == 'complete'
    if kind.name == 'routine':  # not saved: once more in the owner's voice; a recipe that wasn't kept: it can pass a better one
        return set(answer) <= {'saved', 'recipe', 'next'} and answer.get('saved') is True and answer.get('recipe', 'kept') == 'kept'
    if answer.get('status') == 'held':  # it lands by itself, or comes back as a run of its own (machine/app/handled_check.py)
        begins, ends_with = preparation_state.HELD
        note = str(answer.get('note'))
        return set(answer) == {'status', 'note'} and note.startswith(begins) and note.endswith(ends_with)
    answer = {k: v for k, v in answer.items() if k not in DONE_TOO or v != DONE_TOO[k]}
    return set(answer) <= FIELDS and answer.get('status') in SAVED and (answer.get('note') or '') in NOTES
