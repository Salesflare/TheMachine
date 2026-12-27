"""The one-time pass over the facts kept before (config people_facts_sorted, off by default): what goes where on a person's
page, and whether each is about private life.

- A fact on a person's page is about them ("them"), how the owner works with them ("rule"), or was only for one to-do
  ("once") and leaves the page. An arrangement read in the owner's own messages is kept for one person already (scope
  'with:<node>'): that is a "rule" by plain code (graph.open_between), and isn't asked.
- A fact without a mark, on a page or not, is read for whether it is about private life, as a learning pass does with a
  few a day (learning_loop.private_ask): marked Personal (facts.side), or read as not (facts.not_private).
- Small turns on the background model, BATCH facts each, as JSON. An entry not as asked leaves its fact as it is; a reply
  that is not JSON is a failed try (TRIES at most).
- What the owner added, edited or tied themselves never leaves a page: "once" is "them" there.
- All or nothing, with one entry under Learning, Changes that puts everything back. A fact taken off a page stays in
  Learning, Facts, and is used as before."""
from __future__ import annotations

import json
import re

from machine.learning import loop as learning_loop
from machine.prompts.review import PRIVATE_RULE
from machine.store.facts import sorted_back, sorted_facts
from machine.text import encoded

FLAG = 'people_facts_sorted'
DONE = 'facts_sorted'  # learning_state: the pass ran; DONE + '_tries' while it fails
BATCH = 25
MAX_FACTS = 1000       # the newest
QUOTE = 200            # characters of the owner's own words with a fact on a page
TRIES = 3
TIMEOUT = 120
PARTS = ('them', 'rule', 'once')

JUDGE = f'''Each fact below was kept for the owner of this Machine ("you"). Say what each is, by what it means, in any language.

First, for a fact with "about" (it is on that person's page):
- "them": something true about that person: their work, family, dates, tastes, languages, how they like to be reached.
- "rule": how the owner deals with them, now and later: terms, prices, tone, who handles what, what to do or not do.
- "once": an instruction or a detail for one task or one moment, of no use once that was done. When it could also be
  something lasting, it is not "once".
Without "about": "none".

Then, for every fact, whether it is private: {PRIVATE_RULE}.

Answer with JSON only, one entry per fact: {{{{"<fact id>": ["them", false], ...}}}}

{{facts}}'''


def _tries(db):
    row = db.execute('SELECT value FROM learning_state WHERE key=?', (DONE + '_tries',)).fetchone()
    return int(row['value']) if row else 0


def due(db):
    """Whether the pass has yet to run and hasn't failed TRIES times."""
    learning_loop.ensure(db)
    return not db.execute('SELECT 1 FROM learning_state WHERE key=?', (DONE,)).fetchone() and _tries(db) < TRIES


def unsorted(db):
    """The current facts to read: those on a person's page that nothing sorted yet (name: who they are about, own: the owner put or
    edited them there), and those nobody read yet for whether they are about private life."""
    return db.execute(
        "SELECT f.id,f.text,f.quote,f.side,f.not_private,p.name,coalesce(p.own,0) OR f.kept_at IS NOT NULL AS own FROM facts f LEFT JOIN ("
        "SELECT a.fact_id,min(n.name) AS name,max(a.by='owner') AS own FROM fact_about a JOIN graph_nodes n ON n.id=a.node_id AND n.kind='person' "
        "WHERE a.removed_at IS NULL AND a.part IS NULL GROUP BY a.fact_id) p ON p.fact_id=f.id AND (f.scope IS NULL OR f.scope NOT LIKE 'with:%') "
        "WHERE f.removed_at IS NULL AND f.kind='fact' AND (p.fact_id IS NOT NULL OR (f.side IS NULL AND f.not_private IS NULL)) ORDER BY f.id DESC LIMIT ?",
        (MAX_FACTS,)).fetchall()


def prepare(db, config=None):
    """{'batches': [{'prompt', 'ids'}], 'asked': facts sent}; no batches when there is nothing to read."""
    items = [{'id': r['id'], 'fact': r['text'], **({'your_words': r['quote'][:QUOTE]} if r['quote'] and r['name'] else {}), **({'about': r['name']} if r['name'] else {})}
             for r in unsorted(db)]
    batches = [{'prompt': JUDGE.format(facts=encoded(items[at:at + BATCH])), 'ids': [i['id'] for i in items[at:at + BATCH]]} for at in range(0, len(items), BATCH)]
    return {'batches': batches, 'asked': len(items), 'texts': {i['id']: i['fact'] for i in items}}


def read(reply, batch):
    """{fact id: (part or None, private or None)} of one reply, only for the facts asked; None when it is missing or not the JSON asked."""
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
    return out


def conclude(db, state, replies):
    """Write what the turns said, all together, or count a failed try. A fact changed, tied, marked or removed since the
    read stays as it is now. {'sorted': {part: n}, 'private': n, 'not_private': n} or {'error': ...}."""
    learning_loop.ensure(db)
    said = {}
    for n, batch in enumerate(state['batches']):
        reply = replies[n] if n < len(replies) else None
        found = read(reply, batch)
        if found is None:
            learning_loop.state_set(db, DONE + '_tries', str(_tries(db) + 1))
            return {'error': 'no_answer' if not reply else 'bad_answer'}
        said.update(found)
    moves, counts = [], dict.fromkeys(PARTS, 0)
    for r in unsorted(db):
        part, private = said.get(r['id'], (None, None)) if r['text'] == state['texts'].get(r['id']) else (None, None)
        part = None if not r['name'] else 'them' if part == 'once' and r['own'] else part
        private = private if r['side'] is None and r['not_private'] is None else None
        if part:
            counts[part] += 1
        if part or private is not None:
            moves.append([r['id'], part, private])
    if moves:
        sorted_facts(db, moves, state['texts'])
        learning_loop.record(db, DONE, 'sorted', json.dumps(moves), None, str(len(moves)), '')
    done = {'sorted': counts, 'private': sum(m[2] is True for m in moves), 'not_private': sum(m[2] is False for m in moves)}
    learning_loop.state_set(db, DONE, json.dumps({'at': learning_loop.now(), 'asked': state['asked'], **done}))
    return done


def undo(db, moves):
    """Learning, Changes, Undo: the facts are back on their pages as before, and the marks it set are gone."""
    sorted_back(db, moves)
