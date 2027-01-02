"""Learning from more of the owner's own older messages, once and only when asked (`assistant learn older`).

A connection's first learning pass reads a sample of a long history (history_notes.own_history), so most of what the
owner wrote before it was never read. This picks messages out of that rest: only ones they sent, no learning pass read,
six words or more and nothing said before; most from one-to-one personal chats, then personal mail, personal groups, and
work (SHARES), spread over many chats and over the years, of each the ones that say most (choose). They go through the ordinary pass (history_notes.run with `older`): the same model, checks and
rules, plus a topic per note, for the counts.

Everything is in one value of learning_state (STATE): ids and counts, never a word of a message. The messages to read
are chosen once (`plan`), so a restart goes on where it was, and what was read stays in `read` for good, so nothing is
read twice, also after Stop, Undo or a second time. It stops by itself when all is read, at the tokens that many
messages take (TOKENS each), or when the model refuses. `facts` is the mark: every note it kept, so Undo removes them in
one go and brings back what they ended. A note's own source stays its message, as for any other (facts.history_fact)."""
import datetime as dt
import itertools
import json
import re
import sqlite3
import time

from machine.kinds import KINDS, MAIL
from machine.learning import history_notes
from machine.learning import loop as learning_loop
from machine.owner_error import OwnerError
from machine.store.facts import EVIDENCE, drop_fact
import timeutil

STATE = 'learn_older'  # learning_state
MOST = 1000  # messages one ask may take
PASS = history_notes.BATCH_MESSAGES * (history_notes.MAX_TURNS - 2)  # what the turns of one pass read
TOKENS = 350  # in and out together, for one message with its share of the checks (measured: about 290)
PRIVATE_TOKENS = 200  # more a message with private matters read along (measured: 100 to 230)
LEAST_TOKENS = 20000  # a small ask: one pass takes its instructions and checks however few it reads
PASS_TOKENS = 300  # what a message still has to have left before a pass takes it
SECONDS = 72  # after a pass, this long for each message it read: 1,000 in some 20 hours
RETRY_SECONDS = 3600
TRIES = 3  # passes in a row that failed before it stops
WORDS = 6
PAGE = 500
MARGIN = dt.timedelta(minutes=30)  # a first pass takes at most this long: what came in live meanwhile a later pass read
ORDER = ('one_to_one', 'mail', 'groups', 'work')
SHARES = {'one_to_one': 60, 'mail': 15, 'groups': 10, 'work': 15}  # of each hundred; what a kind doesn't have goes to one-to-one
PER_CHAT = 40
KNOWN = ('said_again', 'duplicate', 'covered')  # history_notes' reasons that mean Learning has it already


def state(db, key=STATE):
    try:
        row = db.execute('SELECT value FROM learning_state WHERE key=?', (key,)).fetchone()
    except sqlite3.OperationalError:  # a store no learning ran on yet
        return {}
    return json.loads(row[0]) if row else {}


def save(db, found, key=STATE):
    learning_loop.state_set(db, key, json.dumps(found))


def _write(store, change, key=STATE):
    """change(state) in one transaction, so a turn's tokens, a Stop and a pass's end never overwrite each other."""
    with store.connect() as db:
        learning_loop.ensure(db)
        db.execute('BEGIN IMMEDIATE')
        found = state(db, key)
        change(found)
        save(db, found, key)
    return found


def idle(found):
    if found.get('state') == 'running':
        raise OwnerError('It is running already. See: assistant learn older --status')


def start(store, messages, private=False):
    if type(messages) is not int or not 1 <= messages <= MOST:
        raise OwnerError(f'Choose from 1 to {MOST} messages')

    def change(s):
        idle(s)
        s.update(state='running', why='', asked=messages, plan=None, started=timeutil.now(), ended=None, next='', tries=0,
                 limit=sum(s.get('tokens') or (0, 0)) + max(messages * (TOKENS + (PRIVATE_TOKENS if private else 0)), LEAST_TOKENS))
    return _write(store, change)


def end(store, why, only=True, key=STATE):
    """Stop it: `why` in one word. only: just when it runs."""
    def change(s):
        if s.get('state') == 'running' or not only:
            s.update(state='done' if why == 'all_read' else 'stopped', why=why, ended=timeutil.now())
    return _write(store, change, key)


def due(found, now=None):
    return found.get('state') == 'running' and str(found.get('next') or '') <= (now or timeutil.now())


def later(seconds):
    return (dt.datetime.fromisoformat(timeutil.now()) + dt.timedelta(seconds=seconds)).isoformat()


