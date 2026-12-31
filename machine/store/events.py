"""The Store's events (refactor PR 14): the messages and signals each source commits (commit_page, keep_found), the
Android feed, tombstones, reading events back (events, meeting, calendar and its links) and each source's sync
checkpoints. A mixin of Store (assistant.py), like App's mixins; StoreCore (core.py) opens the database and seals
what is written here. Moved out of assistant.py as is."""
import collections
import contextlib
import datetime as dt
import hashlib
import html
import itertools
import json
import os
import re
import sqlite3
import time
import urllib.request
import uuid

from machine.people import bounces
from machine import error_feed
from machine.search import embeddings
from machine.graph import core as graph
from machine.config import LOG
from machine.sources import browser_history, chat_names, doc_shared, whatsapp_hd
from machine import quotes, table_names, telegram_cache, write_turns
from machine.sources.android import ANDROID_APP_NAMES, android_app_name, android_app_shown, android_text_shown, chat_lines, own_bot_chat, settle_left
from machine.sources.calendar import (
    all_day_span,
    calendar_edit_times,
    calendar_guests,
    calendar_keys,
    calendar_owned,
    calendar_owner_name,
    calendar_room,
    calendar_rooms,
    event_files,
    room_name,
)
from machine.sources.exclusions import (CONNECTED_APPS, CONNECTED_APPS_VERSION, connected_app, connected_apps, default_exclusions,
                                        excluded_by_rules, first_rule, healthy as connections_healthy, routine_rules)
from machine.sources.gmail import machine_notice
from machine.sources import phone_chats
from machine.sources.phone_calls import KIND as CALL_KIND
from machine.sources.slack import slack_named, slack_raw_title
from machine.store import coverage_spans, event_versions, history as history_store, list_refs, mail_spacing, row_sides, said_days, sent_echo, thread_rows
from machine import kinds as event_kinds, reactions
from machine.runs import quotes_left
from machine.text import encoded, in_order, same_text, storable
from machine.meetings import meeting_notes
from machine import message_seal
from machine.search import newest, passages
from machine.sources.reading import NOT_SET_UP, OWNER_STOPS, signin_ended, transient
from timeutil import local_tz, now
from machine.sources import verified_sender
from machine.owner_error import OwnerError


def once_without(db, event_ids, label):
    """Of these events, the ones with an earlier reading (event_versions) whose labels lacked this label: a mail that
    was not in spam when it came in, and is now (mail_cleanup's proof of the owner's own move). Labels only, kept in the
    clear: no reading's words leave the store."""
    ids = [e for e in event_ids if isinstance(e, int)][:500]
    if not ids:
        return set()
    return {r[0] for r in db.execute(f"SELECT DISTINCT event_id FROM event_versions WHERE event_id IN ({','.join('?' * len(ids))}) "
                                     "AND state IN ('kept','text_cleared') AND instr(coalesce(json_extract(metadata,'$.labels'),''),?)=0",
                                     (*ids, json.dumps(label)))}


def once_with(db, event_ids, label):
    """Of these events, the ones with an earlier reading whose labels had this label: a mail that was in spam and isn't now
    (machine/routines/spam_auto.py's proof that the owner took it out). Labels only, as once_without."""
    return {r[0] for r in db.execute("SELECT DISTINCT event_id FROM event_versions WHERE event_id IN (SELECT value FROM json_each(?)) "
                                     "AND state IN ('kept','text_cleared') AND instr(coalesce(json_extract(metadata,'$.labels'),''),?)>0",
                                     (json.dumps([e for e in event_ids if isinstance(e, int)]), json.dumps(label)))}


def message_check(db, config, area=None, *, owner=None, few=False, own=None):
    """Today's rules for a stored message, as a check: row (or a reading merged over it) -> why its words may not be
    shown, or None. An account that left this Machine, an exclusion rule of today (machine/sources/exclusions.py),
    someone deleted permanently (graph.from_forgotten), a thread kept private or judged sensitive or on an Only you
    board or project (knowledge.held). A check that cannot run hides."""
    from machine.knowledge import core as knowledge  # machine/knowledge/core.py reads the store's modules
    config = config if isinstance(config, dict) else {}
    accounts = {a['id']: a for a in config.get('accounts') or [] if isinstance(a, dict) and a.get('id')}
    rules = {i: routine_rules((a.get('exclude') or []) + default_exclusions(config, a))[0] for i, a in accounts.items()}
    gone = None
    broken = False
    try:
        if graph.anyone_forgotten(db):
            gone, owner = graph.forgotten(db), owner if owner is not None else graph.Owner(config, db)
    except sqlite3.Error:
        broken = True
    is_held = knowledge.held_check(db, area, few, own)  # loads the private threads and Only you messages once for every row
    failed = []

    def check(row):
        meta = row['metadata'] if isinstance(row['metadata'], dict) else _meta(row['metadata'])
        if row['account_id'] not in accounts:
            return 'Its account is no longer on this Machine.'
        if rules[row['account_id']] and excluded_by_rules(rules[row['account_id']], {'title': row['title'], 'body': row['body'], 'metadata': meta}):
            return 'An exclusion rule covers it.'
        if broken or (gone and graph.from_forgotten(row['kind'], meta, owner, gone)):
            return 'It is from someone deleted permanently.'
        try:
            private = failed or is_held({'id': row['id'], 'kind': row['kind'], 'account_id': row['account_id'], 'metadata': meta})
        except (sqlite3.Error, ValueError):
            failed.append(True)  # a load that cannot run hides, and is not tried again for each row
            private = True
        if private:
            return 'It is kept private.'
        return None
    return check


def start_check(db, config, area, suggestion_id):
    """message_check for the few messages (and files on them) a to-do's start may list by itself (related_area), however
    they were found. A to-do of the owner alone lists what is kept from others too, as they can read it anyway. One a
    teammate or the family gave, got or reviews (shared_graph/private.py with_fleet) lists nothing kept private, sensitive or Only you,
    and nothing with someone the owner always keeps private. Never the other area's, either way."""
    from machine.shared_graph import private as shared_graph_private  # noqa: PLC0415
    if not shared_graph_private.with_fleet(db, suggestion_id):
        row = db.execute('SELECT account_ids FROM suggestions WHERE id=?', (suggestion_id,)).fetchone()
        return message_check(db, config, area, few=True, own=set(json.loads(row['account_ids'] or '[]')) if row else set())
    check, kept = message_check(db, config, area, few=True), shared_graph_private.kept_by_hand(db, {a['id'] for a in config.get('accounts') or [] if a.get('id')})
    return lambda row: check(row) or ('Someone on it is kept private.' if kept(row) else None)


def _meta(value):
    try:
        found = json.loads(value) if isinstance(value, str) and value else {}
    except ValueError:
        return {}
    return found if isinstance(found, dict) else {}


RENAMED_AT_ONCE = 200  # messages in one write (rename_chat)
OF_CHAT = ("SELECT id,title,metadata,occurred_at FROM events WHERE json_extract(metadata,'$.chat_id')=? AND occurred_at>=? "
           'AND (occurred_at>? OR id>?) AND +account_id=? AND +kind IN (SELECT value FROM json_each(?)) ORDER BY occurred_at,id LIMIT ?')
THREAD_KEYS = ('thread_id', 'channel_id', 'chat_id', 'conversation_id')  # message_seal.PLAIN_METADATA: matched in SQL
# conversation_ids' queries: by key, side, and whether the conversation is short enough to find by its key (thread_rows.plus)
_AROUND_SIDES = {'before': (' AND (occurred_at<? OR (occurred_at=? AND id<?))', 'DESC'), 'after': (' AND (occurred_at>? OR (occurred_at=? AND id>?))', 'ASC'), None: ('', 'DESC')}
_AROUND_SQL = {(key, side, short): f"SELECT id FROM events WHERE {plus}account_id=? AND {plus}kind=? AND deleted=0 AND json_extract(metadata,'$.{key}')=? "
               f'AND occurred_at BETWEEN ? AND ?{beside} ORDER BY occurred_at {order},id {order} LIMIT ?'
               for key in THREAD_KEYS for side, (beside, order) in _AROUND_SIDES.items() for short, plus in ((True, '+'), (False, ''))}


def conversation_ids(db, row, start, end, limit, side=None):
    """The ids of stored messages on row's account and kind with the same conversation key (the first of THREAD_KEYS
    its metadata has: a mail thread, a chat, a Slack channel) from start to end, at most limit, nearest row first.
    side 'before' or 'after': only those before or after row (by time, then id); None: all of them, newest first.
    [] when row has no such key. Never a deleted one. A key match only: what is one thread within it (graph.thread_key)
    and what may be shown (message_check) the caller decides on the rows it reads."""
    meta = row['metadata'] if isinstance(row['metadata'], dict) else _meta(row['metadata'])
    plain = next((k for k in THREAD_KEYS if meta.get(k)), None)
    if not plain:
        return []
    side = side if side in _AROUND_SIDES else None
    at = (row['occurred_at'], row['occurred_at'], row['id']) if side else ()
    sql = _AROUND_SQL[plain, side, thread_rows.short(db, plain, str(meta[plain]))]
    return [r[0] for r in db.execute(sql, (row['account_id'], row['kind'], str(meta[plain]), start, end, *at, int(limit)))]


ON_DAYS = ("SELECT id FROM events WHERE kind='calendar.event' AND deleted=0 AND +account_id IN (SELECT value FROM json_each(:accounts)) AND occurred_at>=:back AND occurred_at<:after "
           "AND (occurred_at>=:since OR json_extract(metadata,'$.end_at') IS NULL OR CAST(json_extract(metadata,'$.end_at') AS TEXT)>:since) ORDER BY occurred_at,id LIMIT 200")


def on_days(db, accounts, first, last):
    """The ids of the calendar's events on these days (YYYY-MM-DD), soonest first, by the meetings' own index: also one that began up to
    CALENDAR_RUNNING_DAYS before them and still runs, or doesn't say until when."""
    back = (dt.date.fromisoformat(first) - dt.timedelta(days=CALENDAR_RUNNING_DAYS)).isoformat()
    after = (dt.date.fromisoformat(last) + dt.timedelta(days=1)).isoformat()
    return [r[0] for r in db.execute(ON_DAYS, {'accounts': json.dumps(list(accounts)), 'back': back, 'since': first, 'after': after})]


WITHHELD = {'title': None, 'body': None, 'metadata': '{}'}


def readings(db, event_ids, config):
    """{event id: every reading of that message the Machine still has, oldest first, the current one last}, holding
    only what may be shown today; a message that is gone is not in it. A reading that a deletion at the source
    cleared, that an exclusion rule of today covers, that is from someone deleted permanently, from an account that
    left or kept private keeps its version and times only, with 'withheld': why. Every earlier reading of a deleted
    message is withheld; its current one keeps what the row keeps (its title), never its text. Many messages in one
    call load today's rules once."""
    ids = sorted({int(i) for i in event_ids or () if str(i).lstrip('-').isdigit()})
    versions = bool(db.execute("SELECT 1 FROM sqlite_master WHERE type='table' AND name='event_versions'").fetchone())
    check, out = message_check(db, config), {}
    for i in range(0, len(ids), 500):
        part = ids[i:i + 500]
        for row in db.execute(f"SELECT * FROM events WHERE id IN ({','.join('?' * len(part))})", part).fetchall():
            out[row['id']] = _readings_of(db, row, versions, check)
    return out


def _readings_of(db, row, versions, check):
    if versions:
        found = event_versions.readings(db, row['id'])
    else:
        found = [{**{k: row[k] for k in ('version', 'kind', 'occurred_at', 'title', 'body', 'metadata', 'deleted')}, 'seen_at': row['ingested_at'],
                  'replaced_at': None, 'state': 'kept', 'dropped': 0, 'current': True}]
    out = []
    for x in found:
        why = check({**dict(row), **{k: v for k, v in x.items() if k in ('kind', 'title', 'body', 'metadata')}})
        if not why and row['deleted']:
            why = None if x['current'] else 'Deleted at its source, so what its earlier readings said went with it.'
            x = {**x, 'body': None} if x['current'] else x
        if not why and x['state'] == 'text_cleared':  # canceled at its source: its title and time stay
            x = {**x, 'body': None}
        elif not why and x['state'] not in ('kept', 'gap'):
            why = 'Cleared at its source.'
        out.append({**x, **WITHHELD, 'withheld': why} if why else {**x, 'withheld': None})
    return out


def first_seen(row):
    """When The Machine first had this message, None when that is not provable. A time only, never words."""
    return event_versions.first_seen(row)


# Mail a run's search finds (Store.keep_found) that is this close to, or newer than, the account's last sync is left for
# the review: a mail's own date can be a little older than when it arrived.
FOUND_NEWS_SLACK = dt.timedelta(hours=1)
# What connectors/intercom.py handled_facts keeps on a conversation: who on the team closed or answered it, and when the
# customer last wrote (Store.close_handled_intercom)
INTERCOM_FACTS = ('team_closed', 'team_reply', 'customer_at', 'delivered_as')


def intercom_seen(old, metadata, stamp):
    """`metadata` with `seen` on its team_closed and team_reply: when the Machine first had that close or reply. A reply
    sent before a to-do was made but read in after it (the sync hadn't come round yet) is one the review that made it
    never saw (Store.close_handled_intercom). The same one again keeps its stamp; one kept before stamps existed gets
    none (it may well have been seen)."""
    try:
        old = json.loads(old) if isinstance(old, str) else old
    except ValueError:
        old = None
    old = old if isinstance(old, dict) else None
    out = dict(metadata)
    for key in ('team_closed', 'team_reply'):
        fact = out.get(key)
        if not isinstance(fact, dict):
            continue
        before = old.get(key) if old else None
        if isinstance(before, dict) and (before.get('at'), before.get('admin_id')) == (fact.get('at'), fact.get('admin_id')):
            out[key] = {**fact, 'seen': before['seen']} if before.get('seen') else {k: v for k, v in fact.items() if k != 'seen'}
        else:
            out[key] = {**fact, 'seen': stamp}
    return out


