"""Which records is a document about: the rules (machine/graph/about_rules.py) on the made-up set of corpus.py (README.md).

    python3 evals/doc-about/run.py [--set small|tune|held|work|check] [--split dev|held|all] [--quiet]

No model call, no database. Precision (of the links made, how many are right) comes first, with the lowest it may really
be (Wilson, 95%); then how many it finds. small: corpus.py; tune and held: written by a model
(make_set.py); work and check: notes in which who does a project's work is named again and again. A link is
neither right nor wrong when the second reader made it too, or when it is the own organization of a person or project
the document is about: an organization's page lists its people's documents anyway."""
import argparse
import collections
import json
import math
import sys
import time
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path[:0] = [str(HERE.parent.parent), str(HERE)]

import corpus  # noqa: E402
import make_set  # noqa: E402
from machine.graph import about_rules  # noqa: E402


def names(records):
    return about_rules.Names([about_rules.Record(i, kind, name, tuple(m.get('emails', ())), (m['domain'],) if m.get('domain') else (),
                                                 m.get('org'), tuple(m.get('people', ())), tuple(m.get('orgs', ())))
                              for i, (kind, name, m) in records.items()])


def lowest(right, n, z=1.96):
    """The lowest share the numbers allow (Wilson's 95% interval)."""
    share = right / n if n else 0
    return (share + z * z / (2 * n) - z * math.sqrt(share * (1 - share) / n + z * z / (4 * n * n))) / (1 + z * z / n) if n else 0


def written(world):
    return prepared([json.loads(line) for line in (HERE / f'{world}.jsonl').read_text().splitlines()], make_set.WORLDS[world])


def prepared(docs, known):
    for d in docs:
        own = {known[i][2].get('org') for i in d['about']} | {o for i in d['about'] for o in known[i][2].get('orgs', ())}
        d.update(about=set(d['about']), either=own | set(d.get('audit', ())))
    return docs


def score(docs, known):
    """({case: [right, wrong, missed]}, the lines of what went wrong)."""
    by, lines = collections.defaultdict(lambda: [0, 0, 0]), []
    for d in docs:
        got = about_rules.judge(known, d['title'], d['text'], d['folder'])
        right, wrong, missed = d['about'] & set(got), set(got) - d['about'] - d.get('either', set()), d['about'] - set(got)
        for n, s in enumerate((right, wrong, missed)):
            by[d['case']][n] += len(s)
        if wrong or missed:
            lines.append(f"{d['id']:4} {d['title'][:36]:36} wrong {sorted((i, got[i]) for i in wrong)} missed {sorted(missed)}")
    return by, lines


def show(label, docs, known, quiet):
    began = time.monotonic()
    by, lines = score(docs, known)
    took = (time.monotonic() - began) * 1000 / max(1, len(docs))
    right, wrong, missed = (sum(v[n] for v in by.values()) for n in range(3))
    print(f'{label}: {len(docs)} documents, precision {right}/{right + wrong} = {right / max(1, right + wrong):.1%} (at least {lowest(right, right + wrong):.1%}), '
          f'found {right}/{right + missed} = {right / max(1, right + missed):.0%}, {took:.1f} ms a document')
    for case, (r, w, m) in sorted(by.items()):
        print(f'  {case:18} right {r:3}  wrong {w:2}  missed {m:2}')
    if not quiet:
        print('\n'.join('  ' + line for line in lines))


def main():
    p = argparse.ArgumentParser()
    p.add_argument('--set', default='small', choices=('small', 'tune', 'held', 'work', 'check'))
    p.add_argument('--split', default='all', choices=('dev', 'held', 'all'))
    p.add_argument('--quiet', action='store_true')
    a = p.parse_args()
    if a.set != 'small':
        return show(a.set, written(a.set), names(make_set.WORLDS[a.set]), a.quiet)
    for split in ('dev', 'held') if a.split == 'all' else (a.split,):
        show(split, [d for d in corpus.DOCS if d['held'] == (split == 'held')], names(corpus.RECORDS), a.quiet)


if __name__ == '__main__':
    main()
