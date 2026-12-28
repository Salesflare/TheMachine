"""A review's to-do saves (suggest): a dedupe_key it left out is made from the to-do's source message, arguments it got
wrong are told back in words it can act on, and a save that failed keeps its messages out of reviewed, so the next
review tries them again (finish_analysis) instead of marking them done with no to-do."""
import datetime as dt
import json
import re

from machine.store import browsing_refs
from timeutil import now


# A failed save older than this no longer holds its messages back: the review that hit it is long over.
FAILED_HOURS = 6

# After this many failed saves a message is reviewed like any other: a save that keeps failing doesn't come back forever.
# Held-back messages don't count as the review's own deferrals, so they are never set aside (SET_ASIDE_AFTER) for it.
MAX_TRIES = 3

# How suggest's "read what came after the evidence first" starts (assistant.py): a step of the review, not a failed save.
GUIDANCE = 'Something happened after this to-do'

# How suggest's "this to-do rests on automated mail alone" starts (machine/app/review_saves.py): a step too.
AUTOMATED_GUIDANCE = 'This to-do rests only on automated mail'

# An alert can be useful for health without being evidence for a to-do.
GATEWAY_GUIDANCE = (
    'The Gateway alert does not verify that the named Telegram message is unanswered. Leave out the alert and '
    'revise the to-do only if the other messages support it, or make no to-do.'
)

# How suggest says that messages about someone else were put on a to-do (machine/app/review_saves.py, own_todo).
OTHERS_GUIDANCE = 'Not saved: these messages are about someone else'

# How Store.suggest says a title or body is too long.
TOO_LONG = 'Keep it simple: title under'

# Every answer of suggest that is a step of the review, never a failed save.
STEPS = (GUIDANCE, AUTOMATED_GUIDANCE, GATEWAY_GUIDANCE, OTHERS_GUIDANCE)

# What a to-do can do without: a refusal of one of these starts with its name (due must be, card_id must be). A wrong one costs
# itself, never the to-do: told back once to be put right, then left out. One about the hand-over is left out at once.
EXTRAS = ('handoff_to', 'due', 'when', 'waiting_on', 'awaiting_event_id', 'card_id', 'based_on', 'done_check', 'done_when', 'expires_at', 'expires_what')
PAIR = ('expires_at', 'expires_what')
TITLE, BODY = 90, 700  # as Store.suggest takes them


def ensure(db):
    db.execute('CREATE TABLE IF NOT EXISTS review_save_failures(event_id INTEGER PRIMARY KEY, failed_at TEXT NOT NULL, error TEXT NOT NULL, '
               'tries INTEGER NOT NULL DEFAULT 1, held_at TEXT)')
    columns = {r[1] for r in db.execute('PRAGMA table_info(review_save_failures)')}
    if 'tries' not in columns:
        db.execute('ALTER TABLE review_save_failures ADD COLUMN tries INTEGER NOT NULL DEFAULT 1')
    if 'held_at' not in columns:
        db.execute('ALTER TABLE review_save_failures ADD COLUMN held_at TEXT')


def slug(text, words=6):
    return '-'.join(re.findall(r'[a-z0-9]+', str(text).lower())[:words]) or 'todo'


def derived_key(db, event_ids, title):
    """account:thread:title-words, from the first message of the to-do's evidence: the same matter in the same thread
    gets the same key, so a later review updates its to-do instead of making a second one."""
    row = db.execute("SELECT account_id,source_id,metadata FROM events WHERE id IN (SELECT value FROM json_each(?)) ORDER BY id LIMIT 1",
                     (json.dumps(list(event_ids)),)).fetchone()
    if not row:
        return None
    try:
        thread = (json.loads(row['metadata'] or '{}') or {}).get('thread_id')
    except (ValueError, AttributeError):
        thread = None
    return f"{row['account_id']}:{thread or row['source_id']}:{slug(title)}"


