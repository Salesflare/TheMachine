"""A skill's one-call reads (machine/skills/reads.py) against the run that reads for itself, on held-out to-dos of a task the
Machine did three times before. Made-up Machine, throwaway stores; nothing is sent. README.md has the bar.

    OPENAI_BASE_URL=... OPENAI_API_KEY=... python3 evals/skill-reads/run.py --model <model> [--cap 1000000]

Each arm, for each held-out to-do, on a fresh copy of the same Machine: a learned skill for the task, and three earlier
to-dos of that task done through Do it: runs that opened it and made the same two searches (the filed agreement, the
renewal policy), recorded as the bridge records them (no model), saved as done, then Done. Then Do it on the held-out to-do: `without` (skill_reads off), `with` (on) and `control`
(`without` again: the noise between two identical runs). The run is evals/preparation-inline's: the job message
App.preparation_step builds, PREPARATION.md and the skill as the instructions, the assistant_signals tool in a loop
through App.action with the host args the plugin adds. Without OpenClaw's own prompt and other tools, so its tokens are
a floor. Success is checked in code: the saved result gives that supplier's own notice period."""
import argparse
import contextlib
import datetime as dt
import importlib.util
import json
import os
import re
import sys
import tempfile
from pathlib import Path
from unittest.mock import patch

HERE = Path(__file__).resolve().parent
ROOT = HERE.parent.parent
sys.path.insert(0, str(ROOT))
from machine import timeutil  # noqa: E402 - from the repository root, above


def module(name, path):
    spec = importlib.util.spec_from_file_location(name, ROOT / path)
    found = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(found)
    return found


pi = module('preparation_inline_run', 'evals/preparation-inline/run.py')
rb = pi.rb
ARMS = ('without', 'with', 'control')
SKILL = ('Supplier renewals', 'Use for supplier contract renewal tasks: check the notice period and reply in time.',
         '## Steps\n1. Read the renewal notice.\n2. Find the signed agreement Procurement filed for that supplier: the '
         'notice period and price.\n3. Check the supplier renewal policy.\n4. Work out whether written notice can still be given in time.\n5. Draft a short reply to '
         'the supplier.\n\n## Done when\nThe result gives the notice period, the last day to give notice and a draft.')


def seed(A, machine, folder):
    """The Machine, its skill and its three earlier to-dos of the task, each done through the real path (Do it, a run
    that opened the skill and made the same two searches, its result saved as done, then Done)."""
    from machine.skills import core as skills
    app, ids, _ = rb.seed(A, {**machine, 'todos': []}, folder, batch=True)
    for account in app.config['accounts']:
        account['transport'] = 'gog'  # a mailbox that can hold a draft (next_actions.mail_account)
    app.config.update(prepare_ahead=False, database=str(Path(folder) / 'events.sqlite'), openclaw_state=str(Path(folder) / 'none.sqlite'))
    app.store.config = app.config
    app.store.accounts = app.config['accounts']
    app.skills = skills.Skills(app.store.connect, Path(folder))
    with patch.object(skills, 'now', timeutil.now):  # learned on the Machine's clock, before the runs
        skill = app.skills.learn(*SKILL)
    cards = {}
    with app.store.connect() as db:
        slug = db.execute('SELECT slug FROM skills WHERE id=?', (skill,)).fetchone()[0]
        for todo in machine['todos']:  # the organization each to-do is about, a Graph node, as the review names it
            db.execute("INSERT OR IGNORE INTO graph_nodes(id,kind,name,strength,last_at,signals,info) VALUES(?,'org',?,1,?,1,'{}')",
                       (domain_of(todo, 'org:'), todo['org'], machine['now']))
    for todo in machine['todos']:
        cards[todo['key']] = app.store.suggest('eval:' + todo['key'], todo['title'], todo['body'], [ids[k] for k in todo['evidence']],
                                               'digest', '08:30', work=True, org=domain_of(todo, 'org:'))['id']
    for todo in (t for t in machine['todos'] if t['history']):
        sid = cards[todo['key']]
        app.store.decide(sid, 'accept', '', 'eval-history-' + todo['key'], 'dashboard')
        job = start(app)['job_id']
        steps = [('read', {'path': str(Path(folder) / 'skills' / skills.FOLDER / slug / 'SKILL.md')}),
                 ('assistant_signals', {'action': 'events', 'args': {'account_ids': ['work'], 'query': domain_of(todo) + ' agreement', 'kinds': ['gmail.message'], 'limit': 5}}),
                 ('assistant_signals', {'action': 'events', 'args': {'account_ids': ['work'], 'query': 'supplier renewal policy', 'limit': 3}})]
        for n, (name, params) in enumerate(steps):
            call = {'job_id': job, 'call_id': f'c{n}', 'tool': name}
            app.action('preparation_tool_intent', {**call, 'params': params})
            result = pi.tool(app, job, 'events', dict(params['args'])) if name == 'assistant_signals' else {'content': SKILL[2]}
            app.action('preparation_tool_result', {**call, 'result': result})
        pi.tool(app, job, 'prepare', {'suggestion_id': sid, 'job_id': job, 'outcome': 'done',
                                      'body': f"Gave notice in time: {todo['notice']} days before renewal."})
        app.store.decide(sid, 'complete', '', 'eval-done-' + todo['key'], 'dashboard')
    return app, cards, slug