MAIL_KINDS = event_kinds.of(timeline='email')
HTML_BODY_REREADS = event_kinds.of(flag='body_spacing_reread')
ANDROID_KINDS = event_kinds.of(service='android')  # the phone's notifications and calls (connected_app_repeats)
# What collecting a mail says about how its text was read, not what the mail is
READ_AS = ('truncated', 'quoted_history_chars', 'quoted_history_shortened', 'unreadable', verified_sender.KEY, doc_shared.DOCUMENTS)


def todos_follow(db, twins):
    """The to-dos made from a message that is another one now point at that one. twins: {its id: the other's}."""
    held = list_refs.holding(db, 'suggestions', 'event_ids', twins)  # the to-dos holding one, by its side table
    cards = (db.execute('SELECT id,event_ids FROM suggestions ORDER BY rowid') if held is None else
             db.execute('SELECT id,event_ids FROM suggestions WHERE rowid IN (SELECT value FROM json_each(?)) ORDER BY rowid', (json.dumps([h[0] for h in held]),)))
    for row in cards.fetchall():
        try:
            ids = json.loads(row['event_ids'] or '[]')
        except ValueError:
            continue
        if isinstance(ids, list) and any(i in twins for i in ids):
            kept = list(dict.fromkeys(twins.get(i, i) for i in ids))
            db.execute('UPDATE suggestions SET event_ids=? WHERE id=?', (json.dumps(kept), row['id']))


SEND_LEFT = ('queued', 'blocked', 'paused', 'sending', 'uncertain')  # an approved send that did not settle yet


def _through(action, new, kept):
    import next_actions
    if not isinstance(action, dict) or action.get('account_id') != new:
        return action
    moved = {k: v for k, v in action.items() if k != 'revision'} | {'account_id': kept}
    return {**moved, 'revision': hashlib.sha256(next_actions.canonical(moved).encode()).hexdigest()[:12]}


def drafts_follow(db, cards, new, kept):
    """What waits for the owner's Send through `new` waits through `kept`: the same words, to the same place."""
    import next_actions
    from machine.store import proposals
    for card in cards:
        row = db.execute('SELECT next_action FROM suggestions WHERE id=?', (card,)).fetchone()
        try:
            action = json.loads(row[0]) if row and row[0] else None
        except ValueError:
            continue
        if not isinstance(action, dict):
            continue
        moved = _through(action, new, kept)
        if isinstance(action.get('actions'), list):
            moved = {**moved, 'actions': [_through(a, new, kept) for a in action['actions']]}
        if moved != action:
            db.execute('UPDATE suggestions SET next_action=? WHERE id=?', (next_actions.canonical(moved), card))
            proposals.note(db, card, 'system')


def off_todos(db, event_ids, account):
    """Messages of a connection whose data goes (machine/connection_data.py) leave the to-dos that rest on something else too, and
    the connection leaves such a to-do with its last one. Returns those to-dos."""
    from machine.store.cards import source_line  # the cards module reads the store's events
    gone = set(event_ids)
    found = list_refs.holding(db, 'suggestions', 'event_ids', [*gone, *map(str, gone)]) or []
    for (_, sid) in found:
        row = db.execute('SELECT event_ids,account_ids FROM suggestions WHERE id=?', (sid,)).fetchone()
        kept = [i for i in json.loads(row['event_ids'] or '[]') if str(i) not in {str(g) for g in gone}]
        rows = {r['id']: r for r in db.execute('SELECT id,account_id,kind,occurred_at,metadata FROM events WHERE id IN '
                                               '(SELECT value FROM json_each(?))', (json.dumps(kept),))}
        accounts = json.loads(row['account_ids'] or '[]')
        if account not in {r['account_id'] for r in rows.values()}:
            accounts = [a for a in accounts if a != account]
        db.execute('UPDATE suggestions SET event_ids=?,account_ids=?,source_line=? WHERE id=?',
                   (json.dumps(kept), json.dumps(accounts), source_line([rows[i] for i in kept if i in rows], db), sid))
    return [sid for (_, sid) in found]


def notice_off_todos(db, event_id, account):
    """A phone notification found to be The Machine's own notice (gmail.machine_notice) leaves the evidence of the
    to-dos it was on before, where other evidence stays: a to-do is about what that evidence says, and the bot's chat
    on the phone keeps changing to other notices. Its account goes from the to-do with it, unless the owner moved
    the to-do (area) or another of its messages came in on it."""
    found = list_refs.holding(db, 'suggestions', 'event_ids', [event_id])  # by its side table; None: every to-do
    query = 'SELECT id,event_ids,account_ids,area FROM suggestions'
    rows_of = (db.execute(query) if found is None else
               db.execute(query + ' WHERE rowid IN (SELECT value FROM json_each(?))', (json.dumps([r[0] for r in found]),)))
    for row in rows_of.fetchall():
        ids = json.loads(row['event_ids'] or '[]')
        kept = [i for i in ids if i != event_id]
        if len(kept) == len(ids) or not kept:
            continue
        from machine.store.cards import source_line  # the cards module reads the store's events
        rows = {r['id']: r for r in db.execute('SELECT id,account_id,kind,occurred_at,metadata FROM events WHERE id IN '
                                               '(SELECT value FROM json_each(?))', (json.dumps(kept),))}
        accounts = json.loads(row['account_ids'] or '[]')
        if not row['area'] and account not in {r['account_id'] for r in rows.values()}:
            accounts = [a for a in accounts if a != account]
        db.execute('UPDATE suggestions SET event_ids=?,account_ids=?,source_line=? WHERE id=?',
                   (json.dumps(kept), json.dumps(accounts), source_line([rows[i] for i in kept if i in rows], db), row['id']))


def mail_digest_event(event):
    if event['kind'] != 'gmail.message':
        return event
    # These are kept alongside a message, never a new version of one already read.
    return {**event, 'metadata': {k: v for k, v in event['metadata'].items()
                                  if k not in (verified_sender.KEY, 'unreadable', doc_shared.DOCUMENTS) and not (k == 'attachments' and not v)}}


def reread(old, event):
    """Whether a stored mail (a row) is this same mail, only its text split differently: by a later version of the code
    that tells a reply from what it quotes (machine/mail_quotes.py). It stays as stored: no new version, no second
    review. One whose text did change (a draft, a body that was incomplete) is a change."""
    if event.get('deleted') or old['deleted'] or 'DRAFT' in (event['metadata'].get('labels') or ()):
        return False
    try:
        before = json.loads(old['metadata'])
    except ValueError:
        return False
    plain = lambda meta: encoded({k: v for k, v in meta.items() if k not in READ_AS and not (k == 'attachments' and not v)})
    return old['title'] == event['title'] and old['occurred_at'] == event['occurred_at'] and plain(before) == plain(event['metadata']) and same_text(old['body'], event.get('body'))


def body_spacing_changed(old, event):
    """A connector fetched the same event and only its text spacing changed. Check what went into the old hash too."""
    before, after = old['body'], event['body']
    if before == after:
        return False
    a, b = before.split(), after.split()
    # Salesflare's HTML text copy could glue a quote to the last word of the signature.
    same = a == b or event['kind'] == 'salesflare.email' and ''.join(a) == ''.join(b)
    return same and old['content_hash'] == hashlib.sha256(encoded({**event, 'body': before}).encode()).hexdigest()


def hashed_with_updated(old, event, digest_event):
    """Whether a stored calendar event is this same one, its hash made when the provider's "updated" stamp still counted
    (before 2026-12-21): the hash of what came in now, with the stamp it was stored with, is the one it has."""
    if event['kind'] != 'calendar.event' or 'updated' not in event['metadata']:
        return False
    metadata = {**digest_event['metadata'], 'updated': json.loads(old['metadata']).get('updated')}
    return old['content_hash'] == hashlib.sha256(encoded({**digest_event, 'metadata': metadata}).encode()).hexdigest()


def own_answer_added(old, event, digest_event):
    """Whether a stored calendar event is this same one, kept before the owner's own answer was read from Outlook (ms_graph
    _own_answer: its organizer has no `self` yet): without that answer, what came in now has the hash it has."""
    if event['kind'] != 'calendar.event' or event['deleted']:
        return False
    now_, before = digest_event['metadata'], json.loads(old['metadata'])
    if 'self' not in (now_.get('organizer') or {}) or 'self' in (before.get('organizer') or {}):
        return False
    was = next((a for a in before.get('attendees') or [] if a.get('self')), None)
    guests = [{**a, 'responseStatus': was.get('responseStatus')} if a.get('self') else a
              for a in now_.get('attendees') or [] if was or not a.get('self')]
    body = event['body']
    if len(guests) < len(now_['attendees']):  # the owner's own line was added, so also to the last line of the text
        head, _, _ = body.rpartition('Participants: ')
        body = head + 'Participants: ' + ', '.join(a.get('email', a.get('displayName', '')) for a in guests) if guests else head.rstrip('\n')
    metadata = {**now_, 'organizer': {k: v for k, v in now_['organizer'].items() if k != 'self'}, 'attendees': guests}
    return old['content_hash'] == hashlib.sha256(encoded({**digest_event, 'body': body, 'metadata': metadata}).encode()).hexdigest()


def found_news_line(last_success):
    """From when found mail counts as news: the last sync less FOUND_NEWS_SLACK, None when the account never synced."""
    try:
        return dt.datetime.fromisoformat(str(last_success).replace('Z', '+00:00')) - FOUND_NEWS_SLACK if last_success else None
    except ValueError:
        return None


def came_after(occurred_at, line):
    if line is None or not occurred_at:
        return False
    try:
        when = dt.datetime.fromisoformat(str(occurred_at).replace('Z', '+00:00'))
        return (when if when.tzinfo else when.replace(tzinfo=dt.timezone.utc)) >= (line if line.tzinfo else line.replace(tzinfo=dt.timezone.utc))
    except ValueError:
        return False


# Failures in a row before a transient sync failure (a rate limit, the service's own 5xx, the network) goes into the
# error reports: each waits its Retry-After or the poll interval, so this is an hour or more of not reading.
CALENDAR_RUNNING_DAYS = 35  # how far back the Calendar looks for a meeting or trip still running into the days shown
TRANSIENT_REPORT_AFTER = 20


# A signal deferred this many times at the same version is set aside: still pending
# and searchable, but no longer offered in review batches until new content arrives.
SET_ASIDE_AFTER = 2


# One heartbeat may claim this many signals, in a single begin_analysis call if it likes.
RUN_SIGNAL_BUDGET = 120


def record_sync_activity(db, account, status, signals=None, error=None, retry_at=None):
    # Source-page receipts share their content/checkpoint transaction. Keep
    # a small redacted history, independent of a transient current error.
    stamp = now()
    db.execute('INSERT INTO sync_activity VALUES(?,?,?,?,?,?,?)',
               (uuid.uuid4().hex,account,stamp,status,signals,error,retry_at))


def signed_in_again(db, account_ids):
    """A reconnect that worked: these accounts' sign-in errors end now, and their sync reads at once (no wait for
    the retry). Without it the setup page kept "Sign in to Google again" until the next sync round."""
    for account in account_ids:
        db.execute('UPDATE checkpoints SET error=NULL,error_at=NULL,failures=0,retry_at=NULL WHERE account_id=? AND error IS NOT NULL', (account,))


def tombstone(db, account, source_id):
    """The stored signal as deleted at its source, its text cleared ('gone': event_versions.gone_kind), or None when it
    was never kept. A canceled meeting is made from it too, with its status: that is a change, not a deletion."""
    row = db.execute('SELECT * FROM events WHERE account_id=? AND source_id=?', (account, source_id)).fetchone()
    if not row:
        return None
    return {'account_id': account, 'source_id': source_id, 'kind': row['kind'],
            'occurred_at': row['occurred_at'], 'title': row['title'], 'body': '',
            'metadata': json.loads(row['metadata']), 'deleted': True, 'gone': 'deleted'}


def forget_copied(db, kinds, accounts):
    """In a copy of the database for an export (moving._without_browsing): these kinds' events, and every event of
    these accounts, go, with every row tied to them (an event_id) or to the accounts (an account_id). False when the
    copy has no events table to take them from."""
    tables = [r[0] for r in db.execute("SELECT name FROM sqlite_master WHERE type='table' AND name NOT LIKE 'sqlite_%'")]
    if 'events' not in tables or not {'id', 'kind', 'account_id'} <= {r[1] for r in db.execute('PRAGMA table_info(events)')}:
        return False
    accounts, kinds = list(accounts), list(kinds)
    args = (json.dumps(kinds), json.dumps(accounts))
    for table in tables:
        if table == 'events':
            continue
        try:
            columns = {r[0] for r in db.execute('SELECT name FROM pragma_table_info(?)', (table,))}
        except sqlite3.OperationalError:  # a virtual table's module this Python lacks: it holds no ids
            continue
        if 'event_id' in columns:
            db.execute(table_names.sql(db, 'DELETE FROM {table} WHERE event_id IN (SELECT id FROM events WHERE kind IN (SELECT value FROM json_each(?)) '
                                       'OR account_id IN (SELECT value FROM json_each(?)))', table), args)
        elif 'account_id' in columns and accounts:
            db.execute(table_names.sql(db, 'DELETE FROM {table} WHERE account_id IN (SELECT value FROM json_each(?))', table), (json.dumps(list(accounts)),))
    db.execute('DELETE FROM events WHERE kind IN (SELECT value FROM json_each(?)) OR account_id IN (SELECT value FROM json_each(?))', args)
    return True


def claim_sent(db, account, event, owner_slack_ids):
    """Give a newly synced copy the kept row's id and retain the link to its send."""
    if kept := sent_echo.kept_copy(db, account, event, owner_slack_ids):
        # not a version: the same message, filed under the source's id
        db.execute('UPDATE events SET source_id=? WHERE id=?', (event['source_id'], kept['id']))
        return json.loads(kept['metadata'])['sent_echo']['job']
    return None


