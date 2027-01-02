"""The Store's to-dos, part 1 (refactor PR 16): making and changing one. suggest makes or updates a to-do from a review,
update_card, rename, move, merge and the owner's own to-dos change it, and the sources and promises it rests on are kept
with it. The helpers above the mixin match a to-do to its thread, sources and owner. A mixin of Store (assistant.py),
like App's mixins. Moved out of assistant.py as is."""
import contextlib
import datetime as dt
import hashlib
import json
import re
import sqlite3
import uuid

from machine import change_log, chat_files
import deletion_reach
from machine.fleet import family_done
from machine.search import new_account
from machine.graph import card_lead, core as graph
import i18n
import next_actions
from machine.todos import org as todo_org
from machine import locale_prefs
from machine import mail_senders
from machine.meetings import meeting_mail
from machine.briefings import prep as meeting_prep
from machine.todos import priority
from machine.store import decision_rows, done_checks, graph_identifiers, message_view, outcomes, result_checks
from machine import notify_again
from machine.cards import blocker_questions, current_title, delivery_time, group_sender
from machine.config import LOG
from machine.sources.android import android_app_shown
from machine.store import phone_previews
from machine.sources.calendar import calendar_owned, expiry_moment
from machine.kinds import KINDS
from machine.store import browsing_refs
from machine.sources.connectors import connector_broken, connector_services, load_connector
from machine.store.review import CARD_OPEN, own_message
from machine.text import _address, body_after_title, clamp, encoded
from timeutil import local_tz, now
from machine.todos import task_sync
from machine import todo_areas
from machine import names, todo_kinds, todo_states
from machine.store import ahead_budget, ahead_hold, todo_moves
from machine.store import proposals, review_saves, row_sides, whose_matter
from machine.owner_error import OwnerError


def first_look_running(db):
    """A first look (a preview The Machine started by itself) is running."""
    return bool(db.execute("SELECT 1 FROM review_runs WHERE preview=1 AND auto=1 AND status IN ('starting','running','recovering')").fetchone())


def active_preview(db):
    """The owner's one-off first-run review (`assistant preview`), while it runs."""
    return db.execute("SELECT run_id,started_at FROM review_runs WHERE preview=1 AND status IN ('starting','running','recovering')").fetchone()


USE_MAIL_KINDS = ('gmail.message', 'ms_graph.message')
WROTE_AGAIN_PREFIX = 'wrote-again:'  # the decision noting a reply on their promise's to-do, which stays open (settle_awaiting)
CHAT_ASK_CHARS = 60  # a chat ask is a tap, one short line (set_chat_asks)
PRESSING_DAYS = 2  # urgent, or due within this many days: prepared ahead first, and on the room held for it (ahead_room)


def pressing_cutoff():
    """The last due date (YYYY-MM-DD, the owner's day) that counts as pressing."""
    return (dt.datetime.fromisoformat(now()).astimezone(local_tz()).date() + dt.timedelta(days=PRESSING_DAYS)).isoformat()


def pressing(urgent=False, due=None):
    """Urgent, or due (a date or a moment) within PRESSING_DAYS: by the to-do's own fields, never words in its text."""
    return bool(urgent) or bool(due) and str(due)[:10] <= pressing_cutoff()


def use_view(db, use_events):
    """The messages a stuck run asks to use (preparation use_event_ids), for the to-do's button: {'n', 'mail'}, or None."""
    ids = json.loads(use_events or '[]')
    if not ids:
        return None
    kinds = [r[0] for r in db.execute('SELECT kind FROM events WHERE deleted=0 AND id IN (SELECT value FROM json_each(?))', (json.dumps(list(ids)),))]
    return {'n': len(kinds), 'mail': all(k in USE_MAIL_KINDS for k in kinds)} if kinds else None


def use_line(n, mail):
    """The event line after the owner let a run use messages from another area: a whole sentence per case (i18n)."""
    return ('Added the email to this to-do' if n == 1 else 'Added the emails to this to-do') if mail else \
        ('Added the message to this to-do' if n == 1 else 'Added the messages to this to-do')


def source_label(kind):
    """What a kind of event is called ("email", "Slack"), or None for one nothing names."""
    if kind in SOURCE_KIND:
        return SOURCE_KIND[kind]
    service = str(kind).split('.')[0] if '.' in str(kind) else None
    plugin = load_connector(service)
    if plugin is None and connector_broken(service):  # an own connector whose code doesn't load: its plain name
        return names.service_name(service)
    return (getattr(plugin, 'KINDS', None) or {}).get(kind)


def source_kind(kind):
    """source_label, or 'signal' for a kind nothing names (the model's word; a to-do's source line never shows it)."""
    return source_label(kind) or 'signal'


def shown_source(row):
    """Whether a to-do's source line can say what this event is: a kind with a name, or a routine's own (by the
    routine's name), or a Fleet brief's ("your Fleet"). Any other (a test, a kind nothing names) gives no line rather
    than a vague "signal"."""
    return str(row['kind']).startswith('routine.') or row['kind'] == 'fleet.brief' or source_label(row['kind']) is not None


def awaiting_key(event, owner_slack_ids=()):
    """Where to look for the follow-up to someone else's promise in this message; None when the
    message is the owner's own or not a conversation."""
    m = event['metadata'] if isinstance(event['metadata'], dict) else json.loads(event['metadata'])
    key = {'account_id': event['account_id'], 'kind': event['kind'], 'since': event['occurred_at']}
    if event['kind'] == 'gmail.message' and 'SENT' not in m.get('labels', []) and _address(m.get('from')):
        return {**key, 'thread_id': m.get('thread_id'), 'from': _address(m.get('from'))}
    if event['kind'] == 'slack.message' and m.get('user_id') and m['user_id'] not in owner_slack_ids:
        return {**key, 'channel_id': m.get('channel_id'), 'user_id': m['user_id']}
    if event['kind'] in ('whatsapp.message', 'telegram.message', 'signal.message', 'imessage.message', 'linkedin.message', 'x.dm') and not m.get('from_me') and (m.get('chat_id') or m.get('conversation_id')):
        return {**key, 'conversation': m.get('chat_id') or m['conversation_id'], 'sender': m.get('sender_id') or m.get('from') or ''}
    return None


def awaited_addresses(db, watch):
    """The addresses an email from whom a to-do waits on may come from: the one it was asked at and any other the Graph
    knows them by (awaiting_match's theirs)."""
    return graph_identifiers.known_addresses(db, watch.get('from')) if watch.get('kind') == 'gmail.message' else set()


def awaiting_match(watch, event, owner_slack_ids=(), theirs=()):
    """Whether an event is what the watch waits for: a message of that person's own (email: from any of `theirs`,
    awaited_addresses), never one their mailbox sent by itself (an out-of-office), someone else's in the same thread or
    a notice that only names them."""
    m = event['metadata'] if isinstance(event['metadata'], dict) else json.loads(event['metadata'])
    if watch['kind'] == 'gmail.message':
        if 'SENT' in (m.get('labels') or ()) or not mail_senders.wrote(m, {*theirs, mail_senders.untagged(watch.get('from'))} - {''}):
            return False
        same_thread = bool(watch.get('thread_id')) and m.get('thread_id') == watch['thread_id']
        if watch.get('promise'):
            return not watch.get('thread_id') or same_thread
        if watch.get('delegated'):
            return same_thread or bool(watch.get('reply_to')) and watch['reply_to'] in (m.get('in-reply-to') or '')
        return True
    if watch['kind'] == 'slack.message':
        return m.get('channel_id') == watch['channel_id'] and m.get('user_id') == watch['user_id']
    if m.get('from_me') or (m.get('chat_id') or m.get('conversation_id')) != watch['conversation']:
        return False
    # In a group chat only the person who promised counts.
    return not watch['sender'] or (m.get('sender_id') or m.get('from') or '') == watch['sender']


# A watch's own conversation (own_conversation says which, with its values). With + on the other columns SQLite reads it by
# that conversation's index (events_thread_id, events_channel, events_chat, events_conversation): its few messages, not all
# the account's since.
CONVERSATIONS = {'thread': "json_extract(metadata,'$.thread_id')=?", 'channel': "json_extract(metadata,'$.channel_id')=?",
                 'chat': "(json_extract(metadata,'$.chat_id')=? OR json_extract(metadata,'$.conversation_id')=?)"}
# awaiting_answer's query for each: that conversation, or the whole account; every message since, those after an id, or one
_AWAITING = {(own, among): 'SELECT id,account_id,kind,occurred_at,title,metadata FROM events WHERE ' + (
             f'{CONVERSATIONS[own]} AND {some}+account_id=? AND +kind=? AND +occurred_at>? AND deleted=0 ORDER BY +occurred_at' if own else
             f'{some}account_id=? AND kind=? AND occurred_at>? AND deleted=0 ORDER BY occurred_at')
             for own in (None, *CONVERSATIONS) for among, some in (('all', ''), ('after', 'id>? AND '), ('one', 'id=? AND '))}


def own_conversation(watch):
    """(which of CONVERSATIONS, its values) for a watch's own conversation, or None when it names none."""
    if watch['kind'] == 'gmail.message':
        which, value = 'thread', watch.get('thread_id')
    elif watch['kind'] == 'slack.message':
        which, value = 'channel', watch.get('channel_id')
    else:
        which, value = 'chat', watch.get('conversation')
    return (which, (value,) * CONVERSATIONS[which].count('?')) if value else None


def awaiting_answer(db, watch, owner_slack_ids, event_id=None, after=0):
    """Find a reply, or recheck just the chosen event before acting on it. `after`: only among events newer than this ID."""
    theirs = awaited_addresses(db, watch)
    among, params = ('one', (event_id,)) if event_id is not None else ('after', (after,)) if after else ('all', ())
    # An email that isn't a promise's may be answered outside its thread (awaiting_match)
    own = own_conversation(watch) if event_id is None and (watch.get('promise') or watch['kind'] != 'gmail.message') else None
    which, values = own or (None, ())
    return next((e for e in db.execute(_AWAITING[which, among], (*values, *params, watch['account_id'], watch['kind'], watch['since']))
                 if awaiting_match(watch, dict(e), owner_slack_ids, theirs)), None)


# The kinds a source line names without asking their connector (source_label): The Machine's own sources, and Teams
# messages, whose line says "Teams" where the Teams connector's KINDS says "Teams message" (kept as it was). Their names
# are in machine/kinds.py.
SOURCE_KIND = {kind: row['name'] for kind, row in KINDS.items()
               if row['name'] and (row['service'] not in connector_services() or kind == 'teams.message')}


def own_life_evidence(db, event_ids, card=None):
    """Whether everyone the owner was in touch with on this evidence is from their own life (graph.own_life: Family,
    Friends, a family or friend relation, or the owner's word): such a matter is Personal, whatever mailbox it came in on.
    card: the to-do's words, so who is only background to it doesn't count (card_lead.about)."""
    ids = [int(i) for i in event_ids or () if str(i).lstrip('-').isdigit()]
    if not ids:
        return False
    try:
        rows = db.execute(f"SELECT DISTINCT n.id,n.info FROM graph_events g JOIN graph_nodes n ON n.id=g.node_id WHERE g.direct=1 "
                          f"AND n.kind='person' AND g.event_id IN ({','.join('?' * len(ids))})", ids).fetchall()
        away = card_lead.apart(db, ids, card)[0] if rows else ()
        rows = [r for r in rows if r['id'] not in away]
    except sqlite3.Error:
        return False
    return bool(rows) and all(graph.own_life(json.loads(r['info'] or '{}')) for r in rows)


def owner_placed(db, card):
    """Whether the owner put a to-do where it is: moved it (a move, also one undone), or added it with Work or Personal
    picked. The review never places such a one elsewhere (Store.suggest company, personal)."""
    if db.execute('SELECT 1 FROM card_moves WHERE suggestion_id=? LIMIT 1', (card['id'],)).fetchone():
        return True
    if card['origin'] != 'owner':
        return False
    from machine.store.decisions import owner_area_open  # here: decisions reads this module
    return not owner_area_open(db, card['id'])


def thread_keys(rows):
    """The conversations a set of signals belong to where one thread is one matter: an email thread, a Slack thread."""
    keys = set()
    for r in rows:
        m = r['metadata'] if isinstance(r['metadata'], dict) else json.loads(r['metadata'] or '{}')
        if r['kind'] == 'gmail.message' and m.get('thread_id'):
            keys.add(('mail', r['account_id'], str(m['thread_id'])))
        elif r['kind'] in map(task_sync.kind_of, task_sync.IMPORTS) and (mail := m.get('mail_thread')) and mail.get('account') and mail.get('thread'):
            keys.add(('mail', mail['account'], str(mail['thread'])))
        elif r['kind'] == 'slack.message' and m.get('channel_id') and m.get('thread_ts'):
            keys.add(('slack', r['account_id'], m['channel_id'], str(m['thread_ts'])))
        elif m.get('file_id') and m.get('comment_id'):  # one comment thread on a document (Google Docs, Notion)
            keys.add(('comment', r['account_id'], str(m['file_id']), str(m['comment_id'])))
    return keys


# A rename on a card: the review's title goes to title_suggested and theirs stays (two parameters, the same title).
KEEP_OWNER_TITLE = ("title=CASE WHEN title_source='user' THEN title ELSE ? END,"
                    "title_suggested=CASE WHEN title_source='user' THEN ? ELSE NULL END")
OWNER_WORDS_MAX, TITLE_OWNER_MAX = 2000, 200
WAIT_DAYS = 7  # a to-do that waits on someone else with no deadline comes back after this long (as their promises: PROMISE_CHECK_DAYS)


def kept_based_on(card, body):
    """based_on after an update with this body: the message the draft or decision follows (mark_based_on) was said about
    the text it stood on, so it stays with that text and goes when another takes its place (the update's own based_on is
    marked after). Compared on the opened row: the stored body is sealed under message protection, never equal in SQL."""
    return card['based_on'] if card['body'] == body[:5000] else None


def taken_in(db, card_id):
    """Note the version of each of the to-do's evidence messages now: what it was built from (edited_news)."""
    ids = json.loads(db.execute('SELECT event_ids FROM suggestions WHERE id=?', (card_id,)).fetchone()[0] or '[]')
    versions = {str(r['id']): r['version'] for r in db.execute(
        'SELECT id,version FROM events WHERE id IN (SELECT value FROM json_each(?))', (json.dumps(list(ids)),))} if ids else {}
    db.execute('UPDATE suggestions SET evidence_versions=? WHERE id=?', (encoded(versions), card_id))


def edited_news(db, card, title, body, event_ids):
    """The review's word on a to-do it already has, from the same key and the same evidence, is news only when a message
    was edited after the to-do took it in (the event's version went up: events.commit_page) and the to-do now reads
    otherwise (a corrected amount or date). A true repeat (nothing edited, or the same text again) stays a duplicate.
    Text is compared on the opened row: the stored text is sealed under message protection, never equal in SQL. A to-do
    from before versions were noted has none: as before, a repeat."""
    seen = json.loads(card['evidence_versions'] or '{}')
    if not seen:
        return False
    edited = any(r['version'] > seen.get(str(r['id']), r['version']) for r in db.execute(
        'SELECT id,version FROM events WHERE id IN (SELECT value FROM json_each(?))', (json.dumps(list(event_ids)),)))
    return edited and (body[:5000] != card['body'] or title[:300] not in (card['title'], card['title_suggested']))


def keeps_snooze(db, card, rows, added, when, urgent, due, importance=None, shape=None):
    """Whether what came in about a to-do the owner snoozed leaves it snoozed: only automated mail (review_wait.mail_wait: by
    its headers and sender, never someone the owner knows or a reply, nor a title that can't wait such as a failed payment),
    and in the review's word nothing that can't wait: not urgent or for now, no other due date, no more important or pressing than before.
    One that waits for someone's answer (awaiting, waiting, a check-in, a send that is planned) isn't the owner's snooze."""
    from machine.store import review_wait  # here: it reads the Graph and the store's events
    if card['status'] != 'snoozed' or card['awaiting'] or str(card['snoozed_until'] or '') <= now() or not added:
        return False
    snoozed = db.execute("SELECT id,source FROM decisions WHERE suggestion_id=? AND choice='snooze' ORDER BY created_at DESC,rowid DESC LIMIT 1", (card['id'],)).fetchone()
    if not snoozed or snoozed['source'] == 'fleet' or snoozed['source'] == 'assistant' and not snoozed['id'].startswith('snooze-ask:'):
        return False  # the app's own (their taps, and a run they asked for it, are theirs)
    if urgent and not card['urgent'] or when == 'now' or due and due != card['due']:
        return False
    if importance == 'high' and card['importance'] != 'high' or shape == 'rising' and card['shape'] != 'rising':
        return False
    if db.execute("SELECT 1 FROM action_jobs WHERE suggestion_id=? AND status IN ('queued','sending') LIMIT 1", (card['id'],)).fetchone():
        return False
    people, new = review_wait.People(db), [r for r in rows if r['id'] in added]
    for r in new:
        m = review_wait.meta(r)
        # Not by Gmail's category alone, and never what a list passed on: a person may have written those
        if r['kind'] != 'gmail.message' or review_wait.mail_wait(m, r['title'], people) in (None, 'category') or \
                any(m.get(k) for k in ('original_from', 'google_group', 'mailing_list', 'mailman')):
            return False
    return bool(new)


