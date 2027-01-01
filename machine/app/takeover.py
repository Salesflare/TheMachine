"""Recurring work to take over, the App's part (machine/routines/takeover.py): when the small model sorts the counted times into kinds of work,
within the shared purse (machine/store/findings.py) and the usage budget. Nothing is shown or said.
A mixin of App (machine/main.py, APP_MIXINS)."""
import sqlite3
import threading

import i18n
import model_service
import timeutil
from machine import hosted_load, locale_prefs, model_reply, steps_apart
from machine.admin import cost
from machine.config import LOG
from machine.routines import takeover
from machine.store import findings, row_sides

CALLS = 10          # questions in one turn, one after the other
TURN_SECONDS = 180


class TakeoverApp:
    ACTIONS = {}

    def takeover_step(self):
        """Its turn, about every ten minutes while `takeover` is on (machine/routines/finding_steps.py): the next times to sort, once a week when
        the first ones are done, in a thread of its own. True when it began."""
        thread, now = getattr(self, '_takeover_thread', None), timeutil.clock()
        if thread and thread.is_alive() or hosted_load.night(self.config, now.isoformat()):
            return False
        with self.store.connect() as db:
            mark = db.execute('SELECT day FROM time_drain_mark WHERE id=1').fetchone()
            ready = bool(mark and mark['day']) and takeover.turn(db, now) and findings.left(db, self.config) > 0
        if not ready or self.background_pause(job='takeover') or not self.background_spaced():
            return False
        self.background_started()
        self._takeover_thread = threading.Thread(target=self.takeover_group, name='takeover', daemon=True)
        self._takeover_thread.start()
        return True

    def takeover_group(self):
        """Up to CALLS questions: the newest times without a kind, sorted. How many were."""
        from machine.help import chat as help_chat
        now, sorted_, asked = timeutil.clock(), 0, 0
        try:
            with self.store.connect() as db:
                room, since = takeover.turn(db, now), takeover.since(db, now)
            sides = [{'id': a['id'], 'scope': side} for a in self.config.get('accounts') or [] if (side := row_sides.account_side(self.config['accounts'], a['id']))]
            while room and asked < CALLS:
                found = steps_apart.finder(self.store, 'takeover', 'waiting', sides, since, min(room, takeover.READ))
                if found is None:
                    return sorted_  # no free slot: the next turn
                with self.store.connect() as db:
                    db.execute('BEGIN IMMEDIATE')
                    takeover.leave_out(db, found['out'])
                if not found['items'] and not found['out']:
                    room = 0
                before = sorted_
                for area in takeover.AREAS:
                    items = [i for i in found['items'] if i['area'] == area]
                    for start in range(0, len(items), takeover.ASKED):
                        if asked >= CALLS or asked and not self.takeover_may():
                            return sorted_
                        asked += 1
                        part = items[start:start + takeover.ASKED]
                        kept = self.takeover_sort(area, part)
                        sorted_ += kept
                        room = max(0, room - len(part))
                        with self.store.connect() as db:
                            db.execute('BEGIN IMMEDIATE')
                            takeover.took(db, now, room)
                if found['items'] and sorted_ == before:
                    return sorted_  # nothing could be read of any answer: not again right away
            if not room:
                self.takeover_join()
                with self.store.connect() as db:
                    db.execute('BEGIN IMMEDIATE')
                    takeover.over(db, now)
        except help_chat.Unavailable:
            LOG.info('takeover: no model now')
        except (sqlite3.Error, OSError, ValueError, TypeError, KeyError) as error:  # the next turn goes on from the same place
            LOG.warning('takeover sort error=%s', type(error).__name__)
        finally:
            LOG.info('takeover sorted=%d questions=%d', sorted_, asked)
        return sorted_

    def takeover_may(self):
        """Whether the next question may go: money left, and nothing that goes first."""
        with self.store.connect() as db:
            left = findings.left(db, self.config)
        return left > 0 and not self.background_pause(job='takeover')

    def takeover_sort(self, area, items):
        """One question over these times of one area; how many got a kind, or were found to be none."""
        with self.store.connect() as db:
            kinds = takeover.shown_kinds(db, area)
        language = i18n.language_name(locale_prefs.language_of(self.config))
        found = self.takeover_ask(takeover.question(area, items, kinds, language), lambda reply: takeover.parse(reply, items, kinds))
        if not found:
            return 0
        with self.store.connect() as db:
            db.execute('BEGIN IMMEDIATE')
            return takeover.keep(db, area, found)[0]

    def takeover_join(self):
        """At the end of a round: the names that turn out to be one and the same work, per area."""
        for area in takeover.AREAS:
            with self.store.connect() as db:
                kinds = takeover.shown_kinds(db, area)
            groups = self.takeover_ask(takeover.join_question(kinds), lambda reply, kinds=kinds: takeover.join_parse(reply, kinds)) if len(kinds) > 1 and self.takeover_may() else None
            if groups:
                with self.store.connect() as db:
                    db.execute('BEGIN IMMEDIATE')
                    takeover.join(db, groups)

    def takeover_ask(self, text, parse):
        """parse of the small model's answer, None when it can't be read twice or no model may be asked. What it took leaves the purse."""
        stand_in = getattr(self, 'takeover_model', None)  # tests and evals: (prompt, usage) -> reply
        way = None if stand_in else cost.reader(self.config, getattr(self, 'model_usage', None))
        if not stand_in and not way:
            return None  # a key of theirs whose small model we don't know the price of
        used = []
        try:
            return model_reply.ask(lambda t: stand_in(t, used) if stand_in else model_service.run(self.config, t, *way, timeout=TURN_SECONDS, usage=used, purpose='takeover'), text, parse)
        except model_reply.Unreadable:
            LOG.info('takeover: an answer could not be read')
            return None
        finally:
            with self.store.connect() as db:
                db.execute('BEGIN IMMEDIATE')
                for u in used:
                    findings.spend(db, self.config, int(u.get('input') or 0) + int(u.get('cached') or 0), int(u.get('output') or 0), u.get('model') or (way or ('',))[0])
