"""A to-do's run with its short messages in the job message (prep_reads.inline_block) against the run that reads them
itself, on the review-batch held-out set (made-up Machines). Throwaway stores; nothing is sent. README.md has the bar.

    OPENAI_BASE_URL=... OPENAI_API_KEY=... python3 evals/preparation-inline/run.py --model <model> --judge <model> [--cap 1000000]

Arms, each on a fresh copy of the same seeded Machine, Do it on each open to-do: `before` (the inline block off),
`after` (as shipped) and `control` (`before` again: the noise between two identical runs). Each run is the job message
App.preparation_step builds, PREPARATION.md as the instructions and the assistant_signals tool in a loop, each call
through App.action with the host args the plugin adds. Without OpenClaw's system prompt and other tools, so its tokens
are a floor. A judge rates each to-do's three results blind, in shuffled order."""
import argparse
import contextlib
import datetime as dt
import importlib.util
import json
import os
import random
import sys
import tempfile
import time
from pathlib import Path
from unittest.mock import patch

HERE = Path(__file__).resolve().parent
ROOT = HERE.parent.parent
spec = importlib.util.spec_from_file_location('review_batch_run', ROOT / 'evals/review-batch/run.py')
rb = importlib.util.module_from_spec(spec)
spec.loader.exec_module(rb)

# What a to-do's run calls here (openclaw-plugin/index.ts TOOL_ACTIONS, the ones that work offline), and the host args
PREP_TOOLS = ('status', 'events', 'related', 'read_around', 'filter_messages', 'graph', 'prepare', 'preparation_blocked',
              'preparation_history', 'remember_fact')
HOST_ARGS = ('_review_session', '_review_run', '_profile_session', '_skills_session', '_notes_session', '_routine_session', '_owner_chat',
             '_prep_run', '_wait', '_held', '_session', '_run', '_released_ids', 'full')
STAMPED = ('remember_fact', 'graph')
TURNS = 16  # model turns of one run, at most
ARMS = ('before', 'after', 'control')
JUDGE = ('You rate an assistant\'s preparation of a to-do for its owner: the result it saved (outcome, body, the draft or next '
         'steps). For each to-do you get the owner, the to-do, the messages it came from, newer messages in its conversations, '
         'and several results labeled with letters, in random order. Rate each 0-5 for how useful and right it is for the owner '
         '(5: right outcome and a draft they would send as is; 0: wrong or nothing). Then say for each pair whether they '
         'come to the same outcome and substance (same: true/false). Reply with JSON only: {"<to-do key>": {"scores": '
         '{"A": n, ...}, "same": {"AB": true, ...}}, ...}\n\n')


def load():
    A = rb.load_app()
    from machine.app import preparation
    return A, preparation


def tool(app, job, name, args):
    """One assistant_signals call as the plugin makes it in a to-do's run: host args from the host, never the model."""
    from machine.runs import run_stamp
    if name not in PREP_TOOLS:
        raise ValueError('Not an action for this run')
    args = {k: v for k, v in (args or {}).items() if k not in HOST_ARGS}
    if name in ('events', 'related', 'read_around', 'filter_messages'):
        args['_prep_run'] = job
    if name == 'preparation_history':
        args['job_id'] = job
    if name in STAMPED:
        args.update(_session='agent:main:assistant-review-preparation-' + job, _run=job)
    with run_stamp.bound(args):
        return app.action(name, args)


def instructions(machine):
    owner = machine['owner']
    return ('## Preparation rules (tools/personal-assistant/PREPARATION.md)\n' + (ROOT / 'PREPARATION.md').read_text()
            + f"\n\n## About the owner (USER.md)\nName: {owner['name']}. Works at {owner['company']}. Language: {owner['language']}.")


def agent_run(app, request, machine, base, key, model, effort, spend, arm):
    """The run: its job message, the rules and the tool, until the model stops calling it. (turns, calls, seconds)."""
    plugin = (ROOT / 'openclaw-plugin' / 'index.ts').read_text()
    start = plugin.index("description: 'Read private account-scoped signals")
    description = plugin[start + len("description: '"):plugin.index("' +", start)]
    tools = [{'type': 'function', 'name': 'assistant_signals', 'description': description,
              'parameters': {'type': 'object', 'additionalProperties': True, 'required': ['action'],
                             'properties': {'action': {'type': 'string', 'enum': list(PREP_TOOLS)}, 'args': {'type': 'object', 'additionalProperties': True}}}}]
    items, calls, turns, started, saved = [{'role': 'user', 'content': request['message']}], [], 0, time.time(), {}
    asked_args = []
    for _ in range(TURNS):
        reply = rb.post(base, key, {'model': model, 'instructions': instructions(machine), 'input': items, 'tools': tools,
                                    'reasoning': {'effort': effort}, 'store': False, 'include': ['reasoning.encrypted_content'],
                                    'max_output_tokens': 16000})
        turns += 1
        spend.add(arm, reply.get('usage') or {})
        asked = [o for o in reply.get('output', []) if o.get('type') == 'function_call']
        items += [o for o in reply.get('output', []) if o.get('type') in ('reasoning', 'function_call', 'message')]
        if not asked:
            break
        for c in asked:
            try:
                given = json.loads(c.get('arguments') or '{}')
                name = given.get('action')
                args = given.get('args') if isinstance(given.get('args'), dict) else {k: v for k, v in given.items() if k != 'action'}
                calls.append(name)
                asked_args.append([name, {k: v for k, v in args.items() if k not in ('body', 'next_actions')}])
                out = json.dumps(tool(app, request['job_id'], name, args), default=str)
                if name in ('prepare', 'preparation_blocked'):  # what it saved last
                    saved = {'action': name, **{k: args.get(k) for k in ('outcome', 'body', 'next_actions', 'needs', 'waiting_on', 'reason', 'questions') if args.get(k)}}
            except Exception as error:  # noqa: BLE001 - the run sees the refusal, as through the plugin
                out = json.dumps({'error': str(error)[:500]})
            items.append({'type': 'function_call_output', 'call_id': c['call_id'], 'output': out})
    return turns, calls, time.time() - started, {**saved, 'asked': asked_args}


