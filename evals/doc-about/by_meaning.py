"""Whether a document that names no project can be put on the right one by meaning, beside the rules (README.md).

    python3 evals/doc-about/by_meaning.py FOLDER --set tune|work|held|check [--quiet]

FOLDER is where the free model of search by meaning is, or is put (machine/app/search_files.py: some 280 MB, once). Everything is
made on this computer. The projects' messages are project_messages.py; those of the other sets are the owner's other projects."""
import argparse
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path[:0] = [str(HERE.parent.parent), str(HERE)]

import make_set  # noqa: E402
import project_messages  # noqa: E402
import run  # noqa: E402
from machine import folding  # noqa: E402
from machine.app import search_files  # noqa: E402
from machine.graph import about_rules  # noqa: E402
from machine.search import embeddings, local  # noqa: E402

NEAREST = 3   # a project is as near as the average of its messages nearest to the document
NEAR = 0.42   # at least so near (cosine)
AHEAD = 0.04  # and so much nearer than any other project


def by_meaning(found, near, names_of, capitals, known):
    """The project a document is on by meaning, or None. found: what the rules say. near: {project: cosines}."""
    if any(why != 'text' or known.records[i].kind == 'project' for i, why in found.items()):
        return None  # its title or folder says what it is about, or its text names a project
    score = {p: sum(sorted(cosines, reverse=True)[:NEAREST]) / NEAREST for p, cosines in near.items() if len(cosines) >= NEAREST}
    first, *rest = sorted(score, key=lambda p: (-score[p], p))
    clear = score[first] >= NEAR and all(score[first] - score[p] >= AHEAD for p in rest[:1])
    return first if clear and names_of[first] & capitals else None


def main():
    p = argparse.ArgumentParser()
    p.add_argument('folder')
    p.add_argument('--set', required=True, choices=('tune', 'work', 'held', 'check'))
    p.add_argument('--quiet', action='store_true')
    a = p.parse_args()
    config = {'meaning_search': True, 'database': str(Path(a.folder).resolve() / 'none.sqlite')}
    search_files.ready(config)
    settings = local.settings(config)
    embed = lambda pairs: [v for n in range(0, len(pairs), 16) for v in embeddings.embed(settings, [embeddings.document(*x) for x in pairs[n:n + 16]])]  # noqa: E731
    everyone = {i: r for world in make_set.WORLDS.values() for i, r in world.items()}
    first = lambda i: folding.words(everyone[i][1] if i in everyone else i)[0]  # noqa: E731
    projects = {**{i: (everyone[i][2]['people'], rows) for i, rows in project_messages.OF.items()}, **{i: o[1:] for i, o in project_messages.OTHERS.items()}}
    vectors = {i: embed([(title, text) for _, title, text in rows]) for i, (_, rows) in projects.items()}
    names_of = {i: {first(x) for x in (*people, *(who for who, _, _ in rows if who))} for i, (people, rows) in projects.items()}
    known, docs = run.names(make_set.WORLDS[a.set]), run.written(a.set)
    rules, both, lines = [0, 0, 0], [0, 0, 0], []
    for d, vector in zip(docs, embed([(d['title'], d['text']) for d in docs])):
        found = about_rules.judge(known, d['title'], d['text'], d['folder'])
        capitals = {w.text for w in about_rules.words_of(d['title'] + '\n\n' + d['text']) if w.capital}
        more = by_meaning(found, {i: [embeddings.cosine(vector, v) for v in rows] for i, rows in vectors.items()}, names_of, capitals, known)
        for total, got in ((rules, set(found)), (both, set(found) | {more} - {None})):
            for n, part in enumerate((d['about'] & got, got - d['about'] - d.get('either', set()), d['about'] - got)):
                total[n] += len(part)
        if more:
            said = 'right' if more in d['about'] else 'either' if more in d.get('either', ()) else 'WRONG'
            lines.append((said, d['case'], d['id'], more))
    for label, (right, wrong, missed) in (('rules', rules), ('with meaning', both)):
        print(f'{a.set}, {label}: right {right}/{right + wrong} = {right / max(1, right + wrong):.1%} (at least {run.lowest(right, right + wrong):.1%}), '
              f'found {right}/{right + missed} = {right / max(1, right + missed):.1%}')
    print('added:', {s: sum(x[0] == s for x in lines) for s in ('right', 'either', 'WRONG')})
    if not a.quiet:
        print('\n'.join('  ' + ' '.join(map(str, x)) for x in sorted(lines)))


if __name__ == '__main__':
    main()
