"""The pass over the facts on people's pages (config people_facts_sorted, off by default): what each is, which say the same or
contradict each other, and, the first time over every fact kept, whether each is about private life.

- A fact on a person's page is one that matters for how to care for them ("care": health and food, first on the page),
  something else true about them ("about"), how to write to them or act with them ("write": its own small group), only an
  account number ("account": a detail at Contact, machine/people/accounts.py), or of no use there ("off": for one task or one moment,
  or what a system shows or has saved), which leaves the page.
- Facts about one person are read together, with what is on the page already. Two that say the same become one with both sources
  (facts.same_into); two that contradict each other stay, one shown, until the owner's press (machine/people/fact_pairs.py). The owner's own
  words win, then the newest. What the owner corrected goes along with what it said before ("was"), so the old words in
  another source are the same fact, never a newer one.
- The first time everything kept is read, then what is new on people's pages, once a day at most. A fact without a mark, on a page
  or not, is read the first time for whether it is about private life, as a learning pass does with a few a day
  (learning_loop.private_ask): marked Personal (facts.side), or read as not (facts.not_private).
- Small turns on the background model, about BATCH facts each, as JSON. An entry not as asked leaves its fact as it is; a reply
  that is not JSON is a failed try (TRIES at most, then again after a week).
- What the owner added, edited or tied themselves never leaves a page, and is never set aside.
- All or nothing, with one entry under Learning, Changes that puts everything back. A fact taken off a page stays in
  Learning, Facts, and is used as before."""
from __future__ import annotations

import datetime as dt
import json
import re

from machine.learning import loop as learning_loop
from machine.people import accounts, fact_pairs
from machine.prompts.review import PRIVATE_RULE
from machine.store.facts import corrected_words, read_private, said_again_at, same_back, same_into, sorted_back, sorted_facts
from machine.text import encoded

FLAG = 'people_facts_sorted'
DONE = 'facts_sorted'  # learning_state: the pass ran; DONE + '_tries' while it fails
BATCH = 25
BESIDE = 25            # facts read before that go with one person's new ones, the newest
MAX_FACTS = 1000       # the newest
QUOTE = 200            # characters of the owner's own words with a fact on a page
TRIES = 3
EVERY = dt.timedelta(hours=20)
AGAIN = dt.timedelta(days=7)
TIMEOUT = 120
PARTS = ('care', 'about', 'write', 'account', 'off')

JUDGE = f'''Each fact below was kept for the owner of this Machine ("you"). Say what each is, by what it means, in any language.

First, for a fact with "about" (it is on that person's page, which the owner reads before seeing, calling or writing them):
- "care": their health, or what they do or don't eat or drink, also when that is their choice (no meat, no coffee): an allergy, a diet,
  an illness, medication, a pregnancy.
- "about": anything else true about them: work, family, dates, home, tastes, languages, what they pay, agreed or own.
- "write": only an instruction, for now and later, on how to write to them or what to do or not do with them: tone, language
  to use, whom to copy, when to call. What they like is "about"; what you should do because of it is "write".
- "account": it only gives a bank account or card number.
- "off": of no use on their page: an instruction or detail for one task or one moment that is over, or what an app, bank or other
  system shows or has saved (a saved payee, a login, a setting, a notification). What is true of the person for
  a while (a leave, a price until June), or could be lasting, is not "off", and neither are terms you gave them or they gave you.
Without "about": "none".

Then, for every fact, whether it is private: {PRIVATE_RULE}.

Then, among facts about the same person, pairs of ids:
- "same": both say the same thing, one perhaps with a bit more. "was" is what the owner corrected a fact from: another fact that still
  says that is the same fact.
- "differ": they can't both be true now (two birthdays, two addresses where one was left, allergic and not allergic). Two
  things that can both be true are no pair.
One with "read": true was sorted before: it needs no entry, only pairs.

Answer with JSON only, one entry per fact: {{{{"<fact id>": ["about", false], ..., "same": [[1, 2]], "differ": []}}}}

{{facts}}'''


