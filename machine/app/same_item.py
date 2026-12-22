"""Whether a fact, rule or promise read again from one note or message is one the owner removed from it (Forget, Not
needed), in other words: one call to the small model (models.small_model) with a strict prompt
(machine/prompts/same_item.py). The Store asks it through `store.same_item`, set by the app, and only when that note
or message has removed items of the same people (facts and rules count together), so most saves make no call. No model, or no answer: only
the same words are held back, as before.

Calibrated on evals/regeneration/same_item_pairs.py (made up): see evals/regeneration/README.md, R2b."""
import model_service
from machine.config import LOG
from machine.prompts.same_item import same_item_answer, same_item_prompt
from models import small_model

TIMEOUT = 30
# The small models the prompt is calibrated on (evals/regeneration/same_item_calibrate.py: no different item held
# back on the held-out pairs). Claude Code's `haiku` held back 7 of 19 different ones in lists, 8 of 19 one by one and
# 4 of 19 with more thinking, so on the Claude CLI route only the same words stay out.
CALIBRATED = ('gpt-6-luna',)


def checker(config):
    """store.same_item: (kind, removed texts, new text) -> index of the removed one new says again, or None.
    config: a function giving the app's config now (it may change while the app runs)."""
    def check(kind, removed, new):
        model = small_model(config())
        if not model or not removed or model[0].rpartition('/')[2] not in CALIBRATED:
            return None
        try:
            used = []  # what the turn used (model_service.counted), logged as counts
            reply = model_service.run(config(), same_item_prompt(kind, removed, new), model[0], model[1], timeout=TIMEOUT, purpose='same_item', usage=used)
            LOG.info('same item check model=%s tokens_in=%s tokens_out=%s', model[0], sum(u.get('input', 0) for u in used),
                     sum(u.get('output', 0) for u in used))
        except Exception as error:  # no answer: only the same words are held back
            LOG.info('same item check error=%s', type(error).__name__)
            return None
        return same_item_answer(reply, len(removed))
    return check
