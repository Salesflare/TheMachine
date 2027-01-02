"""The Store's promises (refactor PR 17): what the owner and others said they'd do. Saving and settling a promise, when
one is checked, the promises page and the ones that slipped. A mixin of Store (assistant.py), like App's mixins. Moved
out of assistant.py as is."""
import datetime as dt
import email.utils
import json
import re
import sqlite3
import uuid

from machine.people import bounces
from machine import change_log
from machine.people import follow_ups
from machine.graph import core as graph
import i18n
from machine import locale_prefs
from machine import mail_senders
from machine.action_basis import OWNER_SOURCES
from machine.sources.slack import slack_ids_named, slack_name_table
from machine.store import action_outcomes, decision_rows, graph_identifiers, mail_met, todo_moves
from machine.store.cards import awaiting_answer, awaiting_key, same_thread_card
from machine.store.promise_aside import NOT_ASIDE, SET_ASIDE
from machine.store.review import AUTOMATED_LABELS, CARD_OPEN, own_message, ROBOT_SENDER
from machine.store.facts import SAME_ITEM_MAX
from machine.store.voices import OWN_KINDS
from machine.mail_quotes import PREFIX

# What a save the owner's Not needed holds back tells the agent: a task that also asked for more keeps that part
SAID_AGAIN = ('Not saved: the owner said Not needed to this task from that message. If it also asks for something '
              'else, save only that other task, on its own.')
# The refusal of a promise closed as kept by the message it was made in, and what to do instead
SAID_NOT_DONE = ('Not closed: {} is where this was promised, or older, so it can\'t show it was done. Leave the promise open: the service checks it when due. '
                 'If an open to-do is about it and the message changes that to-do, update the to-do (suggest with its card_id). If the message says it is '
                 'done already, it was no promise: status dropped. Kept needs a later message in event_ids.')
from machine.text import _address, encoded, mail_people, unquoted, without_forward
from machine.learning import memory_use
from machine.runs import run_stamp
from machine import todo_areas
from timeutil import days_since, local_tz, now
from machine import kinds, todo_states
from machine.owner_error import OwnerError


# When an open promise is checked without a date: the owner's own after 3 days, someone else's after a week.
PROMISE_CHECK_DAYS = {'mine': 3, 'theirs': 7}
# The refusal's way on for a promise stated for the owner where this store can't hold it (a meeting, notes, a recap a
# teammate sent): the review keeps it as a to-do, never drops it (the batched review does that itself, batch_review.fell_back)
MEETING_PROMISE = 'a promise stated for the owner in a meeting, notes or a recap goes in as a to-do (suggest) instead'


def promise_check_at(direction, due, made_at, digest_at='08:30', current=None):
    """When an open promise is checked: the owner's own the morning before it's due, so its to-do comes with a day to
    get it done (never sooner than three hours from now), someone else's the morning after; undated ones after
    PROMISE_CHECK_DAYS."""
    current = current or dt.datetime.fromisoformat(now())
    hour, minute = (int(x) for x in digest_at.split(':'))
    if due:
        day = dt.date.fromisoformat(due) + dt.timedelta(days=1 if direction == 'theirs' else -1)
    else:
        day = dt.datetime.fromisoformat(made_at).astimezone(local_tz()).date() + dt.timedelta(days=PROMISE_CHECK_DAYS[direction])
    target = dt.datetime.combine(day, dt.time(hour, minute), local_tz())
    if direction == 'mine':
        target = max(target, current + dt.timedelta(hours=3))
    return target.astimezone(dt.timezone.utc).isoformat()


def before_blocked(db, event_id, check_at, digest_at='08:30', thread=True):
    """Someone else's promise that an open to-do with a deadline waits on (a to-do holding the promise's message, or with
    thread the one in its thread): checked the morning before that deadline when that is sooner (never sooner than three
    hours from now), so the chase comes while it can still help. check_at as it was otherwise."""
    marks = ','.join('?' * len(CARD_OPEN))
    dues = [r['due'] for r in db.execute(f"SELECT s.due,s.dedupe_key FROM ref_suggestion_events j JOIN suggestions s ON s.id=j.suggestion_id WHERE j.ref=? AND s.status IN ({marks}) "
                                         "AND s.due IS NOT NULL", (event_id, *CARD_OPEN)) if not r['dedupe_key'].startswith('promise:')]
    if not dues and thread:
        row = db.execute('SELECT id,account_id,kind,metadata FROM events WHERE id=?', (event_id,)).fetchone()
        card = row and same_thread_card(db, [row])
        if card and card['status'] in CARD_OPEN and card['due'] and not card['dedupe_key'].startswith('promise:'):
            dues = [card['due']]
    try:
        deadline = min(dt.date.fromisoformat(str(d)[:10]) for d in dues) if dues else None
    except ValueError:
        return check_at
    if not deadline:
        return check_at
    hour, minute = (int(x) for x in digest_at.split(':'))
    target = max(dt.datetime.combine(deadline - dt.timedelta(days=1), dt.time(hour, minute), local_tz()),
                 dt.datetime.fromisoformat(now()) + dt.timedelta(hours=3))
    return target.astimezone(dt.timezone.utc).isoformat() if target < dt.datetime.fromisoformat(check_at) else check_at


def promise_logged(db, promise_id, kind, detail=None, event_ids=()):
    """One line of a promise's history. A promise kept also gets its outcome, with the messages that showed it
    (action_outcomes.promise_kept: event_ids, or the one its detail names)."""
    stamp = now()
    db.execute('INSERT INTO promise_log(promise_id,at,kind,detail) VALUES(?,?,?,?)', (promise_id, stamp, kind, None if detail is None else str(detail)))
    if kind == 'kept':
        action_outcomes.promise_kept(db, promise_id, detail, event_ids, at=stamp)


def set_promise_aside(db, promise, why):
    """A second look found no promise (machine/app/promise_look.py): close it with the reason, when nobody touched it since. True when it was."""
    row = db.execute("SELECT p.* FROM promises p WHERE p.id=? AND p.status='open' AND p.updated_at=? "
                     "AND NOT EXISTS (SELECT 1 FROM promise_log l WHERE l.promise_id=p.id AND l.kind NOT IN ('twin','checked'))",
                     (promise['id'], promise['updated_at'])).fetchone()
    if not row:
        return False
    change_log.change(db, 'promises', (row['id'],), {'note': why}, now(), 'review')  # kept first
    db.execute("UPDATE promises SET status='dropped',note=?,updated_at=? WHERE id=?", (why, now(), row['id']))
    promise_logged(db, row['id'], SET_ASIDE)
    return True


def only_its_own(db, promise, event_ids):
    """The messages named to show a promise kept, when they can't: each one is the message that made it (or agreed to it, or gave
    it its new date) or an older one. '' otherwise, also when none is named. A coding session goes on under one id, so it can show
    both."""
    ids = {int(i) for i in event_ids or () if str(i).isdigit()}
    rows = db.execute('SELECT id,kind,occurred_at FROM events WHERE id IN (SELECT value FROM json_each(?)) ORDER BY id', (json.dumps(sorted(ids)),)).fetchall()
    said = {promise['event_id'], *(int(r[0]) for r in db.execute("SELECT detail FROM promise_log WHERE promise_id=? AND kind IN ('together','source')", (promise['id'],))
                                   if str(r[0]).isdigit())}
    shows = [r for r in rows if r['kind'] in kinds.CODING_SESSIONS or r['id'] not in said and not (r['kind'] in OWN_KINDS and r['occurred_at'] < promise['made_at'])]
    return '' if shows or not rows else ', '.join(str(r['id']) for r in rows)


def owner_dropped(db, event_id, direction):
    """The promises from this message and direction the owner said Not needed to: on the promise's row (promise_log
    'dropped' by the dashboard) or on the to-do it became (rejected by the owner: OWNER_SOURCES). Newest last."""
    out = []
    for row in db.execute('SELECT id,status,what,suggestion_id FROM promises WHERE event_id=? AND direction=? ORDER BY id', (event_id, direction)).fetchall():
        if row['status'] == 'dropped' and db.execute(
                "SELECT 1 FROM promise_log WHERE promise_id=? AND kind='dropped' AND detail='dashboard'", (row['id'],)).fetchone():
            out.append({'id': row['id'], 'status': 'dropped', 'what': row['what']})
            continue
        card = promise_card(db, row['suggestion_id']) if row['status'] == 'carded' else None
        if card and card['status'] == 'rejected' and db.execute(
                f"SELECT 1 FROM decisions WHERE suggestion_id=? AND choice='reject' AND source IN ({','.join('?' * len(OWNER_SOURCES))})",
                (card['id'], *OWNER_SOURCES)).fetchone():
            out.append({'id': row['id'], 'status': 'dropped', 'what': row['what']})
    return out


def promise_state(row):
    """open, card (its card is out), kept, dropped or answered; a card closes the promise with it. A promise whose
    to-do is gone reads open again, so it never says "a to-do now" without one to open."""
    if row['status'] == 'carded':
        if not row.get('card_status'):
            return 'open'
        return {'completed': 'kept', 'rejected': 'dropped'}.get(row['card_status'], 'card')
    return row['status']


def promise_card(db, suggestion_id):
    """A promise's to-do as it stands now: the one the owner merged it into (merge_answer keeps its key there), else its
    own; None when there is none any more."""
    pick = 'SELECT id,status,dedupe_key,handled_hint,outcome,title FROM suggestions '
    card = db.execute(pick + 'WHERE id=?', (suggestion_id,)).fetchone() if suggestion_id else None
    seen = set()
    while card and card['status'] == 'rejected' and card['id'] not in seen:
        seen.add(card['id'])
        if not db.execute("SELECT 1 FROM decisions WHERE suggestion_id=? AND choice='merge'", (card['id'],)).fetchone():
            break
        into = db.execute(pick + 'WHERE id=(SELECT suggestion_id FROM suggestion_keys WHERE dedupe_key=? AND suggestion_id!=? ORDER BY created_at DESC LIMIT 1)',
                          (card['dedupe_key'], card['id'])).fetchone()
        if not into:
            break
        card = into
    return dict(card) if card else None