def _state(db, key):
    row = db.execute('SELECT value FROM learning_state WHERE key=?', (key,)).fetchone()
    found = json.loads(row['value']) if row else {}
    return found if isinstance(found, dict) else {'n': found}  # the tries were a number once


def _since(at):
    return dt.datetime.fromisoformat(learning_loop.now()) - dt.datetime.fromisoformat(at) if at else dt.timedelta.max


def due(db):
    """Whether there is something to read: everything, the first time; then what is new on people's pages, once a day at most.
    After TRIES failed tries it waits a week."""
    learning_loop.ensure(db)
    done, tries = _state(db, DONE), _state(db, DONE + '_tries')
    if tries.get('n', 0) >= TRIES and _since(tries.get('at')) < AGAIN:
        return False
    return not done or _since(done.get('at')) >= EVERY and bool(unsorted(db, limit=1))


def unsorted(db, limit=MAX_FACTS):
    """The current facts to read: those on a person's page that this pass has not sorted yet (name, node: who they are about, own:
    the owner put or edited them there), and, the first time, those nobody read yet for whether they are about private life."""
    first = not _state(db, DONE)
    return db.execute(
        "SELECT f.id,f.text,f.quote,f.side,f.not_private,f.decision_id,(SELECT name FROM graph_nodes WHERE id=p.node) AS name,p.node,coalesce(p.own,0) OR f.kept_at IS NOT NULL AS own FROM facts f LEFT JOIN ("
        "SELECT a.fact_id,min(n.id) AS node,max(a.by='owner') AS own FROM fact_about a JOIN graph_nodes n ON n.id=a.node_id AND n.kind='person' "
        "WHERE a.removed_at IS NULL AND (a.part IS NULL OR a.part IN ('them','rule')) GROUP BY a.fact_id) p ON p.fact_id=f.id "
        "WHERE f.removed_at IS NULL AND f.kind='fact' AND (p.fact_id IS NOT NULL OR (? AND f.side IS NULL AND f.not_private IS NULL)) ORDER BY f.id DESC LIMIT ?",
        (first, limit)).fetchall()


def _beside(db, node, ids):
    """What is on that person's page already, sorted before: the newest BESIDE, for the pairs only."""
    return db.execute("SELECT f.id,f.text FROM fact_about a JOIN facts f ON f.id=a.fact_id WHERE a.node_id=? AND a.removed_at IS NULL AND a.part IN ('care','about','write') "
                      "AND f.removed_at IS NULL AND f.id NOT IN (SELECT value FROM json_each(?)) ORDER BY f.id DESC LIMIT ?", (node, json.dumps(ids), BESIDE)).fetchall()


def prepare(db, config=None):
    """{'batches': [{'prompt', 'ids', 'all'}], 'asked': facts sent, 'texts': {id: as read}}; no batches when there is nothing to read.
    One person's facts go together, as far as they fit."""
    was, groups = {}, {}
    for i, old, _ in corrected_words(db):
        was.setdefault(i, []).append(old)
    rows = unsorted(db)
    for r in rows:
        groups.setdefault(r['node'] or '', []).append(r)
    ids, batches, texts = [r['id'] for r in rows], [], {}

    def item(r, **more):
        texts[r['id']] = r['text']
        return {'id': r['id'], 'fact': accounts.masked(r['text']), **({'was': was[r['id']][-3:]} if r['id'] in was else {}), **more}
    for node, found in sorted(groups.items(), key=lambda g: not g[0]):  # the ones about no one last
        items = [item(r, **({'your_words': accounts.masked(r['quote'][:QUOTE])} if r['quote'] and node and r['quote'] != r['text'] else {}), **({'about': r['name']} if node else {})) for r in found]
        for at in range(0, len(items), BATCH):
            part = items[at:at + BATCH]
            beside = [item(r, about=found[0]['name'], read=True) for r in _beside(db, node, ids)] if node else []
            if not batches or len(batches[-1]) + len(part) + len(beside) > BATCH:
                batches.append([])
            batches[-1] += part + beside
    asked = lambda b: [i['id'] for i in b if not i.get('read')]  # noqa: E731
    return {'batches': [{'prompt': JUDGE.format(facts=encoded(b)), 'ids': asked(b), 'all': [i['id'] for i in b]} for b in batches], 'asked': len(rows), 'texts': texts}


