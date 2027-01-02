"""Work that keeps coming back, the App's part (machine/routines/takeover.py): when the small model sorts the counted times into kinds of work,
within the shared purse (machine/store/findings.py) and the usage budget; when one is prepared at its next occasion (takeover_offer.py), and what
the owner answers under that to-do.
A mixin of App (machine/main.py, APP_MIXINS)."""
import datetime as dt
import json
import sqlite3
import threading
import uuid

import i18n
import model_service
import timeutil
from machine import feature_flags, hosted_load, locale_prefs, model_reply, steps_apart
from machine.admin import cost
from machine.config import LOG
from machine.owner_error import OwnerError
from machine.routines import takeover, takeover_follow, takeover_offer
from machine.store import findings, row_sides
from models import background_model

OFFER_EVERY = 1200  # seconds between two looks for one that is due
CALLS = 10          # questions in one turn, one after the other
TURN_SECONDS = 180
TOKENS_OUT = 4000    # of one answer, thinking included: what is held for it in the purse before a call


class TakeoverApp:
    ACTIONS = {'takeover_answer': 'takeover_answer', 'takeover_follow': 'takeover_go_on'}

    def takeover_step(self):
        """Its turn, about every ten minutes while `takeover` is on (machine/routines/finding_steps.py): the next times to sort, once a week when
        the first ones are done, in a thread of its own. True when it began."""
        thread, now = getattr(self, '_takeover_thread', None), timeutil.clock()
        self.takeover_look_after(now)
        if thread and thread.is_alive() or hosted_load.night(self.config, now.isoformat()):
            return False
        with self.store.connect() as db:
            mark = db.execute('SELECT day FROM time_drain_mark WHERE id=1').fetchone()
            go = bool(mark and mark['day']) and findings.left(db, self.config) > 0
            ready = go and (self.takeover_group if takeover.turn(db, now) else self.takeover_next if self.takeover_due(db, now) else None)
        if not ready or self.background_pause(job='takeover') or not self.background_spaced():
            return False
        self.background_started()
        self._takeover_thread = threading.Thread(target=ready, name='takeover', daemon=True)
        self._takeover_thread.start()
        return True

    def takeover_look_after(self, now):
        """In plain code: what became of the piece that was being made, and once a day whether what is prepared each time is used: if not, it pauses and
        asks (takeover_follow.py)."""
        with self.store.connect() as db:
            waits = db.execute('SELECT 1 FROM routines WHERE state=? UNION ALL SELECT 1 FROM work_kinds WHERE state=? LIMIT 1', (takeover_offer.FIRST, takeover_offer.FIRST)).fetchone()
        if waits:
            with self.routines_lock(), self.store.connect() as db:
                db.execute('BEGIN IMMEDIATE')
                takeover_offer.settle(db)
        day = now.astimezone(timeutil.local_tz()).date().isoformat()
        with self.store.connect() as db:
            if findings.state(db, 'takeover', 'followed') == day:
                return
        with self.routines_lock(), self.store.connect() as db:
            db.execute('BEGIN IMMEDIATE')
            findings.set_state(db, 'takeover', 'followed', day)
            paused = takeover_follow.step(db, self.store.suggest, self.config.get('accounts') or [], self.routines_now(), now)
        if paused:
            LOG.info('takeover paused=%d', paused)

    def takeover_go_on(self, name, args, owner_dashboard=False):
        """What the owner does on the to-do that asks: stop, go on, or go on with a change in their own words."""
        if not owner_dashboard:
            raise OwnerError('Only the owner answers this, on the dashboard')
        todo, what = str(args.get('id') or ''), args.get('what')
        if what not in ('stop', 'on', 'change'):
            raise OwnerError('stop, on or change')
        with self.routines_lock(), self.store.connect() as db:
            db.execute('BEGIN IMMEDIATE')
            done = takeover_follow.answer(db, todo, what, args.get('text'), self.routines_now(), self.routines_stamp())
        self.store.decide(todo, 'complete', '', f'takeover-ask-{todo}-{timeutil.stamp()}', 'dashboard')
        return done

    def takeover_due(self, db, now):
        """Whether to look for one that is due: now and then, while there is room for an offer and none is being made or waits for an answer."""
        at = findings.state(db, 'takeover', 'offer')
        return (not at or (now - dt.datetime.fromisoformat(at)).total_seconds() >= OFFER_EVERY) and findings.room(db, 'takeover', now.isoformat()) > 0 and not takeover_offer.busy(db)

    def takeover_next(self):
        """Starts the one piece of work whose time it is, on its rhythm or because something came in that starts it: {'run'} or {'todo'}, or None."""
        now = timeutil.clock()
        with self.store.connect() as db:
            db.execute('BEGIN IMMEDIATE')
            findings.set_state(db, 'takeover', 'offer', now.isoformat())
            at, _, last = (findings.state(db, 'takeover', 'news') or '').partition(' ')
        asked = not at or (now - dt.datetime.fromisoformat(at)).total_seconds() >= takeover_offer.NEWS_HOURS * 3600
        sides = [{'id': a['id'], 'scope': side} for a in self.config.get('accounts') or [] if (side := row_sides.account_side(self.config['accounts'], a['id']))]
        own = sorted({str(a['email']).lower() for a in self.config.get('accounts') or [] if a.get('email')})
        found = steps_apart.finder(self.store, 'takeover', 'due', now.isoformat(), sides, own, sorted(self.routines_owner_ids()), int(last or 0) if asked else None)
        if not found:
            return None
        kind, when, event = found['due'], '', None
        if not kind and asked:
            kind, when, event = self.takeover_came(found)
            with self.store.connect() as db:
                db.execute('BEGIN IMMEDIATE')
                findings.set_state(db, 'takeover', 'news', f"{now.isoformat()} {found['last']}")
        return self.takeover_begin(kind, when, event) if kind else None

    def takeover_came(self, found):
        """(the kind, when it comes back, the message) of what came in that starts one of them: one small question per area."""
        language = i18n.language_name(locale_prefs.language_of(self.config))
        for area in takeover.AREAS:
            kinds, items = ([x for x in found[of] if x['area'] == area] for of in ('kinds', 'items'))
            if kinds and items and self.takeover_may():
                one = self.takeover_ask(takeover_offer.question(kinds, items, language), lambda reply, kinds=kinds, items=items: takeover_offer.parse(reply, kinds, items))
                if one:
                    return one[0], one[2], one[1]['event_id']
        return None, '', None

    def takeover_begin(self, kind, when='', event=None):
        with self.routines_lock(), self.store.connect() as db:
            db.execute('BEGIN IMMEDIATE')
            made = takeover_offer.begin(db, kind, kind['way'], self.config.get('accounts') or [], self.routines_now(), self.routines_stamp(), when, event)
        if made and made.get('todo'):
            self.takeover_ahead(made['todo'])
        elif made:
            self.routines_wake().set()
        LOG.info('takeover begun=%s', next(iter(made)) if made else None)
        return made

    def takeover_ahead(self, todo):
        """A to-do there was already gets its piece ready too, when nobody worked on it yet."""
        if self.config.get('prepare_ahead', True) is False:
            return
        with self.store.connect() as db:
            db.execute('BEGIN IMMEDIATE')
            if db.execute("SELECT 1 FROM suggestions s WHERE id=? AND status='pending' AND NOT EXISTS(SELECT 1 FROM decisions d WHERE d.suggestion_id=s.id)", (todo,)).fetchone():
                self.store.start_ahead(db, todo, 'ahead:' + uuid.uuid4().hex)

    def takeover_joins(self, routine, run_id):
        """The open to-do about the messages that started this run, when there is one: what it made goes under that, and no second to-do comes."""
        kind = takeover_offer.of_routine(routine['why'])
        with self.store.connect() as db:
            run = db.execute('SELECT events FROM routine_runs WHERE id=?', (run_id,)).fetchone()
            todo = kind and run and run['events'] and takeover_offer.there(db, 'work' if routine['work'] else 'personal', json.loads(run['events']))
            if not todo:
                return None
            db.execute('BEGIN IMMEDIATE')
            if routine['state'] == takeover_offer.FIRST:
                takeover_offer.offered(db, kind, todo)
            else:
                takeover.did(db, kind, todo)
        self.takeover_ahead(todo)
        return todo

    def takeover_answer(self, name, args, owner_dashboard=False):
        """The owner's yes or no under a piece, on the dashboard only. The to-do itself stays as it is: it is theirs to send."""
        if not owner_dashboard:
            raise OwnerError('Only the owner answers this, on the dashboard')
        if not isinstance(args.get('yes'), bool):
            raise OwnerError('yes: true or false')
        with self.routines_lock(), self.store.connect() as db:
            db.execute('BEGIN IMMEDIATE')
            return takeover_offer.answer(db, str(args.get('id') or ''), args['yes'], self.routines_now(), self.routines_stamp())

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
                self.takeover_name(sides)
                self.takeover_join()
                self.takeover_check(sides, now)
                self.takeover_again(sides, now)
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
            return takeover.keep(db, area, found, items)[0]

    def takeover_name(self, sides):
        """Kinds that lost their name with a deleted message get one from what is left."""
        with self.store.connect() as db:
            kinds = takeover.unnamed(db, sides)
        language = i18n.language_name(locale_prefs.language_of(self.config))
        for kind in kinds:
            found = self.takeover_may() and self.takeover_ask(takeover.question(kind['area'], kind['items'], [], language), lambda reply, items=kind['items']: takeover.parse(reply, items, []))
            if found:
                with self.store.connect() as db:
                    db.execute('BEGIN IMMEDIATE')
                    takeover.named_again(db, kind, found)

    def takeover_check(self, sides, now):
        """At the end of a round: each kind's times, looked at together. What was put there by its name alone and isn't that work, goes."""
        language = i18n.language_name(locale_prefs.language_of(self.config))
        for kind in steps_apart.finder(self.store, 'takeover', 'together', sides, now.isoformat()) or []:
            way, read = (takeover.remind, takeover.remind_parse) if takeover.reminders(kind) else (takeover.check, takeover.check_parse)
            found = self.takeover_may() and self.takeover_ask(way(kind, language), lambda reply, kind=kind, read=read: read(reply, kind))
            if found:
                with self.store.connect() as db:
                    db.execute('BEGIN IMMEDIATE')
                    takeover.keep(db, kind['area'], found, kind['items'])

    def takeover_again(self, sides, now):
        """At the end of a round: what was set aside, looked at together. A time in between forty others is easily missed, and a kind has its name by now."""
        items = steps_apart.finder(self.store, 'takeover', 'set_aside', sides, now.isoformat()) or []
        language = i18n.language_name(locale_prefs.language_of(self.config))
        for area in takeover.AREAS:
            mine = [i for i in items if i['area'] == area]
            for start in range(0, len(mine), takeover.ASKED * 2):
                part = mine[start:start + takeover.ASKED * 2]
                with self.store.connect() as db:
                    kinds = takeover.shown_kinds(db, area, takeover.TOGETHER)
                if len(part) < takeover.TOGETHER or not self.takeover_may():
                    continue
                found = self.takeover_ask(takeover.second_look(area, part, kinds, language), lambda reply, part=part, kinds=kinds: takeover.second_parse(reply, part, kinds))
                if found:
                    with self.store.connect() as db:
                        db.execute('BEGIN IMMEDIATE')
                        takeover.keep(db, area, found, part)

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

    def takeover_test(self, kind, asked='', learned=None):
        """Learns one kind and tests it on its newest moments (takeover_replay.run), and keeps what came of it. None when no model answered.
        asked, learned: what the owner asked since, over what was learned before."""
        from machine.help import chat as help_chat
        language, now = i18n.language_name(locale_prefs.language_of(self.config)), timeutil.clock()
        found = steps_apart.finder(self.store, 'takeover', 'moments', kind['id'], self.takeover_own(), sorted(self.routines_owner_ids()), now.isoformat())
        if not found:
            return None
        with self.store.connect() as db:
            found['routines'] = takeover_offer.have(db)
        try:
            main = lambda text, parse: self.takeover_ask(text, parse, main=True)  # noqa: E731
            read = lambda what, *more: steps_apart.finder(self.store, 'takeover', 'sources', what, kind['id'], self.takeover_own(), sorted(self.routines_owner_ids()), now.isoformat(), self.config, *more)  # noqa: E731
            made = takeover_sources.run(found, kind['label'], main, self.takeover_ask, language, read, now.isoformat(), learned, asked)
            fix = takeover_fix.look(found, kind['label'], main, language) if 'result' in made and not learned else None
        except help_chat.Unavailable:
            LOG.info('takeover: no model now')
            return None
        tested = 'result' in made
        with self.store.connect() as db:
            db.execute('BEGIN IMMEDIATE')
            kept = takeover_offer.stamped(takeover_replay.kept(made, asked), now) if tested else None
            if kept:
                kept['before'] = kind.get('lately') or kind.get('times') or (kind.get('kept') or {}).get('before')
            if fix:
                made['fix'] = kept['fix'] = {**fix, 'test': kept['test'] + '-fix'}
            if tested or not learned:  # a change of the owner's that couldn't be tried leaves what there was
                takeover.learned(db, kind['id'], kept, takeover_replay.rests_on(made, found) if tested else [],
                                 kind['state'] if learned else takeover_offer.TESTED if tested and made['result']['good'] else takeover_offer.RESTS, now.isoformat())
        LOG.info('takeover tested same=%s of=%s serious=%s why=%s', *((made.get('result') or {}).get(k) for k in ('same', 'of', 'serious')), made.get('why') or (made.get('result') or {}).get('why'))
        return made

    def takeover_ask(self, text, parse, main=False):
        """parse of the small model's answer (main: of the one their background work runs on), None when it can't be read twice or no model may be asked.
        What it took leaves the purse."""
        stand_in = getattr(self, 'takeover_main' if main else 'takeover_model', None)  # tests and evals: (prompt, usage) -> reply
        big = '/'.join(background_model(self.config) or ()) or None, None
        way = None if stand_in else big if main else cost.reader(self.config, getattr(self, 'model_usage', None))
        if not stand_in and not way:
            return None  # a key of theirs whose small model we don't know the price of
        used, model = [], (way or ('',))[0] or ''
        with self.store.connect() as db:
            db.execute('BEGIN IMMEDIATE')
            held = findings.reserve(db, self.config, len(text) // 3, TOKENS_OUT, model)
        if held is None:
            LOG.info('takeover: the purse is empty')
            return None
        try:
            return model_reply.ask(lambda t: stand_in(t, used) if stand_in else model_service.run(self.config, t, *way, timeout=TURN_SECONDS, usage=used, purpose='takeover'), text, parse)
        except model_reply.Unreadable:
            LOG.info('takeover: an answer could not be read')
            return None
        finally:
            with self.store.connect() as db:
                db.execute('BEGIN IMMEDIATE')
                for u in used or [{}]:
                    findings.spend(db, self.config, int(u.get('input') or 0) + int(u.get('cached') or 0), int(u.get('output') or 0), u.get('model') or model, held=held)
                    held = 0.0
