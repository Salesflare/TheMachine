"""A new to-do that says itself nothing is left to do ("No follow-up needed on ...") is not made (2026-12): the message
that settled the matter was in the same batch, and the review wrote its verdict as a to-do instead of a no_todo line.

The review itself is not asked about it: a field for the open step in its answer cost needed to-dos (evals/nothing-left).
Instead the small model gets one short question about an answer's new to-dos together, their titles and texts only
(machine/prompts/settled.py). No new to-do: no question. No small model, one the prompt is not measured on, no answer in
SECONDS, a failed call, an unclear answer or any doubt: the to-do is made. The log has counts, never a text."""
import re
import threading

import model_service
from machine.config import LOG
from machine.prompts.settled import settled_answer, settled_prompt
from models import small_model

SECONDS = 10  # the review waits for it meanwhile
WHY_MAX = 140  # characters of the line the owner reads
CALIBRATED = ('gpt-6-luna',)  # evals/nothing-left/check.py


def asked(app, todos):
    """The small model's answer, within SECONDS whatever way the turn goes; '' for none."""
    given, said = app.__dict__.get('settled_turn'), []
    prompt = settled_prompt(todos)
    if given:
        return given(prompt)
    model = small_model(app.config)
    if not model or model[0].rpartition('/')[2] not in CALIBRATED:
        return ''

    def ask():
        try:
            said.append(model_service.run(app.config, prompt, model[0], model[1], timeout=SECONDS, purpose='settled'))
        except Exception as error:  # noqa: BLE001 - no answer: every to-do is made
            LOG.info('settled to-dos check error=%s', type(error).__name__)
    thread = threading.Thread(target=ask, name='settled', daemon=True)
    thread.start()
    thread.join(SECONDS)
    return said[0] if said else ''


def why(todo):
    """The to-do's own first sentence, as the line that says why there is none."""
    text = ' '.join(str(todo['body']).replace('**', '').split())
    first = re.split(r'(?<=[.!?])\s', text)[0]
    return first if len(first) <= WHY_MAX else first[:WHY_MAX].rsplit(' ', 1)[0] + '…'


def without_settled(app, answer):
    """A review's answer with each new to-do that says nothing is left as a no_todo line of its messages; a line the
    answer gives a message itself comes after it, and so counts."""
    todos, lines = answer.get('todos'), answer.get('no_todo') or []
    if not isinstance(todos, list) or not isinstance(lines, list):
        return answer  # told back or refused as any answer in the wrong shape
    new = [t for t in todos if isinstance(t, dict) and t.get('title') and t.get('body') and isinstance(t.get('event_ids'), list)
           and not t.get('card_id')]  # an open one is never dropped here, nor one whose text says nothing either way
    if not new:
        return answer
    found = settled_answer(asked(app, new), len(new))
    LOG.info('settled to-dos check asked=%d not_made=%d', len(new), len(found))
    if not found:
        return answer
    out = {id(new[n]) for n in found}
    return {**answer, 'todos': [t for t in todos if id(t) not in out],
            'no_todo': [{'event_id': i, 'why': why(t)} for t in new if id(t) in out for i in t['event_ids']] + lines}
