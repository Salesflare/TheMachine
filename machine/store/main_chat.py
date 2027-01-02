"""Chat: the one ongoing conversation between the owner and The Machine (table main_chat, sealed: message_seal.DERIVED), kept until they
delete a line or clear it. machine/app/main_chat.py answers in it.

One row per line. `who`: owner, machine, event (something that changed on a to-do, with its Undo), or fresh (a new start,
never shown). `via`: where it was said (app, telegram, slack; voice: aloud in the app).
`suggestion_id`: the to-do the line is about. `state` of an owner's line: 'waits' until it is answered, 'working' while the to-do it
started runs, 'needs' while it waits for a source to be connected (machine/app/ask_connect.py), else empty; of a changed to-do's event: 'gone' once the chat was cleared, as the to-do's own chat still says what changed there.
`data` (JSON): the reaction on it and whether that was an answer (react, counted, reacted, there: machine/app/chat_reactions.py), the files that came with it and what they say (read), what an answer rests on (rests), the to-dos whose card it shows
(cards), the rows under it that they can change (part: machine/app/answer_parts.py), and whether it asks to write the person of a picked time (offer; offer_of: on the answer to that), what to connect for it (connect; of the question: needs, went), and of an event the write its Undo takes back (write, undone; back: of the voice; rows: of those rows) and what changed, in a few words (note)."""
import datetime as dt
import json

import timeutil

TURNS = 12           # what a new message goes on from, at most
TURNS_AFTER = 2      # and after a day of silence
CHARS = 6000         # of those turns together
ANSWER_CHARS = 600   # of each earlier answer
SILENCE_HOURS = 24
PAGE = 60            # lines the page shows at a time
BACK_TO = 3000       # and at most, back to a line someone opens from its to-do
SEARCHED = 5000      # lines back that a look in what was said before goes
FOUND = 12           # and what it gives


def ensure(db):
    db.execute('CREATE TABLE IF NOT EXISTS main_chat(id INTEGER PRIMARY KEY AUTOINCREMENT,ident TEXT NOT NULL UNIQUE,at TEXT NOT NULL,who TEXT NOT NULL,'
               'via TEXT NOT NULL,text TEXT NOT NULL,suggestion_id TEXT,state TEXT,data TEXT)')
    db.execute('CREATE INDEX IF NOT EXISTS main_chat_card ON main_chat(suggestion_id) WHERE suggestion_id IS NOT NULL')
    db.execute("CREATE INDEX IF NOT EXISTS main_chat_state ON main_chat(state) WHERE state IS NOT NULL")


def _line(row):
    return {**dict(row), 'data': json.loads(row['data'] or '{}')}


def _lines(rows):
    return [_line(r) for r in rows]


def add(db, ident, who, text, *, via='app', suggestion_id=None, state=None, data=None, at=None):
    """The line's id; None when it is there already (the page sends a message again whose answer got lost)."""
    done = db.execute('INSERT OR IGNORE INTO main_chat(ident,at,who,via,text,suggestion_id,state,data) VALUES(?,?,?,?,?,?,?,?)',
                      (ident, at or timeutil.now(), who, via, text, suggestion_id, state, json.dumps(data) if data else None))
    return done.lastrowid if done.rowcount else None


def add_first(db, rows):
    """Lines from before Chat, oldest first: they go before all of it, with numbers below 0, so no message goes on from them (_fresh) and
    look_in_chat finds them."""
    first = min(0, db.execute('SELECT coalesce(min(id),0) FROM main_chat').fetchone()[0])
    db.executemany('INSERT OR IGNORE INTO main_chat(id,ident,at,who,via,text,suggestion_id,data) VALUES(?,?,?,?,?,?,?,?)',
                   [(first - len(rows) + n, r['ident'], r['at'], r['who'], r['via'], r['text'], r['suggestion_id'], json.dumps(r['data'])) for n, r in enumerate(rows)])


def line(db, number):
    row = db.execute("SELECT * FROM main_chat WHERE id=? AND state IS NOT 'gone'", (number,)).fetchone()
    return _line(row) if row else None


def around(db, number):
    """This line with the ones said before and after it, as they stand on the page: by when they were said (words on a call are kept a little later)."""
    rows = [*db.execute("SELECT * FROM main_chat WHERE state IS NOT 'gone' AND id<=? ORDER BY id DESC LIMIT 20", (number,)),
            *db.execute("SELECT * FROM main_chat WHERE state IS NOT 'gone' AND id>? ORDER BY id LIMIT 5", (number,))]
    return sorted(sorted(_lines(rows), key=lambda r: r['id']), key=lambda r: r['at'])


