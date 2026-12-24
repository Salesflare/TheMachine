"""One question before a review with tools ends (Store.second_look, flag review_who_next): the messages it was given and left
without an answer, asked about once and all together, and once more for what can't be meant (left, asked). Every reason is read from what the review saved and wrote down, no words
are judged and no model is called. It only asks: "nothing to do" is as good an answer, and the next finish is taken as it is."""
import datetime as dt
import json

import timeutil
from machine import said_values, todo_states
from machine.sources.gmail import MAIL_KINDS
from machine.store import review_saves, review_wait
from machine.text import unquoted

READ = 6000  # characters of a message its values are read from
SHOWN = 12  # messages named per reason; the rest are not asked about
WAITING = ('waiting', 'still_waiting')
SAVED = ('SELECT 1 FROM ref_suggestion_events WHERE ref=?', 'SELECT 1 FROM promises WHERE event_id=?')

# reason: what the review is told of it
REASONS = {
    'marked_done': 'you marked a to-do as done on this message, but you also put the message on it, or your line says that to-do covers it or the owner acts '
                   'next. If the owner still has something to do on it, give the message a no_todo line with that to-do as next, and the mark comes off. '
                   'If it is over, a line with next nobody; if someone else is next, suggest with its card_id and waiting_on',
    'left_out': 'left out of reviewed_ids',
    'refused': 'your save for it was refused, as it was about someone else, and nothing says what this message itself needs',
    'not_saved': 'saving a to-do for it failed, and nothing was decided since',
    'owner_next': 'no to-do, while your line says the owner acts next or names a to-do that is not open',
    'no_answer': 'nothing saved and no line about it',
    'open_todo': 'newer than an open to-do of the same conversation, which still says what it said before',
    'not_on_it': 'your line says an open to-do covers it, but the message gives what that to-do lacks. When that changes what the owner does, by when or '
                 'for how much, save it on that to-do',
    'others_todo': 'the to-do your line names is about someone else. If another open to-do says it already, name that one; if none does and '
                   'its own sender needs something from the owner, suggest a new to-do for them, without that card_id',
}
ASK = ('Not finished yet: one look back.\n{left}\nDecide each on what the message says. Nothing to do is as good an answer as a '
       'to-do: then give it a no_todo line with who acts next, and leave it at that. Save only what the owner really needs: suggest for a new '
       'matter; for an open to-do, suggest with its card_id when the message changes what is asked, card_id and waiting_on when the owner did '
       'their part and someone else is next, or looks_handled when it is over. Then finish again, with every message you judged in reviewed_ids.')

# The same for a review in one go (machine/app/batch_review.py), in the words of its answer; what follows it is batch_review.follow_up's
ASK_ONCE = ('One look back.\n{left}\nDecide each on what the message says. Nothing to do is as good an answer as a to-do: then give it a no_todo line with '
            'who acts next, and leave it at that. Add only what the owner really needs: todos for a new matter; for an open to-do, todos with its '
            'card_id when the message changes what is asked, card_id and waiting_on when the owner did their part and someone else is next, or '
            'handled when it is over.')


def _lines(no_todo):
    return [n for n in no_todo if isinstance(n, dict) and str(n.get('event_id') or '').isdigit()] if isinstance(no_todo, list) else []


def owner_next(db, batch, no_todo, ours=False):
    """The no_todo lines that can't stand as they are: next says the owner acts next, or names a to-do that isn't open, and the
    message is on no to-do and no promise. In our own engine (ours) someone else's promise is no answer to "the owner acts next":
    they wait for the owner first ("send me your IBAN, then I'll pay it back"). {event_id: the line}; a line without next is left alone."""
    found = {}
    for line in _lines(no_todo):
        event_id, who = int(line['event_id']), str(line.get('next') or '').strip()
        if event_id not in batch or who.lower() in ('', 'other', 'nobody'):
            continue
        card = db.execute('SELECT status FROM suggestions WHERE id=?', (who,)).fetchone()
        if card and card['status'] in todo_states.OPEN or db.execute(SAVED[0], (event_id,)).fetchone():
            continue
        promised = [r[0] for r in db.execute('SELECT direction FROM promises WHERE event_id=?', (event_id,))]
        if not promised or ours and who.lower() == 'owner' and set(promised) == {'theirs'}:
            found[event_id] = f"\"{' '.join(str(line.get('why') or '').split())[:200]}\" (next: {who[:60]}" + ("; only the other person's promise is saved)" if promised else ')')
    return found


