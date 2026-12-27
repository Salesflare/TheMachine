"""What each further sign adds to by_meaning.py's rule, one at a time and together (README.md, "More signs").

    python3 evals/doc-about/placed.py FOLDER --set tune work held check fresh [--signs people,neighbors] [--each] [--show]

FOLDER is where the free model is (by_meaning.py). No model that costs money."""
import argparse
import collections
import datetime as dt
import hashlib
import json
import re
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path[:0] = [str(HERE.parent.parent), str(HERE)]

import fresh_messages  # noqa: E402
import make_set  # noqa: E402
import project_messages  # noqa: E402
import run  # noqa: E402
from machine import folding  # noqa: E402
from machine.app import search_files  # noqa: E402
from machine.graph import about_rules, doc_meaning  # noqa: E402
from machine.search import embeddings, local  # noqa: E402

NEAREST, NEAR, AHEAD = 3, .42, .04
SIGNS = ('app', 'person', 'people', 'neighbors', 'came', 'dates')  # 'app': all of them, as machine/graph/doc_meaning.py decides
TRIED = ('nobody', 'sole')  # and left out: more wrong than they are worth
FEW_NEAR = .30     # with a sure document beside it
TEAM_NEAR = .37    # two or more of its people named, and nobody else
CLEAR = .04        # nearer than another project with two of its people named
FAIR = 15          # messages a project is compared as having at most
SURE = .48         # so near that a note that names one person is still the project's
ALONE = (.50, .08)  # nobody of the project named: nearer, and further ahead
MARGIN = 21        # days around a project's first and last message


def passages(title, text):
    parts = [p for p in re.split(r'\n\s*\n', text) if len(p) > 60]
    return [(title, p) for p in parts] if len(parts) > 1 else []


