"""`review_shadow` (off by default): while our own engine does the reviews, OpenClaw is asked the same messages once more, so a to-do
ours missed is noticed. It is one question without tools (the batched review's prompt), and its answer goes nowhere but
machine/store/review_shadow.py: ids and an outcome per message. It never makes a to-do, a fact, a mark or a notification.

- A batched review: the very prompt our engine got.
- A review with tools: the batched prompt for its claim, made when our run claims it, before that run saved anything. Another way
  of reviewing, so a difference is a reason to look, not proof of a miss."""
import json
import logging
import threading

import model_service
from machine import feature_flags, model_reply
from machine.store import review_shadow
from machine.store.review import REVIEW_SESSION_PREFIX
from timeutil import now

LOG = logging.getLogger('personal-assistant')
FLAG = 'review_shadow'


class ReviewShadowApp:
    ACTIONS = {}

    def shadow_on(self):
        return feature_flags.on(self.config, FLAG) and feature_flags.on(self.config, 'own_loop')

    def shadow(self, run_id, asked, model):
        """Asks OpenClaw each prompt, later and apart from the review. asked: [(prompt, its message ids)]."""
        if asked:
            threading.Thread(target=self.shadow_ask, args=(run_id, asked, model), name='review-shadow', daemon=True).start()

    def shadow_ask(self, run_id, asked, model):
        there = {**self.config, 'own_loop': False}  # the way every one-shot call goes today
        todos = 0
        for prompt, ids in asked:
            try:
                answer = model_reply.ask(lambda text: model_service.run(there, text, model[0], model[1], timeout=600, purpose='review_shadow'), prompt, model_reply.read)
                with self.store.connect() as db:
                    review_shadow.keep(db, run_id, review_shadow.outcomes(answer, ids), now(), todos)
                todos += len(answer.get('todos') or []) if isinstance(answer, dict) else 0
            except Exception as error:  # noqa: BLE001 - a comparison that fails changes nothing
                LOG.warning('review shadow error=%s', type(error).__name__)

    def shadow_claim(self, run_id, claim, model):
        """A review with tools just claimed these messages: their batched prompt, made now. Never raises."""
        from machine.app.batch_review import BATCH_CHARS, chunks, message_room  # it imports most of the app
        from machine.prompts.batch_review import batch_prompt
        if not self.shadow_on():
            return
        try:
            claim = json.loads(claim)
            if not claim.get('analysis_id'):
                return
            with self.store.connect() as db:
                ids = [row[0] for row in db.execute('SELECT ref FROM ref_analysis_events WHERE analysis_id=?', (claim['analysis_id'],)) if isinstance(row[0], int)]
            accounts, views = self.review_accounts(), []
            for start in range(0, len(ids), 20):
                views += self.batch_events(accounts, ids[start:start + 20])
            status, context = self.action('status', {'_review_session': REVIEW_SESSION_PREFIX + 'shadow-' + run_id}), {'owner': self.batch_owner_md()}
            room = message_room(accounts, status, claim, context)
            self.shadow(run_id, [(batch_prompt(accounts, part, status, claim, **context), [v['id'] for v in part]) for part in chunks(views, chars=min(BATCH_CHARS, room))], model)
        except Exception as error:  # noqa: BLE001 - the review goes on without it
            LOG.warning('review shadow error=%s', type(error).__name__)
