"""Structured output eval: does Claude Code's structured output (--json-schema) answer a background check as well as
the prompt alone, with fewer turns? The turn is the app's own: the result check's prompt and schema
(machine/prompts/result_check.py), asked through model_reply.ask and claude_print.run, the route a Claude sign-in's
background turns take, with Claude Code's `--json-schema` added in the `schema` arm (main has no schema on any route:
OpenClaw 2026.11.10's one-shot turn takes none). Made-up cases (cases.json, frozen before the first run); nothing is read from the web or sent.

    python3 evals/structured-output/run.py --model sonnet --arms prompt prompt-again schema --out results.json

Arms: `prompt` is main's way (the JSON asked for in the prompt, asked once more when it can't be read), `prompt-again`
the same once more (the identical-arms control: how much two runs of one arm differ by chance), `schema` the change.
Counted per arm: turns, replies that couldn't be read at first, checks left without an answer, verdicts as wanted, the
verdict agreeing with `prompt`'s, tokens (in: fresh + cache written + cache read; out) and seconds per check. README.md
has the results."""
import argparse
import concurrent.futures
import importlib.util
import json
import subprocess
import sys
import time
from pathlib import Path

HERE = Path(__file__).resolve().parent
ROOT = HERE.parent.parent
sys.path.insert(0, str(ROOT))


def main():
    p = argparse.ArgumentParser()
    p.add_argument('--model', default='sonnet')
    p.add_argument('--arms', nargs='+', default=['prompt', 'prompt-again', 'schema'])
    p.add_argument('--cases', default='cases.json')
    p.add_argument('--jobs', type=int, default=3)
    p.add_argument('--claude', default='claude')
    p.add_argument('--out')
    a = p.parse_args()
    from machine.models import claude_print
    from machine import model_reply
    from machine.prompts.result_check import STATES, result_check_prompt, verdict
    schema = {'type': 'object', 'properties': {'state': {'type': 'string', 'enum': list(STATES)},
                                               **{k: {'type': 'string'} for k in ('checked', 'shows', 'agreed', 'difference', 'owner_owes')}},
              'required': ['state']}
    spec = importlib.util.spec_from_file_location('result_eval', ROOT / 'evals' / 'result-checks' / 'run.py')
    result_eval = importlib.util.module_from_spec(spec)  # its thread() and outcome()
    spec.loader.exec_module(result_eval)
    cases = json.loads((HERE / a.cases).read_text(encoding='utf-8'))

    def one(arm, case):
        used, turns = [], []

        def call(args, **kw):  # Claude Code itself, its usage noted; in the schema arm its structured output is the reply
            if arm == 'schema':
                args = [*args, '--json-schema', json.dumps(schema)]
            result = subprocess.run(args, **kw)
            try:
                data = json.loads(result.stdout or '{}')
            except ValueError:
                data = {}
            usage = data.get('usage') or {}
            if arm == 'schema' and isinstance(data.get('structured_output'), dict):
                result.stdout = json.dumps({**data, 'result': json.dumps(data['structured_output'])})
            used.append((usage.get('input_tokens', 0) + usage.get('cache_creation_input_tokens', 0) + usage.get('cache_read_input_tokens', 0),
                         usage.get('output_tokens', 0)))
            return result

        def turn(text):
            turns.append(text)
            return claude_print.run({'claude': a.claude}, text, 'claude-cli/' + a.model, None, 180, call)
        job = {**case, 'thread': result_eval.thread(case), 'promises': case.get('promises') or []}
        start, answer, error = time.monotonic(), None, ''
        try:
            answer = model_reply.ask(turn, result_check_prompt(job), model_reply.read)
        except model_reply.Unreadable:
            error = 'unreadable'
        except (claude_print.Failed, subprocess.TimeoutExpired) as failure:
            error = type(failure).__name__
        found = verdict(answer, job) if answer is not None else None
        return {'arm': arm, 'id': case['id'], 'set': case['set'], 'want': case['want'], 'turns': len(turns), 'error': error,
                'did': result_eval.outcome(case, found) if found else None, 'state': found and found['state'],
                'tokens': [sum(u[0] for u in used), sum(u[1] for u in used)], 'seconds': round(time.monotonic() - start, 1)}

    jobs = [(arm, c) for c in cases for arm in a.arms]
    with concurrent.futures.ThreadPoolExecutor(a.jobs) as pool:
        results = list(pool.map(lambda x: one(*x), jobs))
    first = {r['id']: r['did'] for r in results if r['arm'] == a.arms[0]}
    print('| arm | checks | turns | unreadable at first | no answer | as wanted | agrees with ' + a.arms[0] + ' | tokens in / out per check | s per check |')
    print('|---|---|---|---|---|---|---|---|---|')
    for arm in a.arms:
        rows = [r for r in results if r['arm'] == arm]
        n = max(len(rows), 1)
        print(f"| {arm} | {len(rows)} | {sum(r['turns'] for r in rows)} | {sum(r['turns'] > 1 for r in rows)} | "
              f"{sum(bool(r['error']) for r in rows)} | {sum(r['did'] == r['want'] for r in rows)} | "
              f"{sum(r['did'] == first.get(r['id']) for r in rows)} | {sum(r['tokens'][0] for r in rows) / n:.0f} / "
              f"{sum(r['tokens'][1] for r in rows) / n:.0f} | {sum(r['seconds'] for r in rows) / n:.1f} |")
    print('tokens in all:', sum(sum(r['tokens']) for r in results))
    if a.out:
        Path(a.out).write_text(json.dumps(results, indent=1, ensure_ascii=False), encoding='utf-8')


if __name__ == '__main__':
    main()