class World:
    cache = {}  # {a text's digest: its vector}, for every set of a run
    def __init__(self, folder, name, alone=False):
        """name: a set of this folder, or a file of its own ({'records', 'messages', 'documents'}, README.md); alone: only its own projects."""
        config = {'meaning_search': True, 'database': str(Path(folder).resolve() / 'none.sqlite')}
        search_files.ready(config)
        self.settings = local.settings(config)
        blind = json.loads(Path(name).read_text()) if name.endswith('.json') else None
        if blind:
            make_set.WORLDS['blind'] = {i: tuple(r) for i, r in blind['records'].items()}
        self.records = make_set.WORLDS['blind' if blind else name]
        self.known, self.docs = run.names(self.records), run.prepared(blind['documents'], self.records) if blind else run.written(name)
        everyone = {i: r for world in make_set.WORLDS.values() for i, r in world.items()}
        first = lambda i: folding.words(everyone[i][1] if i in everyone else i)[0]  # noqa: E731
        self.projects = {}  # {id: (people's first names, [(day or None, title, text)])}
        for i, rows in project_messages.OF.items():
            self.projects[i] = {first(x) for x in (*everyone[i][2]['people'], *(w for w, _, _ in rows if w))}, [(None, t, x) for _, t, x in rows]
        for i, (_, people, rows) in project_messages.OTHERS.items():
            self.projects[i] = {first(x) for x in (*people, *(w for w, _, _ in rows if w))}, [(None, t, x) for _, t, x in rows]
        for i, rows in {**fresh_messages.OF, **(json.loads((HERE / 'last_world.json').read_text())['messages'] if name == 'last' else {}), **(blind['messages'] if blind else {})}.items():
            self.projects[i] = {first(x) for x in (*everyone[i][2]['people'], *(w for _, w, _, _ in rows if w))}, [(d, t, x) for d, _, t, x in rows]
        if alone or blind:
            self.projects = {i: p for i, p in self.projects.items() if i in self.records}
        self.days = {i: (min(d for d, _, _ in rows), max(d for d, _, _ in rows)) for i, (_, rows) in self.projects.items() if rows[0][0]}
        self.vectors = {i: self.embed([(t, x) for _, t, x in rows]) for i, (_, rows) in self.projects.items()}
        whole = self.embed([(d['title'], d['text']) for d in self.docs])
        for d, v in zip(self.docs, whole):
            d['vectors'] = [v], self.embed(passages(d['title'], d['text']))
            d['said'] = about_rules.judge(self.known, d['title'], d['text'], d['folder'])
            d['words'] = {w.text for w in about_rules.words_of(d['title'] + '\n\n' + d['text']) if w.capital}

    def embed(self, pairs):
        texts = [embeddings.document(*p) for p in pairs]
        keys = [hashlib.sha256(t.encode()).hexdigest()[:24] for t in texts]
        new = [n for n, k in enumerate(keys) if k not in self.cache]
        for n in range(0, len(new), 16):
            for at, v in zip(new[n:n + 16], embeddings.embed(self.settings, [texts[at] for at in new[n:n + 16]])):
                self.cache[keys[at]] = [round(x, 6) for x in v]
        return [self.cache[k] for k in keys]

    def near(self, d, signs):
        """{project: how near}, each the average of its nearest messages; with passages, of the passage that is nearest."""
        at = 'passages' in signs
        if at not in d.setdefault('near', {}):
            whole, parts = d['vectors']
            d['near'][at] = {p: max(self.closest([embeddings.cosine(v, m) for m in rows]) for v in (whole + parts if at else whole)) for p, rows in self.vectors.items()}
        return d['near'][at]

    @staticmethod
    def closest(cosines):
        """The average of the nearest NEAREST, as they would be among FAIR messages: a project with hundreds always has three that are near."""
        found, step = sorted(cosines, reverse=True), max(1, len(cosines) / FAIR)
        return sum(found[min(len(found) - 1, round(step * (n + 1)) - 1)] for n in range(NEAREST)) / NEAREST

    def in_days(self, d, p):
        if not d.get('day') or p not in self.days:
            return True
        a, b = (dt.date.fromisoformat(x) for x in self.days[p])
        return a - dt.timedelta(MARGIN) <= dt.date.fromisoformat(d['day']) <= b + dt.timedelta(MARGIN)

    def neighbors(self, d, sure):
        """{project: how many documents beside this one are on it for sure}: same folder, linked, or a title like it but for its number."""
        like = lambda t: re.sub(r'\W*\d+\W*', '#', folding.fold(t)) if re.search(r'\d', t) else None  # noqa: E731
        out = collections.Counter()
        for o in self.docs:
            if o is d or o['id'] not in sure:
                continue
            if (d['folder'] and o['folder'] == d['folder'] or o['id'] in d.get('links', ()) or d['id'] in o.get('links', ())
                    or like(d['title']) and like(d['title']) == like(o['title']) and like(d['title']) != '#'):
                out.update(sure[o['id']])
        return out

    def place(self, d, signs, sure):
        """(the project or person a document is on by more than its own words, why), or None."""
        if any(why != 'text' or self.known.records[i].kind == 'project' for i, why in d['said'].items()):
            return None
        if 'came' in signs and d.get('came'):
            return d['came'][0], 'came'
        if 'app' in signs:
            days = [p for p in self.projects if self.in_days(d, p)]
            given = d['words'] & self.known.given.keys()
            near = {p: doc_meaning.closest([embeddings.cosine(d['vectors'][0][0], m) for m in self.vectors[p]]) for p in days}
            found = doc_meaning.decide(near, {p: self.projects[p][0] & d['words'] for p in self.projects}, given,
                                       doc_meaning.one_persons(self.known, d['said'], given, d['title'], d['text']), self.neighbors(d, sure))
            return found and (found[0], 'beside' if found[1] else 'near')
        near = self.near(d, signs)
        order = sorted(near, key=lambda p: (-near[p], p))
        if 'dates' in signs:
            order = [p for p in order if self.in_days(d, p)]
        teams = {p: self.projects[p][0] & d['words'] for p in order}
        given = d['words'] & set(self.known.given)
        best = order[0]
        ahead = near[best] - near[order[1]]
        if 'person' in signs:
            if len(given) == 1 and near[best] < SURE and any(self.known.records[i].kind == 'person' and about_rules.key_of(self.known.records[i])[0] in given for i in d['said']):
                return None  # a note about the one person it names is that person's
            if any(w.capital and w.text in self.known.given for w in about_rules.words_of(d['title'])):
                return None  # its title says whose note it is
            if who := self.opens(d):
                on = [p for p in order if about_rules.key_of(self.known.records[who])[0] in self.projects[p][0]]
                return None if who in d['said'] or any(near[p] >= NEAR for p in on) else (who, 'person')
        if near[best] >= NEAR and ahead >= AHEAD and teams[best]:
            return best, 'near'
        if 'neighbors' in signs:
            beside = self.neighbors(d, sure)
            if len(beside) == 1 and (p := next(iter(beside))) in order and near[p] >= FEW_NEAR and near[p] >= near[best] - .02:
                return p, 'neighbors'
        most = max(map(len, teams.values()))
        of = [p for p in order if len(teams[p]) == most]
        clear = all(near[of[0]] - near[p] >= CLEAR for p in order if p != of[0] and len(teams[p]) >= 2)
        if 'people' in signs and most >= 2 and given <= teams[of[0]] and near[of[0]] >= TEAM_NEAR and clear:
            return of[0], 'people'
        if 'nobody' in signs and not given and near[best] >= ALONE[0] and ahead >= ALONE[1]:
            return best, 'nobody'
        if 'sole' in signs and not d['said'] and (i := self.sole(d, given)):
            return i, 'sole'
        return None

    def sole(self, d, given):
        """The only one of the owner's records a document names, by an address or a site of theirs or an organization's whole name."""
        text = folding.fold(d['title'] + '\n' + d['text'])
        written = about_rules.HOST.findall(text)
        found = {self.known.addresses.get(f'{a}@{h}') for a, h in written} - {None}
        for a, h in written:
            if not any(self.known.addresses.get(f'{a}@{h}') == i for i in found):
                found |= self.known.domains.get(h, set())
        found |= {i for ids, _, size in about_rules.hits(self.known, about_rules.words_of(d['title'] + '\n\n' + d['text'])) for i in ids
                  if self.known.records[i].kind != 'org' or size > 1}
        if len(found) != 1:
            return None
        i = next(iter(found))
        r = self.known.records[i]
        if r.kind == 'person' and given != {about_rules.key_of(r)[0]} or r.kind == 'org' and given or r.kind == 'project':
            return None
        return i

    def opens(self, d):
        """The person a text opens with, in full, and then says more of than of all others together."""
        words = about_rules.words_of(d['text'])
        found = [(ids, at) for ids, at, _ in about_rules.hits(self.known, words) if at <= about_rules.START and len(ids) == 1]
        who = next((i for ids, _ in found for i in ids if self.known.records[i].kind == 'person'), None)
        if not who:
            return None
        first = about_rules.key_of(self.known.records[who])[0]
        said = collections.Counter(w.text for w in words if w.capital and w.text in self.known.given)
        return who if said[first] >= 2 and said[first] > sum(said.values()) - said[first] else None

    def score(self, signs):
        """({kind: [right, wrong, missed]}, the lines of what was added)."""
        by, lines = collections.defaultdict(lambda: [0, 0, 0]), []
        sure = {d['id']: ps for d in self.docs if (ps := [i for i in d['said'] if self.known.records[i].kind == 'project'])}
        for d in self.docs:
            more = self.place(d, signs, sure)
            got = set(d['said']) | ({more[0]} if more else set())
            for n, part in enumerate((d['about'] & got, got - d['about'] - d['either'], d['about'] - got)):
                for i in part:
                    by[self.known.records[i].kind if i in self.known.records else 'project'][n] += 1
            if more:
                lines.append(('right' if more[0] in d['about'] else 'either' if more[0] in d['either'] else 'WRONG', more[1], d['case'], d['id'], d['title'][:40], more[0]))
            lines += [('missed', '', d['case'], d['id'], d['title'][:40], i) for i in d['about'] - got]
        return by, lines


