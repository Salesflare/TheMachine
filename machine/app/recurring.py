"""Recurring to-dos, the App's part: a domain mixin of App (only assistant.py composes it; docs/code-map.md).

Repeats in New to-do (card_new with repeat, or a rhythm in the words), More > Repeat on a to-do (card_repeat), Skip
this one (card_repeat_skip), a custom rhythm read from words (repeat_read), the one-time "Make this a recurring
to-do?" (recurring_offer), Edit and Undo on the chat line of its way of doing it (recurring_method_*), and the worker that brings each series' next to-do on its date (machine/todos/recurring.py)."""
import datetime as dt
import hashlib
import json
import logging
import os
import re
import secrets
import sqlite3
import threading

from machine.people import crm_fixes
from machine import locale_prefs
import model_service
from machine.todos import recurring
from machine.owner_error import OwnerError
from models import small_model
import timeutil

LOG = logging.getLogger('personal-assistant')
OFFER_EVERY = 3600  # seconds between looks for new offers
JUDGE_TIMEOUT = 60  # seconds for the small model's look at learned notes (recurring.owner_tasks_prompt)


class RecurringApp:
    # action name -> the method that handles it, called as method(name, args, owner_dashboard) (App.action)
    ACTIONS = {
        'card_repeat': 'card_repeat_action',
        'card_repeat_skip': 'card_repeat_skip_action',
        'recurring_method_edit': 'recurring_method_action',
        'recurring_method_undo': 'recurring_method_action',
        'recurring_offer': 'recurring_offer_action',
        'repeat_read': 'repeat_read_action',
    }

    def recurring_tz(self):
        """The owner's timezone, as the service's own (config timezone, else ASSISTANT_TIMEZONE)."""
        return timeutil.zone(self.config.get('timezone') or os.environ.get('ASSISTANT_TIMEZONE') or 'Europe/Amsterdam', 'Europe/Amsterdam')

    def recurring_region(self):
        """The owner's country, whose public holidays "the 2nd workday of the month" skips: `country` in the config or
        the time zone's, else the region of their locale (en-BE)."""
        try:
            return crm_fixes.region_of(self.config) or locale_prefs.region(self.config.get('locale')) or None
        except Exception:
            return None

    def recurring_today(self):
        return timeutil.clock(self.recurring_tz()).date()

    @staticmethod
    def recurring_stamp():
        return timeutil.clock().isoformat()

    def recurring_where(self, repeat):
        """A workday rule from the dashboard (Custom…) gets the owner's country, so its days skip their holidays."""
        if isinstance(repeat, dict) and repeat.get('workday') is not None and not repeat.get('region'):
            return {**repeat, 'region': self.recurring_region()}
        return repeat

    def recurring_work(self, card):
        """Whether a to-do is Work: its first account's boundary (work:<company>)."""
        ids = json.loads(card['account_ids'] or '[]')
        return any(a['id'] == (ids[0] if ids else None) and str(a.get('boundary') or '').startswith('work:') for a in self.config.get('accounts', []))

    def recurring_lock(self):
        if not hasattr(self, '_recurring_lock'):
            self._recurring_lock = threading.Lock()
        return self._recurring_lock

    # --- actions -----------------------------------------------------------------------------------------------------

    def card_new_repeating(self, args):
        """New to-do, repeating: a Repeats choice (repeat: a preset or a rule), or a rhythm in the words themselves
        ("every first Monday do payroll"; also from Talk and the voice New to-do, which make to-dos the same way).
        repeat: false keeps the words as they are. draft: the form's own key; the to-do's id comes from it and what the
        form says, so the same Add asked again after a lost answer gives the to-do it made (one changed since is new)."""
        key, sid = str(args.get('draft') or ''), None
        if re.fullmatch(r'[0-9a-f]{16}', key):
            sid = hashlib.sha256(('card-new:' + json.dumps(args, sort_keys=True)).encode()).hexdigest()[:16]
            if made := self.card_new_made(sid):
                return made
        rule, anchor, args = None, None, dict(args)
        today = self.recurring_today()
        due = args.get('due')
        if args.get('repeat') not in (None, False, '', 'none'):
            rule = recurring.clean_rule(self.recurring_where(args['repeat']))
            try:
                anchor = dt.date.fromisoformat(str(due)) if due else today
            except ValueError:
                raise ValueError('due is YYYY-MM-DD') from None
            if recurring.by_day(rule):
                anchor = recurring.anchor_for(rule, anchor, nth=rule.get('nth'))
        elif args.get('repeat') is None:
            got = recurring.parse(args.get('text'), today, self.recurring_region())
            if got and len(got['rest']) >= 2:
                rule, anchor = got['rule'], got['anchor']
                args['text'] = got['rest']
                if not due and anchor != today:
                    args['due'], args['due_at'] = anchor.isoformat(), None
                elif due:
                    anchor = dt.date.fromisoformat(str(due))
        try:
            saved = self.new_card(args, suggestion_id=sid)
        except sqlite3.IntegrityError:  # the same Add, asked twice at once: the first one made it
            if made := sid and self.card_new_made(sid):
                return made
            raise
        if rule:
            with self.store.connect() as db:
                db.execute('BEGIN IMMEDIATE')
                card = db.execute('SELECT * FROM suggestions WHERE id=?', (saved['id'],)).fetchone()
                recurring.start(db, card, rule, anchor, card['owner_words'] or card['title'], self.recurring_stamp(), self.recurring_work(card))
            saved['repeats'] = {'rule': rule, 'anchor': anchor.isoformat()}
        return saved

    def card_new_made(self, sid):
        """The to-do New to-do already made under this id, as card_new answered it, or None."""
        with self.store.connect() as db:
            row, series = db.execute('SELECT id,status,title FROM suggestions WHERE id=?', (sid,)).fetchone(), recurring.series_of(db, sid)
        return row and {**dict(row), **({'repeats': {'rule': json.loads(series['rule']), 'anchor': series['anchor']}} if series else {})}

    def card_repeat_action(self, name, args, owner_dashboard):
        """More > Repeat on a to-do: start repeating, change the rhythm, or stop (repeat: none). words: a rhythm in the
        owner's words (the to-do's chat: "repeat this every first Monday", "stop repeating"). anchor: a date on the day
        that was named with the rhythm (Custom…'s "every Friday"); without one it keeps the to-do's own day."""
        if not owner_dashboard:
            raise OwnerError('Repeats are set by the owner, on the dashboard')
        sid = str(args.get('suggestion_id') or '')
        today, stamp = self.recurring_today(), self.recurring_stamp()
        repeat, named = args.get('repeat'), args.get('anchor')
        try:
            named = dt.date.fromisoformat(str(named)) if named else None
        except ValueError:
            raise ValueError('anchor is YYYY-MM-DD') from None
        if args.get('words') is not None:
            words = str(args.get('words') or '')
            if recurring.STOP.search(words):
                repeat = 'none'
            else:
                got = recurring.parse(words, today, self.recurring_region())
                if not got:
                    raise OwnerError('I can’t read that rhythm yet. Try every week, every first Monday or every 3 months.')
                repeat, named = got['rule'], got['anchor'] if got['day'] else None
        with self.recurring_lock(), self.store.connect() as db:
            db.execute('BEGIN IMMEDIATE')
            card = db.execute('SELECT * FROM suggestions WHERE id=?', (sid,)).fetchone()
            if not card:
                raise ValueError('Unknown to-do')
            series = recurring.series_of(db, sid)
            running = series if series and not series['stopped_at'] and series['current_id'] == sid else None
            if repeat in (None, '', 'none', False):
                if running:
                    recurring.stop(db, running['id'], stamp)
                return {'id': sid, 'repeats': None}
            rule = recurring.clean_rule(self.recurring_where(repeat))
            try:
                anchor = dt.date.fromisoformat(str(running['due'] if running else card['due'])[:10])
            except ValueError:
                anchor = today
            if named:  # the first of the named day, from the to-do's own date on
                named = recurring.next_after(rule, named, max(anchor, today) - dt.timedelta(days=1))
            if running:
                recurring.change(db, running, rule, stamp, today, named)
            else:
                if card['status'] in recurring.CLOSED:
                    raise OwnerError('Only an open to-do can repeat')
                anchor = named or anchor
                if recurring.by_day(rule):
                    anchor = recurring.anchor_for(rule, anchor, nth=rule.get('nth'))
                recurring.start(db, card, rule, anchor, card['owner_words'] or card['title'], stamp, self.recurring_work(card))
            view = {'id': sid, 'status': card['status']}
            recurring.annotate(db, [view], today)
        return {'id': sid, 'repeats': view.get('repeats')}

    def card_repeat_skip_action(self, name, args, owner_dashboard):
        """Skip this one: the open occurrence closes as not needed and the next comes on its date."""
        if not owner_dashboard:
            raise OwnerError('Repeats are set by the owner, on the dashboard')
        sid = str(args.get('suggestion_id') or '')
        with self.store.connect() as db:
            series = recurring.series_of(db, sid)
        if not series or series['stopped_at'] or series['current_id'] != sid:
            raise OwnerError('This to-do doesn’t repeat')
        self.store.decide(sid, 'reject', 'Skipped this one; it repeats', 'repeat-skip-' + secrets.token_hex(6), 'dashboard')
        self.recurring_step()
        with self.store.connect() as db:
            row = db.execute('SELECT next_due FROM recurring_series WHERE id=?', (series['id'],)).fetchone()
        return {'id': sid, 'next': row['next_due'] if row else None}

    def recurring_method_action(self, name, args, owner_dashboard):
        """Edit or Undo on a repeating to-do's chat line "Saved how to do this next time" (recurring.save_method)."""
        if not owner_dashboard:
            raise OwnerError('Repeats are set by the owner, on the dashboard')
        sid, stamp = str(args.get('suggestion_id') or ''), self.recurring_stamp()
        with self.recurring_lock(), self.store.connect() as db:
            db.execute('BEGIN IMMEDIATE')
            if name == 'recurring_method_undo':
                recurring.undo_method(db, sid, stamp)
            else:
                s = recurring.series_of(db, sid)
                if not s or s['method_card'] != sid:
                    raise OwnerError('Nothing to edit.')
                recurring.save_method(db, sid, args.get('text'), stamp)
            return {'id': sid, 'method': recurring.method_item(db, sid)}

    def repeat_read_action(self, name, args, owner_dashboard):
        """Custom… in Repeats: the rhythm in the owner's words, in any language the app speaks, read as a rule (nothing
        is saved). English may leave out its "every": "2 weeks", "last Friday". from: the to-do's date, which it starts from.
        day: whether the words named the day (recurring.parse)."""
        text, today, region = str(args.get('text') or '')[:200].strip(), self.recurring_today(), self.recurring_region()
        try:
            today = max(today, dt.date.fromisoformat(str(args['from']))) if args.get('from') else today
        except ValueError:
            raise ValueError('from is YYYY-MM-DD') from None
        got = recurring.parse(text, today, region)
        if not got and not re.match(r'(?:every|each)\b', text, re.I):
            got = recurring.parse('every ' + text, today, region)
        return {'rule': got['rule'], 'anchor': got['anchor'].isoformat(), 'day': got['day']} if got else {'rule': None}

    def recurring_offer_action(self, name, args, owner_dashboard):
        """Make this a recurring to-do? Yes repeats the open to-do it is about, or adds one that repeats; No thanks
        never asks again. Either way only on the owner's tap."""
        if not owner_dashboard:
            raise OwnerError('Repeats are set by the owner, on the dashboard')
        key, yes = str(args.get('key') or ''), args.get('choice') == 'yes'
        with self.store.connect() as db:
            db.execute('BEGIN IMMEDIATE')
            offer = recurring.answer_offer(db, key, yes, self.recurring_stamp())
        if not yes:
            return {'key': key, 'made': None}
        rule = json.loads(offer['rule'])
        if offer['card_id']:
            try:
                return {'key': key, 'made': self.card_repeat_action('card_repeat', {'suggestion_id': offer['card_id'], 'repeat': rule, 'anchor': offer['anchor']}, True)['id']}
            except ValueError:
                pass  # closed since: a new one instead
        made = self.card_new_repeating({'text': offer['text'], 'repeat': rule, 'due': offer['anchor'],
                                        'scope': args.get('scope') if args.get('scope') in ('work', 'personal') else None})
        return {'key': key, 'made': made['id']}

    # --- the worker --------------------------------------------------------------------------------------------------

    def recurring_step(self):
        """Each running series' next to-do, on its date; made as an ordinary to-do in the same account and project."""
        today, stamp = self.recurring_today(), self.recurring_stamp()
        accounts = self.config.get('accounts', [])
        with self.recurring_lock():
            with self.store.connect() as db:
                # Each read and each series moved on on its own (tick's guarded update): one write transaction across every
                # series held a press on a to-do past its busy timeout on a large, busy database
                db.isolation_level = None
                due = recurring.tick(db, today, stamp)
            for s in due:
                ids = [a['id'] for a in accounts]
                account = s['account_id'] if s['account_id'] in ids else next(
                    (a['id'] for a in accounts if str(a.get('boundary') or '').startswith('work:') == bool(s['work'])), ids[0] if ids else None)
                if not account:
                    continue
                try:
                    saved = self.store.owner_card(s['text'], account, work=bool(s['work']), due=s['next_due'], project=s['project'])
                except ValueError as error:
                    LOG.warning('recurring next to-do error=%s', error)
                    continue
                with self.store.connect() as db:
                    recurring.made(db, s['id'], saved['id'], s['next_due'], stamp)
        return len(due)

    def recurring_owner_tasks(self, texts):
        """The tasks in these learned notes that the owner does themselves on its rhythm ({index: task}), by one
        small model call (recurring.owner_tasks_prompt); None without a model or an answer: then none is offered."""
        ask = self.__dict__.get('recurring_judge')  # tests: (prompt) -> reply
        model = None if ask else small_model(self.config)
        if not ask and not model:
            return None
        prompt = recurring.owner_tasks_prompt(texts, locale_prefs.language_of(self.config))
        try:
            reply = ask(prompt) if ask else model_service.run(self.config, prompt, model[0], model[1], timeout=JUDGE_TIMEOUT, purpose='recurring')
        except Exception as error:
            LOG.info('recurring note judge error=%s', type(error).__name__)
            return None
        return recurring.owner_tasks_answer(reply, len(texts))

    def recurring_offers_step(self):
        today = self.recurring_today()
        with self.store.connect() as db:
            notes = recurring.note_candidates(db, today)
        mine = self.recurring_owner_tasks([n['text'] for n in notes]) if notes else None  # outside the write transaction
        with self.store.connect() as db:
            db.execute('BEGIN IMMEDIATE')
            return recurring.find_offers(db, today, self.recurring_stamp(), self.recurring_tz(), notes, mine)

    def recurring_worker(self):
        last = 0.0
        while not self.stop.wait(60):
            try:
                self.recurring_step()
                if timeutil.clock(None).timestamp() - last > OFFER_EVERY:
                    last = timeutil.clock(None).timestamp()
                    self.recurring_offers_step()
            except Exception as error:
                LOG.error('recurring error=%s', type(error).__name__)