def move_meeting_transcripts(db):
    """Make what meeting_notes.transcript_moves says, in the caller's transaction, first keeping each row's old kind
    and source_id in meeting_moves (to put it back by hand). [moved event ids]"""
    db.execute(meeting_notes.MOVES)
    moved = []
    for event_id, old_source, new_source, metadata in meeting_notes.transcript_moves(db):
        db.execute('INSERT OR REPLACE INTO meeting_moves VALUES(?,?,?,?,?,?)',
                   (event_id, meeting_notes.NOTES, old_source, meeting_notes.TRANSCRIPT, new_source, now()))
        # not a version: filed as a transcript, the same text; where it was is in meeting_moves
        db.execute('UPDATE events SET kind=?,source_id=?,metadata=? WHERE id=? AND kind=?',
                   (meeting_notes.TRANSCRIPT, new_source, metadata, event_id, meeting_notes.NOTES))
        moved.append(event_id)
    return moved


def save_meeting_notes(db, write, keep=True):
    """Make what meeting_notes.plan says, in the caller's transaction: notes on a meeting are a signal like any other.
    keep: the notes as they were stay as an earlier reading (event_versions.py); removed notes keep none."""
    if write[0] == 'remove':
        # not a version: notes the owner removed keep no earlier reading (cleared below)
        db.execute(f'UPDATE events SET deleted=1,version=version+1,ingested_at=?,{event_versions.FIRST_SEEN_KEPT} WHERE id=?', (now(), write[1]))
        event_versions.clear(db, write[1])
        embeddings.forget(db, write[1])  # what they meant goes with them
        from machine.store import action_outcomes  # what the owner did elsewhere that rested on them goes with them
        action_outcomes.drop_unproven(db, [write[1]])
        return {}
    r = write[-1]
    if write[0] == 'update':
        if keep:
            event_versions.keep(db, write[1], r['ingested_at'])
        db.execute('UPDATE events SET kind=?,occurred_at=?,title=?,body=?,metadata=?,deleted=0,content_hash=?,ingested_at=?,version=version+1,deferrals=0,'
                   f'{event_versions.FIRST_SEEN_KEPT} WHERE id=?',
                   (r['kind'], r['occurred_at'], r['title'], r['body'], r['metadata'], r['content_hash'], r['ingested_at'], write[1]))
        return {'notes_id': write[1]}
    return {'notes_id': db.execute('INSERT INTO events(account_id,source_id,kind,occurred_at,title,body,metadata,deleted,content_hash,ingested_at,first_seen_at,side,side_by) '
                                   'VALUES(?,?,?,?,?,?,?,0,?,?,?,?,?)', (r['account_id'], r['source_id'], r['kind'], r['occurred_at'], r['title'], r['body'],
                                                                         r['metadata'], r['content_hash'], r['ingested_at'], r['ingested_at'],
                                                                         *row_sides.event(db, r['account_id']))).lastrowid}


def add_ai_request(db, account, key, stamp, title, text, meta):
    """A connected AI's to-do as its first evidence (App.ai_card): an ai.request event on one of the owner's
    accounts, already marked reviewed (analyzed_version 1) so no review reads it by itself. The
    event's id."""
    db.execute('INSERT INTO events(account_id,source_id,kind,occurred_at,title,body,metadata,deleted,content_hash,version,analyzed_version,ingested_at,first_seen_at,'
               "side,side_by) VALUES(?,?,'ai.request',?,?,?,?,0,?,1,1,?,?,?,?)",
               (account, key, stamp, title, text, json.dumps(meta), hashlib.sha256(text.encode()).hexdigest(), stamp, stamp, *row_sides.event(db, account)))
    return db.execute('SELECT id FROM events WHERE account_id=? AND source_id=?', (account, key)).fetchone()[0]


PERSONAL_MIN, PERSONAL_SHARE = 3, 0.8  # a project is surely Personal from this many messages of Personal accounts, and this share


def as_signals(db, ids):
    """History rows read once by the next review after all (machine/store/look_back.py): signals from here on, as
    commit_page makes one of a history row that is news."""
    db.execute('UPDATE events SET history=0,analyzed_version=version-1 WHERE history=1 AND deleted=0 AND id IN (SELECT value FROM json_each(?))',
               (json.dumps(list(ids)),))