def marked_done(db, batch, no_todo):
    """The messages an open to-do was marked done on (looks_handled) while the review itself says it isn't: its line names that to-do as
    covering the message or says the owner acts next, or it put the message on that to-do too. Mostly a plain reminder of work that
    is still open. {event_id: (that to-do, the to-do in words)}"""
    said, found = {int(n['event_id']): str(n.get('next') or '').strip() for n in _lines(no_todo)}, {}
    for card in db.execute(f'SELECT id,title,handled_hint FROM suggestions WHERE handled_hint IS NOT NULL AND status IN {todo_states.sql(todo_states.OPEN)} ORDER BY id').fetchall():
        for event_id in sorted(_marked_on(card['handled_hint']) & batch):
            who = said.get(event_id, '')
            if who == card['id'] or who.lower() == 'owner' or db.execute('SELECT 1 FROM ref_suggestion_events WHERE ref=? AND suggestion_id=?', (event_id, card['id'])).fetchone():
                found.setdefault(event_id, (card['id'], f"to-do {card['id']} \"{str(card['title'] or '')[:80]}\""))
    return found


def _marked_on(hint):
    """The messages a to-do was marked done on. Read here, not in SQL: a sealed mark opens on its way out of the store."""
    try:
        found = json.loads(hint or '{}')
    except ValueError:
        return set()
    return {int(i) for i in found.get('event_ids') or [] if str(i).isdigit()} if isinstance(found, dict) else set()


def still_open(db, items, no_todo):
    """The to-dos it marked done, was asked about, and said again that they cover the message or that the owner acts next: their
    mark comes off (outcomes.unmark_done)."""
    asked = {i['id'] for i in items if i.get('asked_next') == 'marked_done'}
    said = {int(n['event_id']): str(n.get('next') or '').strip() for n in _lines(no_todo)}
    return sorted({card_id for event_id, (card_id, _) in marked_done(db, asked, no_todo).items() if said.get(event_id, '').lower() in (card_id, 'owner')}) if asked else []


def others_todo(db, batch, no_todo, about_other):
    """The no_todo lines that name an open to-do about someone else, where another customer asks the same thing in the same words
    (2026-12-24). about_other(card_id, event_id): machine/store/whose_matter.py's word. {event_id: that to-do, in words}"""
    found = {}
    for line in _lines(no_todo):
        event_id, card_id = int(line['event_id']), str(line.get('next') or '').strip()
        card = event_id in batch and db.execute('SELECT id,title,status FROM suggestions WHERE id=?', (card_id,)).fetchone()
        if card and card['status'] in todo_states.OPEN and not any(db.execute(q, (event_id,)).fetchone() for q in SAVED) and about_other(card['id'], event_id):
            found[event_id] = f"your line names to-do {card['id']} \"{str(card['title'] or '')[:80]}\""
    return found


def not_on_it(db, batch, no_todo):
    """The no_todo lines that name an open to-do as covering a message with an amount, a date, a time or another number that is
    nowhere on that to-do or in what it was made of (machine/said_values.py). {event_id: that to-do and what it lacks}"""
    found = {}
    for line in _lines(no_todo):
        event_id = int(line['event_id'])
        card = event_id in batch and db.execute('SELECT * FROM suggestions WHERE id=?', (str(line.get('next') or '').strip(),)).fetchone()
        row = card and card['status'] in todo_states.OPEN and not db.execute(SAVED[0], (event_id,)).fetchone() and _message(db, event_id)
        if not row:
            continue
        made_of = db.execute('SELECT e.title,e.body,e.occurred_at FROM ref_suggestion_events j JOIN events e ON e.id=j.ref WHERE j.suggestion_id=? ORDER BY e.occurred_at DESC LIMIT 20', (card['id'],)).fetchall()
        says = [' '.join(str(card[k] or '') for k in ('title', 'body', 'due', 'due_at', 'outcome', 'next_action')), *(f"{e['title']}\n{str(e['body'] or '')[:READ]}\n{str(e['occurred_at'])[:10]}" for e in made_of)]
        new = said_values.lacks(unquoted(str(row['body'] or '')[:READ], str(row['title'] or '')), says, dt.date.fromisoformat(str(row['occurred_at'])[:10]))
        if new:
            found[event_id] = f"to-do {card['id']} \"{str(card['title'] or '')[:80]}\" lacks {', '.join(new[:6])}"
    return found


