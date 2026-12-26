"""Routines by asking, the App's part: a domain mixin of App (only machine/main.py composes it; docs/code-map.md).

"Can we repeat this every week?", "keep an eye on this", "what do you do for me every Monday?", "make that 9 o'clock",
"stop it": in a to-do's chat or Do it, the owner's own chat, Talk or a connected AI, one action (`routines`) lists, adds,
changes, pauses, resumes, stops and runs the owner's routines (machine/routines/core.py). Both engines give a run the same
tool (assistant_signals routines); neither lets one make an OpenClaw job for this.

Who does the work each time decides what it becomes, and the run says it (who): The Machine does it (look up, watch, sum
up, draft): a routine. The owner does it themselves (pay, call, water the plants): a recurring to-do (machine/todos/recurring.py), on
this to-do or a new one. The owner asked for exactly this, so it is on at once, without a test run or a second question.

What it answers is read back from what was saved, with the rhythm and dates as the owner reads them. The to-do's chat draws
its line from the same record (machine/routines/asked.py), and a reply that says something is scheduled is compared with that
record before it is saved (routine_claim): one that isn't true goes back to the run, and never reaches the owner."""
import contextvars
import datetime as dt
import json
import logging
import threading

from machine import i18n
from machine import locale_prefs
import model_service
from machine.app import passkey_notice
from machine.owner_error import OwnerError
from machine.routines import asked as routine_asks
from machine.routines import core as routines
from machine.routines import triggers as routine_triggers
from machine.store import cards
from machine.text import clamp
from models import background_model, small_model
from machine.runs import preparation_state
from machine.todos import recurring
from machine import timeutil

LOG = logging.getLogger('personal-assistant')
DOS = ('list', 'add', 'change', 'pause', 'resume', 'stop', 'run_now')
WHEN_HELP = ('when is one rhythm in plain English, with its time: every Wednesday at 10:00, every weekday at 8:00, every 2 weeks on Friday, '
             'every first Monday, every month on the 15th, every 3 months, every 3 hours; or whenever and what happens. For two days, add two.')
CLAIM_SECONDS = 12  # the bridge's call, which waits on it, gives up after 30
CLAIM_TRIES = 2  # a reply sent back this often for an untrue schedule gets the plain truth added instead
PAST = {'added': 'added', 'changed': 'changed', 'paused': 'paused', 'resumed': 'resumed', 'stopped': 'stopped', 'running': 'run now'}