def run_one(A, preparation, machine, todo, arm, base, key, model, effort, spend):
    """One arm's Do it on one to-do, on a fresh copy of its Machine: what it saved and what it cost."""
    from machine.app import prep_reads
    with tempfile.TemporaryDirectory() as folder:
        app, ids, cards = rb.seed(A, machine, folder, batch=True)
        app.config.update(prepare_ahead=False, database=str(Path(folder) / 'events.sqlite'))
        app.store.config = app.config
        app.store.accounts = app.config['accounts']
        sid = cards[todo['key']]
        app.store.decide(sid, 'accept', '', 'eval-doit-' + todo['key'], 'dashboard')
        sent = []
        off = patch.object(prep_reads, 'inline_block', lambda *a, **k: ('', [])) if arm != 'after' else contextlib.nullcontext()
        with off:
            # admitted as preparation_gateway admits it: what the start holds is read in this run
            app.preparation_step(lambda request: sent.append(dict(request)) or app.run_reads.mark(request['job_id'], request.get('_inline_reads') or ())
                                 or {'status': 'admitted'})
        request = next((r for r in sent if r.get('message')), None)
        if not request:
            return {'error': 'no start'}
        inline = 'Read for you already' in request['message']
        turns, calls, seconds, saved = agent_run(app, request, machine, base, key, model, effort, spend, arm + ':' + todo['key'])
        with app.store.connect() as db:
            prep = db.execute('SELECT status FROM preparations WHERE suggestion_id=?', (sid,)).fetchone()
        asked = saved.pop('asked')
        saved = saved if saved.get('action') else None
        return {'turns': turns, 'calls': calls, 'asked': asked, 'seconds': seconds, 'inline': inline, 'message_chars': len(request['message']),
                'status': prep and prep['status'], 'result': saved or None}


def judge_page(machine, todo, results, base, key, model, spend):
    msgs = {m['key']: m for m in machine['prior'] + machine['signals']}
    threads = {msgs[k].get('thread') or msgs[k].get('chat') for k in todo['evidence']}
    newer = [m for m in machine['signals'] if (m.get('thread') or m.get('chat')) in threads]
    letters = list(results)
    random.Random(todo['key']).shuffle(letters)
    page = {'owner': machine['owner'], 'todo': {'key': todo['key'], 'title': todo['title'], 'body': todo['body']},
            'messages': [{k: msgs[e].get(k) for k in ('from', 'subject', 'at', 'body')} for e in todo['evidence']],
            'newer': [{k: m.get(k) for k in ('from', 'subject', 'at', 'body')} for m in newer],
            'results': {chr(65 + i): results[arm].get('result') or {'saved': 'nothing'} for i, arm in enumerate(letters)}}
    reply = rb.post(base, key, {'model': model, 'input': JUDGE + json.dumps({todo['key']: page}, ensure_ascii=False),
                                'reasoning': {'effort': 'medium'}, 'max_output_tokens': 4000})
    spend.add('judge', reply.get('usage') or {})
    text = rb.text_of(reply)
    found = json.loads(text[text.find('{'):text.rfind('}') + 1]).get(todo['key'], {})
    arm_of = {chr(65 + i): arm for i, arm in enumerate(letters)}
    scores = {arm_of[k]: v for k, v in (found.get('scores') or {}).items() if k in arm_of}
    same = {'/'.join(sorted((arm_of[p[0]], arm_of[p[1]]))): v for p, v in (found.get('same') or {}).items() if len(p) == 2 and p[0] in arm_of and p[1] in arm_of}
    return scores, same