def _message(db, event_id):
    return db.execute('SELECT title,body,occurred_at FROM events WHERE id=? AND deleted=0', (event_id,)).fetchone()


def decided(db, event_ids, no_todo):
    """Those of these messages that got a promise or a no_todo line."""
    said = {int(n['event_id']) for n in _lines(no_todo)}
    return {i for i in event_ids if i in said or db.execute(SAVED[1], (i,)).fetchone()}


def judged(items, no_todo):
    """The messages answered without being in this finish's reviewed_ids: judged before the question, or with a line of their own."""
    said = {int(n['event_id']) for n in _lines(no_todo)}
    return {i['id'] for i in items if i.get('judged') or i['id'] in said}


def lines(no_todo, replies, but):
    """What the finish that got the question said of the messages it was not asked about, as analyses.whys keeps it (sealed)."""
    found = {}
    for kind, said in (('no_todo', no_todo), ('no_reply', replies)):
        for line in _lines(said):
            if int(line['event_id']) not in but and str(line.get('why') or '').strip():
                found.setdefault(int(line['event_id']), {})[kind] = ' '.join(str(line['why']).split())[:400]
    return found


def with_earlier(db, earlier, no_todo, replies):
    """(no_todo, replies) with those lines, where this finish doesn't say it anew and no to-do was made of the message since."""
    out = []
    for kind, said in (('no_todo', no_todo), ('no_reply', replies)):
        now = {int(n['event_id']) for n in _lines(said)}
        more = [{'event_id': i, 'why': found[kind]} for i, found in earlier.items() if isinstance(found.get(kind), str) and i not in now
                and (kind == 'no_reply' or not db.execute(SAVED[0], (i,)).fetchone())]
        out.append([*said, *more] if more and isinstance(said, list) else more if more and said is None else said)
    return out


def _meta(row):
    try:
        found = json.loads(row['metadata'] or '{}')
    except (TypeError, ValueError):
        return {}
    return found if isinstance(found, dict) else {}


def _threads(rows):
    """The batch's messages by conversation, oldest first; a message with no conversation of its own stands alone."""
    found = {}
    for row in sorted(rows, key=lambda r: r['occurred_at'] or ''):
        m = _meta(row)
        thread = m.get('thread_id') or m.get('conversation_id') or m.get('chat_id') or m.get('channel_id')
        found.setdefault((row['account_id'], str(thread)) if thread else ('', row['id']), []).append(row)
    return found.values()


def _untouched(db, row):
    """The open to-do (id, title) made from an earlier message of this mail thread, or None. A to-do that already waits on someone
    has its own question (waiting_cards_unmoved); in a chat the next message is as often about something else. The + and CROSS
    JOIN keep SQLite on the thread's own index (events_thread_id): by account or time it reads years of mail, once per conversation."""
    thread = _meta(row).get('thread_id')
    if row['kind'] not in MAIL_KINDS or not thread:
        return None
    for card in db.execute("SELECT DISTINCT s.id,s.title,s.outcome,s.status FROM events e CROSS JOIN ref_suggestion_events j ON j.ref=e.id JOIN suggestions s ON s.id=j.suggestion_id "
                           "WHERE +e.account_id=? AND +e.kind=? AND e.deleted=0 AND +e.occurred_at<? AND json_extract(e.metadata,'$.thread_id')=? AND s.handled_hint IS NULL ORDER BY s.id",
                           (row['account_id'], row['kind'], row['occurred_at'], thread)):
        state = (json.loads(card['outcome'] or '{}') or {}).get('state')
        if card['status'] in todo_states.OPEN and state not in WAITING:
            return card['id'], str(card['title'] or '')[:80]
    return None


