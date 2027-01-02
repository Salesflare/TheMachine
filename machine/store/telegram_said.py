"""What the owner and their Machine said last in its Telegram bot (table telegram_said, sealed: message_seal.DERIVED), so the chat goes on
after a restart. A message is kept as it comes in, before Telegram hears that we have it; what was cut off is answered at the next start.
`state` is about the answer: 'owed' until it goes, 'sending' while it does, 'cut' when that ended without Telegram's word on it (it may have
it: never sent again, but the owner is told so), 'unsure' once they were, else empty. A row
with no words of the owner's is nothing to go on from. Rows go after KEPT_DAYS."""
import datetime as dt
import json

import timeutil

KEPT_DAYS = 7
AGAIN_HOURS = 24    # what was cut off is still answered while it is this young: as long as Telegram keeps a message for us
ASKED_HOURS = 3
TURNS = 6           # what a new message goes on from


def ensure(db):
    db.execute('CREATE TABLE IF NOT EXISTS telegram_said(id TEXT PRIMARY KEY,owner_wrote TEXT NOT NULL,machine_wrote TEXT,suggestion_id TEXT,at TEXT NOT NULL,state TEXT)')
    if 'state' not in {r[1] for r in db.execute('PRAGMA table_info(telegram_said)')}:
        db.execute('ALTER TABLE telegram_said ADD COLUMN state TEXT')


def _ago(**kw):
    return (timeutil.clock() - dt.timedelta(**kw)).astimezone(dt.timezone.utc).isoformat(timespec='seconds')


def add(db, ident, asked):
    """False for a message that was answered already."""
    db.execute('DELETE FROM telegram_said WHERE at<?', (_ago(days=KEPT_DAYS),))
    db.execute('INSERT OR IGNORE INTO telegram_said(id,owner_wrote,at) VALUES(?,?,?)', (ident, asked, _ago()))
    return db.execute('SELECT 1 FROM telegram_said WHERE id=? AND machine_wrote IS NULL', (ident,)).fetchone() is not None


def came(db, ident, asked):
    """Keeps a message as it came in. False for one that is here already: Telegram gives it again after a restart."""
    there = db.execute('SELECT 1 FROM telegram_said WHERE id=?', (ident,)).fetchone()
    add(db, ident, asked)
    return not there


def waits(db, ident):
    return db.execute('SELECT 1 FROM telegram_said WHERE id=? AND machine_wrote IS NULL', (ident,)).fetchone() is not None


def asks(db, ident, asked, others=()):
    """What it asks, once that is known. `others` were sent with it and are part of it now."""
    db.execute('UPDATE telegram_said SET owner_wrote=? WHERE id=?', (asked, ident))
    db.execute("UPDATE telegram_said SET owner_wrote='',machine_wrote='' WHERE id IN (SELECT value FROM json_each(?))", (json.dumps(list(others)),))


def along(db, ident, more):
    """What goes with the answer, kept with what they asked: what it stands on (rests), as they may ask how it knows, and the sticker."""
    row = db.execute('SELECT owner_wrote FROM telegram_said WHERE id=?', (ident,)).fetchone()
    if row and row[0]:
        db.execute('UPDATE telegram_said SET owner_wrote=? WHERE id=?', (json.dumps({**json.loads(row[0]), **more}), ident))


def answered(db, ident, words, suggestion_id=None, state=None):
    db.execute('UPDATE telegram_said SET machine_wrote=?,suggestion_id=?,state=? WHERE id=?', (words, suggestion_id, state, ident))


def mark(db, ident, state):
    db.execute('UPDATE telegram_said SET state=? WHERE id=?', (state, ident))


def owe(db, ident, words, suggestion_id=None):
    """A further answer to this message, still to go. In place of one that waits to go or may not have arrived. False when one is on its way right now, or the message isn't known."""
    return db.execute("UPDATE telegram_said SET machine_wrote=?,suggestion_id=?,state='owed' WHERE id=? AND state IS NOT 'sending'", (words, suggestion_id, ident)).rowcount == 1


