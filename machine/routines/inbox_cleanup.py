"""Inbox Cleanup (flag `inbox_cleanup`, off; docs/help/routines.md#inbox-cleanup): one routine with a switch per function (FNS)
and one lasting to-do for every mailbox, Work and Personal together and under Personal, each row marked. It takes over
from Newsletter cleanup and Spam cleanup (move) and stands on their tables and rules (machine/routines/mail_cleanup.py).
The App's part: machine/app/inbox_cleanup.py.

The to-do: "Inbox Cleanup: 14 suggestions", grouped by function, each row with what is suggested picked already and why.
New finds join it while it is open. At most mail_cleanup.MAX_ITEMS rows wait for an answer at a time; more wait behind them
(`waiting` on the to-do's evidence) and follow once those are settled. All settled: it closes, and the next find makes
a new one. Nothing is done before the owner's one press, which is one batch: Undo takes it back, but an unsubscribe
can't be undone.

An item's row is a mail_cleanup_items row with its function as `kind`. On one of this to-do's rows `batch` names the
press it was settled by, `was` what was remembered of its sender before that, and while its state is working, `how` says
how far it is: NULL not begun, 'now' begun (so its result is unknown until it is settled), 'back' being taken back.

Moving over, when the flag turns on (step): the owner's Newsletter and Spam cleanup, on their template's own words and
rhythm, become this routine with only their own switches on, and are paused underneath (`old`); paused ones stay
paused, stopped and declined ones stay so, and an edited one is left alone, with an offer to move it (edited). When the
flag turns off they come back as they were, with what the owner changed meanwhile. The remembered senders are the same tables, so
no choice is lost; open old to-dos finish as they are, and what is on them is not suggested here.

Tables (this module owns them): inbox_cleanup, a few settings by key."""
import datetime as dt
import json

import i18n
from machine import feature_flags, todo_states
from machine.routines import core as routines
from machine.routines import mail_cleanup
from machine.routines import templates as routine_templates
import timeutil

FLAG = 'inbox_cleanup'
KEY = 'inbox'
ORIGIN = 'template:' + KEY
FNS = ('spam', 'newsletters')
START = ('spam', 'newsletters')  # the switches on when it is added new
OLD = ('newsletters', 'spam')  # the templates it takes over from: each a function here
# How often the background model may be asked a day, by function: the plain code decides first
CALLS = {'spam': 12}
WAITING = 100  # suggestions kept behind the ones on the to-do
UNDO_FOR = dt.timedelta(days=1)  # how long the to-do offers to take the last press back
TRY_FOR = dt.timedelta(days=1)  # how long a step the mailbox didn't answer is tried again
AGAIN = dt.timedelta(minutes=5)


def on(config):
    return feature_flags.on(config, FLAG)


def ensure(db):
    mail_cleanup.ensure(db)
    db.execute('CREATE TABLE IF NOT EXISTS inbox_cleanup(key TEXT PRIMARY KEY,value TEXT NOT NULL)')


def get(db, key, default=None):
    row = db.execute('SELECT value FROM inbox_cleanup WHERE key=?', (key,)).fetchone()
    return json.loads(row[0]) if row else default


def put(db, key, value):
    db.execute('INSERT OR REPLACE INTO inbox_cleanup(key,value) VALUES(?,?)', (key, json.dumps(value)))


# --- the switches -----------------------------------------------------------------------------------------------------

def switches(db):
    """{function: on}."""
    kept = get(db, 'switches', {})
    return {fn: bool(kept.get(fn)) for fn in FNS}


def switch(db, fn, to):
    if fn not in FNS:
        raise ValueError('Unknown switch')
    put(db, 'switches', {**get(db, 'switches', {}), fn: bool(to)})


