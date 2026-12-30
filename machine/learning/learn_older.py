"""Learning from more of the owner's own older messages, once and only when asked (`assistant learn older`).

A connection's first learning pass reads a sample of a long history (history_notes.own_history), so most of what the
owner wrote before it was never read. This picks messages out of that rest: only ones they sent, no learning pass read,
six words or more and nothing said before; one-to-one personal chats first, then personal mail, personal groups, and
work, each newest first. They go through the ordinary pass (history_notes.run with `older`): the same model, checks and
rules, plus a topic per note, for the counts.

Everything is in one value of learning_state (STATE): ids and counts, never a word of a message. The messages to read
are chosen once (`plan`), so a restart goes on where it was, and what was read stays in `read` for good, so nothing is
read twice, also after Stop, Undo or a second time. It stops by itself when all is read, at the tokens that many
messages take (TOKENS each), or when the model refuses. `facts` is the mark: every note it kept, so Undo removes them in
one go and brings back what they ended. A note's own source stays its message, as for any other (facts.history_fact)."""
import datetime as dt
import json
import re
import sqlite3
import time

from machine.kinds import KINDS, MAIL
from machine.learning import history_notes
from machine.learning import loop as learning_loop
from machine.owner_error import OwnerError
from machine.store.facts import EVIDENCE
import timeutil

STATE = 'learn_older'  # learning_state
MOST = 1000  # messages one ask may take
PASS = history_notes.BATCH_MESSAGES * (history_notes.MAX_TURNS - 2)  # what the turns of one pass read
TOKENS = 350  # in and out together, for one message with its share of the checks (measured: about 290)
LEAST_TOKENS = 20000  # a small ask: one pass takes its instructions and checks however few it reads
PASS_TOKENS = 300  # what a message still has to have left before a pass takes it
SECONDS = 72  # after a pass, this long for each message it read: 1,000 in some 20 hours
RETRY_SECONDS = 3600
TRIES = 3  # passes in a row that failed before it stops
WORDS = 6
PAGE = 500
MARGIN = dt.timedelta(minutes=30)  # a first pass takes at most this long: what came in live meanwhile a later pass read
ORDER = ('one_to_one', 'mail', 'groups', 'work')
KNOWN = ('said_again', 'duplicate', 'covered')  # history_notes' reasons that mean Learning has it already


def state(db):
    try:
        row = db.execute('SELECT value FROM learning_state WHERE key=?', (STATE,)).fetchone()
    except sqlite3.OperationalError:  # a store no learning ran on yet
        return {}
    return json.loads(row[0]) if row else {}


def save(db, found):
    learning_loop.state_set(db, STATE, json.dumps(found))


def _write(store, change):
    """change(state) in one transaction, so a turn's tokens, a Stop and a pass's end never overwrite each other."""
    with store.connect() as db:
        learning_loop.ensure(db)
        db.execute('BEGIN IMMEDIATE')
        found = state(db)
        change(found)
        save(db, found)
    return found


def start(store, messages):
    if type(messages) is not int or not 1 <= messages <= MOST:
        raise OwnerError(f'Choose from 1 to {MOST} messages')

    def change(s):
        if s.get('state') == 'running':
            raise OwnerError('It is running already. See: assistant learn older --status')
        s.update(state='running', why='', asked=messages, plan=None, started=timeutil.now(), ended=None, next='', tries=0,
                 limit=sum(s.get('tokens') or (0, 0)) + max(messages * TOKENS, LEAST_TOKENS))
    return _write(store, change)


def end(store, why, only=True):
    """Stop it: `why` in one word. only: just when it runs."""
    def change(s):
        if s.get('state') == 'running' or not only:
            s.update(state='done' if why == 'all_read' else 'stopped', why=why, ended=timeutil.now())
    return _write(store, change)


def due(found, now=None):
    return found.get('state') == 'running' and str(found.get('next') or '') <= (now or timeutil.now())


def later(seconds):
    return (dt.datetime.fromisoformat(timeutil.now()) + dt.timedelta(seconds=seconds)).isoformat()


def spent(store, tokens, counted):
    """One answered turn: what it used, also when its pass comes to nothing. counted: its way said it, else it is a guess."""
    def change(s):
        s['tokens'] = [a + b for a, b in zip(s.get('tokens') or (0, 0), tokens)]
        s['turns'] = s.get('turns', 0) + 1
        s['guessed'] = s.get('guessed', 0) + (not counted)
    return _write(store, change)


def failed(store, why):
    def change(s):
        s['tries'] = s.get('tries', 0) + 1
        s['next'] = later(RETRY_SECONDS)
        if s['tries'] >= TRIES and s.get('state') == 'running':
            s.update(state='stopped', why=why, ended=timeutil.now())
    return _write(store, change)


def drop(store, ids):
    """Chosen messages that are gone or changed since (a later pass reads an edited one): not read here."""
    def change(s):
        s['plan'] = [i for i in s.get('plan') or () if i not in ids]
    return _write(store, change)


