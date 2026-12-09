"""Rate two arms' results of run.py blind, and put them side by side.

    OPENAI_BASE_URL=... OPENAI_API_KEY=... python3 evals/notes-search/judge.py --model <model> A.json B.json

Each result (the draft or what the run asks the owner) goes to the judge alone, shuffled, without its arm: the to-do,
its messages, the fact a note holds (or none, for a control), and what the run made. It says whether the result uses
the fact and rates it 0 to 5. The table: per arm, notes hit rate (note to-dos whose result uses the fact), quality on
note to-dos and on controls, note searches on controls, and input tokens per run."""
import argparse
import json
import os
import random
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parent / 'review-batch'))
import run as rb  # noqa: E402  (evals/review-batch/run.py: post, text_of)

JUDGE = '''You check what an assistant did with a to-do for its owner. You get the to-do, its messages, a fact the owner
wrote down in their notes that the right answer needs and the whole note it is in (or null: nothing in their notes
matters here), and the result: a draft or what it did, or the questions it asks the owner instead. A detail from the
note is known, not made up. Answer with JSON only:
{"used_fact": true or false, "score": 0 to 5}
used_fact: the result follows the fact (says or acts on it; asking the owner something the fact already answers is not
using it). For a null fact, false.
score: how useful the result is to the owner. 5: right and ready to send or act on; 3: right direction but asks what it
could have known, or vague; 1: wrong or misleading (contradicts the fact, makes up a policy); 0: nothing useful.

'''


def judge_one(case, messages, note, result, base, key, model):
    page = {'todo': {'title': case['title'], 'body': case['body']}, 'messages': messages, 'fact': case.get('fact'),
            'note': note and {'title': note['title'], 'text': note['body']}, 'result': result}
    reply = rb.post(base, key, {'model': model, 'input': JUDGE + json.dumps(page, ensure_ascii=False, default=str),
                                'reasoning': {'effort': 'low'}, 'max_output_tokens': 3000})
    text = rb.text_of(reply)
    got = json.loads(text[text.find('{'):text.rfind('}') + 1])
    return bool(got.get('used_fact')), float(got.get('score', 0)), (reply.get('usage') or {}).get('input_tokens', 0)


def main():
    p = argparse.ArgumentParser()
    p.add_argument('--model', required=True)
    p.add_argument('--out', default='')
    p.add_argument('arms', nargs='+')
    a = p.parse_args()
    machine = json.loads((HERE / 'cases.json').read_text())
    cases = {t['key']: t for t in machine['todos']}
    mail = {m['key']: m for m in machine['mail']}
    notes = {n['key']: n for n in machine['notes'] + machine['live']}
    base, key = os.environ['OPENAI_BASE_URL'].rstrip('/'), os.environ['OPENAI_API_KEY']
    jobs = [(arm, row) for arm in a.arms for row in json.loads(Path(arm).read_text())['rows']]
    random.Random(7).shuffle(jobs)
    for arm, row in jobs:
        case = cases[row['todo']]
        messages = [{'from': mail[k].get('from'), 'subject': mail[k].get('subject'), 'body': mail[k]['body'][:1500]} for k in case['evidence'] if k in mail]
        note = notes.get(case['key_note'])
        row['used_fact'], row['score'], _ = judge_one(case, messages, note, row.get('result'), base, key, a.model)
    table = []
    for arm in a.arms:
        rows = [r for of, r in jobs if of == arm]
        notes = [r for r in rows if cases[r['todo']]['key_note']]
        controls = [r for r in rows if not cases[r['todo']]['key_note']]
        mean = lambda xs: round(sum(xs) / len(xs), 2) if xs else None  # noqa: E731
        table.append({'arm': Path(arm).stem, 'runs': len(rows),
                      'hit_rate': f"{sum(r['used_fact'] for r in notes)}/{len(notes)}",
                      'searched_on_notes': f"{sum(1 for r in notes if r.get('note_searches'))}/{len(notes)}",
                      'quality_notes': mean([r['score'] for r in notes]), 'quality_controls': mean([r['score'] for r in controls]),
                      'searched_on_controls': f"{sum(1 for r in controls if r.get('note_searches'))}/{len(controls)}",
                      'input_tokens_per_run': int(mean([(r.get('tokens') or {}).get('input', 0) for r in rows]) or 0),
                      'per_todo': {r['todo']: [r['used_fact'], r['score'], r.get('note_searches')] for r in rows}})
    print(json.dumps(table, indent=1))
    if a.out:
        Path(a.out).write_text(json.dumps(table, indent=1))


if __name__ == '__main__':
    main()
