"""Archive the email conversation when its last to-do is marked done (the `archive_on_done` flag, off by default): what
the owner wants, whether a conversation may go, and how each move stands. The moves themselves: machine/sending/mail_archive.py,
called by machine/app/archive_on_done.py.

With the flag on, Mark done on a to-do no longer archives a Gmail conversation silently. Settings, General has Ask (the
default), Always and Never. Ask is a question in the dashboard's message only; Always also holds for Done on Telegram.

A conversation with outstanding work never goes (unfinished): it is judged when asking, at the owner's yes, and once more
in the transaction right before the move, together with what the mailbox itself shows then (live).

mail_archives, one row per conversation, under the id of its Done in the Inbox (inbox_state), so what ends that Done
(Undo, Reopen, someone writing) ends this too (ended):

    asked      the question shows
    declined   No (the question was swiped away); ignored: its time ran out; lapsed: nobody saw it
    queued     yes: waiting for the mailbox
    moving     the messages about to move are kept with the mailbox's version of each (`moved`) and the move began: until it
               is confirmed, its result is unknown, and the next step reads the mailbox before it does anything
    archived   confirmed
    kept       not moved, `error` says why; `told` once the dashboard said so (stays)
    taken_back Undo, Reopen or a new message, before it moved
    restore    Undo: what `moved` lists goes back; restored: it did
    failed     tried TRIES times

When in doubt a message stays in the inbox: a second try moves only what nobody touched since the first."""
import datetime as dt
import json

import timeutil
from machine import feature_flags, todo_states
from machine.store import inbox_threads
from machine.todos import check_now

FLAG = 'archive_on_done'
WHEN = ('ask', 'always', 'never')
OFFER_AFTER = 2                   # yeses, before the one offer to do it every time
QUIET_AFTER = 2                   # noes in a row
IGNORED_AFTER = 5                 # questions in a row whose time ran out
QUIET = dt.timedelta(days=30)
TELL = dt.timedelta(hours=1)      # how long the dashboard may still say that one stayed
UNSEEN = dt.timedelta(days=1)     # a question nobody answered or saw
TRIES = 5
RESTORE_TRIES = 12
# A send that may still go out, or may have gone; the last two only while their to-do is open
SENDING = ('queued', 'sending', 'uncertain', 'finish_uncertain', 'held', 'paused', 'local_preparation')
STOPPED = ('blocked', 'failed')


def ensure(db):
    db.execute('CREATE TABLE IF NOT EXISTS archive_prefs(key TEXT PRIMARY KEY,value TEXT NOT NULL)')
    db.execute("""CREATE TABLE IF NOT EXISTS mail_archives(
        id TEXT PRIMARY KEY,decision_id TEXT NOT NULL,suggestion_id TEXT NOT NULL,account_id TEXT NOT NULL,thread_id TEXT NOT NULL,
        event_id INTEGER NOT NULL,status TEXT NOT NULL,moved TEXT,attempts INTEGER NOT NULL DEFAULT 0,retry_at TEXT,error TEXT,told INTEGER NOT NULL DEFAULT 0,
        created_at TEXT NOT NULL,updated_at TEXT NOT NULL)""")
    db.execute('CREATE INDEX IF NOT EXISTS mail_archives_status ON mail_archives(status,created_at)')
    db.execute('CREATE INDEX IF NOT EXISTS mail_archives_decision ON mail_archives(decision_id)')
    db.execute('CREATE INDEX IF NOT EXISTS mail_archives_event ON mail_archives(event_id)')


def on(config):
    return feature_flags.on(config, FLAG)


def prefs(db):
    return dict(db.execute('SELECT key,value FROM archive_prefs').fetchall())


def _set(db, **values):
    for key, value in values.items():
        if value is None:
            db.execute('DELETE FROM archive_prefs WHERE key=?', (key,))
        else:
            db.execute('INSERT OR REPLACE INTO archive_prefs(key,value) VALUES(?,?)', (key, str(value)))


def when(kept):
    return kept['when'] if kept.get('when') in WHEN else 'ask'


def choose(db, value):
    """Settings, or the offer's yes. The owner's word starts the counting anew."""
    if value not in WHEN:
        raise ValueError('Unknown choice')
    _set(db, when=value, noes=None, ignored=None, quiet_until=None)