def promise_open_card(db, row):
    """A carded promise's to-do while it is still open (promise_card), as its whole row; else None."""
    card = promise_card(db, row['suggestion_id'])
    if not card or card['status'] not in CARD_OPEN:
        return None
    return dict(db.execute('SELECT * FROM suggestions WHERE id=?', (card['id'],)).fetchone())


def card_looks_done(card):
    """The Machine's word, with a record behind it, that a promise's open to-do is done (a later message showed it, or a
    teammate's Machine closed theirs: handled_hint): its reason, else None. A run that only judged it done already
    (outcome already_done) has no record: that to-do looks done for the owner's Mark done, and closes nothing here."""
    if not card or card['status'] in todo_states.CLOSED_OR_SNOOZED or not card['handled_hint']:
        return None
    try:
        hint = json.loads(card['handled_hint'] or 'null')
    except (TypeError, ValueError):
        hint = None
    why = ' '.join(str(hint.get('reason') or '').split())[:160] if isinstance(hint, dict) else ''
    return i18n.t('The Machine saw it done: {}.', why.rstrip('.')) if why else i18n.t('The Machine saw it done.')


# A title too long for a to-do ends at a clause (", ", " and ", " then "...) or else a word, with an ellipsis, never
# mid-word or on a word that leaves the sentence hanging ("verify they still", "the number of").
TITLE_CLAUSE = re.compile(r'[,;]\s+|\s+(?:and|or|but|then|so|while|because|before|after|once|until)\s+|\s+[-–]\s+')


TITLE_DANGLING = frozenset('a an the and or but then so to of for with in on at by from into about as that which who '
                           'they it he she we you is are was be will would can could should may might still also how '
                           'many much more less if when while because before after once until not no their its his her my your our'.split())


