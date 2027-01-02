"""Learning from more of the owner's own older messages, the App's part (machine/learning/learn_older.py): a domain mixin of
App. Only `assistant learn older` starts it. From the service's ten-minute step, after the ordinary learning passes, one
pass at a time in the thread they use, never while a review, a preparation or a Do it runs, and within the usage budget."""
import hashlib
import json
import logging
import threading
import time

from machine import model_reply
from machine.app.action_runs import active_work
from machine.learning import history_notes, learn_ai_chats, learn_older
from models import background_model, openclaw_model
import timeutil
from timeutil import clock, local_tz

KEYS = {'messages': learn_older.STATE, 'ai-chats': learn_ai_chats.KEY}  # `--source`
LOG = logging.getLogger('personal-assistant')
SPACED_WAIT_SECONDS = 1800  # after this long waiting for room between other background turns, it goes anyway (within the budget): by day a review starts every ten minutes
CHATS_WAIT_SECONDS = 300  # the owner asked for their AI chats and waits for what it finds
REFUSED = ('plan_limit', 'signed_out', 'refused')  # help_chat.Unavailable's reasons that end it: asking again changes nothing


class Held(Exception):
    """Stopped, or something that goes first began, mid-pass: never counted as a failure."""


class LearnOlderApp:
    ACTIONS = {'learn_older': 'learn_older_action'}

    def learn_older_action(self, name, args, owner_dashboard=False):
        todo, key = args.get('do') or 'status', KEYS.get(args.get('source') or 'messages')
        if not key:
            raise ValueError('Unknown source')
        chats = key == learn_ai_chats.KEY
        if chats and todo == 'estimate':
            return {'estimate': learn_ai_chats.estimate(self.store, self.learn_older_model(background_model), self.reads_private())}
        if todo == 'start' and chats:
            learn_ai_chats.start(self.store, args.get('most') or 1)
        elif todo == 'start':
            learn_older.start(self.store, args.get('messages'), self.reads_private())
        elif todo == 'stop':
            learn_older.end(self.store, 'you', key=key)
        elif todo == 'undo':
            return {'undone': learn_older.undo(self.store, key), 'older': self.learn_older_report(key)}
        elif todo != 'status':
            raise ValueError('Unknown step')
        return {'older': self.learn_older_report(key)}

    def learn_older_report(self, key):
        found = learn_older.report(self.store, key)
        found['waits'] = found['state'] == 'running' and self.learning_waits({'model': background_model})
        if key == learn_ai_chats.KEY:
            found['dollars'] = round(learn_ai_chats.price(found['model'], (found['tokens_in'], found['tokens_out'])), 3)
        return found

    def learn_older_model(self, choose=None):
        """The model a pass asks, as history_notes_turns has it: none of its own is the main one."""
        model = choose and choose(self.config)
        return '/'.join(model) if model else str(openclaw_model(self.config) or '')

    def learn_older_step(self, helpers=None):
        """Start the next pass when one was asked for and may go now. True when started."""
        running = getattr(self, 'history_notes_thread', None)
        if running and running.is_alive():
            return False
        with self.store.connect() as db:
            key = next((k for k in KEYS.values() if learn_older.due(learn_older.state(db, k))), None)
            if not key or self.learn_older_waits(db):
                return False
        if self.learning_waits(helpers) or self.limit_fallback() or self.background_pause(job='learn-older'):
            return False
        waiting = self.__dict__.setdefault('learn_older_waiting', time.monotonic())
        if not self.background_spaced() and time.monotonic() - waiting < (CHATS_WAIT_SECONDS if key == learn_ai_chats.KEY else SPACED_WAIT_SECONDS):
            return False
        self.__dict__.pop('learn_older_waiting', None)
        self.background_started()
        self.history_notes_thread = threading.Thread(target=self.learn_older_run, args=(helpers, key), daemon=True, name='learn-older')
        self.history_notes_thread.start()
        return True

    def learn_older_run(self, helpers=None, key=learn_older.STATE):
        """One pass over the next chosen messages. Its notes and what was read are saved together, so a pass cut short reads
        the same messages again, and an answered turn is asked once."""
        usage, answered, accounts = [], [], self.config.get('accounts') or []
        given = self.history_notes_turns(helpers, usage)
        said = self.__dict__.setdefault('learn_older_said', {})  # as history_notes_said: a pass that stepped aside pays only for the rest

        def ask(prompt, thinking=None):
            with self.store.connect() as db:
                held = learn_older.state(db, key).get('state') != 'running' or self.learn_older_waits(db)
            if held or self.background_pause(job='learn-older'):
                raise Held()
            asked = hashlib.sha256(f'{thinking}\n{prompt}'.encode()).hexdigest()
            if asked not in said:
                before = len(usage)
                said[asked] = given(prompt, thinking=thinking) if thinking else given(prompt)
                used = usage[before:]
                counted = [u for u in used if 'input' in u and 'output' in u]
                learn_older.spent(self.store, [sum(u['input'] + u.get('cached', 0) for u in counted), sum(u['output'] for u in counted)] if counted
                                  else [len(str(prompt)) // 4, len(str(said[asked])) // 4], bool(counted), key)
            answered.append(True)
            return said[asked]

        def done(db, found):
            if learn_older.state(db, key).get('state') != 'running':
                raise Held()  # stopped meanwhile: nothing of this pass is saved
            if chats:
                if not learn_ai_chats.there(db, rows):
                    raise Held()  # a chat was deleted meanwhile: the rest is read by the next pass
                learn_older.passed(db, found, key, lambda s, read: learn_ai_chats.move(s, walked, read), learn_ai_chats.SECONDS)
            else:
                learn_older.passed(db, found)
        chats, walked = key == learn_ai_chats.KEY, []
        try:
            rows = self.learn_ai_chat_rows(walked, (helpers or {}).get('model')) if chats else self.learn_older_rows(accounts, (helpers or {}).get('model'))
            if not rows:
                return None
            found = history_notes.run(self.store, accounts, sorted({r['account_id'] for r in rows}), self.owner_emails(), today := f'{clock(local_tz()):%B %d, %Y}', ask,
                                      done=done, older=rows, private=self.private_reader(today, chats, older=True))
        except Held:
            LOG.info('learn older: held mid-pass, goes on at a later step')
            return None
        except Exception as error:  # noqa: BLE001 - a pass that fails is tried again later, a few times; nothing depends on it
            if getattr(error, 'reason', None) in REFUSED:
                learn_older.end(self.store, 'refused', key=key)
            elif model_reply.tried(error) or answered:
                said.clear()
                learn_older.failed(self.store, 'failed', key)
            LOG.info('learn older error=%s', type(error).__name__)
            return None
        said.clear()
        if not found['read']:  # answers that could not be read: nothing was saved
            learn_older.failed(self.store, 'failed', key)
        LOG.info('learn older read=%s turns=%s kept=%s dropped=%s', found['read'], found['turns'], len(found['items']), json.dumps(found['dropped'], sort_keys=True))
        return found

    def learn_older_rows(self, accounts, choose=None):
        """The messages of this pass, chosen first when none were yet; None when it is over (all read, or its tokens used)."""
        with self.store.connect() as db:
            state = learn_older.state(db)
        if state.get('plan') is None:
            plan, spread = learn_older.choose(self.store, accounts, self.owner_emails(), state['asked'], state.get('read') or ())
            model = self.learn_older_model(choose)
            state = learn_older._write(self.store, lambda s: s.update(spread, plan=plan, planned_at=timeutil.now(), model=model))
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

    def learn_ai_chat_rows(self, walked, choose=None):
        """The next turns the owner typed to an AI, and in walked every turn passed; None when all is read or its price is reached."""
        model = self.learn_older_model(choose)
        with self.store.connect() as db:
            state = learn_older.state(db, learn_ai_chats.KEY)
            rows, found = learn_ai_chats.unread(db, state.get('seen') or {}, learn_older.PASS)
        room = learn_ai_chats.room(state, model, self.reads_private())
        if rows and room < min(len(rows), history_notes.BATCH_MESSAGES):
            learn_older.end(self.store, 'price', key=learn_ai_chats.KEY)
            return None
        rows = rows[:max(0, room)]
        learn_older._write(self.store, lambda s: s.update(model=model), learn_ai_chats.KEY)
        if not rows:
            learn_older._write(self.store, lambda s: learn_ai_chats.move(s, found), learn_ai_chats.KEY)
            learn_older.end(self.store, 'all_read', key=learn_ai_chats.KEY)
            return None
        walked += found
        return rows

    def learn_older_waits(self, db):
        """A review, a preparation or a Do it goes first."""
        working = active_work(db)
        return self.history_notes_busy(db) or bool(working['agent_jobs'] or working['action_jobs'])