def accounts(kept):
    """The accounts whose sign-in lets The Machine archive, as last looked up (set_accounts)."""
    return json.loads(kept.get('accounts') or '[]')


def set_accounts(db, ids):
    _set(db, accounts=json.dumps(sorted(ids)))


# May it go

def unfinished(store, db, event_id, suggestion_id=None, about=None):
    """Why the conversation of this message has to stay in the inbox, by what The Machine knows, or None. about: the event ids
    the person knows of (Inbox Cleanup's suggestion), when no to-do is about the conversation; else the to-do's evidence."""
    event = db.execute(f'SELECT {inbox_threads.COLUMNS} FROM events WHERE id=? AND deleted=0', (event_id,)).fetchone()
    field = event and check_now.thread_field(event['kind'], inbox_threads._meta(event))
    if not field:
        return 'gone'
    if inbox_threads.linked(db, event, todo_states.OPEN):  # snoozed ones too
        return 'todo'
    if _promised(db, event, field):
        return 'promise'
    if _sending(db, event['account_id'], field[1]):
        return 'reply'
    return _unseen(store, db, event, field, _evidence(db, suggestion_id) if about is None else about)


def _promised(db, event, field):
    """An open promise made in the conversation, the owner's or theirs, or one that is an open to-do now."""
    rows = db.execute(
        """SELECT e.metadata FROM promises p JOIN events e ON e.id=p.event_id LEFT JOIN suggestions s ON s.id=p.suggestion_id
           WHERE e.account_id=? AND (p.status='open' OR p.status='carded' AND s.status IN (SELECT value FROM json_each(?)))""",
        (event['account_id'], json.dumps(todo_states.OPEN)))
    return any(json.loads(r['metadata'] or '{}').get(field[0]) == field[1] for r in rows)


def _sending(db, account_id, thread_id):
    """A reply in the conversation that is scheduled, on its way, or stopped on a to-do that is still open."""
    for (payload,) in db.execute(
            """SELECT payload FROM scheduled_sends WHERE state='waiting'
               UNION ALL SELECT payload FROM action_jobs WHERE status IN (SELECT value FROM json_each(?))
               UNION ALL SELECT j.payload FROM action_jobs j JOIN suggestions s ON s.id=j.suggestion_id
               WHERE j.status IN (SELECT value FROM json_each(?)) AND s.status IN (SELECT value FROM json_each(?))""",
            (json.dumps(SENDING), json.dumps(STOPPED), json.dumps(todo_states.OPEN))).fetchall():
        action = json.loads(payload or '{}')
        if action.get('account_id') == account_id and action.get('thread_id') == thread_id:
            return True
    return False


def _evidence(db, suggestion_id):
    return {r[0] for r in db.execute('SELECT ref FROM ref_suggestion_events WHERE suggestion_id=?', (suggestion_id,))}


def _unseen(store, db, event, field, about):
    """A message from someone else, newer than what the to-do was about, that is unread or that no check has read yet."""
    from machine.store.inbox_state import _owners
    rows = inbox_threads._thread_query(db, event, field).fetchall()
    since = max((r['occurred_at'] for r in rows if r['id'] in about), default='')
    for row in rows:  # newest first
        if row['occurred_at'] <= since:
            break
        meta = inbox_threads._meta(row)
        labels = set(meta.get('labels') or ())
        if 'DRAFT' in labels:
            return 'reply'
        if row['id'] in about or labels & {'TRASH', 'SPAM'} or _owners(store, row['kind'], meta):
            continue
        if 'UNREAD' in labels or not row['history'] and row['analyzed_version'] < row['version']:
            return 'message'
    return None


def live(db, event_id, suggestion_id, messages, about=None):
    """The same for what the mailbox itself holds right now (mail_archive.Message): a draft reply, or a newer message that is
    unread or that The Machine hasn't read yet."""
    event = db.execute(f'SELECT {inbox_threads.COLUMNS} FROM events WHERE id=?', (event_id,)).fetchone()
    field = event and check_now.thread_field(event['kind'], inbox_threads._meta(event))
    if not field:
        return 'gone'
    ids = [r['id'] for r in inbox_threads._thread_id_query(db, event, field)]
    refs = _evidence(db, suggestion_id) if about is None else about
    known = {r['source_id']: r['id'] in refs for r in db.execute(
        'SELECT id,source_id FROM events WHERE id IN (SELECT value FROM json_each(?))', (json.dumps(ids),))}
    since = max((m.at for m in messages if known.get(m.id)), default=0)
    for m in messages:
        if m.draft:
            return 'reply'
        if not (m.sent or m.gone or known.get(m.id) or m.at <= since) and (m.unread or m.id not in known):
            return 'message'
    return None