def ready(max_load=6.0, min_free=3.0):
    """Load under max_load and min_free GB free, never 01:30-03:30 (the nightly setup timings)."""
    while True:
        now = dt.time(*time.localtime()[3:5])
        free = next(int(line.split()[1]) for line in open('/proc/meminfo') if line.startswith('MemAvailable')) / 1e6
        if os.getloadavg()[0] < max_load and free >= min_free and not (dt.time(1, 30) <= now < dt.time(3, 30)):
            return
        time.sleep(30)


def main():
    p = argparse.ArgumentParser()
    p.add_argument('--model', required=True)
    p.add_argument('--judge', required=True)
    p.add_argument('--effort', default='low')
    p.add_argument('--cap', type=int, default=1_000_000)
    p.add_argument('--todos', type=int, default=0, help='at most this many to-dos (0: all open ones)')
    p.add_argument('--out', default='')
    p.add_argument('--max-load', type=float, default=6.0, help='start a to-do only while the 1-minute load is under this')
    p.add_argument('--min-free', type=float, default=3.0, help='and at least this many GB are free')
    a = p.parse_args()
    folder = ROOT / 'evals/review-batch/held-out'
    if not rb.frozen_ok(folder):
        sys.exit('held-out set differs from FROZEN')
    base, key = os.environ['OPENAI_BASE_URL'].rstrip('/'), os.environ['OPENAI_API_KEY']
    A, preparation = load()
    from seams import patch_everywhere
    machines = [json.loads(f.read_text()) for f in sorted(folder.glob('*.json'))]
    work = [(m, t) for m in machines for t in m['todos'] if t['status'] == 'pending']
    random.Random(11).shuffle(work)
    work = work[:a.todos] if a.todos else work
    spend, rows, per = rb.Spend(a.cap), [], []
    for machine, todo in work:
        if per and spend.total() + max(per) > a.cap:
            print(f'cap: stopped at {spend.total()} tokens after {len(rows)} to-dos', flush=True)
            break
        ready(a.max_load, a.min_free)
        before = spend.total()
        clock = dt.datetime.fromisoformat(machine['now']).astimezone(dt.timezone.utc).isoformat()
        got = {}
        with patch_everywhere(A, 'now', return_value=clock):
            for arm in ARMS:
                got[arm] = run_one(A, preparation, machine, todo, arm, base, key, a.model, a.effort, spend)
        scores, same = judge_page(machine, todo, got, base, key, a.judge, spend)
        per.append(spend.total() - before)
        rows.append({'machine': machine['machine'], 'todo': todo['key'], 'got': got, 'scores': scores, 'same': same,
                     'tokens': {arm: spend.by.get(arm + ':' + todo['key'], {}) for arm in ARMS}})
        print(f"{machine['machine']} {todo['key']}: {per[-1]} tokens; " + '; '.join(
            f"{arm} inline={got[arm].get('inline')} turns={got[arm].get('turns')} calls={','.join(got[arm].get('calls') or [])} "
            f"{(got[arm].get('result') or {}).get('outcome')} score={scores.get(arm)} {got[arm].get('seconds', 0):.0f}s" for arm in ARMS)
            + f' same={same}', flush=True)
        if a.out:
            Path(a.out).write_text(json.dumps({'rows': rows, 'spend': spend.by}, indent=1, default=str))
    report = {}
    for arm in ARMS:
        runs = [r['got'][arm] for r in rows]
        use = [r['tokens'][arm] for r in rows]
        n = max(1, len(runs))
        reads = lambda r: sum(1 for c in r.get('calls') or [] if c in ('status', 'events'))
        report[arm] = {'todos': len(runs), 'inline': sum(1 for r in runs if r.get('inline')),
                       'score': sum(r['scores'].get(arm, 0) for r in rows) / n,
                       'turns': sum(r.get('turns', 0) for r in runs) / n, 'tool_calls': sum(len(r.get('calls') or []) for r in runs) / n,
                       'status_events_calls': sum(reads(r) for r in runs) / n,
                       'input': sum(u.get('input', 0) for u in use) / n, 'cached': sum(u.get('cached', 0) for u in use) / n,
                       'output': sum(u.get('output', 0) for u in use) / n, 'seconds': sum(r.get('seconds', 0) for r in runs) / n,
                       'saved': sum(1 for r in runs if r.get('result'))}
    pairs = {}
    for r in rows:
        for pair, v in r['same'].items():
            pairs.setdefault(pair, []).append(bool(v))
    report['same'] = {k: f'{sum(v)} of {len(v)}' for k, v in pairs.items()}
    report['outcome_same'] = {f'{x}/{y}': sum(1 for r in rows if (r['got'][x].get('result') or {}).get('outcome') == (r['got'][y].get('result') or {}).get('outcome'))
                              for x, y in (('after', 'before'), ('before', 'control'), ('after', 'control'))}
    report['spend'] = {'total': spend.total()}
    print(json.dumps(report, indent=1))
    if a.out:
        Path(a.out).write_text(json.dumps({'rows': rows, 'report': report, 'spend': spend.by}, indent=1, default=str))


if __name__ == '__main__':
    with contextlib.suppress(KeyboardInterrupt):
        main()
