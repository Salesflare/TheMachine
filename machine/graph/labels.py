"""Someone named by what they are to the owner ("my accountant", "de bank"): from the "What they are to you" labels
(graph.set_role) to the people and organizations that have them. No table, no write.

Which label the words mean is a model's call, from their meaning and in any language ("boekhouder" is Accountant); this module only
gives it the labels to pick from, short (grouped), and turns the pick into records (picked). A lookup without a model of
its own takes a label only as it is written (exact), and a tool a model calls gets the labels back when nothing has the
name (hint), so it can pick one and ask again. More than one record with a label stays more than one: never a guess."""
import collections
import json
import sqlite3

from machine import folding

ALIKE = 4          # labels that start with the same word are one line from this many ("Customer (at Globex, at Initech, …)")
TAILS = 6          # of those, how many say how they go on
LIST_CHARS = 6000  # of all lines at most: about 1,500 tokens
HINT_CHARS = 1500  # of the labels a tool gives back
HINTED = 8         # records with the label asked for, at most


def _labeled(db, kinds=('person', 'org')):
    """[(label, {'id', 'kind', 'name'})] of every record with one, those the owner is most in touch with first."""
    try:
        rows = db.execute("SELECT id,kind,name,json_extract(info,'$.role') role FROM graph_nodes WHERE kind IN (SELECT value FROM json_each(?)) "
                          "AND json_extract(info,'$.role')<>'' ORDER BY strength DESC,rowid",  # few have one: the rest is never handed over
                          (json.dumps(list(kinds)),)).fetchall()
    except sqlite3.OperationalError:
        return []  # no Graph yet
    return [(' '.join(str(r['role']).split()), {'id': r['id'], 'kind': r['kind'], 'name': r['name'] or r['id']}) for r in rows if str(r['role'] or '').strip()]


def grouped(db, question='', kinds=('person', 'org'), ok=None, chars=LIST_CHARS):
    """[(line, [(label, record)])]: each label once, whatever its case, and labels that go on from another one ("Accountant
    at X" from "Accountant"), or ALIKE of them with the same first word, on one line. Hundreds of labels are so a few
    dozen lines, and all of them are there; past `chars`, those sharing the most words with the question and then the shortest stay.
    Always in the same order, whatever the question."""
    same, first = {}, collections.defaultdict(list)
    for label, record in _labeled(db, kinds):
        if ok is None or ok(record):
            same.setdefault(' '.join(folding.words(label)) or label.casefold(), []).append((label, record))
    for key in same:
        first[' '.join(folding.words(same[key][0][0].split()[0])) or key].append(key)  # "Partner-manager" does not go on from "Partner"
    out = []
    for word, keys in first.items():
        together = keys if len(keys) >= ALIKE else [k for k in keys if k == word or k.startswith(word + ' ')] if word in same else []
        if together:
            bare, rest = same.get(word), [k for k in together if k != word]
            line = bare[0][0] if bare else same[rest[0]][0][0].split(' ')[0]
            tails = [same[k][0][0].split(' ', 1)[-1] for k in rest[:TAILS]]
            line += f" ({', '.join(tails)}{', …' if len(rest) > TAILS else ''})" if tails and not bare else ''
            out.append((line, [x for k in ([word] if bare else []) + rest for x in same[k]]))
        else:
            out += [(same[k][0][0], same[k]) for k in keys]
    asked = set(folding.words(question))
    out.sort(key=lambda g: (-max(len(asked.intersection(folding.words(label))) for label, _ in g[1]), len(g[0].split()), len(g[0])))
    kept, used = [], 0
    for line, records in out:
        used += len(line) + 6  # its number
        if used > chars:
            break
        kept.append((line, records))
    return sorted(kept, key=lambda g: (len(g[0].split()), g[0].casefold()))


def picked(groups, lines, question=''):
    """The records of the lines a model picked, each once, with its 'label'. On a line of several labels, the ones that go on as
    the question does ("my accountant at Globex"), else the ones with the bare label ("Accountant"), else all."""
    asked, out = set(folding.words(question)), {}
    of = {folding.fold(line.split(' (')[0]): records for line, records in groups}
    for line in lines:
        records = of.get(folding.fold(' '.join(line.split(' (')[0].split())))
        if not records:
            continue
        tail = lambda label: set(folding.words(label)[1:])
        shared = {label: sum(len(w) > 2 for w in tail(label) & asked) for label, _ in records}
        most = max(shared.values())
        best = [r for r in records if shared[r[0]] == most] if most else [r for r in records if not tail(r[0])] or records
        out.update({r['id']: {**r, 'label': label} for label, r in best})
    return list(out.values())


def exact(db, words, kinds=('person', 'org')):
    """The records whose label is these words, whatever their case or accents."""
    want = folding.words(words)
    return [r for label, r in _labeled(db, kinds) if folding.words(label) == want] if want else []


def first(db, words, hits):
    """Search hits (graph rows, strongest first) after those whose label is exactly these words."""
    ids = [r['id'] for r in exact(db, words)][:HINTED]
    rows = {r['id']: r for r in db.execute('SELECT * FROM graph_nodes WHERE id IN (SELECT value FROM json_each(?))', (json.dumps(ids),))} if ids else {}
    return [rows[i] for i in ids if i in rows] + [r for r in hits if r['id'] not in rows]


def hint(db, words, hits, ok=None):
    """What a lookup by name adds for the model that called it: who shares the label asked for, when several do, or the
    labels here, when no hit (graph rows) has the words in its name; None otherwise."""
    same = [r for r in exact(db, words) if ok is None or ok(r)]
    if len(same) > 1:
        return {'with_label': [{'id': r['id'], 'name': r['name']} for r in same[:HINTED]],
                'labels_note': f'{len(same)} have that as what they are to the owner. Unless the request fits only one of them, ask which one: never pick one yourself.'}
    asked = set(folding.words(words))
    if same or any(asked <= set(folding.words(f"{r['name']} {r['id']}")) for r in hits):
        return None
    lines = [line for line, _ in grouped(db, words, ok=ok, chars=HINT_CHARS)]
    return {'labels': lines, 'labels_note': 'No one has that name. These are what people and organizations are to the owner. If the words mean one '
                                            'of these (in any language: "boekhouder" is Accountant), search again with that label.'} if lines else None
