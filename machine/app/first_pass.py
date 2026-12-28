"""The first pass's small model call (machine/store/first_pass.py), from the review worker: before a review reads new
signals, the automated ones are sorted in batches by the main sign-in's small model (models.small_model), and what
clearly needs nothing is set aside, so the big model reads less. A call goes only within the usage budget like every
background turn (model_budget, `signals`: new signals), in a thread of its own so the worker never waits on it, at most
one at a time and one every GAP_SECONDS. Off with review_worker first_pass false, without a small model on the
sign-in, and before the first review finished: then every signal goes to the review as before. A call that fails sorts
nothing (FAIL_SECONDS before the next; one the Gateway refused for its thinking level, logged once, isn't asked again
while the small model and its level stay the same); what it didn't sort goes to the review as before."""
import threading
import time

from machine.help import chat as help_chat
import model_service
from machine.config import LOG
from machine import feature_flags
from machine.app import school_days
from machine.knowledge import trip_notes
from machine.store import first_pass
from models import small_model

GAP_SECONDS = 60
FAIL_SECONDS = 900
TIMEOUT = 120


class FirstPassApp:
    ACTIONS = {}  # no actions: the review worker runs it

    def first_pass_on(self):
        settings = self.config.get('review_worker') or {}
        return bool(settings.get('enabled')) and settings.get('first_pass', True) is not False

    def first_pass_step(self):
        """Start one batch of the first pass when one is due: the thread it runs in, else None."""
        if not self.first_pass_on() or self.__dict__.get('_first_pass_busy') or time.monotonic() < self.__dict__.get('_first_pass_next', 0):
            return None
        model = small_model(self.config)
        if not model or model == self.__dict__.get('_first_pass_refused'):
            return None
        with self.store.connect() as db:
            if not db.execute("SELECT 1 FROM review_runs WHERE status='ok' LIMIT 1").fetchone():
                return None  # the first look reads its week as it is
        self._first_pass_next = time.monotonic() + GAP_SECONDS
        rows = self.store.first_pass_due()
        if not rows or self.background_pause(job='first_pass', signals=True):
            return None
        with self.store.connect() as db:
            own = self.store.review_own_addresses(db)
        self._first_pass_busy = True
        thread = threading.Thread(target=self.first_pass_run, args=(rows, model, own), name='first-pass', daemon=True)
        thread.start()
        return thread

    def first_pass_run(self, rows, model, own=()):
        """One small model call over rows, and its sort kept (Store.first_pass_keep)."""
        try:
            ask = self.__dict__.get('first_pass_model')  # tests: (prompt) -> reply
            bookings, school = feature_flags.on(self.config, 'trip_line'), school_days.on(self.config)
            along = school_days.riders(self, own) if school else []
            text = first_pass.prompt(rows, own, [k for k, on in (('booked', bookings), ('school', school)) if on], along)
            reply = ask(text) if ask else model_service.run(self.config, text, model[0], model[1], timeout=TIMEOUT,
                                                            purpose='first_pass')
            found = first_pass.aside(reply, [r['id'] for r in rows])
            if found is None:
                raise ValueError('no_result')
            kept = self.store.first_pass_keep(rows, found, model[0])
            LOG.info('first pass sorted=%s aside=%s', len(rows), kept)
            if school:
                said = first_pass.named(reply, 'school', [r['id'] for r in rows + along])
                LOG.info('first pass school along=%s named=%s', len(along), school_days.named(self, rows, along, said))
            if bookings and (named := first_pass.named(reply, 'booked', [r['id'] for r in rows])):
                with self.store.connect() as db:
                    db.execute('BEGIN IMMEDIATE')
                    LOG.info('first pass bookings named=%s new=%s', len(named), trip_notes.named(db, named))
        except help_chat.Unavailable as error:
            if error.reason != 'refused':
                self._first_pass_next = time.monotonic() + FAIL_SECONDS
                LOG.warning('first pass error=%s', type(error).__name__)
            else:  # the Gateway refused the model's thinking level: asked again it refuses again
                self._first_pass_refused = model
                LOG.error('first pass stopped: the Gateway refused thinking=%s for model=%s', model[1], model[0])
        except Exception as error:  # nothing sorted: the review reads them as before
            self._first_pass_next = time.monotonic() + FAIL_SECONDS
            LOG.warning('first pass error=%s', type(error).__name__)
        finally:
            self._first_pass_busy = False
