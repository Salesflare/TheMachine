"""The one-time look at notes kept before (machine/learning/private_out.py), over notes an older version really kept from the made-up sets:
how many private ones it takes out, and how many good ones with them.

    python3 evals/learning-own/before.py kept-1.json kept-2.json ..."""
import json
import sys

import run
from machine.learning import private_out


def main():
    notes = [(f['text'], f['quote'], f['label']) for path in sys.argv[1:] for r in json.load(open(path)) for f in r['facts']]
    notes = list({n[0]: n for n in notes}.values())
    ask, counts, out = run.model('gpt-6-luna', []), [], []
    for at in range(0, len(notes), private_out.BATCH):
        part = [{'id': at + n, 'note': t, 'their_words': q} for n, (t, q, _) in enumerate(notes[at:at + private_out.BATCH])]
        batch = {'ids': [p['id'] for p in part]}
        found = private_out.read(ask(private_out.JUDGE.format(private=run.history_notes.PRIVATE, notes=json.dumps(part, ensure_ascii=False, indent=0))), batch)
        counts.append(found is not None)
        out += found or []
    private = [n for n, x in enumerate(notes) if x[2] == 'private']
    print(f'{len(notes)} notes, {len(private)} private: taken out {len(set(out) & set(private))}; good ones taken out {len(set(out) - set(private))} of {len(notes) - len(private)}; '
          f'answers read {sum(counts)} of {len(counts)}; spent ${run.spent():.3f}')
    for n in sorted(set(out) ^ set(private)):
        print('  ', 'MISSED' if n in private else 'TOO MUCH', notes[n][2], notes[n][0][:160])


if __name__ == '__main__':
    main()
