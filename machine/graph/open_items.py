"""What a record's page lists under Open between you, of what open_between found on its messages:

- a to-do as To-dos has it (cards.todo_section): one that is closed, looks done or is past (its moment went by:
  expires_at) is left out, and so is a meeting briefing (only for reading). One set aside for later comes last, with the day it is back;
- on a person's page only to-dos with or about them: they wrote its main source, or the owner wrote that to them; it
  waits on them; its title names them; the owner made it about them; or they wrote one of its messages and its text
  names them; or it is on no message of theirs and its title names them (new_cards.people_named). Merely being on the message is not enough: a company's bill to both, or someone else's clash, isn't theirs;
- a promise and the to-do it became are one line, the promise: gone when that to-do looks done, last when it is
  set aside. A promise with no to-do of its own is one with a to-do that says the same (same_matter)."""
import json

from machine.graph import card_lead
from machine.store.graph_promises import plain
from timeutil import now

ROWS = 6      # lines of each kind on the page
LOOKED = 40   # of each kind, looked at for them


def _lead(db, main, on, rows):
    """The person a to-do's main source is from, or for the owner's own message whom it went to; the only one on it when the message doesn't say."""
    if main is None or rows.get(main, {}).get('kind') in card_lead.MEETINGS:
        return None
    direct = {r['id'] for r in on if r['event_id'] == main and r['direct']}
    return card_lead.card_lead(db, main) or (next(iter(direct)) if len(direct) == 1 else None)


def with_or_about(db, node_id, card):
    """Whether a to-do (its whole row) is with or about this person (the module's second rule)."""
    ids = [i for i in json.loads(card['event_ids'] or '[]') if isinstance(i, int)][:card_lead.EVIDENCE]
    on, rows, seen = card_lead.links(db, ids), card_lead.evidence(db, ids), card_lead._Seen(db)
    people = {r['id']: card_lead._shown(r['name']) for r in on}
    row = db.execute('SELECT name FROM graph_nodes WHERE id=?', (node_id,)).fetchone()
    name = people.setdefault(node_id, card_lead._shown(row['name'] if row else ''))
    if any(isinstance(a, dict) and a.get('id') == node_id for r in rows.values() if r['kind'] == 'owner.card' for a in r['metadata'].get('about') or ()):
        return True
    first = name.split()[:1]
    alone = bool(first) and [n.split()[:1] for n in people.values()].count(first) == 1  # two Sams: only the full name says which
    title, body = card_lead.words(card)
    if card_lead._named(name, title, alone, seen):
        return True
    if _lead(db, card_lead.about(db, ids, on, card, rows, seen)[2], on, rows) == node_id:
        return True
    there = {i: [r['id'] for r in on if r['event_id'] == i and r['direct']] for i in rows}
    return card_lead._named(name, body, alone, seen) and any(node_id in card_lead._writers(seen, rows[i], there[i]) for i in rows)


def naming(db, node_id, have, named):
    """The open to-dos on none of this person's messages whose title names them: the dentist's own mail, to book them in.
    named: new_cards.people_named, whom a title names."""
    from machine.graph.core import OPEN_CARD
    row = db.execute('SELECT name FROM graph_nodes WHERE id=?', (node_id,)).fetchone()
    first = plain(card_lead._shown(row['name'] if row else '')).split()[:1]
    if not first:
        return []
    cards = db.execute('SELECT id,title,status,due FROM suggestions WHERE status IN (SELECT value FROM json_each(?)) AND id NOT IN (SELECT value FROM json_each(?)) '
                       'ORDER BY coalesce(due,created_at)', (json.dumps(list(OPEN_CARD)), json.dumps(have)))
    return [dict(c) for c in cards if first[0] in plain(c['title']).split() and node_id in named(db, c['title'])][:LOOKED]


def same_matter(promise, card):
    """Whether a promise without a to-do of its own and a to-do around the same person say the same: nearly all its longer words are
    in the title, two at least when they rest on different messages (a request, and the owner's yes to it)."""
    said = {w for w in plain(promise['what']).split() if len(w) > 3} or set(plain(promise['what']).split())
    both = said & set(plain(card['title']).split())
    return len(both) >= (1 if promise['event_id'] in json.loads(card['event_ids'] or '[]') else 2) and len(both) * 4 >= len(said) * 3


def on_page(db, node_id, kind, found, named=None):
    """open_between's answer as the record's page lists it. kind: person, org or project; named: as in naming, none: not looked for."""
    from machine import cards as todos  # it imports graph
    if named and kind == 'person' and (more := naming(db, node_id, [c['id'] for c in found.get('cards', ())], named)):
        found = {**found, 'cards': [*found.get('cards', ()), *more]}
    if not found.keys() - {'known', 'accounts'}:
        return found
    from machine.briefings.prep import KEY_PREFIX
    from machine.store.promises import promise_card
    at, promised = now(), [p for k in ('you_promised', 'they_promised') for p in found.get(k, ())]
    ids = json.dumps([p['id'] for p in promised])
    of = {r['id']: dict(r) for r in db.execute('SELECT id,what,event_id,suggestion_id FROM promises WHERE id IN (SELECT value FROM json_each(?))', (ids,))}
    became = {i: c['id'] for i, p in of.items() if p['suggestion_id'] and (c := promise_card(db, p['suggestion_id']))}
    asked = json.dumps([*(c['id'] for c in found.get('cards', ())), *became.values()])
    rows = {r['id']: dict(r) for r in db.execute('SELECT * FROM suggestions WHERE id IN (SELECT value FROM json_each(?))', (asked,))}

    def gone(card):
        return todos.todo_section(card) in (None, 'done') or bool(card.get('expires_at')) and card['expires_at'] <= at

    back = lambda card: {'back': card['snoozed_until']} if todos.todo_section(card) == 'later' and card.get('snoozed_until') else {}  # noqa: E731
    shown = {c['id']: rows[c['id']] for c in found.get('cards', ()) if c['id'] in rows}
    out, told = {k: v for k, v in found.items() if k in ('known', 'accounts')}, set(became.values())
    for k in ('you_promised', 'they_promised'):
        lines = []
        for p in found.get(k, ()):
            card = rows.get(became.get(p['id'])) or next((c for c in shown.values() if c['id'] not in told and same_matter(of[p['id']], c)), None)
            if card:
                told.add(card['id'])
                if gone(card):
                    continue
            lines.append({**p, **(back(card) if card else {})})
        out[k] = lines
    out['cards'] = [{**{k: c[k] for k in ('id', 'title', 'status', 'due')}, **back(c)} for i, c in shown.items()
                    if i not in told and not gone(c) and not str(c.get('dedupe_key') or '').startswith(KEY_PREFIX)
                    and (kind != 'person' or with_or_about(db, node_id, c))]
    return {k: v if k in ('known', 'accounts') else sorted(v, key=lambda x: x.get('back') or '')[:ROWS] for k, v in out.items() if v}