def fit_title(text, limit=90, keep=0):
    """A to-do title that fits `limit` characters: as it is when it fits; else up to its last clause boundary that
    leaves a useful title (after the first `keep` characters, a prefix such as "Waiting on Sam: "), else up to a word,
    without hanging words at the end; '…' says it goes on."""
    text = ' '.join(str(text or '').split())
    if len(text) <= limit:
        return text
    room = text[:limit]  # the ellipsis takes one: a cut always ends before `limit`
    floor = max(keep + 12, limit * 2 // 5)
    cuts = [m.start() for m in TITLE_CLAUSE.finditer(room) if floor <= m.start() <= limit - 1]
    if cuts:
        cut = room[:cuts[-1]]
    else:
        cut = room[:limit - 1]
        cut = cut.rsplit(' ', 1)[0] if ' ' in cut[keep:] else cut
        words = cut.split(' ')
        while len(words) > 1 and len(' '.join(words)) > keep + 1 and words[-1].strip(',;:.-').casefold() in TITLE_DANGLING:
            words.pop()
        cut = ' '.join(words)
    return cut.rstrip(' ,;:.-–') + '…'


PROMISE_TITLE_MAX, PROMISE_WHAT_MAX = 90, 80


def promise_title(p, title):
    """A promise to-do's title, short enough for a to-do: cut at a clause (fit_title), after "Waiting on Sam: "."""
    keep = title.index(': ') + 2 if p['direction'] != 'mine' and ': ' in title else 0
    return fit_title(title, PROMISE_TITLE_MAX, keep)


# who as an identifier the review read off a message instead of a name: a WhatsApp number, a WhatsApp chat id, an address
WHO_WHATSAPP = re.compile(r'(?:wa:\+?|\+)?(\d{6,15})(?:@s\.whatsapp\.net)?')
WHO_ADDRESS = re.compile(r'(?:email:)?([^@\s:<>]+@[^@\s<>]+\.[^@\s<>]+)')


def identifier_named(db, who):
    """who by the person's name when it is only an identifier ("wa:32470000301", "ann@client.example"): the graph's
    person with it. A WhatsApp number no one is known for reads as a phone number, never the internal "wa:" form."""
    phone, address = WHO_WHATSAPP.fullmatch(who), WHO_ADDRESS.fullmatch(who)
    key = 'wa:' + phone[1] if phone else 'email:' + address[1].lower() if address else None
    if not key:
        return who
    try:
        row = db.execute("SELECT name FROM graph_nodes WHERE id=? AND kind='person'", (key,)).fetchone() or next(iter(
            graph_identifiers.rows(db, 'n.name,n.info', [key], "SELECT name,info FROM graph_nodes WHERE kind='person' AND info LIKE ?",
                                   ['%"' + key + '"%'])), None)
    except sqlite3.OperationalError:
        row = None  # no graph yet
    name = ' '.join(str(row[0] or '').split()) if row else ''
    if name and not WHO_WHATSAPP.fullmatch(name) and not WHO_ADDRESS.fullmatch(name):
        return name
    return '+' + phone[1] if phone else who


def someone_answered(db, row, to, own):
    """Whether someone the owner's email asked (to) wrote in its thread after it: from any address of theirs, or someone
    at their company for them. Not their out-of-office, a notice that names them, or anyone else in the thread. A
    delivery report is no silence either (machine/people/bounces.py tells what bounced)."""
    theirs = {a for x in to for a in graph_identifiers.known_addresses(db, x)}
    company = lambda address: address.rpartition('@')[2]
    companies = {company(a) for a in to} - graph.FREEMAIL - {company(a) for a in own}
    for (data,) in db.execute("SELECT metadata FROM events WHERE +account_id=? AND +kind='gmail.message' AND deleted=0 AND +occurred_at>? "
                              "AND json_extract(metadata,'$.thread_id')=?", (row['account_id'], row['occurred_at'], json.loads(row['metadata']).get('thread_id'))):
        m = json.loads(data)
        sender = _address(m.get('from'))
        if sender in own or bounces.system_sender(m.get('from')):
            return True
        if mail_senders.wrote(m, theirs) or company(sender) in companies and not mail_senders.bulk(sender) and not mail_senders.automatic_answer(m):
            return True
    return False


def unknown_sender(db, event, own):
    """True when an email's sender is someone the owner doesn't know: they never wrote to them (mail_cleanup.Known: getting
    mail is not knowing someone), they are no colleague (the owner's own domain) and the owner gave them no role. Their
    promise is kept, marked unverified: their word only, like a role a review read in their own message."""
    from machine.routines import mail_cleanup  # here, not at the top: it reads the store's review_wait
    m = event['metadata'] if isinstance(event['metadata'], dict) else json.loads(event['metadata'] or '{}')
    address = _address(m.get('from')) if event['kind'] == 'gmail.message' else ''
    if not address or '@' not in address:
        return False
    domain = address.rsplit('@', 1)[1]
    if domain not in graph.FREEMAIL and any(a.endswith('@' + domain) for a in own):
        return False
    if mail_cleanup.Known(db).wrote_to(address):
        return False
    # Mail they sent it before the Graph caught up: the rows are read and opened here (message protection seals the
    # recipients, so SQL can't search them), the newest first
    to = lambda m: {x for _, x in mail_senders.addresses([m[k] for k in ('to', 'cc', 'bcc') if m.get(k)])}
    sent = db.execute("SELECT e.metadata FROM events e WHERE e.kind='gmail.message' AND e.deleted=0 AND "
                      + mail_cleanup._BY_OWNER.format('e') + ' ORDER BY e.occurred_at DESC LIMIT 2000')
    if any(address in to(r[0] if isinstance(r[0], dict) else json.loads(r[0] or '{}')) for r in sent):
        return False
    try:
        roles = db.execute("SELECT json_extract(n.info,'$.role_by') FROM graph_identifiers i JOIN graph_nodes n ON n.id=i.node_id WHERE i.identifier=?",
                           ('email:' + address,)).fetchall()
    except sqlite3.OperationalError:
        roles = []  # no graph yet
    return not any(r[0] == 'owner' for r in roles)


def who_named(db, who):
    """who as the dashboard and to-dos say it: by name, whatever the review knew them by (a Slack member id, a number)."""
    return identifier_named(db, slack_ids_named(db, who))


def promise_who_named(db, p):
    """The promise with who by the person's name ("Slack teammate U02AB3CD4" as "Sam Lee"), for its to-do's title and
    body. One whose name isn't known yet keeps the id, which is named when shown."""
    p = {**p, 'who': identifier_named(db, p['who'])}
    ids = graph.slack_ids_in(p['who'])
    names = slack_name_table(db, ids) if ids else {}
    return {**p, 'who': slack_ids_named(db, p['who'], names)} if ids and ids <= names.keys() else p


def named_in(who, what):
    """Whether what was promised already names who it is for: in full, or by their first name ("give Sam a month"). A first
    name counts only as a name, capitalized inside the sentence, so "mark the invoice paid" isn't taken for Mark."""
    if who.lower() in what.lower():
        return True
    first = who.split()[0] if len(who.split()) > 1 else ''
    return first[:1].isupper() and bool(re.search(r'(?<=\S\s)' + re.escape(first) + r"(?!\w)", what))


AFTER_THEIRS = 'after theirs'  # a promise of the owner's on the to-do that waits for theirs: next once theirs came (promise_log)


def after_theirs(db, suggestion_id):
    """The owner's own open promises that wait on this to-do for the other side's part (promise_checks.join_todo)."""
    return [r[0] for r in db.execute("SELECT id FROM promises WHERE suggestion_id=? AND status='carded' AND direction='mine' AND (SELECT detail "
                                     "FROM promise_log WHERE promise_id=promises.id AND kind='carded' ORDER BY id DESC LIMIT 1)=?", (suggestion_id, AFTER_THEIRS))]


def owners_part_next(db, suggestion_id, stamp):
    """The Machine closes a to-do because theirs came: what the owner promised for it isn't done with that. It is open
    again and due now, so its check reads what came and it is the owner's next to-do, unless it was done already."""
    for promise_id in after_theirs(db, suggestion_id):
        db.execute("UPDATE promises SET status='open',suggestion_id=NULL,check_at=?,updated_at=? WHERE id=?", (stamp, stamp, promise_id))


def promise_text(p):
    """A promise card's title and body. The title says what was promised; the body adds only who and when, in one
    short line, so the card never says the same thing twice."""
    made = dt.datetime.fromisoformat(p['made_at']).astimezone(local_tz())
    said = locale_prefs.day_text(made)
    due = dt.date.fromisoformat(p['due']) if p.get('due') else None
    # The due chip says when it is due; the line adds it only when it isn't the day it was said
    t = i18n.t  # written once, when the card is made: in the owner's language then
    by = due and due != made.date() and locale_prefs.day_text(due)
    if p['direction'] == 'theirs' and p.get('refund') and due:
        from machine.todos import refunds  # here, not at the top: it reads the store's review_wait
        refund = refunds.load(p['refund'])
        if refund:  # money back that didn't come in: "Chase the €42 refund from Acme"
            return refunds.text(p, refund, said, locale_prefs.day_text(due))
    if p['direction'] == 'mine':
        title = p['what'][:1].upper() + p['what'][1:]
        title = title if named_in(p['who'], p['what']) or len(title) + len(p['who']) > 84 else title + t(' for {}', p['who'])
        body = (t('You promised {} on {} to do this by {}. Nothing shows it done yet.', p['who'], said, by) if by else
                t('You promised {} on {}. Nothing shows it done yet.', p['who'], said))
    else:
        title = t('Waiting on {}: {}', p['who'], p['what'])
        first = p['who'].split()[0] if p['who'].split() else p['who']
        # A Slack member not named yet ("Slack teammate U02AB3CD4"): its first word is no first name
        if len(title) > PROMISE_TITLE_MAX and first != p['who'] and not graph.slack_ids_in(p['who']):
            title = t('Waiting on {}: {}', first, p['what'])  # the person chip says who in full
        body = (t('Promised on {} for {}. Nothing has come in yet, so a short nudge may help.', said, by) if by else
                t('Promised on {}. Nothing has come in yet, so a short nudge may help.', said))
        if p.get('unverified'):  # a sender the owner doesn't know (unknown_sender): their word only, said first so a phone shows it
            body = t('Unverified: you haven’t written to {} before.', p['who']) + ' ' + body
    return title, body


OWED_PREFIX = 'still-owed:'  # the decision that kept a to-do open after a reply that only promised its work
OWED_PREFIX_END = 'still-owed;'  # exclusive upper bound for range-scanning OWED_PREFIX on decisions.id
OWED_CHECK_PREFIX = 'still-owed-checked:'  # append-only model judgment of an owed_unsure send: 'owed', 'none' or 'unsure'
OWED_CHECK_HOURS = 24  # only recent unsure sends are judged in the background (bounded window, no surge on upgrade)


def _owed_body(who, stamp, unsure=False):
    said = locale_prefs.day_text(dt.datetime.fromisoformat(stamp).astimezone(local_tz()))
    return (i18n.t('Your reply to {} was sent on {}. Kept open in case the work is still to do.', who, said) if unsure else
            i18n.t('Your reply to {} was sent on {}. The work is still to do.', who, said))[:700]


def _owed_events(db, event_ids):
    ids = [i for i in json.loads(event_ids or '[]') if isinstance(i, int)]
    if not ids:
        return []
    return [dict(r) for r in db.execute("SELECT id,account_id,kind,occurred_at,title,body,metadata FROM events WHERE id IN (SELECT value FROM json_each(?)) AND deleted=0 "
                                        'ORDER BY occurred_at DESC', (json.dumps(list(ids)),))]


def _parse_json(value):
    try:
        parsed = json.loads(value) if isinstance(value, str) else value
    except (TypeError, ValueError):
        return {}
    return parsed if isinstance(parsed, dict) else {}


def _record_owed_promise(db, suggestion_id, action, owed, event, events, stamp, digest_at='08:30', single=False, by='review'):
    """Keep or update one carded 'mine' promise on suggestion_id from a sent reply's still_owed ({what, due}).
    `what` is sealed with a fresh nonce each time, so matching opens this to-do's own carded rows in Python."""
    known = [dict(r) for r in db.execute("SELECT id,what FROM promises WHERE suggestion_id=? AND status='carded' AND direction='mine' ORDER BY id DESC", (suggestion_id,))]
    check_at = promise_check_at('mine', owed.get('due'), stamp, digest_at)
    same = next((p for p in known if p['what'] == owed['what']), None)
    if not same and known and single:
        same = known[0]  # already a promise of the owner's (a promise to-do): the reply gives it its new date, never a second one
    if same:
        if owed.get('due'):
            change_log.change(db, 'promises', (same['id'],), {'due': owed['due']}, stamp, by)  # the date before, kept first
            db.execute('UPDATE promises SET due=?,check_at=?,updated_at=? WHERE id=?', (owed['due'], check_at, stamp, same['id']))
            promise_logged(db, same['id'], 'due', owed['due'])
        return same['id']
    who = reply_who(db, action, events)
    if not event or len(who) < 2:
        return None  # nothing to tie a promise to: the open to-do with its date carries it
    cursor = db.execute("INSERT INTO promises(direction,who,what,due,check_at,event_id,account_id,status,suggestion_id,created_at,updated_at) "
                        "VALUES('mine',?,?,?,?,?,?,'carded',?,?,?) ON CONFLICT(event_id,direction,who,what) DO NOTHING",
                        (who, owed['what'], owed.get('due'), check_at, event['id'],
                         event['account_id'], suggestion_id, stamp, stamp))
    if cursor.rowcount:
        promise_logged(db, cursor.lastrowid, 'carded')
        return cursor.lastrowid
    return None


def reply_who(db, action, events):
    """Who a sent reply went to, by name: the Graph's, else the name their own email to the owner gave."""
    who = ' '.join(str(action.get('to_name') or next(iter(action.get('to') or ()), '') or '').split())
    who = who_named(db, who)[:80] if who else ''
    if '@' in who:  # an address the Graph has no name for yet: the name its own email to the owner gave
        for e in events:
            m = e['metadata'] if isinstance(e['metadata'], dict) else json.loads(e['metadata'] or '{}')
            name, address = email.utils.parseaddr(str(m.get('from') or ''))
            if address.lower() == who.lower() and len(name.strip()) >= 2:
                return ' '.join(name.split())[:80]
    return who


def keep_owed(db, row, sents, job_id, stamp, digest_at='08:30'):
    """Replies went out (sents, each as approved) and one only answers for the owner's real work (its still_owed, judged
    by meaning on the words that went out): the to-do stays open for that work instead of Done, with the soonest
    promised day as its due, nothing drafted left on it and its line saying what was promised. Each promise is kept with
    it (status carded: this to-do is it), so the promises page shows it, a review that reads the sent reply finds it
    instead of making a second one, and it reads kept when the to-do is done.
    One the owner edited after that judgment (owed_unsure) may do the work or promise another day: the to-do stays open
    with its own due and no promise, until a message shows it done (handled_check) or the review of the sent reply
    records what it promises (it joins this to-do when due)."""
    sents = [sents] if isinstance(sents, dict) else list(sents)
    owed_sents = [a for a in sents if a.get('still_owed')]
    dues = [a['still_owed']['due'] for a in owed_sents if a['still_owed'].get('due')]
    due = min(dues) if dues else row['due']
    events = _owed_events(db, row['event_ids'])
    lead = (owed_sents or [a for a in sents if a.get('owed_unsure')] or sents)[0]
    who = reply_who(db, lead, events)
    body = _owed_body(who, stamp, unsure=not owed_sents) if len(who) >= 2 else row['body']  # the due chip says when, so a moved date never leaves this line stale
    # The draft went out: what it followed (based_on) goes with it, the work left is the to-do's own
    db.execute("UPDATE suggestions SET due_at=CASE WHEN due=? THEN due_at END,due=?,body=?,based_on=NULL,next_action=NULL,outcome=NULL,handled_hint=NULL,early=0,snoozed_until=NULL,"
               'resume_status=NULL,undo_until=NULL,deliver_after=NULL,feedback_until=NULL WHERE id=?', (due, due, body, row['id']))
    todo_moves.transition(db, row['id'], todo_states.PENDING, 'still_owed', at=stamp)
    decision_rows.write(db, OWED_PREFIX + job_id, row['id'], 'update', '' if owed_sents else UNSURE, 'assistant', stamp, who=decision_rows.BY_MACHINE, ignore=True)
    db.execute("UPDATE deliveries SET status='cancelled',reminder=0 WHERE suggestion_id=? AND status='queued'", (row['id'],))
    db.execute('UPDATE deliveries SET needs_edit=1 WHERE suggestion_id=? AND message_id IS NOT NULL', (row['id'],))
    event = events[0] if events else None
    for action in owed_sents:
        _record_owed_promise(db, row['id'], action, action['still_owed'], event, events, stamp, digest_at, single=len(owed_sents) == 1)


UNSURE = 'unsure'  # keep_owed's decision for a reply edited after its still_owed was judged: open, nothing promised on record


def sent_job_id(event):
    """The action_jobs id that sent this event, if linked by sent_echo, commit_page or LinkedIn's originToken."""
    m = _parse_json(event['metadata'])
    echo = m.get('sent_echo') if isinstance(m.get('sent_echo'), dict) else {}
    return m.get('sent_job') or echo.get('job') or m.get('linkedin_sent_job') or None


def _unchecked_owed_jobs(db, suggestion_id):
    """Sent action_jobs on suggestion_id whose edited draft carried owed_unsure and have no OWED_CHECK_PREFIX decision yet."""
    out = []
    for r in db.execute("SELECT id,suggestion_id,payload,created_at,updated_at FROM action_jobs WHERE suggestion_id=? AND status='sent' ORDER BY updated_at,rowid", (suggestion_id,)):
        if db.execute('SELECT 1 FROM decisions WHERE id=?', (OWED_CHECK_PREFIX + r['id'],)).fetchone():
            continue
        action = _parse_json(r['payload'])
        if action.get('owed_unsure'):
            out.append({**dict(r), 'action': action})
    return out


def _sent_event(db, action, job_id, sent_at):
    """The sent_echo or synced copy of job_id in events, within a small clock window around sent_at; else None."""
    account = action.get('account_id')
    if not account or not sent_at:
        return None
    at = dt.datetime.fromisoformat(sent_at)
    low, high = (at - dt.timedelta(minutes=5)).isoformat(), (at + dt.timedelta(minutes=15)).isoformat()
    for r in db.execute('SELECT id,account_id,kind,metadata FROM events WHERE account_id=? AND deleted=0 AND occurred_at BETWEEN ? AND ? ORDER BY id DESC LIMIT 100',
                        (account, low, high)):
        if sent_job_id(r) == job_id:
            return dict(r)
    return None


def owed_pending(db, since, limit=3, owner_slack_ids=()):
    """Recent open to-dos kept open unsure after an edited reply (keep_owed, UNSURE) whose owed_unsure send has not
    been judged yet (no OWED_CHECK_PREFIX decision). Read-only, bounded by `limit` and `since`."""
    marks = ','.join('?' * len(CARD_OPEN))
    rows = db.execute(f"SELECT s.id,s.title,s.body,s.due,s.event_ids,max(d.created_at) kept_at FROM decisions d "
                      f"JOIN suggestions s ON s.id=d.suggestion_id WHERE d.id>=? AND d.id<? AND d.feedback=? "
                      f"AND d.created_at>=? AND s.status IN ({marks}) GROUP BY s.id ORDER BY kept_at,s.id LIMIT ?",
                      (OWED_PREFIX, OWED_PREFIX_END, UNSURE, since, *CARD_OPEN, max(int(limit), 1) * 4)).fetchall()
    out = []
    for row in rows:
        jobs = _unchecked_owed_jobs(db, row['id'])
        if not jobs:
            continue
        events = _owed_events(db, row['event_ids'])
        asked = next((e for e in events if e['kind'] != 'owner.card' and not own_message(e, owner_slack_ids)), events[0] if events else None)
        for job in jobs:
            action = job['action']
            if not action.get('kind') or not action.get('body'):
                continue
            files = [str(a['name']) for a in action.get('attachments') or () if isinstance(a, dict) and a.get('name')][:10]
            out.append({
                'job_id': job['id'], 'suggestion_id': row['id'], 'title': row['title'] or '',
                'kind': action['kind'], 'to': reply_who(db, action, events), 'subject': action.get('subject') or '',
                'body': str(action.get('body') or ''), 'attachments': files,
                'sent_at': job['updated_at'] or row['kept_at'], 'kept_at': row['kept_at'],
                'due_before': row['due'], 'action': action,
                'asked_title': (asked.get('title') or '') if asked else '',
                'asked_body': (asked.get('body') or '') if asked else '',
            })
            if len(out) >= limit:
                return out
    return out


def settle_owed(db, job, state, owed, stamp, digest_at='08:30'):
    """Apply the background model's judgment ('owed', 'none' or 'unsure') of one sent owed_unsure reply, inside the
    caller's transaction. Records an append-only OWED_CHECK_PREFIX decision (BY_MODEL) without overwriting still-owed:.
    Returns True when recorded, False when already settled or the to-do is no longer open."""
    if state not in ('owed', 'none', 'unsure'):
        return False
    job_id, sid = job['job_id'], job['suggestion_id']
    if db.execute('SELECT 1 FROM decisions WHERE id=?', (OWED_CHECK_PREFIX + job_id,)).fetchone():
        return False
    row = db.execute('SELECT * FROM suggestions WHERE id=?', (sid,)).fetchone()
    if not row or row['status'] not in CARD_OPEN:
        return False
    sent = db.execute("SELECT payload,updated_at FROM action_jobs WHERE id=? AND suggestion_id=? AND status='sent'", (job_id, sid)).fetchone()
    action = _parse_json(sent['payload']) if sent else {}
    if not action.get('owed_unsure'):
        return False
    if state == 'owed' and owed:
        events = _owed_events(db, row['event_ids'])
        anchor = _sent_event(db, action, job_id, sent['updated_at'] or job['sent_at']) or (events[0] if events else None)
        # Count owed_unsure sends in this same settle round so two edited replies keep separate promises, while one
        # edited reply to an existing promise to-do updates that promise's date instead of duplicating it.
        prev = db.execute('SELECT max(created_at) FROM decisions WHERE suggestion_id=? AND id>=? AND id<? AND created_at<?',
                          (sid, OWED_PREFIX, OWED_PREFIX_END, job['kept_at'])).fetchone()[0] or ''
        in_round = sum(1 for r in db.execute("SELECT payload FROM action_jobs WHERE suggestion_id=? AND status='sent' AND updated_at>? AND updated_at<=?",
                                             (sid, prev, job['kept_at'])) if _parse_json(r['payload']).get('owed_unsure'))
        prior_dues = {r[0] for r in db.execute("SELECT due FROM promises WHERE suggestion_id=? AND status='carded' AND direction='mine' "
                                               'AND updated_at>=? AND due IS NOT NULL', (sid, job['kept_at']))}
        _record_owed_promise(db, sid, action, owed, anchor, events, stamp, digest_at, single=in_round <= 1)
        new_due = row['due']
        if owed.get('due'):
            if row['due'] in prior_dues:
                new_due = min(row['due'], owed['due'])
            elif row['due'] == job['due_before']:
                new_due = owed['due']
        who = reply_who(db, action, events)
        new_body = _owed_body(who, job['kept_at'], unsure=False) if len(who) >= 2 and row['body'] == _owed_body(who, job['kept_at'], unsure=True) else row['body']
        if new_due != row['due'] or new_body != row['body']:
            db.execute('UPDATE suggestions SET due_at=CASE WHEN due=? THEN due_at END,due=?,body=? WHERE id=?', (new_due, new_due, new_body, sid))
        db.execute('UPDATE deliveries SET needs_edit=1 WHERE suggestion_id=? AND message_id IS NOT NULL', (sid,))
    decision_rows.write(db, OWED_CHECK_PREFIX + job_id, sid, 'update', state, 'assistant', stamp, who=decision_rows.BY_MODEL, ignore=True)
    return True


def _owed_settled_promise(db, event):
    """The carded promise already recorded for this sent message (by settle_owed or an earlier review), or None."""
    job_id = sent_job_id(event)
    if not job_id:
        return None
    checked = db.execute('SELECT suggestion_id,feedback,created_at FROM decisions WHERE id=?', (OWED_CHECK_PREFIX + job_id,)).fetchone()
    if not checked:
        return None
    return db.execute("SELECT id,status FROM promises WHERE suggestion_id=? AND status='carded' AND direction='mine' "
                      "AND (event_id=? OR (?='owed' AND updated_at>=?)) ORDER BY id DESC LIMIT 1",
                      (checked['suggestion_id'], event['id'], checked['feedback'], checked['created_at'])).fetchone()


def owed_unsure_card(db, event):
    """The open to-do that a reply edited after its judgment kept open (keep_owed, UNSURE): matched first by the send's
    job id (email, chat channels and new threads), else by same_thread_card for unlinked email and Slack-thread copies
    while an owed_unsure send on that to-do is still unchecked. None otherwise."""
    job_id = sent_job_id(event)
    if job_id:
        job = db.execute("SELECT suggestion_id,payload FROM action_jobs WHERE id=? AND status='sent'", (job_id,)).fetchone()
        if not job or not _parse_json(job['payload']).get('owed_unsure'):
            return None
        card = db.execute('SELECT * FROM suggestions WHERE id=?', (job['suggestion_id'],)).fetchone()
        if not card or card['status'] not in CARD_OPEN:
            return None
        kept = db.execute('SELECT 1 FROM decisions WHERE suggestion_id=? AND id>=? AND id<? AND feedback=? LIMIT 1',
                          (card['id'], OWED_PREFIX, OWED_PREFIX_END, UNSURE)).fetchone()
        return card if kept else None
    card = same_thread_card(db, [event])
    if not card or card['status'] not in CARD_OPEN:
        return None
    kept = db.execute('SELECT max(created_at) FROM decisions WHERE suggestion_id=? AND id>=? AND id<? AND feedback=?',
                      (card['id'], OWED_PREFIX, OWED_PREFIX_END, UNSURE)).fetchone()[0]
    # the send's clock and the mailbox's differ by moments: a message from that minute is the reply itself
    if not kept or event['occurred_at'] < (dt.datetime.fromisoformat(kept) - dt.timedelta(minutes=5)).isoformat():
        return None
    return card if _unchecked_owed_jobs(db, card['id']) else None


def owed_line(feedback=''):
    """The to-do's chat line after a reply that only promised its work went out (keep_owed), or one edited after that was
    judged (UNSURE). What was promised stays sealed on the to-do and its promise, never in the decision."""
    if feedback == UNSURE:
        return i18n.t('Kept open in case the edited reply left work to do')
    return i18n.t('Kept open for the work the reply promised')


def cut_promise_titles(db, sid=None):
    """An open promise to-do whose title an older version cut off at 90 characters, mid-sentence ("... and verify
    they still"): the title it gets now (promise_title). Only while its title is still exactly that cut one: a
    rename (theirs or a review's) or another language since leaves it as it is."""
    rows = db.execute("SELECT s.id,s.title,p.direction,p.who,p.what,e.occurred_at made_at,p.due FROM suggestions s "
                      "JOIN promises p ON p.suggestion_id=s.id AND s.dedupe_key='promise:'||p.id JOIN events e ON e.id=p.event_id "
                      f"WHERE p.status='carded' AND s.title_source!='user' AND s.status IN ({','.join('?' * len(CARD_OPEN))})" + (" AND s.id=?" if sid is not None else ""), (*CARD_OPEN, sid) if sid is not None else CARD_OPEN).fetchall()
    for row in rows:
        p = dict(row)
        old = (p['what'][:1].upper() + p['what'][1:] if p['direction'] == 'mine' else i18n.t('Waiting on {}: {}', p['who'], p['what']))
        cut = len(old) > PROMISE_TITLE_MAX and row['title'] == old[:PROMISE_TITLE_MAX]
        # 2026-11-06: release 1231 made those whole with a Slack member's label as their name, its first word as
        # the first name ("Waiting on Slack: ..." for "Slack teammate U02AB3CD4"): those get the person's name
        label = p['who'].split()[0] if p['direction'] != 'mine' and graph.slack_ids_in(p['who']) and p['who'].split() else ''
        wrong = label and row['title'] == promise_title({**p, 'who': label}, promise_text({**p, 'who': label})[0])
        if not (cut or wrong):
            continue
        named = promise_who_named(db, p)
        title = promise_title(named, promise_text(named)[0])
        if title != row['title']:
            yield row['id'], title


def retitle_cut_promises(db, ids=None):
    rows = cut_promise_titles(db) if ids is None else (row for sid in ids for row in cut_promise_titles(db, sid))
    for sid, title in rows:
        db.execute('UPDATE suggestions SET title=? WHERE id=?', (title, sid))
        db.execute('UPDATE deliveries SET needs_edit=1 WHERE suggestion_id=? AND message_id IS NOT NULL', (sid,))


def place_promise(db, promise_id, area):
    """The review's word on an open promise it already has (todo_areas.said): none said leaves it as it was. Once it is
    a to-do, that to-do's own area counts (Store.suggest)."""
    if area:
        db.execute("UPDATE promises SET area=? WHERE id=? AND status='open'", (area, promise_id))


class PromisesStore:
    """Store methods for promises."""

    def dropped_again(self, event_id, direction, what):
        """The promise from this message and direction the owner said Not needed to that what says again, or None:
        the same words always, in other words when the Machine has its small model (same_item, set by the app:
        machine/app/same_item.py). Matched on the message and the task, never on shared words: "call Ann" is not "send Ann
        the proposal", "send the signed contract" is "get the signed contract over by Friday"."""
        with self.connect() as db:
            dropped = owner_dropped(db, event_id, direction)
        exact = next((r for r in dropped if ' '.join(str(r['what']).split()).casefold() == what.casefold()), None)
        check = getattr(self, 'same_item', None)
        if exact or not dropped or not check:
            return exact
        dropped = dropped[-SAME_ITEM_MAX:]
        found = check('promise', [r['what'] for r in dropped], what)
        return dropped[found] if found is not None else None

    def promise(self, args, digest_at='08:30'):
        """Record a promise from a reviewed message, or update an open one (id with status or due)."""
        from machine.sources import coding_chats
        if args.get('id') is not None:
            with self.connect() as db:
                if coding_chats.private_evidence(db, [args.get('event_id'), *(args.get('event_ids') or [])]):
                    raise ValueError('Use ordinary corroboration to update a promise')
            return self.update_promise(args, digest_at)
        direction = args.get('direction')
        if direction not in ('mine', 'theirs'):
            raise ValueError("direction is 'mine' (the owner promised) or 'theirs' (someone promised the owner)")
        who, what = ' '.join(str(args.get('who') or '').split()), ' '.join(str(args.get('what') or '').split())
        if not 2 <= len(who) <= 80 or not 3 <= len(what) <= PROMISE_WHAT_MAX:
            # `what` becomes the to-do's title: one short, whole action, never one cut to fit
            raise ValueError('who is the other person (2-80 characters); what is the promised action alone, starting with a verb, as it follows "they’d": "send the signed contract" (3-80 characters: say it shorter, never cut it off)')
        due = args.get('due')
        if due is not None:
            try:
                due = dt.date.fromisoformat(str(due)[:10]).isoformat()
            except ValueError:
                raise ValueError('due must be the promised date as YYYY-MM-DD, or left out when none was said') from None
        if args.get('refund') is not None and direction != 'theirs':
            raise ValueError("refund is money someone owes the owner back: direction 'theirs'")
        area = todo_areas.said(args, getattr(self, 'accounts', None) or [])
        with self.connect() as db:
            private = coding_chats.private_evidence(db, [args.get('event_id')])
        if private and (direction != 'mine' or not coding_chats.owner_quote(json.loads(private[0]['metadata']), args.get('owner_quote'))):
            raise ValueError('A coding session can record only the owner’s own promise, with an exact quote from an Owner turn')
        if private and area is None:
            area = todo_areas.WORK if args.get('work') is True else todo_areas.PERSONAL
        again = self.dropped_again(args.get('event_id'), direction, what)  # a model call: before the write lock
        with self.connect() as db:
            db.execute('BEGIN IMMEDIATE')
            event = db.execute('SELECT id,account_id,kind,occurred_at,title,body,metadata FROM events WHERE id=? AND deleted=0', (args.get('event_id'),)).fetchone()
            refund = None
            if args.get('refund') is not None:  # money back, watched in plain code (machine/todos/refunds.py)
                from machine.todos import refunds  # here, not at the top: it reads the store's review_wait
                if not event or event['kind'] not in (*OWN_KINDS, *refunds.MAIL_KINDS):
                    raise ValueError('event_id is the email or message that promises the refund')
                today = dt.datetime.fromisoformat(now()).astimezone(local_tz()).date()
                refund, why = refunds.check(event, args['refund'], due, today, own_message(dict(event), self.owner_user_ids))
                if refund is None:
                    return {'skipped': why}
            coding = bool(event and event['kind'] in kinds.CODING_SESSIONS)
            if not event or (event['kind'] not in OWN_KINDS and refund is None and not coding):
                raise ValueError('event_id is the email, Slack, WhatsApp, Telegram, LinkedIn or X message with the promise; '
                                 + MEETING_PROMISE)
            own = coding and coding_chats.owner_quote(json.loads(event['metadata']), args.get('owner_quote')) or own_message(dict(event), self.owner_user_ids)
            if direction == 'mine' and not own:
                raise ValueError("The owner's promises are in messages they sent (a reply, a yes or a reaction to a request); event_id is that message; "
                                 + MEETING_PROMISE)
            # Only an email closes someone else's promise by itself: chats run on, so a later chat message from
            # them is no sign it was kept; the review closes those, or the check when it's due. A refund closes only
            # on the money back (refunds.arrived), never on any reply.
            watch = awaiting_key(dict(event), self.owner_user_ids) if direction == 'theirs' and event['kind'] == 'gmail.message' and refund is None else None
            check_at = promise_check_at(direction, due, event['occurred_at'], digest_at)
            if direction == 'theirs':
                check_at = before_blocked(db, event['id'], check_at, digest_at)
            who = who_named(db, who)  # a sender the review only knew by an id or a number: their name
            stamp = now()
            # `what` is sealed under message protection (a fresh nonce each time), so the same promise is found by
            # opening this message's promises here, not by the UNIQUE constraint, which then never matches
            row = next((r for r in db.execute('SELECT id,status,what FROM promises WHERE event_id=? AND direction=? AND who=?',
                                              (event['id'], direction, who)) if r['what'] == what), None)
            if row:
                place_promise(db, row['id'], area)
                return {'id': row['id'], 'status': row['status'], 'duplicate': True}
            if direction == 'mine' and refund is None and (settled := _owed_settled_promise(db, dict(event))):
                place_promise(db, settled['id'], area)
                return {'id': settled['id'], 'status': settled['status'], 'duplicate': True}
            if again:  # the owner said Not needed to this one: read again, in other words too, it stays dropped
                return {'id': again['id'], 'status': again['status'], 'duplicate': True,
                        'note': SAID_AGAIN}
            # A plan made together ("let's do it Sunday" and the yes to it) reads as a promise from both
            # sides, in two messages: one open promise with that person for the same thing is enough
            same = lambda r: ' '.join(r['what'].split()).casefold() == what.casefold()
            row = next((r for r in db.execute("SELECT p.id,p.status,p.what,p.direction,p.due,e.occurred_at made_at FROM promises p JOIN events e ON e.id=p.event_id "
                                              "WHERE p.status='open' AND p.who=? COLLATE NOCASE", (who,)) if same(r)), None)
            if row:
                if row['direction'] != direction:  # both sides said it: a plan made together, kept as the owner's
                    db.execute("UPDATE promises SET together=1,direction='mine',check_at=?,updated_at=? WHERE id=?",
                               (promise_check_at('mine', row['due'], row['made_at'], digest_at), stamp, row['id']))
                    promise_logged(db, row['id'], 'together', event['id'])
                place_promise(db, row['id'], area)
                return {'id': row['id'], 'status': row['status'], 'duplicate': True}
            # From a sender the owner doesn't know: kept, marked unverified (their word only), never dropped
            unverified = int(direction == 'theirs' and unknown_sender(db, dict(event), self.review_own_addresses(db)))
            cursor = db.execute('INSERT INTO promises(direction,who,what,due,check_at,event_id,account_id,watch,status,created_at,updated_at,owner_step,unverified,refund,area,'
                                "run_id,run_attempt) VALUES(?,?,?,?,?,?,?,?,'open',?,?,?,?,?,?,?,?) ON CONFLICT(event_id,direction,who,what) DO NOTHING",
                                (direction, who, what, due, check_at, event['id'], event['account_id'], encoded({**watch, 'promise': True}) if watch else None, stamp, stamp,
                                 int(direction == 'mine' and args.get('owner_step') is True), unverified, encoded(refund) if refund else None, area,
                                 *run_stamp.stamp(db)))  # the review that read it (machine/runs/run_stamp.py)
            card = cursor.rowcount and direction == 'mine' and refund is None and owed_unsure_card(db, dict(event))
            if card:
                # The sent reply of a to-do kept open after an edit (keep_owed, UNSURE) promises this: the promise is that
                # to-do's now, due its day, instead of waiting until it comes due to find it
                db.execute("UPDATE promises SET status='carded',suggestion_id=? WHERE id=?", (card['id'], cursor.lastrowid))
                if due:
                    db.execute('UPDATE suggestions SET due_at=CASE WHEN due=? THEN due_at END,due=? WHERE id=?', (due, due, card['id']))
                db.execute('UPDATE deliveries SET needs_edit=1 WHERE suggestion_id=? AND message_id IS NOT NULL', (card['id'],))
                mark = sent_job_id(event)
                if not mark:
                    unchecked = _unchecked_owed_jobs(db, card['id'])
                    mark = unchecked[0]['id'] if len(unchecked) == 1 else None
                if mark:
                    decision_rows.write(db, OWED_CHECK_PREFIX + mark, card['id'], 'update', 'owed', 'assistant', stamp, who=decision_rows.BY_MODEL, ignore=True)
                promise_logged(db, cursor.lastrowid, 'carded')
                return {'id': cursor.lastrowid, 'status': 'carded', 'suggestion_id': card['id'],
                        'note': 'Recorded with the open to-do its reply came from.'}
        return {'id': cursor.lastrowid, 'status': 'open', 'check_at': check_at, **({'unverified': True} if unverified else {}),
                'note': ('Recorded, no card. The service watches for the money back; if it is not in by due, a chase to-do comes.' if refund else
                         'Recorded, no card. It is checked when due; if still open then, a card comes.')}

    def update_promise(self, args, digest_at='08:30', source='assistant'):
        with self.connect() as db:
            db.execute('BEGIN IMMEDIATE')
            return self.update_promise_in(db, args, digest_at, source)

    def update_promise_in(self, db, args, digest_at='08:30', source='assistant'):
        """update_promise in the caller's transaction. source 'ai:<connection>': a connected AI's Done, Not needed or new
        date, asked by the owner (machine.app.ai_access.ai_tool_close_promise): as the dashboard's, its note the AI's words, the change
        the AI's (change_log), and one that is a to-do now is closed through that to-do instead."""
        row = db.execute('SELECT p.*,e.occurred_at made_at FROM promises p JOIN events e ON e.id=p.event_id WHERE p.id=?', (args.get('id'),)).fetchone()
        if not row:
            raise ValueError('Unknown promise id')
        owner = source == 'dashboard' or source.startswith('ai:')  # the owner's own controls, or theirs through an AI
        if row['status'] == 'carded' and source == 'dashboard' and args.get('status') in ('kept', 'dropped'):
            return self.close_carded_promise(db, dict(row), args['status'])
        status, reason = args.get('status'), ' '.join(str(args.get('reason') or '').split())[:200]
        # A new date for a promise that is a to-do now moves both (move_promise): the same promise, never a second one
        live_card = row['status'] == 'carded' and not status and args.get('due') and (owner or source == 'assistant') and promise_open_card(db, row)
        if row['status'] != 'open' and not live_card:
            raise ValueError('This promise is no longer open: its card is out, use looks_handled on that card' if row['status'] == 'carded' else 'This promise is no longer open')
        if source == 'assistant':
            place_promise(db, row['id'], todo_areas.said(args, getattr(self, 'accounts', None) or []))
        by = 'owner' if source == 'dashboard' else source
        if status in ('kept', 'dropped'):
            if source == 'assistant' and len(reason) < 3:
                raise ValueError('Say in a few words what shows it kept or no longer needed (reason), with the event_ids')
            if source == 'assistant' and status == 'kept' and (made := only_its_own(db, dict(row), args.get('event_ids'))):
                raise ValueError(SAID_NOT_DONE.format(made))
            note = reason or ('Done' if status == 'kept' else 'Not needed') + ' (you)'
            change_log.change(db, 'promises', (row['id'],), {'note': note}, now(), by)  # kept first
            db.execute('UPDATE promises SET status=?,note=?,updated_at=? WHERE id=?', (status, note, now(), row['id']))
            promise_logged(db, row['id'], status, source, args.get('event_ids') or ())
            return {'id': row['id'], 'status': status, 'note_before': row['note']}  # note_before: what Undo puts back (reopen_promise)
        if args.get('due') and (owner or source == 'assistant'):
            try:
                due = dt.date.fromisoformat(str(args['due'])[:10]).isoformat()
            except ValueError:
                raise ValueError('due must be YYYY-MM-DD') from None
            newer, gave = None, args.get('event_id')
            if gave is None and source == 'assistant':  # the review gives its messages as event_ids: the newest of them gave the date
                gave = (db.execute('SELECT id FROM events WHERE deleted=0 AND id IN (SELECT value FROM json_each(?)) ORDER BY occurred_at DESC LIMIT 1', (json.dumps(args.get('event_ids') or []),)).fetchone() or [None])[0]
            if gave is not None:
                newer = db.execute('SELECT id,occurred_at FROM events WHERE id=? AND deleted=0', (gave,)).fetchone()
                if not newer:
                    raise ValueError('event_id is the newer message that gave the new date')
            note = reason or row['note'] if owner else reason or None
            check_at = self.move_promise(db, dict(row), due, newer['id'] if newer else None, digest_at, note, by)
            return {'id': row['id'], 'status': row['status'], 'due': due, 'check_at': check_at}
        raise OwnerError("Update a promise with status 'kept' or 'dropped' and a reason, or with a new due date")

    def reopen_promise(self, db, promise_id, note=None, source='dashboard'):
        """Undo on a promise marked done or not needed (the dashboard's toast, or Undo in Activity on an AI's): open
        again, with the note it had (note), checked on its day as before. One that became a to-do is reopened on that
        to-do (Reopen or Undo there), so the two never disagree. Returns {'id', 'status'}."""
        row = db.execute('SELECT id,status FROM promises WHERE id=?', (promise_id,)).fetchone()
        if not row:
            raise ValueError('Unknown promise id')
        note = ' '.join(str(note).split())[:200] or None if note is not None else None
        if row['status'] not in ('kept', 'dropped'):
            raise OwnerError('This promise is open already' if row['status'] == 'open' else 'Its to-do has it: reopen the to-do')
        change_log.change(db, 'promises', (row['id'],), {'note': note}, now(), 'owner' if source == 'dashboard' else source)  # kept first
        db.execute("UPDATE promises SET status='open',note=?,updated_at=? WHERE id=?", (note, now(), row['id']))
        promise_logged(db, row['id'], 'reopened', source)
        return {'id': row['id'], 'status': 'open'}

    def move_promise(self, db, row, due, event_id=None, digest_at='08:30', note=None, by='review'):
        """A promise given a new date (a later message rescheduled it, or the owner on the dashboard): its date and when
        it is checked follow, with a line in its history and the newer message as a source. One that is a to-do now
        moves that to-do too: its date, the newer message first in its sources, and someone else's goes out of sight
        until the morning after the new date (the check it would have had). by: who moved it, for the date and note it
        replaces (machine/change_log.py). Returns the new check_at."""
        check_at = promise_check_at(row['direction'], due, row['made_at'], digest_at)
        if row['direction'] == 'theirs':
            check_at = before_blocked(db, row['event_id'], check_at, digest_at)
        change_log.change(db, 'promises', (row['id'],), {'due': due, 'note': note}, now(), by, event_id=event_id)  # kept first
        db.execute('UPDATE promises SET due=?,check_at=?,note=?,updated_at=? WHERE id=?', (due, check_at, note, now(), row['id']))
        promise_logged(db, row['id'], 'due', due)
        if event_id is not None and event_id != row['event_id']:
            promise_logged(db, row['id'], 'source', event_id)  # promise_page: the newer message, beside the first
        card = promise_open_card(db, row) if row['status'] == 'carded' else None
        if not card:
            return check_at
        ids = json.loads(card['event_ids'] or '[]')
        if event_id is not None and event_id not in ids:
            ids = [event_id] + ids
        db.execute('UPDATE suggestions SET due_at=CASE WHEN due=? THEN due_at END,due=?,event_ids=? WHERE id=?', (due, due, encoded(ids), card['id']))
        old_body, new_body = (promise_text(promise_who_named(db, {**row, 'due': d}))[1][:700] for d in (row['due'], due))
        if card['body'] == old_body:  # still the line it was made with: "Promised on ... for <the old date>"
            db.execute('UPDATE suggestions SET body=? WHERE id=?', (new_body, card['id']))
        db.execute('UPDATE deliveries SET needs_edit=1 WHERE suggestion_id=? AND message_id IS NOT NULL', (card['id'],))
        if row['direction'] == 'theirs' and not row.get('together') and card['status'] in todo_states.WAITING_ON_OWNER and check_at > now():
            self._decide(db, card['id'], 'snooze', i18n.t('Moved to {}', locale_prefs.day_text(dt.date.fromisoformat(due))),
                         'promise-moved:' + uuid.uuid4().hex, 'assistant', snoozed_until=check_at)
        return check_at

    def promise_twins(self, db, limit=3):
        """Open promises that may be an older one given again: the same person, the same direction, and an older promise
        still open or a to-do that is (a new date for it noted as a new promise, or stored before the review saw the
        older one). Only meaning tells whether it is the same thing, so the promise check reads each pair once
        (promise_twin_run); a pair it has read is logged as 'twin' on the newer one. [(newer, older)], oldest first."""
        rows = [dict(r) for r in db.execute("SELECT p.*,e.occurred_at made_at FROM promises p JOIN events e ON e.id=p.event_id "
                                            "WHERE p.status IN ('open','carded') AND e.deleted=0 ORDER BY e.occurred_at,p.id")]
        live = [r for r in rows if r['status'] == 'open' or promise_open_card(db, r)]
        asked = {}
        for r in db.execute("SELECT promise_id,detail FROM promise_log WHERE kind='twin'"):
            asked.setdefault(r['promise_id'], set()).add(str(r['detail']))
        pairs = []
        for i, newer in enumerate(live):
            if newer['status'] != 'open':
                continue  # one that is a to-do of its own stays as it is
            older = next((o for o in live[:i] if o['direction'] == newer['direction'] and o['who'].casefold() == newer['who'].casefold()
                          and str(o['id']) not in asked.get(newer['id'], ())), None)
            if older:
                pairs.append((newer, older))
        return pairs[:limit]

    def merge_twin(self, db, newer_id, older_id, digest_at='08:30'):
        """The newer promise is the older one given again: the older one keeps going (its to-do too), with the newer
        date and message (move_promise), and the newer one closes as the same as it. False when either changed since."""
        pick = 'SELECT p.*,e.occurred_at made_at FROM promises p JOIN events e ON e.id=p.event_id WHERE p.id=?'
        newer, older = (db.execute(pick, (i,)).fetchone() for i in (newer_id, older_id))
        if not newer or not older or newer['status'] != 'open' or not (older['status'] == 'open' or promise_open_card(db, older)):
            return False
        older = dict(older)
        if newer['due'] and newer['due'] != older['due']:
            self.move_promise(db, older, newer['due'], newer['event_id'], digest_at, older['note'])
        else:
            promise_logged(db, older['id'], 'source', newer['event_id'])
        change_log.change(db, 'promises', (newer['id'],), {'note': f"The same as promise {older['id']}"}, now(), 'review')  # kept first
        db.execute("UPDATE promises SET status='dropped',note=?,updated_at=? WHERE id=?", (f"The same as promise {older['id']}", now(), newer['id']))
        promise_logged(db, newer['id'], 'merged', older['id'])
        return True

    def close_carded_promise(self, db, row, status):
        """The owner's Done or Drop on a promise that is a to-do now: its to-do closes with it (Done, or Not needed), so
        the two never disagree. One whose to-do is gone closes by itself."""
        card = promise_card(db, row['suggestion_id'])
        if card and card['status'] not in todo_states.CLOSED:
            self._decide(db, card['id'], 'complete' if status == 'kept' else 'reject', '', 'promise-close:' + uuid.uuid4().hex, 'dashboard')
        elif card and {'completed': 'kept', 'rejected': 'dropped'}[card['status']] != status:
            raise OwnerError('Its to-do is closed already. Open the to-do to change that.')
        if not card:
            note = ('Done' if status == 'kept' else 'Not needed') + ' (you)'
            change_log.change(db, 'promises', (row['id'],), {'note': note}, now(), 'owner')  # the note before, kept first
            db.execute('UPDATE promises SET status=?,note=?,updated_at=? WHERE id=?', (status, note, now(), row['id']))
        promise_logged(db, row['id'], status, 'dashboard')
        return {'id': row['id'], 'status': status, **({'card': card['id']} if card else {})}

    def promises_seen_done(self, db, pid=None):
        """A promise whose to-do The Machine saw done (looks_handled: a later message shows it): the to-do goes to Done
        and the promise closes as kept, with a short line saying so. The owner can reopen the to-do from Done."""
        sql = "SELECT id,suggestion_id FROM promises WHERE status='carded' AND suggestion_id IS NOT NULL"
        for row in db.execute(sql + (' AND id=?' if pid is not None else ''), (pid,) if pid is not None else ()).fetchall():
            card = promise_card(db, row['suggestion_id'])
            line = card_looks_done(card)
            if not line or row['id'] in after_theirs(db, row['suggestion_id']):
                continue
            try:
                seen_at = (json.loads(card['handled_hint'] or 'null') or {}).get('at') or ''
            except (TypeError, ValueError, AttributeError):
                seen_at = ''
            # The owner's own word since (Reopen, Undo, Not done) stands: theirs to close
            if db.execute("SELECT 1 FROM decisions WHERE suggestion_id=? AND choice IN ('reopen','undo','not_done') AND created_at>=?",
                          (card['id'], seen_at)).fetchone():
                continue
            yield row, card, line

    def close_seen_done(self, db, ids=None):
        rows = self.promises_seen_done(db) if ids is None else (r for pid in ids for r in self.promises_seen_done(db, pid))
        for row, card, line in rows:
            owners_part_next(db, card['id'], now())  # what the owner promised for it comes next
            self._decide(db, card['id'], 'complete', line, 'promise-seen:' + uuid.uuid4().hex, 'assistant')
            change_log.change(db, 'promises', (row['id'],), {'note': line}, now(), 'machine')  # the note before, kept first
            db.execute('UPDATE promises SET note=?,updated_at=? WHERE id=?', (line, now(), row['id']))
            promise_logged(db, row['id'], 'seen', card['id'])

    def promise_settlement(self, db):
        """Read the promises and their evidence without reserving SQLite's writer."""
        deleted = [r[0] for r in db.execute(self._deleted_promises)]
        groups = {}
        for row in db.execute(self._open_promise + " ORDER BY p.id"):
            if not row['deleted']:
                groups.setdefault(self._promise_group(row), []).append(row['id'])
        twins = [ids for ids in groups.values() if len(ids) > 1]
        # A chat can be long: each look reads only what came since the last one (kept while the app runs). A mail thread
        # is short and read whole, as the Graph can learn another address of theirs.
        replies, read, looked = [], self.__dict__.get('_promises_looked', {}), {}
        top = db.execute('SELECT coalesce(max(id),0) FROM events').fetchone()[0]
        for row in db.execute(self._unanswered_promises).fetchall():
            watch = {**json.loads(row['watch']), 'promise': True}
            key = (row['id'], row['watch'])
            if answer := awaiting_answer(db, watch, self.owner_user_ids, after=read.get(key, 0)):
                replies.append((row['id'], row['watch'], answer['id']))
            if watch['kind'] != 'gmail.message':
                looked[key] = read.get(key, 0) if answer else top  # a reply found stays ahead until it is saved
        self._promises_looked = looked
        # Folding duplicates can also move check_at, so check those survivors again before their deadlines.
        grouped = {pid for ids in twins for pid in ids}
        deadlines = [r['id'] for r in db.execute(self._promise_deadline)
                     if r['id'] in grouped or before_blocked(db, r['event_id'], r['check_at'], thread=False) != r['check_at']]
        return deleted, twins, replies, deadlines, [r['id'] for r, _, _ in self.promises_seen_done(db)], [sid for sid, _ in cut_promise_titles(db)]

    _open_promise = ("SELECT p.id,p.who,p.what,p.direction,p.due,p.together,e.occurred_at made_at,e.deleted FROM promises p "
                     "JOIN events e ON e.id=p.event_id WHERE p.status='open'")
    _deleted_promises = ("SELECT p.id FROM promises p JOIN events e ON e.id=p.event_id WHERE p.status='open' AND e.deleted=1")
    _unanswered_promises = ("SELECT id,watch FROM promises WHERE status='open' AND watch IS NOT NULL "
                            "AND NOT EXISTS (SELECT 1 FROM promise_log l WHERE l.promise_id=promises.id AND l.kind='replied')")
    _promise_deadline = "SELECT id,event_id,check_at FROM promises WHERE status='open' AND direction='theirs'"

    @staticmethod
    def _promise_group(row):
        return row['who'].casefold(), ' '.join(row['what'].split()).casefold()

    def settle_promises(self, db, plan=None):
        """Apply the periodic settlement, rechecking by ID before changing a promise or its to-do."""
        deleted, twins, replies, deadlines, seen, titles = self.promise_settlement(db) if plan is None else plan
        for pid in deleted:
            if db.execute(self._deleted_promises + ' AND p.id=?', (pid,)).fetchone():
                change_log.change(db, 'promises', (pid,), {'note': 'The message was deleted'}, now(), 'machine')
                db.execute("UPDATE promises SET status='dropped',note='The message was deleted',updated_at=? WHERE id=?", (now(), pid))
        for ids in twins:
            groups = {}
            for pid in ids:
                row = db.execute(self._open_promise + ' AND p.id=? AND e.deleted=0', (pid,)).fetchone()
                if row:
                    groups.setdefault(self._promise_group(row), []).append(row)
            for rows in groups.values():
                if len(rows) < 2:
                    continue
                keep = next((r for r in rows if r['direction'] == 'mine'), rows[0])
                if len({r['direction'] for r in rows}) > 1 and not (keep['together'] and keep['direction'] == 'mine'):
                    db.execute("UPDATE promises SET together=1,direction='mine',check_at=?,updated_at=? WHERE id=?",
                               (promise_check_at('mine', keep['due'], keep['made_at']), now(), keep['id']))
                    promise_logged(db, keep['id'], 'together')
                for r in rows:
                    if r['id'] != keep['id']:
                        note = f"The same as promise {keep['id']}"
                        change_log.change(db, 'promises', (r['id'],), {'note': note}, now(), 'machine')
                        db.execute("UPDATE promises SET status='dropped',note=?,updated_at=? WHERE id=?", (note, now(), r['id']))
                        promise_logged(db, r['id'], 'merged', keep['id'])
        # Their reply isn't proof it was kept. Record it once; the review still judges what it means.
        for pid, original_watch, eid in replies:
            row = db.execute(self._unanswered_promises + ' AND id=?', (pid,)).fetchone()
            if row and row['watch'] == original_watch:
                watch = {**json.loads(row['watch']), 'promise': True}
                if awaiting_answer(db, watch, self.owner_user_ids, eid):
                    promise_logged(db, pid, 'replied', eid)
        for pid in deadlines:
            row = db.execute(self._promise_deadline + ' AND id=?', (pid,)).fetchone()
            if row:
                sooner = before_blocked(db, row['event_id'], row['check_at'], thread=False)
                if sooner != row['check_at']:
                    db.execute('UPDATE promises SET check_at=? WHERE id=?', (sooner, pid))
        self.close_seen_done(db, seen)
        retitle_cut_promises(db, titles)

    def settle_due_promises(self):
        with self.connect() as db:
            plan = self.promise_settlement(db)
            if any(plan):
                db.execute('BEGIN IMMEDIATE')
                self.settle_promises(db, plan)

    def retitle_cut_promises(self, db):
        return retitle_cut_promises(db)

    def promises(self, days=14):
        """Open promises and those closed in the last days, soonest first."""
        since = (dt.datetime.fromisoformat(now()) - dt.timedelta(days=days)).isoformat()
        with self.connect() as db:
            rows = [dict(r) for r in db.execute(
                'SELECT p.id,p.direction,p.who,p.what,p.due,p.check_at,p.status,p.note,p.suggestion_id,p.account_id,p.event_id,p.created_at,p.updated_at,p.together,p.unverified,p.area,'
                f'NOT {NOT_ASIDE} aside,'
                'e.occurred_at made_at,s.status card_status FROM promises p JOIN events e ON e.id=p.event_id LEFT JOIN suggestions s ON s.id=p.suggestion_id '
                "WHERE p.status IN ('open','carded') OR p.updated_at>=? ORDER BY coalesce(p.due,substr(p.check_at,1,10)),p.id", (since,))]
            for row in rows:
                row['who'] = who_named(db, row['who'])  # one noted before its sender's name was known
                if row['status'] == 'carded':  # the to-do it is now: the one it was merged into, or none when it's gone
                    card = promise_card(db, row['suggestion_id'])
                    row['suggestion_id'], row['card_status'] = (card['id'], card['status']) if card else (None, None)
        for row in rows:
            row['state'] = promise_state(row)
        return [r for r in rows if r['state'] in ('open', 'card') or r['updated_at'] >= since]

    def promise_page(self, promise_id):
        """One promise for its own dashboard page: who promised what to whom and by when, where it stands, the message
        it came from, the people, organization and project that message is on, its card and what happened since."""
        with self.connect() as db:
            row = db.execute('SELECT p.*,e.occurred_at made_at,e.kind source_kind,s.status card_status,s.title card_title FROM promises p '
                             'JOIN events e ON e.id=p.event_id LEFT JOIN suggestions s ON s.id=p.suggestion_id WHERE p.id=?', (promise_id,)).fetchone()
            if not row:
                raise ValueError('Unknown promise')
            p = dict(row)
            p['who'] = who_named(db, p['who'])
            if p['status'] == 'carded':
                card = promise_card(db, p['suggestion_id'])
                p['suggestion_id'], p['card_status'], p['card_title'] = (card['id'], card['status'], card['title']) if card else (None, None, None)
            try:
                links = [dict(r) for r in db.execute("SELECT n.id,n.kind,n.name FROM graph_events g JOIN graph_nodes n ON n.id=g.node_id "
                                                     "WHERE g.event_id=? AND n.kind IN ('person','org','project') ORDER BY n.kind DESC,n.name LIMIT 12", (p['event_id'],))]
            except sqlite3.OperationalError:
                links = []  # no graph yet
            log = [dict(r) for r in db.execute('SELECT at,kind,detail FROM promise_log WHERE promise_id=? ORDER BY at,id', (promise_id,))]
        p['state'] = promise_state(p)
        history = [{'at': p['made_at'], 'kind': 'said', 'detail': p['source_kind']}, {'at': max(p['created_at'], p['made_at']), 'kind': 'noted'}]
        # checked, looked, source and twin: inner steps (a newer message that moved it shows as a source instead)
        history += [h for h in log if h['kind'] not in ('checked', 'looked', 'source', 'twin') and (h['kind'] != 'together' or h['at'] > p['created_at'])]
        sources = list(dict.fromkeys([int(h['detail']) for h in reversed(log) if h['kind'] == 'source' and str(h['detail']).isdigit()] + [p['event_id']]))
        closed = {'kept': 'kept', 'dropped': 'dropped', 'answered': 'answered'}.get(p['status'])
        if closed and not any(h['kind'] in (closed, 'merged', SET_ASIDE) for h in log):
            history.append({'at': p['updated_at'], 'kind': closed})  # closed before the log
        if p['suggestion_id'] and not any(h['kind'] == 'carded' for h in log):
            history.append({'at': p['updated_at'], 'kind': 'carded'})
        card = {'id': p['suggestion_id'], 'title': p['card_title'], 'status': p['card_status']} if p['suggestion_id'] and p['card_title'] else None
        p['aside'] = p['status'] == 'dropped' and bool(log) and log[-1]['kind'] == SET_ASIDE
        keep = ('id', 'aside', 'direction', 'together', 'unverified', 'who', 'what', 'due', 'check_at', 'status', 'state', 'note', 'made_at', 'event_id', 'account_id', 'created_at', 'updated_at')
        return {**{k: p[k] for k in keep}, 'card': card, 'links': links, 'sources': sources, 'history': sorted(history, key=lambda h: h['at'] or '')}

    def promises_text(self, limit=30):
        """Open promises for the review prompt, so a later message can close or move them: those that are a to-do now
        too, so a new date for one moves it instead of making a second promise."""
        lines = []
        for p in [p for p in self.promises() if p['state'] in ('open', 'card')][:limit]:
            made = dt.datetime.fromisoformat(p['made_at']).astimezone(local_tz())
            due = 'due ' + dt.date.fromisoformat(p['due']).strftime('%a, %b ') + str(dt.date.fromisoformat(p['due']).day) if p['due'] else 'no date'
            who = f"you with {p['who']}" if p.get('together') else f"you → {p['who']}" if p['direction'] == 'mine' else f"{p['who']} → you"
            todo = ('; a to-do now' if p['state'] == 'card' else '') + ('; unverified: a sender the owner doesn’t know' if p.get('unverified') else '')
            lines.append(f"- #{p['id']} {who}: {p['what']} ({due}; said {made:%a, %b} {made.day}, event {p['event_id']}{todo})")
            memory_use.note('promise', p['id'], lines[-1], 'always', source='signal', at=p['made_at'])
        return '\n'.join(lines)

    def slipped(self, run_id, limit=5):
        """Emails that may have slipped: the owner's own emails that ask something and got no answer in
        4-21 days, and direct questions from people they write with that they haven't answered in 2-14
        days. Each is offered to one review that saves; the review decides if it's worth a card."""
        current = dt.datetime.fromisoformat(now())
        ago = lambda days: (current - dt.timedelta(days=days)).isoformat()
        own = {a['email'].lower() for a in self.accounts if a.get('email') and '@' in a['email']}
        robot = ROBOT_SENDER
        def new_text(row):
            # a forward's quotes too are someone else's questions: read without its prefix
            text = unquoted(row['body'], PREFIX.sub('', row['title'] or ''), mail_people(json.loads(row['metadata'])))
            text = without_forward(text) if row['mine'] else text
            text = '\n'.join(line for line in text.splitlines() if not line.lstrip().startswith('>'))
            return re.sub(r'(?:https?://|www\.)\S+', '', text)  # a ? in a link (tracking, signatures) isn't a question
        found = {'sent': [], 'asked': []}
        with self.connect() as db:
            done = {r[0] for r in db.execute("SELECT x.event_id FROM slipped x WHERE x.run_id IN (SELECT owner_run FROM analyses WHERE status='complete') OR x.offered_at>?", (ago(0.25),))}
            carded = {r[0] for r in db.execute("SELECT DISTINCT j.value FROM suggestions s, json_each(s.event_ids) j")}
            followed = follow_ups.covered(db)  # the owner's own emails there: automated follow-ups look after them (machine/people/follow_ups.py)
            # the +: found by its thread (events_thread_id), a few rows, not every email of the account or every later one
            later = ("SELECT 1 FROM events r WHERE +r.account_id=e.account_id AND +r.kind='gmail.message' AND r.deleted=0 AND +r.occurred_at>e.occurred_at "
                     "AND json_extract(r.metadata,'$.thread_id')=json_extract(e.metadata,'$.thread_id') AND instr(r.metadata,'\"SENT\"')>0")
            # as stored: who it is from and to and its labels are plain. Only a mail these leave in is opened, for its question.
            plain = db.cursor()
            plain.row_factory = None
            rows = plain.execute("SELECT e.id,e.account_id,e.metadata, instr(e.metadata,'\"SENT\"')>0 mine FROM events e "
                                 "WHERE e.kind='gmail.message' AND e.deleted=0 AND e.history=0 AND e.occurred_at>? AND e.occurred_at<? "
                                 f"AND ((instr(e.metadata,'\"SENT\"')>0 AND e.occurred_at<? AND NOT EXISTS ({later})) "
                                 f"OR (instr(e.metadata,'\"SENT\"')=0 AND e.occurred_at>? AND NOT EXISTS ({later}))) "
                                 "ORDER BY e.occurred_at", (ago(21), ago(2), ago(4), ago(14))).fetchall()
            asking = []  # (the mail, who asked or was asked, when the owner started its thread)
            for event_id, account, stored, mine in rows:
                if event_id in done or event_id in carded or (mine and event_id in followed):
                    continue
                m = json.loads(stored)
                to = [x.lower() for x in mail_met.ADDRESS.findall(mail_senders.to_text(m))]
                if mine:
                    people = [x for x in to if x not in own and not robot.match(x)]
                    if not people:
                        continue
                else:
                    sender = _address(m.get('from'))
                    if not sender or sender in own or robot.match(sender) or AUTOMATED_LABELS & set(m.get('labels', [])) or not own & set(to) or len(to) > 2:
                        continue
                    people = [sender]
                row = db.execute("SELECT id,account_id,occurred_at,title,body,metadata,instr(metadata,'\"SENT\"')>0 mine FROM events WHERE id=?", (event_id,)).fetchone()
                if '?' not in new_text(row):
                    continue
                first = db.execute("SELECT occurred_at,instr(metadata,'\"SENT\"')>0 mine FROM events WHERE +account_id=? AND kind='gmail.message' "
                                   "AND json_extract(metadata,'$.thread_id')=? ORDER BY occurred_at,rowid LIMIT 1", (account, m.get('thread_id'))).fetchone() if mine else None
                asking.append((row, people, first['occurred_at'] if first and first['mine'] else None))
            met = mail_met.met(db, {x for row, people, started in asking if started or not row['mine'] for x in people})
            for row, people, started in asking:
                if not row['mine']:
                    # Only people the owner writes with: no cold pitches or newsletters.
                    if met[people[0]][0]:
                        found['asked'].append((row, people[0]))
                    continue
                # Not outreach: in a thread the other person started, or to someone who had
                # written to the owner before the owner started this thread.
                if started:
                    people = [x for x in people if met[x][1] is not None and met[x][1] < started]
                if people and not someone_answered(db, row, people, own):
                    found['sent'].append((row, ', '.join(people[:3])))
            day = lambda row: dt.datetime.fromisoformat(row['occurred_at']).astimezone(local_tz()).strftime('%a, %b %-d')
            waited = lambda row: days_since(row['occurred_at'], current)
            # Three or more emails sent the same day with the same subject pattern are outreach: left out.
            batches = {}
            for row, who in found['sent']:
                shape = ' '.join(re.sub(r'(?i)^(?:(?:re|fwd?|aw|wg|tr)\s*:\s*)+', '', row['title'] or '').lower().split()[:2])
                batches.setdefault((row['account_id'], day(row), shape), []).append((row, who))
            items = [([r], f"- No answer for {waited(r)} days: the owner emailed {who_} \"{r['title'][:120]}\" on {when} ({account}, event {r['id']}).")
                     for (account, when, _), group in batches.items() if len(group) < 3 for r, who_ in group]
            items = items[-limit:] + [([r], f"- Waiting {waited(r)} days on the owner: {who} asked \"{r['title'][:120]}\" on {day(r)} ({r['account_id']}, event {r['id']}).")
                                      for r, who in found['asked'][-limit:]]
            for rows_, _ in items:
                for row in rows_:
                    db.execute('INSERT INTO slipped(event_id,kind,run_id,offered_at) VALUES(?,?,?,?) ON CONFLICT(event_id) DO UPDATE SET run_id=excluded.run_id,offered_at=excluded.offered_at',
                               (row['id'], 'sent' if row['mine'] else 'asked', run_id, now()))
        return '\n'.join(line for _, line in items)
