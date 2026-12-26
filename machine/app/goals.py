"""The owner's goals, the App's part: a domain mixin of App (only assistant.py composes it; docs/code-map.md).

On by default (config `goals`, machine/routines/goals.py). Once a week from the service's ten-minute step, after the first
look and within the usage budget like every background turn (background_pause, background_spaced), a run reads the
owner's own messages and finds at most one goal per area to ask about (goals.find). Each proposal gets one quiet
to-do in its area (goals_todos), where the owner answers it inline; they can also answer on What I've learned, and
add, edit, complete or remove goals there (the dashboard only). Once a goal's questions are over, its to-do closes by
itself, whichever place they answered in."""
import logging
import sqlite3
import threading

from machine.routines import goals
from machine import locale_prefs
from machine.people import person_summary
from machine.todos import priority
from machine.people import responsibilities
from machine import timeutil
from machine.experiments import ledger
from machine.owner_error import OwnerError
from machine.store.machine_cards import close_by_itself
from models import background_model, has_model

LOG = logging.getLogger('personal-assistant')


class GoalsApp:
    # action name -> the method that handles it, called as method(name, args, owner_dashboard) (App.action). The owner's
    # own answers and changes, from the dashboard only.
    ACTIONS = {'goal_answer': 'goal_action', 'goal_change': 'goal_action'}

    def goal_action(self, name, args, owner_dashboard):
        if not owner_dashboard:
            raise OwnerError('Only the owner changes goals, on the dashboard')
        if not goals.on(self.config):
            raise OwnerError('Goals are off on this Machine')
        if args.get('experiments') and args.get('repo') and ledger.on(self.config):
            self.experiment_repo(args['repo'])  # asks GitHub: before the write lock
        with self.store.connect() as db:
            db.execute('BEGIN IMMEDIATE')
            going = ledger.going_live(db, 'goal_id', args.get('id'))
            if name == 'goal_answer':
                goal_id = goals.answer(db, args.get('id'), args.get('step'), args.get('value'), text=args.get('text'))['id']
            elif args.get('op') in ('delegate', 'pause', 'resume', 'stop'):
                goal_id = responsibilities.change(db, args, self.config)
            else:
                goal_id = goals.change(db, args.get('op'), args)
                ledger.follow(db, goal_id)  # done or removed: its experiments end
            todo = goals.todo_settled(db, goal_id)
            if todo:  # its questions are over: its to-do closes, wherever they were answered
                close_by_itself(db, todo, 'The goal was answered.', timeutil.stamp())
            if 'experiments' in args and ledger.on(self.config) and args.get('op') in ('add', 'edit', 'delegate'):
                # the form's Run experiments: on, or off again
                was = ledger.option(goals._row(db, goal_id))
                if args['experiments']:
                    ledger.change(db, goal_id, 'on', args['experiments'])
                    if 'repo' in args:
                        ledger.change(db, goal_id, 'repo', repo=args['repo'])
                elif was:
                    ledger.change(db, goal_id, 'stop')
            if going and (ledger.option(goals._row(db, goal_id)) or {}).get('state') == 'on':
                going = None  # nothing was stopped
            return {'goals': {**self.experiment_goals(db, responsibilities.view(db, self.config)), **({'going': going} if going else {})}}

    def goals_todos(self):
        """One quiet to-do per proposal without one (goals.make_todos); how many were made."""
        return goals.make_todos(self.store)

    def goals_view(self):
        """state.goals: None with goals off, so the dashboard shows nothing of them."""
        if not goals.on(self.config):
            return None
        with self.store.connect() as db:
            return self.experiment_goals(db, responsibilities.view(db, self.config))

    def goals_helps(self, cards):
        """Mark the open to-dos that help a confirmed goal of their own area (goals.helps); nothing with goals off. Only
        the owner's dashboard answer calls it, on its own copies (machine/web/handler.py get_api_status): the status the
        CLI and agents read never has it."""
        if not goals.on(self.config) or not cards:
            return
        try:
            with self.store.connect() as db:
                goals.helps(db, cards)
                responsibilities.mark(db, cards)
        except (sqlite3.Error, ValueError, TypeError) as error:
            LOG.warning('goals helps error=%s', type(error).__name__)

    def goals_lift(self, db, cards):
        """The points a confirmed goal adds to open to-dos (priority.lift), for ranking drafts ahead: the goal's text
        never stays on the cards (goals.helps)."""
        if not goals.on(self.config) or not cards:
            return
        try:
            goals.helps(db, cards)
        except (sqlite3.Error, ValueError, TypeError) as error:
            LOG.warning('goals lift error=%s', type(error).__name__)
        priority.lift(cards)
        for card in cards:
            card.pop('helps', None)

    def goals_step(self):
        """Start the week's run when it is due; it runs in its own thread. None when not started."""
        if not goals.on(self.config):
            return None
        self.goals_todos()
        if not (self.config.get('review_worker') or {}).get('enabled'):
            return None
        running = getattr(self, '_goals_thread', None)
        if running and running.is_alive():
            return None
        local = timeutil.clock().astimezone(timeutil.local_tz())
        if not (timeutil.is_work_day(local) and timeutil.in_hours(local)):
            return None
        with self.store.connect() as db:
            care = responsibilities.pending(db, self.config)
            if not ((care or goals.due(db)) and self.store.first_magic_done(db)):
                return None
        if not getattr(self, 'goals_model', None) and not has_model(self.config, wait=False):
            return None
        if self.background_pause(job='goals') or not self.background_spaced():
            return None
        with self.store.connect() as db:
            db.execute('BEGIN IMMEDIATE')
            if care:
                care = responsibilities.pending(db, self.config)
                if not care:
                    return None
                responsibilities.claim(db, care)
                run_id = 'care'
            else:
                if not goals.due(db):
                    return None
                run_id = goals.begin(db)
        self.background_started()
        self._goals_thread = threading.Thread(target=self.goals_run, args=(run_id,), kwargs={'care': care} if care else {}, name='goals', daemon=True)
        self._goals_thread.start()
        return run_id

    def goals_run(self, run_id, current=None, care=None):
        """One run: the owner's own messages per area, the labeling and checking turns, then the proposals kept.
        Returns how many were proposed."""
        from machine.help import chat as help_chat
        import model_service
        stand_in = getattr(self, 'goals_model', None)  # a stand-in in the sandbox, tests and evals: (config, prompt)
        dropped = getattr(self, 'goals_dropped', None)  # evals keep the reasons over a whole run
        dropped = {} if dropped is None else dropped
        made, read, error, status, hashed = 0, 0, None, None, None

        def ask(text):
            if stand_in:
                return stand_in(self.config, text)
            swap = background_model(self.config)
            return model_service.run(self.config, text, '/'.join(swap) if swap else None, timeout=goals.TIMEOUT, purpose='goals')
        if care:
            try:
                answer = goals.answers(ask(responsibilities.prompt(care)))
                if answer:
                    responsibilities.apply(self, care, answer)
            except (help_chat.Unavailable, sqlite3.Error, ValueError, KeyError, TypeError, OSError, AttributeError) as failure:
                LOG.warning('responsibility check error=%s', type(failure).__name__)
            return
        try:
            messages = self.store.own_messages(goals.MESSAGES)
            with self.store.connect() as db:
                found = goals.inputs(db, messages)
                hashed, kept, hidden, before = goals.fingerprint(found), goals.known(db), goals.suppressed(db), goals.last_inputs(db)
            read = sum(len(x['messages']) for x in found.values())
            if hashed == before:
                status = 'same'  # nothing new to read: no model
            else:
                language = person_summary._language(locale_prefs.language_of(self.config))
                proposals = goals.find(found, kept, ask, language, dropped, hidden)
                with self.store.connect() as db:
                    db.execute('BEGIN IMMEDIATE')
                    made = goals.propose(db, proposals, current)
        except help_chat.Unavailable:
            error = 'model'
        except (sqlite3.Error, ValueError, KeyError, TypeError, OSError) as failure:
            error = type(failure).__name__
        with self.store.connect() as db:
            goals.finish(db, run_id, read, made, hashed, error, status)
        LOG.info('goals read=%s proposed=%s dropped=%s status=%s', read, made,
                 ','.join(f'{k}:{v}' for k, v in sorted(dropped.items())) or '-', error or status or 'ok')
        return made