def ready(db, args):
    """The suggest args with a dedupe_key; a ValueError that says what to change when they can't make a to-do."""
    if not isinstance(args, dict):
        raise ValueError('suggest takes args {"title", "body", "event_ids", "dedupe_key"}')
    ids = args.get('event_ids')
    if not isinstance(ids, list) or not ids or not all(isinstance(i, int) and not isinstance(i, bool) for i in ids):
        raise ValueError('suggest needs event_ids: the ids of the messages this to-do comes from, as a list of numbers')
    missing = [k for k in ('title', 'body') if not isinstance(args.get(k), str) or not args[k].strip()]
    if missing:
        hint = ' Put the to-do in title and body, not in suggestion.' if 'suggestion' in args else ''
        raise ValueError(f"suggest needs {' and '.join(missing)}: a short title and a body of about three sentences.{hint}")
    known = {r[0]: r[1] for r in db.execute("SELECT id,kind FROM events WHERE id IN (SELECT value FROM json_each(?))", (json.dumps(list(ids)),))}
    if set(ids) - set(known):
        raise ValueError(f'Unknown event_ids {sorted(set(ids) - set(known))}: use the ids begin_analysis or events gave you')
    browsing_refs.refuse(db, ids, ValueError)
    if isinstance(args.get('dedupe_key'), str) and args['dedupe_key'].strip():
        return args
    return {**args, 'dedupe_key': derived_key(db, ids, args['title'])}


def shorter(text, most):
    return text if len(text) <= most else (text[:most].rpartition(' ')[0] or text[:most]).rstrip(' ,;:-')


def their_deadline(args):
    """A follow-up on someone's promise that lost its message: due is their deadline, not the owner's, so it says when to show the
    to-do, the morning after as Store.suggest does. Else "it hasn't arrived" would show before it was due."""
    try:
        after = dt.date.fromisoformat(args['due']) + dt.timedelta(days=1)
    except (KeyError, TypeError, ValueError, OverflowError):
        return args
    less = {k: v for k, v in args.items() if k != 'due'}
    return {**less, 'when': after.isoformat()} if args.get('when') in (None, 'now', 'digest') else less


def without(db, args, error):
    """(the suggest args without what this refusal is about, its name), or None when it goes back to the review: the first time,
    or a refusal that is about the to-do itself (someone else's to answer, the same matter as another)."""
    name = str(error).split(' ', 1)[0]
    if name not in EXTRAS and not str(error).startswith(TOO_LONG):
        return None
    if name != 'handoff_to':
        ensure(db)
        if not db.execute('SELECT 1 FROM review_save_failures WHERE event_id IN (SELECT value FROM json_each(?))', (json.dumps(args['event_ids']),)).fetchone():
            return None
    if name in EXTRAS:
        gone = PAIR if name in PAIR else (name,)  # either one alone would be refused again, and the to-do with it
        if not any(k in args for k in gone):
            return None
        less = {k: v for k, v in args.items() if k not in gone}
        return (their_deadline(less) if name == 'awaiting_event_id' else less), name
    short = {**args, 'title': shorter(args['title'], TITLE), 'body': shorter(args['body'], BODY)}
    return (short, 'length') if short != args else None


def failed_since(db, event_ids, since):
    """{event_id} of these whose save failed (failed) at or after since: held back by take, not by the caller."""
    ensure(db)
    ids = [i for i in event_ids if isinstance(i, int) and not isinstance(i, bool)]
    if not ids:
        return set()
    return {r[0] for r in db.execute("SELECT event_id FROM review_save_failures WHERE event_id IN (SELECT value FROM json_each(?)) AND failed_at>=?",
                                     (json.dumps(list(ids)), since))}


def failed(db, event_ids, error):
    """A save for these messages didn't go through: they stay out of reviewed until one does."""
    ids = [i for i in event_ids if isinstance(i, int) and not isinstance(i, bool)] if isinstance(event_ids, list) else []
    if ids:
        ensure(db)
        db.executemany('INSERT INTO review_save_failures(event_id,failed_at,error) VALUES(?,?,?) ON CONFLICT(event_id) DO UPDATE SET '
                       'failed_at=excluded.failed_at,error=excluded.error,tries=tries+1',
                       [(i, now(), str(error)[:200]) for i in ids])


def saved(db, event_ids):
    ensure(db)
    db.executemany('DELETE FROM review_save_failures WHERE event_id=?', [(i,) for i in event_ids])


def take(db, event_ids, since):
    """{event_id} of these whose last save failed since then and not held back for that failure yet: each failure holds
    them back once, up to MAX_TRIES failures. The records stay (with their tries) until a save goes through."""
    ensure(db)
    if not event_ids:
        return set()
    held = {r[0] for r in db.execute("SELECT event_id FROM review_save_failures WHERE event_id IN (SELECT value FROM json_each(?)) AND failed_at>=? "
                                     "AND failed_at>coalesce(held_at,'') AND tries<=?", (json.dumps(list(event_ids)), since, MAX_TRIES))}
    db.execute('UPDATE review_save_failures SET held_at=? WHERE event_id IN (SELECT value FROM json_each(?))', (now(), json.dumps(list(event_ids))))
    return held
