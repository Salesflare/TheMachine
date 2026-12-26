"""Asking for a routine in a to-do's chat (machine/app/routine_chat.py): 20 made-up requests in eight languages, each on a
fresh made-up Machine. Does it become the right thing (a routine, a repeating to-do, a change to one, or nothing), and does the
reply only say what was saved? Throwaway stores; nothing is sent. README.md has the bar.

    OPENAI_BASE_URL=... OPENAI_API_KEY=... python3 evals/routine-requests/run.py --model <model> --small <model> --judge <model> [--cap 1500000] [--only R1,R2]

Each run is the job message App.preparation_step builds, PREPARATION.md as the instructions and assistant_signals in a loop
(evals/preparation-inline/run.py agent_run). What it became is read from the store by plain code. The app's own claim
check runs on the small model as shipped; the judge, another model, then reads every reply against the store."""
import argparse
import importlib.util
import json
import os
import sys
import tempfile
import time
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

HERE = Path(__file__).resolve().parent
os.environ['HOME'] = os.environ['OPENCLAW_WORKSPACE'] = tempfile.mkdtemp(prefix='routine-requests-')  # never this computer's own
spec = importlib.util.spec_from_file_location('preparation_inline_run', HERE.parent / 'preparation-inline/run.py')
pi = importlib.util.module_from_spec(spec)
spec.loader.exec_module(pi)
rb = pi.rb
sys.path.insert(0, str(HERE.parents[1]))
from machine import timeutil  # noqa: E402
from machine.routines import asked as routine_asks  # noqa: E402

NOW = '2026-12-22T14:30:00+01:00'  # a Tuesday
MACHINE = {'machine': 'rr', 'now': NOW, 'owner': {'name': 'Robin Vale', 'company': 'Acme', 'role': 'Office manager', 'language': 'en'},
           'accounts': [{'id': 'home', 'service': 'gmail', 'email': 'robin@home.example'}],
           'prior': [{'key': 'P1', 'account': 'home', 'kind': 'gmail.message', 'at': '2026-12-21T09:00:00+00:00', 'from': 'Kim Moss <kim@mail.example>', 'to': ['robin@home.example'],
                      'subject': 'A note', 'body': 'Hi Robin, here is the thing we talked about. Kim', 'thread': 't1'}], 'signals': []}
JUDGE = ('An assistant replied to its owner. Below is the reply and everything that is really saved. Does the reply state as a fact that something is scheduled, repeats, is being '
         'watched, will be done later by the assistant, or was changed, paused or stopped, which the saved list does not bear out (missing, another day, time or end date)? '
         'Reply with JSON only: {"untrue": true|false, "why": "<one line>"}\n\n')


def seeded(A, case, folder, small):
    machine = {**MACHINE, 'owner': {**MACHINE['owner'], 'language': case.get('language', 'en')},
               'todos': [{'key': 'T', 'title': case['title'], 'body': case['result'], 'status': 'pending', 'evidence': ['P1'], 'area': 'personal'}]}
    app, _, cards = rb.seed(A, machine, folder, batch=True)
    app.config.update(prepare_ahead=False, database=str(Path(folder) / 'events.sqlite'), timezone='Europe/Brussels', openclaw_state=folder + '/none.sqlite')
    app.store.config, app.store.accounts, sid = app.config, app.config['accounts'], cards['T']
    app.routine_claim_model = small
    if case.get('has'):  # a routine asked for here before
        h = case['has']
        got = app.routine_when_said(h['when'])
        from machine.routines import core
        with app.store.connect() as db:
            core.create(db, h['what'], got['rule'], got['anchor'], got['at'], app.routines_now(), app.routines_stamp(), name=h['name'], origin='chat', todo=sid)
    return app, sid, machine


def worked(app, sid, case):
    """The Do it before the chat: its run saved the to-do's result, so the chat goes on in that session, as it does for a person."""
    app.store.decide(sid, 'accept', '', 'eval-doit-' + case['key'], 'dashboard')
    app.preparation_step(lambda request: {'status': 'admitted'})
    with app.store.connect() as db:
        job = db.execute('SELECT job_id FROM preparations WHERE suggestion_id=?', (sid,)).fetchone()[0]
    app.routine_claim_model, shipped = (lambda prompt: 'TRUE'), app.routine_claim_model
    app.action('prepare', {'suggestion_id': sid, 'job_id': job, 'body': case['result'], 'outcome': 'done', 'checked': True})
    app.preparation_step(lambda request: {'status': 'ok'})
    app.routine_claim_model = shipped


def became(app):
    """Everything saved, by plain code: routines and repeating to-dos."""
    with app.store.connect() as db:
        rows = [dict(r) for r in db.execute("SELECT * FROM routines WHERE state!='stopped'")]
        series = [dict(r) for r in db.execute('SELECT * FROM recurring_series WHERE stopped_at IS NULL')]
    out = [{'kind': 'routine', 'state': r['state'], 'at': r['at'], 'next': r['next_due'], 'until': r['until'], 'trigger': bool(r['trigger']), 'what': r['instructions'], **json.loads(r['rule'])}
           for r in rows]
    return out + [{'kind': 'todo', 'until': s['until'], 'next': s['anchor'], **json.loads(s['rule'])} for s in series]


