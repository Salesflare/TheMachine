"""A wish for one to-do never becomes a rule for all of them (2026-12): "give her 10% off because they come back" was kept as
"returning customers get 10% off". What a run keeps from the owner's note always had a quote of it, but a real quote says nothing
about how long it holds.

Asked only when a run saves something that steers later work (KINDS) from the owner's own message in a to-do's chat: the small
model copies the words that make it lasting, or says none (machine/prompts/lasting.py). With none, nothing lasting is saved, the
wish stays with its to-do, and the run is told so for its answer. A wish on style they asked for before, on another to-do, is
lasting too. No small model, one the prompt is not measured on, no clear answer or none in SECONDS: saved as before. The log has
counts, never a text."""
import threading

import model_service
from machine.config import LOG
from machine.learning import private_apart
from machine.prompts.lasting import lasting_answer, lasting_prompt
from machine.store.voices import voice_channel
from models import INCLUDED, included, job_model, small_model

SECONDS = 6  # the run waits for its save meanwhile
CALIBRATED = ('gpt-6-luna', 'gpt-6.1-terra')  # evals/regeneration/lasting_calibrate.py, both thinking a little: without it Luna misses a third of the lasting ones
KINDS = ('draft', 'preference', 'voice')
NOT_KEPT = {'saved': False, 'note': 'Not saved for later: their words ask it for this to-do only, so do it here and save it as no other kind. If you mention it, '
                                    'say it is for this one, never that you will remember it or do it next time.'}


def asked_model(config):
    """The small model, when it thinks a little; on Included AI, whose Luna never does, the one its drafts run on. Else None."""
    if included(config):
        drafts = job_model(config, 'drafts')
        return ('/'.join(drafts), 'off') if drafts and drafts[0] == INCLUDED else None  # it thinks a little whatever is asked
    model = small_model(config)
    return model if model and model[1] == 'low' else None


def note(db, decision_id):
    """(their message, their earlier notes on style on other to-dos) for a message in a to-do's chat; None for any other source."""
    row = db.execute("SELECT feedback,suggestion_id FROM decisions WHERE id=? AND choice='other' AND source IN ('telegram','dashboard') AND feedback!=''",
                     (str(decision_id or ''),)).fetchone()
    if not row:
        return None
    return row['feedback'], [r[0] for r in db.execute(
        "SELECT d.feedback,d.suggestion_id FROM decisions d JOIN note_kinds k ON k.decision_id=d.id WHERE k.kind='style' AND d.feedback!='' AND d.suggestion_id!=? "
        'ORDER BY d.created_at DESC LIMIT 5', (row['suggestion_id'],)) if r[1] not in private_apart.apart(db)]


class LastingApp:
    ACTIONS = {}  # no actions: remember_fact asks it (graph_actions.py)

    def one_time_wish(self, args):
        """NOT_KEPT when what a run wants to keep is a wish for this to-do only; None to save it."""
        if args.get('kind') not in KINDS or args.get('replaces') or not str(args.get('text') or '').strip():
            return None
        with self.store.connect() as db:
            said = note(db, args.get('decision_id'))
        model = asked_model(self.config) if said else None
        if not model or model[0].rpartition('/')[2] not in CALIBRATED:
            return None
        message, earlier = said[0], said[1] if args['kind'] in ('draft', 'voice') else []
        keep = str(args['text'])
        if args['kind'] == 'voice':  # a whole block: only what is new in it
            had = {line.strip() for v in self.store.voices() if v['channel'] == voice_channel(args.get('channel')) for line in v['text'].splitlines()}
            keep = '\n'.join(line for line in keep.splitlines() if line.strip() not in had)
            if not keep.strip():
                return None
        answer = self.lasting_ask(lasting_prompt(message, keep, earlier), model)
        lasts = lasting_answer(answer, message, earlier)
        LOG.info('lasting check kind=%s lasting=%s', args['kind'], lasts)
        return NOT_KEPT if lasts is False else None

    def lasting_ask(self, prompt, model):
        """The small model's answer, within SECONDS whatever way the turn goes; None for none."""
        said = []

        def ask():
            try:
                said.append(model_service.run(self.config, prompt, model[0], model[1], timeout=SECONDS, purpose='lasting', work='do_it'))
            except Exception as error:  # noqa: BLE001 - no answer: it is saved as before
                LOG.info('lasting check error=%s', type(error).__name__)
        thread = threading.Thread(target=ask, name='lasting', daemon=True)
        thread.start()
        thread.join(SECONDS)
        return said[0] if said else None
