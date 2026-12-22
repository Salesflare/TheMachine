"""When a run is over: its result is saved and what the save answered leaves the model nothing to do or say. Without this
every run pays for one more model call, with its whole session, to hear "saved" back."""
from __future__ import annotations

import json

# What a save answers when it went through as asked. A field, status or note that isn't here (a title that stayed, a change
# not applied, words the owner must be told, a check's remark) goes to the model, as in OpenClaw.
FIELDS = {'status', 'note', 'title', 'applied', 'returns_at', 'snoozed_until', 'reported', 'reason', 'questions'}
REVIEWED = {'status', 'stages', 'replayed'}  # of finish_analysis; `not_saved` is for the model to read
SAVED = {'prepared', 'snoozed', 'blocked', 'completed'}
NOTES = ('', 'Result saved. The service itself executed nothing.',
         'Result saved and the to-do is snoozed until then. Do not also add an automation or reminder for it.',
         'Check scheduled. The to-do comes back with the result. Do not also add an automation or reminder for it.',
         'Result saved; the confirmed step went through, so the card is done.')


def action(arguments):
    try:
        return json.loads(arguments or '{}').get('action')
    except (ValueError, AttributeError):
        return None


def ends(kind, arguments, output):
    """True: the run is finished with this call. False: the model must read the answer first. None: a lookup, neither."""
    try:
        answer = json.loads(output)
    except ValueError:
        return False  # words after the answer: a remark, or cut
    if not isinstance(answer, dict) or answer.get('error'):
        return False
    if action(arguments) not in kind.ends_with:
        return None
    if kind.name == 'review':
        return set(answer) <= REVIEWED and answer.get('status') == 'complete'
    return set(answer) <= FIELDS and answer.get('status') in SAVED and (answer.get('note') or '') in NOTES