def spent(store, tokens, counted, key=STATE):
    """One answered turn: what it used, also when its pass comes to nothing. counted: its way said it, else it is a guess."""
    def change(s):
        s['tokens'] = [a + b for a, b in zip(s.get('tokens') or (0, 0), tokens)]
        s['turns'] = s.get('turns', 0) + 1
        s['guessed'] = s.get('guessed', 0) + (not counted)
    return _write(store, change, key)


def failed(store, why, key=STATE):
    def change(s):
        s['tries'] = s.get('tries', 0) + 1
        s['next'] = later(RETRY_SECONDS)
        if s['tries'] >= TRIES and s.get('state') == 'running':
            s.update(state='stopped', why=why, ended=timeutil.now())
    return _write(store, change, key)


def drop(store, ids):
    """Chosen messages that are gone or changed since (a later pass reads an edited one): not read here."""
    def change(s):
        s['plan'] = [i for i in s.get('plan') or () if i not in ids]
    return _write(store, change)


def passed(db, found, key=STATE, move=None, seconds=SECONDS):
    """A pass's end, in the transaction that saves its notes. move(state, read): how what was read is kept, else by its id."""
    s = state(db, key)
    read = set(found['read_ids'])
    if move:
        move(s, read)
    else:
        s['plan'] = [i for i in s.get('plan') or () if i not in read]
        s['read'] = sorted({*(s.get('read') or ()), *read})
    s['messages'] = s.get('messages', 0) + len(read)
    s.setdefault('facts', {}).update({str(it['fact_id']): 'work' if it['area'] == 'work' else it.get('topic') or 'other' for it in found['items']})
    for it in found['items']:  # one that several messages say stays when one of them is deleted (facts.said_elsewhere)
        if len(events := {e for e, _ in history_notes.sources_of(it)}) > 1:
            learning_loop.state_set(db, f"{EVIDENCE}:{it['fact_id']}", json.dumps(sorted(events)))
    dropped = s.setdefault('dropped', {})
    for why, n in found['dropped'].items():
        dropped[why] = dropped.get(why, 0) + n
    if read:  # none: its answers could not be read, which counts as a failure (failed)
        s.update(passes=s.get('passes', 0) + 1, tries=0, next=later(len(read) * seconds))
    save(db, s, key)


# Which messages

def _ids(db, sql, args):
    return [r[0] for r in db.execute(sql, args)]


def _first_pass(db, account_id):
    """When this connection's first learning pass ran: (up to when history that had come in counts as there for it, the same
    for a live message, whether its sample was spread over chats), or None before it did. What came in later is the later passes' to read."""
    if history_notes.since(db, account_id) is None:
        return None
    row = db.execute('SELECT value FROM learning_state WHERE key=?', (history_notes.RUN + ':' + account_id,)).fetchone()
    try:
        first = json.loads(row[0])
        at, shares = first['at'], first.get(history_notes.SPREAD) is True
        before = (dt.datetime.fromisoformat(at) - MARGIN).isoformat()
    except (TypeError, ValueError, KeyError):
        return None
    row = db.execute('SELECT done_at FROM history_backfill WHERE account_id=?', (account_id,)).fetchone()
    return (at if row and row[0] and row[0] <= at else before), before, shares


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


def _queue(rows, uncommon, shared):
    """One chat's messages in the order they are taken: from its newest third, its middle and its oldest in turn (by time),
    of each the one that says most first (history_notes.richness), the newer among equals."""
    times = [dt.datetime.fromisoformat(r['occurred_at']).timestamp() for r in rows]
    oldest, span = min(times), (max(times) - min(times)) or 1
    thirds = [[], [], []]
    for r, at in sorted(zip(rows, times), key=lambda x: -x[1]):
        thirds[2 - min(2, int(3 * (at - oldest) / span))].append(r)
    for third in thirds:
        third.sort(key=lambda r: -history_notes.richness(r['title'] + ' ' + r['text'], uncommon, shared))
    return [r for turn in itertools.zip_longest(*thirds) for r in turn if r]


def _taken(queues, most):
    """At most `most` messages, one of each chat in turn, PER_CHAT of one; more of one only when the others have run out."""
    out = []
    for cap in (PER_CHAT, max(map(len, queues), default=0)):
        for n in range(0 if cap == PER_CHAT else PER_CHAT, cap):
            for queue in queues:
                if n < len(queue) and len(out) < most:
                    out.append(queue[n])
    return out


