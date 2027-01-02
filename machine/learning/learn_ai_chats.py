"""Learning from what the owner told ChatGPT and Claude in the chats their browser extension brought in (machine/sources/ai_chats.py),
only when asked (`assistant learn older --source ai-chats`), on the ways of learn_older.py: its state, counts, stop and undo, under a
key of its own (KEY).

Only what the owner typed is read, never the AI's answers, and of a turn only its start and nothing pasted or quoted (_said). What
people type at an AI is mostly not about themselves, so the pass has a prompt of its own for these (history_notes.AI_CHATS) and a
note the check doesn't answer for is not kept. A note stays the owner's own (facts.only_you): never for a team or a connected AI.

Each chat keeps how far it was read (`seen`: a hash of the chat, the last turn's place), so asking again reads only what is new."""
import hashlib
import json

from machine.learning import history_notes, learn_older
from machine.sources import coding_chat_reader, coding_chats
from machine.text import clamp
import timeutil

KEY = learn_older.STATE + ':ai-chats'
TOOLS = {'coding-' + tool: tool for tool in coding_chats.CHAT_KINDS}  # never Claude Code or Codex
NAMES = {'chatgpt': 'ChatGPT', 'claude_ai': 'Claude'}
MOST = 5.0  # dollars at list price, the most one ask may take; 1 when it names none
SECONDS = 2  # after a pass, for each turn it read: 3,000 in some 4 hours. Reviews and everything asked go first anyway
LIST = {'gpt-6-luna': (0.1, 0.5), 'gpt-6.1-terra': (1, 5), 'gpt-6-sol': (2, 10), 'gpt-6.1-sol': (2, 10), 'gpt-6.2-sol': (2, 10)}  # dollars per million tokens, in and out (December 2026)
OTHER = (10, 50)  # a model not in LIST: as dear as the dearest one people usually pick, so it stops early, never late
TURN = (195, 135)  # tokens in and out of one turn, with its share of the instructions and checks (measured on made-up chats)

PRIVATE_TURN = (135, 100)  # more of them with private matters read along


def price(model, tokens):
    """What these (in, out) tokens cost at list price, in dollars."""
    return sum(n * r for n, r in zip(tokens, LIST.get(str(model or '').rsplit('/', 1)[-1], OTHER))) / 1e6


def _said(turns):
    """[(place, time, the owner's own words or '')] of a chat, oldest first. A long message comes as several turns with places
    that follow each other (ai_chats.notes): only its first is read, as what comes after may be the rest of something pasted."""
    out, before = [], None
    for place, at, role, text in sorted(turns, key=lambda t: t[0]):
        more = before == (place - 1, role)
        before = (place, role)
        if role != 'owner':
            continue
        own = '' if more else clamp('\n'.join(coding_chat_reader.owner_passages(text)), history_notes.CHARS).rstrip('…')
        out.append((place, at, own if learn_older._says(own) and not history_notes.nothing_in(own) else ''))
    return out


def unread(db, seen, most=None):
    """(rows, walked): the owner's turns not read yet, as rows of history_notes, the chat with the newest message first and
    each chat in order; and every turn passed on the way, [(chat, place, its row's key or None)]. most: rows."""
    chats = {}
    for r in db.execute('SELECT id,account_id,source_id,kind,occurred_at,ingested_at,metadata FROM events WHERE deleted=0 '
                        'AND account_id IN (SELECT value FROM json_each(?)) ORDER BY occurred_at DESC,id DESC', (json.dumps(sorted(TOOLS)),)):
        chat = hashlib.sha256(f"{r['account_id']}:{r['source_id'].partition(':')[0]}".encode()).hexdigest()[:16]
        meta = json.loads(r['metadata'] or '{}')
        turns = chats.setdefault(chat, {})
        for t in () if meta.get('coding_remote') else meta.get('coding_turns') or ():
            turns.setdefault(t[0], (t, r))
    rows, walked = [], []
    for chat, turns in chats.items():
        for place, at, said in _said([t for t, _ in turns.values()]):
            if place <= seen.get(chat, 0):
                continue
            event = turns[place][1]
            tool = TOOLS[event['account_id']]
            if said:
                if most is not None and len(rows) >= most:
                    return rows, walked
                rows.append({'key': f"{event['id']}-{place}", 'id': event['id'], 'account_id': event['account_id'], 'occurred_at': history_notes.utc_at(at) or event['occurred_at'],
                             'sent_at': event['occurred_at'], 'ingested_at': event['ingested_at'], 'kind': event['kind'], 'channel': tool, 'title': '', 'said': said,
                             'text': ' '.join(said.split()), 'to': NAMES[tool], 'heard': '', 'group': False, 'who': '', 'ai_chat': chat})
            walked.append((chat, place, rows[-1]['key'] if said else None))
    return rows, walked


def there(db, rows):
    """Whether every chat of these rows is still here: one deleted while it was read teaches nothing."""
    ids = {r['id'] for r in rows}
    return len(ids) == db.execute('SELECT count(*) FROM events WHERE deleted=0 AND account_id IN (SELECT value FROM json_each(?)) AND id IN (SELECT value FROM json_each(?))',
                                  (json.dumps(sorted(TOOLS)), json.dumps(sorted(ids)))).fetchone()[0]


def move(state, walked, read=()):
    """Each chat is read up to its first turn that was not."""
    seen, stuck = state.setdefault('seen', {}), set()
    for chat, place, key in walked:
        if key is not None and key not in read:
            stuck.add(chat)
        elif chat not in stuck:
            seen[chat] = place


def _turn(private):
    return [a + b for a, b in zip(TURN, PRIVATE_TURN)] if private else TURN


def estimate(store, model, private=False):
    """What reading everything that is new would take, in counts; nothing is sent."""
    with store.connect() as db:
        rows, _ = unread(db, learn_older.state(db, KEY).get('seen') or {})
    tokens = [len(rows) * n for n in _turn(private)]
    tokens[0] += sum(len(r['text']) for r in rows) // 3 * (2 if private else 1)
    return {'chats': len({r['ai_chat'] for r in rows}), 'turns': len(rows), 'tokens_in': tokens[0], 'tokens_out': tokens[1],
            'dollars': round(price(model, tokens), 3), 'model': model}


def start(store, most):
    if isinstance(most, bool) or not isinstance(most, (int, float)) or not 0 < most <= MOST:
        raise learn_older.OwnerError(f'Choose a limit up to ${MOST:.2f}')

    def change(s):
        learn_older.idle(s)
        s.update(state='running', why='', most=most, asked=0, started=timeutil.now(), ended=None, next='', tries=0, before=list(s.get('tokens') or (0, 0)))
    return learn_older._write(store, change, KEY)


def room(state, model, private=False):
    """How many turns still fit in the price this ask may take, twice what one is reckoned at."""
    used = [a - b for a, b in zip(state.get('tokens') or (0, 0), state.get('before') or (0, 0))]
    turn = _turn(private)
    one = price(model, [turn[0] + history_notes.CHARS // 3 * (2 if private else 1), turn[1]])
    return int((state['most'] - price(model, used)) / (2 * one))