def may_ask(db, fn, day):
    """Whether today still has room for a model call for this function; counted when it does."""
    kept = get(db, 'calls', {})
    calls = kept.get('n', {}) if kept.get('day') == day else {}
    if calls.get(fn, 0) >= CALLS[fn]:
        return False
    put(db, 'calls', {'day': day, 'n': {**calls, fn: calls.get(fn, 0) + 1}})
    return True


def since(db, fn, now):
    """What a function reads from: where it left off, else the past day."""
    return get(db, 'since:' + fn) or (now - dt.timedelta(days=1)).isoformat()


# --- moving over ------------------------------------------------------------------------------------------------------

def _routine(db):
    return routine_templates.live(db, KEY)


def _plain(row):
    """On its template's own words, without steps, on its template's own rhythm (the hour of the day may differ)."""
    key = routine_templates.own(row['origin'], row['instructions'], routines.steps_of(row))
    return key if key in OLD and json.loads(row['rule']) == routines.clean_rule(routine_templates.rule(key)) else None


def _old_rows(db):
    return db.execute("SELECT * FROM routines WHERE origin IN ('template:newsletters','template:spam') AND state IN ('on','paused') ORDER BY created_at").fetchall()


def edited(db):
    """{id: function} of a live Newsletter or Spam cleanup the owner made their own: left alone, with an offer to move it."""
    under = get(db, 'old', {})
    return {r['id']: routine_templates.key_of(r['origin']) for r in _old_rows(db) if r['id'] not in under and not _plain(r)}


def hidden(db, config):
    """The routines paused underneath: the old ones while the flag is on, this one while it is off."""
    state = get(db, 'state')
    if on(config):
        return set(get(db, 'old', {})) if state == 'on' else set()
    row = _routine(db)
    return {row['id']} if row and state == 'off' else set()


def move(db, config, now_local, stamp):
    """Bring the routines in step with the flag, once per change. In the caller's transaction."""
    want = 'on' if on(config) else 'off'
    if get(db, 'state', 'off') == want:
        return False
    (_enter if want == 'on' else _leave)(db, now_local, stamp)
    put(db, 'state', want)
    return True


def _take(db, row, key, stamp):
    """One old routine under this one: what it read last, its hour, and that it is paused underneath."""
    put(db, 'old', {**get(db, 'old', {}), row['id']: {'key': key, 'state': row['state']}})
    if last := routines.last_run(db, row['id']):
        put(db, 'since:' + key, last)
    if key == 'newsletters':
        put(db, 'at', row['at'])
    db.execute("UPDATE routines SET state='paused',updated_at=? WHERE id=?", (stamp, row['id']))


def _enter(db, now_local, stamp):
    old = [(row, _plain(row)) for row in _old_rows(db)]
    old = [(row, key) for row, key in old if key]
    mine, before = _routine(db), get(db, 'mine')
    if not old and not mine:
        return
    active = {key for row, key in old if row['state'] == 'on'}
    kept = {fn: to for fn, to in get(db, 'switches', {}).items() if fn not in OLD}
    # all paused: this one is too, with the switches it would have
    mine_on = bool(active) or bool(mine and before == 'on')
    chosen = active if active or not old else {key for _, key in old}
    if mine and not old:  # it was added here, never moved over: as it was
        chosen = {fn for fn in OLD if switches(db)[fn]}
    put(db, 'switches', {**kept, **{key: True for key in chosen}})
    for row, key in old:
        _take(db, row, key, stamp)
    if not mine:
        mine = routines.get(db, create(db, now_local, stamp, 'paused'))
    if mine_on:
        routines.set_state(db, mine['id'], 'on', now_local, stamp)


def _leave(db, now_local, stamp):
    mine, sw = _routine(db), switches(db)
    was_on = bool(mine and mine['state'] == 'on')
    put(db, 'mine', mine['state'] if mine else None)
    for rid, kept in get(db, 'old', {}).items():
        row = db.execute("SELECT * FROM routines WHERE id=? AND state='paused'", (rid,)).fetchone()
        if row and was_on and sw[kept['key']]:
            routines.set_state(db, rid, 'on', now_local, stamp)
    put(db, 'old', {})
    if was_on:
        routines.set_state(db, mine['id'], 'paused', now_local, stamp)


