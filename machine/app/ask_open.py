"""What is still open, for a question of Ask about no one in particular: who they still wait for ("theirs"), or what they still have to do or promised
and who waits for them ("mine"). Searched by its words, "Who am I still waiting for?" found a shop's "we are waiting for you": no message says that it waits.

Which of the two it asks is the first turn's word (search/ask.py plan, "open"), in any language. What is open the Machine knows already: promises not
kept yet, to-dos that wait on someone or on them, and conversations whose last word is theirs, or someone else's. Whether such a last word still needs an
answer is for the answer's turn to read, not for a list of words."""
import datetime as dt
import json

from machine import cards, kinds, todo_states
from machine.app import ask_todos
from machine.search import embeddings, newest
from machine.shared_graph import private
from machine.store import review
from timeutil import now

SIDES = ('theirs', 'mine')
LOOKED = 2000        # newest messages, without their text
DAYS = 30            # a question of longer ago is no longer waited for
CONVERSATIONS = 16   # the newest ones that end with the side asked about
PROMISES, TODOS = 10, 10
ROOM = {'promises': 1800, 'todos': 1800}  # of the prompt: a question like this has no other blocks


def last_words(app, area, side, mine, days=None):
    """The last message of each conversation that ends with theirs (side 'theirs': someone else is to answer) or with someone else's, newest first."""
    accounts, of = app.search_ask_within(area), list(kinds.of(family=kinds.MAIL) + kinds.of(family=kinds.CHAT))
    if not accounts:
        return []
    after = days[0] if days else (dt.datetime.fromisoformat(now()) - dt.timedelta(days=DAYS)).isoformat()
    until = min(now(), days[1] or now()) if days else now()
    seen, ids = set(), []
    with app.store.connect() as db:
        found = embeddings.seen_first(db, lambda most: newest.first_ids(db, accounts, of, most, after=after, before=until + ' '), LOOKED)
        rows = {r['id']: r for r in db.execute('SELECT id,kind,title,metadata FROM events WHERE id IN (SELECT value FROM json_each(?))', (json.dumps(found),))}
    for i in found:
        row, meta = rows[i], json.loads(rows[i]['metadata'] or '{}')
        talk = private.unit_of(row['kind'], meta, i)
        if talk in seen:
            continue
        seen.add(talk)
        if mine(meta) == (side == 'theirs') and not review.bulk_kind(row['kind'], meta, row['title']):
            ids.append(i)
    got = app.store.events(accounts, event_ids=ids[:CONVERSATIONS * 2], kinds=of) if ids else []
    return app.search_ask_keep(sorted(got, key=lambda r: r['occurred_at'], reverse=True), area)[:CONVERSATIONS]


def todos(app, about):
    """(the open to-dos that wait on someone else, or on them, newest first, each with 'standing'; how many more there are)."""
    section = 'waiting' if about['open'] == 'theirs' else 'foryou'
    with app.store.connect() as db:
        rows = [dict(r) for r in db.execute('SELECT * FROM suggestions WHERE status IN (SELECT value FROM json_each(?)) ORDER BY created_at DESC,id', (json.dumps(todo_states.OPEN),))]
        rows = ask_todos.in_view(app, db, [r for r in rows if cards.todo_section(r) == section], about)
    for r in rows:
        on = json.loads(r['outcome'] or '{}').get('waiting_on') if section == 'waiting' else ''
        r['standing'] = ('waits on someone else' + (f': {on}' if on else '')) if section == 'waiting' else 'open'
    return rows[:TODOS], max(0, len(rows) - TODOS)
