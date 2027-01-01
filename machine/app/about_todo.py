"""Which to-do a message of the owner's is about (machine/app/owner_turn.py): by what it means, not the one that happens to be open.

The first reply of the turn says it (`todo`), from their open to-dos and what was said before, also by the voice: "sure" goes with what it
was an answer to. About none of them, it is a new to-do with a title of its own. Before that one is made, the open to-dos that sound like it get
the question a review's new to-do gets (machine/prompts/same_ask.py), so the same thing isn't on their list twice."""
from machine import ai_access, todo_states
from machine.app import same_ask, which_todo
from machine.owner_error import OwnerError
from machine.prompts.same_ask import same_ask_answer, same_ask_prompt
from machine.text import clamp

LISTED = 80          # open to-dos that go with a message, the newest
TITLE, ASK = 80, 600  # characters
KEYS = ', "todo": id or null, "title": string or null, "ask": string or null'
LINES = (
    'Asking how something stands or what it needs from them is a "question", also when it goes back to another to-do or corrects what they asked ("no, I mean the other one"). Marking a to-do done, snoozing, '
    'dismissing, renaming or moving it is one too, with that call in this reply: never "work" or "more".',
    'todo: the id of the open to-do it is about, in every reply, also with a question or a call, by its subject, never just because it is the one that was last open. A "sure", "do that" or another short answer is about what was '
    'last said or offered to them: an offer for another subject is about that other to-do. When one of their open to-dos is already for the same thing, it is that one, also when they don\'t say so. '
    'null when none is about it: a new one is then made. Never put two subjects on one to-do. When two could be meant and nothing tells which, is is "question", and your answer asks which one, in one short question.',
    'title: with work and no todo, what needs doing, as a person writes it on a list: 2 to 8 words, in the language of their message. Never their sentence.',
    'ask: with work or more, what they want done now, so that someone who heard nothing else understands it: one or two sentences in their language, with what "that", "it" or "sure" stands for. Only this '
    'request: nothing that was asked or answered before, and nothing of another subject.')


def open_ones(app):
    """Their open to-dos, the newest first: [{'id', 'title', 'body', 'status'}]."""
    with app.store.connect() as db:
        rows = db.execute('SELECT id,title,body,status FROM suggestions ORDER BY created_at DESC').fetchall()
    return [dict(r) for r in rows if r['status'] in todo_states.OPEN]


def lines(app, listed=True):
    """What the first reply is told. listed: with the open to-dos; a call has them with it already (talk_codex.talk_list)."""
    there = open_ones(app)[:LISTED] if listed else []
    return [*LINES, *(['Their open to-dos, id and title: ' + ai_access.untrusted('\n'.join(f"{r['id']} {clamp(r['title'], 100)}" for r in there), 'messages')] if there else [])]


def of(app, first, card):
    """The to-do that the first reply says it is about, or None for a new one. A reply that doesn't say (`todo` left out): the one under way, for "more"."""
    if 'todo' not in first:
        return card if first.get('is') == 'more' else None
    return next((r for r in open_ones(app) if r['id'] == str(first['todo'] or '')), None)


def subject(app, found, text):
    """The id of the to-do a call goes on about after this: as the reply says, else the only one whose title has a word of theirs that no other has (small
    models leave it out). None when it was about something else."""
    there = open_ones(app)
    if isinstance(found.get('todo'), str) and any(r['id'] == found['todo'] for r in there):
        return found['todo']
    hits = {r['id']: which_todo.named(which_todo.words(text), which_todo.words(r['title'], title=True)) for r in there} if 'todo' not in found else {}
    only = [i for i, ws in hits.items() if ws - set().union(*(w for j, w in hits.items() if j != i))]
    return only[0] if len(only) == 1 else None


def said(first):
    """(title, ask) as the first reply gives them, in one line each; '' without."""
    flat = lambda key, most: clamp(' '.join(ai_access.unmarked(first[key]).split()), most) if isinstance(first.get(key), str) else ''  # noqa: E731
    ask = flat('ask', ASK)
    return flat('title', TITLE).rstrip('.') or clamp(ask, TITLE).rstrip('.'), ask


def meant(text, ask):
    """What goes to the to-do's run beside their own words when those don't say it by themselves ("Sure"), or ''. Never as their words: a send or another
    step that waits for their OK is judged by what they said alone (machine/action_basis.py)."""
    return ask if ask and ask.rstrip('.').casefold() != text.strip().rstrip('.').casefold() else ''


def same(app, title, ask):
    """The open to-do that is for the very same thing, or None: only those with a word of it are asked about."""
    said_ = which_todo.words(f'{title} {ask}')
    near = [(len(which_todo.named(said_, which_todo.words(r['title'], title=True))), r) for r in open_ones(app)]
    found = [r for n, r in sorted((x for x in near if x[0]), key=lambda x: -x[0])[:same_ask.PAIRS]]
    if not found:
        return None
    new = {'title': title or clamp(ask, TITLE), 'body': ask}
    answers = same_ask.asked(app, [same_ask_prompt([('The owner', ask or title)], new, {**r, 'body': r['body'] or ''}) for r in found])
    return next((r for r, a in zip(found, answers) if same_ask_answer(a)), None)


def only_once(app, connection, text):
    """Before a tool adds a to-do (App.ai_tool_create_todo): what it says fits, and in the owner's own chat nothing open is for the same."""
    if len(text) > 2000:
        raise ValueError('Keep it under 2000 characters')
    if connection.get('owner_surface') and (there := same(app, '', text)):
        raise OwnerError(f"Nothing was added: their open to-do {there['id']} is for the same: {ai_access.untrusted(there['title'], 'messages')}. Go on with that one, and tell them it is on their list.")