class EventsStore:
    """Store methods for the events table and the sync checkpoints."""

    def migrate_ticktick_events(self, account):
        """Refile the self-built connector's evidence in place. To-do attachments all point to these same IDs."""
        from machine.todos import task_sync
        from connectors.ticktick import identifier, key_of

        with self.connect() as db:
            db.execute('BEGIN IMMEDIATE')
            rows = db.execute("SELECT id,source_id,metadata FROM events WHERE account_id=? AND kind='ticktic.task'", (account,)).fetchall()
            for row in rows:
                meta = json.loads(row['metadata'] or '{}')
                tid = meta.get('task_id')
                if not identifier(tid) or row['source_id'] != task_sync.SOURCE + key_of(tid):
                    continue  # evidence of an unknown shape stays available with its original kind
                key = key_of(tid)
                task_sync.migrate_ticktic(db, account, key, tid, row['id'])
                self.update_event_details(db, row['id'], {'added_at': '', **meta, 'provider': 'ticktick', 'remote_id': tid, 'legacy_unverified': True},
                                          refile_as='ticktick.task')

    def coalesce_android_history(self, account):
        with self.connect() as db:
            db.execute('BEGIN IMMEDIATE')
            originals = db.execute("SELECT * FROM events WHERE account_id=? AND source_id LIKE 'forwarded:%' ORDER BY occurred_at,id",
                                   (account['id'],)).fetchall()
            if not originals:
                return {'observations_before':0, 'signals_after':0, 'removed':0}
            original_ids = {row['id'] for row in originals}
            held = list_refs.holding(db, 'suggestions', 'event_ids', original_ids)  # by its side table, else every to-do
            cards = (db.execute('SELECT event_ids FROM suggestions') if held is None else
                     db.execute('SELECT event_ids FROM suggestions WHERE rowid IN (SELECT value FROM json_each(?))', (json.dumps([h[0] for h in held]),)))
            if any(original_ids & set(json.loads(row['event_ids'])) for row in cards):
                raise OwnerError('Notification history has suggestion references; reconcile those before merging')
            queued = []
            for row in originals:
                meta = json.loads(row['metadata'])
                queued.append({'id':row['source_id'].removeprefix('forwarded:'), 'received_at':row['occurred_at'],
                    'payload':encoded({'id':row['source_id'].removeprefix('forwarded:'),
                        'at_ms':int(dt.datetime.fromisoformat(row['occurred_at']).timestamp()*1000),
                        'change':meta['change'], 'package_name':meta['package_name'],
                        'notification_key_hash':meta['notification_key_hash'], 'text':row['body'],
                        'security_code_omitted':meta.get('security_code_omitted',False)})})
            events, _ = self.android_feed_batch(account, queued, read_existing=False, settle=False)
            self.exclude_sources(db, account['id'], [r['source_id'] for r in originals], reason='notification_update_merged')
            for event in events:
                # The first observation of each episode supplies a stable source
                # identity. Keep only latest text; pending analysis must re-read it.
                digest_event = {**event, 'metadata':{k:v for k,v in event['metadata'].items()
                    if k not in ('is_active','last_notification_event_ms','last_notification_event_id','updates_merged','snapshot_content_hash','snapshot_checked_at')}}
                values = (event['account_id'],event['source_id'],event['kind'],event['occurred_at'],
                          event['title'],event['body'],encoded(event['metadata']),0,
                          hashlib.sha256(encoded(digest_event).encode()).hexdigest(),now(),*row_sides.event(db, event['account_id']))
                db.execute('INSERT INTO events(account_id,source_id,kind,occurred_at,title,body,metadata,deleted,content_hash,ingested_at,side,side_by) '
                           'VALUES(?,?,?,?,?,?,?,?,?,?,?,?)',values)
            return {'observations_before':len(originals), 'signals_after':len(events), 'removed':len(originals)-len(events)}

    def phone_register(self, device, token_hash, label, replaces=None, keep=10, notes=True):
        """A phone of The Machine app (machine/sources/phone_app.py): only its token's hash is kept. replaces: the same
        phone's earlier device id, which ends; what it sent that wasn't read yet stays (the same phone's). Beyond `keep`
        live phones the oldest ends. notes False: set up for its calls alone, its notifications off and declined from
        the start (off on its card, never asked in Needs you)."""
        with self.connect() as db:
            if replaces:
                self.phone_revoke(replaces, 'replaced', db, drop_unread=False)
            at = now()
            db.execute('INSERT INTO phone_devices(id,token_hash,label,created_at,last_seen,received,ended_at,ended_why,access_off_at,'
                       'notes_declined) VALUES(?,?,?,?,NULL,0,NULL,NULL,?,?)', (device, token_hash, label, at, None if notes else at, int(not notes)))
            for row in db.execute('SELECT id FROM phone_devices WHERE ended_at IS NULL ORDER BY created_at DESC,rowid DESC').fetchall()[keep:]:
                self.phone_revoke(row['id'], 'too_many', db)

    def phone_revoke(self, device=None, why='removed', db=None, drop_unread=True):
        """End a phone's token (every phone's with device None): it can't upload again, and what it sent that wasn't read
        yet (its rows still waiting in android_inbox) goes too, unless drop_unread is False (the phone set up again).
        The row stays (who, since when, how much it brought, why it ended); what it already brought in stays."""
        if db is None:
            with self.connect() as db:
                return self.phone_revoke(device, why, db, drop_unread)
        where, args = ('id=? AND ', (device,)) if device is not None else ('', ())
        if drop_unread:
            db.execute("DELETE FROM android_inbox WHERE json_extract(payload,'$.device') " + ('=?' if device is not None else 'IS NOT NULL'),
                       (device,) if device is not None else ())
        return db.execute(f"UPDATE phone_devices SET token_hash='',ended_at=?,ended_why=? WHERE {where}ended_at IS NULL",
                          (now(), why, *args)).rowcount

    def phone_inbox_add(self, account_id, device, entries, inbox_max, access='on', calls=None):
        """A phone's batch into android_inbox, sealed as the Gateway's (message_seal INBOX): rows already there or already
        taken (android_receipts) count as duplicates. None, writing nothing, when the inbox would pass inbox_max.
        access 'off': the app says Android's notification access went off on it (its hourly call): kept as access_off_at,
        and the phone counts as not heard from (last_seen stays). 'none': its owner never said yes to its notifications
        (calls only): off too, but heard from, and declined (never asked in Needs you). 'on' clears both.
        calls 'on' or 'off': whether it sends its calls now (calls_state); None leaves what it said last.
        False, writing nothing, when the phone's token ended (phone_revoke) after its request was let in, unless the same
        phone was set up again ('replaced', whose unread rows stay too): the check is this transaction's first write, so a
        Disconnect lands wholly before it or after it, never in between."""
        stamp, accepted = now(), 0
        with self.connect() as db:
            if not db.execute("UPDATE phone_devices SET received=received WHERE id=? AND (ended_at IS NULL OR ended_why='replaced')",
                              (device,)).rowcount:
                return False
            if entries and db.execute('SELECT count(*) FROM android_inbox').fetchone()[0] + len(entries) > inbox_max:
                return None
            for entry in entries:
                sealed = entry
                if self.sealer:  # its words, and the account line Android shows with them, sealed; a call's number and name too
                    sealed = {**entry, **{k: self.sealer.seal_inbox(entry[k]) for k in ('text', 'sub_text', 'number', 'name') if k in entry}}
                accepted += db.execute('INSERT OR IGNORE INTO android_inbox(id,payload,received_at) SELECT ?,?,? '
                                       'WHERE NOT EXISTS (SELECT 1 FROM android_receipts WHERE id=? AND account_id=?)',
                                       (entry['id'], json.dumps(sealed), stamp, entry['id'], account_id)).rowcount
            if access == 'off':
                db.execute('UPDATE phone_devices SET received=received+?,access_off_at=coalesce(access_off_at,?) WHERE id=?',
                           (accepted, stamp, device))
            elif access == 'none':
                db.execute('UPDATE phone_devices SET last_seen=?,received=received+?,access_off_at=coalesce(access_off_at,?),'
                           'notes_declined=1 WHERE id=?', (stamp, accepted, stamp, device))
            else:
                db.execute('UPDATE phone_devices SET last_seen=?,received=received+?,access_off_at=NULL,notes_declined=0 WHERE id=?',
                           (stamp, accepted, device))
            if calls in ('on', 'off'):
                db.execute('UPDATE phone_devices SET calls_state=? WHERE id=?', (calls, device))
        return accepted

    def android_feed_batch(self, account, rows, read_existing=True, settle=True, transport='existing_openclaw_feed'):
        """transport: how they came, kept on each event: the Gateway's feed, or 'machine_app' (machine/sources/phone_app.py)."""
        coverage = ('Latest notification per key while The Machine app has notification access; phone gaps possible.'
                    if transport == 'machine_app' else 'Latest forwarded preview per notification; queue/phone gaps possible.')
        groups = {}
        for row in rows:
            raw = json.loads(row['payload'])
            if 'text' in raw:  # sealed by the Gateway's plugin
                raw['text'] = message_seal.open_inbox(self.sealer, raw['text'])
            if 'sub_text' in raw:  # The Machine app's account line (phone_app.envelope), sealed as the text
                raw['sub_text'] = message_seal.open_inbox(self.sealer, raw['sub_text'])
            groups.setdefault(raw['notification_key_hash'], []).append((row, raw))
        events, consumed = {}, []
        current = dt.datetime.fromisoformat(now())
        with self.connect() as db:
            for key, entries in groups.items():
                if (settle and entries[-1][1]['change'] != 'removed' and
                        settle_left([row['received_at'] for row, _ in entries], current) > 0):
                    continue
                old = db.execute("SELECT * FROM events WHERE account_id=? AND json_extract(metadata,'$.notification_key_hash')=? ORDER BY occurred_at DESC,id DESC LIMIT 1",
                                 (account['id'],key)).fetchone() if read_existing else None
                event = None
                if old:
                    event = {k: old[k] for k in ('account_id','source_id','kind','occurred_at','title','body','deleted')}
                    event['deleted'] = bool(event['deleted'])
                    event['metadata'] = json.loads(old['metadata'])
                for row, raw in entries:
                    consumed.append(row['id'])
                    if event and (raw['at_ms'] < event['metadata'].get('last_notification_event_ms', -1) or
                                  raw['id'] == event['metadata'].get('last_notification_event_id')):
                        continue
                    if raw['change'] == 'removed':
                        if event:
                            event['metadata'].update(is_active=False, last_notification_event_ms=raw['at_ms'],
                                                     last_notification_event_id=raw['id'])
                            events[event['source_id']] = json.loads(encoded(event))
                        continue
                    if event and event['metadata'].get('transport') != transport:
                        # Adopt an exactly keyed recovery snapshot. Retain its
                        # stable identity; subsequent feed updates then coalesce.
                        event['metadata']['transport'] = transport
                    if not event or not event['metadata'].get('is_active', True):
                        package = raw['package_name']
                        event = {'account_id': account['id'], 'source_id': 'notification:' + key + ':' + raw['id'],
                                 'kind': 'android.notification',
                                 'occurred_at': dt.datetime.fromtimestamp(raw['at_ms']/1000,dt.timezone.utc).isoformat(),
                                 'title':'', 'body':'', 'deleted':False,
                                 'metadata':{'package_name':package, 'app_name':android_app_name(package),
                                     'app_name_source':'known_package_label' if package in ANDROID_APP_NAMES else 'package_id_fallback',
                                     'notification_key_hash':key, 'source_account':'unknown', 'transport':transport,
                                     'truncated':True, 'coverage':coverage,
                                     'updates_merged':0}}
                    # no text (a group's summary notification): the app by name, never its package id
                    package = event['metadata']['package_name']
                    event['title'] = (android_text_shown(raw.get('text'), package) or android_app_shown(package))[:1000]
                    # the app's account line after the text, as the OpenClaw path adds subText (android.py android_event)
                    text = raw.get('text', '')
                    if raw.get('category') == 'msg':
                        line = event['metadata'].get('account_line')
                        text = chat_lines(event['body'].removesuffix('\n' + line) if line else event['body'], text)
                    event['body'] = '\n'.join(x for x in (text, raw.get('sub_text', '')) if x)[:40000]
                    # the account line on its own too (sealed with the rest of metadata): what the overlap rule matches
                    if raw.get('sub_text'):
                        event['metadata']['account_line'] = raw['sub_text']
                    else:
                        event['metadata'].pop('account_line', None)
                    if 'category' in raw:  # Android's, from The Machine app (phone_app.CATEGORIES): the overlap rule's
                        event['metadata']['category'] = raw['category']
                    event['metadata'].update(is_active=True, change='posted',
                        security_code_omitted=raw.get('security_code_omitted',False),
                        last_notification_event_ms=raw['at_ms'], last_notification_event_id=raw['id'],
                        updates_merged=event['metadata'].get('updates_merged',0)+1)
                    events[event['source_id']] = json.loads(encoded(event))
        return list(events.values()), consumed

    def connected_app_repeats(self, db, account, events):
        """(events, refs): a phone page without the new notifications that repeat a connection reading well right now
        (exclusions.connected_apps, worked out here each page, so a connection added, signed out or back takes effect
        on the next one), and for each left out its (kind, ref_id, version) for coverage_spans. A notification already
        kept stays and takes its updates: what was kept before is never taken away."""
        phone = next((a for a in (getattr(self, 'config', None) or {}).get('accounts') or () if isinstance(a, dict) and a.get('id') == account), None)
        notes = [e for e in events if e.get('kind') in ANDROID_KINDS]
        if not phone or phone.get('service') != 'android' or not notes:
            return events, []
        ok = connections_healthy(db)
        # a notification by the app that posted it; a call by the app it went through (a phone system's), services `calls`
        apps = {kind: connected_apps(self.config, phone, ok, field='calls' if kind == CALL_KIND else 'android') for kind in ANDROID_KINDS}
        if not any(apps.values()):
            return events, []
        hits = {e['source_id']: c for e in notes if (c := connected_app(apps[e['kind']], e))}
        if hits:
            kept = {r[0] for r in db.execute('SELECT source_id FROM events WHERE account_id=? AND source_id IN (SELECT value FROM json_each(?))', (account, json.dumps([str(s) for s in hits])))}
            hits = {s: c for s, c in hits.items() if str(s) not in kept}
        refs = [('default_rule', f'{CONNECTED_APPS}:{c}', CONNECTED_APPS_VERSION) for c in hits.values()]
        return [e for e in events if e['source_id'] not in hits], refs

    def left_out(self, db, account, event):
        """Whether a page would leave this event out right now (commit_page's own two checks): an owner's exclusion that
        drops it (not a routine_recurring one, which only skips the review), or a forgotten person who sent it. What
        is checked on a stored message right before work on what came with it (machine.app.whatsapp_images)."""
        if first_rule(routine_rules((getattr(self, 'exclusions', None) or {}).get(account))[0], event) is not None:
            return True
        return bool(isinstance(event.get('metadata'), dict) and graph.anyone_forgotten(db)
                    and graph.from_forgotten(event['kind'], phone_chats.of(event), graph.Owner({}), graph.forgotten(db)))

    def update_event_details(self, db, event_id, metadata, *, refile_as=None):
        """Update bookkeeping on a reading, optionally filing the same reading as a reviewed kind."""
        seal = self.sealer.seal_json if self.protected else str
        # not a version: the same reading, with updated details or filed under its new connector
        db.execute('UPDATE events SET metadata=?,kind=COALESCE(?,kind),'
                   'analyzed_version=CASE WHEN ? IS NULL THEN analyzed_version ELSE version END WHERE id=?',
                   (seal(encoded(metadata)), refile_as, refile_as, event_id))

    def _same_reading(self, db, event_id, title=None, body=None, deleted=None):
        """A message's title with ids shown as names, or the words its source gave no room for (a vote's choice, or none)."""
        seal = lambda text: text if text is None else self.sealer.seal(text) if self.protected else str(text)
        # not a version: the same message, said by name
        db.execute('UPDATE events SET title=coalesce(?,title),body=coalesce(?,body),deleted=coalesce(?,deleted) WHERE id=?', (seal(title), seal(body), deleted, event_id))

    def rename_chat(self, account_id, chat_id, name):
        """A chat's name on every message of it that has a lesser one (chat_names.named), a few at a time, and on the line
        of the to-dos made from them. Returns how many."""
        done, at, last = 0, '', 0

        def some(db):
            db.execute('BEGIN IMMEDIATE')
            rows = db.execute(OF_CHAT, (chat_id, at, at, last, account_id, json.dumps(chat_names.KINDS), RENAMED_AT_ONCE)).fetchall()
            changed = []
            for row in rows:
                found = chat_names.named(row['title'], json.loads(row['metadata']), name)
                if found:
                    self._same_reading(db, row['id'], title=found[0])
                    self.update_event_details(db, row['id'], found[1])
                    changed.append(row['id'])
            for held in list_refs.holding(db, 'suggestions', 'event_ids', changed) or ():
                line = str(db.execute('SELECT source_line FROM suggestions WHERE rowid=?', (held[0],)).fetchone()[0] or '')
                if address := chat_names.ADDRESS.search(line):
                    db.execute('UPDATE suggestions SET source_line=? WHERE rowid=?', (line.replace(address[0], name), held[0]))
            return rows, len(changed)
        while True:
            rows, changed = write_turns.turns(lambda: write_turns.unsynced_from(self.connect), some)
            done += changed
            if len(rows) < RENAMED_AT_ONCE:
                return done
            at, last = rows[-1]['occurred_at'], rows[-1]['id']

    def keep_reread(self, found):
        """[(id, body, metadata, deleted)] of messages whose words were found later (whatsapp_polls.py): the same messages,
        never reviewed again."""
        with self.connect() as db:
            db.execute('BEGIN IMMEDIATE')
            for event_id, body, metadata, deleted in found:
                self._same_reading(db, event_id, body=body, deleted=int(deleted))
                self.update_event_details(db, event_id, metadata)
                db.execute('UPDATE events SET analyzed_version=version WHERE id=?', (event_id,))
                embeddings.forget(db, event_id)

    def _restore_body_spacing(self, db, row, body, digest):
        seal = self.sealer.seal if self.protected else str
        # not a version: only restore paragraph spacing lost when the reading came in
        db.execute('UPDATE events SET body=?,content_hash=? WHERE id=?', (seal(body), digest, row['id']))
        embeddings.body_reformatted(db, row['id'], row['title'], row['body'], body, embeddings.settings(self.config))

    def refresh_mail_spacing(self, account, before, event):
        """Check off one candidate; update only its body and digest, without making a new reading."""
        with self.connect() as db:
            db.execute('BEGIN IMMEDIATE')
            row = db.execute(f'SELECT * FROM events WHERE id=? AND account_id=? AND content_hash=? AND {mail_spacing.PENDING}',
                             (before['id'], account, before['content_hash'])).fetchone()
            if not row:
                return None
            db.execute('UPDATE events SET mail_spacing_checked=1 WHERE id=?', (row['id'],))
            meta = _meta(row['metadata'])
            if (not event or event['account_id'] != account or event['source_id'] != row['source_id']
                    or event['deleted'] or event['title'] != row['title']
                    or 'DRAFT' in (meta.get('labels') or ()) or 'DRAFT' in (event['metadata'].get('labels') or ())
                    or not mail_spacing.spacing_only(row['body'], event['body']) or self.left_out(db, account, event)):
                return False
            logical = {k: row[k] for k in ('account_id', 'source_id', 'kind', 'occurred_at', 'title')}
            # The sent-job link is attached after hashing in commit_page.
            logical.update(body=event['body'], deleted=False, metadata={k: v for k, v in meta.items() if k != 'sent_job'})
            digest = hashlib.sha256(encoded(mail_digest_event(logical)).encode()).hexdigest()
            self._restore_body_spacing(db, row, event['body'], digest)
            return True

    def keep_linkedin_seen(self, db, account, receipts, left):
        """Attach exact receipts to existing outgoing messages, without creating a message or a review version."""
        pending = {key: value for key, value in receipts.items() if key not in left}
        for row in db.execute("SELECT id,source_id,deleted,json_extract(metadata,'$.conversation_id') AS conversation,"
                              "json_extract(metadata,'$.from_me') AS mine FROM events WHERE account_id=? "
                              "AND kind='linkedin.message' AND source_id IN (SELECT value FROM json_each(?))",
                              (account, encoded(list(pending)))):
            conversation, stamp = pending.pop(row['source_id'])
            if not row['deleted'] and row['mine'] == 1 and hashlib.sha256(str(row['conversation']).encode()).hexdigest() == conversation:
                db.execute('UPDATE events SET linkedin_seen_ms=max(coalesce(linkedin_seen_ms,0),?) WHERE id=?',
                           (stamp, row['id']))
        return pending

    def update_linkedin_seen_cursor(self, db, account, state, pending):
        state['pending_seen'] = dict(sorted(pending.items(), key=lambda pair: pair[1][1])[-600:])
        db.execute('UPDATE checkpoints SET state=? WHERE account_id=?', (in_order(state), account))

    def commit_page(self, account, state, events, record_sync=True, excluded_source_ids=(), android_inbox_ids=(), history=False,
                    empty_receipt=True, guard=None, after=None, consumed=None, earlier=0, more=False):
        # The page AND its next cursor commit together. A killed fetch replays the page. history: new rows only (machine/store/history.py).
        # guard(db): checked first, in the page's own write transaction (BEGIN IMMEDIATE); False stores nothing of the
        # page (what guard wrote itself still commits). after(db, rules, left): in the same transaction, once the page is
        # written; rules are the exclusions it was judged by, left the source ids the rules or a forgotten person left out.
        # more: a part of a page (obsidian.keep), whose Recent syncs row comes with its last part; earlier: the signals of the parts before it.
        events = [storable(e) for e in events]  # one half emoji failed the whole page, on every try
        rules = self.exclusions.get(account)
        left, quoted = set(), []  # quoted: (messages that went, their exact ties), whose tool calls go once this commits
        subjects = [e for e in events if e.get('subject_filtered')]
        events = [e for e in events if not e.get('subject_filtered')]
        excluded_source_ids = [*excluded_source_ids, *(e['source_id'] for e in subjects)]
        left.update(e['source_id'] for e in subjects)
        routine, read, by_rule, filtered, forgotten = set(), events, [], len(set(excluded_source_ids)), 0  # coverage_spans
        reports = subjects
        if rules:
            dropping, keeping = routine_rules(rules)
            hits = {e['source_id']: i for e in events if (i := first_rule(dropping, e)) is not None}
            dropped, by_rule = list(hits), [rules.index(dropping[i]) for i in hits.values()]
            if dropped:
                reports += [e for e in events if e['source_id'] in hits and bounces.structured(e)]
                events = [e for e in events if e['source_id'] not in hits]
                excluded_source_ids = [*excluded_source_ids, *dropped]
                left.update(dropped)
            routine = {e['source_id'] for e in events if excluded_by_rules(keeping, e)}
        made = {}
        if any(e['kind'] in passages.KINDS for e in events):  # its documents are split before the page takes the write lock
            with self.connect() as db:
                made = passages.ahead(db, account, events, self.sealer if self.protected else None)
        # a history page's commit doesn't wait for the disk: its place is saved after it, by a commit that does, and the log is
        # in order. So a power cut that takes the page back has taken its place back too, and it is read again
        with (write_turns.unsynced_from(self.connect) if history else self.connect()) as db:
            if guard is not None or reports:
                db.execute('BEGIN IMMEDIATE')
                if guard is not None and not guard(db):
                    return 0
            events, repeats = self.connected_app_repeats(db, account, events)
            by_rule += repeats
            if events and graph.anyone_forgotten(db):  # someone the owner deleted permanently: what they send is not kept or learned from
                gone, owner = graph.forgotten(db), graph.Owner({})
                dropped = [e['source_id'] for e in events if isinstance(e.get('metadata'), dict) and graph.from_forgotten(e['kind'], phone_chats.of(e), owner, gone)]
                if dropped:
                    events = [e for e in events if e['source_id'] not in set(dropped)]
                    excluded_source_ids, forgotten = [*excluded_source_ids, *dropped], len(set(dropped))
                    left.update(dropped)
            self.exclude_sources(db, account, excluded_source_ids, later=quoted)
            events = whatsapp_hd.fold(self, db, account, events, now(), history)  # an HD photo's second message into its first
            if not history:
                if any(e['account_id'] != account for e in reports):
                    raise OwnerError('Event account does not match the checkpoint boundary')
                bounces.filtered(db, self.config, reports)
            changed, line = set(), history_store.moved_line(db)  # after an import: what happened before it is never new
            keeping = event_versions.keeps(self.config)
            # the owner's chat with The Machine's own Telegram bot, as the phone shows it (android.own_bot_chat)
            bots = (telegram_cache.bot_names(getattr(self, 'config', None) or {})
                    if any(e['kind'] == 'android.notification' for e in events) else frozenset())
            gone_found = {}  # deleted or revoked at the source just now: what ties run detail to them, read before the text goes
            for event in events:
                how = event_versions.gone_kind(event)
                if 'gone' in event:  # the collector's word, not part of what the signal says
                    event = {k: v for k, v in event.items() if k != 'gone'}
                # a live read's word that this version is news: a history row it changes becomes a signal (history.py)
                promote = bool(event.get('signal')) and not history
                if 'signal' in event:
                    event = {k: v for k, v in event.items() if k != 'signal'}
                # a mail sync's word that this message happened long before it came in (machine/sources/gmail.py late: an
                # archived or moved old message): kept as history, reviewed, never a to-do
                late = event.get('late') is True and not history
                if 'late' in event:
                    event = {k: v for k, v in event.items() if k != 'late'}
                # a document's whole text in parts with where each is (doc_pages.page): its passages, never stored as such
                given = event.get('passages')
                if 'passages' in event:
                    event = {k: v for k, v in event.items() if k != 'passages'}
                if how:  # deleted or revoked at its source: its words go here too, the subject or first line with them
                    event = event_versions.emptied(event)
                if event['deleted'] and event['kind'] == 'calendar.event' and 'attachments' in (event.get('metadata') or {}):
                    # canceled or gone at its source: the files on the invite go with its description (earlier readings below)
                    event = {**event, 'metadata': {k: v for k, v in event['metadata'].items() if k != 'attachments'}}
                settled = history_store.from_before(event.get('occurred_at'), line) or late
                if bots and event['kind'] == 'android.notification':
                    mark = {'machine_notice': True} if own_bot_chat(event['metadata'].get('package_name'), event['title'], bots) else {}
                    event = {**event, 'metadata': {**{k: v for k, v in event['metadata'].items() if k != 'machine_notice'}, **mark}}
                if event['account_id'] != account:
                    raise OwnerError('Event account does not match the checkpoint boundary')
                if os.environ.get('MESSAGE_SEAL_AUDIT') and (leaks := message_seal.plain_leaks(event, state)):
                    raise AssertionError(f"{event['kind']} keeps message text in the clear in {', '.join(leaks)}")
                digest_event = event
                if event['kind'] == 'android.notification' and event['metadata'].get('transport') in ('existing_openclaw_feed', 'machine_app'):
                    digest_event = {**event, 'metadata':{k:v for k,v in event['metadata'].items()
                        if k not in ('is_active','last_notification_event_ms','last_notification_event_id','updates_merged','snapshot_content_hash','snapshot_checked_at')}}
                if event['kind'] == 'intercom.conversation' and isinstance(event.get('metadata'), dict):
                    # Who on the team closed or answered it is kept beside, never a new version: a conversation read
                    # again for these alone is not reviewed again (its replies change its body and updated_at anyway)
                    digest_event = {**event, 'metadata': {k: v for k, v in event['metadata'].items() if k not in INTERCOM_FACTS}}
                    if digest_event['metadata'].pop('contact_found', None) == 'recipient':
                        # a contact named from who a team-opened conversation went to (connectors/intercom.py recipient):
                        # the same conversation, never a new version to review again
                        digest_event['metadata'].update(contact_name='', contact_email='')
                if event['kind'] == 'calendar.event' and isinstance(event.get('metadata'), dict):
                    # Its call's link, when it was made or last touched, what kind Google says it is (a birthday's is older) and Busy
                    # on an all-day one, are kept beside, never a new version: a calendar read again for them is not reviewed again
                    digest_event = {**event, 'metadata': {k: v for k, v in event['metadata'].items()
                                                          if k not in ('video', 'created', 'updated') and (k, v) != ('transparency', 'opaque')
                                                          and (k != 'event_type' or v == 'birthday')}}
                linkedin = event['kind'] == 'linkedin.message'
                if linkedin and 'attachments' in event['metadata']:
                    # A reread can see what came with this same message, without waking a second review.
                    digest_event = {**event, 'metadata': {k: v for k, v in event['metadata'].items()
                                                          if k not in ('attachments', 'attachment_fallback')}}
                mail = event['kind'] == 'gmail.message'
                if mail:
                    digest_event = mail_digest_event(event)
                slack = event['kind'] == 'slack.message' and isinstance(event.get('metadata'), dict)
                if slack:  # its title names people as they become known: the same message, not an edit (slack_raw_title)
                    digest_event = {**event, 'title': slack_raw_title(event),
                                    'metadata': {k: v for k, v in event['metadata'].items() if k != 'bot_name'}}  # kept since 2026-12, no edit either
                counts = event['metadata'].get('reaction_counts')
                if counts is not None:
                    digest_event = {**digest_event, 'metadata': {k: v for k, v in digest_event['metadata'].items() if k != 'reaction_counts'}}
                if isinstance(digest_event.get('metadata'), dict) and quotes.KEY in digest_event['metadata']:
                    # which message it quotes is kept beside: a reread adds it to a message stored before, never a new version
                    digest_event = {**digest_event, 'metadata': {k: v for k, v in digest_event['metadata'].items() if k != quotes.KEY}}
                if isinstance(digest_event.get('metadata'), dict) and doc_shared.DOCUMENTS in digest_event['metadata']:
                    # the names of the documents it links, the same: seen as it comes in, never a new version
                    digest_event = {**digest_event, 'metadata': {k: v for k, v in digest_event['metadata'].items() if k != doc_shared.DOCUMENTS}}
                digest = hashlib.sha256(encoded(digest_event).encode()).hexdigest()
                if given and not how:  # an edit past what the body keeps is a new version too
                    digest = hashlib.sha256((digest + encoded(given)).encode()).hexdigest()
                claimed_job = None if history else claim_sent(db, account, event, self.owner_user_ids)
                facts = event['kind'] == 'intercom.conversation' and isinstance(event.get('metadata'), dict)
                mail_kind = event['kind'] in MAIL_KINDS
                spacing_reread = event['kind'] in HTML_BODY_REREADS
                chat = event['kind'] in chat_names.KINDS
                old = db.execute('SELECT id,content_hash,metadata' + (',title' if slack or mail_kind or spacing_reread or chat else '')
                                 + (',occurred_at,deleted' if mail_kind or chat else '')
                                 + (',body' if mail_kind or spacing_reread or chat else '')
                                 + ' FROM events WHERE account_id=? AND source_id=?', (account, event['source_id'])).fetchone()
                if old and old['content_hash'] != digest and (hashed_with_updated(old, event, digest_event) or own_answer_added(old, event, digest_event)):
                    # not a version: the same event, its hash from before the "updated" stamp was left out of it, or before
                    # the owner's own answer was read
                    db.execute('UPDATE events SET content_hash=? WHERE id=?', (digest, old['id']))
                    old = {**dict(old), 'content_hash': digest}
                if chat and old and old['content_hash'] != digest and not history:
                    renamed = chat_names.same_but_name(old, event)
                    if renamed is not None:
                        if renamed != json.loads(old['metadata']):  # the same message, its chat or sender now by name
                            self._same_reading(db, old['id'], title=renamed['chat_name'][:1000])
                            self.update_event_details(db, old['id'], renamed)
                        continue
                    event = chat_names.better(old, event)
                if linkedin and old and not event['deleted'] and 'attachments' not in event['metadata']:
                    details = {k: v for k, v in json.loads(old['metadata']).items() if k in ('attachments', 'attachment_fallback')}
                    if details:
                        if old['content_hash'] != digest:
                            details.pop('attachment_fallback', None)  # old reader, but the message itself changed
                        event = {**event, 'metadata': {**event['metadata'], **details}}
                if counts is not None:
                    before = json.loads(old['metadata']) if old else {}
                    stamp = before.get('reaction_observed_at') if before.get('reaction_counts') == counts else None
                    event = {**event, 'metadata': {**event['metadata'], 'reaction_observed_at': stamp or now()}}
                if facts and not history:
                    event = {**event, 'metadata': intercom_seen(old['metadata'] if old else None, event['metadata'], now())}
                job = claimed_job
                if not job and old and (event_kinds.KINDS.get(event['kind']) or {}).get('send') in sent_echo.SENT_IDS:
                    job = json.loads(old['metadata']).get('sent_job')
                if job and not event['deleted']:
                    event = {**event, 'metadata': {**event['metadata'], 'sent_job': job}}
                reformat = (old and not history and not event['deleted'] and spacing_reread
                            and old['content_hash'] != digest and body_spacing_changed(old, digest_event))
                if old and (history or old['content_hash'] == digest or reformat or mail_kind and reread(old, event)):
                    if history:
                        continue
                    if reformat:
                        self._restore_body_spacing(db, old, event['body'], digest)
                    if slack:
                        if old['title'] != event['title']:
                            self._same_reading(db, old['id'], title=event['title'])  # its Slack ids now shown as names
                    elif digest_event is not event and not mail and (not linkedin or json.loads(old['metadata']) != event['metadata']):
                        self.update_event_details(db, old['id'], event['metadata'])
                    if slack and counts is not None:
                        if not stamp:
                            self.update_event_details(db, old['id'], {**before, 'reaction_counts': counts,
                                                                      'reaction_observed_at': event['metadata']['reaction_observed_at']})
                    names = event['metadata'].get(doc_shared.DOCUMENTS)
                    if names and not event['deleted'] and json.loads(old['metadata']).get(doc_shared.DOCUMENTS) != names:
                        # its documents by name, on a message stored before they were kept: read again
                        from machine.graph import doc_links  # the Graph reads this store
                        kept = json.loads(db.execute('SELECT metadata FROM events WHERE id=?', (old['id'],)).fetchone()[0])
                        self.update_event_details(db, old['id'], {**kept, doc_shared.DOCUMENTS: names})
                        doc_links.read_again(db, old['id'])
                    continue
                changed.add(event['source_id'])
                seal = self.sealer.seal if self.protected else (lambda value: value)
                metadata = self.sealer.seal_json(encoded(event['metadata'])) if self.protected else encoded(event['metadata'])
                values = (event['kind'], event['occurred_at'], seal(event['title']), seal(event['body']),
                          metadata, int(event['deleted']), digest, now())
                if old:
                    if how and not db.execute('SELECT deleted FROM events WHERE id=?', (old['id'],)).fetchone()[0]:
                        from machine.runs import experience  # it imports the store's modules
                        gone_found.update(experience.messages(db, [old['id']]))
                    # The reading about to go is kept first, in this transaction: both or neither (event_versions.py)
                    if keeping:
                        event_versions.keep(db, old['id'], values[-1])
                    db.execute('UPDATE events SET kind=?,occurred_at=?,title=?,body=?,metadata=?,deleted=?,content_hash=?,ingested_at=?,version=version+1,deferrals=0,'
                               f'{event_versions.FIRST_SEEN_KEPT},'
                               'analyzed_version=CASE WHEN history=1 AND ?=0 THEN version+1 ELSE analyzed_version END,'
                               'history=CASE WHEN ?=1 THEN 0 ELSE history END WHERE id=?', (*values, int(promote), int(promote), old['id']))
                    if event['deleted']:  # deleted at its source: no earlier reading keeps its text; a canceled meeting keeps its frame
                        event_versions.clear(db, old['id'], text_only=event_versions.canceled(event))
                        if event_versions.canceled(event):  # its frame stays in earlier readings, the invite's files don't
                            event_versions.without(db, old['id'], 'attachments', *((self.sealer.open_json, self.sealer.seal_json) if self.protected else ()))
                    elif keeping and event_versions.ephemeral(event['kind']):
                        event_versions.bound(db, old['id'])
                    if how:
                        event_versions.tombstone(db, old['id'], event, values[-1], how)
                        embeddings.forget(db, old['id'])  # what it meant goes with what it said
                else:
                    new_id = db.execute('INSERT INTO events(kind,occurred_at,title,body,metadata,deleted,content_hash,ingested_at,account_id,source_id,history,analyzed_version,first_seen_at,'
                                        'side,side_by) VALUES(?,?,?,?,?,?,?,?,?,?,?,?,?,?,?)', (*values, account, event['source_id'], int(history or settled), int(history or settled),
                                                                                                values[-1], *row_sides.event(db, account))).lastrowid
                    if how == 'revoked':  # revoked before it was ever read here: that it existed is kept, it never had text here
                        event_versions.tombstone(db, new_id, event, values[-1], how)
                if event['kind'] in passages.KINDS and not event['deleted']:  # its old passages went with the update (machine/search/passages.py triggers)
                    sealer = self.sealer if self.protected else None
                    passages.write(db, old['id'] if old else new_id, event['title'], passages.blocks_of(event['kind'], event['title'], event['body'], given),
                                   sealer, passages.ready(made, event, given, sealer))
                said_days.write(db, old['id'] if old else new_id, event)
                if old and event['deleted']:
                    from machine.store import inbox_state
                    inbox_state.gone(db, old['id'], account, event['kind'], {**json.loads(old['metadata']), **event['metadata']})
                if not history and (not old or facts or claimed_job is not None):
                    from machine.store import inbox_state
                    inbox_state.ingest(self, db, event, old['id'] if old else new_id)
                # on the Calendar, edited after a move, The Machine's own mail to the owner, or a version its connector
                # marks as already reviewed (a watched page's baseline), or a reaction (machine/reactions.py): never a
                # review or a to-do
                own_job = job or event['metadata'].get('linkedin_sent_job')
                counted = own_job and db.execute('SELECT 1 FROM decisions WHERE id IN (?,?)',
                                                ('reply-wait:' + own_job, 'handled:reply:' + own_job)).fetchone()
                if (event['source_id'] in routine or (old and settled) or counted or event.get('reviewed') is True or machine_notice(event['kind'], event['metadata'])
                        or reactions.silent(event['kind'], event['metadata'], event['body'])):
                    db.execute('UPDATE events SET analyzed_version=version WHERE account_id=? AND source_id=?', (account, event['source_id']))
                    if old and event['kind'] == 'android.notification' and machine_notice(event['kind'], event['metadata']):
                        notice_off_todos(db, old['id'], account)  # attached before this rule: it leaves their evidence
            if (record_sync and state is not None) or history:  # a successful read: its span, from the checkpoint before it is overwritten below
                coverage_spans.record(db, self.config, account, now(), read, len(changed), history, state, rules or (), by_rule, filtered, forgotten)
            if gone_found:  # deletion wins over keeping: run detail tied to them, and the words of what was proposed from them
                from machine.learning import source_quotes
                source_quotes.clear(db, gone_found, now())  # what was learned from them stays, the line it quoted goes
                from machine.runs import experience
                import deletion_reach
                from machine.store import proposals
                # the links to their runs, read before their memory-use lines and to-dos go; the tool calls and run
                # evidence that quote them go once this commits (forget_quoting below): matching those reads every sealed
                # call since the oldest of them, a minute on a large history, and under this write lock every other
                # writer of the Machine waited past its busy timeout (Gmail's trash emptied 26 month-old messages)
                quoted.append((gone_found, experience.ties(db, gone_found)))
                experience.forget_events(db, set(gone_found))
                proposals.events_gone(db, gone_found)
                deletion_reach.gone(db, 'message', gone_found, words=True)  # the copies of their words (inventory.LINKS '*')
            # a note each (what was deleted, what an exclusion took out: one's jobs never go by the other's times), which
            # brings it back when the app stops before what quotes them is gone
            notes = [(quotes_left.keep(db, *what), *what) for what in quoted if what[0]]
            if state is None:
                pass  # found by a search (keep_found) or a history page: no cursor moves
            elif record_sync:
                # empty_receipt False (a source that pushes, read again on its own only for its checks): a read that
                # found nothing is still a read that worked, but no Recent syncs row, and Last sync's count stays the
                # last one that brought something
                signals = earlier + len(changed)
                quiet = more or not empty_receipt and not signals
                if not quiet:
                    self.record_sync_activity(db, account, 'success', signals=signals)
                self.note_first_import(db, account, state)
                db.execute('INSERT INTO checkpoints(account_id,state,last_success,last_sync_signals) VALUES(?,?,?,?) ON CONFLICT(account_id) DO UPDATE SET state=excluded.state,last_success=excluded.last_success,last_sync_signals=COALESCE(excluded.last_sync_signals,last_sync_signals),error=NULL,failures=0,retry_at=NULL',
                           (account, in_order(state), now(), None if quiet else signals))
            else:
                # Internal cursor/retry transitions are not successful source reads.
                db.execute('INSERT INTO checkpoints(account_id,state) VALUES(?,?) ON CONFLICT(account_id) DO UPDATE SET state=excluded.state',
                           (account, in_order(state)))
            db.executemany('DELETE FROM android_inbox WHERE id=?', [(value,) for value in android_inbox_ids])
            db.executemany('INSERT OR IGNORE INTO android_receipts VALUES(?,?,?)',[(value,account,now()) for value in android_inbox_ids])
            if consumed:  # a source's own inbox rows this page came from, gone with it in one transaction
                consumed(db)
            db.execute('DELETE FROM android_receipts WHERE processed_at<?',((dt.datetime.fromisoformat(now())-dt.timedelta(days=30)).isoformat(),))
            if after is not None:
                after(db, rules, left)
        wake = getattr(self, 'first_look_wake', None)
        if wake is not None and changed and not history:
            wake.set()
        if changed and not history and (ask := getattr(self, 'phone_read', None)):
            from machine.store.phone_previews import wake_accounts
            targets = {target for event in events if event['kind'] == 'android.notification'
                       and not event['deleted'] and event['source_id'] in changed
                       for target in wake_accounts(self.accounts, event)}
            for target in targets:
                try:
                    ask(target)
                except (sqlite3.Error, ValueError) as error:
                    LOG.info('phone read not queued error=%s', type(error).__name__)
        for note, found, tied in notes:
            try:
                began = time.monotonic()
                if done := quotes_left.settle(self, note, found, tied):
                    LOG.info('messages gone by=%s messages=%d tool_calls=%d seconds=%.1f', 'deletion' if found is gone_found else 'exclusion',
                             len(found), done['calls'], time.monotonic() - began)
            except sqlite3.Error as error:  # the page is in, and so is the note: the next round clears what is left
                LOG.warning('tool calls quoting deleted messages not cleared error=%s', type(error).__name__)
        return len(changed)

    def keep_found(self, account, events):
        """Messages a mailbox search found (App.mailbox_lookup), kept as collected signals so a to-do can hold them: the
        same exclusions, forgetting and sealing as a sync page (commit_page), but no cursor or sync receipt, and marked
        reviewed (old mail a run looked up is context, never news for the review). Mail that came in after the
        account's last sync (less FOUND_NEWS_SLACK) is news the sync hasn't reached yet: it stays for the review, or
        a search during a run would take a new request's to-do away (the sync skips what is already collected). One
        already collected stays as it is. Returns their event ids, in the order found."""
        with self.connect() as db:
            have = {r['source_id']: r['id'] for r in db.execute(
                'SELECT id,source_id FROM events WHERE account_id=? AND source_id IN (SELECT value FROM json_each(?))',
                (account, json.dumps([str(e['source_id']) for e in events])))} if events else {}  # str: a number in a json_each list never matches a TEXT column
        fresh = [e for e in events if str(e['source_id']) not in have]
        if fresh:
            self.commit_page(account, None, fresh, record_sync=False)
        with self.connect() as db:
            rows = {r['source_id']: r['id'] for r in db.execute(
                'SELECT id,source_id FROM events WHERE account_id=? AND deleted=0 AND source_id IN (SELECT value FROM json_each(?))',
                (account, json.dumps([str(e['source_id']) for e in events])))} if events else {}
            synced = db.execute('SELECT last_success FROM checkpoints WHERE account_id=?', (account,)).fetchone()
            line = found_news_line(synced[0] if synced else None)
            db.executemany('UPDATE events SET analyzed_version=version WHERE id=?',
                           [(rows[str(e['source_id'])],) for e in fresh if str(e['source_id']) in rows and not came_after(e.get('occurred_at'), line)])
        return [rows[str(e['source_id'])] for e in events if str(e['source_id']) in rows]

    def read_through(self, event_id):
        """A conversation read up to the turn just added to it (sent_echo.keep: the owner's own, nothing new to read)."""
        with self.connect() as db:
            db.execute('UPDATE events SET analyzed_version=version WHERE id=? AND analyzed_version=version-1', (event_id,))

    def drop_empty_syncs(self, account):
        """A source that pushes (commit_page empty_receipt False): the empty reads a Machine from before kept for it.
        When it was read stays in coverage_spans."""
        with self.connect() as db:
            db.execute("DELETE FROM sync_activity WHERE account_id=? AND status='success' AND signals=0", (account,))

    def record_sync_activity(self, db, account, status, signals=None, error=None, retry_at=None):
        return record_sync_activity(db, account, status, signals, error, retry_at)

    def failed(self, account, error, service=None):
        """A failed sync, kept for the connection's card. The error reports get `service` (the account's service, as
        sync_report_service names it), never the account's id: an id carries the company or person it is for
        (acme-gmail). An owner's own connector ('own:<service>') goes as sync:own:<service> with its error's label only
        (error_feed.own_message). Without a service nothing is reported: the card still says what went wrong.
        A source that isn't set up yet didn't fail: its card says so, and nothing is counted or reported."""
        with self.connect() as db:
            if str(error).endswith(NOT_SET_UP):
                db.execute('INSERT INTO checkpoints(account_id,state,error,error_at) VALUES(?,?,?,?) ON CONFLICT(account_id) DO UPDATE SET '
                           'error=excluded.error,error_at=excluded.error_at,failures=0,retry_at=NULL', (account, '{}', str(error), now()))
                return
            retry_at = (dt.datetime.fromisoformat(now()) + dt.timedelta(seconds=error.retry_after)).isoformat() if error.retry_after else None
            self.record_sync_activity(db, account, 'failed', error=str(error), retry_at=retry_at)
            try:  # the error reports: the source's service and the error type, never the account (machine/error_feed.py)
                service_name = str(service or '')
                # A rate limit, the service's own 503 or a dropped connection is the service or the network saying
                # "later": the sync waits and reads on. Only one that keeps a source from reading for a long run of
                # tries is worth a report; a sign-in or permission error (401, 403) is reported at once. Google's or Microsoft's
                # sign-in that ended (signin_ended) is the owner's to renew: never reported.
                # A mirror the owner must link again (OWNER_STOPS) fails every round until they do: reported once when
                # it starts, not every round (a Signal link Signal ended reported every 5 minutes, 2026-12-04).
                row = db.execute('SELECT failures,error FROM checkpoints WHERE account_id=?', (account,)).fetchone()
                streak = (row[0] if row and row[0] else 0) + 1
                if not service_name or signin_ended(error) or (transient(error) and streak < TRANSIENT_REPORT_AFTER):
                    pass
                elif getattr(error, 'category', None) in OWNER_STOPS and row and row[1] == str(error):
                    pass
                elif service_name == 'own' or service_name.startswith('own:'):
                    error_feed.record(db, 'sync', type(error).__name__, error_feed.own_message(error), 'sync', 'own',
                                      service_name[4:] or None, self.code_version)
                elif re.fullmatch(r'[a-z0-9_]{1,24}', service_name):
                    error_feed.record(db, 'sync', type(error).__name__, str(error), 'sync', service_name, None, self.code_version)
            except Exception:
                pass
            db.execute('INSERT INTO checkpoints(account_id,state,error,error_at,failures,retry_at) VALUES(?,?,?,?,1,?) ON CONFLICT(account_id) DO UPDATE SET error=excluded.error,error_at=excluded.error_at,failures=failures+1,retry_at=excluded.retry_at',
                       (account, '{}', str(error), now(), retry_at))

    def signed_in_again(self, account_ids):
        with self.connect() as db:
            signed_in_again(db, account_ids)

    def tombstone(self, account, source_id):
        with self.connect() as db:
            return tombstone(db, account, source_id)

    def event_became(self, db, old, new):
        """A stored message is part of another one now (whatsapp_hd.fold): what it meant goes, and its to-dos and its place in
        the Inbox go to the other, when that one is known."""
        embeddings.forget(db, old)
        if new is not None:
            from machine.store import inbox_state
            todos_follow(db, {old: new})
            inbox_state.became(db, old, new)

    def readings_joined(self, db, kept, went, reviewed):
        """Messages that were another reading of `kept` go (machine/app/joined_calls.py moved what pointed at them), and it
        counts as reviewed when one of them was."""
        db.execute('DELETE FROM events WHERE id IN (SELECT value FROM json_each(?))', (json.dumps(went),))
        if reviewed:
            db.execute('UPDATE events SET analyzed_version=version WHERE id=?', (kept,))

    def merge_account(self, shared_id, own_id, keep_tables=()):
        """What the Fleet share `shared_id` brought in becomes the own connection `own_id`'s (shared_connectors.merge_covered).
        A conversation both read is kept once: the share's copy, which to-dos already point at; the own copy goes, with
        what was derived from it, and a to-do made from it points at the kept copy. `keep_tables` keep their account_id
        (the share's own read history). Returns how many messages moved."""
        with self.connect() as db:
            db.execute('BEGIN IMMEDIATE')
            tables = {r[0]: {c[0] for c in db.execute('SELECT name FROM pragma_table_info(?)', (r[0],))}
                      for r in db.execute("SELECT name FROM sqlite_master WHERE type='table' AND sql NOT LIKE 'CREATE VIRTUAL%' "
                                          "AND name NOT LIKE 'event_search%' AND name NOT LIKE 'sqlite_%'")}
            count = db.execute('SELECT count(*) FROM events WHERE account_id=?', (shared_id,)).fetchone()[0]
            if not count:
                db.execute('ROLLBACK')
                return 0
            twins = {o: s for s, o in db.execute('SELECT s.id,o.id FROM events s JOIN events o ON o.account_id=? AND o.source_id=s.source_id '
                                                 'WHERE s.account_id=?', (own_id, shared_id))}
            if twins:
                todos_follow(db, twins)
                for table in sorted(tables):
                    if table != 'events' and 'event_id' in tables[table]:
                        db.execute(table_names.sql(db, 'DELETE FROM {table} WHERE event_id IN (SELECT value FROM json_each(?))', table), (json.dumps(list(twins)),))
                db.execute('DELETE FROM events WHERE id IN (SELECT value FROM json_each(?))', (json.dumps(list(twins)),))
            db.execute('UPDATE events SET account_id=? WHERE account_id=?', (own_id, shared_id))
            for table in sorted(tables):
                if table not in ('events', *keep_tables) and 'account_id' in tables[table]:
                    db.execute(table_names.sql(db, 'UPDATE OR IGNORE {table} SET account_id=? WHERE account_id=?', table), (own_id, shared_id))
            held = list_refs.holding(db, 'suggestions', 'account_ids', [shared_id])  # by its side table; without one, the scan
            cards = (db.execute('SELECT id,account_ids FROM suggestions WHERE account_ids LIKE ? ORDER BY rowid', (f'%"{shared_id}"%',)) if held is None else
                     db.execute('SELECT id,account_ids FROM suggestions WHERE rowid IN (SELECT value FROM json_each(?)) ORDER BY rowid', (json.dumps([h[0] for h in held]),)))
            for row in cards.fetchall():
                try:
                    ids = json.loads(row['account_ids'] or '[]')
                except ValueError:
                    continue
                if isinstance(ids, list):
                    db.execute('UPDATE suggestions SET account_ids=? WHERE id=?',
                               (json.dumps(list(dict.fromkeys(own_id if i == shared_id else i for i in ids))), row['id']))
            LOG.info('shared connector merged account=%s into=%s events=%d twins=%d', shared_id, own_id, count, len(twins))
            db.execute('COMMIT')
        return count

    def join_account(self, new, kept, history):
        """What `new` brought in becomes `kept`'s. A message both have is kept once: kept's copy, with what hangs on it; the
        to-dos made from new's copy point at it. Whether `new` read last (its place in the source goes on then), or None when
        an approved send still has to go out through it: nothing changed. history: the tables that say what each one read."""
        with self.connect() as db:
            cards = [r[0] for r in db.execute('SELECT id FROM suggestions WHERE account_ids LIKE ?', (f'%"{new}"%',))]
            held = db.execute('SELECT payload FROM action_jobs WHERE status IN (SELECT value FROM json_each(?))', (json.dumps(SEND_LEFT),)).fetchall()
            if db.execute("SELECT 1 FROM sqlite_master WHERE type='table' AND name='scheduled_sends'").fetchone():
                held += db.execute("SELECT payload FROM scheduled_sends WHERE state='waiting'").fetchall()
            for row in held:
                if f'"{new}"' in str(row[0]):
                    return None
            read = dict(db.execute('SELECT account_id,last_success FROM checkpoints WHERE account_id IN (?,?)', (new, kept)).fetchall())
            db.execute('BEGIN IMMEDIATE')
            drafts_follow(db, cards, new, kept)  # first: a stop halfway is done again at the next start, and finds them by `new`
            db.execute('COMMIT')
        # merge_account keeps the first one's copies under the second one's id: kept's copies win, and then get their own id back
        self.merge_account(kept, new, history)
        self.merge_account(new, kept, history)
        newest = bool(read.get(new)) and str(read[new]) >= str(read.get(kept) or '')
        if newest:
            with self.connect() as db:
                db.execute('INSERT OR REPLACE INTO checkpoints(account_id,state,last_success) SELECT ?,state,last_success FROM checkpoints WHERE account_id=?', (kept, new))
        return newest

    def events(self, account_ids, query='', limit=40, pending=False, event_ids=None, reviewable=False, since='', kinds=None, *,
               visible=None, days=None, search_db=None, page=False):
        if not account_ids:
            raise ValueError('Explicit account_ids are required')
        limit = max(len(set(event_ids)), 1) if event_ids is not None and not page else min(max(int(limit), 1), RUN_SIGNAL_BUDGET)
        # A list or a search reads only as far as it shows (newest.py); those waiting for a review and named ones are few
        listed = not pending and event_ids is None
        sql = 'SELECT e.* FROM events e WHERE e.account_id IN (SELECT value FROM json_each(?)) AND ' + browser_history.SHOWN.format(e='e')
        args = [json.dumps(list(account_ids))]
        if pending:
            sql += ' AND e.analyzed_version<e.version'
            if reviewable:
                sql += ' AND e.deferrals<?'
                args.append(SET_ASIDE_AFTER)
        else:
            sql += ' AND e.deleted=0'
        if since:
            sql += ' AND e.occurred_at>=?'
            args.append(since)
        if days:
            sql += ' AND e.occurred_at>=? AND e.occurred_at<?'
            args.extend(days)
        if kinds:  # only these kinds (New to-do's Email pill: emails)
            sql += ' AND e.kind IN (SELECT value FROM json_each(?))'
            args.append(json.dumps(list(kinds)))
        if query:
            sql += ' AND e.id IN (SELECT rowid FROM event_search WHERE event_search MATCH ?)'
            # Treat search input as words, not arbitrary FTS operators.
            args.append(message_seal.match(self, query.split(), ' AND '))
        if event_ids is not None:
            if not event_ids:
                return []
            sql += ' AND e.id IN (SELECT value FROM json_each(?))'
            args.append(json.dumps(list(event_ids)))
        # Upcoming appointments nearest first; email and historical signals newest first.
        sql += " ORDER BY CASE WHEN e.kind='calendar.event' AND e.occurred_at>=? THEN 0 ELSE 1 END, "
        sql += "CASE WHEN e.kind='calendar.event' AND e.occurred_at>=? THEN e.occurred_at END ASC, e.occurred_at DESC,e.id DESC"
        args.extend([now(), now()])
        with (contextlib.nullcontext(search_db) if search_db is not None else self.connect()) as db:
            if listed:
                shown = visible(db) if visible else None
                match = message_seal.match(self, query.split(), ' AND ') if query else None
                found = newest.rows(db, account_ids, now(), match=match, kinds=kinds, since=since, days=days)
                rows = [dict(r) for r in itertools.islice((r for r in found if shown is None or shown(r)), limit)]
            elif visible is None:
                rows = [dict(r) for r in db.execute(sql + ' LIMIT ?', (*args, limit))]
            else:
                shown = visible(db)
                rows = []
                for r in db.execute(sql, args):
                    if shown(r):
                        rows.append(dict(r))
                        if len(rows) == limit:
                            break
            for row in rows:
                row['metadata'] = json.loads(row['metadata'])
                row['metadata'].pop('joined', None)  # the record of a call kept more than once (machine/app/joined_calls.py)
            rows = slack_named(db, rows)
        for row in rows:
            if row.get('kind') == 'android.notification':
                # "LinkedIn", never "com.linkedin.android"; the label the phone gave when it gave one
                row['metadata']['app_name'] = android_app_shown(row['metadata'].get('package_name'), row['metadata'].get('app_name'))
        return rows

    def move_meeting_transcripts(self, db):
        return move_meeting_transcripts(db)

    def save_meeting_notes(self, db, write):
        return save_meeting_notes(db, write, keep=event_versions.keeps(self.config))

    def meeting(self, account_ids, event_id, owner=(), writable=(), names=None):
        """One meeting as the Calendar shows it, for its details wherever it is opened (a timeline, Events, a to-do's
        source): the copy the Calendar keeps when it is on several calendars, so its notes and transcript are the same
        ones. One the owner declined still opens. None when the event is no meeting (or not on these accounts)."""
        if not account_ids:
            return None
        with self.connect() as db:
            r = db.execute("SELECT id,title,occurred_at,metadata FROM events WHERE id=? AND kind='calendar.event' AND deleted=0 "
                           'AND account_id IN (' + ','.join('?' for _ in account_ids) + ')', (int(event_id), *account_ids)).fetchone()
        if not r:
            return None
        m = json.loads(r['metadata'])
        at = dt.datetime.fromisoformat(str(r['occurred_at']).replace('Z', '+00:00'))
        at = at if at.tzinfo else at.replace(tzinfo=dt.timezone.utc)
        keys = calendar_keys(m, r['title'], r['occurred_at'], m.get('end_at'))
        second = dt.timedelta(seconds=1)
        rows = self._calendar(account_ids, (at - second).isoformat(), (at + second).isoformat(), owner, writable, names, declined=True)
        return next((row for k, row in rows if row['id'] == r['id']), None) or next((row for k, row in rows if k & keys), None)

    def calendar(self, account_ids, start, end, owner=(), writable=(), names=None, ahead=None):
        """Meetings that overlap [start, end), for the dashboard's Calendar: slim rows, soonest first. ahead: with what was read live
        of the days past what is stored (calendar_ahead.Found), by the same rules."""
        return [row for _, row in self._calendar(account_ids, start, end, owner, writable, names, ahead=ahead)]

    def _calendar(self, account_ids, start, end, owner=(), writable=(), names=None, declined=False, ahead=None):
        """[(keys, row)] of the meetings that overlap [start, end), soonest first (calendar); declined keeps the ones the
        owner said no to.
        One that is on someone else's calendar shared with the owner, and that they aren't on, carries that
        person's first name (shared); one on both calendars shows once, as the owner's. One on a calendar the owner
        can change (`writable` account ids) without other people on it carries `edit`: its times for the form."""
        start, end = (dt.datetime.fromisoformat(str(v).replace('Z', '+00:00')) for v in (start, end))
        if start.tzinfo is None or end.tzinfo is None or not dt.timedelta(0) < end - start <= dt.timedelta(days=43):
            raise OwnerError('Use a window of at most 43 days, with time zones')  # a month's view (six weeks) in one ask
        start, end = start.astimezone(dt.timezone.utc).isoformat(), end.astimezone(dt.timezone.utc).isoformat()
        if not account_ids:
            return []
        with self.connect() as db:
            # by the meetings' own index (events_kind_calendar_event), not each account's events: +account_id keeps SQLite
            # off events_account_time, which walked every message of every account up to the week's end (some 80 ms)
            # The ones that began before the window, up to CALENDAR_RUNNING_DAYS back, and still run into it: end_at is
            # matched in SQL (a plain key, message_seal.ROUTING_KEYS). A row sealed before it was one shows no end_at
            # beside its sealed member until machine/store/plain_keys.py has been over it: those are read as well
            # and all are checked once opened.
            sql = ("SELECT id,account_id,source_id,title,occurred_at,metadata FROM events WHERE kind='calendar.event' AND deleted=0 "
                   'AND +account_id IN (' + ','.join('?' for _ in account_ids) + ') AND occurred_at>? AND occurred_at<%s? ORDER BY occurred_at,id')
            back = (dt.datetime.fromisoformat(start) - dt.timedelta(days=CALENDAR_RUNNING_DAYS)).isoformat()
            running = (sql % '=').replace(' ORDER BY', " AND (CAST(json_extract(metadata,'$.end_at') AS TEXT)>? OR (json_extract(metadata,'$.end_at') IS NULL "
                                          "AND json_extract(metadata,'$.mc1_sealed') IS NOT NULL)) ORDER BY")
            rows = [r for r in db.execute(running, (*account_ids, back, start, start)) if str(json.loads(r['metadata'] or '{}').get('end_at') or '') > start]
            rows = (rows + db.execute((sql % '') + ' LIMIT 300', (*account_ids, start, end)).fetchall())[:300]
        rows = [{**dict(r), 'metadata': json.loads(r['metadata'] or '{}')} for r in rows]
        rows = ahead.join(rows) if ahead else rows
        owner = {str(e).lower() for e in owner if e}
        rooms, kept, room_names = calendar_rooms(self.connect)
        found = []
        for r in rows:
            m = r['metadata']
            guests = [a for a in m.get('attendees') or [] if isinstance(a, dict)]
            booked = [a for a in guests if a.get('resource') or calendar_room(a, rooms, kept)]
            attendees = [a for a in guests if not any(a is b for b in booked)]  # a booked room isn't a guest: it shows under Where
            where = [n for n in dict.fromkeys(room_name(a, room_names) for a in booked if a.get('responseStatus') != 'declined') if n]
            shared = m.get('access') == 'shared_read_only'
            mine = owner | {str(m.get('credential_account') or '').lower()}
            me = next((a for a in attendees if (str(a.get('email') or '').lower() in mine if shared else a.get('self'))), {})
            if me.get('responseStatus') == 'declined' and not declined:
                continue  # a meeting the owner said no to isn't on their day
            theirs = not calendar_owned(m, owner)
            url = m.get('source_url')
            people = [str(a.get('displayName') or a.get('email') or '')[:80] for a in attendees if a is not me and (a.get('displayName') or a.get('email'))]
            met = [{'name': str(a.get('displayName') or '')[:80], 'email': str(a.get('email') or '')[:120],
                    **({'declined': True} if a.get('responseStatus') == 'declined' else {})}
                   for a in attendees if a is not me and (a.get('displayName') or a.get('email'))]
            organizer = m.get('organizer') or {}
            if (organizer.get('displayName') and str(organizer.get('email') or '').lower() not in mine and not (organizer.get('self') and not shared)
                    and str(organizer.get('email') or '').lower() not in {w['email'].lower() for w in met if w['email']}):  # on the guest list too: once
                people.append(str(organizer['displayName'])[:80])
                met.append({'name': str(organizer['displayName'])[:80], 'email': str(organizer.get('email') or '')[:120]})
            begins, ends, span = r['occurred_at'], m.get('end_at') or r['occurred_at'], all_day_span(m)
            if span:  # all day: midnight to midnight on its own dates in the owner's zone (day, until: the dates themselves)
                begins, ends = (dt.datetime.combine(dt.date.fromisoformat(d), dt.time(), local_tz()).astimezone(dt.timezone.utc).isoformat() for d in span)
            found.append((theirs, shared, calendar_keys(m, r['title'], r['occurred_at'], m.get('end_at')), {
                'id': r['id'], 'account_id': r['account_id'], 'title': str(r['title'])[:300], 'start': begins,
                'end': ends, 'all_day': bool(m.get('all_day')), **({'day': span[0], 'until': span[1]} if span else {}),
                'location': str(m.get('location') or '')[:200], 'guests': sum(1 for a in attendees if a is not me),
                **({'rooms': [n[:120] for n in where if n.casefold() not in str(m.get('location') or '').casefold()][:4]} if where else {}),
                'people': list(dict.fromkeys(people))[:20], 'with': met, 'shared': ((names or {}).get(r['account_id']) or calendar_owner_name(m)) if theirs else None,
                'url': url if isinstance(url, str) and urllib.parse.urlsplit(url).scheme == 'https' else None,
                **({'files': files} if (files := event_files(m)) else {}),  # the invite's files, as links
                **({'edit': dict(zip(('start', 'end', 'all_day'), calendar_edit_times(m)))}
                   if r['account_id'] in writable and not calendar_guests(m, owner) else {})}))
        # Who it's with, by name: the invite's name, else the Graph's for that address, else the address
        unnamed = {w['email'].lower() for f in found for w in f[3]['with'] if not w['name'] and w['email']}
        known = {}
        if unnamed:
            try:
                with self.connect() as db:
                    known = {r[0][6:]: r[1] for r in db.execute("SELECT id,name FROM graph_nodes WHERE kind='person' AND id IN (SELECT 'email:' || value FROM json_each(?))",
                                                                (json.dumps(sorted(unnamed)),)) if r[1] and '@' not in r[1]}
            except sqlite3.OperationalError:
                known = {}
        for f in found:
            row, keys, out = f[3], set(), []
            for w in row['with']:
                key = w['email'].lower() or w['name']
                if key not in keys:
                    keys.add(key)
                    out.append({**w, 'name': w['name'] or known.get(w['email'].lower(), '')})
            row['with'] = out[:20]
            row['people'] = list(dict.fromkeys(w['name'] or w['email'] for w in out))[:20]
        self._calendar_links([f[3] for f in found])
        try:  # a meeting with notes or a transcript added to it says so (by whom, when): its details show them
            with self.connect() as db:
                noted = meeting_notes.added_for(db, [f[3]['id'] for f in found])
        except sqlite3.OperationalError:
            noted = {}
        for f in found:
            f[3].update(noted.get(f[3]['id'], {}))
        for f in found:
            for w in f[3]['with']:
                w.pop('declined', None)
        # The owner's own copy first, so a meeting on their calendar and a shared one shows once, as theirs
        seen, result = set(), []
        for theirs, shared, keys, row in sorted(found, key=lambda f: (f[0], f[1])):
            if keys & seen:
                continue
            seen |= keys
            result.append((keys, row))
        return sorted(result, key=lambda x: (x[1]['start'], x[1]['id']))

    def _personal_projects(self, db, nodes):
        """Which of these project nodes are surely the owner's Personal ones: off any board, at least PERSONAL_MIN
        messages filed under them came from Personal accounts, and at least PERSONAL_SHARE of those from a Work or
        Personal account did. A client project with a mail or two to a personal address is not."""
        pids = sorted({int(n.split(':', 1)[1]) for n in nodes if str(n).startswith('project:') and str(n).split(':', 1)[1].isdigit()})
        if not pids:
            return set()
        sides = {a.get('id'): graph.account_side(a) for a in ((getattr(self, 'config', None) or {}).get('accounts') or [])
                 if isinstance(a, dict) and a.get('id')}
        if 'board_id' in {r[1] for r in db.execute('PRAGMA table_info(projects)')}:
            pids = [r[0] for r in db.execute('SELECT id FROM projects WHERE board_id IS NULL AND id IN (SELECT value FROM json_each(?))', (json.dumps(pids),))]
        count = collections.defaultdict(collections.Counter)
        for pid, account, n in db.execute('SELECT ep.project_id,e.account_id,COUNT(*) FROM event_projects ep JOIN events e ON e.id=ep.event_id '
                                          'WHERE ep.project_id IN (SELECT value FROM json_each(?)) GROUP BY 1,2', (json.dumps(pids),)):
            count[pid][sides.get(account)] += n
        return {f'project:{pid}' for pid, c in count.items()
                if c['personal'] >= PERSONAL_MIN and c['personal'] >= PERSONAL_SHARE * (c['personal'] + c['work'])}

    def _calendar_links(self, rows):
        """The Graph behind each meeting, for links in its details: each guest the Graph knows gets their node
        (`node_id` on `with`), and the meeting carries its organizations and open projects (`orgs`, `projects`:
        [{node_id, name}]): the ones it is on, and those of its people. Guesses (probable) are left out. Only what
        the Graph already shows the owner."""
        ids = [r['id'] for r in rows]
        if not ids:
            return
        try:
            with self.connect() as db:
                found = db.execute(
                    'SELECT g.event_id,n.id,n.kind,n.name,n.info,o.id org_id,o.name org_name FROM graph_events g JOIN graph_nodes n ON n.id=g.node_id '
                    "LEFT JOIN graph_nodes o ON n.kind='person' AND o.kind='org' AND o.id=json_extract(n.info,'$.org') "
                    "WHERE g.probable=0 AND (n.kind IN ('person','org') OR n.kind='project' AND json_extract(n.info,'$.closed_at') IS NULL) AND g.event_id IN (SELECT value FROM json_each(?)) "
                    'ORDER BY n.strength DESC', (json.dumps(ids),)).fetchall()
                people = sorted({r['id'] for r in found if r['kind'] == 'person'})
                # The open projects its people are on, and the ones its own signal was filed under
                # each person's links to projects only, by the links' own key, then those projects: left to itself SQLite
                # asked every project about every guest
                on_people = db.execute("SELECT l.a,l.b,p.name FROM graph_links l CROSS JOIN projects p ON p.id=CAST(substr(l.b,9) AS INTEGER) "
                                       "WHERE l.kind='project' AND p.closed_at IS NULL AND l.a IN (SELECT value FROM json_each(?)) "
                                       "AND l.b>='project:' AND l.b<'project;' AND l.b='project:'||p.id ORDER BY p.id",
                                       (json.dumps(people),)).fetchall() if people else []
                filed = db.execute("SELECT e.event_id,'project:'||p.id,p.name FROM event_projects e JOIN projects p ON p.id=e.project_id "
                                   'WHERE p.closed_at IS NULL AND e.event_id IN (SELECT value FROM json_each(?))', (json.dumps(ids),)).fetchall()
                rooms = graph.resources(db)
        except sqlite3.OperationalError:
            return  # no Graph yet
        per, projects_of = collections.defaultdict(list), collections.defaultdict(list)
        # A guest the invite gave no name: the Graph's name for their node, the one it shows on their page (not only
        # an email:<address> node's, as calendar_events looks up, but a person who has this address among theirs)
        named = {r['id']: str(r['name'])[:80] for r in found if r['kind'] == 'person' and r['name'] and '@' not in r['name']}
        accounts = {a.get('id'): a for a in ((getattr(self, 'config', None) or {}).get('accounts') or []) if isinstance(a, dict)}
        for r in found:
            per[r['event_id']].append(r)
        for who, node, name in on_people:
            projects_of[who].append((node, name))
        pending, doubtful = [], {}  # each meeting's projects; per meeting, the ones only its guests brought that may be Personal
        for row in rows:
            emails, orgs, projects, theirs, outside = {}, {}, {}, {}, 0
            for event_id, node, name in filed:
                if event_id == row['id']:
                    projects.setdefault(node, name)
            for r in per.get(row['id'], ()):
                if r['kind'] == 'person' and r['id'] in rooms:
                    continue
                if r['kind'] == 'person':
                    info = json.loads(r['info'] or '{}')
                    for i in (info.get('identifiers') or [r['id']]):
                        if str(i).startswith('email:'):
                            emails.setdefault(str(i)[6:].lower(), r['id'])
                    if r['org_id'] and r['org_name']:
                        orgs.setdefault(r['org_id'], r['org_name'])
                    outside += not info.get('colleague')
                    for node, name in projects_of.get(r['id'], ()):
                        theirs.setdefault(node, [name, 0, False])
                        theirs[node][1] += 1
                        theirs[node][2] = theirs[node][2] or not info.get('colleague')
                elif r['kind'] == 'org':
                    orgs.setdefault(r['id'], r['name'])
                else:
                    projects.setdefault(r['id'], r['name'])
            # A project of its people is what the meeting is about when several of them are on it together, or when it is
            # one outside guest's and they are the only one: a teammate on every project doesn't make each one this meeting's.
            # Never one of the owner's Personal projects on a Work meeting, or through teammates alone: teammates end up
            # on the owner's own projects (a reply in a team chat thread filed under a home project). Filed with the
            # meeting, it shows all the same.
            work = graph.account_side(accounts.get(row.get('account_id')) or {}) == 'work'
            for node, (name, many, outsider) in sorted(theirs.items(), key=lambda kv: -kv[1][1]):
                if (many >= 2 or (outsider and outside == 1)) and node not in projects:
                    projects[node] = name
                    if work or not outsider:
                        doubtful.setdefault(row['id'], set()).add(node)
            out, nodes = [], {}
            for w in row['with']:
                if 'email:' + w['email'].lower() in rooms:
                    continue  # a meeting room the Graph knows is one: not someone it's with
                if emails.get(w['email'].lower()):
                    w['node_id'] = emails[w['email'].lower()]
                    w['name'] = w['name'] or named.get(w['node_id'], '')
                    if w['node_id'] in nodes:  # one person with two addresses on the invite: once, by the one that's coming
                        kept = nodes[w['node_id']]
                        if kept.get('declined') and not w.get('declined'):
                            kept, w = w, kept
                            out[out.index(w)] = nodes[kept['node_id']] = kept
                        kept['name'] = kept.get('name') or w.get('name') or ''  # and by the name either address gave
                        continue
                    nodes[w['node_id']] = w
                out.append(w)
            if len(out) != len(row['with']):
                gone = {w['email'].lower() for w in row['with']} - {w['email'].lower() for w in out}
                row['guests'] = max(0, row['guests'] - len(gone))
                row['with'] = out
            row['people'] = list(dict.fromkeys(w['name'] or w['email'] for w in out))[:20]
            if orgs:
                row['orgs'] = [{'node_id': k, 'name': str(v)[:80]} for k, v in orgs.items()][:6]
            if projects:
                pending.append((row, projects))
        # Only the projects that came through the guests alone onto a Work or teammates-only meeting are checked
        personal = set()
        if doubtful:
            try:
                with self.connect() as db:
                    personal = self._personal_projects(db, set().union(*doubtful.values()))
            except sqlite3.OperationalError:
                personal = set()
        for row, projects in pending:
            shown = [{'node_id': k, 'name': str(v)[:80]} for k, v in projects.items() if k not in (personal & doubtful.get(row['id'], set()))][:6]
            if shown:
                row['projects'] = shown

    def slack_deleted(self, account_id):
        """Slack messages kept from before 2026-12-28 with Slack's own words for a deleted one ("This message was
        deleted.") as if that were an edit: deleted, so what they said before goes from their earlier readings too."""
        with self.connect() as db:
            rows = db.execute("SELECT source_id,metadata FROM events WHERE kind='slack.message' AND account_id=? AND deleted=0", (account_id,)).fetchall()
            return [tombstone(db, account_id, r['source_id']) for r in rows if json.loads(r['metadata'] or '{}').get('subtype') == 'tombstone']

    def slack_absent(self, account_id, channel_id, since, until, page, thread=''):
        """The stamps of a Slack conversation's stored messages between two stamps that Slack's page of them (page: its
        stamps) no longer has: its top-level messages, or a thread's replies."""
        from machine.store import conversation  # it reads this store
        anchor = {'kind': 'slack.message', 'account_id': account_id, 'metadata': {'channel_id': channel_id}}
        start = dt.datetime.fromtimestamp(float(since), dt.timezone.utc).replace(microsecond=0).isoformat()
        found = []
        with self.connect() as db:
            for row in conversation.slack_rows(db, anchor, start):
                m = json.loads(row['metadata'] or '{}')
                ts = str(m.get('message_ts') or '')
                if not ts or m.get('sent_echo'):
                    continue  # just sent from here: Slack's own copy is still to come
                if float(ts) > float(until):
                    break
                reply = conversation.slack_reply_to(m)
                if float(ts) >= float(since) and ts not in page and (reply == thread if thread else not reply or m.get('subtype') == 'thread_broadcast'):
                    found.append(ts)
        return found

    def name_slack_titles(self, account_id, ids=None):
        """Writes stored Slack titles again with people's names in place of member ids ("#DM U02AB3CD4: hi" becomes
        "#DM Sam Lee: hi"): all of them, or those of the messages with these members (a name just learned). The content
        hash stays (slack_raw_title): no message looks new or edited for it."""
        changed = 0
        with self.connect() as db:
            rows = db.execute("SELECT id,title,body,metadata FROM events WHERE kind='slack.message' AND account_id=? AND deleted=0", (account_id,)).fetchall()
            found = []
            for r in rows:
                m = json.loads(r['metadata'] or '{}')
                on = set(graph.slack_members_on(m)) | {x[0] for x in graph.SLACK_MENTION.findall(str(r['body'] or ''))}
                if ids is not None and not on & set(ids):
                    continue
                if not graph.slack_title_unnamed(r['title']):
                    continue
                found.append((r, m, on))
            names = graph.slack_names(db, {u for _, _, on in found for u in on})
            seal = self.sealer.seal if self.protected else (lambda value: value)
            for r, m, _ in found:
                title = graph.slack_title(m.get('channel_name'), html.unescape(str(r['body'] or '')), names)
                if title != r['title']:
                    # not a version: the same message, its Slack ids now shown as names
                    db.execute('UPDATE events SET title=? WHERE id=?', (seal(title), r['id']))
                    changed += 1
        return changed

    def add_ai_request(self, account, key, stamp, title, text, meta):
        with self.connect() as db:
            return add_ai_request(db, account, key, stamp, title, text, meta)