def create(db, now_local, stamp, state='on'):
    t = routine_templates.TEMPLATES[KEY]
    return routines.create(db, t['words'], routine_templates.rule(KEY), now_local.date(), routine_templates.AT, now_local, stamp,
                           name=i18n.t(t['name']), origin=ORIGIN, state=state)


def take_edited(db, routine_id, now_local, stamp):
    """The owner's Move it over on a routine they had made their own: it is paused underneath, and its switch is on here."""
    row = routines.get(db, routine_id)
    key = edited(db).get(row['id'])
    if not key:
        raise ValueError('Not a cleanup routine')
    _take(db, row, key, stamp)
    turn_on(db, (key,), now_local, stamp)


def turn_on(db, fns, now_local, stamp):
    """This routine, on, with these switches on too. Returns its id."""
    mine = _routine(db)
    rid = mine['id'] if mine else create(db, now_local, stamp)
    if mine and mine['state'] != 'on':
        routines.set_state(db, rid, 'on', now_local, stamp)
    for fn in fns:
        switch(db, fn, True)
    return rid


# --- what it finds ----------------------------------------------------------------------------------------------------

def taken(db):
    """Senders on a row that still waits, on any cleanup to-do: not suggested twice."""
    return {r[0] for r in db.execute("SELECT i.address FROM mail_cleanup_items i JOIN suggestions s ON s.id=i.suggestion_id WHERE "
                                     "i.state IN ('open','working','yours') AND s.status NOT IN (SELECT value FROM json_each(?))",
                                     (json.dumps(todo_states.CLOSED),))} | {i['address'] for i in waiting(db)}


class Stats:
    """How much mail each sender sent the owner in the past month, and how much of it was opened."""
    DAYS, MOST = 30, 5000  # mails: only their metadata is read, one at a time

    def __init__(self, db, accounts, now):
        self.n = {}
        for account, meta in db.execute('SELECT account_id,metadata FROM events WHERE kind IN (SELECT value FROM json_each(?)) AND account_id IN '
                                        '(SELECT value FROM json_each(?)) AND deleted=0 AND occurred_at>=? ORDER BY occurred_at DESC LIMIT ?',
                                        (json.dumps(mail_cleanup.MAIL_KINDS), json.dumps(accounts), (now - dt.timedelta(days=self.DAYS)).isoformat(), self.MOST)):
            m = json.loads(meta or '{}')
            labels = set(m.get('labels') or ())
            if m.get('from_me') or labels & {'SENT', 'DRAFT', 'SPAM', 'TRASH'}:
                continue
            seen = self.n.setdefault((account, self.address(m)), [0, 0])
            seen[0] += 1
            seen[1] += 'UNREAD' not in labels

    @staticmethod
    def address(m):
        if mail_cleanup.relay_of(m):
            return mail_cleanup.original_sender(m)[1].lower()
        return mail_cleanup.sender(m)[1]

    def of(self, account, address):
        return self.n.get((account, address), [0, 0])

    def why(self, account, address):
        """The reason a row gives, in the owner's language."""
        n, opened = self.of(account, address)
        if n < 2:
            return i18n.t('Not opened') if n and not opened else ''
        return i18n.t('Never opened, {} this month', n) if not opened else i18n.t('Opened {} of {} this month', opened, n)

    def reads(self, account, address):
        """The owner opens at least half of what this sender sends."""
        n, opened = self.of(account, address)
        return n >= 2 and opened * 2 >= n


def newsletters(db, accounts, start, own, stats):
    """Newsletter cleanup's own list, each with why, and Keep picked for one the owner reads."""
    skip = taken(db)
    return [{**i, 'fn': 'newsletters', 'why': stats.why(i['account'], i['address']), 'pick': 'keep' if stats.reads(i['account'], i['address']) else 'go'}
            for i in mail_cleanup.newsletters(db, accounts, start, own, mail_cleanup.MAX_ITEMS + WAITING) if i['address'] not in skip]