def main():
    p = argparse.ArgumentParser()
    p.add_argument('folder')
    p.add_argument('--set', nargs='+', default=['fresh'])
    p.add_argument('--signs', default='')
    p.add_argument('--alone', action='store_true')
    p.add_argument('--each', action='store_true')
    p.add_argument('--show', action='store_true')
    p.add_argument('--fair', type=int, default=FAIR)
    a = p.parse_args()
    globals()['FAIR'] = a.fair
    given = tuple(s for s in a.signs.split(',') if s)
    tries = [(), *((s,) for s in SIGNS + TRIED)] if a.each else [given]
    for name in a.set:
        world = World(a.folder, name, a.alone)
        for signs in tries:
            by, lines = world.score(signs)
            line = []
            for kind in ('project', 'person', 'org', 'all'):
                right, wrong, missed = by[kind] if kind != 'all' else map(sum, zip(*(by[k] for k in ('project', 'person', 'org'))))
                if right + wrong + missed:
                    line.append(f'{kind} {right}/{right + wrong} right, {right / max(1, right + missed):.0%} of {right + missed} found')
            added = collections.Counter(x[0] for x in lines if x[0] != 'missed')
            print(f"{Path(name).stem:6} {'+'.join(signs):14} {'; '.join(line)}; added {dict(added)}", flush=True)
            if a.show:
                print('\n'.join('   ' + ' | '.join(map(str, x)) for x in sorted(lines)))


if __name__ == '__main__':
    main()
