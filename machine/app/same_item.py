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


def checker(config):
    """store.same_item: (kind, removed texts, new text) -> index of the removed one new says again, or None.
    config: a function giving the app's config now (it may change while the app runs)."""
    def check(kind, removed, new):
        model = small_model(config())
        if not model or not removed:
            return None
        try:
            reply = model_service.run(config(), same_item_prompt(kind, removed, new), model[0], model[1], timeout=TIMEOUT)
        except Exception as error:  # no answer: only the same words are held back
            LOG.info('same item check error=%s', type(error).__name__)
            return None
        return same_item_answer(reply, len(removed))
    return check
