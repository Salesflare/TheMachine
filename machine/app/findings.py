"""The look back's part of the App (machine/routines/look_further.py) and what the gate needs of it (machine/routines/finding_gate.py).
A mixin of App (machine/main.py, APP_MIXINS)."""
import datetime as dt
import json
import logging
import threading

from machine import steps_apart
from machine.admin import cost, pace
from machine.app.promise_checks import activity_since
from machine.graph import core as graph
from machine.routines import finding_gate, look_further
from machine.sources.calendar import company_domains
from machine.store import findings, graph_history, history
from machine.work_or_personal import account_side
import timeutil

LOG = logging.getLogger('personal-assistant')


def _moment():
    return dt.datetime.fromisoformat(timeutil.now())


class FindingsApp:
    ACTIONS = {}

    def finding_since(self, db, event_ids, **more):
        """What came after a finding's messages, in their conversations and any other with the same people, older mail included."""
        teammates = {x['email']: x['name'] for x in self.teammate_addresses()}
        return activity_since(db, event_ids, self.store.owner_user_ids, teammates, company_domains(self.config), history=True, **more)

    # The look back: one piece of work a turn, each in a few seconds or one model call, and each leaves where it is in finding_state

    def look_further_step(self):
        """Its turn, about every ten minutes while `look_further` is on (machine/routines/finding_steps.py): the next piece of work, or nothing. What it
        did, as a word (tests and the log)."""
        thread = getattr(self, '_look_further_thread', None)
        if thread and thread.is_alive() or self.look_further_waits():
            return None
        with self.store.connect() as db:
            db.execute('BEGIN IMMEDIATE')
            findings.settle(db)
        for side in self.finding_sides():
            did = self.look_further_side(side)
            if did:
                LOG.info('look further %s', did)
                return did
        return None

    def look_further_waits(self):
        """Nothing of it while the first look or an import goes on, at night, or while the plan's week or the budget holds background work."""
        local = timeutil.clock(timeutil.local_tz()).strftime('%H:%M')
        return bool(look_further.NIGHT[0] <= local < look_further.NIGHT[1] or self.history_hold() or self.background_pause()
                    or pace.week_full(self.config, getattr(self, 'model_usage', None)) or not self.background_spaced())

    def finding_sides(self):
        """{'work' or 'personal': its mailboxes and chats}: the two never meet in one turn, one group or one finding."""
        out = {}
        for a in self.history_accounts():
            side = account_side(a)
            if side and a['id'] not in {x['id'] for x in out.get(side, ())}:
                out.setdefault(side, []).append(a)
        return out

    def look_further_side(self, side):
        """The next piece for one side: the conversations that wait for the small model, then the stretch it is in, then the gate, then the to-dos."""
        with self.store.connect() as db:
            state = json.loads(findings.state(db, look_further.MAKER, 'at:' + side) or '{}')
        if state.get('done'):
            return self.look_further_last(side)
        if state.get('read'):
            return self.look_further_think(lambda: self.look_further_read(side), 'read')
        days = state.get('days') or look_further.STRETCHES[0]
        return self.look_further_look(side, days, state)

    def look_further_put(self, db, side, state):
        findings.set_state(db, look_further.MAKER, 'at:' + side, json.dumps(state))

    def look_further_ready(self, db, account, begin):
        """Whether all of a connection since then is here, and in the Graph, which says what was answered elsewhere."""
        row = history.get(db, account['id'])
        through = (row or {}).get('state', {}).get('through') if account.get('service') == 'imap' else (row or {}).get('oldest')
        if row and not row['done_at'] and not (through and through <= begin) or not row and history.depth(self.config, account):
            return False
        seen = graph_history.since(db)
        horizon = (_moment() - dt.timedelta(days=graph.HORIZON_DAYS - 1)).isoformat()
        return bool(seen and seen <= max(begin, horizon)) or not seen and not db.execute('SELECT 1 FROM events WHERE history=1 AND deleted=0 LIMIT 1').fetchone()

    def look_further_look(self, side, days, state):
        """One step of plain code over the stretch, in a process of its own; at its end the conversations to read are chosen."""
        now, accounts = _moment(), self.finding_sides()[side]
        if not state.get('began'):
            if (state.get('last') or '') > (now - dt.timedelta(hours=look_further.APART_HOURS)).isoformat():
                return None  # the stretch before it began less than two hours ago
            earlier = [d for d in look_further.STRETCHES if d < days]
            day = lambda n: (now - dt.timedelta(days=n)).isoformat()  # noqa: E731
            state = {'days': days, 'began': now.isoformat(), 'end': state.get('begin') or day(earlier[-1] if earlier else look_further.RECENT_DAYS),
                     'begin': day(days), 'left': [a['id'] for a in accounts], 'picked': []}
        account = next((a for a in accounts if a['id'] in state['left']), None)
        with self.store.connect() as db:
            if account and not self.look_further_ready(db, account, state['begin']):
                return None
            owner = {'addresses': sorted(self.store.review_own_addresses(db)), 'slack': sorted(self.store.owner_user_ids or ())}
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
            most = max(1, look_further.MOST[days] // len(self.finding_sides()))
            state = self.look_further_next({**state, 'read': look_further.choose(state['picked'], most, len(accounts))})
        with self.store.connect() as db:
            db.execute('BEGIN IMMEDIATE')
            self.look_further_put(db, side, state)
        return 'looked'

    @staticmethod
    def look_further_next(state):
        """The state after a stretch: what is still to read stays, and nothing is left to look at once the last one is over."""
        days = state['days']
        after = [d for d in look_further.STRETCHES if d > days]
        kept = {'read': state['read'], 'last': state['began'], 'begin': state['begin']}
        return {**kept, 'days': after[0]} if after else {**kept, 'days': days, 'over': True, **({'done': True} if not state['read'] else {})}

    def look_further_think(self, work, word):
        """A model's turn in a thread of its own, one at a time."""
        self.background_started()

        def go():
            try:
                work()
            except Exception as error:  # noqa: BLE001 - tried again with the next turn
                LOG.warning('look further %s error=%s', word, type(error).__name__)
        if getattr(self, 'finding_reader', None):  # tests and evals: in line
            go()
            return word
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
            group, room = state['read'][:few], findings.left(db, self.config)
            addresses = {str(a).lower() for a in self.store.review_own_addresses(db)}
            rows = {e['id']: (dict(e), json.loads(e['metadata'] or '{}')) for e in db.execute(
                'SELECT id,account_id,kind,occurred_at,title,body,metadata,side FROM events WHERE deleted=0 AND id IN (SELECT value FROM json_each(?))',
                (json.dumps([i for _, ids in group for i in ids]),))}
        talks = [found for _, ids in group if (found := [rows[i] for i in ids if i in rows])]
        today, named, used = _moment().date(), [], (0, 0)
        if talks:
            owner = {'addresses': addresses, 'slack': set(owner_ids)}
            text = look_further.ask(talks, today, lambda e: look_further.own(e, owner))
            if not finding_gate.affords(self.config, room, text, model):
                return
            said, used = finding_gate.turn(self, text, model, thinking, reading=True)
            named = look_further.answers(said, talks, today)
        with self.store.connect() as db:
            db.execute('BEGIN IMMEDIATE')
            if talks:
                findings.spend(db, self.config, *used, model or '')
            tries = state.get('tries', 0) + 1
            if named is None and tries < 2:  # no answer: these once more, and then they are passed by
                self.look_further_put(db, side, {**state, 'tries': tries})
                return
            for n, found in named or ():
                look_further.keep(db, side, talks[n - 1], found)
            state = {**{k: v for k, v in state.items() if k != 'tries'}, 'read': state['read'][len(group):]}
            if state.get('over') and not state['read']:
                state['done'] = True
            self.look_further_put(db, side, state)

    def look_further_last(self, side):
        """After the last stretch: the gate over what was named, the best first and one a turn, then the to-dos, while there is room."""
        with self.store.connect() as db:
            sides = self.finding_sides()
            if any(not json.loads(findings.state(db, look_further.MAKER, 'at:' + s) or '{}').get('done') for s in sides):
                return None  # the best of both sides, not the best of the one that was first
            checks = int(findings.state(db, look_further.MAKER, 'checks') or 0)
            named, waiting, room = findings.best(db, look_further.MAKER, 'found'), findings.best(db, look_further.MAKER), findings.room(db, look_further.MAKER, timeutil.now())
        if named and checks < look_further.CHECKS:
            return self.look_further_think(lambda: self.look_further_check(named[0]), 'checked')
        if not waiting or not room:
            return None
        made = findings.show(self, waiting[0], f'{look_further.MAKER}:{waiting[0]}')
        if made:
            return 'shown'
        with self.store.connect() as db:
            stale = db.execute("SELECT 1 FROM findings WHERE id=? AND state='waiting'", (waiting[0],)).fetchone()
        return self.look_further_think(lambda: self.look_further_check(waiting[0]), 'checked') if stale else 'passed'

    def look_further_check(self, finding):
        out = finding_gate.passes(self, finding)
        if out['reason'] not in ('purse', 'waits', 'model', 'moved'):
            with self.store.connect() as db:
                db.execute('BEGIN IMMEDIATE')
                findings.set_state(db, look_further.MAKER, 'checks', int(findings.state(db, look_further.MAKER, 'checks') or 0) + 1)