def by_ident(db, ident):
    row = db.execute("SELECT * FROM main_chat WHERE ident=? AND state IS NOT 'gone'", (ident,)).fetchone()
    return _line(row) if row else None


def fresh(db, ident):
    """/new in Telegram: nothing said before this is gone on from, in any place. The lines stay to read, and look_in_chat finds them."""
    db.execute("DELETE FROM main_chat WHERE state='gone' AND who='fresh'")
    add(db, ident, 'fresh', '', state='gone')


def _fresh(db):
    return db.execute("SELECT coalesce(max(id),0) FROM main_chat WHERE state='gone' AND who='fresh'").fetchone()[0]


def change(db, number, *, data=None, **columns):
    """Sets these columns; data goes over what is there."""
    if not db.in_transaction:
        db.execute('BEGIN IMMEDIATE')  # read and written as one: the page and a run may both change a line
    row = db.execute('SELECT text,suggestion_id,state,data FROM main_chat WHERE id=?', (number,)).fetchone()
    if not row:
        return
    new = {**dict(row), **columns}
    if data is not None:
        new['data'] = json.dumps({**json.loads(row['data'] or '{}'), **data})
    db.execute('UPDATE main_chat SET text=?,suggestion_id=?,state=?,data=? WHERE id=?', (new['text'], new['suggestion_id'], new['state'], new['data'], number))


def newest(db, who, via, fits):
    """The newest line of theirs that fits, in one place or (via None) in any. What a line says is sealed, so they are read here."""
    rows = db.execute("SELECT * FROM main_chat WHERE who=? AND (? IS NULL OR via=?) AND state IS NOT 'gone' ORDER BY id DESC LIMIT ?", (who, via, via, SEARCHED))
    return next((r for r in map(_line, rows) if fits(r)), None)


def said_after(db, number):
    """Whether the owner said something after this line, or started over."""
    return number <= _fresh(db) or db.execute("SELECT 1 FROM main_chat WHERE id>? AND who='owner' LIMIT 1", (number,)).fetchone() is not None


def waiting(db):
    """The owner's lines nobody answered yet, oldest first."""
    return _lines(db.execute("SELECT * FROM main_chat WHERE state='waits' ORDER BY id"))


def working(db):
    """The owner's lines whose to-do runs."""
    return _lines(db.execute("SELECT * FROM main_chat WHERE state='working' ORDER BY id"))


def needing(db):
    """The owner's lines that wait for a source to be connected."""
    return _lines(db.execute("SELECT * FROM main_chat WHERE state='needs' ORDER BY id"))


def did(db, ident):
    """What the answer to this message changed, in the words of its lines."""
    return [r['text'] for r in db.execute("SELECT ident,text FROM main_chat WHERE who='event' ORDER BY id DESC LIMIT 200") if r['ident'].startswith('did-') and r['ident'].split('-', 2)[2] == ident][::-1]


def page(db, before=None, until=None):
    """(the last PAGE lines, oldest first, whether there are older ones). until: back to that line, and some before it."""
    size = PAGE
    if until is not None:
        size = min(BACK_TO, 10 + db.execute("SELECT count(*) FROM main_chat WHERE state IS NOT 'gone' AND id>=? AND (? IS NULL OR id<?)", (until, before, before)).fetchone()[0])
    rows = db.execute("SELECT * FROM main_chat WHERE state IS NOT 'gone' AND (? IS NULL OR id<?) ORDER BY id DESC LIMIT ?", (before, before, size + 1)).fetchall()
    return _lines(reversed(rows[:size])), len(rows) > size


def recent(db, number):
    """The turns before this line, oldest first: [{'asked': the owner's line or None, 'answers': [...]}], at most TURNS and CHARS together,
    and after a day of silence the last TURNS_AFTER. Something The Machine said by itself (a result) is part of the turn before it."""
    rows = _lines(db.execute("SELECT * FROM main_chat WHERE id<? AND id>? AND state IS NOT 'gone' AND state IS NOT 'waits' ORDER BY id DESC LIMIT ?", (number, _fresh(db), TURNS * 6)))
    rows.sort(key=lambda r: r['at'], reverse=True)  # as they were said: words on a call are kept a little later, some after their answer
    turns, size, answers = [], 0, []
    limit = TURNS
    if rows and hours(rows[0]['at']) >= SILENCE_HOURS:
        limit = TURNS_AFTER
    for r in rows:
        size += min(len(r['text']), ANSWER_CHARS if r['who'] != 'owner' else CHARS)
        if size > CHARS and turns:
            break
        if r['who'] != 'owner':
            answers.insert(0, r)
            continue
        turns.append({'asked': r, 'answers': answers})
        answers = []
        if len(turns) == limit:
            break
    return turns[::-1]


