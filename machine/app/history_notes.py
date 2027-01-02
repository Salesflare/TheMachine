"""Notes from the owner's own messages, the App's part: a domain mixin of App (only machine/main.py composes it;
docs/code-map.md).

From the service's ten-minute step, after the first look, once a connection's history and its live sync are all in,
one bounded pass reads what the owner wrote on it (mail or chat) and keeps how they work as notes on Learning
(machine/learning/history_notes.py); later passes read what came in since, from where the last one got (its cursor). It waits for the
usage budget and the gap between background turns like every other (model_budget, background_pause), steps aside while
a review or a preparation runs (it never takes their turns), runs on the background model in its own thread, and never
makes a to-do, a promise or a reply."""
import datetime as dt
import hashlib
import logging
import threading
import time

import chat_model
from machine.todos import check_now
from machine import model_reply
import model_service
from machine.learning import history_notes, learning_budget
from machine.store import ahead_budget
from models import INCLUDED, openclaw_model
import timeutil
from timeutil import clock, local_tz

LOG = logging.getLogger('personal-assistant')
class Held(Exception):
    """A gate the step checks (a review, a preparation, the budget) closed mid-pass: never counted as a failure."""


TRIES = 3  # passes that failed on the same connections before they are left alone (a later pass: until the next day)
PREPARATION_HOURS = 2  # a preparation started longer ago than this no longer holds the notes back


