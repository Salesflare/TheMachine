"""The look back's part of the App (machine/routines/look_further.py) and what the gate needs of it (machine/routines/finding_gate.py).
A mixin of App (machine/main.py, APP_MIXINS)."""
import json
import time
import uuid

import models
from machine import abilities, kinds
from machine.app.promise_checks import activity_since
from machine.routines import finding_run
from machine.sources.calendar import company_domains
from machine.store import events as event_store, findings
from machine.work_or_personal import account_side


class FindingsApp:
    ACTIONS = {}

    def look_further_step(self):
        """Its turn, about every ten minutes while `look_further` is on (machine/routines/finding_steps.py)."""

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

    def finding_since(self, db, event_ids, **more):
        """What came after a finding's messages, in their conversations and any other with the same people, older mail included."""
        teammates = {x['email']: x['name'] for x in self.teammate_addresses()}
        return activity_since(db, event_ids, self.store.owner_user_ids, teammates, company_domains(self.config), history=True, **more)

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