def meant(db, decision_id):
    """What the owner's words of this decision stood for in the chat, in The Machine's words (about_todo.meant); '' without."""
    rows = _lines(db.execute("SELECT * FROM main_chat WHERE who='owner' AND data IS NOT NULL ORDER BY id DESC LIMIT 20"))
    return next((r['data']['meant'][1] for r in rows if (r['data'].get('meant') or [None])[0] == decision_id), '')


def hours(at):
    return (timeutil.clock() - dt.datetime.fromisoformat(at)).total_seconds() / 3600


def focus(db, number):
    """(the to-do the chat was last about, whether that is long ago), or (None, False)."""
    row = db.execute("SELECT suggestion_id,at FROM main_chat WHERE id<? AND id>? AND suggestion_id IS NOT NULL AND state IS NOT 'gone' ORDER BY id DESC LIMIT 1", (number, _fresh(db))).fetchone()
    return (row['suggestion_id'], hours(row['at']) >= SILENCE_HOURS) if row else (None, False)


def last_about(db, suggestion_id):
    """The newest thing The Machine said about this to-do, when the chat hasn't been about another one since."""
    row = db.execute("SELECT * FROM main_chat WHERE id>? AND suggestion_id IS NOT NULL AND who='machine' AND state IS NOT 'gone' ORDER BY id DESC LIMIT 1", (_fresh(db),)).fetchone()
    return _line(row) if row and row['suggestion_id'] == suggestion_id and focus(db, row['id'] + 10 ** 9)[0] == suggestion_id else None


def moved_on(db, number, since, suggestion_id):
    """Whether the chat was about another to-do after that time (in whole seconds), before this line."""
    return any(r['suggestion_id'] != suggestion_id and dt.datetime.fromisoformat(r['at']).replace(microsecond=0) > dt.datetime.fromisoformat(since) for r in db.execute(
        'SELECT suggestion_id,at FROM main_chat WHERE id<? AND id>? AND suggestion_id IS NOT NULL ORDER BY id DESC LIMIT 20', (number, _fresh(db))))


def said_before(db, number, words):
    """The lines before this one with most of these words, newest first, each as (when, who, text)."""
    words = [w.casefold() for w in words if len(w) > 1][:12]
    found = []
    for r in db.execute("SELECT at,who,text FROM main_chat WHERE id<? AND who<>'event' ORDER BY id DESC LIMIT ?", (number, SEARCHED)):
        text = r['text'].casefold()
        if hits := sum(w in text for w in words):
            found.append((hits, len(found), (r['at'], r['who'], r['text'][:ANSWER_CHARS])))
    return [line for _, _, line in sorted(found, key=lambda f: (-f[0], f[1]))[:FOUND]]


def changed(db, suggestion_id):
    """What the chat changed on this to-do, for the to-do's own chat: [(at, the few words)]."""
    rows = db.execute("SELECT at,data FROM main_chat WHERE suggestion_id=? AND who='event' ORDER BY id", (suggestion_id,))
    found = [(r['at'], json.loads(r['data'] or '{}')) for r in rows]
    return [(at, data['note']) for at, data in found if data.get('note') and not data.get('undone')]


def remove(db, number):
    """One line. What it changed on a to-do stays said in the to-do's own chat. Gives what it stands for in the record of what was said aloud, which
    goes too (talk_live.forget)."""
    row = db.execute('SELECT who,data FROM main_chat WHERE id=?', (number,)).fetchone()
    data = json.loads(row['data'] or '{}') if row else {}
    note = data.get('note') if row and row['who'] == 'event' else None
    if note:
        db.execute("UPDATE main_chat SET text='',state='gone',data=? WHERE id=?", (json.dumps({'note': note}), number))
    else:
        db.execute('DELETE FROM main_chat WHERE id=?', (number,))
    return data.get('said') or []


def left(db, fleets):
    """A company's data leaves this Machine: what was said in its Slack, with the answers. fleets: its ids, or None for every one."""
    ensure(db)
    rows = _lines(db.execute("SELECT * FROM main_chat WHERE via='slack'"))
    gone = [r['ident'] for r in rows if r['who'] == 'owner' and (fleets is None or r['data'].get('fleet') in fleets)]
    for r in rows:
        if r['ident'].endswith(tuple(gone)):  # answer-, came-, note- and did-0- before the message's own
            db.execute('DELETE FROM main_chat WHERE id=?', (r['id'],))


def clear(db):
    """All of them; gives what remove gives."""
    return [kept for r in db.execute("SELECT id FROM main_chat WHERE state IS NOT 'gone'").fetchall() for kept in remove(db, r['id'])]