def read(reply, batch):
    """{fact id: (part or None, private or None), 'same': [(id, id)], 'differ': [(id, id)]} of one reply, only of the facts
    sent; None when it is missing or not the JSON asked."""
    found = re.search(r'\{.*\}', str(reply or ''), re.S)
    try:
        picks = json.loads(found[0]) if found else None
    except ValueError:
        picks = None
    if not isinstance(picks, dict):
        return None
    out = {}
    for i in batch['ids']:
        said = picks.get(str(i))
        if isinstance(said, list) and len(said) == 2:
            out[i] = (said[0] if said[0] in PARTS else None, said[1] if isinstance(said[1], bool) else None)
    whole = lambda p: isinstance(p, list) and len(p) == 2 and p[0] != p[1] and all(isinstance(i, int) and i in batch['all'] for i in p)  # noqa: E731
    for k in ('same', 'differ'):
        out[k] = [tuple(p) for p in picks.get(k) or () if whole(p)] if isinstance(picks.get(k), list) else []
    for pair in out['same']:  # the one that stays keeps its place on the page, also when the other was only left out as a double
        parts = [out.get(i, ('about', None))[0] for i in pair]
        if 'off' in parts and set(parts) - {'off', None}:
            i = pair[parts.index('off')]
            out[i] = (parts[1 - parts.index('off')], out[i][1])
    return out


def _standing(db, ids):
    """{fact id: its row, with about (the records it is on), own, and rank: the owner's own words win, then the newest, a
    connected AI's last}."""
    out = {}
    for r in db.execute("SELECT f.id,f.text,f.side,f.source,f.confirmed_at,f.created_at,f.decision_id,f.kept_at,f.kept_at IS NOT NULL OR EXISTS (SELECT 1 FROM fact_about o "
                        "WHERE o.fact_id=f.id AND o.by='owner' AND o.removed_at IS NULL) AS own,(SELECT json_group_array(a.node_id) FROM fact_about a WHERE a.fact_id=f.id "
                        'AND a.removed_at IS NULL) AS about FROM facts f WHERE f.removed_at IS NULL AND f.id IN (SELECT value FROM json_each(?))', (json.dumps(sorted(ids)),)):
        day = re.match(r'history:(\d{4}-\d\d-\d\d):', str(r['decision_id'] or ''))
        said = day[1] if day else r['confirmed_at'] or r['created_at']
        out[r['id']] = {**dict(r), 'about': set(json.loads(r['about'])), 'rank': (bool(r['own']), not str(r['source'] or '').startswith('ai:'), said, r['id'])}
    return out


def _join(db, pairs, texts):
    """Makes one of each two that say the same: [{'into', 'ids', 'confirmed_at', 'said', 'marked'}], as facts_once.undo reads
    it. Not one of the owner's own words, not one on a page the other isn't on, not across Work and Personal."""
    out, into = [], {}
    for pair in pairs:
        now = _standing(db, {into.get(i, i) for i in pair})  # read each time: what one was joined into just now stands for it
        if len(now) < 2 or any(f['text'] != texts.get(i) for i, f in now.items()):
            continue
        gone, kept = sorted(now.values(), key=lambda f: f['rank'])
        if gone['own'] or not gone['about'] <= kept['about'] or gone['side'] not in (None, kept['side']) and kept['side']:
            continue
        marked = kept['side'] is None and gone['side'] == 'personal'
        if marked:  # the one that stays is as private as the one that goes
            read_private(db, {kept['id']: True}, texts)
        said = max(f['confirmed_at'] or f['created_at'] for f in now.values())
        said_again_at(db, kept['id'], said)
        same_into(db, kept['id'], [gone['id']])
        into = {**{i: kept['id'] if k == gone['id'] else k for i, k in into.items()}, gone['id']: kept['id']}
        out.append({'into': kept['id'], 'ids': [gone['id']], 'confirmed_at': kept['confirmed_at'], 'said': said, 'marked': marked})
    return out


