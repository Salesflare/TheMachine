"""What the owner and their Machine said last in its Telegram bot (table telegram_said, sealed: message_seal.DERIVED), so the chat goes on
after a restart. A message is kept before it is answered; what was cut off is answered at the next start. Rows go after KEPT_DAYS."""
import datetime as dt

from machine import timeutil

KEPT_DAYS = 7
AGAIN_MINUTES = 10  # a message a restart cut off is still answered while it is this young
ASKED_HOURS = 3
TURNS = 6           # what a new message goes on from


def ensure(db):
    db.execute('CREATE TABLE IF NOT EXISTS telegram_said(id TEXT PRIMARY KEY,owner_wrote TEXT NOT NULL,machine_wrote TEXT,suggestion_id TEXT,at TEXT NOT NULL)')


def _ago(**kw):
    return (timeutil.clock() - dt.timedelta(**kw)).astimezone(dt.timezone.utc).isoformat(timespec='seconds')


def add(db, ident, asked):
    """False for a message that was answered already."""
    db.execute('DELETE FROM telegram_said WHERE at<?', (_ago(days=KEPT_DAYS),))
    db.execute('INSERT OR IGNORE INTO telegram_said(id,owner_wrote,at) VALUES(?,?,?)', (ident, asked, _ago()))
    return db.execute('SELECT 1 FROM telegram_said WHERE id=? AND machine_wrote IS NULL', (ident,)).fetchone() is not None


def answered(db, ident, words, suggestion_id=None):
    db.execute('UPDATE telegram_said SET machine_wrote=?,suggestion_id=? WHERE id=?', (words, suggestion_id, ident))


def before(db, ident):
    """The turns before this one, oldest first: (asked, answered, the to-do it became)."""
    rows = db.execute('SELECT owner_wrote,machine_wrote,suggestion_id FROM telegram_said WHERE id<>? AND machine_wrote IS NOT NULL ORDER BY rowid DESC LIMIT ?', (ident, TURNS)).fetchall()
    return [tuple(r) for r in reversed(rows)]


def asked_for(db):
    """The to-dos the owner's words here made or went on with these hours: what comes of them goes to this chat, whatever the hour."""
    return [r[0] for r in db.execute('SELECT DISTINCT suggestion_id FROM telegram_said WHERE suggestion_id IS NOT NULL AND at>=?', (_ago(hours=ASKED_HOURS),))]


def cut_off(db):
    return [tuple(r) for r in db.execute('SELECT id,owner_wrote FROM telegram_said WHERE machine_wrote IS NULL AND at>=? ORDER BY rowid', (_ago(minutes=AGAIN_MINUTES),))]


def drop(db, ident):
    """It failed and they were told: not something to go on from."""
    db.execute('DELETE FROM telegram_said WHERE id=?', (ident,))


def clear(db):
    db.execute('DELETE FROM telegram_said')