def passed(db, found):
    """A pass's end, in the transaction that saves its notes."""
    s = state(db)
    read = set(found['read_ids'])
    s['plan'] = [i for i in s.get('plan') or () if i not in read]
    s['read'] = sorted({*(s.get('read') or ()), *read})
    s['messages'] = s.get('messages', 0) + len(read)
    s.setdefault('facts', {}).update({str(it['fact_id']): 'work' if it['area'] == 'work' else it.get('topic') or 'other' for it in found['items']})
    dropped = s.setdefault('dropped', {})
    for why, n in found['dropped'].items():
        dropped[why] = dropped.get(why, 0) + n
    if read:  # none: its answers could not be read, which counts as a failure (failed)
        s.update(passes=s.get('passes', 0) + 1, tries=0, next=later(len(read) * SECONDS))
    save(db, s)


# Which messages

def _ids(db, sql, args):
    return [r[0] for r in db.execute(sql, args)]


def _first_pass(db, account_id):
    """When this connection's first learning pass ran: (up to when history that had come in counts as there for it, the same
    for a live message), or None before it did. What came in later is the later passes' to read."""
    if history_notes.since(db, account_id) is None:
        return None
    row = db.execute('SELECT value FROM learning_state WHERE key=?', (history_notes.RUN + ':' + account_id,)).fetchone()
    try:
        at = json.loads(row[0])['at']
        before = (dt.datetime.fromisoformat(at) - MARGIN).isoformat()
    except (TypeError, ValueError, KeyError):
        return None
    row = db.execute('SELECT done_at FROM history_backfill WHERE account_id=?', (account_id,)).fetchone()
    return (at if row and row[0] and row[0] <= at else before), before


def _noted(db):
    """Every message a learning pass is known to have made or weighed a note from."""
    out = set()
    for value in _ids(db, "SELECT value FROM learning_state WHERE key>=? AND key<?", (history_notes.RUN + ':', history_notes.RUN + ';')):
        record = json.loads(value)
        out |= {e for n in record.get('notes') or () for e in n.get('events') or ()} | {n.get('event') for n in record.get('set_aside') or ()}
    for value in _ids(db, "SELECT value FROM learning_state WHERE key>=? AND key<?", (EVIDENCE + ':', EVIDENCE + ';')):
        out |= set(json.loads(value))
    for value in _ids(db, "SELECT decision_id FROM facts WHERE decision_id GLOB 'history:*'", ()):
        out.add(value.rsplit(':', 1)[-1])
    return {int(e) for e in out if str(e).isdigit()}


FIELDS = 'id,account_id,kind,occurred_at,ingested_at,title,body,metadata'


def rows_of(db, accounts, owner_emails, ids):
    """The owner's own messages with these ids, in their order."""
    found, _ = history_notes._rows_of(db, sorted({a['id'] for a in accounts}), owner_emails, accounts,
                                      f'SELECT {FIELDS} FROM events WHERE deleted=0 AND id IN (SELECT value FROM json_each(?))', (json.dumps(ids),))
    at = {i: n for n, i in enumerate(ids)}
    return sorted(found, key=lambda r: at[r['id']])


def _place(row, personal):
    if not personal:
        return 'work'
    if KINDS[row['kind']]['family'] == MAIL:
        return 'mail'
    return 'groups' if row['group'] or not row['who'] else 'one_to_one'


def _says(text):
    return len(re.findall(r"[^\W_]+", text)) >= WORDS or len(history_notes.NO_SPACES.findall(text)) >= 2 * WORDS