# --- the to-do --------------------------------------------------------------------------------------------------------

def open_todo(db):
    """(its id, its evidence's event id, that evidence) of the to-do that is still open, or None."""
    sid = get(db, 'todo')
    row = db.execute('SELECT event_ids FROM suggestions WHERE id=? AND status NOT IN (SELECT value FROM json_each(?))',
                     (sid, json.dumps(todo_states.CLOSED))).fetchone() if sid else None
    return (sid, *found) if row and (found := evidence(db, sid)) else None


def evidence(db, sid):
    row = db.execute('SELECT event_ids FROM suggestions WHERE id=?', (sid,)).fetchone()
    for event in json.loads(row['event_ids'] or '[]') if row else ():
        meta = db.execute("SELECT metadata FROM events WHERE id=? AND kind='routine.cleanup'", (event,)).fetchone()
        meta = json.loads(meta[0] or '{}') if meta else {}
        if meta.get('cleanup') == KEY:
            return event, meta
    return None


def waiting(db):
    found = open_todo(db)
    return found[2].get('waiting') or [] if found else []


def split(have, items, open_now):
    """(the items that go on the to-do now, the ones that wait): at most MAX_ITEMS rows open at a time."""
    room = max(0, mail_cleanup.MAX_ITEMS - open_now)
    every = have + items
    return every[:room], every[room:room + WAITING]


def title(n):
    return i18n.t('Inbox Cleanup: 1 suggestion') if n == 1 else i18n.t('Inbox Cleanup: {} suggestions', n)


def record(db, sid, items, stamp, start):
    for n, item in enumerate(items, start):
        mail_cleanup.record(db, sid, item['fn'], [item], stamp, start=n)


def count_open(db, sid):
    return db.execute("SELECT count(*) FROM mail_cleanup_items WHERE suggestion_id=? AND state='open'", (sid,)).fetchone()[0]


# --- the owner's press, and Undo ------------------------------------------------------------------------------------------

def _memory(db, row):
    """What is remembered of a row's sender now, to put back on Undo: [table, choice, at], or None."""
    if row['kind'] == 'spam':
        found = db.execute('SELECT choice,at FROM mail_cleanup_spam WHERE account_id=? AND address=?', (row['account_id'], row['address'])).fetchone()
    else:
        found = db.execute('SELECT choice,at FROM mail_cleanup_senders WHERE kind=? AND address=?', (row['kind'], row['address'])).fetchone()
    return list(found) if found else None


def _forget(db, row):
    """Undo: the sender as it was before the press."""
    was = json.loads(row['was'] or 'null')
    if row['kind'] == 'spam':
        db.execute('DELETE FROM mail_cleanup_spam WHERE account_id=? AND address=?', (row['account_id'], row['address']))
        if was:
            db.execute('INSERT INTO mail_cleanup_spam(account_id,address,choice,at) VALUES(?,?,?,?)', (row['account_id'], row['address'], *was))
    else:
        db.execute('DELETE FROM mail_cleanup_senders WHERE kind=? AND address=?', (row['kind'], row['address']))
        if was:
            db.execute('INSERT INTO mail_cleanup_senders(kind,address,choice,at) VALUES(?,?,?,?)', (row['kind'], row['address'], *was))


def press(db, sid, picks, batch, stamp):
    """The owner's one press: every open row of their picks, as one batch. Returns the row numbers to do."""
    for row in mail_cleanup.items_of(db, sid).values():
        if row['state'] == 'open' and picks.get(str(row['item'])) in ('keep', 'go'):
            db.execute('UPDATE mail_cleanup_items SET batch=?,was=?,how=NULL WHERE suggestion_id=? AND item=?',
                       (batch, json.dumps(_memory(db, row)), sid, row['item']))
    todo = mail_cleanup.pick(db, sid, picks, stamp)
    put(db, 'pressed', {'todo': sid, 'batch': batch, 'at': stamp})
    return todo