def left(db, items, reviewed_ids, no_todo, replies, since, hidden=(), about_other=lambda card_id, event_id: False, asked=None, ours=False):
    """{event_id: (reason, what the review is told)}. hidden: messages it may not be asked about. asked: the messages it was
    asked about before, None when it wasn't asked yet; then only what it can't have meant is. ours: a run of our own engine, which
    is asked two more things: their promise alone, and a to-do that lacks what the message says (measured there, 2026-12-24)."""
    batch = {i['id'] for i in items if not i.get('excluded')} - set(hidden)
    if not batch:
        return {}
    said = {int(n['event_id']): str(n.get('next') or '').strip() for n in _lines(no_todo)}
    answered = {*said, *(int(r['event_id']) for r in _lines(replies))}
    rows = {r['id']: r for r in db.execute('SELECT id,account_id,kind,title,occurred_at,metadata FROM events WHERE id IN (SELECT value FROM json_each(?)) AND deleted=0', (json.dumps(sorted(batch)),))}
    saved = {i for i in batch if any(db.execute(q, (i,)).fetchone() for q in SAVED)}
    carded = {i for i in batch if db.execute(SAVED[0], (i,)).fetchone()}
    found = {}

    def ask(event_id, reason, more=''):
        if event_id in rows:
            found.setdefault(event_id, (reason, f"{event_id} \"{str(rows[event_id]['title'] or '')[:80]}\"" + (f': {more}' if more else '')))
    for event_id, (_, line) in (marked_done(db, batch, no_todo) if asked is None else {}).items():
        ask(event_id, 'marked_done', line)
    for event_id, line in others_todo(db, batch, no_todo, about_other).items():
        ask(event_id, 'others_todo', line)
    for event_id, line in owner_next(db, batch - (asked or set()), no_todo, ours).items():  # said twice, it is meant
        ask(event_id, 'owner_next', line)
    for event_id in sorted({i['id'] for i in items if i.get('refused') and i.get('asked_next') != 'refused'} & batch - saved - answered):  # the app's own word (Store.refused_save)
        ask(event_id, 'refused')
    if asked is not None:
        return found
    for event_id, line in (not_on_it(db, batch - set(found), no_todo) if ours else {}).items():
        ask(event_id, 'not_on_it', line)
    for event_id in sorted(review_saves.failed_since(db, sorted(batch), since) - saved - answered):
        ask(event_id, 'not_saved')
    if reviewed_ids is not None:
        for event_id in sorted(batch - set(reviewed_ids) - set(said)):
            ask(event_id, 'left_out')
    for thread in _threads(rows.values()):
        ids, last = {r['id'] for r in thread}, thread[-1]
        if ids & set(found) or ids & carded:
            continue
        card = _untouched(db, last)
        if card and (said.get(last['id']) != card[0] or 'SENT' in (_meta(last).get('labels') or ())):  # "it says all of it" can't be so once the owner wrote
            ask(last['id'], 'open_todo', f'to-do {card[0]} "{card[1]}"')
        elif not card and not ids & (saved | answered) and not review_wait.can_wait({**dict(last), 'deleted': 0}):  # not mail and notices machines send
            ask(last['id'], 'no_answer')
    return found


def question(found, ask=ASK):
    """(the words, {event_id: reason} of those named)"""
    parts, named = [], {}
    for reason, means in REASONS.items():
        ids = [i for i, (why, _) in found.items() if why == reason][:SHOWN]
        named.update(dict.fromkeys(ids, reason))
        if ids:
            parts.append(f"- {means}: " + '; '.join(found[i][1] for i in ids))
    return ask.format(left='\n'.join(parts)), named


def since():
    return (timeutil.clock() - dt.timedelta(hours=review_saves.FAILED_HOURS)).isoformat()