def choose(store, accounts, owner_emails, most, read=(), pause=time.sleep):
    """The ids of at most `most` messages to read, in the order to read them, and how many of each kind (ORDER)."""
    kinds, before, known, skip = json.dumps(history_notes.READS), {}, [], set(read)
    with store.connect() as db:
        learning_loop.ensure(db)
        skip |= _noted(db)
        for a in accounts:
            if a.get('id') and not a.get('shared') and a.get('signals') is not False and (cut := _first_pass(db, a['id'])):
                before[a['id']] = cut
    mine = [a for a in accounts if a.get('id') in before]
    there = 'account_id=? AND deleted=0 AND kind IN (SELECT value FROM json_each(?)) AND ingested_at<=CASE WHEN history=1 THEN ? ELSE ? END'
    for account in before:  # what the first pass took: the same sample of the same messages, all of it (what its turns left, the next pass read)
        with store.connect() as db:
            rows, _ = history_notes._rows_of(db, [account], owner_emails, accounts, f'SELECT {FIELDS} FROM events WHERE {there} ORDER BY occurred_at DESC, id DESC LIMIT ?',
                                             (account, kinds, *before[account], history_notes.SCAN))
        taken = history_notes.richest(rows)
        skip |= {r['id'] for r in taken}
        known += taken
        pause(0.02)

    def pages(which):
        found = []
        with store.connect() as db:
            for a in which:
                found += [tuple(r) for r in db.execute(f'SELECT occurred_at,id FROM events WHERE {there}', (a['id'], kinds, *before[a['id']]))]
        ids = [i for _, i in sorted(found, reverse=True) if i not in skip]
        for n in range(0, len(ids), PAGE):
            with store.connect() as db:
                yield rows_of(db, accounts, owner_emails, ids[n:n + PAGE])
            pause(0.02)  # its own thread, but the same Python: an answer to the owner goes in between
    chosen, order = [], dict.fromkeys(ORDER, 0)

    def take(rows, place):
        fresh, _ = history_notes.unsaid(rows, known + chosen)
        for r in fresh:
            if len(chosen) < most and r['id'] not in skip:  # one that holds several of theirs counts once
                skip.add(r['id'])
                chosen.append(r)
                order[place] += 1
    personal = [a for a in mine if history_notes._area(a) == 'personal']
    for which, home in ((personal, True), ([a for a in mine if a not in personal], False)):
        kept = {place: [] for place in ORDER}
        for rows in pages(which):
            for r in rows:
                place = _place(r, home)
                if _says(r['text']) and len(kept[place]) < PAGE + 2 * most:
                    kept[place].append(r)
            first = 'one_to_one' if home else 'work'
            if len(kept[first]) >= PAGE or len(kept[first]) >= most - len(chosen):
                take(kept.pop(first), first)
                kept[first] = []
            if len(chosen) >= most:
                break
        for place in ORDER:
            take(kept[place], place)
    return [r['id'] for r in chosen], order


# What it did, and undoing it

def report(store):
    """Counts only, never a word of a message or a note."""
    with store.connect() as db:
        s = state(db)
        facts = s.get('facts') or {}
        still = len(_ids(db, 'SELECT id FROM facts WHERE removed_at IS NULL AND id IN (SELECT value FROM json_each(?))', (json.dumps([int(i) for i in facts]),)))
    kinds = {topic: sum(t == topic for t in facts.values()) for topic in history_notes.TOPICS}
    dropped = s.get('dropped') or {}
    tokens = s.get('tokens') or (0, 0)
    return {'state': s.get('state') or 'never', 'why': s.get('why') or '', 'asked': s.get('asked', 0), 'read': s.get('messages', 0),
            'left': len(s['plan']) if s.get('plan') is not None else None, 'chosen': s.get('order') or {}, 'kept': len(facts), 'still_kept': still, 'kinds': kinds,
            'known': sum(dropped.get(why, 0) for why in KNOWN), 'not_kept': dropped, 'tokens_in': tokens[0], 'tokens_out': tokens[1],
            'tokens_guessed': bool(s.get('guessed')), 'model': s.get('model') or '', 'passes': s.get('passes', 0), 'turns': s.get('turns', 0),
            'started': s.get('started'), 'next': s.get('next') if s.get('state') == 'running' else None, 'ended': s.get('ended')}


def undo(store):
    """Remove everything it learned, as the owner's own Remove does, and bring back what it had ended. A note joined since with
    others goes with the joined one only when all of it came from here; else that one stays, and is counted."""
    end(store, 'undone')  # a pass that runs now saves nothing
    with store.connect() as db:
        ours = {int(i) for i in state(db).get('facts') or ()}
        changes = _ids(db, 'SELECT change_id FROM learning_outdated WHERE undone_at IS NULL AND by_fact_id IN (SELECT value FROM json_each(?)) '
                       'AND fact_id NOT IN (SELECT value FROM json_each(?))', (json.dumps(sorted(ours)),) * 2)
        more = True
        while more:
            into = {int(r[0].split(':')[1]) for r in db.execute("SELECT merged_into FROM facts WHERE merged_into GLOB 'fact:[0-9]*' AND id IN (SELECT value FROM json_each(?))",
                                                                (json.dumps(sorted(ours)),))} - ours
            whole = {t for t in into if set(_ids(db, 'SELECT id FROM facts WHERE merged_into=?', (f'fact:{t}',))) <= ours}
            ours, more = ours | whole, bool(whole)
        joined = len(into)
        now_there = _ids(db, 'SELECT id FROM facts WHERE removed_at IS NULL AND id IN (SELECT value FROM json_each(?))', (json.dumps(sorted(ours)),))
    for fact_id in now_there:
        store.forget_fact(fact_id)
    back = 0
    for change in changes:
        try:
            with store.connect() as db:
                learning_loop.undo(db, change)
            back += 1
        except OwnerError:  # changed since, or undone with another: it stays as it is
            continue

    def change(s):
        s['facts'] = {}
        s['removed'] = s.get('removed', 0) + len(now_there)
    _write(store, change)
    return {'removed': len(now_there), 'back': back, 'joined': joined}