def wait_until(due, digest_at='08:30', current=None, due_at=None):
    """When a to-do that waits on someone else comes back by itself so the owner can chase them: the morning before its
    deadline, or the deadline's own morning when that one is too soon (less than three hours away). A deadline later
    today: at its time (due_at). One that has passed (a day-only deadline passes at the end of its day): the next
    morning, the moment a nudge is due. Without a deadline: after WAIT_DAYS. Their answer brings it back sooner
    (update_card)."""
    current = current or dt.datetime.fromisoformat(now())
    hour, minute = (int(x) for x in digest_at.split(':'))
    morning = lambda day: dt.datetime.combine(day, dt.time(hour, minute), local_tz())
    if not due:
        target = morning(current.astimezone(local_tz()).date() + dt.timedelta(days=WAIT_DAYS))
        return target.astimezone(dt.timezone.utc).isoformat()
    day = dt.date.fromisoformat(str(due)[:10])
    at = dt.datetime.fromisoformat(str(due_at)) if due_at else None
    at = at if at is None or at.tzinfo else at.replace(tzinfo=local_tz())
    ends = at or morning(day + dt.timedelta(days=1)).replace(hour=0, minute=0)  # when the deadline passes
    soonest = current + dt.timedelta(hours=3)
    target = next((t for t in (morning(day - dt.timedelta(days=1)), morning(day)) if soonest <= t <= ends), None)
    if target is None and at is not None and at > current:
        target = at
    if target is None:  # passed: the first morning after it
        after = max(current, ends)
        target = morning(after.astimezone(local_tz()).date())
        target = target if target > after else morning(after.astimezone(local_tz()).date() + dt.timedelta(days=1))
    return target.astimezone(dt.timezone.utc).isoformat()


def waiting_due(db, stamp, suggestion_id=None, *, include_undated=False):
    rows = []
    for row in db.execute("SELECT id,outcome,done_when,done_check,result_check,due,due_at,created_at FROM suggestions "
                          "WHERE status='prepared' AND handled_hint IS NULL AND json_extract(outcome,'$.state')='waiting'"
                          + (' AND id=?' if suggestion_id is not None else ''),
                          (suggestion_id,) if suggestion_id is not None else ()):
        # Only the state of a sealed outcome is in the clear.
        outcome = json.loads(row['outcome'])
        until = outcome.get('until') or ''
        if (include_undated and not until and not outcome.get('no_reminder')
                or '' < until <= stamp and not done_checks.holds(row, stamp) and not result_checks.pending(row, stamp)):
            rows.append(row)
    return rows


def legacy_wait_key(row, stamp, day):
    passed = row['due_at'] < stamp if row['due_at'] else bool(row['due'] and row['due'] < day)
    return not passed, row['created_at'], row['id']


