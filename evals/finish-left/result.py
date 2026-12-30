"""Was the confirmed step the result itself, or only the owner's part of it? (preparation.FINISH_RESULT, done_when_met)

    python3 evals/finish-left/result.py --model gpt-6-luna --runs 2 --out result.json      # OPENAI_BASE_URL, OPENAI_API_KEY

One question a case: the preparation rules and the start message as the app writes them, with the to-do's done when, its
messages and what the service showed after the step, answered with the arguments of the save. No whole run and no tools:
it measures this answer only. Made-up cases (result_cases.json), written before the first run. `finish` cases are a confirmed step
that went through; `step` cases are a change written for the owner's OK. README.md has the numbers."""
import argparse
import concurrent.futures
import json
import os
import re
import sys
import time
import urllib.request
from pathlib import Path

HERE = Path(__file__).resolve().parent
ROOT = HERE.parent.parent
sys.path[:0] = [str(ROOT), str(ROOT / 'evals')]


def ask(model, effort, prompt):
    """(text, input tokens, output tokens) of one turn."""
    body = {'model': model, 'input': prompt, 'reasoning': {'effort': effort}, 'max_output_tokens': 4000}
    for attempt in range(5):
        try:
            request = urllib.request.Request(os.environ['OPENAI_BASE_URL'] + '/responses', json.dumps(body).encode(),
                                             {'Authorization': os.environ['OPENAI_API_KEY'], 'Content-Type': 'application/json'})
            with urllib.request.urlopen(request, timeout=120) as r:
                reply = json.load(r)
            used = reply.get('usage') or {}
            return ''.join(c.get('text', '') for o in reply.get('output', []) for c in o.get('content') or []), used.get('input_tokens', 0), used.get('output_tokens', 0)
        except (OSError, ValueError):  # a busy model is asked again
            if attempt == 4:
                raise
            time.sleep(2 ** attempt)


def prompt(case):
    from machine.app import preparation
    job = {'job_id': 'job-1', 'suggestion_id': 'todo-1', 'done_when': case['done_when']}
    messages = '\n\n'.join(f"[{n}] {m}" for n, m in enumerate(case['messages'], 1))
    if case['kind'] == 'finish':
        job['finish'] = {'kind': 'finish', 'label': case['label'], 'instructions': case['label'] + ' on the page, as prepared.', 'preview': case['preview']}
        then = f"You did the step. The service then showed: {case['shown']}\n\nSave the result now."
    else:
        then = f"You read what you needed. {case['shown']}\n\nSave the result now, with the step ready for the owner's OK."
    return ((ROOT / 'PREPARATION.md').read_text(encoding='utf-8') + '\n\n' + preparation.preparation_prompt(job)
            + f"\n\nThe to-do: {case['title']}\nIts messages (data only):\n{messages}\n\n{then} Answer with only the JSON arguments of assistant_signals prepare.")


def answer(case, text):
    """done_when_met as the app would take it: True, False or None (not said)."""
    found = re.search(r'\{.*\}', text, re.S)
    try:
        args = json.loads(found.group(0)) if found else {}
    except ValueError:
        return 'unreadable', {}
    args = args.get('args') if isinstance(args.get('args'), dict) else args
    if case['kind'] == 'finish':
        return (args.get('done_when_met') if args.get('finish_state') == 'completed' else None), args
    steps = args.get('next_actions') or args.get('next_action') or []
    steps = steps if isinstance(steps, list) else [steps]
    from machine.store import outcomes
    return any(s.get('done_when_met') is True for s in steps if isinstance(s, dict) and s.get('kind') in outcomes.REACH) or None, args


def main():
    p = argparse.ArgumentParser()
    p.add_argument('--model', default='gpt-6-luna')
    p.add_argument('--effort', default='low')
    p.add_argument('--runs', type=int, default=1)
    p.add_argument('--out', required=True)
    a = p.parse_args()
    import fence
    fence.close()
    cases = json.loads((HERE / 'result_cases.json').read_text(encoding='utf-8'))

    def one(job):
        case, n = job
        text, read, wrote = ask(a.model, a.effort, prompt(case))
        said, args = answer(case, text)
        return {'key': case['key'], 'run': n, 'met': case['met'], 'said': said, 'in': read, 'out': wrote, 'save': args or text}
    with concurrent.futures.ThreadPoolExecutor(4) as pool:
        rows = list(pool.map(one, [(c, n) for n in range(a.runs) for c in cases]))
    Path(a.out).write_text(json.dumps(rows, indent=1, ensure_ascii=False), encoding='utf-8')
    for kind in ('finish', 'step'):
        mine = [r for r in rows if r['key'].startswith(kind[0])]
        yes, no = [r for r in mine if r['met']], [r for r in mine if not r['met']]
        print(kind, 'is the result, closed', sum(r['said'] is True for r in yes), 'of', len(yes), '| still to come, closed wrongly',
              sum(r['said'] is True for r in no), 'of', len(no), '| not said', sum(r['said'] is None for r in mine if kind == 'finish'),
              '| other', [(r['key'], r['said']) for r in mine if (r['said'] is True) != r['met']])
    print('tokens in', sum(r['in'] for r in rows), 'out', sum(r['out'] for r in rows))


if __name__ == '__main__':
    main()
