"""Learning from more of the owner's own older messages, the App's part (machine/learning/learn_older.py): a domain mixin of
App. Only `assistant learn older` starts it. From the service's ten-minute step, after the ordinary learning passes, one
pass at a time in the thread they use, never while a review, a preparation or a Do it runs, and within the usage budget."""
import hashlib
import json
import logging
import threading

from machine import model_reply
from machine.app.action_runs import active_work
from machine.learning import history_notes, learn_older
from models import openclaw_model
import timeutil
from timeutil import clock, local_tz

LOG = logging.getLogger('personal-assistant')
REFUSED = ('plan_limit', 'signed_out', 'refused')  # help_chat.Unavailable's reasons that end it: asking again changes nothing


class Held(Exception):
    """Stopped, or something that goes first began, mid-pass: never counted as a failure."""


class LearnOlderApp:
    ACTIONS = {'learn_older': 'learn_older_action'}

    def learn_older_action(self, name, args, owner_dashboard=False):
        todo = args.get('do') or 'status'
        if todo == 'start':
            learn_older.start(self.store, args.get('messages'))
        elif todo == 'stop':
            learn_older.end(self.store, 'you')
        elif todo == 'undo':
            return {'undone': learn_older.undo(self.store), 'older': learn_older.report(self.store)}
        elif todo != 'status':
            raise ValueError('Unknown step')
        return {'older': learn_older.report(self.store)}

    def learn_older_step(self, helpers=None):
        """Start the next pass when one was asked for and may go now. True when started."""
        running = getattr(self, 'history_notes_thread', None)
        if running and running.is_alive():
            return False
        with self.store.connect() as db:
            if not learn_older.due(learn_older.state(db)) or self.learn_older_waits(db):
                return False
        if self.limit_fallback() or self.background_pause(job='learn-older') or not self.background_spaced():
            return False
        self.background_started()
        self.history_notes_thread = threading.Thread(target=self.learn_older_run, args=(helpers,), daemon=True, name='learn-older')
        self.history_notes_thread.start()
        return True

    def learn_older_run(self, helpers=None):
        """One pass over the next chosen messages. Its notes and what was read are saved together, so a pass cut short reads
        the same messages again, and an answered turn is asked once."""
        usage, answered, accounts = [], [], self.config.get('accounts') or []
        given = self.history_notes_turns(helpers, usage)
        said = self.__dict__.setdefault('learn_older_said', {})  # as history_notes_said: a pass that stepped aside pays only for the rest

        def ask(prompt, thinking=None):
            with self.store.connect() as db:
                held = learn_older.state(db).get('state') != 'running' or self.learn_older_waits(db)
            if held or self.background_pause(job='learn-older'):
                raise Held()
            key = hashlib.sha256(f'{thinking}\n{prompt}'.encode()).hexdigest()
            if key not in said:
                before = len(usage)
                said[key] = given(prompt, thinking=thinking) if thinking else given(prompt)
                used = usage[before:]
                counted = [u for u in used if 'input' in u and 'output' in u]
                learn_older.spent(self.store, [sum(u['input'] + u.get('cached', 0) for u in counted), sum(u['output'] for u in counted)] if counted
                                  else [len(str(prompt)) // 4, len(str(said[key])) // 4], bool(counted))
            answered.append(True)
            return said[key]

        def done(db, found):
            if learn_older.state(db).get('state') != 'running':
                raise Held()  # stopped meanwhile: nothing of this pass is saved
            learn_older.passed(db, found)
        try:
            rows = self.learn_older_rows(accounts, (helpers or {}).get('model'))
            if not rows:
                return None
            found = history_notes.run(self.store, accounts, sorted({r['account_id'] for r in rows}), self.owner_emails(), f'{clock(local_tz()):%B %d, %Y}', ask,
                                      done=done, older=rows)
        except Held:
            LOG.info('learn older: held mid-pass, goes on at a later step')
            return None
        except Exception as error:  # noqa: BLE001 - a pass that fails is tried again later, a few times; nothing depends on it
            if getattr(error, 'reason', None) in REFUSED:
                learn_older.end(self.store, 'refused')
            elif model_reply.tried(error) or answered:
                said.clear()
                learn_older.failed(self.store, 'failed')
            LOG.info('learn older error=%s', type(error).__name__)
            return None
        said.clear()
        if not found['read']:  # answers that could not be read: nothing was saved
            learn_older.failed(self.store, 'failed')
        LOG.info('learn older read=%s turns=%s kept=%s dropped=%s', found['read'], found['turns'], len(found['items']), json.dumps(found['dropped'], sort_keys=True))
        return found

    def learn_older_rows(self, accounts, background_model=None):
        """The messages of this pass, chosen first when none were yet; None when it is over (all read, or its tokens used)."""
        with self.store.connect() as db:
            state = learn_older.state(db)
        if state.get('plan') is None:
            plan, order = learn_older.choose(self.store, accounts, self.owner_emails(), state['asked'], state.get('read') or ())
            model = background_model and background_model(self.config)  # as history_notes_turns: none is the main one
            model = '/'.join(model) if model else str(openclaw_model(self.config) or '')
            state = learn_older._write(self.store, lambda s: s.update(plan=plan, order=order, planned_at=timeutil.now(), model=model))
        while state['plan']:
            room = (state['limit'] - sum(state.get('tokens') or (0, 0))) // learn_older.PASS_TOKENS
            ids = state['plan'][:learn_older.PASS]
            if room < min(len(ids), history_notes.BATCH_MESSAGES):
                learn_older.end(self.store, 'tokens')
                return None
            ids = ids[:room]
            with self.store.connect() as db:
                rows = [r for r in learn_older.rows_of(db, accounts, self.owner_emails(), ids) if r['ingested_at'] <= state['planned_at']]
            gone = set(ids) - {r['id'] for r in rows}
            if gone:
                state = learn_older.drop(self.store, gone)
            if rows:
                return rows
        learn_older.end(self.store, 'all_read')
        return None

    def learn_older_waits(self, db):
        """A review, a preparation or a Do it goes first."""
        working = active_work(db)
        return self.history_notes_busy(db) or bool(working['agent_jobs'] or working['action_jobs'])
