"""What Ask knows of its own owner (machine/app/ask_memory.py): who they are, which of the learned facts are about them, and where each
one was learned.

The first turn says whether a question is about the one asking themselves (machine/search/ask.py, `self`): no word list, no turn of its
own. Then the prompt gets a short set instead of the few facts that sound like the question: "who am I" sounds like none of them.
- who: their name, companies and role, and the people of their own life with what those are to them (labels in the Graph).
- best: the current facts that are about no one else, those that fit the question first, then by how much they still count.
Privacy is the caller's: it gives only facts of the area in view, and Work never gets the people of their own life.

came_from says where a fact was learned, so an answer can say how it knows, also when they ask that next: the bot keeps what its answer
rested on (machine/owner_tools.py, rests)."""
import json

from machine import todo_areas
from machine.graph import core as graph
from machine.store.facts import IMPORTED_FROM, TOLD_AN_AI, fact_weight

FACTS = 45          # of their own facts at most, each in a short line: where it was learned goes with the answer, not in the prompt
CHARS = 4200        # of all that The Machine keeps, for such a question: about 1,000 tokens
PEOPLE = 10
COUNTS = .15        # what a fact's weight (0-1) adds to its closeness (unrelated ones reach .5, a match .7 and more)
HEAD = ('They ask about themselves. S0 is who they are, and an F line that names no one else is about them, also when another AI saved it. Answer from those '
        'first: what fits together, told as someone who knows them well, each with its tag. Asked about them in general, name four to six different things. Leave out what is no '
        'answer to it. A message only shows what was said that one time: never make '
        'a habit, a taste or a trait of it, nor of who writes to them.')
MAIL = ('gmail', 'outlook', 'imap', 'email', 'mail')
NAMES = {'whatsapp': 'WhatsApp', 'linkedin': 'LinkedIn', 'imessage': 'iMessage', 'sms': 'text'}


def who(app, area):
    """What is known of who they are, as one line; '' when nothing is."""
    config = app.config
    companies = [c['name'] for c in todo_areas.owner_companies(config.get('accounts')) if area is None or c['personal'] == (area == 'personal')]
    role = app.owner_role() if area != 'personal' else ''
    bits = [' '.join(str(config.get('owner_name') or '').split()), 'work: ' + ', '.join(companies) if companies else '', 'role: ' + role if role else '']
    if area != 'work':
        with app.store.connect() as db:
            rows = db.execute("SELECT name,info FROM graph_nodes WHERE kind='person' AND json_extract(info,'$.side')='personal' "
                              "AND coalesce(json_extract(info,'$.role'),'')<>'' ORDER BY strength DESC LIMIT 200").fetchall()
        people = [f"{r['name']} ({info['role']})" for r in rows if graph.own_life(info := json.loads(r['info'] or '{}'))]
        bits.append('people of their own life: ' + ', '.join(people[:PEOPLE]) if people else '')
    return '; '.join(b for b in bits if b)


def best(facts, fits, at):
    """The facts that are about no one else (with_about), best first. fits: {fact id: 0-1, how well it fits the question}."""
    own = [f for f in facts if not f.get('about') and not f.get('who')]
    return sorted(own, key=lambda f: (-(fits.get(f['id'], 0) + COUNTS * fact_weight(f, at)), -f['id']))[:FACTS]


def message(kind, day, own=False):
    """A message as one says it: "an email of 2026-12-05"."""
    service = str(kind).split('.')[0]
    said = 'email' if service in MAIL else NAMES.get(service, service.capitalize()) + ' message'
    return ('their own ' if own else 'an ' if said[0] in 'aeiou' else 'a ') + said + (f' of {str(day)[:10]}' if day else '')


def imported(fact):
    return str(fact.get('source') or '').startswith('import:')


def came_from(db, facts):
    """{fact id: where it was learned, in a few words}, only for what is known: never a guess."""
    out, todos = {}, {}
    for f in facts:
        source, decision = str(f.get('source') or ''), str(f.get('decision_id') or '')
        if imported(f):
            out[f['id']] = 'an import from ' + IMPORTED_FROM.get(source[7:], 'another AI')
        elif source.startswith('ai:'):
            out[f['id']] = ' '.join(source[3:].replace('<', '').replace('>', '').split())[:60] + ', a connected AI'
        elif source in TOLD_AN_AI:
            out[f['id']] = f"what they told {'ChatGPT' if source.endswith('chatgpt') else 'Claude'} on {decision.split(':')[1]}"
        elif decision.startswith('history:'):
            out[f['id']] = message(source.partition(':')[2] or 'mail', decision.split(':')[1], own=True)
        elif f.get('suggestion_id'):
            todos.setdefault(f['suggestion_id'], []).append(f['id'])
    if todos:
        for r in db.execute('SELECT s.id,e.kind,e.occurred_at FROM suggestions s JOIN events e ON e.id=json_extract(s.event_ids,\'$[0]\') '
                            'WHERE s.id IN (SELECT value FROM json_each(?)) AND e.deleted=0', (json.dumps(sorted(todos)),)):
            for i in todos[r['id']]:
                out[i] = 'work on ' + message(r['kind'], r['occurred_at'])
    return out