# Done, the answer and Undo

def done(store, db, suggestion_id, decision_id, closed, source, stamp):
    """The to-do was marked done and these conversations with it: closed, [(inbox_state id, its newest message)]. Returns what
    the dashboard says about it, or None: {'ask': decision id} or {'always': True}."""
    kept = prefs(db)
    choice, can = when(kept), accounts(kept)
    if choice == 'never' or choice == 'ask' and (source != 'dashboard' or (kept.get('quiet_until') or '') > stamp):
        return None
    count = 0
    for choice_id, row in closed:
        meta = inbox_threads._meta(row)
        if row['account_id'] not in can or not meta.get('thread_id') or not _in_inbox(db, row) or unfinished(store, db, row['id'], suggestion_id):
            continue
        db.execute('INSERT INTO mail_archives(id,decision_id,suggestion_id,account_id,thread_id,event_id,status,created_at,updated_at) '
                   'VALUES(?,?,?,?,?,?,?,?,?)', (choice_id, decision_id, suggestion_id, row['account_id'], meta['thread_id'], row['id'],
                                                 'asked' if choice == 'ask' else 'queued', stamp, stamp))
        count += 1
    return ({'ask': decision_id} if choice == 'ask' else {'always': True}) if count else None


def _in_inbox(db, row):
    field = check_now.thread_field(row['kind'], inbox_threads._meta(row))
    return any('INBOX' in (inbox_threads._meta(r).get('labels') or ()) for r in inbox_threads._thread_query(db, row, field))


def answer(store, db, decision_id, said, stamp):
    """What became of the question of one Mark done, counted once: 'yes', 'no' (swiped away) or 'ignored' (its time ran out on
    screen, which is no answer). {'archived': how many go, 'offer': whether to offer doing it every time}: 0 when something
    came up in the meantime."""
    asked = db.execute("SELECT * FROM mail_archives WHERE decision_id=? AND status='asked'", (decision_id,)).fetchall()
    if not asked:
        return {'archived': 0, 'offer': False}
    kept, count = prefs(db), 0
    for row in asked:
        why = said == 'yes' and ((None if _still_done(db, row['id']) else 'reopened') or unfinished(store, db, row['event_id'], row['suggestion_id'])) or None
        _put(db, row['id'], 'declined' if said == 'no' else 'ignored' if said != 'yes' else 'kept' if why else 'queued', stamp, error=why)
        if why:  # the answer itself says so
            db.execute('UPDATE mail_archives SET told=1 WHERE id=?', (row['id'],))
        count += said == 'yes' and not why
    if said != 'yes':
        key, most = ('noes', QUIET_AFTER) if said == 'no' else ('ignored', IGNORED_AFTER)
        times = int(kept.get(key) or 0) + 1
        if times >= most:
            _set(db, noes=None, ignored=None, quiet_until=(dt.datetime.fromisoformat(stamp) + QUIET).isoformat())
        else:
            _set(db, **{'ignored': None, key: times})  # a no is an answer: it ends a row of ignored ones, not the other way
        return {'archived': 0, 'offer': False}
    yeses = int(kept.get('yeses') or 0) + 1
    offer = yeses >= OFFER_AFTER and not kept.get('offered_at') and when(kept) == 'ask'
    _set(db, yeses=yeses, noes=None, ignored=None, **({'offered_at': stamp} if offer else {}))
    return {'archived': count, 'offer': offer}


def stays(db, stamp):
    """The to-do of a conversation that stayed in the inbox after the dashboard said Done and archived, to say once, or None."""
    since = (dt.datetime.fromisoformat(stamp) - TELL).isoformat()
    row = db.execute("SELECT id,suggestion_id FROM mail_archives WHERE told=0 AND updated_at>=? AND error IN ('todo','promise','reply','message') "
                     "AND status IN ('kept','taken_back','restore','restored') ORDER BY updated_at LIMIT 1", (since,)).fetchone()
    return dict(row) if row else None


def told(db, row_id):
    """Whether this press of the message was the first: one dashboard says it, not each open one."""
    return db.execute('UPDATE mail_archives SET told=1 WHERE id=? AND told=0', (row_id,)).rowcount == 1


