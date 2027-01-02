"""Recurring work to take over, the App's part (machine/routines/takeover.py): when the small model sorts the counted times into kinds of work,
within the shared purse (machine/store/findings.py) and the usage budget; which kind is tested and offered (takeover_offer.py), and what the
owner answers on that to-do.
A mixin of App (machine/main.py, APP_MIXINS)."""
import datetime as dt
import json
import sqlite3
import threading

import i18n
import model_service
import timeutil
from machine import feature_flags, hosted_load, locale_prefs, model_reply, steps_apart
from machine.admin import cost
from machine.config import LOG
from machine.owner_error import OwnerError
from machine.routines import finding_gate, takeover, takeover_fix, takeover_follow, takeover_offer, takeover_replay, takeover_sources
from machine.store import findings, machine_cards, row_sides
from models import background_model

OFFER_EVERY = 3600  # seconds between two looks for a kind to offer
CALLS = 10          # questions in one turn, one after the other
TURN_SECONDS = 180
TOKENS_OUT = 4000    # of one answer, thinking included: what is held for it in the purse before a call


class TakeoverApp:
    ACTIONS = {'takeover_try': 'takeover_try', 'takeover_examples': 'takeover_answer', 'takeover_start': 'takeover_answer', 'takeover_change': 'takeover_answer', 'takeover_follow': 'takeover_go_on'}

    def takeover_step(self):
        """Its turn, about every ten minutes while `takeover` is on (machine/routines/finding_steps.py): the next times to sort, once a week when
        the first ones are done, in a thread of its own. True when it began."""
        thread, now = getattr(self, '_takeover_thread', None), timeutil.clock()
        self.takeover_look_after(now)
        self.takeover_skills()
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
        """Once a day, in plain code: work taken over that isn't used pauses and asks, and work that ended may be offered again (takeover_follow.py)."""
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

    def takeover_skills(self):
        """The skills of work that was taken over, as that work is now (takeover_offer.skills). One the owner changed is theirs and stays; one they deleted isn't made again."""
        with self.store.connect() as db:
            want, made = takeover_offer.skills(db)
        for kind in {*want, *made}:
            new, (skill, at) = want.get(kind), made.get(kind) or ('', '')
            if new and new['version'] == at:
                continue
            try:
                if new:
                    skill = self.skills.learn(new['name'], new['description'], new['body'], replaces=skill or None, task=new['task'], evidence=json.dumps(new['events'])) or skill
                elif skill:
                    self.skills.forget_learned(skill)
            except OwnerError as error:  # no room or no valid text: not every ten minutes again
                LOG.info('takeover skill error=%s', type(error).__name__)
            with self.store.connect() as db:
                db.execute('BEGIN IMMEDIATE')
                findings.set_state(db, 'takeover', 'skill:' + kind, f"{skill or '-'} {new['version']}" if new else None)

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
        """Whether to look for a kind to offer: once an hour, while there is room for an offer and this week's tests aren't used up."""
        at = findings.state(db, 'takeover', 'offer')
        return (not at or (now - dt.datetime.fromisoformat(at)).total_seconds() > OFFER_EVERY) and findings.room(db, 'takeover', now.isoformat()) > 0 and takeover_offer.may_test(db, now)

    def takeover_next(self):
        """Tests the work that comes back most, and offers it when the test went well. Its to-do's id, or None."""
        now = timeutil.clock()
        with self.store.connect() as db:
            db.execute('BEGIN IMMEDIATE')
            findings.set_state(db, 'takeover', 'offer', now.isoformat())
        kind = steps_apart.finder(self.store, 'takeover', 'next', now.isoformat())
        if not kind:
            return None
        with self.store.connect() as db:
            fixed = bool(takeover_fix.offered(db, kind['id']))
            kept = json.loads(kind['procedure'] or 'null') or {}
            good, fix = takeover_offer.holds(db, kind['id'], kept.get('test')), None if fixed else kept.get('fix')
            if not good:
                db.execute('BEGIN IMMEDIATE')
                takeover_offer.tested(db, now)
        if not good:
            made = self.takeover_test(kind)
            good = bool(made and (made.get('result') or {}).get('good'))
            fix = None if fixed else (made or {}).get('fix')
        return self.takeover_offer(kind, fix) if good or fix else None

    def takeover_offer(self, kind, fix=None):
        """The to-do for a kind that passed its test, or for the one thing that ends it, through the one way in there is (findings.add, the gate,
        findings.show)."""
        with self.store.connect() as db:
            db.execute('BEGIN IMMEDIATE')
            row = db.execute('SELECT procedure,state FROM work_kinds WHERE id=?', (kind['id'],)).fetchone()
            if not row or not row['procedure'] or row['state'] == takeover_offer.OFFERED:
                return None
            kept, key, stamp = json.loads(row['procedure']), (takeover_fix.TODO_KEY if fix else takeover_offer.TODO_KEY) + kind['id'], timeutil.stamp()
            account = db.execute('SELECT account_id FROM events WHERE id=?', (kind['events'][0],)).fetchone()['account_id']
            machine_cards.machine_signal(db, account, takeover_fix.SIGNAL if fix else takeover_follow.SIGNAL, key, stamp, '', '', {})
            signal = db.execute('SELECT id FROM events WHERE account_id=? AND source_id=?', (account, key)).fetchone()[0]
            words = takeover_fix.words(kind, fix) if fix else takeover_offer.words(kind, kept, takeover_offer.board(db, kind['id']))
            found = findings.add(db, 'takeover', 'fix' if fix else kept['how'], kind['area'], {**words, 'kind': kind['id'], 'test': (fix or kept)['test'], 'signal': signal},
                                 kind['events'], 3, True, matter=kind['id'] + (':fix' if fix else ''))
        if not found or not finding_gate.passes(self, found)['ok']:
            return None
        todo = findings.show(self, found, key)
        if todo:
            with self.store.connect() as db:
                db.execute('BEGIN IMMEDIATE')
                if not fix:  # what ends it is an ordinary to-do: Do it prepares the change
                    machine_cards.make_own(db, todo)
                takeover.put(db, kind['id'], state=takeover_offer.FIX if fix else takeover_offer.OFFERED, finding=found)
        return todo

    def takeover_answer(self, name, args, owner_dashboard=False):
        """What the owner does on its to-do, on the dashboard only: Review examples, a change in their own words (the same examples are made again), and the yes."""
        if not owner_dashboard:
            raise OwnerError('Only the owner answers this, on the dashboard')
        todo = str(args.get('id') or '')
        with self.store.connect() as db:
            kind = takeover_offer._kind(db, takeover_offer.of_todo(db, todo))
            if not kind or not kind['kept']:
                raise OwnerError(i18n.t('The messages this came from were deleted.'))
            if name == 'takeover_examples':
                return {'examples': takeover_offer.examples(db, kind['id'], self.takeover_own(), self.routines_owner_ids())}
        if name == 'takeover_change':
            return self.takeover_change(kind, todo, args.get('text'))
        with self.routines_lock(), self.store.connect() as db:
            db.execute('BEGIN IMMEDIATE')
            kind = takeover_offer._kind(db, kind['id'])
            if kind['state'] not in (takeover_offer.OFFERED, takeover_offer.ON) or not kind['kept'] or takeover_offer.trying(kind['kept']).get('trying'):
                raise OwnerError(i18n.t('This changed meanwhile. Look at it again.'))
            if args.get('version') != takeover_offer.version(kind['kept']):
                raise OwnerError(i18n.t('This changed meanwhile. Look at it again.'))
            made = takeover_offer.start(db, kind, kind['kept'], todo, self.config.get('accounts') or [], self.routines_now(), self.routines_stamp())
        self.store.decide(todo, 'complete', '', f"takeover-{kind['id']}-{kind['kept']['test']}", 'dashboard')
        return made

    def takeover_own(self):
        return sorted({str(a['email']).lower() for a in self.config.get('accounts') or [] if a.get('email')})

    def takeover_change(self, kind, todo, text):
        text = ' '.join(str(text or '').split())
        if not 3 <= len(text) <= takeover_offer.ASKED_MAX:
            raise OwnerError(i18n.t('Say in a sentence or two what I should do differently.'))
        with self.store.connect() as db:
            db.execute('BEGIN IMMEDIATE')
            kind = takeover_offer._kind(db, kind['id'])
            if kind['state'] != takeover_offer.OFFERED or takeover_offer.trying(kind['kept']).get('trying'):
                raise OwnerError(i18n.t('This changed meanwhile. Look at it again.'))
            takeover_offer.keep(db, kind['id'], {**kind['kept'], 'trying': {'text': text, 'at': timeutil.stamp()}})
        threading.Thread(target=self.takeover_change_run, args=(kind, todo, text), name='takeover-change', daemon=True).start()
        return {'trying': text}

    def takeover_change_run(self, kind, todo, text):
        """The same examples made again with what the owner asked, and the to-do's words after it. What came out is said as it is; they decide."""
        kept, made = kind['kept'], None
        asked = ' '.join(x for x in (kept.get('asked'), text) if x)[-takeover_offer.ASKED_MAX * 2:]
        try:
            made = self.takeover_test(kind, asked, kept['learned'])
        except Exception as error:  # noqa: BLE001 - the to-do says that it didn't work
            LOG.warning('takeover change error=%s', type(error).__name__)
        with self.store.connect() as db:
            db.execute('BEGIN IMMEDIATE')
            now = takeover_offer._kind(db, kind['id'])
            if not now or not now['kept']:
                return
            if not (made and 'result' in made):
                takeover_offer.keep(db, kind['id'], {**kept, 'trying': {'text': text, 'at': timeutil.stamp(), 'failed': True}})
                return
            takeover_offer.reword(db, kind, todo, now['kept'])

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

    def takeover_try(self, name, args, owner_dashboard=False):
        """`assistant drains try <kind>`: one kind learned and tested on what happened before, in a thread of its own: {'looking'} while it runs,
        then {'lines'}, once. It makes no to-do and sends nothing."""
        if not feature_flags.on(self.config, takeover.FLAG):
            raise OwnerError('takeover is off on this Machine.')
        with self.store.connect() as db:
            kind = takeover.named(db, str(args.get('kind') or ''))
        if not kind:
            raise OwnerError('No such kind of work. assistant drains lists them, each with its code.')
        tries = self.__dict__.setdefault('takeover_tries', {})
        if kind['id'] not in tries:
            if None in tries.values():
                raise OwnerError('Another kind is being tested. Try again in a few minutes.')
            tries[kind['id']] = None
            threading.Thread(target=self.takeover_try_run, args=(kind,), name='takeover-try', daemon=True).start()
        return {'looking': True} if tries[kind['id']] is None else {'lines': tries.pop(kind['id'])}

    def takeover_try_run(self, kind):
        said = ['It could not be tested now. Try again later.']
        try:
            made = self.takeover_test(kind)
            said = takeover_replay.lines(kind['label'], made) if made else said
        except Exception as error:  # noqa: BLE001 - whoever waits gets an answer
            LOG.warning('takeover try error=%s', type(error).__name__)
        finally:
            self.takeover_tries[kind['id']] = said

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
