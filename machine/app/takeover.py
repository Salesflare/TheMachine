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
import models
import timeutil
from machine import feature_flags, hosted_load, locale_prefs, steps_apart, todo_states
from machine.app.small_ask import ask
from machine.config import LOG
from machine.owner_error import OwnerError
from machine.routines import finding_run, takeover, takeover_follow, takeover_offer, takeover_to, work_only
from machine.runs import preparation_state
from machine.store import cards, findings

OFFER_EVERY = 1200  # seconds between two looks for one that is due
CALLS = 10          # questions in one turn, one after the other
PAID = 'run:'       # in finding_state, + a run made before a yes: what is held for it in the purse


class TakeoverApp:
    ACTIONS = {'takeover_answer': 'takeover_answer', 'takeover_follow': 'takeover_go_on'}

    def takeover_on(self):
        """Whether it is on now: looked at again after each answer of a model, and before anything is written or offered."""
        return feature_flags.on(self.config, 'takeover')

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
        self.takeover_paid()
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
            takeover_offer.forget_runs(db)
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
            if not self.takeover_on():
                return None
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
            row = db.execute('SELECT r.suggestion_id,p.decision_id FROM preparation_runs r LEFT JOIN preparations p ON p.job_id=r.job_id WHERE r.job_id=?', (str(args['_prep_run']),)).fetchone()
            return takeover_offer.piece_scope(db, *row) if row else None

    def takeover_closed(self, name, args):
        """ValueError when the Do it of a piece asks for what is not of Work connections only."""
        if name not in ('graph', 'status', 'slack_read', 'mail_attachment'):
            return
        run = args.get('_prep_run') or args.get('job_id')
        scope = self.takeover_scope({'_prep_run': run})
        if scope is None:
            return
        with self.store.connect() as db:
            own = db.execute('SELECT suggestion_id FROM preparation_runs WHERE job_id=?', (str(run),)).fetchone()[0]
            event = db.execute('SELECT account_id FROM events WHERE id=?', (args['event_id'],)).fetchone() if name == 'mail_attachment' and args.get('event_id') is not None else None
        if name == 'status' and scope and args.get('suggestion_id') == own:
            return
        if name in ('slack_read', 'mail_attachment') and scope:
            slack = {a['id'] for a in self.config.get('accounts') or [] if a.get('service') == 'slack'}
            if (event[0] in scope if event else args['account_id'] in scope if args.get('account_id') else name == 'slack_read' and slack <= scope or args.get('open')):
                return
        raise ValueError('This to-do is prepared from Work only: use events and related with its accounts')

    def takeover_saves(self, args):
        """ValueError when a run that began as a piece saves on a to-do that is no longer only Work."""
        if args.get('job_id') and self.takeover_scope({'_prep_run': args['job_id']}) == set():
            raise ValueError('This to-do is no longer only Work, so nothing is saved. End your turn.')

    def takeover_left(self, job):
        """Stops the run of a piece whose to-do is no longer only Work: True when it did. The to-do waits for the owner as before. An approved last step goes on."""
        if job.get('action_id'):
            return False
        with self.store.connect() as db:
            if takeover_offer.piece_scope(db, job['suggestion_id'], job.get('decision_id') or '') != set():
                return False
            db.execute('BEGIN IMMEDIATE')
            row = db.execute('SELECT p.status,s.status AS todo FROM preparations p JOIN suggestions s ON s.id=p.suggestion_id WHERE p.job_id=?', (job['job_id'],)).fetchone()
            if not row:
                return True
            stamp = timeutil.stamp()
            if row['status'] == 'running':  # the worker stops it in its session (ActionRunsApp.stop_stale_runs)
                db.execute("UPDATE preparations SET status='cancelled',updated_at=? WHERE job_id=?", (stamp, job['job_id']))
            else:
                preparation_state.forget(db, job['job_id'], stamp)
            if row['todo'] == todo_states.ACCEPTED:
                cards.ahead_dropped(db, job['suggestion_id'], stamp)
        LOG.info('takeover stopped a run: its to-do is no longer only Work')
        return True

    def takeover_stays(self, run):
        """Why a run for work that comes back makes nothing: 'off' (one they said no yes to yet) or 'answered' (the owner is done with its message). None for any other."""
        with self.store.connect() as db:
            row = db.execute('SELECT t.why,t.state,r.events FROM routine_runs r JOIN routines t ON t.id=r.routine_id WHERE r.id=?', (run,)).fetchone()
            if not row or not takeover_offer.of_routine(row['why']):
                return None
            if row['state'] == takeover_offer.FIRST and not self.takeover_on():
                return 'off'
            return 'answered' if takeover_offer.answered(db, json.loads(row['events'] or '[]')) else None

    def takeover_given(self, routine, given):
        """What a run for work that comes back drafted, with who it goes to only when that is somebody known (takeover_to.py)."""
        kind = routine and takeover_offer.of_routine(routine['why'])
        if not kind:
            return given
        with self.store.connect() as db:
            people = takeover_to.known(db, json.loads(routine['events'] or '[]'), kind)
        return [{**d, 'to': takeover_to.of_draft(d['to'], people) or i18n.t('you say who')} if isinstance(d, dict) and d.get('to') else d for d in given]

    def takeover_draft(self, kind, run_id, draft, events, company):
        """The to-do of what a run for work that comes back drafted, and its link to that work, in one transaction: nothing starts on it before it is known as a piece.
        None when it would not be only Work."""
        try:
            with self.store.connect() as db:
                db.execute('BEGIN IMMEDIATE')
                todo = self.store.suggest(f'routine-draft:{run_id}', draft['title'], draft['text'], events, when='now', company=company, ahead=bool(draft.get('ahead')), work=True, _db=db)['id']
                takeover.did(db, kind, todo)
                if takeover.of_todo(db, todo) != kind or not work_only.todo(db, todo):
                    raise ValueError('not only Work')
                takeover_offer.starts(db, todo)
                return todo
        except ValueError as error:
            LOG.info('takeover draft not saved error=%s', type(error).__name__)
            return None

    def takeover_to(self, args, options):
        """The same for the steps the Do it of a piece saves: (args, the addresses the owner picks from when nobody is left on an email)."""
        todo = args.get('suggestion_id')
        with self.store.connect() as db:
            kind = takeover.of_todo(db, todo) if todo else None
            if not kind or not work_only.todo(db, todo):
                return args, options
            people, said = takeover_to.known(db, takeover_to.messages(db, todo), kind), takeover_to.typed(db, todo)
        own = {str(a['email']).casefold() for a in self.config.get('accounts') or [] if a.get('email')}
        args = {**args, **{k: takeover_to.of_steps(args[k], people, own, said) for k in ('next_actions', 'next_action') if args.get(k)}}
        return args, list(dict.fromkeys([*options, *(a for a in people.addresses if a not in own)]))

    def takeover_begin(self, kind, when='', event=None):
        model = '/'.join(self.background_override('routine') or ()) or models.openclaw_model(self.config) or ''
        with self.routines_lock(), self.store.connect() as db:
            db.execute('BEGIN IMMEDIATE')
            held = findings.reserve(db, self.config, *finding_run.ROOM, model) if self.takeover_on() else None
            if held is None:  # off meanwhile, or the month's purse has no room for it
                return None
            made = takeover_offer.begin(db, kind, kind['way'], self.config.get('accounts') or [], self.routines_now(), self.routines_stamp(), when, event)
            if made and made.get('run'):
                findings.set_state(db, 'takeover', PAID + made['run'], json.dumps({'held': held, 'model': model}))
            else:  # no run of its own: nothing to pay
                findings.spend(db, self.config, 0, 0, model, held=held)
        if made and made.get('todo'):
            self.takeover_ahead(made['todo'])
        elif made:
            self.routines_wake().set()
        LOG.info('takeover begun=%s', next(iter(made)) if made else None)
        return made

    def takeover_paid(self):
        """What the runs cost that were made before a yes, out of the purse all findings share, once they are over. Where one doesn't say, what was held stays counted."""
        with self.store.connect() as db:
            over = [r for r in db.execute("SELECT name,value FROM finding_state WHERE maker='takeover' AND name>='run:' AND name<'run;'").fetchall()
                    if not db.execute("SELECT 1 FROM routine_runs WHERE id=? AND state='running'", (r['name'][len(PAID):],)).fetchone()]
            if not over:
                return
            db.execute('BEGIN IMMEDIATE')
            for name, kept in over:
                run, kept = name[len(PAID):], json.loads(kept)
                try:
                    if db.execute('SELECT 1 FROM runs WHERE id=? AND finished_at IS NULL AND started_at>?', (run, (timeutil.clock() - dt.timedelta(days=1)).isoformat())).fetchone():
                        continue  # its turn still ends: it says then what it used
                    tries = db.execute('SELECT provider,model,tokens_in,tokens_out FROM run_attempts WHERE run_id=?', (run,)).fetchall()
                except sqlite3.OperationalError:  # no record of runs yet
                    tries = []
                said = [t for t in tries if t['tokens_in'] or t['tokens_out']]
                held = kept['held'] if said and len(said) == len(tries) else 0.0
                for t in said:
                    model = kept['model'] if 'unknown' in (t['provider'], t['model']) else f"{t['provider']}/{t['model']}"
                    findings.spend(db, self.config, t['tokens_in'] or 0, t['tokens_out'] or 0, model, held=held)
                    held = 0.0
                db.execute("DELETE FROM finding_state WHERE maker='takeover' AND name=?", (name,))

    def takeover_ahead(self, todo):
        """A to-do there was already gets its piece ready too, when nobody worked on it yet."""
        if self.config.get('prepare_ahead', True) is False:
            return
        with self.store.connect() as db:
            db.execute('BEGIN IMMEDIATE')
            if db.execute("SELECT 1 FROM suggestions s WHERE id=? AND status='pending' AND NOT EXISTS(SELECT 1 FROM decisions d WHERE d.suggestion_id=s.id)", (todo,)).fetchone():
                self.store.start_ahead(db, todo, 'ahead:' + uuid.uuid4().hex)
                takeover_offer.starts(db, todo)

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
                    if not self.takeover_on():
                        return sorted_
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
                if not self.takeover_on():
                    return sorted_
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
        """Whether the next question may go: still on, money left, and nothing that goes first."""
        if not self.takeover_on():
            return False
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
        """The answer, or None: also when it was switched off while the model thought."""
        found = ask(self, text, parse, 'takeover', getattr(self, 'takeover_model', None))
        return found if self.takeover_on() else None