class HistoryNotesApp:
    ACTIONS = {}

    def history_notes_step(self, helpers):
        """Start a pass when one is due and the budget allows; it runs in its own thread. True when started.
        helpers: {'model'}: assistant.py's background_model (a mixin never loads assistant.py)."""
        running = getattr(self, 'history_notes_thread', None)
        if running and running.is_alive():
            return False
        accounts = self.config.get('accounts') or []
        # At the main model's limit they wait for it: what stands in carries what can't wait (limit_fallback), not old messages
        with self.store.connect() as db:
            due = history_notes.due(db, accounts, self.config) if self.store.first_magic_done(db) else []
            busy = bool(due) and history_notes_busy(db)
            # one connection a pass, with the whole budget of messages and turns, or first passes of small ones together
            # (first_together); only what was read is marked, the next one waits for a later step
            group = history_notes.first_together(db, due, self.owner_emails(), accounts) if due and not busy else []
        if not due or busy or self.learning_waits(helpers) or self.limit_fallback() or self.background_pause(job='history-notes') or not self.background_spaced():
            return False
        self.background_started()
        self.history_notes_thread = threading.Thread(target=self.history_notes_run, args=(group, helpers), daemon=True, name='history-notes')
        self.history_notes_thread.start()
        return True

    def history_notes_busy(self, db):
        return history_notes_busy(db)

    def learning_model(self, helpers=None):
        """The model these turns run on: background work's own, else the main one."""
        model = helpers['model'](self.config) if (helpers or {}).get('model') else None
        return '/'.join(model) if model else str(openclaw_model(self.config) or '')

    def learning_waits(self, helpers=None):
        """On Included AI: today's or this month's part for learning is used (learning_budget), or so much of the whole month is that
        the rest is kept for what the owner asks for. It goes on by itself later; an AI of their own is never held here."""
        if self.learning_model(helpers).partition('/')[0] != INCLUDED:
            return False
        with self.store.connect() as db:
            return not learning_budget.room(db) or not ahead_budget.better_room((getattr(self, 'included_budget_seen', None) or (None, None))[1], time.time())

    def history_notes_turns(self, helpers=None, usage=None):
        """(prompt, thinking=None) -> the reply of one turn of a pass, on the background model. usage: a list that gets what
        each turn used, when its way says it (model_service.counted)."""
        included = self.learning_model(helpers)
        included = included if included.partition('/')[0] == INCLUDED else None
        usage = [] if included and usage is None else usage
        given = getattr(self, 'history_notes_model', None)  # tests and the sandbox: (prompt) -> reply
        if given is not None:
            return learning_budget.counted(self.store, included, given, usage) if included else given
        model = (helpers or {})['model'](self.config)
        ref = '/'.join(model) if model else None
        levels = self.turn_levels(ref or openclaw_model(self.config))  # the model the turn runs on

        def turn(prompt, thinking=None):  # thinking: the Gateway's level, Claude Code's effort on a Claude sign-in
            # the nearest level the model has, none while its levels are unknown: the Gateway refuses any other
            # (Included AI's models take only off), and without one the model's own default goes, as for extract turns
            work = 'learning_check' if thinking == history_notes.CHECK_THINKING else 'learning'  # Included AI's own count goes by it
            thinking = chat_model.nearest(thinking, levels) if thinking else None
            return model_service.run(self.config, prompt, ref, thinking=thinking, timeout=history_notes.TIMEOUT, purpose='history_notes', work=work,
                                     **({} if usage is None else {'usage': usage}))
        return learning_budget.counted(self.store, included, turn, usage) if included else turn

    def history_notes_run(self, account_ids, helpers=None, ask=None):
        """One pass over these connections: each model turn outside any connection, the notes saved together, and the
        connections marked read. A pass that fails is tried again on a later step."""
        given = ask or self.history_notes_turns(helpers)
        answered = []
        # what a pass that had to step aside was told already, in memory: the next try asks the same (the cursor stayed) and pays only for the rest
        said = self.__dict__.setdefault('history_notes_said', {}).setdefault(tuple(account_ids), {})

        def ask(prompt, thinking=None):
            # the gates the step checked hold before every turn too: a review, a preparation or a budget hold that
            # began mid-pass stops it, nothing saved and the cursor where it was, and it goes on at a later step
            with self.store.connect() as db:
                held = history_notes_busy(db)
            if held or self.background_pause(job='history-notes'):
                raise Held()
            key = hashlib.sha256(f'{thinking}\n{prompt}'.encode()).hexdigest()
            if key not in said:
                said[key] = given(prompt, thinking=thinking) if thinking else given(prompt)
            answered.append(True)
            return said[key]
        today = f'{clock(local_tz()):%B %d, %Y}'
        with self.store.connect() as db:
            cursor = history_notes.since(db, account_ids[0]) if len(account_ids) == 1 else None
        after = (cursor.get('at') or '', int(cursor.get('id') or 0)) if cursor else None
        try:
            # the cursor moves in the transaction that saves the notes: a pass cut short reads the same messages again
            found = history_notes.run(self.store, self.config.get('accounts') or [], account_ids, self.owner_emails(), today, ask,
                                      after=after, done=lambda db, found: history_notes.mark_read(db, account_ids, found), private=self.private_reader(today))
            if found.get('waiting') is not None:  # too few new messages yet: looked again in a day, the cursor stays
                with self.store.connect() as db:
                    db.execute('BEGIN IMMEDIATE')
                    history_notes.set_since(db, account_ids, after)
        except Held:
            LOG.info('history notes: held mid-pass, goes on at a later step')
            return {'error': Held.__name__}
        except Exception as error:  # noqa: BLE001 - a pass that fails is tried again later, TRIES times; nothing depends on it
            # The model isn't there now: a later step tries again. One that ran out of time counts. Once it answered in this pass, a turn it then refused
            # counts as a try like any failure, so a pass never spends its turns again every step
            if not model_reply.tried(error) and not answered:
                LOG.info('history notes: the model is not there, tried again later')
                return {'error': 'Unavailable'}
            said.clear()  # asked again from its start: an answer may be why it failed
            tries = self.__dict__.setdefault('history_notes_tries', {})
            key = tuple(account_ids)
            tries[key] = tries.get(key, 0) + 1
            LOG.info('history notes error=%s try=%s', type(error).__name__, tries[key])
            if tries[key] >= TRIES:
                tries.pop(key)
                with self.store.connect() as db:
                    db.execute('BEGIN IMMEDIATE')
                    if after is None:  # a first pass is never marked read when it failed: it runs again after RETRY_HOURS
                        history_notes.mark_read(db, account_ids, {'error': type(error).__name__})
                    else:
                        history_notes.set_since(db, account_ids, after)
            return {'error': type(error).__name__}
        said.clear()
        LOG.info('history notes later=%s read=%s turns=%s kept=%s waiting=%s dropped=%s', int(after is not None), found['read'], found['turns'],
                 len(found['items']), found.get('waiting', 0), ','.join(f'{k}:{v}' for k, v in sorted(found['dropped'].items())))
        return found


def history_notes_busy(db):
    """A review or a preparation runs: notes from the owner's messages wait (they never take those turns' place)."""
    if check_now.reviewing(db):
        return True
    since = (dt.datetime.fromisoformat(timeutil.now()) - dt.timedelta(hours=PREPARATION_HOURS)).isoformat()  # one that never finished (a crash) holds nothing for good
    return bool(db.execute("SELECT 1 FROM sqlite_master WHERE name='preparation_runs'").fetchone()
                and db.execute('SELECT 1 FROM preparation_runs WHERE finished_at IS NULL AND started_at>? LIMIT 1', (since,)).fetchone())
