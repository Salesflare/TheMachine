"""The look back's part of the App (machine/routines/look_further.py) and what the gate needs of it (machine/routines/finding_gate.py).
A mixin of App (machine/main.py, APP_MIXINS)."""
import datetime as dt
import json
import logging
import threading
import time
import uuid

import i18n
import models
from machine import abilities, feature_flags, kinds, locale_prefs, steps_apart
from machine.admin import cost, pace
from machine.app.promise_checks import activity_since
from machine.graph import core as graph
from machine.owner_error import OwnerError
from machine.routines import beside as beside_it, file_words, finding_gate, finding_run, look_further, subscriptions, unused
from machine.sources import browser_history
from machine.sources.calendar import company_domains
from machine.sources.slack import slack_named
from machine.store import events as event_store, findings, first_look, graph_history, history, look_back, reveals
from machine.store.review import intercom_admin_ids
from machine.todos import refunds
from machine.work_or_personal import account_side
import timeutil

LOG = logging.getLogger('personal-assistant')


def _moment():
    return dt.datetime.fromisoformat(timeutil.now())


class FindingsApp:
    ACTIONS = {'look_back_clear': 'look_back_clear_action'}

    def look_back_clear_action(self, name, args, owner_dashboard=False):
        """`assistant look-back clear`: what it found and the to-dos nobody touched go (machine/store/findings.py clear). Counts only, and nothing
        is written without `do`. Not while it looks: it would make more of them."""
        do = args.get('do') is True
        thread = getattr(self, '_look_further_thread', None)
        if do and (feature_flags.on(self.config, look_further.FLAG) or thread and thread.is_alive()):
            raise OwnerError('Switch the look back off first, and wait a minute')
        return {'look_back': findings.clear(self.store, look_further.MAKER, do)}

    def finding_since(self, db, event_ids, **more):
        """What came after a finding's messages, in their conversations and any other with the same people, older mail included."""
        teammates = {x['email']: x['name'] for x in self.teammate_addresses()}
        return activity_since(db, event_ids, self.store.owner_user_ids, teammates, company_domains(self.config), history=True, **more)

    # The look back: one piece of work a turn, each in a few seconds or one model call, and each leaves where it is in finding_state

    def look_further_came(self, before, after, done):
        """A step of the history: with a whole stretch in, the look back has its turn now instead of within ten minutes (action_runs.py)."""
        now = _moment()
        if done or any((mark := (now - dt.timedelta(days=d)).isoformat()) < (before or '9999') and after and after <= mark for d in look_further.STRETCHES):
            self._look_further_due = True

    def look_further_step(self):
        """Its turn, about every ten minutes while `look_further` is on (machine/routines/finding_steps.py): the next piece of work, or nothing. What it
        did, as a word (tests and the log)."""
        thread = getattr(self, '_look_further_thread', None)
        if thread and thread.is_alive() or self.look_further_waits():
            return None
        with self.store.connect() as db:
            db.execute('BEGIN IMMEDIATE')
            findings.settle(db)
        did = self.look_further_turn()
        return self.look_further_on() or did if did == 'looked' else did

    def look_further_turn(self):
        with self.store.connect() as db:  # the newest days of both before the older ones of either
            at = {s: json.loads(findings.state(db, look_further.MAKER, 'at:' + s) or '{}').get('days') or 0 for s in self.finding_sides()}
        for side in sorted(at, key=at.get):
            did = self.look_further_side(side)
            if did:
                LOG.info('look further %s', did)
                return did
        return None

    def look_further_on(self):
        """While somebody's import goes on: the next pieces at once instead of ten minutes apart, until a to-do is there, one fails or it has to wait. The last word."""
        did, self._look_further_on = None, True
        try:
            for _ in range(look_further.EARLY_STEPS):
                with self.store.connect() as db:
                    early = any(json.loads(findings.state(db, look_further.MAKER, 'at:' + s) or '{}').get('early') for s in self.finding_sides())
                word = self.look_further_turn() if early and not (self.history_hold() or self.background_pause()) else None
                did = word or did
                thread = getattr(self, '_look_further_thread', None)
                if word in (None, 'shown') or thread and thread.is_alive() and thread is not threading.current_thread():
                    break  # a model's turn has its own thread, which goes on by itself
        finally:
            self._look_further_on = False
        return did

    def look_further_waits(self):
        """Nothing of it while the first look or an import goes on, at night, or while the plan's week or the budget holds background work."""
        local = timeutil.clock(timeutil.local_tz()).strftime('%H:%M')
        return bool(look_further.NIGHT[0] <= local < look_further.NIGHT[1] or self.history_hold() or self.background_pause()
                    or pace.week_full(self.config, getattr(self, 'model_usage', None)) or not self.background_spaced())

    def finding_sides(self):
        """{'work' or 'personal': its mailboxes and chats}: the two never meet in one turn, one group or one finding."""
        out = {}
        for a in self.config.get('accounts') or []:  # one whose history never comes too: what came in live goes back months by itself
            if a.get('shared') or not abilities.signals_on(a):
                continue
            side = account_side(a)
            if side and a['id'] not in {x['id'] for x in out.get(side, ())}:
                out.setdefault(side, []).append(a)
        return out

    def look_further_side(self, side):
        """The next piece for one side: the conversations that wait for the small model, then the stretch it is in, then the gate, then the to-dos."""
        with self.store.connect() as db:
            state = json.loads(findings.state(db, look_further.MAKER, 'at:' + side) or '{}')
            short = bool(state.get('read')) and findings.kept_for_checks(db, self.config)
        if short != bool(state.get('short')):  # reading had its part of this month, or a new month gave room again
            state['short'] = short
            with self.store.connect() as db:
                db.execute('BEGIN IMMEDIATE')
                self.look_further_put(db, side, state)
                if not short:
                    findings.set_state(db, look_further.MAKER, 'checks', 0)
        if short:
            return self.look_further_last(side)
        near = None if state.get('read') or not state else self.look_further_soon(side, state)
        if near:
            return near
        if state.get('done') and not self.look_further_later(side, state) and not self.look_further_week(side, state):
            return self.look_further_last(side)
        if state.get('read'):
            return self.look_further_think(lambda: self.look_further_read(side), 'read')
        early = state.get('early') and self.look_further_early(side, state)
        if early:
            return early
        days = state.get('days') or look_further.STRETCHES[0]
        return self.look_further_look(side, days, state)

    def look_further_soon(self, side, state):
        """What has a day within two weeks is checked as soon as its stretch is read, and shown while there is room: it can't wait for the rest of the year."""
        with self.store.connect() as db:
            now, checks = timeutil.now(), int(findings.state(db, look_further.MAKER, 'checks') or 0)
            named, waiting = (findings.soon(db, look_further.MAKER, now, look_further.SOON_DAYS, s, side) for s in ('found', 'waiting'))
            room = findings.room(db, look_further.MAKER, now)
        if named and checks < look_further.CHECKS:
            if state.get('early') and 'seen' in state and not self.look_further_asked_them(side, state, named[:look_further.EARLY_CHECKS]):
                return None
            return self.look_further_think(lambda: self.look_further_check(named[0]), 'checked')
        return self.look_further_show(waiting[0]) if waiting and room else None

    def look_further_later(self, side, state):
        """Begins the look at a connection that came after the first one was over: its own stretches, from 30 days."""
        new = [i for i in self.look_further_has(self.finding_sides().get(side, ())) if i not in state.get('known', ())]
        if not new or 'known' not in state:  # without it, all of them were looked at
            return False
        begun = {'days': look_further.STRETCHES[0], 'only': new, 'known': [*state.get('known', ()), *new], 'until': state.get('until'), 'early': True}
        state.clear()
        state.update(begun)
        with self.store.connect() as db:
            db.execute('BEGIN IMMEDIATE')
            self.look_further_put(db, side, state)
            for count in ('checks', 'out'):
                findings.set_state(db, look_further.MAKER, count, 0)
        return True

    def look_further_early(self, side, state):
        """While the import goes on: what the stretch before gave is checked and shown now, not after a year of messages is in. None when that is over."""
        over = look_further.STRETCHES[0] if 'seen' in state else next((d for d in reversed(look_further.STRETCHES) if d < state['days']), None)
        if over is None or state.get('began'):
            return None
        with self.store.connect() as db:
            checks, out = (int(findings.state(db, look_further.MAKER, name) or 0) for name in ('checks', 'out'))
            named, waiting = findings.best(db, look_further.MAKER, 'found'), findings.best(db, look_further.MAKER)
            room = findings.room(db, look_further.MAKER, timeutil.now()) if out < look_further.EARLY.get(over, findings.OPEN_MOST) else 0
        if named and checks < min(look_further.CHECKS, look_further.EARLY_CHECKS * (look_further.STRETCHES.index(over) + 1)):
            if 'seen' in state and not self.look_further_asked_them(side, state, named[:look_further.EARLY_CHECKS]):
                return None
            return self.look_further_think(lambda: self.look_further_check(named[0]), 'checked')
        return self.look_further_show(waiting[0]) if waiting and room > 1 else None  # the last place stays free for one with a day, which may still come

    def look_further_asked_them(self, side, state, named):
        """Before the gate judges what came out of the owner's own conversations, while the rest of those days isn't in: whether all their people sent since is
        here, in another conversation too, and the Graph knows it. It asks the history for it, once (App.history_lead)."""
        mailboxes, coming = [a['id'] for a in self.finding_sides().get(side, ())], []
        with self.store.connect() as db:
            for a in mailboxes:
                row = history.get(db, a)
                if row and not row['done_at'] and row['state'].get('lead'):
                    coming.append(a)
            if 'asked' not in state:
                people = findings.addresses_of(db, named, self.store.review_own_addresses(db))
                db.execute('BEGIN IMMEDIATE')
                for a in coming if people else ():
                    findings.set_state(db, look_further.MAKER, 'wants:' + a, json.dumps({'people': people}))
                state.update(asked=True, here={})
                self.look_further_put(db, side, state)
        with self.store.connect() as db:
            return not any(findings.state(db, look_further.MAKER, 'wants:' + a) for a in coming) and self.look_further_built(db, side, state, 'asked')

    def look_further_week(self, side, state):
        """Begins the week's look where the last one stopped, seven days after that one began; `state` is then the new one."""
        now = _moment()
        if (state.get('last') or '') > (now - dt.timedelta(days=look_further.WEEK)).isoformat() or not state.get('until') or side not in self.finding_sides():
            return False
        end, all_here = (now - dt.timedelta(days=look_further.RECENT_DAYS)).isoformat(), self.look_further_has(self.finding_sides()[side])
        begun = {'days': look_further.WEEK, 'known': state.get('known', all_here), 'began': now.isoformat(), 'begin': state['until'], 'end': end, 'until': end,
                 'left': all_here, 'picked': []}
        state.clear()
        state.update(begun)
        with self.store.connect() as db:
            db.execute('BEGIN IMMEDIATE')
            self.look_further_put(db, side, state)
            findings.set_state(db, look_further.MAKER, 'checks', min(int(findings.state(db, look_further.MAKER, 'checks') or 0), look_further.CHECKS - look_further.WEEK_CHECKS))
        return True

    def look_further_importing(self, accounts):
        """Whether one of these still brings in its history."""
        with self.store.connect() as db:
            rows = [history.get(db, a['id']) for a in accounts]
        return any(r and not r['done_at'] for r in rows)

    def look_further_has(self, accounts):
        """The ids of those with mail or chats, now or once their import gets there: a calendar or a shop takes no turn."""
        coming = {a['id'] for a in self.history_accounts()}
        with self.store.connect() as db:
            return [a['id'] for a in accounts if a['id'] in coming or db.execute('SELECT 1 FROM events WHERE account_id=? AND kind IN (SELECT value FROM json_each(?)) LIMIT 1',
                                                            (a['id'], json.dumps([look_further.MAIL, *look_further.CHATS]))).fetchone()]

    def look_further_put(self, db, side, state):
        findings.set_state(db, look_further.MAKER, 'at:' + side, json.dumps(state))

    def look_further_here(self, db, account, begin, led=False):
        """Whether all of a connection since then is here; led: the conversations the owner wrote in."""
        if account['id'] not in {a['id'] for a in self.history_accounts()}:
            return True  # only what came in live, and that is here
        row = history.get(db, account['id'])
        if led:
            return bool(row and row['state'].get('lead', {}).get('over'))
        through = (row or {}).get('state', {}).get('through') if account.get('service') == 'imap' else (row or {}).get('oldest')
        if (row and not row['done_at'] and not (through and through <= begin) or not row and history.depth(self.config, account)) and not look_back.whole(db, account['id'], begin):
            return False
        return True

    def look_further_in_graph(self, db, begin):
        """Whether the Graph takes in history back to then: it says who somebody is, and what was answered elsewhere."""
        seen = graph_history.since(db)
        horizon = (_moment() - dt.timedelta(days=graph.HORIZON_DAYS - 1)).isoformat()
        return bool(seen and seen <= max(begin, horizon)) or not seen and not db.execute('SELECT 1 FROM events WHERE history=1 AND deleted=0 LIMIT 1').fetchone()

    def look_further_built(self, db, side, state, account_id):
        """Whether the Graph was built since this connection's stretch was first seen to be here, with the history it took in last: before that, the people in
        it are strangers. Its timed build is up to half an hour away, so it is asked for one, and the look goes on after it (history_graph_step)."""
        here, new = state.setdefault('here', {}), False
        if account_id not in here:
            here[account_id], new = _moment().isoformat(), True
            db.execute('BEGIN IMMEDIATE')
            self.look_further_put(db, side, state)
        built = db.execute('SELECT built_at FROM graph_state WHERE id=1').fetchone()
        took = db.execute('SELECT at FROM graph_history WHERE id=1').fetchone()
        since = max(dt.datetime.fromisoformat(at) for at in (here[account_id], *(took or ())) if at)
        if not new and built and built[0] and dt.datetime.fromisoformat(built[0]) > since:
            return True
        if self.__dict__.get('graph_worker_on'):
            self._look_further_graph = True
            if new:
                self.graph_dirty.set()
        return False

    def look_further_leads(self, accounts, state, days, keep):
        """{'led': True, and 'left'} where a mailbox brings in the conversations the owner wrote in before the rest of these days: a look at those first."""
        if 'seen' in state:
            return {'seen': state['seen']}
        if not keep.get('early') or days != look_further.STRETCHES[0]:
            return {}
        with self.store.connect() as db:
            rows = {a['id']: history.get(db, a['id']) for a in accounts if a['id'] in keep['known']}
            led = [i for i, r in rows.items() if r and not r['done_at'] and r['state'].get('lead') is not None and not look_back.whole(db, i, (_moment() - dt.timedelta(days=days)).isoformat())]
        return {'led': led} if led else {}

    def look_further_look(self, side, days, state):
        """One step of plain code over the stretch, in a process of its own; at its end the conversations to read are chosen."""
        now, accounts = _moment(), [a for a in self.finding_sides()[side] if a['id'] in state.get('only', (a['id'],))]
        if not state.get('began'):
            if not state.get('early') and (state.get('last') or '') > (now - dt.timedelta(hours=look_further.APART_HOURS)).isoformat():
                return None  # the stretch before it began less than two hours ago
            earlier = [d for d in look_further.STRETCHES if d < days]
            day = lambda n: (now - dt.timedelta(days=n)).isoformat()  # noqa: E731
            keep = {k: state[k] for k in ('only', 'known', 'early') if k in state}
            if 'known' not in keep:  # the very first one. Somebody whose import goes on gets what is found as it comes in
                keep = {'known': self.look_further_has(accounts), 'early': self.look_further_importing(accounts)}
            state = {**keep, 'days': days, 'began': now.isoformat(), 'end': state.get('begin') or day(earlier[-1] if earlier else look_further.RECENT_DAYS),
                     **self.look_further_leads(accounts, state, days, keep),
                     'begin': day(days), 'left': [i for i in self.look_further_has(accounts) if i in keep['known']], 'picked': [], 'until': state.get('until') or day(look_further.RECENT_DAYS)}
            if state.get('led'):
                state['left'] = state['led']
        with self.store.connect() as db:
            left = [a for a in accounts if a['id'] in state['left']]
            account = next((a for a in left if self.look_further_here(db, a, state['begin'], state.get('led'))), None)  # a slow import holds up no other
            if left and not account:
                return None
            if account and (state.get('early') and not self.look_further_built(db, side, state, account['id']) or not self.look_further_in_graph(db, state['begin'])):
                return None
            owner = {'addresses': sorted(self.store.review_own_addresses(db)), 'slack': sorted(self.store.owner_user_ids or ()), 'desk': sorted(intercom_admin_ids(self.config.get('accounts') or ()))}
        if account:
            found = steps_apart.finder(self.store, look_further.FLAG, account['id'], side, state['begin'], state['end'], state.get('before'), owner, now.date().isoformat())
            if found is None:
                return None
            state['picked'] = [*state['picked'], *([account['id'], *p] for p in found['picked'])]
            mine = sorted((p for p in state['picked'] if p[0] == account['id']), key=lambda p: -p[1])[:look_further.KEPT_PICKS]
            state['picked'] = [p for p in state['picked'] if p[0] != account['id']] + mine
            state['before'] = found['before']
            if not found['before']:
                state['left'] = [i for i in state['left'] if i != account['id']]
        state['left'] = [i for i in state['left'] if i in {a['id'] for a in accounts}]  # one that was disconnected meanwhile
        if not state['left']:
            read = [a['id'] for a in accounts]
            kept = steps_apart.finder(self.store, look_further.FLAG, '', side, state['begin'], state['end'], None, owner, now.date().isoformat(), read) if read else {'picked': []}
            if kept is None:
                return None
            state['picked'] = [*state['picked'], *kept['picked']]
            most = look_further.WEEK_MOST if days == look_further.WEEK else look_further.MOST[days]
            seen = set(state.get('seen') or ())  # read already, among the owner's own conversations
            state = self.look_further_next({**state, 'read': look_further.choose([p for p in state['picked'] if p[3][-1] not in seen], max(1, most - len(seen)), len(accounts))})
        with self.store.connect() as db:
            db.execute('BEGIN IMMEDIATE')
            if not state.get('began') and days == look_further.WEEK:  # what was said to be for later and has its time now
                later = json.loads(findings.state(db, look_further.MAKER, 'later:' + side) or '[]')
                state['read'] += [[None, ids] for due, ids in later if due <= now.date().isoformat()]
                if state['read']:
                    state.pop('done', None)
                findings.set_state(db, look_further.MAKER, 'later:' + side, json.dumps([x for x in later if x[0] > now.date().isoformat()]))
            self.look_further_put(db, side, state)
        return 'looked'

    @staticmethod
    def look_further_next(state):
        """The state after a stretch: what is still to read stays, and nothing is left to look at once the last one is over."""
        days = state['days']
        if state.get('led'):  # the same days once more when all of them are in, without what was read now
            return {**{k: state[k] for k in ('only', 'known', 'early') if k in state}, 'read': state['read'], 'last': state['began'], 'until': state['until'], 'days': days,
                    'seen': [ids[-1] for _, ids in state['read']]}
        after = [d for d in look_further.STRETCHES if d > days and days != look_further.WEEK]
        kept = {**{k: state[k] for k in ('only', 'known', 'early') if k in state}, 'read': state['read'], 'last': state['began'], 'begin': state['begin'], 'until': state['until']}
        return {**kept, 'days': after[0]} if after else {**kept, 'days': days, 'over': True, **({'done': True} if not state['read'] else {})}

    def look_further_think(self, work, word):
        """A model's turn in a thread of its own, one at a time. `work` says whether it got any further."""
        self.background_started()

        def go(more=True):
            try:
                further = work()
            except Exception as error:  # noqa: BLE001 - tried again with the next turn
                LOG.warning('look further %s error=%s', word, type(error).__name__)
                return None
            return (more and self.look_further_on() or word) if further else None
        here = getattr(self, 'finding_reader', None)  # tests and evals: in line
        if threading.current_thread() is getattr(self, '_look_further_thread', None) or here and getattr(self, '_look_further_on', False):
            return go(False)
        if here:
            return go() or word
        self._look_further_thread = threading.Thread(target=go, name='look-further', daemon=True)
        self._look_further_thread.start()
        return word

    def look_further_model(self):
        """(model, thinking, conversations a call): a small one where the sign-in has it, else the owner's own; fewer at a time at home."""
        small = cost.reader(self.config, getattr(self, 'model_usage', None))
        model, thinking = small or (finding_gate.model_of(self.config), None)
        return model, thinking, look_further.GROUP_HOME if cost.at_home(self.config, model or '') else look_further.GROUP

    def look_further_read(self, side):
        """The small model over the next few conversations; what it names becomes a finding."""
        model, thinking, few = self.look_further_model()
        owner_ids = self.store.owner_user_ids or ()
        with self.store.connect() as db:
            state = json.loads(findings.state(db, look_further.MAKER, 'at:' + side) or '{}')
            group = state['read'][:few]
            addresses = {str(a).lower() for a in self.store.review_own_addresses(db)}
            rows = {e['id']: (dict(e), json.loads(e['metadata'] or '{}')) for e in db.execute(
                'SELECT id,account_id,kind,occurred_at,title,body,metadata,side FROM events WHERE deleted=0 AND id IN (SELECT value FROM json_each(?))',
                (json.dumps([i for _, ids, *_ in group for i in ids]),))}
        whole = [(found, lead[0] if lead else None) for _, ids, *lead in group if (found := [rows[i] for i in ids if i in rows])]
        talks, leads = [t for t, _ in whole], {n: lead for n, (_, lead) in enumerate(whole, 1) if lead}
        today, named, beside = _moment().date(), [], {}
        if talks:
            owner = {'addresses': addresses, 'slack': set(owner_ids), 'desk': intercom_admin_ids(self.config.get('accounts') or ())}
            groups = {n for n, t in enumerate(talks, 1) if n not in leads and look_further.said_to_many(*t[-1], owner)}
            with self.store.connect() as db:  # a Slack member by name, never by id
                kept_out = event_store.message_check(db, self.config, side, few=True, own={a['id'] for a in self.finding_sides().get(side, ())})
                talks = [[(e, json.loads(e['metadata'] or '{}')) for e in file_words.opened(db, [e for e, _ in t], kept_out)] for t in talks]
                named_talks = [[(e, json.loads(e['metadata'] or '{}')) for e in slack_named(db, [e for e, _ in t])] for t in talks]
                beside = {n: [(e, json.loads(e['metadata'] or '{}')) for e in slack_named(db, file_words.opened(db, [e for e, _ in found], kept_out))]
                          for n, t in enumerate(talks, 1) if (found := beside_it.find(db, side, [a['id'] for a in self.finding_sides().get(side, ())], [e for e, _ in t], finding_gate.all_of))}
            text = look_further.ask(named_talks, today, lambda e: look_further.own(e, owner), groups, leads, beside)
            said, _, why = finding_gate.turn(self, text, model, thinking, reading=True)
            if why:
                return False
            named = look_further.answers(said, talks, today, groups, lambda e: look_further.own(e, owner), leads, beside)
        for n, found in named or ():  # a short write each: a stop in between reads these again, and what is there already isn't kept twice
            if not found.get('later'):
                said_in = next(e for e, _ in (*talks[n - 1], *beside.get(n, ())) if e['id'] == found['event_id'])
                with self.store.connect() as db:
                    db.execute('BEGIN IMMEDIATE')
                    look_further.keep(db, side, talks[n - 1], found, look_further.day_of(found, said_in, today))
        with self.store.connect() as db:
            db.execute('BEGIN IMMEDIATE')
            tries = state.get('tries', 0) + 1
            if named is None and tries < 2:  # no answer: these once more, and then they are passed by
                self.look_further_put(db, side, {**state, 'tries': tries})
                return False
            later = json.loads(findings.state(db, look_further.MAKER, 'later:' + side) or '[]')
            later += [[found['due'], [e['id'] for e, _ in talks[n - 1]]] for n, found in named or () if found.get('later')]
            findings.set_state(db, look_further.MAKER, 'later:' + side, json.dumps(sorted(later)[:look_further.LATER_MOST]))
            state = {**{k: v for k, v in state.items() if k != 'tries'}, 'read': state['read'][len(group):]}
            if state.get('over') and not state['read']:
                state['done'] = True
            self.look_further_put(db, side, state)
        return True

    def look_further_last(self, side):
        """After the last stretch: the gate over what was named, the best first and one a turn, then the to-dos, while there is room."""
        with self.store.connect() as db:
            sides = self.finding_sides()
            at = [json.loads(findings.state(db, look_further.MAKER, 'at:' + s) or '{}') for s in sides]
            if any(not s.get('done') and not s.get('short') for s in at):
                return None  # the best of both sides, not the best of the one that was first
            checks = int(findings.state(db, look_further.MAKER, 'checks') or 0)
            named, waiting, room = findings.best(db, look_further.MAKER, 'found'), findings.best(db, look_further.MAKER), findings.room(db, look_further.MAKER, timeutil.now())
            waiting = [*(near := findings.soon(db, look_further.MAKER, timeutil.now(), look_further.SOON_DAYS)), *(f for f in waiting if f not in near)]
        if named and checks < look_further.CHECKS:
            return self.look_further_think(lambda: self.look_further_check(named[0]), 'checked')
        if not room:
            return None
        return self.look_further_show(waiting[0]) if waiting else self.look_further_unused()

    def look_further_unused(self):
        """Once a week, with room left: asks about one subscription whose site was not opened for long (machine/routines/unused.py). Its to-do is the Subscriptions one."""
        today, agreed = _moment().date(), browser_history.ask_agreed(self.config)
        browsers = [a['id'] for a in self.config.get('accounts') or [] if a.get('service') == browser_history.SERVICE]
        with self.store.connect() as db:
            asked = findings.state(db, look_further.MAKER, 'unused') or ''
            if not browsers or asked > (today - dt.timedelta(days=look_further.WEEK)).isoformat() or not (agreed or any(browser_history.ask_allowed(db, b) for b in browsers)):
                return None
        rows = steps_apart.finder(self.store, 'unused', browsers, today.isoformat(), agreed)
        if rows is None:
            return None
        if not rows:
            return self.look_further_asked(today)
        with self.store.connect() as db:
            bodies = dict(db.execute('SELECT id,body FROM events WHERE deleted=0 AND id IN (SELECT value FROM json_each(?))', (json.dumps([r['event'] for r in rows]),)).fetchall())
        rows = [(r, bodies[r['event']]) for r in rows if r['event'] in bodies]

        def work():
            model, thinking, _ = self.look_further_model()
            said, _, why = finding_gate.turn(self, unused.prompt(rows, feature_flags.on(self.config, reveals.FLAG)), model, thinking, reading=True)
            if why:
                return False
            if row := next(iter(unused.answers(said, rows)), None):
                self.look_further_ask(row)
            self.look_further_asked(today)
            return True
        return self.look_further_think(work, 'asked')

    def look_further_asked(self, today):
        with self.store.connect() as db:
            db.execute('BEGIN IMMEDIATE')
            findings.set_state(db, look_further.MAKER, 'unused', today.isoformat())

    def look_further_ask(self, row):
        """The to-do of one: the question, its price, and Keep or Cancel. Nothing is claimed, sent or canceled. Since when it wasn't open is only in the
        finding, for the owner's own app (subscriptions.view): the to-do's words also go to connected AIs, notifications and chat apps."""
        money, last = refunds.money_text(row), row['last']
        row = {k: v for k, v in row.items() if k not in ('last', 'mails')}
        title = i18n.t('Do you still use {}?', row['name'])
        text = i18n.t('It costs {} a year.', money) if row['period'] == 'year' else i18n.t('It costs {} a month.', money)
        key = unused.MADE + row['key']
        event = self.store.reviewed_event(row['account'], key, subscriptions.KIND, title, text, {'sender_display': i18n.t('Subscriptions and trials'), 'subs': True, 'rows': [row]})
        with self.store.connect() as db:
            db.execute('BEGIN IMMEDIATE')
            finding = findings.add(db, look_further.MAKER, 'unused', 'personal', {'title': title, 'why': text, 'quotes': [], 'unopened': last}, [event], 2, False, matter=key)
            if not finding:
                return None
            findings.looked(db, finding, True, 2, False)
        todo = findings.show(self, finding, key, ahead=False)
        with self.store.connect() as db:
            db.execute('BEGIN IMMEDIATE')
            if todo:
                subscriptions.record(db, todo, [row], timeutil.now())
            else:  # never shown later without its Keep and Cancel
                findings.looked(db, finding, False, reason='room')
        return todo

    def look_further_show(self, finding):
        with self.store.connect() as db:  # its day went by while it waited for room: looked at again first
            row = db.execute('SELECT text,looked_at FROM findings WHERE id=?', (finding,)).fetchone()
        day = json.loads(row['text'] or '{}').get('day') if row else None
        if day and (row['looked_at'] or '')[:10] <= day < _moment().date().isoformat():
            return self.look_further_think(lambda: self.look_further_check(finding), 'checked')
        if findings.show(self, finding, f'{look_further.MAKER}:{finding}'):
            with self.store.connect() as db:
                db.execute('BEGIN IMMEDIATE')
                findings.set_state(db, look_further.MAKER, 'out', int(findings.state(db, look_further.MAKER, 'out') or 0) + 1)
                first_look.note_first_finding(db)
            return 'shown'
        with self.store.connect() as db:
            stale = db.execute("SELECT 1 FROM findings WHERE id=? AND state='waiting'", (finding,)).fetchone()
        return self.look_further_think(lambda: self.look_further_check(finding), 'checked') if stale else 'passed'

    def look_further_check(self, finding):
        with self.store.connect() as db:
            db.execute('BEGIN IMMEDIATE')
            if other := findings.part_of_another(db, finding):  # the other half of a matter that passed
                findings.one_of(db, finding, other)
                return True
        out = finding_gate.passes(self, finding)
        further = out['reason'] not in ('purse', 'waits', 'model', 'moved')
        if further:
            with self.store.connect() as db:
                db.execute('BEGIN IMMEDIATE')
                findings.set_state(db, look_further.MAKER, 'checks', int(findings.state(db, look_further.MAKER, 'checks') or 0) + 1)
                if out['ok'] and (other := findings.part_of_another(db, finding)):  # only what its words rest on shows that it is the same decision
                    findings.one_of(db, finding, other)
        return further

    def for_a_finding(self, rows, args):
        """The rows a look for a finding may read (`_finding_run`, set by the engine): of its own area only, and nothing held back today. Any other read as it was."""
        if not args.get('_finding_run') or not rows:
            return rows
        area = finding_run.reads(args['_finding_run'])['area']
        with self.store.connect() as db:
            held = event_store.message_check(db, self.config, area)
            return [r for r in rows if r['kind'] not in kinds.BROWSING and not held(r)]

    def finding_ask(self, area, message, schema):
        """One look with tools (machine/routines/finding_run.py), waited for: call it in a thread of its own, outside any transaction.
        area: 'work' or 'personal', all it can read. message: the question with what is known already. schema: the answer's shape, in JSON Schema.

        {'ok', 'answer', 'reason', 'tokens_in', 'tokens_out', 'model'}. reason: why there is no answer: 'waits' (background work is paused), 'purse'
        (this month's is used up), 'no_engine' (our engine can't ask this Machine's model, or is off), 'no_answer' (it ran and gave none) or 'model'
        (it couldn't, or the app stopped). What it used is taken from the purse here, also without an answer."""
        out = {'ok': False, 'answer': None, 'reason': None, 'tokens_in': 0, 'tokens_out': 0, 'model': None}
        if area not in ('work', 'personal'):
            raise ValueError('area is work or personal')
        if self.background_pause():
            return {**out, 'reason': 'waits'}
        accounts = [a['id'] for a in self.config.get('accounts') or () if account_side(a) == area]
        override = self.background_override(finding_run.KIND)
        out['model'] = model = '/'.join(override) if override else models.openclaw_model(self.config) or ''
        job, loop = uuid.uuid4().hex, self.own_loop()
        request = {'action': 'start', 'kind': finding_run.KIND, 'background': True, 'job_id': job,
                   'message': f'{message}\n\nANSWER, in JSON Schema:\n{json.dumps(schema, ensure_ascii=False)}', **(dict(zip(('provider', 'model'), override)) if override else {})}
        if not accounts or not loop or not loop.takes(request):
            return {**out, 'reason': 'no_engine'}
        with self.store.connect() as db:  # taken before it begins, settled when it is over; cut off in between, it stays spent
            db.execute('BEGIN IMMEDIATE')
            held = findings.reserve(db, self.config, *finding_run.ROOM, model)
        if held is None:
            return {**out, 'reason': 'purse'}
        finding_run.begin(job, area, accounts, schema)
        end = None
        try:
            receipt = self.preparation_gateway(request)
            if receipt.get('status') != 'admitted':
                end = {'tokens_in': 0, 'tokens_out': 0, 'model': model}  # it never began
                return {**out, 'reason': 'waits' if receipt.get('error') in ('usage_limited', 'rate_limited') else 'model'}
            self.background_started()
            run = finding_run.of(job)
            until = time.monotonic() + finding_run.SECONDS + 60
            stop = getattr(self, 'stop', None)
            while not run['over'].wait(1) and time.monotonic() < until and not (stop and stop.is_set()):
                pass
            if not run['over'].is_set():
                self.preparation_gateway({'action': 'stop', 'kind': finding_run.KIND, 'job_id': job, 'probe': True})
                run['over'].wait(5)
        finally:
            answer, over = finding_run.take(job)
            end = over or end
            if end:
                out.update({k: end[k] for k in ('tokens_in', 'tokens_out')}, model=end['model'] or model)
                with self.store.connect() as db:
                    db.execute('BEGIN IMMEDIATE')
                    findings.spend(db, self.config, out['tokens_in'], out['tokens_out'], out['model'], held=held)
        if answer is None:
            return {**out, 'reason': 'no_answer' if end and end['status'] == 'ok' or end and end['error'] == 'review_not_finished' else 'model'}
        return {**out, 'ok': True, 'answer': answer}