def told(db, ident):
    """With Chat on, its words are kept there (machine/store/main_chat.py): here only which message it was, and its to-do."""
    db.execute("UPDATE telegram_said SET owner_wrote='',machine_wrote='' WHERE id=?", (ident,))


def owed(db):
    """Answers that still go, and those the owner is still to hear about."""
    return [r[0] for r in db.execute("SELECT id FROM telegram_said WHERE state IN ('owed','cut') AND at>=? ORDER BY rowid", (_ago(hours=AGAIN_HOURS),))]


def to_tell(db, ident):
    """(the answer, the to-do it became, what they asked, its state), or None when it isn't owed any more."""
    return db.execute("SELECT machine_wrote,suggestion_id,owner_wrote,state FROM telegram_said WHERE id=? AND state IN ('owed','cut')", (ident,)).fetchone()


def on_its_way(db, ident):
    """Whether its first answer is being made or sent right now: a further one waits for that."""
    return db.execute("SELECT 1 FROM telegram_said WHERE id=? AND (machine_wrote IS NULL OR state='sending')", (ident,)).fetchone() is not None


def take(db, ident, was):
    """Whoever gets True sends it, and nobody else: one write, and only while the row is still what to_tell gave them (was)."""
    db.execute('BEGIN IMMEDIATE')
    row = db.execute('SELECT machine_wrote,suggestion_id,owner_wrote,state FROM telegram_said WHERE id=?', (ident,)).fetchone()
    return bool(row) and tuple(row) == tuple(was) and db.execute('UPDATE telegram_said SET state=? WHERE id=? AND state=?', ('unsure' if was[3] == 'cut' else 'sending', ident, was[3])).rowcount == 1


def before(db, ident, hours=None):
    """The turns before this one, oldest first: (asked, answered, the to-do it became). hours: only those of the last ones."""
    rows = db.execute('SELECT owner_wrote,machine_wrote,suggestion_id FROM telegram_said WHERE id<>? AND machine_wrote IS NOT NULL AND at>=? ORDER BY rowid DESC LIMIT ?', (ident, _ago(hours=hours) if hours else '', TURNS * 5)).fetchall()
    return [tuple(r) for r in rows if r[0]][:TURNS][::-1]


def last_todo(db, ident):
    """The to-do of the message before this one, when its words are kept in Chat (told)."""
    row = db.execute("SELECT suggestion_id FROM telegram_said WHERE id<>? AND machine_wrote IS NOT NULL AND (suggestion_id IS NOT NULL OR owner_wrote<>'') ORDER BY rowid DESC LIMIT 1", (ident,)).fetchone()
    return row[0] if row else None


def asked_for(db):
    """The to-dos the owner's words here made or went on with these hours: what comes of them goes to this chat, whatever the hour."""
    return [r[0] for r in db.execute('SELECT DISTINCT suggestion_id FROM telegram_said WHERE suggestion_id IS NOT NULL AND at>=?', (_ago(hours=ASKED_HOURS),))]


def sends_cut_off(db):
    """At a start: what was on its way as the app ended."""
    db.execute("UPDATE telegram_said SET state='cut' WHERE state='sending'")


def cut_off(db):
    return [tuple(r) for r in db.execute('SELECT id,owner_wrote FROM telegram_said WHERE machine_wrote IS NULL AND at>=? ORDER BY rowid', (_ago(hours=AGAIN_HOURS),))]


def drop(db, ident):
    """It failed and they were told: not something to go on from."""
    db.execute('DELETE FROM telegram_said WHERE id=?', (ident,))


def forget(db):
    """Somebody else is in the chat from now on: nothing said there, or still to be said, is theirs."""
    ensure(db)
    db.execute('DELETE FROM telegram_said')


def clear(db):
    """A new chat: nothing said before is gone on from. An answer that is still on its way goes."""
    db.execute("DELETE FROM telegram_said WHERE machine_wrote IS NOT NULL AND state IS NOT 'owed'")
    db.execute("UPDATE telegram_said SET owner_wrote='' WHERE state='owed'")