def _apart(db, pairs, texts):
    """Keeps each two that contradict each other as [shown, other] (fact_pairs.add): the owner's own or the newest is shown."""
    found = []
    for pair in pairs:
        now = _standing(db, pair)
        if len(now) == 2 and all(f['text'] == texts.get(i) for i, f in now.items()) and set.intersection(*(f['about'] for f in now.values())):
            other, shown = sorted(now.values(), key=lambda f: f['rank'])
            found.append([shown['id'], other['id']])
    return fact_pairs.add(db, found)


def conclude(db, state, replies):
    """Write what the turns said, all together, or count a failed try. A fact changed, tied, marked or removed since the
    read stays as it is now. {'sorted': {part: n}, 'private': n, 'not_private': n, 'joined': n, 'differ': n} or {'error': ...}."""
    learning_loop.ensure(db)
    said, pairs, first = {}, {'same': [], 'differ': []}, not _state(db, DONE)
    for n, batch in enumerate(state['batches']):
        reply = replies[n] if n < len(replies) else None
        found = read(reply, batch)
        if found is None:
            learning_loop.state_set(db, DONE + '_tries', json.dumps({'n': _state(db, DONE + '_tries').get('n', 0) % TRIES + 1, 'at': learning_loop.now()}))
            return {'error': 'no_answer' if not reply else 'bad_answer'}
        for k in pairs:
            pairs[k] += found.pop(k)
        said.update(found)
    moves, counts = [], dict.fromkeys(PARTS, 0)
    for r in unsorted(db):
        part, private = said.get(r['id'], (None, None)) if r['text'] == state['texts'].get(r['id']) else (None, None)
        part = None if not r['name'] else 'about' if part == 'off' and r['own'] or part == 'account' and not accounts.number(r['text'], True) else part
        private = private if r['side'] is None and r['not_private'] is None else None
        if part:
            counts[part] += 1
        if part or private is not None:
            moves.append([r['id'], part, private])
    sorted_facts(db, moves, state['texts'])
    joined, differ = _join(db, pairs['same'], state['texts']), _apart(db, pairs['differ'], state['texts'])
    if moves and first or counts['off'] or joined:  # a day's few new ones that only found their place say nothing
        learning_loop.record(db, DONE, 'sorted', json.dumps({'moves': moves, 'joined': joined, 'differ': differ}), None, str(len(moves) or len(joined)), '')
    done = {'sorted': counts, 'private': sum(m[2] is True for m in moves), 'not_private': sum(m[2] is False for m in moves), 'joined': len(joined), 'differ': len(differ)}
    learning_loop.state_set(db, DONE, json.dumps({'at': learning_loop.now(), 'asked': state['asked'], **done}))
    learning_loop.state_set(db, DONE + '_tries', '0')
    return done


def undo(db, did):
    """Learning, Changes, Undo: the facts are back on their pages, each its own again, and the marks it set are gone. They
    are not sorted again. did: its record, only the moves in one from before it joined facts."""
    did = did if isinstance(did, dict) else {'moves': did, 'joined': [], 'differ': []}
    for j in reversed(did['joined']):
        same_back(db, j['into'], j['ids'], j['said'], j['confirmed_at'])
    sorted_back(db, did['moves'] + [[j['into'], None, True] for j in did['joined'] if j['marked']])
    fact_pairs.drop(db, did['differ'])
