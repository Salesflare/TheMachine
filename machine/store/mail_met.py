"""Who the owner wrote to by mail, and when each address first wrote to them: what a review asks about people whose
question may have slipped (promises.slipped). Without it, each new name cost a read of every email.

- mail_met: one row per address per mail: in To of an email the owner sent (sent=1), or in From of one that came in
  (sent=0), and when. One per mail, not one per address, so a mail that goes takes only its own rows and the first
  date stays right.
- mail_met_left: the ranges of message ids not read yet. It starts as one range with everything, which never ends:
  new mail is always in it until it is read.

Filled a little at a time (step), never while a review or a first look runs. Triggers keep it right whoever writes:
a mail removed takes its rows along, and one whose sender, recipients or time changed is read again. An answer (met)
adds what is left to the rows, so it is the same at any moment of the filling. Derived only: rebuild() starts over
from the messages, and ensure() does that by itself when the table or a trigger was missing."""
import re

ADDRESS = re.compile(r'(?<![^\s<>"\',;])[^\s<>"\',;]+@[^\s<>"\',;]+')
PIECE = 500  # message ids per transaction: some 20 ms
END = 2 ** 62  # past every message id

_SENT = "instr({row}.metadata,'\"SENT\"')>0"
_WHO = "CASE WHEN json_valid({row}.metadata) THEN json_extract({row}.metadata,'$.{key}') END"
_CHANGED = ' OR '.join([f"{part.format(row='old', key=key)} IS NOT {part.format(row='new', key=key)}"
                        for part, key in ((_SENT, ''), (_WHO, 'from'), (_WHO, 'to'), ('{row}.kind', ''), ('{row}.occurred_at', ''))])
TABLES = (
    'CREATE TABLE IF NOT EXISTS mail_met(who TEXT NOT NULL,sent INTEGER NOT NULL,at TEXT NOT NULL,event_id INTEGER NOT NULL,'
    'PRIMARY KEY(who,sent,at,event_id)) WITHOUT ROWID',
    'CREATE INDEX IF NOT EXISTS mail_met_event ON mail_met(event_id)',
    'CREATE TABLE IF NOT EXISTS mail_met_left(first INTEGER PRIMARY KEY,last INTEGER NOT NULL)',
)
TRIGGERS = {
    'mail_met_gone': "CREATE TRIGGER mail_met_gone AFTER DELETE ON events WHEN old.kind='gmail.message' BEGIN "
                     'DELETE FROM mail_met WHERE event_id=old.id; END',
    'mail_met_changed': 'CREATE TRIGGER mail_met_changed AFTER UPDATE OF kind,occurred_at,metadata ON events '
                        f"WHEN (old.kind='gmail.message' OR new.kind='gmail.message') AND ({_CHANGED}) BEGIN "
                        'DELETE FROM mail_met WHERE event_id=old.id; INSERT OR IGNORE INTO mail_met_left(first,last) VALUES(new.id,new.id); END',
}
# Upper and lower case as SQLite's lower() has them
_MAIL = ("SELECT id,occurred_at,instr(metadata,'\"SENT\"')>0,lower(json_extract(metadata,'$.to')),lower(json_extract(metadata,'$.from')) "
         "FROM events WHERE kind='gmail.message' AND id BETWEEN ? AND ?")


def ensure(db):
    """The tables and triggers, at a start. Filled again from nothing when one of them was missing."""
    have = {r[0] for r in db.execute("SELECT name FROM sqlite_master WHERE name LIKE 'mail_met%'")}
    for sql in TABLES:
        db.execute(sql)
    for name, sql in TRIGGERS.items():
        if name not in have:
            db.execute(sql)
    if {'mail_met', 'mail_met_left', *TRIGGERS} - have:
        rebuild(db)


def rebuild(db):
    """Start over: nothing known, everything left to read."""
    db.execute('DELETE FROM mail_met')
    db.execute('DELETE FROM mail_met_left')
    db.execute('INSERT INTO mail_met_left(first,last) VALUES(1,?)', (END,))


def _rows(db, first, last):
    """(address, sent, at, message id) of the mail in a range of ids."""
    for event_id, at, sent, to, sender in db.execute(_MAIL, (first, last)):
        text = to if sent else sender
        for who in dict.fromkeys(ADDRESS.findall(text)) if isinstance(text, str) else ():
            yield who, int(sent), at, event_id


def step(db):
    """Read the next PIECE of what is left, in the caller's transaction. True when there may be more."""
    for first, last in db.execute('SELECT first,last FROM mail_met_left ORDER BY first').fetchall():
        to = db.execute('SELECT max(id) FROM (SELECT id FROM events WHERE id BETWEEN ? AND ? ORDER BY id LIMIT ?)', (first, last, PIECE)).fetchone()[0]
        if to is None and last == END:
            continue  # no new mail
        db.execute('DELETE FROM mail_met_left WHERE first=?', (first,))
        if to is not None:
            db.executemany('INSERT OR IGNORE INTO mail_met(who,sent,at,event_id) VALUES(?,?,?,?)', list(_rows(db, first, to)))
            if to < last:  # over a changed mail's own range that starts here: this one has it too
                db.execute('INSERT OR REPLACE INTO mail_met_left(first,last) VALUES(?,?)', (to + 1, last))
        return True
    return False


def met(db, people):
    """{address: (whether the owner sent it an email, when the first email from it came or None)}."""
    out = {}
    for who in people:
        wrote = db.execute('SELECT 1 FROM mail_met WHERE who=? AND sent=1 LIMIT 1', (who,)).fetchone()
        out[who] = [bool(wrote), db.execute('SELECT min(at) FROM mail_met WHERE who=? AND sent=0', (who,)).fetchone()[0]]
    for first, last in db.execute('SELECT first,last FROM mail_met_left').fetchall() if out else ():
        for who, sent, at, _ in _rows(db, first, last):
            if who in out:
                found = out[who]
                if sent:
                    found[0] = True
                elif found[1] is None or at < found[1]:
                    found[1] = at
    return {who: tuple(found) for who, found in out.items()}
