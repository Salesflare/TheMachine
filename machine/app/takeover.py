"""Work that keeps coming back, the App's part (machine/routines/takeover.py): when the small model sorts the counted times into kinds of work,
within the shared purse (machine/store/findings.py) and the usage budget; when one is prepared at its next occasion (takeover_offer.py), and what
the owner answers under that to-do. Work only: it knows no other connections (work_only.py).
A mixin of App (machine/main.py, APP_MIXINS)."""
import datetime as dt
import json
import sqlite3
import threading
import uuid

import i18n
import timeutil
from machine import feature_flags, hosted_load, locale_prefs, steps_apart
from machine.app.small_ask import ask
from machine.config import LOG
from machine.owner_error import OwnerError
from machine.routines import takeover, takeover_follow, takeover_offer, work_only
from machine.store import findings

OFFER_EVERY = 1200  # seconds between two looks for one that is due
CALLS = 10          # questions in one turn, one after the other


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
        own = sorted({str(a['email']).lower() for a in self.config.get('accounts') or [] if a.get('email')})
        found = steps_apart.finder(self.store, 'takeover', 'due', self.takeover_work(), now.isoformat(), own, sorted(self.routines_owner_ids()), int(last or 0) if asked else None)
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
        """(the kind, when it comes back, the message) of what came in that starts one of them: one small question."""
        kinds, items = found['kinds'], found['items']
        if not kinds or not items or not self.takeover_may():
            return None, '', None
        language = i18n.language_name(locale_prefs.language_of(self.config))
        one = self.takeover_ask(takeover_offer.question(kinds, items, language), lambda reply: takeover_offer.parse(reply, kinds, items))
        LOG.info('takeover came kinds=%d items=%d started=%s', len(kinds), len(items), 'unread' if one is None else bool(one))
        return (one[0], one[2], one[1]['event_id']) if one else (None, '', None)

    def takeover_work(self):
        """The ids of the Work connections: all that is ever read for this."""
        return work_only.accounts(self.config.get('accounts'))

    def takeover_scope(self, args):
        """The connections a to-do's run (the host-bound _prep_run) may read when its to-do is a piece of work that comes back: Work only. None for any other caller."""
        if not args.get('_prep_run'):
            return None
        with self.store.connect() as db:
            row = db.execute('SELECT suggestion_id FROM preparation_runs WHERE job_id=?', (str(args['_prep_run']),)).fetchone()
            return takeover_offer.piece_scope(db, row[0]) if row else None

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
            todo = kind and run and run['events'] and takeover_offer._kind(db, kind) and takeover_offer.there(db, json.loads(run['events']))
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
            work = self.takeover_work()
            while room and asked < CALLS:
                found = steps_apart.finder(self.store, 'takeover', 'waiting', work, since, min(room, takeover.READ))
                if found is None:
                    return sorted_  # no free slot: the next turn
                with self.store.connect() as db:
                    db.execute('BEGIN IMMEDIATE')
                    takeover.leave_out(db, found['out'])
                if not found['items'] and not found['out']:
                    room = 0
                before = sorted_
                for start in range(0, len(found['items']), takeover.ASKED):
                    if asked >= CALLS or asked and not self.takeover_may():
                        return sorted_
                    asked += 1
                    part = found['items'][start:start + takeover.ASKED]
                    sorted_ += self.takeover_sort(part, work)
                    room = max(0, room - len(part))
                    with self.store.connect() as db:
                        db.execute('BEGIN IMMEDIATE')
                        takeover.took(db, now, room)
                if found['items'] and sorted_ == before:
                    return sorted_  # nothing could be read of any answer: not again right away
            if not room:
                self.takeover_name(work)
                self.takeover_join(work)
                self.takeover_check(work, now)
                self.takeover_again(work, now)
                self.takeover_join(work)
                with self.store.connect() as db:
                    db.execute('BEGIN IMMEDIATE')
                    takeover.over(db, now)
                LOG.info('takeover round %s', steps_apart.finder(self.store, 'takeover', 'why', work, now.isoformat()))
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

    def takeover_sort(self, items, work):
        """One question over these times; how many got a kind, or were found to be none."""
        with self.store.connect() as db:
            kinds = takeover.shown_kinds(db, work)
        language = i18n.language_name(locale_prefs.language_of(self.config))
        found = self.takeover_ask(takeover.question(items, kinds, language), lambda reply: takeover.parse(reply, items, kinds))
        self.takeover_noted('sort', found, items)
        if not found:
            return 0
        with self.store.connect() as db:
            db.execute('BEGIN IMMEDIATE')
            return takeover.keep(db, found, items)[0]

    @staticmethod
    def takeover_noted(step, found, items):
        """What the small model made of them, in the log: numbers only, so a Machine that stays silent can be explained. Never a name or a word of theirs."""
        LOG.info('takeover %s %s', step, ' '.join(f'{k}={n}' for k, n in takeover.tally(found or {}, items).items()))

    def takeover_name(self, work):
        """Kinds that lost their name with a deleted message get one from what is left."""
        with self.store.connect() as db:
            kinds = takeover.unnamed(db, work)
        language = i18n.language_name(locale_prefs.language_of(self.config))
        for kind in kinds:
            found = self.takeover_may() and self.takeover_ask(takeover.question(kind['items'], [], language), lambda reply, items=kind['items']: takeover.parse(reply, items, []))
            if found:
                with self.store.connect() as db:
                    db.execute('BEGIN IMMEDIATE')
                    takeover.named_again(db, kind, found)

    def takeover_check(self, work, now):
        """At the end of a round: each kind's times, looked at together. What was put there by its name alone and isn't that work, goes."""
        language = i18n.language_name(locale_prefs.language_of(self.config))
        for kind in steps_apart.finder(self.store, 'takeover', 'together', work, now.isoformat()) or []:
            way, read = (takeover.remind, takeover.remind_parse) if takeover.reminders(kind) else (takeover.check, takeover.check_parse)
            found = self.takeover_may() and self.takeover_ask(way(kind, language), lambda reply, kind=kind, read=read: read(reply, kind))
            moved = {i['ref']: (found or {}).get(i['ref'], kind['id']) for i in kind['items']}
            self.takeover_noted('check', moved, kind['items'])
            if found:
                with self.store.connect() as db:
                    db.execute('BEGIN IMMEDIATE')
                    takeover.keep(db, found, kind['items'])

    def takeover_again(self, work, now):
        """At the end of a round: what was set aside, looked at together. A time in between forty others is easily missed, and a kind has its name by now."""
        items = steps_apart.finder(self.store, 'takeover', 'set_aside', work, now.isoformat()) or []
        language = i18n.language_name(locale_prefs.language_of(self.config))
        for start in range(0, len(items), takeover.ASKED * 2):
            part = items[start:start + takeover.ASKED * 2]
            with self.store.connect() as db:
                kinds = takeover.shown_kinds(db, work, takeover.TOGETHER)
            if len(part) < takeover.TOGETHER or not self.takeover_may():
                continue
            found = self.takeover_ask(takeover.second_look(part, kinds, language), lambda reply, part=part, kinds=kinds: takeover.second_parse(reply, part, kinds))
            self.takeover_noted('again', found, part)
            if found:
                with self.store.connect() as db:
                    db.execute('BEGIN IMMEDIATE')
                    takeover.keep(db, found, part)

    def takeover_join(self, work):
        """At the end of a round: the names that turn out to be one and the same work."""
        with self.store.connect() as db:
            kinds = takeover.shown_kinds(db, work)
        groups = self.takeover_ask(takeover.join_question(kinds), lambda reply: takeover.join_parse(reply, kinds)) if len(kinds) > 1 and self.takeover_may() else None
        LOG.info('takeover join names=%d joined=%d', len(kinds), sum(len(g) - 1 for g in groups or []))
        if groups:
            with self.store.connect() as db:
                db.execute('BEGIN IMMEDIATE')
                takeover.join(db, groups)

    def takeover_ask(self, text, parse):
        return ask(self, text, parse, 'takeover', getattr(self, 'takeover_model', None))