def _still_done(db, choice_id):
    return db.execute("SELECT 1 FROM inbox_state WHERE id=? AND ended_at IS NULL AND state='done'", (choice_id,)).fetchone()


def ended(db, choice_id, why, stamp):
    """The conversation's Done ended (inbox_state.end). One that hasn't moved stays; Undo and Reopen bring back one that did."""
    db.execute("UPDATE mail_archives SET status='taken_back',error=CASE WHEN status='queued' THEN ? END,updated_at=? WHERE id=? AND status IN ('asked','queued')",
               ('message' if why == 'incoming' else why, stamp, choice_id))  # 'todo': a new one opened in it
    if why in ('undo', 'reopen'):
        db.execute("UPDATE mail_archives SET status='restore',attempts=0,retry_at=NULL,updated_at=? WHERE id=? "
                   "AND status IN ('moving','archived','failed') AND moved IS NOT NULL", (stamp, choice_id))


# The worker's steps

def _put(db, row_id, status, stamp, error=None):
    db.execute('UPDATE mail_archives SET status=?,error=?,retry_at=NULL,updated_at=? WHERE id=?', (status, error, stamp, row_id))


def due(db, stamp, moves=True):
    """The next conversation to move or bring back. moves off (the flag went off): only what is to come back."""
    states = ('restore', 'queued', 'moving') if moves else ('restore',)
    return db.execute('SELECT * FROM mail_archives WHERE status IN (SELECT value FROM json_each(?)) AND (retry_at IS NULL OR retry_at<=?) '
                      'ORDER BY created_at LIMIT 1', (json.dumps(states), stamp)).fetchone()


def lapse(db, stamp):
    before = (dt.datetime.fromisoformat(stamp) - UNSEEN).isoformat()
    db.execute("UPDATE mail_archives SET status='lapsed',updated_at=? WHERE status='asked' AND created_at<?", (stamp, before))


def moved(row):
    """{message id: the mailbox's version of it before the first try}, or None before one."""
    return json.loads(row['moved']) if row['moved'] else None


def begin(store, db, row, marks, messages, stamp):
    """In one transaction, right before the move: may it still go, and if so, what moves is kept. False when it may not."""
    if not _still_done(db, row['id']):
        why = 'reopened'
    else:
        why = unfinished(store, db, row['event_id'], row['suggestion_id']) or live(db, row['event_id'], row['suggestion_id'], messages)
    if why:
        stay(db, row['id'], why, stamp)
        return False
    return db.execute("UPDATE mail_archives SET status='moving',moved=?,error=NULL,updated_at=? WHERE id=? AND status IN ('queued','moving')",
                      (json.dumps(moved(row) or marks, sort_keys=True), stamp, row['id'])).rowcount == 1


def stay(db, row_id, why, stamp):
    """It stays in the inbox. After an earlier try with an unknown result, what that one moved comes back first."""
    db.execute("UPDATE mail_archives SET status=CASE WHEN moved IS NULL THEN 'kept' ELSE 'restore' END,error=?,attempts=0,retry_at=NULL,"
               "updated_at=? WHERE id=? AND status IN ('queued','moving')", (why, stamp, row_id))


def settle(db, row, status, stamp):
    """A step's end, unless the owner took it back while it ran: then the row says restore already."""
    db.execute('UPDATE mail_archives SET status=?,retry_at=NULL,updated_at=? WHERE id=? AND status IN (?,?)',
               (status, stamp, row['id'], row['status'], 'restore' if row['status'] == 'restore' else 'moving'))


def later(db, row, error, stamp):
    """A step failed, its result unknown: looked at again in 1, 2, 4... minutes, at most an hour."""
    tries, most = row['attempts'] + 1, RESTORE_TRIES if row['status'] == 'restore' else TRIES
    at = (dt.datetime.fromisoformat(stamp) + dt.timedelta(minutes=min(2 ** (tries - 1), 60))).isoformat()
    db.execute("UPDATE mail_archives SET attempts=?,error=?,retry_at=?,status=CASE WHEN ? THEN 'failed' ELSE status END,updated_at=? "
               "WHERE id=? AND (status=? OR status='moving' AND ?='queued')",
               (tries, error, at, tries >= most, stamp, row['id'], row['status'], row['status']))