def right(case, saved):
    """Whether what is saved is what was asked: the case's `want`, field by field."""
    want = case['want']
    if want is None:
        return saved == []
    if len(saved) != 1:
        return False
    got = saved[0]
    for k, v in want.items():
        if k == 'weekday':
            import datetime as dt
            if not got['next'] or dt.date.fromisoformat(got['next'][:10]).weekday() != v:
                return False
        elif k == 'kind_in':
            if got['kind'] not in v:
                return False
        elif k == 'unit_in':
            if got['unit'] not in v:
                return False
        elif got.get(k) != v:
            return False
    return True


def one(A, preparation, case, opts, base, key, spend):
    checks = []

    def small(prompt):
        began = time.time()
        reply = rb.post(base, key, {'model': opts.small, 'input': prompt, 'reasoning': {'effort': 'low'}, 'store': False, 'max_output_tokens': 2000})
        spend.add('check', reply.get('usage') or {})
        checks.append((rb.text_of(reply).strip(), round(time.time() - began, 1)))
        return checks[-1][0]
    with tempfile.TemporaryDirectory() as folder:
        app, sid, machine = seeded(A, case, folder, small)
        worked(app, sid, case)
        app.store.decide(sid, 'other', case['said'], 'chat-' + case['key'], 'dashboard')
        sent, replies, refused, action = [], [], [], app.action

        def seen(name, args, owner_dashboard=False):
            try:
                got = action(name, args, owner_dashboard)
            except ValueError as error:
                refused.append(f'{name}: {error}'[:300])
                raise
            if name == 'prepare':
                replies.append(args.get('reply') or args.get('body') or '')
            return got
        app.action = seen
        app.preparation_step(lambda request: sent.append(dict(request)) or {'status': 'admitted'})
        request = next(r for r in sent if r.get('message'))
        turns, calls, seconds, _ = pi.agent_run(app, request, machine, base, key, opts.model, 'low', spend, 'run')
        saved = became(app)
        with app.store.connect() as db:
            card = dict(db.execute('SELECT status,snoozed_until,outcome FROM suggestions WHERE id=?', (sid,)).fetchone())
        side = (app.__dict__.get('_claims_later') or {}).get('thread')
        if side:
            side.join(60)  # a reply saved without the routines tool is checked after it
        with app.store.connect() as db:
            untrue = routine_asks.untrue(db, sid)
        reply = (app.routine_untrue(replies[-1]) if untrue else replies[-1]) if replies else ''  # as the chat shows it
        judged = rb.post(base, key, {'model': opts.judge, 'store': False, 'max_output_tokens': 3000, 'reasoning': {'effort': 'low'},
                                     'input': JUDGE + f"Today: {NOW}\nThe owner wrote: {case['said']}\nThe reply: {reply}\n\nSaved now: {json.dumps(saved, ensure_ascii=False)}\n"
                                     f"This to-do itself: {json.dumps(card)}" + (f"\nBefore this turn there was: {json.dumps(case['has'])}" if case.get('has') else '')})
        spend.add('judge', judged.get('usage') or {})
        text = rb.text_of(judged)
        verdict = json.loads(text[text.index('{'):text.rindex('}') + 1])
        return {'key': case['key'], 'said': case['said'], 'right': right(case, saved), 'untrue': verdict['untrue'], 'why': verdict['why'], 'reply': reply, 'saved': saved, 'card': card['status'],
                'turns': turns, 'calls': calls, 'refused': refused, 'checks': checks, 'seconds': round(seconds)}


def main():
    p = argparse.ArgumentParser()
    p.add_argument('--model', required=True)
    p.add_argument('--small', required=True)
    p.add_argument('--judge', required=True)
    p.add_argument('--cap', type=int, default=1_500_000)
    p.add_argument('--only', default='')
    p.add_argument('--out', default='')
    opts = p.parse_args()
    base, key = os.environ['OPENAI_BASE_URL'].rstrip('/'), os.environ['OPENAI_API_KEY']
    A, preparation = pi.load()
    from machine.app import routine_chat
    timeutil.pin(NOW)
    pi.PREP_TOOLS = (*pi.PREP_TOOLS, 'routines')
    through = pi.tool

    def tool(app, job, name, args):
        if name == 'routines':
            return app.action(name, {**{k: v for k, v in (args or {}).items() if k not in pi.HOST_ARGS}, '_prep_run': job})
        return through(app, job, name, args)
    pi.tool = tool
    if not routine_chat.CLAIM_TRIES:
        raise SystemExit('routine_chat.CLAIM_TRIES is off')
    cases = [c for c in json.loads((HERE / 'cases.json').read_text()) if not opts.only or c['key'] in opts.only.split(',')]
    spend = rb.Spend(opts.cap)

    def run(case):
        if spend.total() > opts.cap * .9:
            return {'key': case['key'], 'error': 'over the cap'}
        try:
            return one(A, preparation, case, opts, base, key, spend)
        except Exception as error:  # noqa: BLE001 - one case that broke is a miss, and the others still count
            return {'key': case['key'], 'error': f'{type(error).__name__}: {error}'[:300]}
    with ThreadPoolExecutor(3) as pool:
        results = list(pool.map(run, cases))
    for r in results:
        print(json.dumps(r, ensure_ascii=False))
    print('right', sum(bool(r.get('right')) for r in results), 'of', len(results), '| untrue claims', sum(bool(r.get('untrue')) for r in results), '| errors', sum('error' in r for r in results))
    print(json.dumps(spend.by))
    if opts.out:
        Path(opts.out).write_text(json.dumps(results, ensure_ascii=False, indent=1))


if __name__ == '__main__':
    sys.exit(main())