def choose(store, accounts, owner_emails, most, read=(), pause=time.sleep):
    """At most `most` messages to read, in the order to read them (ORDER), spread over kinds (SHARES), chats (_taken) and time
    (_queue): (their ids, {'order': how many of each kind, 'chats': how many conversations, 'years': how many of each year})."""
    kinds, before, known, skip = json.dumps(history_notes.READS), {}, [], set(read)
    with store.connect() as db:
        learning_loop.ensure(db)
        skip |= _noted(db)
        for a in accounts:
            if a.get('id') and not a.get('shared') and a.get('signals') is not False and (cut := _first_pass(db, a['id'])):
                before[a['id']] = cut
    there = 'account_id=? AND deleted=0 AND kind IN (SELECT value FROM json_each(?)) AND ingested_at<=CASE WHEN history=1 THEN ? ELSE ? END'
    ids = []
    for account in before:  # what the first pass took: the same sample of the same messages, all of it (what its turns left, the next pass read)
        with store.connect() as db:
            rows, _ = history_notes._rows_of(db, [account], owner_emails, accounts, f'SELECT {FIELDS} FROM events WHERE {there} ORDER BY occurred_at DESC, id DESC LIMIT ?',
                                             (account, kinds, *before[account][:2], history_notes.SCAN))
            ids += [tuple(r) for r in db.execute(f'SELECT occurred_at,id FROM events WHERE {there}', (account, kinds, *before[account][:2]))]
        taken = history_notes.richest(rows, before[account][2])
        skip |= {r['id'] for r in taken}
        known += taken
        pause(0.02)
    personal = {a['id'] for a in accounts if a.get('id') in before and history_notes._area(a) == 'personal'}
    ids, found = [i for _, i in sorted(ids, reverse=True) if i not in skip], []
    for n in range(0, len(ids), PAGE):
        with store.connect() as db:
            rows = rows_of(db, accounts, owner_emails, ids[n:n + PAGE])
        for r in rows:
            if _says(r['text']) and r['id'] not in skip:  # one that holds several of theirs counts once
                skip.add(r['id'])
                place = _place(r, r['account_id'] in personal)
                found.append({**{k: r[k] for k in ('key', 'id', 'occurred_at', 'title', 'text', 'to', 'heard')}, 'place': place, 'chat': history_notes.chat_of(r)})
        pause(0.02)  # its own thread, but the same Python: an answer to the owner goes in between
    fresh, _ = history_notes.unsaid(found, known)
    queues = {place: {} for place in ORDER}
    for r in fresh:
        queues[r['place']].setdefault(r['chat'], []).append(r)
    words = history_notes.telling_words(fresh)
    queues = {place: [_queue(rows, *words) for rows in chats.values()] for place, chats in queues.items()}
    want = {place: most * SHARES[place] // 100 for place in ORDER[1:]}
    got = {place: min(n, sum(map(len, queues[place]))) for place, n in want.items()}
    got = {'one_to_one': min(most - sum(got.values()), sum(map(len, queues['one_to_one']))), **got}
    for place in ORDER:  # what one-to-one can't fill either goes to the others, in their order
        got[place] += min(most - sum(got.values()), sum(map(len, queues[place])) - got[place])
    chosen = [r for place in ORDER for r in _taken(queues[place], got[place])]
    years = {}
    for r in sorted(chosen, key=lambda r: r['occurred_at']):
        years[r['occurred_at'][:4]] = years.get(r['occurred_at'][:4], 0) + 1
    return [r['id'] for r in chosen], {'order': got, 'chats': len({(r['place'], r['chat']) for r in chosen}), 'years': years}


# What it did, and undoing it

def report(store, key=STATE):
    """Counts only, never a word of a message or a note."""
    with store.connect() as db:
        s = state(db, key)
        facts = s.get('facts') or {}
        still = len(_ids(db, 'SELECT id FROM facts WHERE removed_at IS NULL AND id IN (SELECT value FROM json_each(?))', (json.dumps([int(i) for i in facts]),)))
    kinds = {topic: sum(t == topic for t in facts.values()) for topic in (*history_notes.TOPICS, *sorted({'money', 'faith', 'love'} & set(facts.values())))}
    dropped = s.get('dropped') or {}
    tokens = s.get('tokens') or (0, 0)
    return {'state': s.get('state') or 'never', 'why': s.get('why') or '', 'asked': s.get('asked', 0), 'read': s.get('messages', 0),
            'left': len(s['plan']) if s.get('plan') is not None else None, 'chosen': s.get('order') or {}, 'chats': s.get('chats', 0), 'years': s.get('years') or {}, 'kept': len(facts), 'still_kept': still, 'kinds': kinds,
            'known': sum(dropped.get(why, 0) for why in KNOWN), 'not_kept': dropped, 'tokens_in': tokens[0], 'tokens_out': tokens[1],
            'tokens_guessed': bool(s.get('guessed')), 'model': s.get('model') or '', 'passes': s.get('passes', 0), 'turns': s.get('turns', 0),
            'started': s.get('started'), 'next': s.get('next') if s.get('state') == 'running' else None, 'ended': s.get('ended')}


def forget(db, fact_ids):
    """Facts deleted for good: a new fact may get such an id, and Undo must never take that one."""
    gone = {str(i) for i in fact_ids}
    _off_states(db, gone)
    for change, target in db.execute("SELECT id,target FROM learning_changes WHERE kind='pass'").fetchall():
        made = json.loads(target)
        if any(str(i) in gone for i in made['facts']):
            learning_loop.retarget(db, change, json.dumps({**made, 'facts': [i for i in made['facts'] if str(i) not in gone]}))


def topics(db):
    """{fact id: what it is about} of every note of an older pass or AI chats."""
    keys = _ids(db, "SELECT key FROM learning_state WHERE key=? OR key>=? AND key<?", (STATE, STATE + ':', STATE + ';'))
    return {int(i): topic for key in keys for i, topic in (state(db, key).get('facts') or {}).items()}


def _off_states(db, gone):
    for key in _ids(db, "SELECT key FROM learning_state WHERE key=? OR key>=? AND key<?", (STATE, STATE + ':', STATE + ';')):
        s = state(db, key)
        if gone & set(s.get('facts') or ()):
            s['facts'] = {i: topic for i, topic in s['facts'].items() if i not in gone}
            save(db, s, key)


def take_back(db, ids):
    """Remove these notes, as the owner's own Remove does, and bring back what they ended or took the place of: {'removed',
    'back', 'joined'}. One joined since with others goes with the joined one only when all of it came from here; else that one
    stays, and is counted. One the owner wrote or said is right since is theirs, and stays."""
    ours = {int(i) for i in ids}
    changes = _ids(db, 'SELECT change_id FROM learning_outdated WHERE undone_at IS NULL AND by_fact_id IN (SELECT value FROM json_each(?)) '
                   'AND fact_id NOT IN (SELECT value FROM json_each(?)) AND by_fact_id NOT IN (SELECT id FROM facts WHERE kept_at IS NOT NULL)', (json.dumps(sorted(ours)),) * 2)
    more = True
    while more:
        into = {int(r[0].split(':')[1]) for r in db.execute("SELECT merged_into FROM facts WHERE merged_into GLOB 'fact:[0-9]*' AND id IN (SELECT value FROM json_each(?))",
                                                            (json.dumps(sorted(ours)),))} - ours
        whole = {t for t in into if set(_ids(db, 'SELECT id FROM facts WHERE merged_into=?', (f'fact:{t}',))) <= ours}
        ours, more = ours | whole, bool(whole)
    now_there = _ids(db, 'SELECT id FROM facts WHERE removed_at IS NULL AND kept_at IS NULL AND id IN (SELECT value FROM json_each(?))', (json.dumps(sorted(ours)),))
    back = 0
    for fact_id in now_there:
        drop_fact(db, fact_id)
        back += db.execute('UPDATE facts SET removed_at=NULL,merged_into=NULL WHERE merged_into=? AND id NOT IN (SELECT value FROM json_each(?))',
                           (f'fact:{fact_id}', json.dumps(sorted(ours)))).rowcount
    for change in changes:
        try:
            learning_loop.undo(db, change)
            back += 1
        except OwnerError:  # changed since, or undone with another: it stays as it is
            continue
    return {'removed': len(now_there), 'back': back, 'joined': len(into)}


def undo_pass(db, made):
    """Undo of one pass (learning_changes kind 'pass'), over new messages, older ones or AI chats."""
    take_back(db, made['facts'])
    _off_states(db, {str(i) for i in made['facts']})  # the command's own Undo has nothing left to take of it


def undo(store, key=STATE):
    """Remove everything it learned (take_back), all its passes at once; their lines under Learning say so."""
    end(store, 'undone', key=key)  # a pass that runs now saves nothing
    with store.connect() as db:
        db.execute('BEGIN IMMEDIATE')
        s = state(db, key)
        found = take_back(db, s.get('facts') or ())
        s['facts'] = {}
        s['removed'] = s.get('removed', 0) + found['removed']
        save(db, s, key)
        for change, target in db.execute("SELECT id,target FROM learning_changes WHERE kind='pass' AND status='applied'").fetchall():
            if json.loads(target)['from'] == ('older' if key == STATE else key.partition(':')[2]):
                learning_loop.undone(db, change)
    return found
