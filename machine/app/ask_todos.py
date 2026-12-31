"""The owner's open to-dos that a question of Ask is about (machine/app/ask_memory.py todos). "When is my dentist appointment?" was answered
with nothing found, while a to-do said it had to move and to which days: a to-do often holds what its message says in other words.

Found by plain words, without a model turn or an embedding: those the owner typed, and those the first turn gave for its subject, also in
other languages; and those made from one of the messages the search found first. Only of the area in view: Work never shows a personal
to-do, nor one made from a thread judged to be about the owner's own life."""
import json

from machine import todo_states
from machine.app import ai_drafts
from machine.store.decisions import owner_area_open
from machine.store.facts import suggestion_scope

TODOS = 3
MESSAGES = 1        # of the best messages found, the to-dos made from them
LONG = 5            # letters of a word of the question that counts by itself in a title: which of them are filler is only known in some languages
CHARS = 900         # of the block, beside what the other blocks get
TEXT_CHARS = 300    # of what one says
HEAD = ("T: a to-do on their list, open unless it says otherwise. What it says of who, what and when counts like a message. A message drafted there is not sent until it says so.")
DONE = ('done', 'dismissed')
DRAFT = {'not_sent': 'its message is drafted, not sent', 'scheduled': 'its message is planned, not sent yet', 'waiting_to_send': 'its message is about to go, not sent yet',
         'sending': 'its message is about to go, not sent yet', 'not_confirmed': 'its message was sent off, but whether it arrived is not known',
         'failed': 'its message is drafted, but sending it failed: not sent', 'cancelled': 'its message is drafted, not sent'}


def standing(t):
    """How a to-do stands, its message with it: sent only by the send itself (ai_drafts.outcomes), never by the to-do's own state."""
    status, draft = t['status'].replace('_', ' '), t.get('draft') or {}
    if draft.get('sent'):
        return f"{status}, its message was sent on {str(draft.get('sent_at'))[:10]}"
    if t['status'] in DONE:  # they may have sent it themselves, elsewhere: HEAD says what done means
        return f'{status}, no longer open'
    return ('open, ' if t['status'] == 'prepared' and draft else status + ', ' if draft else status) + (DRAFT.get(draft.get('state'), DRAFT['not_sent']) if draft else '')


def _made_from(row):
    return {i for i in json.loads(row['event_ids'] or '[]') if isinstance(i, int)}


def _in_view(app, db, rows, about):
    """Those of the area in view (App.ai_sees has the same rule for a connected AI)."""
    area = about['area']
    if not area:
        return rows
    configured = app.config.get('accounts', [])
    rows = [r for r in rows if suggestion_scope(r['account_ids'], configured, r['area']) == area and not owner_area_open(db, r['id'])]
    events = [dict(r) for r in db.execute('SELECT id,kind,metadata FROM events WHERE id IN (SELECT value FROM json_each(?))',
                                          (json.dumps(sorted(set().union(*map(_made_from, rows)))),))]
    held = {e['id'] for e in events} - {e['id'] for e in about['keep'](events)}
    return [r for r in rows if not held & _made_from(r)]


def matching(app, about, distinct):
    """The open to-dos the question is about, best first, each with 'standing'. distinct: a text's words that say what it is about
    (ask_memory._distinct). One counts when it has at least half of the words of the question or of its subject, when its title has
    a long word of it or another word for the subject, or when it was made from one of the best messages. Asked about by what
    someone is ("my hairdresser"), it also has a word for that: another appointment is not theirs."""
    subject, *words = about.get('looked') or ('',)
    asked, other = [w for w in (distinct(about['question']), distinct(subject)) if w], distinct(' '.join(words))
    other |= {w for w in set().union(*asked) if len(w) >= LONG}
    whose = distinct(' '.join(about.get('whose') or ()))
    best = set(about['best'][:MESSAGES])

    def score(row):
        title = distinct(row['title'] or '')
        said = title | distinct(row['body'] or '')
        if whose and not whose & said:
            return 0
        share = max((len(w & said) / len(w) for w in asked), default=0)
        share = share if share >= .5 else 0
        named = len(title & set().union(other, *asked))
        return (share + min(named, 3) / 3 if share or named and title & other else 0) or (.1 if best & _made_from(row) else 0)
    with app.store.connect() as db:
        rows = [dict(r) for r in db.execute('SELECT * FROM suggestions WHERE status IN (SELECT value FROM json_each(?)) ORDER BY created_at DESC,id',
                                            (json.dumps(todo_states.OPEN),))]
        scored = sorted(((s, n, r) for n, r in enumerate(rows) if (s := score(r))), key=lambda x: (-x[0], x[1]))
        found = _in_view(app, db, [r for _, _, r in scored], about)[:TODOS]
        if not found:
            return []
        states, drafts = app.ai_states(db, found), ai_drafts.for_todos(db, found, app.store.accounts)
    return [{**r, 'standing': standing({'status': states[r['id']], 'draft': drafts.get(r['id'])})} for r in found]