class RoutineChatApp:
    # action name -> the method that handles it, called as method(name, args, owner_dashboard) (App.action)
    ACTIONS = {'routines': 'routines_action', 'routines_chat': 'routines_chat_action'}

    def routines_action(self, name, args, owner_dashboard):
        """assistant_signals routines, from a to-do's own run (marked by the host, never by the model). A run prepared ahead,
        which nobody asked for, only lists."""
        do, job = self.routine_do(args), str(args.get('_prep_run') or '')
        with self.store.connect() as db:
            run = db.execute("SELECT p.*,r.basis,s.early FROM preparations p JOIN suggestions s ON s.id=p.suggestion_id LEFT JOIN preparation_runs r ON r.job_id=p.job_id "
                             "WHERE p.job_id=? AND p.status IN ('queued','starting','running')", (job,)).fetchone()
            if not run:
                raise ValueError('Routines are changed when the owner asks, in their own chat or on a to-do')
            if do != 'list' and preparation_state.prepared_ahead(db, run):
                raise ValueError('Nobody asked for this yet: only the owner’s own words start or change a routine')
        self.__dict__.setdefault('_routine_turns', set()).add(job)  # its reply is about this: checked before it is saved (routine_claim_fix)
        return self.routine_ask(do, args, run['suggestion_id'], job)

    def routines_chat_action(self, name, args, owner_dashboard):
        """The same from the owner's own main chat (the bridge's assistant_routines; _owner_chat is the bridge's, never the
        model's, and an owner action, so never the local CLI): changes only after they wrote there."""
        do = self.routine_do(args)
        if args.get('_owner_chat') is not True or (do != 'list' and not self.owner_said()):
            raise ValueError('Change a routine only when the owner asks: they wrote nothing in this chat in the last half hour.')
        return self.routine_ask(do, args)

    @staticmethod
    def routine_do(args):
        do = str(args.get('do') or 'list')
        if do not in DOS:
            raise ValueError('do is one of: ' + ', '.join(DOS))
        return do

    def routine_ask(self, do, args, sid=None, job=None):
        """One change (or the list), as saved: the owner's word is the caller's to check."""
        if do == 'list':
            return self.routine_list(sid)
        if do == 'add':
            return self.routine_add(args, sid, job)
        repeats = self.routine_repeats(sid, args)
        if repeats:
            return self.routine_repeat_change(do, args, sid, job, repeats)
        row = self.routine_pick(args, sid)
        now, stamp = self.routines_now(), self.routines_stamp()
        did = {'change': 'changed', 'pause': 'paused', 'resume': 'resumed', 'stop': 'stopped', 'run_now': 'running'}[do]
        got = self.routine_when_said(args['when'], args.get('start')) if do == 'change' and args.get('when') else None
        until = self.routine_day(args.get('until'), 'until') if do == 'change' and args.get('until') not in (None, 'none') else None
        if do == 'change' and not (got or args.get('what') or args.get('name') or args.get('until')):
            raise ValueError('change needs when, what, name or until (none: no end)')
        with self.routines_lock(), self.store.connect() as db:
            db.execute('BEGIN IMMEDIATE')
            if do == 'change':
                self.routine_change_in(db, row, got, args.get('what'), args.get('name'))
                if args.get('until'):
                    routines.set_until(db, row['id'], until, now, stamp)
            elif do == 'run_now':
                routines.run_now(db, row['id'], stamp)
            else:
                routines.set_state(db, row['id'], {'pause': 'paused', 'resume': 'on', 'stop': 'stopped'}[do], now, stamp)
            saved = db.execute('SELECT * FROM routines WHERE id=?', (row['id'],)).fetchone()
            routine_asks.note(db, did, stamp, sid, job, saved['id'])
        self.routines_wake().set()
        return self.routine_said(did, saved)

    def routine_change_in(self, db, row, got, what=None, name=None):
        """New words, name or rhythm (routine_when_said) on a routine, as Edit and Change when save them."""
        now, stamp = self.routines_now(), self.routines_stamp()
        if what or name:
            routines.change_instructions(db, row['id'], what or row['instructions'], stamp, name=name or None)
            routines.keep_test(db, row['id'], routines.get(db, row['id']))
        if got and got.get('trigger'):
            routines.change_trigger(db, row['id'], got['trigger'], stamp)
        elif got:
            routines.change_when(db, row['id'], got['rule'], got['anchor'], got['at'] or row['at'], now, stamp)

    # --- reading what was asked ----------------------------------------------------------------------------------------

    @staticmethod
    def routine_day(value, name):
        try:
            return dt.date.fromisoformat(str(value)[:10]) if value else None
        except ValueError:
            raise ValueError(f'{name} is a date, YYYY-MM-DD') from None

    def routine_when_said(self, words, start=None):
        """{'trigger'} or {'rule', 'anchor', 'at'} from the run's rhythm words, or ValueError saying how to write one. Words left
        over ("every Monday and Thursday") are refused, never dropped."""
        words = routine_asks.plain(words)
        trigger = self.routine_trigger_read(words, alone=True)
        if trigger:
            return {'trigger': trigger['trigger']}
        today = self.routines_now().date()
        first = max(self.routine_day(start, 'start') or today, today)
        at, rest = routines.read_at(words)
        every = routines.read_hours(rest)
        if every:
            return {'rule': {'unit': 'hour', 'n': every}, 'anchor': today, 'at': at}
        got = recurring.parse(rest, first, self.recurring_region())
        if not got or got['rest'].strip(' .,:;-'):
            raise ValueError(WHEN_HELP)
        return {'rule': got['rule'], 'anchor': got['anchor'], 'at': at}

    def routine_pick(self, args, sid):
        """The routine meant: its id or name, else the one this to-do is about."""
        with self.store.connect() as db:
            rows = db.execute("SELECT * FROM routines WHERE state IN ('on','paused') ORDER BY created_at").fetchall()
        said = ' '.join(str(args.get('id') or args.get('routine') or '').split())
        if said:
            found = [r for r in rows if r['id'] == said] or [r for r in rows if r['name'].casefold() == said.casefold()]
        else:
            with self.store.connect() as db:
                made = db.execute("SELECT r.routine_id FROM routine_runs r JOIN suggestions s ON s.dedupe_key='routine-draft:'||r.id WHERE s.id=?", (sid,)).fetchone() if sid else None
            found = [r for r in rows if sid and (r['todo'] == sid or made and r['id'] == made[0])]
        if len(found) == 1:
            return found[0]
        some = found or rows
        raise ValueError(('Which one? Give id. ' if some else 'There are no routines. ') + '; '.join(f"{r['id']} {r['name']}" for r in some))

    def routine_repeats(self, sid, args):
        """The series this to-do repeats in, when nothing else is named."""
        if not sid or args.get('id') or args.get('routine'):
            return None
        with self.store.connect() as db:
            if db.execute("SELECT 1 FROM routines WHERE todo=? AND state IN ('on','paused')", (sid,)).fetchone():
                return None
            series = recurring.series_of(db, sid)
        return series if series and not series['stopped_at'] else None

    # --- adding --------------------------------------------------------------------------------------------------------

    def routine_add(self, args, sid, job):
        who = args.get('who')
        if who not in ('machine', 'owner'):
            raise ValueError("add needs who: 'machine' (you do the work each time: look up, watch, sum up, draft) or 'owner' (they do it themselves: "
                             'pay, call, water the plants)')
        if not str(args.get('when') or '').strip():
            raise ValueError('add needs when. ' + WHEN_HELP)
        until, now, stamp = self.routine_day(args.get('until'), 'until'), self.routines_now(), self.routines_stamp()
        if until and until < now.date():
            raise ValueError('until has passed')
        got = self.routine_when_said(args['when'], args.get('start'))
        if who == 'owner':
            return self.routine_add_repeating(args, got, until, sid, job)
        what = ' '.join(str(args.get('what') or '').split())
        if len(what) < 4:
            raise ValueError('add needs what: everything a run needs to know, in the owner’s language')
        anchor = got.get('anchor') or now.date()
        with self.routines_lock(), self.store.connect() as db:
            db.execute('BEGIN IMMEDIATE')
            card = db.execute('SELECT * FROM suggestions WHERE id=?', (sid,)).fetchone() if sid else None
            same = self.routine_same(db, sid, job, got, what)
            if not same:
                rid = routines.create(db, what, got.get('rule'), anchor, got.get('at'), now, stamp, name=routines.short_name(args.get('name'), routines.NAME_MAX) or None,
                                      work=bool(card and self.recurring_work(card)), origin='chat', trigger=got.get('trigger'), todo=sid, until=until)
                row = routines.get(db, rid)
                if until and routines.ended(row, now):
                    raise ValueError(f"No date of that rhythm is left before {until.isoformat()}: the next is {row['next_due'][:10]}")
                routine_asks.note(db, 'added', stamp, sid, job, rid)
            else:
                row = same
        self.routines_wake().set()
        return self.routine_said('added', row)

    @staticmethod
    def routine_same(db, sid, job, got, what):
        """The routine this same request made already (the call asked twice), or None: this run's, on the same rhythm with the same words."""
        for x in routine_asks.of_job(db, job) if job else []:
            row = x['did'] == 'added' and x['routine_id'] and db.execute("SELECT * FROM routines WHERE id=? AND state='on'", (x['routine_id'],)).fetchone()
            if not row or ' '.join(row['instructions'].split()) != what[:routines.INSTRUCTIONS_MAX]:
                continue
            mine = routine_triggers.of(row)
            if mine == got.get('trigger') if mine or got.get('trigger') else (
                    json.loads(row['rule']) == routines.clean_rule(got['rule']) and row['at'] == (got['at'] or routines.DEFAULT_AT)):
                return row
        return None

    def routine_add_repeating(self, args, got, until, sid, job):
        """The owner's own thing to do: this to-do repeats, or a new one (new_todo: its title)."""
        if got.get('trigger') or routines.hourly(got['rule']):
            raise ValueError('A to-do repeats every day, week, month or year. ' + WHEN_HELP)
        title, stamp = ' '.join(str(args.get('new_todo') or '').split()), self.routines_stamp()
        if not title:
            with self.store.connect() as db:
                card = db.execute('SELECT title,status FROM suggestions WHERE id=?', (sid,)).fetchone()
            if not card:
                raise ValueError('new_todo is the to-do’s title')
            if card['status'] in recurring.CLOSED:  # this one is done: its next is a new one
                title = card['title']
        if title:
            made = self.card_new_repeating({'text': title, 'repeat': got['rule'], 'due': got['anchor'].isoformat()})['id']
        else:
            made = sid
            self.card_repeat_action('card_repeat', {'suggestion_id': sid, 'repeat': got['rule']}, True)
        with self.store.connect() as db:
            db.execute('BEGIN IMMEDIATE')
            series = recurring.series_of(db, made)
            if not title:  # the day its words gave ("every Friday"), not this to-do's own date
                recurring.change(db, series, got['rule'], stamp, self.recurring_today(), got['anchor'])
            if until:
                recurring.set_until(db, series['id'], until, stamp)
            card = db.execute('SELECT title FROM suggestions WHERE id=?', (made,)).fetchone()
            routine_asks.note(db, 'added', stamp, sid or made, job, series_id=series['id'])
            series = recurring.series_of(db, made)
        return self.routine_repeat_said('added', card['title'], series)

    def routine_repeat_change(self, do, args, sid, job, series):
        """The same words on a to-do that repeats: a new rhythm, its last day, or stop."""
        stamp = self.routines_stamp()
        if do == 'stop':
            self.card_repeat_action('card_repeat', {'suggestion_id': series['current_id'] or sid, 'repeat': 'none'}, True)
            with self.recurring_lock(), self.store.connect() as db:  # between two occurrences there is no open one to stop it from
                recurring.stop(db, series['id'], stamp)
        elif do == 'change' and (args.get('when') or args.get('until')):
            got = self.routine_when_said(args['when'], args.get('start')) if args.get('when') else None
            if got and (got.get('trigger') or routines.hourly(got['rule'])):
                raise ValueError('A to-do repeats every day, week, month or year. ' + WHEN_HELP)
            with self.recurring_lock(), self.store.connect() as db:
                db.execute('BEGIN IMMEDIATE')
                if got:
                    recurring.change(db, series, got['rule'], stamp, self.recurring_today(), got['anchor'])
                if args.get('until'):
                    recurring.set_until(db, series['id'], self.routine_day(None if args['until'] == 'none' else args['until'], 'until'), stamp)
        else:
            raise ValueError('A repeating to-do takes change (when, until) or stop')
        did = 'stopped' if do == 'stop' else 'changed'
        with self.store.connect() as db:
            title = db.execute('SELECT title FROM suggestions WHERE id=?', (sid,)).fetchone()[0]
            series = db.execute('SELECT * FROM recurring_series WHERE id=?', (series['id'],)).fetchone()
            routine_asks.note(db, did, stamp, sid, job, series_id=series['id'])
        return self.routine_repeat_said(did, title, series)

    # --- what is saved, in words ---------------------------------------------------------------------------------------

    def routine_when_line(self, row):
        """'Weekly on Wednesday at 10:00', 'Every 3 hours' or 'When an invoice comes in', for the model to say."""
        trigger = routine_triggers.of(row)
        if trigger:
            return 'whenever ' + routine_triggers.describe({'when': trigger['when'], 'if': trigger.get('if')})
        rule = json.loads(row['rule'])
        if routines.hourly(rule):
            n = routines.hours(rule)
            return 'every hour' if n == 1 else f'every {n} hours'
        return f"{recurring.describe(rule, dt.date.fromisoformat(row['anchor']))} at {self.routine_clock(row['at'])}"

    @staticmethod
    def routine_clock(at):
        return locale_prefs.clock_text(dt.datetime.combine(dt.date(2000, 1, 1), dt.time.fromisoformat(at)))

    def routine_facts(self, row):
        """A routine as saved, for the model: dates and times the way the owner reads them."""
        due = row['next_due'] if row['state'] == 'on' else None
        nxt = None
        if due:
            nxt = locale_prefs.day_text(dt.date.fromisoformat(due[:10])) + ' ' + self.routine_clock(due[11:16] if 'T' in due else row['at'])
        return {'id': row['id'], 'name': row['name'], 'when': self.routine_when_line(row), 'state': 'on' if row['state'] == 'on' else row['state'],
                **({'next': nxt} if nxt else {}), **({'until': locale_prefs.day_text(dt.date.fromisoformat(row['until']))} if row['until'] else {})}

    def routine_said(self, did, row):
        return {'saved': True, 'did': PAST[did], 'routine': self.routine_facts(row),
                'say': 'Tell the owner this in a line, exactly as saved: its rhythm and next time. The chat shows it with Open and Change under your '
                       'reply. Its drafts come as a to-do to send; nothing goes out by itself.'}

    def routine_repeat_said(self, did, title, series):
        return {'saved': True, 'did': PAST[did], 'repeating_todo': self.routine_repeat_facts(title, series),
            'say': 'Tell the owner this in a line, exactly as saved. The to-do comes back on its date for them to do.'}

    def routine_repeat_facts(self, title, series):
        """A repeating to-do as saved, for the model: its rhythm and the next date."""
        rule, anchor = json.loads(series['rule']), dt.date.fromisoformat(series['anchor'])
        nxt = None if series['stopped_at'] else dt.date.fromisoformat(series['next_due']) if series['next_due'] else \
            recurring.next_after(rule, anchor, max(dt.date.fromisoformat(series['due'] or series['anchor']), self.recurring_today()))
        return {'title': title, 'when': recurring.describe(rule, anchor), **({'next': locale_prefs.day_text(nxt)} if nxt else {}),
                **({'until': locale_prefs.day_text(dt.date.fromisoformat(series['until']))} if series['until'] else {})}

    def routine_list(self, sid=None):
        """Every routine and repeating to-do of the owner's, with its last result: "what do you do for me every week?"."""
        out, todos = [], []
        with self.store.connect() as db:
            for r in db.execute("SELECT * FROM routines WHERE state IN ('on','paused') ORDER BY created_at"):
                last = db.execute("SELECT state,result,why,started_at FROM routine_runs WHERE routine_id=? AND state!='running' AND period NOT LIKE 'test:%' "
                                  'ORDER BY started_at DESC LIMIT 1', (r['id'],)).fetchone()
                out.append({**self.routine_facts(r), 'does': clamp(r['instructions'], 300),
                            **({'last': locale_prefs.day_text(dt.datetime.fromisoformat(last['started_at']).astimezone(self.routines_tz()).date()) + ': '
                                + clamp(' '.join(str(last['result'] or last['why'] or last['state']).split()), 200)} if last else {}),
                            **({'this_todo': True} if sid and r['todo'] == sid else {})})
            for s in db.execute('SELECT s.*,(SELECT title FROM suggestions WHERE id=coalesce(s.current_id,s.last_id)) title FROM recurring_series s WHERE s.stopped_at IS NULL ORDER BY s.created_at'):
                todos.append(self.routine_repeat_facts(s['title'] or s['text'], s))
        return {'routines': out, 'repeating_todos': todos}

    # --- in the to-do's chat -------------------------------------------------------------------------------------------

    def routine_chat_items(self, db, suggestion_id):
        """The chat's own lines on what was done to a routine there, from the record: the newest of each shows the routine
        as it is now, with Open and Change; earlier ones only say what was done."""
        rows, out = routine_asks.of_todo(db, suggestion_id), []
        newest = {x['routine_id'] or x['series_id']: x['id'] for x in rows}
        for x in rows:
            row = x['routine_id'] and db.execute("SELECT * FROM routines WHERE id=? AND state IN ('on','paused')", (x['routine_id'],)).fetchone()
            series = x['series_id'] and db.execute('SELECT * FROM recurring_series WHERE id=? AND stopped_at IS NULL', (x['series_id'],)).fetchone()
            item = {'kind': 'routine', 'did': x['did'], 'name': x['name'], 'at': x['at'], **({'todo': True} if x['series_id'] else {})}
            if newest[x['routine_id'] or x['series_id']] == x['id']:
                if row:
                    item['routine'] = routine_asks.view(row)
                elif series:
                    item['repeats'] = {'rule': json.loads(series['rule']), 'anchor': series['anchor'], 'until': series['until'], 'id': series['current_id']}
            out.append(item)
        return out

    # --- only what is true ---------------------------------------------------------------------------------------------

    def routine_claim(self, suggestion_id, job_id, reply, message, comes_back):
        """Why a chat reply can't be saved as it is, '' when it can: it tells the owner that something repeats, is watched or
        runs at a set time, or was changed or stopped, and the record says otherwise. One small model reads the reply
        against the record; without an answer the reply goes (the chat's own line still shows only what is saved).
        comes_back: this same save brings the to-do itself back on a date."""
        reply = ' '.join(str(reply or '').split())
        if not reply or not job_id:
            return ''
        with self.store.connect() as db:
            did = [f"{PAST[x['did']]}: {x['name']}" for x in routine_asks.of_job(db, job_id)]
        have = self.routine_list(suggestion_id)
        kept = [f"- {r['name']}: {r['when']}, {r['state']}" + (f", next {r['next']}" if r.get('next') else '') + (f", until {r['until']}" if r.get('until') else '') + f". {clamp(r['does'], 160)}"
                for r in have['routines']] + [f"- to-do \"{r['title']}\" comes back {r['when']}, next {r.get('next')}" + (f", until {r['until']}" if r.get('until') else '') for r in have['repeating_todos']]
        if comes_back:
            kept.append('- this to-do itself comes back once, at the time this reply gives')
        verdict = self.routine_claim_ask(
            'An assistant is about to send its owner this reply. Compare what the reply says about scheduled or repeating work with what is really '
            'saved.\n\nThe owner ' + ('wrote: "' + clamp(' '.join(str(message).split()), 600) + '"' if message else 'asked for this task.') + '\nThe reply: "' + clamp(reply, 2500) + '"\n\nReally saved now:\n' + ('\n'.join(kept) or 'nothing at all')
            + '\nDone in this turn: ' + ('; '.join(did) or 'nothing') + '\n\nAnswer FALSE when the reply tells the owner as a fact that the assistant itself will do '
            'something again, keep watching, or do it later or at a set time, or that it added, changed, paused or stopped such a thing, and the list above does '
            'not show it (missing, or another day or time). Answer TRUE in every other case: an offer, a question, a condition, what the owner or someone else will do, a '
            'step waiting for their approval, or a claim the list bears out. One word: TRUE or FALSE.')
        if not str(verdict or '').strip().upper().startswith('FALSE'):
            return ''
        with self.store.connect() as db:
            if self.routine_job_calls(db, job_id):
                return ''  # an older bridge still let it make an OpenClaw job: it does run, and is offered as a routine (routines_own_jobs)
        LOG.info('routine claim refused')
        return ('Not saved: your reply says something repeats, is watched, runs later or was changed, and it isn’t saved that way. '
                'Do it first with assistant_signals routines (do: add, change, pause, resume or stop) and say what it returns, or leave that out of the reply.')

    @staticmethod
    def routine_job_calls(db, job_id=None):
        """The calls of our runs (or of one run) that made an OpenClaw job (routine_asks.job_calls)."""
        from machine.engine.tools import openclaw_jobs  # here: an app with our own engine off loads none of its half until it needs this
        return routine_asks.job_calls(db, openclaw_jobs.MAKERS, openclaw_jobs.adds, job_id)

    def routine_claim_ask(self, prompt):
        ask = self.__dict__.get('routine_claim_model')  # tests and evals: (prompt) -> reply
        try:
            if ask:
                return ask(prompt)
            small, big = small_model(self.config), background_model(self.config)
            model, thinking = small if small else ('/'.join(big) if big else None, 'low')
            return model_service.run(self.config, prompt, model, thinking, timeout=CLAIM_SECONDS, purpose='routine_claim')
        except Exception as error:  # noqa: BLE001 - a reply never waits on this check
            LOG.warning('routine claim check error=%s', type(error).__name__)
            return ''

    def routine_claim_now(self, args):
        """Whether this save waits for the check: only when its run used the routines tool, so the reply is about this. Every other
        reply is saved and shown at once and checked after it (routine_claim_later)."""
        return not args.get('_held') and args.get('job_id') in self.__dict__.get('_routine_turns', ())

    def routine_claim_later(self, args, message, comes_back):
        """Check a saved reply on the side, one at a time. A run that saves again before its turn is checked once, on its last."""
        key = 'reply' if str(args.get('reply') or '').strip() else 'body'
        if not args.get('job_id') or not str(args.get(key) or '').strip():
            return
        work = (contextvars.copy_context(), {'sid': args['suggestion_id'], 'job': args['job_id'], 'key': key, 'text': args[key], 'message': message,
                                             'comes_back': comes_back, 'at': timeutil.clock().isoformat()})
        kept = self.__dict__.setdefault('_claims_later', {'lock': threading.Lock(), 'waiting': {}, 'busy': None, 'thread': None})
        with kept['lock']:
            kept['waiting'][args['job_id']] = work
            if kept['thread'] is None:  # it ends when nothing waits
                kept['thread'] = threading.Thread(target=self.routine_claims_run, args=(kept,), name='routine-claims', daemon=True)
                kept['thread'].start()

    def routine_claims_run(self, kept):
        while True:
            with kept['lock']:
                if not kept['waiting']:
                    kept['thread'] = kept['busy'] = None
                    return
                kept['busy'] = next(iter(kept['waiting']))
                context, work = kept['waiting'].pop(kept['busy'])
            try:
                context.run(self.routine_claim_check, **work)
            except Exception as error:  # noqa: BLE001 - the next one is still checked
                LOG.warning('routine claim check error=%s', type(error).__name__)

    def routine_claim_waiting(self, job):
        """Whether this run's saved reply still waits for its check: for a place that can't put a reply right once it is out (Slack)."""
        kept = self.__dict__.get('_claims_later')
        if not kept:
            return False
        with kept['lock']:
            return job in kept['waiting'] or job == kept['busy']

    def routine_claim_check(self, sid, job, key, text, message, comes_back, at):
        """A saved reply that isn't true gets the truth on top: in the chat from the record (card_chat), and in the to-do's text when
        that is what it was, unless something changed it since."""
        if not self.routine_claim(sid, job, text, message, comes_back):
            return
        with self.store.connect() as db:
            db.execute('BEGIN IMMEDIATE')
            routine_asks.note(db, routine_asks.UNTRUE, at, sid, job)
            if key == 'body':
                cards.put_right(db, sid, text[:5000], self.routine_untrue(text)[:5000])
        self.status_written(sid)

    @staticmethod
    def routine_untrue(text):
        return i18n.t('Nothing is scheduled for this yet.') + '\n\n' + str(text).strip()

    def routine_claim_fix(self, args, message, comes_back):
        """The reply of a turn that used the routines tool, true about what is scheduled: refused (ValueError), so the run sets it
        right. False once it was refused CLAIM_TRIES times: then it is saved, and gets the truth on top as any other."""
        key = 'reply' if str(args.get('reply') or '').strip() else 'body'
        tries, job = self.__dict__.setdefault('_routine_claims', {}), args['job_id']
        if tries.get(job, 0) >= CLAIM_TRIES:
            return False
        why = self.routine_claim(args['suggestion_id'], job, args.get(key), message, comes_back)
        if why:
            tries[job] = tries.get(job, 0) + 1
            raise ValueError(why)
        return True

    # --- a result to tell ----------------------------------------------------------------------------------------------

    def routine_tell(self, routine, text):
        """A result without a draft of a routine the owner asked for in a chat ("let me know when"): one notice, with a link to it.
        One with a draft comes as its to-do instead; nothing new says nothing."""
        line = clamp(' '.join(str(text or '').replace('**', '').split()), 180)
        try:
            passkey_notice.notice(self, 'routine-result:' + routine['id'], routine['name'], line, fragment='#routines/' + routine['id'])
        except OwnerError as error:
            LOG.warning('routine notice error=%s', type(error).__name__)