def begin(db, sid, n, stamp):
    """A row's work begins: False when it was taken back meanwhile."""
    return db.execute("UPDATE mail_cleanup_items SET how='now',updated_at=? WHERE suggestion_id=? AND item=? AND state='working' AND how IS NULL",
                      (stamp, sid, n)).rowcount == 1


def settle(db, sid, n, state, stamp, how=None, link=None):
    """How a row's work ended. False when Undo was pressed while it ran: it is to be taken back."""
    if not db.execute("SELECT 1 FROM mail_cleanup_items WHERE suggestion_id=? AND item=? AND state='working' AND how='now'", (sid, n)).fetchone():
        return False
    mail_cleanup.settle(db, sid, n, state, stamp, how=how, link=link)
    return True


def undo(db, sid, batch, stamp):
    """Take a press back. What was not begun and what was only remembered is open again at once; returns the rows whose mail has
    to come back. An unsubscribe that went out stays."""
    back = []
    for row in mail_cleanup.items_of(db, sid).values():
        if row['batch'] != batch:
            continue
        sent = row['kind'] == 'newsletters' and not (row['state'] == 'kept' or row['state'] == 'working' and row['how'] is None)
        if sent or row['state'] in ('open', 'failed', 'unknown') or row['how'] == 'back':
            continue
        if row['state'] == 'done' or row['state'] == 'working' and row['how'] == 'now':
            running = row['state'] == 'working'
            db.execute("UPDATE mail_cleanup_items SET state='working',how='back',updated_at=? WHERE suggestion_id=? AND item=?", (stamp, sid, row['item']))
            if not running:  # its own thread brings back the one that runs
                back.append(row['item'])
        else:
            reopened(db, row, stamp)
    return back


def reopened(db, row, stamp):
    """A row the owner decides on again, its sender as before."""
    _forget(db, row)
    db.execute("UPDATE mail_cleanup_items SET state='open',choice=NULL,how=NULL,link=NULL,batch=NULL,was=NULL,moved=NULL,updated_at=? "
               'WHERE suggestion_id=? AND item=?', (stamp, row['suggestion_id'], row['item']))


def undoable(db, sid, now):
    """The batch the to-do offers to take back, or None: the last press, while something of it can come back."""
    last = get(db, 'pressed')
    if not last or last['todo'] != sid or (now - dt.datetime.fromisoformat(last['at'])) > UNDO_FOR:
        return None
    mine = [r for r in mail_cleanup.items_of(db, sid).values() if r['batch'] == last['batch']]
    return last['batch'] if any(r['state'] == 'kept' or r['kind'] != 'newsletters' and r['state'] in ('working', 'done', 'yours') and r['how'] != 'back'
                                for r in mine) else None


def left_over(db, now):
    """[(to-do, row)] still working though nothing runs any more (the service stopped, or the mailbox didn't answer)."""
    return [dict(r) for r in db.execute("SELECT * FROM mail_cleanup_items WHERE state='working' AND batch IS NOT NULL AND updated_at<?",
                                        ((now - AGAIN).isoformat(),))]


def shown(db, sid, meta, rows):
    """What the to-do shows (mail_cleanup.view): the rows that still count, else how the last press went; how many wait
    behind them, and the press Undo takes back."""
    live = [r for r in rows if r['state'] in ('open', 'working', 'yours')]
    last = get(db, 'pressed') or {}
    if not any(r['state'] == 'open' for r in live) and last.get('todo') == sid:
        have = mail_cleanup.items_of(db, sid)
        live = [r for r in rows if r in live or have[r['n']]['batch'] == last['batch']]
    return {'items': live or rows, 'more': len(meta.get('waiting') or []), 'undo': undoable(db, sid, timeutil.clock())}
