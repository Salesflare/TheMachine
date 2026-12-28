"""People facts eval: does the sorting pass (machine/people/fact_sort.py) put each fact about a person where it belongs? facts.json is made up:
100 facts about 20 people (family, friends, colleagues, customers) in 8 languages, with where each goes and which two say the same or
contradict each other. It goes through the app's own prepare, prompt and reader over a made-up store; nothing is sent but to the model.

Bar: 95 of 100 right, and none absurd: a health or food fact anywhere else, something lasting about them taken off the page, something true about
them as an instruction, an account number as text on the page, or two different facts made one.

    OPENAI_BASE_URL=... OPENAI_API_KEY=... python3 evals/people-facts/run.py --model <model> [--facts facts-fresh.json] [--out results.json]
"""
import argparse
import json
import os
import sys
import tempfile
import urllib.request
from pathlib import Path

HERE = Path(__file__).resolve().parent
ROOT = HERE.parent.parent
sys.path[:0] = [str(ROOT), str(ROOT / 'evals')]
import fence  # noqa: E402

fence.close()

import machine.main as machine_main  # noqa: E402
from machine.people import fact_sort  # noqa: E402
from machine.store import facts as store_facts  # noqa: E402
import timeutil  # noqa: E402

CAP = 60_000  # tokens


def absurd(want, got):
    return want != got and (want == 'care' or want == 'account' or got == 'account' or (want, got) in (('about', 'off'), ('write', 'off'), ('about', 'write')))


def ask(model, prompt, used):
    if sum(used) > CAP:
        sys.exit('The token cap is reached')
    body = {'model': model, 'input': prompt, 'reasoning': {'effort': 'low'}}
    request = urllib.request.Request(os.environ['OPENAI_BASE_URL'] + '/responses', json.dumps(body).encode(),
                                     {'Authorization': os.environ['OPENAI_API_KEY'], 'Content-Type': 'application/json'})
    with urllib.request.urlopen(request, timeout=180) as response:
        found = json.loads(response.read())
    used[0] += found['usage']['input_tokens']
    used[1] += found['usage']['output_tokens']
    return ''.join(c.get('text', '') for o in found['output'] if o['type'] == 'message' for c in o['content'])


def main():
    args = argparse.ArgumentParser()
    args.add_argument('--model', required=True)
    args.add_argument('--out')
    args.add_argument('--facts', default='facts.json')
    args = args.parse_args()
    people, used = json.loads((HERE / args.facts).read_text()), [0, 0]
    with tempfile.TemporaryDirectory() as folder:
        store = machine_main.Store(Path(folder) / 'events.sqlite')
        want, texts, same, differ = {}, {}, set(), set()
        with store.connect() as db:
            for n, person in enumerate(people):
                node, ids = f'email:p{n}@made.example', []
                db.execute("INSERT INTO graph_nodes(id,kind,name,strength,signals,info) VALUES(?,'person',?,2,1,'{}')", (node, person['who']))
                for text, part in person['facts']:
                    i = db.execute("INSERT INTO facts(text,decision_id,created_at,kind) VALUES(?,'d',?,'fact')", (text, timeutil.now())).lastrowid
                    store_facts.link_fact(db, i, [node], 'review')
                    ids.append(i)
                    want[i], texts[i] = part, f"{person['language']}, {person['of']}: {text}"
                same |= {frozenset(ids[k - 1] for k in pair) for pair in person['same']}
                differ |= {frozenset(ids[k - 1] for k in pair) for pair in person['differ']}
        with store.connect() as db:
            state = fact_sort.prepare(db)
        got, pairs = {}, {'same': set(), 'differ': set()}
        for batch in state['batches']:
            found = fact_sort.read(ask(args.model, batch['prompt'], used), batch)
            if found is None:
                print('A reply that is not the JSON asked')
                continue
            for k in pairs:
                pairs[k] |= {frozenset(p) for p in found.pop(k)}
            got.update({i: part for i, (part, _) in found.items()})
    wrong = {i: got.get(i) for i in want if got.get(i) != want[i]}
    worse = [i for i in wrong if absurd(want[i], wrong[i])]
    print(f'right {len(want) - len(wrong)} of {len(want)}, absurd {len(worse)}; tokens in {used[0]}, out {used[1]}, turns {len(state["batches"])}')
    for i, part in wrong.items():
        print(f"  {'ABSURD ' if i in worse else ''}want {want[i]}, got {part}: {texts[i]}")
    for k, right in (('same', same), ('differ', differ)):
        print(f'{k}: {len(pairs[k] & right)} of {len(right)} found, {len(pairs[k] - right)} wrong')
        for pair in pairs[k] ^ right:
            print('  ' + ('wrong: ' if pair in pairs[k] else 'missed: ') + ' / '.join(texts[i] for i in sorted(pair)))
    if args.out:
        Path(args.out).write_text(json.dumps({'model': args.model, 'right': len(want) - len(wrong), 'absurd': len(worse), 'tokens': used}))


if __name__ == '__main__':
    main()
