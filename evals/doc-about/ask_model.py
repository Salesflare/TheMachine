"""What a model would add to the rules (README.md): the same documents, eight to a question, scored with and beside the
rules. Only measured: the app asks no model about documents.

    OPENAI_BASE_URL=... OPENAI_API_KEY=... python3 evals/doc-about/ask_model.py [--set held|tune] [--model gpt-6-luna]"""
import argparse
import collections
import concurrent.futures
import json
import os

import run
import make_set

PROMPT = '''Below are the people, organizations and projects somebody knows, then eight of their documents.
For each document: which of them is it about? About means its owner would look for it on that page. Naming somebody in
passing, a list, a daily note, a template or a web page is about nobody. Two people can have one name: only the one the
document's own words point to. When you are not sure, leave it out. A project may be described without its name: only
when what it is about can be no other project here.

{records}

{docs}

Answer with JSON: {{"d1": ["id", ...], "d2": [], ...}}'''


def main():
    p = argparse.ArgumentParser()
    p.add_argument('--set', default='held', choices=('tune', 'held'))
    p.add_argument('--model', default='gpt-6-luna')
    a = p.parse_args()
    base, key, counts = os.environ['OPENAI_BASE_URL'], os.environ['OPENAI_API_KEY'], {'in': 0, 'out': 0}
    known, docs = make_set.WORLDS[a.set], run.written(a.set)
    names = run.names(known)
    records = '\n'.join(f'{i}: {kind} {name}' + (f" ({known[m['org']][1]})" if m.get('org') else '') + (f" ({m['what']})" if m.get('what') else '')
                        + (f" <{m['emails'][0]}>" if m.get('emails') else '') for i, (kind, name, m) in known.items())

    def eight(at):
        part = docs[at:at + 8]
        text = '\n\n'.join(f"d{n + 1}. folder: {d['folder'] or '(none)'}; title: {d['title']}\n{d['text'][:1500]}" for n, d in enumerate(part))
        said = make_set.ask(base, key, a.model, PROMPT.format(records=records, docs=text), counts)
        return [{i for i in said.get(f'd{n + 1}') or () if i in known} for n in range(len(part))]

    with concurrent.futures.ThreadPoolExecutor(4) as pool:
        found = [s for part in pool.map(eight, range(0, len(docs), 8)) for s in part]
    totals, unnamed = collections.defaultdict(lambda: [0, 0, 0]), [0, 0, 0]
    for d, said in zip(docs, found):
        ruled = set(run.about_rules.judge(names, d['title'], d['text'], d['folder']))
        for label, got in (('rules', ruled), ('model alone', said), ('added by the model', said - ruled), ('both together', said | ruled)):
            score = (len(got & d['about']), len(got - d['about'] - d['either']), len(d['about'] - got))
            totals[label] = [x + y for x, y in zip(totals[label], score)]
            if label == 'added by the model' and d['case'] == 'project, no name':
                unnamed = [x + y for x, y in zip(unnamed, score)]
    for label, (right, wrong, missed) in [*totals.items(), ('added, project never named', unnamed)]:
        print(f'{label:28} right {right:3}  wrong {wrong:3}  missed {missed:3}  precision {right / max(1, right + wrong):.1%} (at least {run.lowest(right, right + wrong):.1%})')
    price = {'gpt-6.1-terra': (1.0, 5.0), 'gpt-6-luna': (.1, .5)}[a.model]
    print(f"tokens for 1,000 documents: {counts['in'] * 1000 // len(docs)} in, {counts['out'] * 1000 // len(docs)} out; "
          f"this run {counts} ${counts['in'] * price[0] / 1e6 + counts['out'] * price[1] / 1e6:.3f}")


if __name__ == '__main__':
    main()