def start(app):
    """Do it's start for the accepted to-do, admitted as preparation_gateway admits it: the start kept with what it
    holds as read (preparation_state.same_start), its inlined messages read in this run. The request, or None."""
    from machine.runs import preparation_state
    sent = []

    def admit(request):
        with app.store.connect() as db:
            preparation_state.same_start(db, request, timeutil.now())
        app.run_reads.mark(request['job_id'], request.get('_inline_reads') or ())
        sent.append(dict(request))
        return {'status': 'admitted'}
    app.preparation_step(admit)
    return next((r for r in sent if r.get('message')), None)


def domain_of(todo, prefix=''):
    return prefix + todo['org'].split()[0].lower() + '.example'


def run_one(A, preparation, machine, todo, arm, base, key, model, effort, spend):
    with tempfile.TemporaryDirectory() as folder:
        app, cards, slug = seed(A, machine, folder)
        app.config['skill_reads'] = arm == 'with'
        sid = cards[todo['key']]
        app.store.decide(sid, 'accept', '', 'eval-doit-' + todo['key'], 'dashboard')
        request = start(app)
        if not request:
            return {'error': 'no start'}
        offered = 'One-call reads' in request['message']
        turns, calls, seconds, saved = pi.agent_run(app, request, machine, base, key, model, effort, spend, arm + ':' + todo['key'])
        asked = saved.pop('asked')
        text = json.dumps({k: saved.get(k) for k in ('outcome', 'body', 'next_actions', 'needs', 'reason', 'questions')}, ensure_ascii=False)
        right = bool(saved.get('action')) and bool(re.search(rf"\b{todo['notice']}[- ]?(?:calendar[- ])?days?\b", text, re.I))
        used = sum(1 for name, args in asked if name == 'events' and args.get('skill_reads'))
        return {'turns': turns, 'calls': calls, 'seconds': seconds, 'offered': offered, 'used': used, 'right': right,
                'saved': bool(saved.get('action')), 'outcome': saved.get('outcome'), 'asked': asked}


def main():
    p = argparse.ArgumentParser()
    p.add_argument('--model', required=True)
    p.add_argument('--effort', default='low')
    p.add_argument('--cap', type=int, default=1_000_000)
    p.add_argument('--todos', type=int, default=0, help='at most this many held-out to-dos (0: all)')
    p.add_argument('--out', default='')
    p.add_argument('--max-load', type=float, default=6.0)
    p.add_argument('--min-free', type=float, default=3.0)
    a = p.parse_args()
    folder = HERE / 'held-out'
    if not rb.frozen_ok(folder):
        sys.exit('held-out set differs from FROZEN')
    base, key = os.environ['OPENAI_BASE_URL'].rstrip('/'), os.environ['OPENAI_API_KEY']
    A, preparation = pi.load()
    from seams import patch_everywhere
    machine = json.loads((folder / 'm1.json').read_text())
    skill_text = f'\n\n## Skills\n### {SKILL[0]}\n{SKILL[1]}\n\n{SKILL[2]}'
    shared = pi.instructions
    pi.instructions = lambda m: shared(m) + skill_text  # OpenClaw lists the skill; the run follows it in every arm
    work = [t for t in machine['todos'] if not t['history']]
    work = work[:a.todos] if a.todos else work
    spend, rows, per = rb.Spend(a.cap), [], []
    clock = dt.datetime.fromisoformat(machine['now']).astimezone(dt.timezone.utc).isoformat()
    for todo in work:
        if per and spend.total() + max(per) > a.cap:
            print(f'cap: stopped at {spend.total()} tokens after {len(rows)} to-dos', flush=True)
            break
        pi.ready(a.max_load, a.min_free)
        before = spend.total()
        with patch_everywhere(A, 'now', return_value=clock):
            got = {arm: run_one(A, preparation, machine, todo, arm, base, key, a.model, a.effort, spend) for arm in ARMS}
        per.append(spend.total() - before)
        rows.append({'todo': todo['key'], 'got': got, 'tokens': {arm: spend.by.get(arm + ':' + todo['key'], {}) for arm in ARMS}})
        print(f"{todo['key']}: {per[-1]} tokens; " + '; '.join(
            f"{arm} offered={got[arm].get('offered')} used={got[arm].get('used')} right={got[arm].get('right')} turns={got[arm].get('turns')} "
            f"calls={','.join(got[arm].get('calls') or [])}" for arm in ARMS), flush=True)
        if a.out:
            Path(a.out).write_text(json.dumps({'rows': rows, 'spend': spend.by}, indent=1, default=str))
    report = {}
    for arm in ARMS:
        runs, use, n = [r['got'][arm] for r in rows], [r['tokens'][arm] for r in rows], max(1, len(rows))
        report[arm] = {'todos': len(runs), 'right': sum(1 for r in runs if r.get('right')), 'saved': sum(1 for r in runs if r.get('saved')),
                       'offered': sum(1 for r in runs if r.get('offered')), 'used': sum(1 for r in runs if r.get('used')),
                       'turns': sum(r.get('turns', 0) for r in runs) / n, 'tool_calls': sum(len(r.get('calls') or []) for r in runs) / n,
                       'input': sum(u.get('input', 0) for u in use) / n, 'cached': sum(u.get('cached', 0) for u in use) / n,
                       'output': sum(u.get('output', 0) for u in use) / n, 'seconds': sum(r.get('seconds', 0) for r in runs) / n}
    report['spend'] = {'total': spend.total()}
    print(json.dumps(report, indent=1))
    if a.out:
        Path(a.out).write_text(json.dumps({'rows': rows, 'report': report, 'spend': spend.by}, indent=1, default=str))


if __name__ == '__main__':
    with contextlib.suppress(KeyboardInterrupt):
        main()