def pace_legacy_waits(db, rows, stamp):
    """Fill old waits once, two per local morning. Keep the same cap when a Machine was offline."""
    local = dt.datetime.fromisoformat(stamp).astimezone(local_tz())
    day = local.date().isoformat()
    key = lambda row: legacy_wait_key(row, stamp, day)
    old, timed = [], []
    for row in rows:
        outcome = json.loads(row['outcome'])
        if not outcome.get('until'):
            old.append(row)
        elif outcome.get('legacy_wait'):
            timed.append(row)
        else:
            yield row, 'chase_time'
    first = local.replace(hour=9, minute=0, second=0, microsecond=0)
    if first <= local:
        first += dt.timedelta(days=1)
    for index, row in enumerate(sorted(old, key=key)):
        until = (first + dt.timedelta(days=index // 2)).astimezone(dt.timezone.utc).isoformat()
        outcome = {**json.loads(row['outcome']), 'until': until, 'legacy_wait': True}
        db.execute('UPDATE suggestions SET outcome=? WHERE id=?', (encoded(outcome), row['id']))
    if timed and 9 <= local.hour < 21:
        start = local.replace(hour=0, minute=0, second=0, microsecond=0).astimezone(dt.timezone.utc).isoformat()
        count = db.execute("SELECT count(*) FROM todo_moves WHERE reason='legacy_chase_time' AND at>=?", (start,)).fetchone()[0]
        for row in sorted(timed, key=key)[:max(0, 2 - count)]:
            yield row, 'legacy_chase_time'


GONE = 'What this said came from data you deleted.'


def data_gone(db, suggestion_id):
    """A to-do that stays and lost messages to Delete data (machine/connection_data.py): what The Machine wrote from them goes (its
    text, draft and earlier versions). The title stays, and so does the very draft the owner changed or approved: that is theirs. One
    written after it isn't."""
    row = db.execute('SELECT body,next_action,owner_words FROM suggestions WHERE id=?', (suggestion_id,)).fetchone()
    db.execute('UPDATE suggestions SET body=?,outcome=NULL,handled_hint=NULL,expires_what=NULL,done_report=NULL,chat_asks=NULL,done_check=NULL,result_check=NULL,'
               "bill=NULL,title_suggested=NULL,done_when=CASE WHEN done_when_by='owner' THEN done_when END WHERE id=?",
               (row['body'] if row['body'] in ('', row['owner_words']) else i18n.t(GONE), suggestion_id))
    db.execute("DELETE FROM draft_edits WHERE suggestion_id=? AND source='agent'", (suggestion_id,))
    # what theirs replaced goes; that they changed it stays known
    db.execute('UPDATE draft_edits SET before_subject=after_subject,before_body=after_body WHERE suggestion_id=?', (suggestion_id,))
    theirs = {r[0] for r in db.execute('SELECT new_revision FROM draft_edits WHERE suggestion_id=? UNION SELECT revision FROM action_jobs WHERE suggestion_id=?',
                                       (suggestion_id, suggestion_id))}
    action = json.loads(row['next_action']) if row['next_action'] else None
    kept = [{k: v for k, v in a.items() if k != 'response_options'} for a in next_actions.actions(action) if a.get('revision') in theirs]
    db.execute('UPDATE suggestions SET next_action=? WHERE id=?',
               (encoded({'kind': 'menu', 'actions': kept} if action['kind'] == 'menu' else kept[0]) if kept else None, suggestion_id))
    if action and not kept:  # nothing is ready any more: it waits like a new one
        todo_moves.transition(db, suggestion_id, todo_states.PENDING, 'data_gone', only=todo_states.PREPARED)
    change_log.forget(db, change_log.nodes('suggestions', [suggestion_id]))  # and what those said before
    proposals.todo_gone(db, suggestion_id)
    db.execute('UPDATE deliveries SET needs_edit=1 WHERE suggestion_id=? AND message_id IS NOT NULL', (suggestion_id,))


def return_waiting(db, ids=None):
    """To-dos the review left waiting on someone else (CardsStore.wait_on_others) whose time to chase has come: back as
    open to-dos that say whom they still wait on (outcome still_waiting, until a new message or a run), with one
    notification each. Explicit waits without reminders stay, and so does one whose page is still to be read first
    (done_checks.holds), or what came for it still to check against what was agreed (result_checks.pending). Returns how many."""
    stamp = now()
    rows = (waiting_due(db, stamp, include_undated=True) if ids is None else
            [row for sid in ids for row in waiting_due(db, stamp, sid, include_undated=True)])
    count = 0
    for row, why in pace_legacy_waits(db, rows, stamp):
        bring_back(db, row, stamp, why)
        count += 1
    return count


def follow_up_due(db, suggestion_id, stamp):
    """A follow-up came due for the thread this to-do waits on (follow_ups.waiting_todo): the follow-up is this to-do's
    own nudge, so it comes back now as return_waiting brings it back, with the nudge one tap away, instead of a second
    to-do beside it. Not while its page or what came is still to be checked (then a later pass). True when it came back."""
    row = db.execute("SELECT id,outcome,done_when,done_check,result_check FROM suggestions WHERE id=? AND status='prepared' AND handled_hint IS NULL "
                     "AND json_extract(outcome,'$.state')='waiting'", (suggestion_id,)).fetchone()
    if not row or outcomes._outcome(row).get('no_reminder') or done_checks.holds(row, stamp) or result_checks.pending(row, stamp):
        return False
    bring_back(db, row, stamp, 'follow_up_due', nudge=True)
    return True


def put_right(db, suggestion_id, was, body):
    """A to-do's summary that turned out untrue right after it was saved, set right, also in the message already sent for
    it. Not when something changed it since."""
    row = db.execute('SELECT body FROM suggestions WHERE id=?', (suggestion_id,)).fetchone()
    if not row or row['body'] != was:
        return
    db.execute('UPDATE suggestions SET body=? WHERE id=?', (body, suggestion_id))
    proposals.note(db, suggestion_id, 'feature')
    db.execute('UPDATE deliveries SET needs_edit=1 WHERE suggestion_id=? AND message_id IS NOT NULL', (suggestion_id,))


def add_paragraph(db, suggestion_id, text):
    """One more paragraph at the end of a to-do's summary, also in the message already sent for it."""
    body = db.execute('SELECT body FROM suggestions WHERE id=?', (suggestion_id,)).fetchone()[0]
    db.execute('UPDATE suggestions SET body=? WHERE id=?', ((body or '') + ('\n\n' if body else '') + text, suggestion_id))
    proposals.note(db, suggestion_id, 'feature')
    db.execute('UPDATE deliveries SET needs_edit=1 WHERE suggestion_id=? AND message_id IS NOT NULL', (suggestion_id,))


def bring_back(db, row, stamp, why='chase_time', nudge=False):
    """One to-do waiting on someone else back as an open to-do that says whom it still waits on, with one notification.
    The nudge is one chat tap when it waits for a result (done_when) or when nudge says so."""
    who = str(json.loads(row['outcome']).get('waiting_on') or '')[:200]
    db.execute('UPDATE suggestions SET outcome=? WHERE id=?', (encoded({'state': 'still_waiting', 'waiting_on': who}), row['id']))
    todo_moves.transition(db, row['id'], todo_states.PENDING, why, at=stamp)
    if row['done_when'] or nudge:  # still no result (outcomes.py): a nudge is one tap in its chat, drafted only when they ask
        db.execute('UPDATE suggestions SET chat_asks=? WHERE id=?', (encoded([outcomes.nudge_ask()]), row['id']))
    decision_rows.write(db, 'update:' + uuid.uuid4().hex, row['id'], 'update', 'Brought back: still waiting on ' + who, 'assistant', stamp, who=decision_rows.BY_RULE)
    db.execute("INSERT INTO deliveries(suggestion_id,status,updated_at) VALUES(?,'queued',?) ON CONFLICT(suggestion_id) DO UPDATE SET "
               "status=CASE WHEN status IN ('sending') THEN status ELSE 'queued' END,reminder=1,error=NULL,"
               "needs_edit=CASE WHEN message_id IS NULL THEN needs_edit ELSE 1 END,updated_at=excluded.updated_at", (row['id'], stamp))


def owner_title(words, limit=90):
    """A card's first title from what the owner typed: its first line, cut at a word."""
    line = words.split('\n', 1)[0].strip()
    if len(line) <= limit:
        return line
    cut = line[:limit - 1].rsplit(' ', 1)[0] if ' ' in line[:limit - 1] else line[:limit - 1]
    return cut.rstrip(' ,;:.-') + '…'


def owner_card_people(db, event_id, about, stamp):
    """The people the owner picked in New to-do, on the to-do at once: the same graph_events rows a graph build makes for
    an owner.card signal (graph.participants: 'about', direct), written with the to-do, so its first render shows them
    instead of waiting for the next build. Organizations and projects stay as before. A build already computing from an
    older read would drop these rows when it publishes: graph_edits makes it compute again (graph.Outdated)."""
    ids = [str(p['id']) for p in about if p.get('kind') == 'person'][:5]
    if ids:
        graph.link_people(db, event_id, ids, stamp)


def owner_card_of(db, rows):
    """The card the owner made for one of these signals (their owner.card signal), or None."""
    ids = {json.loads(r['metadata']).get('card_id') if isinstance(r['metadata'], str) else r['metadata'].get('card_id')
           for r in rows if r['kind'] == 'owner.card'} - {None}
    if len(ids) > 1:
        raise OwnerError('These are several cards the owner made: suggest about one at a time')
    return db.execute('SELECT * FROM suggestions WHERE id=?', (ids.pop(),)).fetchone() if ids else None


def title_words(title):
    return set(re.findall(r'\w+', str(title or '').casefold()))


def other_ask(title, other, said):
    """Whether two titles that one review answer gave the same message name two things to do, not one in other words. The model
    wrote two entries, so they are two unless the titles say otherwise: one holds all of the other's words, or they share
    most of theirs and don't each name something the message itself (said) speaks of. By which words are shared, never by
    a list of words."""
    new, old = title_words(title), title_words(other)
    only_new, only_old = new - old, old - new
    if not only_new or not only_old:
        return False
    named = {w for w in title_words(said) if len(w) > 3}
    return bool(only_new & named and only_old & named) or len(new & old) * 2 < min(len(new), len(old))


def same_thread_card(db, rows, days=60, title=None, taken=None):
    """The latest card whose evidence is in the same email or Slack thread as these signals: a later message in a
    thread is the same matter, so it updates that card (open, snoozed, waiting) instead of starting another one.
    Done and dismissed cards count too, after open ones. title: of several open ones, the one whose title is closest.
    taken: {card id: title} of what the same review answer saved just before (App.batch_apply): such a card is only this
    one's too when both name the same ask (other_ask)."""
    keys = thread_keys(rows)
    if not keys:
        return None
    said = ''
    if taken:
        said = ' '.join(f"{r['title']} {r['body']}" for r in db.execute('SELECT title,body FROM events WHERE id IN (SELECT value FROM json_each(?))',
                                                                        (json.dumps([r['id'] for r in rows]),)))
    found, passed = [], False  # passed: one of this answer's own was left alone
    since = (dt.datetime.fromisoformat(now()) - dt.timedelta(days=days)).isoformat()
    statuses = CARD_OPEN + todo_states.CLOSED
    # A follow-up to-do (machine/people/follow_ups.py) is about one nudge: it closes by itself when they reply, so their reply is a
    # new matter and never folds into it.
    cards = db.execute(f"SELECT * FROM suggestions WHERE status IN ({','.join('?' * len(statuses))}) AND (created_at>=? OR status IN {todo_states.sql(todo_states.OPEN)}) "
                       "AND id NOT IN (SELECT suggestion_id FROM follow_up_cards WHERE suggestion_id IS NOT NULL) "
                       f"ORDER BY CASE WHEN status IN {todo_states.sql(todo_states.CLOSED)} THEN 1 ELSE 0 END,created_at DESC", (*statuses, since)).fetchall()
    for card in cards:
        ids = json.loads(card['event_ids'] or '[]')
        if not ids:
            continue
        evidence = db.execute('SELECT account_id,kind,metadata FROM events WHERE id IN (SELECT value FROM json_each(?))', (json.dumps(list(ids)),)).fetchall()
        if thread_keys(evidence) & keys:
            if taken and card['id'] in taken and other_ask(title, taken[card['id']], said):
                passed = True
                continue
            if passed and card['status'] in todo_states.CLOSED and other_ask(title, card['title'], said):
                continue  # a new ask is never put away on an older one that is done
            if title is None:
                return card
            if found and card['status'] in todo_states.CLOSED:
                break  # an open one goes first
            found.append(card)
    return max(found, key=lambda card: len(title_words(title) & title_words(card['title'])), default=None)  # the latest of equals


def promise_closed_at(db, card, owner=False):
    """When a closed to-do was last marked done or not needed. owner: only a close that judged the work, not the one its
    own send made (settle_sent's 'sent:'): that send's words may be the very promise."""
    return db.execute("SELECT max(created_at) FROM decisions WHERE suggestion_id=? AND choice IN ('complete','reject')"
                      + (" AND id NOT LIKE 'sent:%'" if owner else ''), (card['id'],)).fetchone()[0]


def owner_card_alike(db, own, rows, event_ids, project=None, limit=4):
    """Open cards that may be the same matter as a to-do the owner made: one holding the same evidence or in the same
    email or Slack thread as the signals the review links to it, or sharing their people or project
    (same_matter_cards). Only the reviewer can tell by meaning; a pair the owner kept apart is not asked again."""
    offer = json.loads(own['merge_offer'] or '{}') if 'merge_offer' in own.keys() else {}
    skip = {own['id'], *([offer.get('card_id')] if offer.get('kept') else [])}
    signals = [r for r in rows if r['kind'] != 'owner.card']
    ids, keys = {r['id'] for r in signals}, thread_keys(signals)
    found = {}
    if signals:
        for card in db.execute(f"SELECT id,title,status,event_ids FROM suggestions WHERE status IN ({','.join('?' * len(CARD_OPEN))}) "
                               'ORDER BY created_at DESC LIMIT 200', CARD_OPEN):
            if card['id'] in skip:
                continue
            held = [i for i in json.loads(card['event_ids'] or '[]') if isinstance(i, int)]
            same = bool(ids & set(held))
            if not same and keys and held:
                evidence = db.execute('SELECT account_id,kind,metadata FROM events WHERE id IN (SELECT value FROM json_each(?))', (json.dumps(list(held)),)).fetchall()
                same = bool(thread_keys(evidence) & keys)
            if same:
                found[card['id']] = {'id': card['id'], 'title': card['title'], 'status': card['status']}
    for card in same_matter_cards(db, event_ids, project, limit=limit + len(skip)):
        if card['id'] not in skip:
            found.setdefault(card['id'], card)
    return list(found.values())[:limit]


def same_document_cards(db, rows, limit=4):
    """Open to-dos made from the same Notion page or document as these signals (its task, its text, a comment on it). One page
    can hold several asks, so the review is asked."""
    page = lambda row: json.loads(row['metadata'] or '{}').get('file_id')  # noqa: E731 - read here: SQL can't see it on a sealed Machine
    pages = set(map(page, rows)) - {None, ''}
    if not pages:
        return []
    found = {}
    for r in db.execute(f'SELECT s.id,s.title,s.status,e.metadata FROM suggestions s,json_each(s.event_ids) j JOIN events e ON e.id=j.value '
                        f"WHERE s.status IN {todo_states.sql(CARD_OPEN)} AND (e.kind LIKE 'notion.%' OR e.kind LIKE 'docs.%') ORDER BY s.created_at DESC").fetchall():
        if page(r) in pages:
            found.setdefault(r['id'], {'id': r['id'], 'title': r['title'], 'status': r['status']})
    return list(found.values())[:limit]


def support_ask(db, card_id, rows):
    """Whether these signals or this card's evidence hold a support conversation. That is one customer's own matter: a
    project it shares with another customer's ("Customer support", the owner's company) says nothing about whose it is."""
    ask = lambda kinds: 'intercom.conversation' in kinds
    return ask({r['kind'] for r in rows}) or ask({r[0] for r in db.execute(
        'SELECT kind FROM events WHERE id IN (SELECT value FROM json_each((SELECT event_ids FROM suggestions WHERE id=?)))', (card_id,))})


def same_matter_question(alike):
    """What the review is told instead of a save: which open to-dos the new one may be, and how to say it."""
    return ('Not saved yet. These open cards share people, the project or the document with this signal: '
            + '; '.join(f"{c['id']} \"{c['title']}\" ({c['status']})" for c in alike)
            + '. If it is the same matter (the same ask, commitment or conversation, in other words), call suggest again with '
              'card_id set to that card: it gets the new evidence, title and body and comes back if it was waiting. '
              'If it is a different matter, call suggest again with separate:true.')


def same_matter_cards(db, event_ids, project=None, limit=4):
    """Open cards that may be about the same matter: they share the people a signal is directly about, or its
    project. Only the reviewer can tell by meaning, so these are asked about, never merged by themselves."""
    try:
        people = {p['id'] for p in graph.card_people(db, event_ids, limit=10)[0]}
    except (sqlite3.Error, ValueError, TypeError):
        people = set()
    found = []
    for card in db.execute(f"SELECT * FROM suggestions WHERE status IN ({','.join('?' * len(CARD_OPEN))}) ORDER BY created_at DESC LIMIT 200", CARD_OPEN):
        same_project = project and card['project'] and re.sub(r'\s+', ' ', str(project)).strip().lower() == card['project'].lower()
        shared = False
        if people and not same_project:
            try:
                shared = bool(people & {p['id'] for p in graph.card_people(db, json.loads(card['event_ids'] or '[]'), limit=10)[0]})
            except (sqlite3.Error, ValueError, TypeError):
                shared = False
        if same_project or shared:
            found.append({'id': card['id'], 'title': card['title'], 'status': card['status']})
        if len(found) >= limit:
            break
    return found


def _line_rows(rows, db=None):
    """The rows a source line is written from, the one it names first, and the meeting it names (meeting_mail.lead)."""
    # the owner's own words ("Added by you"), an update's note, and what no line can name (shown_source)
    rows = [r for r in rows if r['kind'] not in ('owner.card', 'machine.parked_fix') and shown_source(r)]
    return meeting_mail.lead(db, rows) if rows else ([], None)


def line_head(kind):
    """How a source line starts for an event of this kind (source_text): "WhatsApp", "your routine", "your Fleet"."""
    return 'your routine' if str(kind).startswith('routine.') else 'your Fleet' if kind == 'fleet.brief' else source_kind(kind)


def source_lead(rows, line, db=None):
    """The event a stored source line names, so its icon is that message's own: the row source_line leads with, when
    the line still starts with its kind's words, else the first row whose kind the line starts with (a line written
    before the evidence changed). None when no row fits, rather than another source's icon."""
    text = re.sub(r'^Source:\s*', '', str(line or ''))
    starts = lambda kind: re.match(re.escape(line_head(kind)) + r'(?: |$)', text)  # a whole word: "X" is not "Xero"
    lead, meeting = _line_rows(rows, db)
    if lead and (meeting and text.startswith('notes from ') or starts(lead[0]['kind'])):
        return lead[0]
    fits = [(len(line_head(r['kind'])), -n, r) for n, r in enumerate(lead) if starts(r['kind'])]
    return max(fits, key=lambda x: x[:2])[2] if fits else None


def source_line(rows, db=None):
    """One readable line about where a suggestion comes from, for the card. With db, a meeting's notes name the meeting
    ("notes from Board meeting Q4"), and lead over the same notes by mail (meeting_mail.lead)."""
    rows, meeting = _line_rows(rows, db)
    if not rows:
        return None
    first = rows[0]  # The reviewer's main evidence (callers keep its order).
    more = [r for r in rows[1:] if r['kind'] != 'fleet.request']  # a Fleet request's own event is the card's text, not another source
    if meeting:
        when = locale_prefs.day_text(dt.datetime.fromisoformat(first['occurred_at']).astimezone(local_tz()), lang='en')
        line = f'notes from {meeting} · {when}'
    elif first['kind'] != 'slack.message' and own_message(first):
        # The owner's own message (a "Waiting on" to-do leads with it): who it went to, by the name their messages carry
        m = first['metadata'] if isinstance(first['metadata'], dict) else json.loads(first['metadata'] or '{}')
        when = locale_prefs.day_text(dt.datetime.fromisoformat(first['occurred_at']).astimezone(local_tz()), lang='en')
        them = message_view.went_to(first['kind'], m, message_view.row_names(rows))
        line = source_kind(first['kind']) + (f' to {them}' if them else '') + f' · {when}'
    else:
        line = source_text(first)
    return 'Source: ' + line + (f' (+{len(more)} more)' if more else '')


def source_text(row):
    """What a signal is, who it is from and when ("email from Sam Lee · Mon 20 Oct"), for any kind, the owner's own
    to-do (owner.card) too."""
    when = locale_prefs.day_text(dt.datetime.fromisoformat(row['occurred_at']).astimezone(local_tz()), lang='en')
    if row['kind'] == 'owner.card':
        return f'to-do the owner added · {when}'
    m = row['metadata'] if isinstance(row['metadata'], dict) else json.loads(row['metadata'] or '{}')
    if str(row['kind']).startswith('routine.'):  # a routine's draft or its own to-do: the routine by its name, never "signal from"
        name = ' '.join(str(m.get('sender_display') or '').split())
        return ('your routine ' + name if name else 'your routine') + f' · {when}'
    if row['kind'] == 'fleet.brief':  # a team brief line (machine/fleet/brief_todos.py): "From your Fleet", never "signal from"
        return f'your Fleet · {when}'
    if row['kind'] == 'intercom.conversation':  # the customer by name, as an email shows its sender
        m = {**m, 'sender_display': m.get('sender_display') or message_view.intercom_customer(m) or m.get('from_name')}
    if row['kind'] == 'android.notification' and m.get('package_name'):  # the app by name, never its package
        m = {**m, 'app_name': android_app_shown(m['package_name'], m.get('app_name'))}
    who = (m.get('sender_display') or m.get('from') or m.get('chat_name') or m.get('app_name')
           or (('#' + m['channel_name']) if m.get('channel_name') else '') or (m.get('crm_account') or {}).get('name') or '')
    who = group_sender(re.sub(r'\s*<[^>]+>', '', str(who)).strip().strip('"')) or None
    return source_kind(row['kind']) + (f' from {who}' if who else '') + f' · {when}'


def set_chat_asks(db, suggestion_id, asks):
    """The review's asks for a to-do: up to two short things the owner may want to say in its chat, specific to it
    ("Offer Tuesday 10:00 instead"), shown as taps over the message box (todos-chat-thread.js chatSuggestions).
    Written with the to-do in the same review turn, so no model call of their own. Anything else is dropped: none
    rather than a canned line. Each update replaces them, so they never outlive what the to-do says."""
    lines = [' '.join(a.split()) for a in asks if isinstance(a, str)] if isinstance(asks, list) else []
    lines = list(dict.fromkeys(a for a in lines if 0 < len(a) <= CHAT_ASK_CHARS))[:2]
    db.execute('UPDATE suggestions SET chat_asks=? WHERE id=?', (encoded(lines) if lines else None, suggestion_id))


# Told back to the review (model-facing, like review_saves.AUTOMATED_ONLY), never shown on the dashboard
BILL_SHAPE = 'bill is {"payee", "invoice", "amount"}: who the bill is from, its invoice number and its amount, each as written'


def check_bill(value):
    """A review's bill on suggest as (the JSON to keep (family_done.bill_fields) or None, a note for the review or None).
    Read in the shapes a model sends it: as JSON text, with fields besides the three (left out), or as the three values
    in order (the prompt writes it {"payee", "invoice", "amount"}). One it can't read is no reason to refuse the to-do:
    that cost a whole new turn, and a review that gave up left the to-do unsaved. It is saved without the bill, and the
    note says so (BILL_SHAPE), so the review can add it with card_id."""
    if isinstance(value, str) and value.strip()[:1] in ('{', '['):
        try:
            value = json.loads(value)
        except ValueError:
            pass
    if isinstance(value, list) and len(value) == len(family_done.BILL_FIELDS) and all(isinstance(v, (str, int, float)) for v in value):
        value = dict(zip(family_done.BILL_FIELDS, value))
    if not value:
        return None, None
    if not isinstance(value, dict):
        return None, BILL_SHAPE
    found = {k: v for k, v in value.items() if k in family_done.BILL_FIELDS and isinstance(v, (str, int, float)) and str(v).strip()}
    if not found:  # nothing of the three: a note, unless all it gave was blank
        return None, None if all(k in family_done.BILL_FIELDS and not str(v or '').strip() for k, v in value.items()) else BILL_SHAPE
    return family_done.bill_fields(found), None


def set_bill(db, suggestion_id, bill):
    """The bill a review read for a to-do (family_done.bill_fields JSON), sealed like its text: a Family member's to-do
    for the same bill matches on it when it has no IBAN and reference (family_done.bill_key)."""
    db.execute('UPDATE suggestions SET bill=? WHERE id=?', (bill, suggestion_id))


def say_new_account(store, suggestion_id):
    """The line on a to-do whose bill names another bank account than its sender gave before (machine/search/new_account.py), first in
    its text. Read before the write starts, so it holds up nobody."""
    with store.connect() as db:
        said = new_account.line(db, suggestion_id, store.own_addresses())
        if said:
            db.execute('BEGIN IMMEDIATE')
            body = db.execute('SELECT body FROM suggestions WHERE id=?', (suggestion_id,)).fetchone()['body']
            db.execute('UPDATE suggestions SET body=? WHERE id=?', (new_account.on_top(body, said, 5000), suggestion_id))
    return said or ''


def offer_merge(db, own, other_id):
    """The review thinks the owner's card is the same as another one. Nothing merges: the card asks them."""
    other = db.execute('SELECT id,status FROM suggestions WHERE id=?', (other_id,)).fetchone()
    if not other:
        raise ValueError('card_id must be an existing card')
    offer = json.loads(own['merge_offer'] or '{}')
    if offer.get('card_id') == other_id and offer.get('kept'):
        return {'id': own['id'], 'status': own['status'], 'merge_offered': False,
                'note': 'The owner keeps these two cards apart. Fill in their card on its own (card_id ' + own['id'] + ').'}
    if other['status'] in todo_states.CLOSED:
        return {'id': own['id'], 'status': own['status'], 'merge_offered': False,
                'note': 'That card is closed. Fill in the owner\'s card on its own (card_id ' + own['id'] + ').'}
    db.execute('UPDATE suggestions SET merge_offer=? WHERE id=?', (encoded({'card_id': other_id, 'at': now()}), own['id']))
    return {'id': own['id'], 'status': own['status'], 'merge_offered': True,
            'note': 'Not merged: the owner made this card, so they are asked whether it is the same as that one. '
                    'Other signals in this call were not saved; suggest them again without the owner\'s signal.'}


def ahead_dropped(db, sid, stamp):
    """A draft ahead that came to nothing and leaves nothing to tell (open_drafts.put_back): the to-do waits as before."""
    db.execute('UPDATE suggestions SET early=0 WHERE id=?', (sid,))
    todo_moves.transition(db, sid, todo_states.PENDING, 'draft_not_ready', at=stamp)


def settle_ahead(db):
    """A prepared-ahead card whose run got stuck goes to the owner as a new to-do instead. Its blocker stays
    (preparation blocked): the to-do shows "Needs your help" with the reason and questions, and Answer or Try
    again accepts it first and carries on (_decide)."""
    for row in db.execute("SELECT s.id FROM suggestions s JOIN preparations p ON p.suggestion_id=s.id WHERE s.early=1 AND s.status='accepted' AND p.status='blocked'").fetchall():
        db.execute('UPDATE suggestions SET early=0 WHERE id=?', (row['id'],))
        todo_moves.transition(db, row['id'], todo_states.PENDING, 'ahead_stuck')
        # It goes out as the card itself, not as a reminder: also when an earlier notification exists (a card reopened by a new signal).
        db.execute("UPDATE deliveries SET reminder=0 WHERE suggestion_id=?", (row['id'],))


def rename_in(db, suggestion_id, title, reset, decision_id, source):
    """Store.rename_card inside a transaction the caller holds (a task app's new title, Store.follow_tasks)."""
    if db.execute('SELECT 1 FROM decisions WHERE id=?', (decision_id,)).fetchone():
        row = db.execute('SELECT title,title_suggested FROM suggestions WHERE id=?', (suggestion_id,)).fetchone()
        return {'id': suggestion_id, 'title': row['title'] if row else None, 'duplicate': True}
    row = db.execute('SELECT title,title_suggested FROM suggestions WHERE id=?', (suggestion_id,)).fetchone()
    if not row:
        raise ValueError('Unknown to-do')
    todo_kinds.hands_off(db, suggestion_id)
    suggested = row['title'] if row['title_suggested'] is None else row['title_suggested']
    if reset:
        new = suggested
    else:
        new = ' '.join(str(title or '').split())
        if not new:
            raise OwnerError('Give the to-do a title')
        if len(new) > TITLE_OWNER_MAX:
            raise OwnerError(f'Keep the title under {TITLE_OWNER_MAX} characters')
    kept = None if new == suggested else suggested
    if new == row['title'] and kept == row['title_suggested']:
        return {'id': suggestion_id, 'title': new, 'renamed': kept is not None, 'unchanged': True}
    db.execute('UPDATE suggestions SET title=?,title_suggested=?,title_source=? WHERE id=?', (new, kept, 'auto' if kept is None else 'user', suggestion_id))
    decision_rows.write(db, decision_id, suggestion_id, 'rename' if kept is not None else 'rename_reset', '', source, now(), who=decision_rows.AS_NAMED)
    # A card already in Telegram is edited to the new title.
    db.execute('UPDATE deliveries SET needs_edit=1 WHERE suggestion_id=? AND message_id IS NOT NULL', (suggestion_id,))
    return {'id': suggestion_id, 'title': new, 'renamed': kept is not None, **({'title_suggested': kept} if kept is not None else {})}


def file_title(name):
    """What a to-do of only files is called until something read them: its first file's name."""
    return owner_title(' '.join(re.sub(r'\.[A-Za-z0-9]{1,5}$', '', name).replace('_', ' ').split()) or name)


class CardsStore:
    """Store methods that make and change to-dos."""

    def set_chat_asks(self, db, suggestion_id, asks):
        return set_chat_asks(db, suggestion_id, asks)

    def set_bill(self, db, suggestion_id, bill):
        return set_bill(db, suggestion_id, bill)

    def code_draft(self, suggestion_id, next_action, body=None):
        """A draft plain code wrote for a to-do it just made (a refund's chase, refunds.draft): the to-do is ready with
        it, as one prepared ahead, without a run or a model. Nothing is sent: Send stays the owner's. No outcome, so no
        "Needs you" line: Review and send says it. Only while the to-do is still new (pending)."""
        with self.connect() as db:
            db.execute('BEGIN IMMEDIATE')
            row = db.execute('SELECT status,body FROM suggestions WHERE id=?', (suggestion_id,)).fetchone()
            if not row or row['status'] != todo_states.PENDING:
                return {'skipped': 'no longer new'}
            decision_rows.write(db, 'code-draft:' + suggestion_id, suggestion_id, 'prepare_ahead', '', 'assistant', now(), who=decision_rows.BY_RULE)
            todo_moves.transition(db, suggestion_id, todo_states.ACCEPTED, 'prepare_ahead')
            body = body or row['body']
        return self.prepare(suggestion_id, body, next_action=next_action)

    def step_news(self, db, suggestion_id, next_action, event_ids):
        """What a to-do's step says about itself changed, not what a press on it does (machine/app/plan_later.py)."""
        db.execute('UPDATE suggestions SET next_action=?,event_ids=? WHERE id=?', (next_actions.canonical(next_action) if next_action else None, json.dumps(event_ids), suggestion_id))
        db.execute('UPDATE deliveries SET needs_edit=1 WHERE suggestion_id=? AND message_id IS NOT NULL', (suggestion_id,))
        proposals.note(db, suggestion_id, 'feature')

    def step_moved(self, db, suggestion_id, event_ids, expires_at, dedupe_key, stamp):
        """The same to-do at another time: what it rests on, when it ends, and its key; the one it had stays its own."""
        old = db.execute('SELECT dedupe_key FROM suggestions WHERE id=?', (suggestion_id,)).fetchone()[0]
        db.execute('UPDATE suggestions SET event_ids=?,expires_at=? WHERE id=?', (json.dumps(event_ids), expires_at, suggestion_id))
        if dedupe_key != old:
            db.execute('UPDATE OR IGNORE suggestions SET dedupe_key=? WHERE id=?', (dedupe_key, suggestion_id))
            self.also_key(db, suggestion_id, old, stamp)

    def also_key(self, db, suggestion_id, dedupe_key, stamp):
        db.execute('INSERT OR IGNORE INTO suggestion_keys(dedupe_key,suggestion_id,created_at) VALUES(?,?,?)', (dedupe_key, suggestion_id, stamp))

    def code_ask(self, suggestion_id, reason, questions):
        """What plain code can't decide about a to-do it just made (an agreed day that can be two, plan_todos.py), asked on it as a
        run's own question: nothing runs, and whoever made it takes the answer. Only while the to-do is still new."""
        questions = blocker_questions(questions, strict=True)
        with self.connect() as db:
            db.execute('BEGIN IMMEDIATE')
            if db.execute(f"SELECT 1 FROM suggestions WHERE id=? AND status='{todo_states.PENDING}' AND id NOT IN (SELECT suggestion_id FROM preparations)", (suggestion_id,)).fetchone():
                db.execute("INSERT INTO preparations(suggestion_id,decision_id,job_id,status,reason,questions,created_at,updated_at) VALUES(?,?,?,'blocked',?,?,?,?)",
                           (suggestion_id, 'code-ask:' + suggestion_id, uuid.uuid4().hex, reason, encoded(questions), now(), now()))

    def suggest(self, dedupe_key, title, body, event_ids, when='now', digest_at='08:30', work=False, urgent=False, due=None, ahead=False, awaiting=None, project=None,
                card_id=None, separate=False, reopen=False, match=False, _db=None, suggestion_id=None, owner_step=None, expires_at=None, expires_what=None,
                company=None, personal=False, waiting_on=None, org=None, quiet=False, hold=False, importance=None, shape=None, private_area=None, same_answer=None, apart=()):
        """A new card, or with match (the review) the existing card about the same matter brought up to date:
        card_id names the card the reviewer judged to be the same matter, separate says it is a different one.
        waiting_on: the review's word that the owner did their part of that open card and the next step is someone
        else's (the step and who, "Sam to answer the scope question"): it waits on them (wait_on_others).
        same_answer: {card id: title} of what the same review answer saved just before (same_thread_card's taken).
        apart: open cards already found to be another ask (machine/app/same_ask.py): not asked about.
        suggestion_id: the new card's id, when the caller made its evidence first (owner_card). owner_step: the step is
        one only the owner can do (True), one The Machine can do (False), or unchanged on an update (None).
        expires_at, expires_what: the moment the card's whole point is tied to, and what it is ("the meeting with Sam");
        once it has passed the card closes by itself (expire_passed).
        company: the review's word that the matter is for another of the owner's companies than the mailbox it came in
        on (todo_areas.owner_companies): the to-do gets that company's accounts and stays there, as after a move.
        personal: the review's word that the matter is the owner's own life (family, friends, home), also on a work
        mailbox; so is evidence whose people are all from the owner's own life (own_life_evidence). The to-do is
        Personal from the start (todo_areas.personal_accounts), never a Work Fleet's.
        org: the review's word on which organization the matter is about (graph.card_org: its node id, domain or name;
        '' for none). Only the matter decides it, never who is on it; None leaves it as it was (not said).
        quiet: a new card is not sent by itself (delivery not_sent); a ping about it already went (the team brief's summary).
        hold: with ahead, its draft waits until reviews have caught up (ahead_hold.py); the card itself goes as any other.
        importance ('high', 'low') and shape ('rising', 'fading'): the review's words for its effective priority
        (machine/todos/priority.py); anything else is ordinary and steady. On an update, one left out keeps what the to-do had."""
        if _db is None:
            with self.connect() as db:
                db.execute('BEGIN IMMEDIATE')
                return self.suggest(dedupe_key, title, body, event_ids, when, digest_at, work, urgent, due, ahead, awaiting, project,
                                    card_id, separate, reopen, match, _db=db, suggestion_id=suggestion_id, owner_step=owner_step,
                                    expires_at=expires_at, expires_what=expires_what, company=company, personal=personal, waiting_on=waiting_on,
                                    org=org, quiet=quiet, hold=hold, importance=importance, shape=shape, private_area=private_area, same_answer=same_answer, apart=apart)
        importance, shape = priority.clean(importance, shape)
        if not dedupe_key or not title or not body or not event_ids:
            raise ValueError('Evidence, title, body and stable dedupe_key are required')
        if waiting_on is not None:
            waiting_on = ' '.join(str(waiting_on).split())
            if not 3 <= len(waiting_on) <= 200:
                raise ValueError('waiting_on is the step still open and who it waits on, 3 to 200 characters')
        if due is not None:
            try:
                due = dt.date.fromisoformat(str(due)[:10]).isoformat()
            except ValueError:
                raise ValueError('due must be the deadline date as YYYY-MM-DD') from None
        # a meeting briefing is only for reading and folds behind Show more: its parts and source links get more room
        if len(title) > 90 or len(body) > (meeting_prep.BODY_CHARS if meeting_prep.is_briefing(dedupe_key) else 700):
            raise OwnerError('Keep it simple: title under 90 characters; body under 700 characters, about three short sentences. Keep event IDs and internal details out of the message.')
        placed = todo_areas.company_accounts(company, getattr(self, 'accounts', None) or []) if company is not None else None
        company_said = company is not None
        with contextlib.nullcontext(_db) as db:
            if company is None and (personal is True or own_life_evidence(db, event_ids, {'title': title, 'body': body})):
                company, placed = todo_areas.PERSONAL, todo_areas.personal_accounts(getattr(self, 'accounts', None) or [])
            if org is not None:
                org = todo_org.card_org(db, org)
            existing = db.execute('SELECT * FROM suggestions WHERE dedupe_key=? OR id=(SELECT suggestion_id FROM suggestion_keys WHERE dedupe_key=?)',
                                  (dedupe_key, dedupe_key)).fetchone()
            if match:  # a review's word on a to-do that is only its own code's to write, or a new one posing as that
                todo_kinds.hands_off(db, card_id, existing and existing['id'])
                todo_kinds.own_key(dedupe_key)
            if existing and (not match or set(event_ids) <= set(json.loads(existing['event_ids'] or '[]'))
                             and not edited_news(db, existing, title, body, event_ids)):
                return {'id': existing['id'], 'status': existing['status'], 'duplicate': True}
            rows = db.execute('SELECT id,account_id,kind,occurred_at,ingested_at,title,metadata FROM events '
                              'WHERE deleted=0 AND id IN (SELECT value FROM json_each(?))', (encoded(event_ids),)).fetchall()
            if {r['id'] for r in rows} != set(event_ids):
                raise OwnerError('Every evidence event must exist and be live')
            browsing_refs.refuse(db, event_ids)
            if match and (echo := phone_previews.card_echo(db, self.accounts, rows, card_id or (existing and existing['id']))):
                card = db.execute('SELECT status,event_ids FROM suggestions WHERE id=?', (echo,)).fetchone()
                kept = json.loads(card['event_ids'])
                if new := [i for i in event_ids if i not in kept]:
                    db.execute('UPDATE suggestions SET event_ids=? WHERE id=?', (encoded(kept + new), echo))
                return {'id': echo, 'status': card['status'], 'duplicate': True}
            expiry = expiry_moment(expires_at, expires_what, sorted(rows, key=lambda r: event_ids.index(r["id"]))) \
                if expires_at is not None or expires_what is not None else None
            if all(r['kind'] == 'calendar.event' and not calendar_owned(json.loads(r['metadata'])) for r in rows):
                raise OwnerError("That meeting is on someone else's calendar that the owner can see, and they aren't on it: "
                                 'not theirs, so no card for it')
            teams = self.team_inbox(db, rows)
            if teams and len(teams) == len(rows):
                raise OwnerError(f"That mail only went to {sorted(set(teams.values()))[0]}, which the owner marked as the team's: "
                                 'others pick it up, so no card for it')
            taken = [a for a in self.intercom_assignments(db, rows).values() if isinstance(a, tuple)]
            if taken and len(taken) == len(rows):
                raise OwnerError(f"That Intercom conversation is assigned to {taken[0][1] or 'a teammate'}, not the owner: "
                                 'theirs to answer, so no card for it')
            own = owner_card_of(db, rows) if match else None
            if own is not None and card_id is not None and card_id != own['id']:
                # The owner's card is theirs to merge: the review only asks.
                return self.offer_merge(db, own, card_id)
            if own is not None and not separate and own['status'] in CARD_OPEN:
                # The owner's new to-do may be one the review already made (a promise, a mail): the review judges by
                # meaning, as for any signal, and the owner is asked (offer_merge) rather than left with two.
                alike = owner_card_alike(db, own, rows, event_ids, project)
                if alike:
                    raise ValueError(f"Not saved yet. The owner made to-do {own['id']} themselves, and these open cards share its evidence, "
                                     'thread, people or project: '
                                     + '; '.join(f"{c['id']} \"{c['title']}\" ({c['status']})" for c in alike)
                                     + '. If it is the same matter (the same ask, commitment or event, in other words), call suggest again with '
                                       'card_id set to that card: the owner is asked whether to merge the two. '
                                       'If it is a different matter, call suggest again with separate:true.')
            watch = None
            if awaiting is not None:
                promise = next((r for r in rows if r['id'] == awaiting), None)
                watch = promise and awaiting_key(dict(promise), self.owner_user_ids)
                if not watch:
                    raise ValueError('awaiting_event_id must be one of event_ids: the email, Slack, WhatsApp, Telegram or LinkedIn message where someone else made the promise')
                if when in ('now', 'digest') and not due:
                    raise OwnerError('A follow-up on someone else\'s promise needs due (their deadline) or when, so the card waits until then')
            target = None
            if own is not None:
                target = own  # the owner's own signal always fills in their card, never a second one
            elif card_id is not None and match:
                target = db.execute('SELECT * FROM suggestions WHERE id=?', (card_id,)).fetchone()
                if not target:
                    raise ValueError('card_id must be an existing card')
            elif existing:
                target = existing  # the same key with new evidence: that card again
            elif match and not separate and awaiting is None:
                target = same_thread_card(db, rows, title=title, taken=same_answer)
                if not target:
                    alike = same_matter_cards(db, event_ids, project)
                    if same_answer and thread_keys(rows):  # the same answer's other to-dos of this conversation: two asks, by other_ask
                        alike = [c for c in alike if c['id'] not in same_answer]
                    seen = {c['id'] for c in alike}  # and those from the same meeting's notes, by another way (machine/meetings/meeting_mail.py)
                    alike += [c for c in meeting_mail.same_meeting_cards(db, event_ids) if c['id'] not in seen]
                    seen = {c['id'] for c in alike}
                    alike += [c for c in same_document_cards(db, rows) if c['id'] not in seen]
                    alike = [c for c in alike if c['id'] not in apart and self.may_update(db, c['id'], event_ids, None if support_ask(db, c['id'], rows) else project)]
                    if alike:
                        raise ValueError(same_matter_question(alike))
            if waiting_on and not target:
                raise ValueError('waiting_on is for an open to-do the owner did their part of: pass its card_id. With no to-do for the matter, '
                                 'what the other person owes the owner is a promise (direction theirs), not a to-do.')
            if target:
                if match:
                    self.own_words(db, target, event_ids, title, body)
                proposals.keep(db, target['id'])  # as it read before this signal
                saved = self.update_card(db, target, dedupe_key, title, body, rows, event_ids, when, digest_at, work, urgent, due, ahead, project, reopen,
                                         waiting_on=waiting_on, hold=hold, importance=importance, shape=shape)
                proposals.note(db, target['id'], 'review' if match else 'feature')
                taken_in(db, target['id'])
                # The review places it; the owner's own choice stands. Personal only from who is on it (own_life_evidence)
                # is no judgment of the matter: the review's word on a company replaces it.
                by_people = company_said and target['area'] == todo_areas.PERSONAL and own_life_evidence(db, json.loads(target['event_ids'] or '[]'), dict(target))
                # one the owner added unplaced: only among the areas it was left open to (a task in the Work list: Work only)
                from machine.store.decisions import owner_area_open  # here: decisions reads this module
                left = target['origin'] != 'owner' or company in owner_area_open(db, target['id'])
                if company and left and (by_people or not target['area']) and not owner_placed(db, target):
                    db.execute('UPDATE suggestions SET account_ids=coalesce(?,account_ids),area=? WHERE id=?', (placed and encoded(placed), company, target['id']))
                if owner_step is not None and not saved.get('attached'):
                    db.execute('UPDATE suggestions SET owner_step=? WHERE id=?', (int(bool(owner_step)), target['id']))
                if expiry and not saved.get('attached'):
                    db.execute('UPDATE suggestions SET expires_at=?,expires_what=? WHERE id=?', (*expiry, target['id']))
                if org is not None and not saved.get('attached'):  # the review's latest word on what it is about
                    db.execute('UPDATE suggestions SET org=? WHERE id=?', (org, target['id']))
                if (importance or shape) and not saved.get('attached'):  # its latest word on how much it matters (machine/todos/priority.py)
                    db.execute('UPDATE suggestions SET importance=coalesce(?,importance),shape=coalesce(?,shape) WHERE id=?', (importance, shape, target['id']))
                return saved
            if due:
                # A deadline within three days goes out now; one that the
                # weekend hold would reach too late counts as urgent.
                today = dt.datetime.fromisoformat(now()).astimezone(local_tz()).date()
                if awaiting is not None and when in ('now', 'digest'):
                    # Someone else's deadline: check the morning after it passed.
                    when = (dt.date.fromisoformat(due) + dt.timedelta(days=1)).isoformat() + 'T' + digest_at
                elif (dt.date.fromisoformat(due) - today).days <= 3:
                    when = 'now'
            deliver_after = delivery_time(when, digest_at, work=work, urgent=urgent)
            if due and awaiting is None and deliver_after and dt.datetime.fromisoformat(deliver_after).astimezone(local_tz()).date().isoformat() > due:
                urgent = True
                deliver_after = delivery_time(when, digest_at, work=work, urgent=True)
            # Saved by a preview review: shown on the dashboard only. Never sent (not now and not
            # as a backlog after --activate) and not prepared ahead while reviews are off; a first-look card
            # its reviewer wanted prepared is, once reviews are on (prepare_first_look).
            preview = bool(active_preview(db))
            if preview:
                wanted = ahead and first_look_running(db)
                ahead, deliver_after = False, None
            held = bool(ahead and hold and not pressing(urgent, due))
            ahead = ahead and not held
            suggestion_id = suggestion_id or uuid.uuid4().hex[:16]
            db.execute('INSERT INTO suggestions(id,dedupe_key,title,body,event_ids,account_ids,created_at,deliver_after,source_line,urgent,due,owner_step) VALUES(?,?,?,?,?,?,?,?,?,?,?,?)',
                       (suggestion_id, dedupe_key[:240], title[:300], body[:5000], encoded(event_ids),
                        encoded(placed or sorted({r['account_id'] for r in rows})), now(), deliver_after, source_line(sorted([dict(r) for r in rows],key=lambda r:event_ids.index(r['id'])), db), int(urgent), due,
                        int(bool(owner_step))))
            proposals.note(db, suggestion_id, 'review' if match else 'feature')
            taken_in(db, suggestion_id)
            if expiry:
                db.execute('UPDATE suggestions SET expires_at=?,expires_what=? WHERE id=?', (*expiry, suggestion_id))
            if org is not None:
                db.execute('UPDATE suggestions SET org=? WHERE id=?', (org, suggestion_id))
            if importance or shape:
                db.execute('UPDATE suggestions SET importance=?,shape=? WHERE id=?', (importance, shape, suggestion_id))
            if company or private_area:  # an area's label does not grant access to a private source
                db.execute('UPDATE suggestions SET area=? WHERE id=?', (company or private_area, suggestion_id))
            db.execute('INSERT INTO deliveries(suggestion_id,status,updated_at) VALUES(?,?,?)',
                       (suggestion_id, 'previewed' if preview else 'not_sent' if quiet else 'queued', now()))
            if preview and wanted:
                db.execute('INSERT OR IGNORE INTO first_look_ahead(suggestion_id,created_at) VALUES(?,?)', (suggestion_id, now()))
            if held:
                ahead_hold.keep(db, suggestion_id, now())
            if watch:
                db.execute('UPDATE suggestions SET awaiting=? WHERE id=?', (encoded(watch), suggestion_id))
            if project:
                graph.label(db, event_ids, project, 'card', now())
                db.execute("UPDATE suggestions SET project=(SELECT name FROM projects WHERE name=? COLLATE NOCASE),project_by='review' WHERE id=? AND project_by IS NOT 'owner'",
                           (re.sub(r'\s+', ' ', str(project)).strip(), suggestion_id))
            graph.link_cards(db, [suggestion_id])
            if ahead:
                # Prepared ahead: the work starts now, research and drafting only, and the card
                # reaches the owner once it's ready. Sending or changing anything still waits for
                # their tap; if it can't finish, the card arrives as a normal suggestion.
                decision_id = 'ahead:' + suggestion_id
                decision_rows.write(db, decision_id, suggestion_id, 'prepare_ahead', '', 'assistant', now(), who=decision_rows.BY_MACHINE)
                db.execute('UPDATE suggestions SET early=1 WHERE id=?', (suggestion_id,))
                todo_moves.transition(db, suggestion_id, todo_states.ACCEPTED, 'prepare_ahead')
                self.queue_preparation(db, suggestion_id, decision_id)
        return {'id': suggestion_id, 'status': 'accepted' if ahead else 'pending', 'duplicate': False, 'deliver_after': deliver_after,
                **({'prepared_ahead': True} if ahead else {}), **({'preview': True} if preview else {}),
                **({'awaiting': 'The card waits; if they follow up first it closes itself.'} if watch else {})}

    @staticmethod
    def day_moved(db, card, due):
        """A review moves a to-do to another day: the time it had (given in a task app) was the old day's. On the owner's
        own card their date stays, and so does its time."""
        if due and card['origin'] != 'owner':
            db.execute('UPDATE suggestions SET due_at=NULL WHERE id=? AND due IS NOT ?', (card['id'], due))

    def wait_on_others(self, db, card, title, body, ids, accounts, evidence, due, project, event_ids, waiting_on, digest_at):
        """The review's word that the owner did their part of an open to-do and the next step is someone else's (they
        asked a question back, sent it on): nothing for the owner until that moves. It waits under Waiting on others
        (machine.cards.waits_on_others) with its deadline kept, and nothing is sent. A new message on it brings it back
        as an open to-do (update_card), and so does the time to chase them (wait_until, return_waiting), also when its
        deadline is today or past: then a to-do the owner has to snooze would only say to wait."""
        stamp, sid, own = now(), card['id'], card['origin'] == 'owner'
        deadline = (card['due'] or due) if own else (due or card['due'])
        # the card's time of day (an owner's "tomorrow 9:00") belongs to the card's own deadline only
        no_reminder = outcomes._outcome(card).get('no_reminder')
        until = None if no_reminder else wait_until(deadline, digest_at, due_at=card['due_at'] if deadline and deadline == card['due'] else None)
        timing = {'no_reminder': True} if no_reminder else {'until': until}
        self.day_moved(db, card, due)
        db.execute('UPDATE suggestions SET ' + KEEP_OWNER_TITLE + ',based_on=?,body=?,event_ids=?,account_ids=?,source_line=?,'
                   + ('due=coalesce(due,?)' if own else 'due=coalesce(?,due)') + ",outcome=?,next_action=NULL,early=0,deliver_after=NULL,"
                   'snoozed_until=NULL,resume_status=NULL,awaiting=NULL,handled_hint=NULL,undo_until=NULL,completed_from=NULL,feedback_until=NULL WHERE id=?',
                   (title[:300], title[:300], kept_based_on(card, body), body[:5000], encoded(ids), encoded(accounts), source_line(evidence, db), due,
                    encoded({'state': 'waiting', 'waiting_on': waiting_on, **timing}), sid))
        todo_moves.transition(db, sid, todo_states.PREPARED, 'waits_on_others', at=stamp)
        decision_rows.write(db, 'update:' + uuid.uuid4().hex, sid, 'update', f'Updated with a new signal. Waiting on: {waiting_on}', 'assistant', stamp, who=decision_rows.BY_MACHINE)
        db.execute("UPDATE action_jobs SET status='cancelled',updated_at=? WHERE suggestion_id=? AND status IN ('queued','blocked')", (stamp, sid))
        db.execute("UPDATE preparations SET status='cancelled',updated_at=? WHERE suggestion_id=? AND status IN ('queued','starting','running','blocked')", (stamp, sid))
        # Nothing new for the owner: no notification, and one already sent is edited to match.
        db.execute("UPDATE deliveries SET status='cancelled',reminder=0 WHERE suggestion_id=? AND status='queued'", (sid,))
        db.execute('UPDATE deliveries SET needs_edit=1 WHERE suggestion_id=? AND message_id IS NOT NULL', (sid,))
        if project:
            graph.label(db, event_ids, project, 'card', stamp)
        return {'id': sid, 'status': 'prepared', 'duplicate': False, 'updated': True, 'waiting_on': waiting_on, 'returns_at': until,
                'note': 'The existing card was updated and now waits under Waiting on others. It comes back when a new message arrives'
                        + (' without a reminder.' if no_reminder else ', or at returns_at so the owner can chase them.')}

    def may_update(self, db, card_id, event_ids, project=None):
        """Whether these messages may update this to-do: never one about someone else (whose_matter.apart)."""
        card = db.execute('SELECT * FROM suggestions WHERE id=?', (card_id,)).fetchone()
        try:
            return not whose_matter.apart(db, card, event_ids, self.config, project)
        except ValueError:  # several customers, this one among them: the review says which
            return True

    def own_words(self, db, card, event_ids, title, body):
        """Refuses new words for a to-do that are about someone else (whose_matter.words_of_another): it keeps the ones it has."""
        others = db.execute('SELECT id,title,event_ids FROM suggestions WHERE status IN (SELECT value FROM json_each(?)) ORDER BY created_at DESC LIMIT 200',
                            (json.dumps(CARD_OPEN),))
        other = whose_matter.words_of_another(db, card, event_ids, self.config, f'{title}\n{body}', others.fetchall())
        if other:
            raise ValueError(f"{review_saves.OTHERS_GUIDANCE} than the title and body, which are about to-do {other['id']}'s. These are on to-do {card['id']} "
                             f"\"{card['title']}\" already, and it stays as it is: leave both. Only when these messages change it, suggest in words about them.")

    def update_card(self, db, card, dedupe_key, title, body, rows, event_ids, when, digest_at, work, urgent, due, ahead, project, reopen, waiting_on=None, hold=False, importance=None, shape=None):
        """A new signal about a matter that already has a card. An open card gets the new evidence, title and body,
        and one that was snoozed or waiting for a reply comes back; one the owner snoozed stays there when only automated
        mail came in (keeps_snooze). A done or dismissed card only reopens when the
        reviewer says the matter needs the owner again (reopen) and a message from someone else arrived after it was
        closed, or a promise on it came due (reopen='due'); otherwise the signal is kept on it as evidence. With
        waiting_on an open card waits on someone else instead (wait_on_others)."""
        stamp, sid = now(), card['id']
        if meeting_prep.is_briefing(card['dedupe_key']):
            body = meeting_prep.with_news(card['body'], body, i18n.t)
        # The review's title; while the owner's own title holds (a rename) it waits in title_suggested for Reset.
        suggested, title = title, current_title(card, title)
        old_ids = browsing_refs.kept(db, json.loads(card['event_ids'] or '[]'))  # one kept before the rule goes; a new one is refused
        ids = [*event_ids, *[i for i in old_ids if i not in event_ids]]  # the newest evidence leads the source line
        evidence = {r['id']: dict(r) for r in db.execute('SELECT id,account_id,kind,occurred_at,metadata FROM events WHERE id IN (SELECT value FROM json_each(?))', (json.dumps(list(ids)),))}
        accounts = sorted(set(json.loads(card['account_ids'] or '[]')) | {r['account_id'] for r in rows})
        if card['area']:  # moved by the owner (move_card): it stays in that area, whatever account the new signal came in on
            accounts = json.loads(card['account_ids'] or '[]')
        db.execute('INSERT OR IGNORE INTO suggestion_keys(dedupe_key,suggestion_id,created_at) VALUES(?,?,?)', (dedupe_key[:240], sid, stamp))
        added = [i for i in event_ids if i not in old_ids]
        closed = card['status'] in todo_states.CLOSED
        own = card['origin'] == 'owner'
        # News is what reached the Machine after they made it: a calendar event's date can lie ahead and still be old context.
        if own and not any(r['kind'] != 'owner.card' and min(r['occurred_at'], r['ingested_at'] or r['occurred_at']) > card['created_at'] for r in rows):
            # The owner's own signal, or older context the review links to it: it fills in the card they made.
            # Not news, so the card stays where they put it (snoozed, done) and nothing is sent.
            return self.fill_owner_card(db, card, suggested, body, ids, accounts, [evidence[i] for i in ids if i in evidence], due, ahead and not closed, project, event_ids)
        if not own and meeting_mail.joins_quietly(db, old_ids, added):
            # The same meeting's notes again, another way (its Zoom summary after its notes mail): they join the to-do and
            # the meeting leads its source line, but it is no news, so where it is (and whether it was sent) stays.
            db.execute('UPDATE suggestions SET event_ids=?,account_ids=?,source_line=? WHERE id=?',
                       (encoded(ids), encoded(accounts), source_line([evidence[i] for i in ids if i in evidence], db), sid))
            decision_rows.write(db, 'update:' + uuid.uuid4().hex, sid, 'update', "The meeting's notes came in another way and were added", 'assistant', stamp, who=decision_rows.BY_MACHINE)
            return {'id': sid, 'status': card['status'], 'duplicate': False, 'attached': True,
                    'note': 'The same meeting\'s notes were already on this to-do another way: added as evidence, and the meeting '
                            'leads its source. Nothing new went to the owner.'}
        if not waiting_on and keeps_snooze(db, card, rows, added, when, urgent, due, importance, shape):
            # The mail is kept with it, and its words too unless a result or the owner's own text stands there: both are there when it comes back
            text = body[:5000] if card['resume_status'] == todo_states.PENDING and not own else card['body']
            db.execute('UPDATE suggestions SET event_ids=?,account_ids=?,body=? WHERE id=?', (encoded(ids), encoded(accounts), text, sid))
            decision_rows.write(db, 'update:' + uuid.uuid4().hex, sid, 'update', f'An automated mail was added while snoozed: {suggested[:150]}', 'assistant', stamp, who=decision_rows.BY_MACHINE)
            return {'id': sid, 'status': card['status'], 'duplicate': False, 'attached': True,
                    'note': 'Kept with the to-do, which stays snoozed as the owner asked: only automated mail came in, nothing that can\'t wait. '
                            'It is there when the to-do comes back.'}
        if closed and reopen is True:
            # Done stays done unless something new happened after it was closed: a message from someone else that came
            # in later. Older signals the review only now reaches, and the owner's own sent reply, are kept as evidence.
            shut = promise_closed_at(db, card) or card['created_at']
            reopen = any(r['id'] in added and min(r['occurred_at'], r['ingested_at'] or r['occurred_at']) > shut and not own_message(dict(r), self.owner_user_ids) for r in rows)
        if closed and not reopen:
            db.execute('UPDATE suggestions SET event_ids=?,account_ids=? WHERE id=?', (encoded(ids), encoded(accounts), sid))
            if added:
                decision_rows.write(db, 'update:' + uuid.uuid4().hex, sid, 'update', f'A later message was added: {title[:150]}', 'assistant', stamp, who=decision_rows.BY_MACHINE)
            return {'id': sid, 'status': card['status'], 'duplicate': False, 'attached': True,
                    'note': 'Kept on the closed card as evidence; nothing was sent to the owner. If this genuinely needs the owner again, '
                            'call suggest again with card_id and reopen:true.'}
        if waiting_on and not closed:
            return self.wait_on_others(db, card, suggested, body, ids, accounts, [evidence[i] for i in ids if i in evidence], due, project, event_ids,
                                       waiting_on, digest_at)
        if due and (dt.date.fromisoformat(due) - dt.datetime.fromisoformat(stamp).astimezone(local_tz()).date()).days <= 3:
            when = 'now'
        deliver_after = delivery_time(when, digest_at, work=work, urgent=urgent)
        if active_preview(db):
            if ahead and first_look_running(db):
                db.execute('INSERT OR IGNORE INTO first_look_ahead(suggestion_id,created_at) VALUES(?,?)', (card['id'], stamp))
            ahead, deliver_after = False, None
        preparing = card['status'] in todo_states.PREPARING
        if preparing:
            ahead = False  # a review adds evidence to a run under way without changing who asked or counting a new draft
        # Its first draft waits while reviews are far behind (ahead_hold.py); one with a run or a draft already never does
        held = bool(ahead and hold and not own and card['status'] in (todo_states.PENDING, todo_states.SNOOZED, *todo_states.CLOSED)
                    and not pressing(urgent or card['urgent'], due or card['due']) and ahead_hold.may_wait(db, sid))
        if held:
            ahead = False
            ahead_hold.keep(db, sid, stamp)
        waiting = card['status'] == 'snoozed'
        # New work on the matter: back to Outstanding as a fresh suggestion, or prepared ahead again.
        status = 'accepted' if ahead else 'pending' if waiting or closed or card['status'] in todo_states.WAITING_ON_OWNER else card['status']
        self.day_moved(db, card, due)
        # A title the owner gave (a rename) stays: the review's goes to title_suggested. On their own card, their due date stays.
        db.execute('UPDATE suggestions SET ' + KEEP_OWNER_TITLE + ',based_on=?,body=?,event_ids=?,account_ids=?,source_line=?,deliver_after=?,urgent=?,'
                   + ('due=coalesce(due,?)' if own else 'due=coalesce(?,due)') + ','
                   "early=?,outcome=CASE WHEN status=? AND coalesce(json_extract(outcome,'$.state'),'')!='still_waiting' THEN outcome ELSE NULL END,"
                   'snoozed_until=NULL,resume_status=NULL,awaiting=NULL,handled_hint=NULL,undo_until=NULL,completed_from=NULL,'
                   'feedback_until=NULL,expires_at=CASE WHEN expired_at IS NULL THEN expires_at END,expired_at=NULL WHERE id=?',
                   (suggested[:300], suggested[:300], kept_based_on(card, body), body[:5000], encoded(ids), encoded(accounts), source_line([evidence[i] for i in ids if i in evidence], db),
                    deliver_after, int(urgent or bool(card['urgent'])), due, int(bool(ahead or preparing and card['early'])), status, sid))
        todo_moves.transition(db, sid, status, 'new_signal', at=stamp)
        was = (f"Updated with a new signal{' and brought back' if waiting else ' and reopened' if closed else ''}."
               + (f" Before: {card['title'][:150]}" if title[:300] != card['title'] else ''))
        decision_rows.write(db, 'update:' + uuid.uuid4().hex, sid, 'update', was, 'assistant', stamp, who=decision_rows.BY_MACHINE)
        db.execute("UPDATE action_jobs SET status='cancelled',updated_at=? WHERE suggestion_id=? AND status IN ('queued','blocked')", (stamp, sid))
        if project:
            graph.label(db, event_ids, project, 'card', stamp)
        if ahead:
            decision_id = 'ahead:' + uuid.uuid4().hex
            decision_rows.write(db, decision_id, sid, 'prepare_ahead', '', 'assistant', stamp, who=decision_rows.BY_MACHINE)
            db.execute("UPDATE preparations SET status='cancelled',updated_at=? WHERE suggestion_id=? AND status='done'", (stamp, sid))
            self.queue_preparation(db, sid, decision_id)
        elif status == 'pending':
            db.execute("UPDATE preparations SET status='cancelled',updated_at=? WHERE suggestion_id=? AND status IN ('queued','starting','running','blocked')", (stamp, sid))
        if preparing:
            # Its run goes on with the new evidence: the shown message is edited, and the run's own notification (stuck,
            # ready) stays as it is. Queued as a new card it would never go (a card in a run goes only as a reminder) and
            # would hold back the next one (notify_again.RETURN).
            db.execute("INSERT INTO deliveries(suggestion_id,status,updated_at) VALUES(?,'queued',?) ON CONFLICT(suggestion_id) DO UPDATE SET "
                       "needs_edit=CASE WHEN message_id IS NULL THEN needs_edit ELSE 1 END,updated_at=excluded.updated_at", (sid, stamp))
        else:
            # One notification for the update, on the new suggestion's timing; the old message is edited to match.
            db.execute("INSERT INTO deliveries(suggestion_id,status,updated_at) VALUES(?,'queued',?) ON CONFLICT(suggestion_id) DO UPDATE SET "
                       "status=CASE WHEN status IN ('sending') THEN status ELSE 'queued' END,reminder=0,error=NULL,"
                       "needs_edit=CASE WHEN message_id IS NULL THEN needs_edit ELSE 1 END,updated_at=excluded.updated_at", (sid, stamp))
        return {'id': sid, 'status': status, 'duplicate': False, 'updated': True, 'deliver_after': deliver_after,
                **({'brought_back': True} if waiting else {}), **({'reopened': True} if closed else {}), **({'prepared_ahead': True} if ahead else {}),
                'note': 'The existing card was updated with this signal instead of a new card.'}

    def prepare_first_look(self, per_day, hours=24):
        """Reviews are on now: the first look's cards that its reviewer would have prepared ahead had reviews been on get
        prepared now (research and a draft, nothing sent), so the first card has its draft ready. Only while still
        untouched (pending, nothing decided by the owner), from the last `hours`, within the daily limit for preparing
        ahead (`per_day`, 0 drops them all). Returns how many."""
        since = (dt.datetime.fromisoformat(now()) - dt.timedelta(hours=hours)).isoformat()
        with self.connect() as db:
            if not db.execute('SELECT 1 FROM first_look_ahead LIMIT 1').fetchone():
                return 0
            db.execute('BEGIN IMMEDIATE')
            started = 0
            day = (dt.datetime.fromisoformat(now()) - dt.timedelta(days=1)).isoformat()
            for row in db.execute('SELECT f.suggestion_id,s.status,s.created_at FROM first_look_ahead f LEFT JOIN suggestions s ON s.id=f.suggestion_id '
                                  'ORDER BY f.created_at').fetchall():
                sid = row['suggestion_id']
                db.execute('DELETE FROM first_look_ahead WHERE suggestion_id=?', (sid,))
                touched = db.execute("SELECT 1 FROM decisions WHERE suggestion_id=? AND source!='assistant' LIMIT 1", (sid,)).fetchone()
                room = db.execute("SELECT count(*) FROM decisions WHERE choice='prepare_ahead' AND created_at>=?", (day,)).fetchone()[0] < per_day
                if row['status'] != 'pending' or touched or not room or (row['created_at'] or '') < since:
                    continue
                decision_id = 'ahead:' + uuid.uuid4().hex
                self.start_ahead(db, sid, decision_id)
                started += 1
        return started

    def start_ahead(self, db, sid, decision_id, told=False):
        """A to-do still waiting on the owner gets its draft ahead now: the decision, its state and the run's place. told:
        the message already sent about it is edited to match."""
        decision_rows.write(db, decision_id, sid, 'prepare_ahead', '', 'assistant', now(), who=decision_rows.BY_MACHINE)
        db.execute('UPDATE suggestions SET early=1 WHERE id=?', (sid,))
        todo_moves.transition(db, sid, todo_states.ACCEPTED, 'prepare_ahead')
        self.queue_preparation(db, sid, decision_id)
        if told:
            db.execute('UPDATE deliveries SET needs_edit=1 WHERE suggestion_id=? AND message_id IS NOT NULL', (sid,))

    def based_on_check(self, db, event_id):
        """Refuses a based_on that isn't a live message from someone else, before anything is saved."""
        if isinstance(event_id, bool) or not isinstance(event_id, int):
            raise ValueError('based_on is the event id of the message the draft or decision follows')
        row = db.execute('SELECT id,kind,metadata FROM events WHERE id=? AND deleted=0', (event_id,)).fetchone()
        if not row:
            raise ValueError('based_on must be a live event')
        if row['kind'] == 'owner.card' or own_message(dict(row), self.owner_user_ids):
            raise ValueError("based_on is someone else's message (a teammate's input, another thread), not the owner's own")

    def mark_based_on(self, db, suggestion_id, event_id):
        """The message from someone else that a to-do's draft or decision follows (a teammate's input in Slack, another
        thread, a project note): the review's or the preparation's based_on. It joins the to-do's evidence after its main
        source, so Read message has it too, and the to-do shows it with a link ("Based on Sam in #ops", based_on_views)."""
        self.based_on_check(db, event_id)
        card = db.execute('SELECT event_ids FROM suggestions WHERE id=?', (suggestion_id,)).fetchone()
        if not card:
            raise ValueError('Unknown suggestion')
        ids = json.loads(card['event_ids'] or '[]')
        if event_id not in ids:
            ids.append(event_id)  # after the main source, which keeps leading the source line
        rows = {r['id']: dict(r) for r in db.execute('SELECT id,account_id,kind,occurred_at,metadata FROM events WHERE id IN (SELECT value FROM json_each(?))',
                                                    (json.dumps(ids),))}
        db.execute('UPDATE suggestions SET based_on=?,event_ids=?,source_line=? WHERE id=?',
                   (event_id, encoded(ids), source_line([rows[i] for i in ids if i in rows], db), suggestion_id))
        return {'based_on': event_id}

    def set_handoff_to(self, db, suggestion_id, target):
        """The teammate the review offers the to-do to ({'fleet', 'member_id'}, checked by the caller), or None: its Hand
        off starts with them (FleetRequests.handoff_draft). Each update replaces it, so it never outlives what the to-do says."""
        db.execute('UPDATE suggestions SET handoff_to=? WHERE id=?', (json.dumps(target) if target else None, suggestion_id))

    def fill_owner_card(self, db, card, title, body, ids, accounts, evidence, due, ahead, project, event_ids):
        """The review's pass over a card the owner made: a clearer title (unless they renamed it), a body with the next
        step, people, threads and project, and a draft prepared ahead when it helps. Their words (owner_words), their
        due date and where the card is (snoozed, done) stay as they were; nothing is sent to anyone. One they gave no area
        (owner_card_area) goes where the messages the review linked to it are, when those are all in one area: that
        area's accounts, pinned there as after a move. Otherwise it keeps its accounts and the review's word places it."""
        stamp, sid = now(), card['id']
        pinned, mine = None, getattr(self, 'accounts', None) or []
        apps = {a['id'] for a in mine if a.get('service') in task_sync.SERVICES}  # a task app holds every area: no clue to one
        accounts = [i for i in accounts if i not in apps] or accounts
        from machine.store.decisions import owner_area_open  # here: decisions reads this module
        open_to = set(owner_area_open(db, sid))  # only among those it was left open to: a task in the Work list, Work only
        if open_to:
            where = {a['id']: todo_areas.area_of_account(a) for a in mine}
            linked = {where.get(e['account_id']) for e in evidence if e['kind'] != 'owner.card' and e['account_id'] not in apps}
            if len(linked) == 1 and linked <= open_to & {x['id'] for x in todo_areas.areas(mine)}:
                pinned = next(iter(linked))
                accounts = todo_areas.accounts_in(pinned, mine)
        # Done or dismissed, it keeps the title it had: Done shows what the to-do was, its status line how it ended.
        # One read from its picture stays too (picture_fill): this review may have read the to-do before that.
        retitle = KEEP_OWNER_TITLE + ',' if card['status'] not in todo_states.CLOSED and card['title_source'] != 'picture' else ''
        # Its draft stays ready under the new text: what the draft follows stays with it
        based = card['based_on'] if card['status'] == 'prepared' and card['next_action'] else kept_based_on(card, body)
        db.execute('UPDATE suggestions SET ' + retitle + 'based_on=?,body=?,event_ids=?,account_ids=?,source_line=?,due=coalesce(due,?) WHERE id=?',
                   ((title[:300], title[:300]) if retitle else ()) + (based, body[:5000], encoded(ids), encoded(accounts), source_line(evidence, db), due, sid))
        if pinned:
            db.execute('UPDATE suggestions SET area=? WHERE id=?', (pinned, sid))
        decision_rows.write(db, 'update:' + uuid.uuid4().hex, sid, 'update', f"Filled in by the review. Before: {card['title'][:150]}", 'assistant', stamp, who=decision_rows.BY_MACHINE)
        if project:
            graph.label(db, event_ids, project, 'card', stamp)
            db.execute("UPDATE suggestions SET project=coalesce(project,(SELECT name FROM projects WHERE name=? COLLATE NOCASE)),project_by=coalesce(project_by,'review') WHERE id=? AND project_by IS NOT 'owner'",
                       (re.sub(r'\s+', ' ', str(project)).strip(), sid))
        ahead = bool(ahead) and card['status'] == 'pending' and not active_preview(db)
        if ahead:
            decision_id = 'ahead:' + uuid.uuid4().hex
            decision_rows.write(db, decision_id, sid, 'prepare_ahead', '', 'assistant', stamp, who=decision_rows.BY_MACHINE)
            db.execute('UPDATE suggestions SET early=1 WHERE id=?', (sid,))
            todo_moves.transition(db, sid, todo_states.ACCEPTED, 'prepare_ahead', at=stamp)
            self.queue_preparation(db, sid, decision_id)
            # Ready, it reaches the owner like any card prepared ahead.
            db.execute("UPDATE deliveries SET status='queued',updated_at=? WHERE suggestion_id=? AND status='not_sent'", (stamp, sid))
        db.execute('UPDATE deliveries SET needs_edit=1 WHERE suggestion_id=? AND message_id IS NOT NULL', (sid,))
        return {'id': sid, 'status': 'accepted' if ahead else card['status'], 'duplicate': False, 'updated': True, 'owner_card': True,
                **({'prepared_ahead': True} if ahead else {}),
                'note': 'The owner made this card; it is filled in. Their own words stay on it.'}

    def offer_merge(self, db, own, other_id):
        return offer_merge(db, own, other_id)

    def reviewed_event(self, account_id, source_id, kind, title, body, meta):
        """An event this Machine made itself (a time another Machine proposed, machine/app/meet.py), marked reviewed so no
        review or preparation reads it by itself. The same source id is the same event. Returns its id."""
        stamp = now()
        with self.connect() as db:
            db.execute('INSERT OR IGNORE INTO events(account_id,source_id,kind,occurred_at,title,body,metadata,deleted,content_hash,version,analyzed_version,ingested_at,'
                       'side,side_by) VALUES(?,?,?,?,?,?,?,0,?,1,1,?,?,?)',
                       (account_id, source_id, kind, stamp, title, body, json.dumps(meta), hashlib.sha256((title + body).encode()).hexdigest(), stamp,
                        *row_sides.event(db, account_id)))
            return db.execute('SELECT id FROM events WHERE account_id=? AND source_id=?', (account_id, source_id)).fetchone()[0]

    def cleanup_grow(self, suggestion_id, event_id, title, body, meta, kind='routine.cleanup', notify=False):
        """A routine's open to-do with more items (machine.app.mail_cleanup.cleanup_todos, machine.app.secondhand.secondhand_todo): its
        title, text and evidence (an event of this kind) brought up to date in place, and where it is stays. Quiet, as
        a cleanup is; notify: delivered again, its message edited and a notification, as a new result is (Second-hand
        finds: a good listing goes fast). False when it was closed meanwhile."""
        with self.connect() as db:
            db.execute('BEGIN IMMEDIATE')
            changed = db.execute("UPDATE suggestions SET " + KEEP_OWNER_TITLE + f",body=? WHERE id=? AND status NOT IN {todo_states.sql(todo_states.CLOSED)}",
                                 (title[:300], title[:300], body[:5000], suggestion_id)).rowcount
            if changed:
                # not a version: The Machine's own record of a to-do, rewritten with it; a new version number would send it to review
                db.execute("UPDATE events SET title=?,body=?,metadata=? WHERE id=? AND kind=?",
                           (title, body, json.dumps(meta), event_id, kind))
            if changed and notify:
                db.execute("UPDATE deliveries SET status='queued',reminder=1,error=NULL,needs_edit=CASE WHEN message_id IS NULL THEN needs_edit ELSE 1 END,"
                           "updated_at=? WHERE suggestion_id=? AND "+notify_again.AGAIN, (now(), suggestion_id))
            return bool(changed)

    @staticmethod
    def briefing_rewrite(db, suggestion_id, body):
        """A meeting briefing written again in a newer format (meeting_prep.stale), in the caller's transaction: only its
        text; title, sources, status and time stay. A sent copy is edited. Quiet: where it is stays."""
        db.execute('UPDATE suggestions SET body=? WHERE id=?', (body[:meeting_prep.BODY_CHARS], suggestion_id))
        db.execute('UPDATE deliveries SET needs_edit=1 WHERE suggestion_id=? AND message_id IS NOT NULL', (suggestion_id,))

    def brief_reword(self, suggestion_id, title, body):
        """A team brief's open to-do in the words its line has now (machine/fleet/brief_todos.py): its title (unless the owner
        wrote one), text and Fleet evidence, so the chat on it reads the same. Quiet: where it is stays. False when it
        was closed meanwhile."""
        with self.connect() as db:
            db.execute('BEGIN IMMEDIATE')
            row = db.execute(f"SELECT event_ids FROM suggestions WHERE id=? AND status NOT IN {todo_states.sql(todo_states.CLOSED)}", (suggestion_id,)).fetchone()
            if not row:
                return False
            db.execute("UPDATE suggestions SET " + KEEP_OWNER_TITLE + ",body=? WHERE id=?", (title[:300], title[:300], body[:5000], suggestion_id))
            ids = [int(i) for i in json.loads(row['event_ids'] or '[]')]
            if ids:
                # not a version: The Machine's own brief, rewritten with its to-do
                db.execute(f"UPDATE events SET title=?,body=? WHERE kind='fleet.brief' AND id IN ({','.join('?' * len(ids))})", (title, body, *ids))
            return True

    def attach_flagged_task(self, row, then, side=None):
        """Tie a flagged task to an open to-do for its Outlook thread, adding the task as evidence. A closed one stays
        closed: the open task gets a to-do of its own. side: the task is in The Machine's own Work or Personal list
        (machine/todos/task_sync.py), so only a to-do on that side takes it; one on the other side leaves it a to-do of its own."""
        with self.connect() as db:
            db.execute('BEGIN IMMEDIATE')
            card = same_thread_card(db, [row])
            if not card or card['status'] not in todo_states.OPEN:
                return False
            if side and (todo_areas.current(card['account_ids'], getattr(self, 'accounts', None) or [], card['area'])
                         == todo_areas.PERSONAL) != (side == 'personal'):
                return False
            then(db, card['id'])
            ids = json.loads(card['event_ids'] or '[]')
            if row['id'] not in ids:
                db.execute('UPDATE suggestions SET event_ids=? WHERE id=?', (encoded([*ids, row['id']]), card['id']))
            return True

    def owner_card(self, text, account_id, work=False, due=None, about=(), attach=(), project=None, files=None, due_at=None, area_open=False,
                   file_texts=None, accepted=False, via=None, title_kept=False, then=None, placed=None, suggestion_id=None, picture=None, called=None):
        """A card the owner makes themselves (New card on the dashboard). It goes through suggest() like every card, with
        their words as its first evidence: a signal of kind owner.card, left for the next review to fill in. Nothing is
        sent: the card is already on their screen (delivery not_sent) and its buttons need their tap as on any card.
        files: (draft key, file ids) the form uploaded (machine/chat_files.py), kept with the to-do and given to its runs.
        area_open: the owner's area ids when they gave none and nothing on it points to one (owner_card_area): the review
        places it by what it is about (company or personal), or the message it follows up on does (fill_owner_card).
        With files, the words may be empty (a PDF shared from the phone): the first file's name is its title until the
        review fills it in from file_texts ({file id: text}, chat_files.texts), kept sealed with the event's metadata.
        accepted: the owner's step is already written (an invite from a person's page, App.person_invite_draft): no
        review reads their words, and the to-do takes its draft at once (Store.prepare). via: 'siri', 'android', 'slack', 'telegram' or 'chat'
        when the owner said it to Siri, the Android app's assistant (machine/app/siri.py) or a bot (machine/bot, machine/app/telegram_chat.py), kept with their words. title_kept: their
        words are a title they gave elsewhere (a task of theirs in a task app): it stays, the review's waits behind it.
        then(db, id): run in the same transaction once the to-do is saved (tying it to that task, task_sync.link).
        placed: (account ids, area) it is pinned to, as a move is: a task app's own account (its evidence) never
        decides its area (machine/todos/task_sync.py). suggestion_id: the id it takes (16 hex characters), else a new one.
        picture: (title, text) read from a picture on it (machine/ai/picture_todo.py), its title and text when the words are empty.
        called: (title, text) for words that were said in a chat (machine/app/about_todo.py): those stay as they are in owner_words."""
        words = '\n'.join(' '.join(line.split()) for line in str(text or '').strip().splitlines()).strip()
        words = re.sub(r'\n{3,}', '\n\n', words)
        if not words and not (files and files[1]):
            raise OwnerError('Say what needs doing')
        if len(words) > OWNER_WORDS_MAX:
            raise OwnerError(f'Keep it under {OWNER_WORDS_MAX} characters')
        title = owner_title(words) if words else None
        if suggestion_id is not None and not re.fullmatch(r'[0-9a-f]{16}', str(suggestion_id)):
            raise ValueError('suggestion_id is 16 hex characters')
        stamp, sid = now(), suggestion_id or uuid.uuid4().hex[:16]
        meta = {'from_me': True, 'sender_display': 'You', 'card_id': sid, 'origin': 'owner', **({'about': list(about)} if about else {}),
                **({'area_open': [str(x) for x in area_open][:8]} if area_open else {}), **({'via': via} if via in ('siri', 'android', 'slack', 'telegram', 'chat') else {})}
        with self.connect() as db:
            db.execute('BEGIN IMMEDIATE')
            body = body_after_title(title, words) or words  # what follows the title; the same words when there is nothing more (shown as none)
            if called and words:
                title, body = owner_title(called[0]), called[1] or words
            if title is None:  # only files: the first one's name as its title and their names as its text, until the review reads them
                names = [r['name'] for r in (db.execute('SELECT name FROM chat_files WHERE id=? AND suggestion_id=?', (str(i), files[0])).fetchone()
                                             for i in files[1][:chat_files.MAX_FILES]) if r]
                if not names:
                    raise OwnerError('A file is gone. Add it again.')
                title, body = picture or (file_title(names[0]), ', '.join(names))
            cursor = db.execute('INSERT INTO events(account_id,source_id,kind,occurred_at,title,body,metadata,deleted,content_hash,version,analyzed_version,ingested_at,'
                                "side,side_by) VALUES(?,?,'owner.card',?,?,?,?,0,?,1,?,?,?,?)",
                                (account_id, 'owner:' + sid, stamp, title, words, json.dumps(meta), hashlib.sha256((words or title).encode()).hexdigest(), int(accepted), stamp,
                                 *row_sides.event(db, account_id)))
            owner_card_people(db, cursor.lastrowid, about, stamp)
            saved = self.suggest('owner:' + sid, title, clamp(body, 699), [cursor.lastrowid, *[i for i in attach if i != cursor.lastrowid]], when='now',
                                 work=work, due=due, project=project, _db=db, suggestion_id=sid)
            kept = chat_files.adopt(db, files[0], sid, files[1]) if files else []
            if kept:  # the review knows the to-do has them and what they say (its runs get the files themselves)
                read = file_texts or {}
                # not a version: the files of the to-do made a line above, in the same transaction
                db.execute('UPDATE events SET metadata=? WHERE id=?', (json.dumps({**meta, 'files': [
                    {'name': f['name'], 'type': f['type'], **({'text': read[f['id']]} if read.get(f['id']) else {})} for f in kept]}), cursor.lastrowid))
            db.execute('UPDATE suggestions SET origin=?,owner_words=?,deliver_after=NULL,due_at=? WHERE id=?', ('owner', words, due_at, sid))
            if picture and not words:
                db.execute("UPDATE suggestions SET title_source='picture' WHERE id=?", (sid,))
            if title_kept:
                db.execute("UPDATE suggestions SET title_source='user' WHERE id=?", (sid,))
            if placed and placed[0]:
                db.execute('UPDATE suggestions SET account_ids=?,area=? WHERE id=?', (encoded(list(placed[0])), placed[1], sid))
            db.execute("UPDATE deliveries SET status='not_sent',updated_at=? WHERE suggestion_id=?", (stamp, sid))
            if then:
                then(db, sid)
            if accepted:
                todo_moves.transition(db, sid, todo_states.ACCEPTED, 'owner_do_it', only=todo_states.PENDING, at=stamp)
        return {'id': sid, 'status': saved['status'], 'title': title, 'event_id': cursor.lastrowid, **({'files': kept} if kept else {})}

    def picture_fill(self, suggestion_id, file_id, title, body, due, text):
        """A picture on a to-do the owner added was read after they added it (machine/app/picture_reads.py). One without words
        of theirs and not renamed gets the title it says, also when a review named it after the file meanwhile, and the review
        leaves that title be (title_source 'picture', fill_owner_card). Its text only while it is still the file's name, a day
        only where there is none, and nothing once a result stands. The review that hasn't read the to-do yet gets the text
        with the file. Whether the title changed."""
        with self.connect() as db:
            db.execute('BEGIN IMMEDIATE')
            row = db.execute("SELECT * FROM suggestions WHERE id=? AND origin='owner'", (suggestion_id,)).fetchone()
            file = db.execute('SELECT name FROM chat_files WHERE id=? AND suggestion_id=?', (file_id, suggestion_id)).fetchone()
            if not row or not file or row['status'] in todo_states.CLOSED:
                return False
            event = db.execute("SELECT id,metadata FROM events WHERE kind='owner.card' AND source_id=? AND version>coalesce(analyzed_version,0)",
                               ('owner:' + suggestion_id,)).fetchone()
            if event:
                meta = json.loads(event['metadata'] or '{}')
                for f in meta.get('files') or ():
                    if f.get('name') == file['name'] and not f.get('text'):
                        f['text'] = text
                        break
                # not a version: what a picture on the owner's own new to-do says, before any review read it
                db.execute('UPDATE events SET metadata=? WHERE id=?', (json.dumps(meta), event['id']))
            fits = not row['owner_words'] and row['title_source'] != 'user' and row['status'] not in todo_states.WITH_RESULT
            if fits:
                names = ', '.join(r['name'] for r in db.execute('SELECT name FROM chat_files WHERE suggestion_id=?', (suggestion_id,)))
                same = sorted((row['body'] or '').split(', ')) == sorted(names.split(', '))  # no review wrote its text yet
                db.execute("UPDATE suggestions SET title=?,title_source='picture',body=?,due=coalesce(due,?) WHERE id=?",
                           (title, body if same else row['body'], due, suggestion_id))
                db.execute('UPDATE deliveries SET needs_edit=1 WHERE suggestion_id=? AND message_id IS NOT NULL', (suggestion_id,))
            return fits

    def take_back_owner_card(self, suggestion_id, minutes):
        """Undo of an add: a to-do the owner just made (owner_card) goes as if it was never added, while it is still
        new: open, nothing done on it but The Machine's own updates (a review filling it in), within `minutes`. The
        to-do, its owner.card words, those updates and every row the registry ties to them go (deletion_reach.gone): no
        Not needed, no history line, nothing any learning reads. A copy a task app already has stays tied until that
        app's next pass closes it there (task_sync.to_push). False when it is gone already; OwnerError when it is
        too late."""
        with self.connect() as db:
            db.execute('BEGIN IMMEDIATE')
            row = db.execute('SELECT status,origin,created_at,event_ids FROM suggestions WHERE id=?', (suggestion_id,)).fetchone()
            if not row:
                return False
            late = dt.datetime.fromisoformat(now()) - dt.datetime.fromisoformat(row['created_at']) > dt.timedelta(minutes=minutes)
            if (row['origin'] != 'owner' or row['status'] != todo_states.PENDING or late or db.execute(
                    "SELECT 1 FROM decisions WHERE suggestion_id=? AND (choice!='update' OR surface IS NOT ?) LIMIT 1",
                    (suggestion_id, decision_rows.AUTOMATIC)).fetchone()):
                raise OwnerError(i18n.t('Too late to undo. Mark it done instead.'))
            words = [r[0] for r in db.execute("SELECT e.id FROM events e JOIN json_each(?) j ON j.value=e.id WHERE e.kind='owner.card' AND e.source_id=?",
                                              (row['event_ids'] or '[]', 'owner:' + suggestion_id))]
            updates = [r[0] for r in db.execute('SELECT id FROM decisions WHERE suggestion_id=?', (suggestion_id,))]
            copies = task_sync.made_copies(db, suggestion_id)
            deletion_reach.gone(db, 'decision', updates)
            deletion_reach.gone(db, 'todo', [suggestion_id])
            deletion_reach.gone(db, 'message', words)
            task_sync.keep_copies(db, copies)  # tied until their app's next pass closes them there (to_push), then their ties end
            db.execute('DELETE FROM decisions WHERE suggestion_id=?', (suggestion_id,))
            db.execute('DELETE FROM suggestions WHERE id=?', (suggestion_id,))
            db.executemany('DELETE FROM events WHERE id=?', [(i,) for i in words])  # its earlier readings follow by trigger
        return True

    def report_seen(self, ids):
        """The owner saw what their confirmed steps did (Just done, Got it): those to-dos stay only in Done."""
        ids = [str(i) for i in (ids if isinstance(ids, list) else []) if re.fullmatch(r'[A-Za-z0-9_-]{1,64}', str(i))][:100]
        if not ids:
            raise OwnerError('Which to-dos did you see?')
        with self.connect() as db:
            seen = db.execute('UPDATE suggestions SET done_report=NULL WHERE done_report IS NOT NULL AND id IN ('
                              + ','.join('?' * len(ids)) + ')', ids).rowcount
        return {'seen': seen}

    def rename_card(self, suggestion_id, title=None, reset=False, decision_id=None, source='dashboard'):
        """The owner's own title for a card, kept in `title` (so every surface shows it) while the generated one waits in
        title_suggested; reviews and preparations update that one, never theirs. reset goes back to the suggested title."""
        if not re.fullmatch(r'[A-Za-z0-9_.:-]{1,200}', str(decision_id or '')):
            raise OwnerError('Renames come from the owner’s controls')
        with self.connect() as db:
            db.execute('BEGIN IMMEDIATE')
            return rename_in(db, suggestion_id, title, reset, decision_id, source)

    def move_card(self, suggestion_id, area=None, decision_id=None, source='dashboard', undo=None, pinned_only=False, check=None, then=None):
        """The owner moves a to-do to another of their areas (machine/todo_areas.py): Personal to Work at their company, or back.
        Its accounts become that area's, so what it may read and send from, its Work or Personal label, timing, sharing
        and handoffs all follow; the messages it came from stay where they are. undo: the decision id of the move to take
        back (its toast's Undo), which puts its accounts back as they were. A to-do whose run stopped to ask for this
        very move (preparation move_to) carries on by itself, as one does after its sign-in; any other stuck one keeps
        Try again. pinned_only: a task moved between The Machine's Work and Personal lists (task_side_move) with nothing
        connected on that side: Personal or Work pinned on the accounts it has. Returns {'id', 'area', 'label', 'line',
        'decision_id', 'resumed'}. check(db) and then(db, out): a connected AI's own checks and Undo line, in the move's
        transaction (machine.app.ai_access.ai_tool_move_todo)."""
        if not re.fullmatch(r'[A-Za-z0-9_.:-]{1,200}', str(decision_id or '')):
            raise OwnerError('Moves come from the owner’s controls')
        accounts = getattr(self, 'accounts', None) or []
        companies = sum(a['id'] != todo_areas.PERSONAL for a in todo_areas.areas(accounts))
        resume = False
        with self.connect() as db:
            db.execute('BEGIN IMMEDIATE')
            row = db.execute('SELECT s.id,s.status,s.account_ids,s.area,p.status prep,p.error,p.move_to FROM suggestions s '
                             'LEFT JOIN preparations p ON p.suggestion_id=s.id WHERE s.id=?', (suggestion_id,)).fetchone()
            if not row:
                raise ValueError('Unknown to-do')
            if check:
                check(db)
            done = db.execute('SELECT area FROM card_moves WHERE decision_id=?', (decision_id,)).fetchone()
            if done:  # the same tap again
                return {'id': suggestion_id, 'area': done['area'], 'label': todo_areas.label(done['area'], companies, accounts), 'duplicate': True}
            if row['status'] in todo_states.CLOSED:
                raise OwnerError('Reopen it first')
            if undo is not None:
                last = db.execute('SELECT * FROM card_moves WHERE suggestion_id=? AND undone_at IS NULL ORDER BY created_at DESC,rowid DESC LIMIT 1',
                                  (suggestion_id,)).fetchone()
                if not last or last['decision_id'] != undo:
                    raise OwnerError('That move can’t be undone any more')
                ids, pinned = json.loads(last['accounts_before']), last['area_before']
                area = todo_areas.current(ids, accounts, pinned) or todo_areas.PERSONAL
                db.execute('UPDATE card_moves SET undone_at=? WHERE decision_id=?', (now(), undo))
            elif pinned_only:  # nothing connected on that side: pinned there on the accounts it has
                if area not in (todo_areas.PERSONAL, todo_areas.WORK):
                    raise OwnerError('Pick one of your areas')
                ids, pinned = json.loads(row['account_ids'] or '[]'), area
            else:
                from machine.store.decisions import owner_area_open  # here: decisions reads this module
                # one still to be placed is in no area yet: the one it starts in can be picked too
                area = todo_areas.check(area, [] if owner_area_open(db, suggestion_id) else row['account_ids'], accounts, row['area'])
                from machine.sources.coding_chats import ACCOUNT_IDS
                private = ACCOUNT_IDS.intersection(json.loads(row['account_ids'] or '[]'))
                ids, pinned = sorted(private) if private else todo_areas.accounts_in(area, accounts), area
                # a task app holds every area (machine/todos/task_sync.py): it never joins one by its setting
                ids = [i for i in ids if not any(a['id'] == i and a.get('service') in task_sync.SERVICES for a in accounts)] or ids
                if not ids:
                    raise OwnerError('Pick one of your areas')
                resume = (row['prep'] == 'blocked' and not row['error'] and row['move_to'] == area
                          and row['status'] in todo_states.RUN_CAN_ASK)  # pending: a prepared-ahead run's blocker
            db.execute('INSERT INTO card_moves(decision_id,suggestion_id,area,accounts_before,area_before,created_at) VALUES(?,?,?,?,?,?)',
                       (decision_id, suggestion_id, area, row['account_ids'] or '[]', row['area'], now()))
            if undo is not None:  # an undo is no move of its own to undo later
                db.execute('UPDATE card_moves SET undone_at=created_at WHERE decision_id=?', (decision_id,))
            db.execute('UPDATE suggestions SET account_ids=?,area=? WHERE id=?', (encoded(ids), pinned, suggestion_id))
            decision_rows.write(db, decision_id, suggestion_id, 'move_undo' if undo is not None else 'move', '', source, now(), who=decision_rows.AS_NAMED)
            # Its Telegram card shows the other area's text rules (Careful hides card text on a lock screen for Work)
            db.execute('UPDATE deliveries SET needs_edit=1 WHERE suggestion_id=? AND message_id IS NOT NULL', (suggestion_id,))
            line = todo_areas.moved_line(area, companies, accounts)
            out = {'id': suggestion_id, 'area': area, 'label': todo_areas.label(area, companies, accounts), 'decision_id': decision_id,
                   'line': i18n.t(*line) if isinstance(line, tuple) else i18n.t(line), 'resumed': False}
            if then:
                then(db, out)
        if resume:
            try:
                self.decide(suggestion_id, 'retry', '', 'moved:' + decision_id, 'moved')  # no Try again line: they tapped the move
                out['resumed'] = True
            except ValueError as error:
                LOG.info('move resume skipped suggestion=%s error=%s', suggestion_id, error)
        return out

    def use_sources(self, suggestion_id, decision_id, source='dashboard'):
        """The owner's tap on "Use this email for this to-do": the messages its stuck run asked for (preparation_blocked
        use_event_ids) become its sources, so the run reads them like the ones it came from, and it carries on by itself.
        Only those messages: its accounts and area stay as they are. Returns {'id', 'line', 'resumed'}."""
        if not re.fullmatch(r'[A-Za-z0-9_.:-]{1,200}', str(decision_id or '')):
            raise OwnerError('This comes from the owner’s controls')
        with self.connect() as db:
            db.execute('BEGIN IMMEDIATE')
            done = db.execute('SELECT event_ids,mail FROM card_uses WHERE decision_id=?', (decision_id,)).fetchone()
            if done:  # the same tap again
                return {'id': suggestion_id, 'line': i18n.t(use_line(len(json.loads(done['event_ids'])), bool(done['mail']))), 'duplicate': True}
            row = db.execute('SELECT s.status,s.event_ids,p.status prep,p.error,p.use_events FROM suggestions s '
                             'LEFT JOIN preparations p ON p.suggestion_id=s.id WHERE s.id=?', (suggestion_id,)).fetchone()
            if not row:
                raise ValueError('Unknown to-do')
            asked = json.loads(row['use_events'] or '[]') if row['prep'] == 'blocked' and not row['error'] else []
            if not asked or row['status'] not in todo_states.RUN_CAN_ASK:  # pending: a prepared-ahead run's blocker
                raise OwnerError('Nothing is waiting for that on this to-do')
            live = browsing_refs.kept(db, [r['id'] for r in db.execute('SELECT id FROM events WHERE deleted=0 AND id IN (SELECT value FROM json_each(?))', (json.dumps(list(asked)),))])
            if not live:
                raise OwnerError('Those messages are gone')
            view = use_view(db, encoded(live))
            ids = json.loads(row['event_ids'] or '[]')
            db.execute('UPDATE suggestions SET event_ids=? WHERE id=?', (encoded(ids + [i for i in asked if i in live and i not in ids]), suggestion_id))
            db.execute('INSERT INTO card_uses(decision_id,suggestion_id,event_ids,mail,created_at) VALUES(?,?,?,?,?)',
                       (decision_id, suggestion_id, encoded(live), int(view['mail']), now()))
            decision_rows.write(db, decision_id, suggestion_id, 'use_sources', '', source, now(), who=decision_rows.AS_NAMED)
        out = {'id': suggestion_id, 'line': i18n.t(use_line(view['n'], view['mail'])), 'resumed': False}
        try:
            self.decide(suggestion_id, 'retry', '', 'used:' + decision_id, 'used')  # no Try again line: they tapped Use
            out['resumed'] = True
        except ValueError as error:
            LOG.info('use resume skipped suggestion=%s error=%s', suggestion_id, error)
        return out

    def merge_answer(self, suggestion_id, merge, decision_id, source='dashboard'):
        """The owner's answer to "Looks like the same as X. Merge?" on their card. Merge folds their card into X, which
        keeps its own work (a draft, a run) and takes on their words, their title if they gave one, and the evidence.
        Keep both stops the question for that pair."""
        if not re.fullmatch(r'[A-Za-z0-9_.:-]{1,200}', str(decision_id or '')):
            raise OwnerError('Merges come from the owner’s controls')
        stamp = now()
        with self.connect() as db:
            db.execute('BEGIN IMMEDIATE')
            own = db.execute('SELECT * FROM suggestions WHERE id=?', (suggestion_id,)).fetchone()
            offer = json.loads((own['merge_offer'] if own else None) or '{}')
            if not own or not offer.get('card_id') or offer.get('kept'):
                raise OwnerError('There is nothing to merge on this to-do')
            if db.execute('SELECT 1 FROM decisions WHERE id=?', (decision_id,)).fetchone():
                return {'id': suggestion_id, 'duplicate': True}
            other = db.execute('SELECT * FROM suggestions WHERE id=?', (offer['card_id'],)).fetchone()
            todo_kinds.hands_off(db, suggestion_id, other and other['id'])
            if not merge or not other or other['status'] in todo_states.CLOSED:
                db.execute('UPDATE suggestions SET merge_offer=? WHERE id=?', (encoded({**offer, 'kept': True}), suggestion_id))
                decision_rows.write(db, decision_id, suggestion_id, 'keep_both', '', source, stamp, who=decision_rows.AS_NAMED)
                return {'id': suggestion_id, 'merged': False}
            ids = json.loads(other['event_ids'] or '[]')
            ids += [i for i in json.loads(own['event_ids'] or '[]') if i not in ids]
            accounts = sorted(set(json.loads(other['account_ids'] or '[]')) | set(json.loads(own['account_ids'] or '[]')))
            words = '\n\n'.join(w for w in (other['owner_words'], own['owner_words']) if w)
            renamed = own['title_suggested'] is not None and other['title_suggested'] is None
            db.execute('UPDATE suggestions SET event_ids=?,account_ids=?,origin=?,owner_words=?,due_at=CASE WHEN ? IS NULL THEN due_at ELSE ? END,due=coalesce(?,due),project=coalesce(project,?) WHERE id=?',
                       (encoded(ids), encoded(accounts), 'owner', words or None, own['due'], own['due_at'], own['due'], own['project'], other['id']))
            if renamed:
                db.execute("UPDATE suggestions SET title_suggested=title,title=?,title_source='user' WHERE id=?", (own['title'], other['id']))
            db.execute('INSERT OR IGNORE INTO suggestion_keys(dedupe_key,suggestion_id,created_at) VALUES(?,?,?)', (own['dedupe_key'], other['id'], stamp))
            for event in db.execute("SELECT e.id,e.metadata FROM events e JOIN json_each(?) j ON j.value=e.id WHERE e.kind='owner.card'", (own['event_ids'],)).fetchall():
                meta = json.loads(event['metadata'])
                if meta.get('card_id') == own['id']:
                    # not a version: only which to-do the owner's words belong to, after a merge
                    db.execute('UPDATE events SET metadata=? WHERE id=?', (json.dumps({**meta, 'card_id': other['id']}), event['id']))
            chat_files.move(db, own['id'], other['id'])  # the files the owner made their to-do with
            from machine.fleet import requests as fleet_asks  # here: it reads the Store's modules itself
            fleet_asks.card_merged(db, own['id'], other['id'])  # a teammate's handoff follows it
            task_sync.merged(db, own['id'], other['id'], at=stamp)  # done in Todoist then closes the one that stays
            db.execute('UPDATE suggestions SET closed_from=status,merge_offer=NULL WHERE id=?', (own['id'],))
            todo_moves.transition(db, own['id'], todo_states.REJECTED, 'merged', at=stamp)
            decision_rows.write(db, decision_id, own['id'], 'merge', '', source, stamp, who=decision_rows.AS_NAMED)
            db.execute("UPDATE preparations SET status='cancelled',updated_at=? WHERE suggestion_id=? AND status!='done'", (stamp, own['id']))
            db.execute("UPDATE action_jobs SET status='cancelled',updated_at=? WHERE suggestion_id=? AND status IN ('queued','blocked')", (stamp, own['id']))
            db.execute("UPDATE deliveries SET status='cancelled',updated_at=? WHERE suggestion_id=? AND status IN ('queued','not_sent')", (stamp, own['id']))
            db.execute('UPDATE deliveries SET needs_edit=1 WHERE suggestion_id IN (?,?) AND message_id IS NOT NULL', (own['id'], other['id']))
        if own['owner_words'] and other['status'] in todo_states.TAKEN_ON:
            # Work on X already started (a draft, a run): what the owner added is their note on it, so the draft takes it in
            self.decide(other['id'], 'other', own['owner_words'], decision_id + ':note', source)
        return {'id': other['id'], 'merged': True, 'from': own['id']}

    def ahead_room(self, per_day, urgent=False, due=None, _db=None, event_ids=(), why='cap', part=None):
        """Room to prepare one more to-do ahead today (ahead_budget.py): all of per_day for pressing work (urgent, or
        due within PRESSING_DAYS), for other work a part by how often the owner uses drafts ahead of its kind of signal
        and whether a person asked them directly. event_ids: the to-do's signals. _db: a caller's open transaction, so
        drafts it started and hasn't committed yet count. why: what set per_day (App.ahead_per_day). A refusal leaves
        one log line with the counts and that reason. part: its ahead_part, read before the caller took the write lock."""
        with contextlib.nullcontext(_db) if _db is not None else self.connect() as db:
            urgent_, share, asked = part or self.ahead_part(db, urgent, due, event_ids)
            cap = ahead_budget.cap(per_day, urgent_, share, asked)
            # Drafts that wait (ahead_hold.py) have their place already: a long catch-up never promises more than a day's
            # On Included AI drafts ahead and follow-ups share the month's room for drafts (App.included_per_day): all count
            started = self.ahead_started(db, follow_ups=why == 'included_budget') + ahead_hold.kept(db)
            if started < cap:
                return True
            LOG.info('draft ahead refused reason=%s started=%s cap=%s per_day=%s pressing=%s asked=%s share=%s', why, started, cap,
                     per_day, int(urgent_), int(asked), 'new' if share is None else round(100 * share))
            return False

    def ahead_part(self, db, urgent, due, event_ids):
        """(pressing, how often the owner uses drafts of its kind, whether a person asked): what ahead_room gives a to-do its part by."""
        rows = [] if pressing(urgent, due) else ahead_budget.evidence(db, event_ids)
        return pressing(urgent, due), ahead_budget.share(db, rows[0]['kind']) if rows else None, bool(rows) and ahead_budget.asked(self, db, rows)

    def ahead_started(self, db, follow_ups=False):
        """Drafts ahead started in 24 hours. Automated follow-ups count apart (follow_ups.PER_DAY): they never use up
        the room for other to-dos, unless follow_ups (on Included AI, where both share its month's room)."""
        since = (dt.datetime.fromisoformat(now()) - dt.timedelta(days=1)).isoformat()
        if follow_ups:
            return ahead_budget.drafts_since(db, since)
        return db.execute("SELECT count(*) FROM decisions WHERE choice='prepare_ahead' AND created_at>=? "
                          'AND suggestion_id NOT IN (SELECT suggestion_id FROM follow_up_cards)', (since,)).fetchone()[0]

    def ahead_started_room(self, db, cap, taken=0, follow_ups=False):
        """Whether fewer than cap drafts ahead were started in 24 hours."""
        return self.ahead_started(db, follow_ups=follow_ups) + taken < cap

    def settle_ahead(self, db):
        return settle_ahead(db)

    @staticmethod
    def _awaiting_rows(db, delegated, sid=None):
        if delegated:
            sql = (f"SELECT id,awaiting,done_when FROM suggestions s WHERE status IN {todo_states.sql(todo_states.SNOOZED, todo_states.PREPARED)} "
                   "AND awaiting IS NOT NULL AND json_extract(awaiting,'$.delegated')=1")
        else:
            sql = ("SELECT s.id,s.awaiting FROM suggestions s JOIN deliveries d ON d.suggestion_id=s.id WHERE s.awaiting IS NOT NULL "
                   f"AND d.message_id IS NULL AND d.status='queued' AND s.status IN {todo_states.sql(todo_states.OPEN_NOT_SNOOZED)}")
        return db.execute(sql + (' AND s.id=?' if sid is not None else ''), (sid,) if sid is not None else ())

    def awaiting_due(self, db, delegated, sid=None, after=0):
        due = []
        for row in self._awaiting_rows(db, delegated, sid).fetchall():
            answer = awaiting_answer(db, json.loads(row['awaiting']), self.owner_user_ids, after=after)
            if answer:
                due.append((row['id'], row['awaiting'], answer['id']))
        return due

    def _awaiting_rechecked(self, db, delegated, due):
        for sid, awaiting, event_id in due:
            row = self._awaiting_rows(db, delegated, sid).fetchone()
            if not row or row['awaiting'] != awaiting:
                continue
            watch = json.loads(awaiting)
            answer = awaiting_answer(db, watch, self.owner_user_ids, event_id)
            if answer:
                yield row, watch, answer

    def settle_awaiting(self, db, due=None):
        """Cancel a reply's queued nudge, or close the to-do if the reply was its result."""
        nudges = self.awaiting_due(db, False) if due is None else due[0]
        for row, watch, answer in self._awaiting_rechecked(db, False, nudges):
            stamp = now()
            if watch.get('promise'):
                # Their promise's to-do: a reply is no sign it was kept. The nudge waits no longer, the to-do stays open
                # with its done when, and the review that reads the reply closes it (looks_handled) when it delivers.
                db.execute('UPDATE suggestions SET awaiting=? WHERE id=?', (encoded({**watch, 'since': answer['occurred_at']}), row['id']))
                decision_rows.write(db, f"{WROTE_AGAIN_PREFIX}{row['id']}:{answer['id']}", row['id'], 'update', '', 'assistant', stamp, who=decision_rows.BY_RULE, ignore=True)
                db.execute("UPDATE deliveries SET status='cancelled',reminder=0,updated_at=? WHERE suggestion_id=? AND message_id IS NULL AND status='queued'", (stamp, row['id']))
                continue
            db.execute('UPDATE suggestions SET early=0 WHERE id=?', (row['id'],))
            todo_moves.transition(db, row['id'], todo_states.COMPLETED, 'they_wrote_again', at=stamp)
            decision_rows.write(db, 'followed-up:' + row['id'], row['id'], 'complete', f"They followed up: {answer['title'][:150]} (signal {answer['id']})", 'assistant', stamp, who=decision_rows.BY_RULE)
            db.execute("UPDATE deliveries SET status='cancelled',reminder=0,updated_at=? WHERE suggestion_id=?", (stamp, row['id']))
            db.execute("UPDATE preparations SET status='cancelled',updated_at=? WHERE suggestion_id=? AND status IN ('queued','starting','running','blocked')", (stamp, row['id']))
        # A task handed to someone closes when they answer; their answer is reviewed as a reply to
        # this card, so anything left for the owner gets a new card.
        # With a done when (outcomes.py) their answer isn't the result: it waits for that instead.
        handoffs = self.awaiting_due(db, True) if due is None else due[1]
        for row, watch, answer in self._awaiting_rechecked(db, True, handoffs):
            # The outcome handler also uses the current to-do's result and evidence.
            if row['done_when']:
                row = db.execute('SELECT * FROM suggestions WHERE id=?', (row['id'],)).fetchone()
            stamp = now()
            if row['done_when']:
                outcomes.handoff_reply(db, row, watch, answer, stamp)
                continue
            db.execute("UPDATE suggestions SET completed_from='prepared',snoozed_until=NULL,resume_status=NULL,awaiting=? WHERE id=?",
                       (encoded({**watch, 'answered': answer['title'][:150]}), row['id']))
            todo_moves.transition(db, row['id'], todo_states.COMPLETED, 'delegate_answered', at=stamp)
            decision_rows.write(db, 'answered:' + row['id'], row['id'], 'complete', f"{watch['name']} replied: {answer['title'][:150]} (signal {answer['id']})", 'assistant', stamp, who=decision_rows.BY_RULE)
            db.execute("UPDATE deliveries SET reminder=0,needs_edit=1,updated_at=? WHERE suggestion_id=?", (stamp, row['id']))
            db.execute("UPDATE deliveries SET status='cancelled' WHERE suggestion_id=? AND status='queued'", (row['id'],))
