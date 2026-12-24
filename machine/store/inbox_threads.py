"""Indexed thread identity and evidence shared by the Inbox list and Inbox decisions."""
import hashlib
import json

from machine.people import bounces
from machine.todos import check_now
from machine.people import follow_ups
from machine import mail_senders
from machine.shared_graph import private as shared_graph_private
from machine import kinds as kinds_registry
from machine.sources.gmail import machine_notice
from machine.store.review_wait import NO_REPLY


THREAD_IDS = 200   # a thread's newest messages that its to-do is looked up by
EMAIL = 'email'
# The conversations: every mail and chat kind, but a teammate's shared messages (fleet.*)
KINDS = tuple(k for k in (*kinds_registry.of(family=kinds_registry.MAIL), *kinds_registry.of(family=kinds_registry.CHAT))
              if not k.startswith('fleet.'))

COLUMNS = 'id,account_id,kind,occurred_at,title,metadata,history,analyzed_version,version'


def thread_id(value):
    return hashlib.sha256(repr(value).encode()).hexdigest()[:12]


def _meta(row):
    if isinstance(row['metadata'], dict):
        return row['metadata']
    try:
        found = json.loads(row['metadata'] or '{}')
    except (TypeError, ValueError):
        return {}
    return found if isinstance(found, dict) else {}


def _automated(kind, meta, title=''):
    """No person wrote it to the owner: the gates Graph sharing and follow-ups use, the Machine's own notices, spam
    and trash. A reaction is passed over too (follow_ups.automated): it never says who wrote last, nor is a row's text.
    Nor is mail only to a program (_to_programs)."""
    return (shared_graph_private.automated_message(meta) or follow_ups.automated(meta) or machine_notice(kind, meta)
            or bool({'SPAM', 'TRASH'} & set(meta.get('labels') or ())) or _to_programs(kind, meta, title))


def _to_programs(kind, meta, title):
    """Mail that went to programs only, nobody who could answer: every address in To and Cc is a no-reply or a mail
    system's (review_wait.NO_REPLY, bounces.system_sender: never a person), or it is an unsubscribe the owner's mail
    app sent from their mailbox (mail_senders.list_unsubscribes' rule). A shared address (billing@, marketing@) or a
    relay to a person (an Intercom reply address) is someone who reads it, so it stays."""
    if check_now.source_group(kind) != EMAIL:
        return False
    to = [a for field in ('to', 'cc') for _, a in mail_senders.addresses(meta.get(field))]
    return bool(to) and all(NO_REPLY.match(a) or bounces.system_sender(a) for a in to) or (
        mail_senders.unsubscribe_like(kind, meta) and mail_senders.unsubscribe_subject(title))


def last_word(kind, meta, title=''):
    """Whether this message can be its thread's last word: the one its row shows. The one place that decides it:
    the walk and an earlier page's check use it."""
    return not _automated(kind, meta, title)


THREAD_SQL = {
    'thread_id': "json_extract(metadata,'$.thread_id')",
    'conversation_id': "json_extract(metadata,'$.conversation_id')",
    'chat_id': "json_extract(metadata,'$.chat_id')",
    'channel_id': "json_extract(metadata,'$.channel_id')",
}
# A thread's messages from a point on, oldest or newest first: one whole query per key and order, made once here.
# +account_id: the thread key's index finds the thread's few messages; by account_id alone SQLite walked the whole
# account's messages in time order for each row (about a quarter second per thread on tens of thousands)
THREAD_QUERIES = {(key, order): f"SELECT {COLUMNS} FROM events WHERE +account_id=? AND deleted=0 AND " + sql + "=? "
                  "AND kind IN (SELECT value FROM json_each(?)) AND (occurred_at,id)>=(?,?) "
                  "ORDER BY occurred_at " + order + ",id " + order + " LIMIT ?"
                  for key, sql in THREAD_SQL.items() for order in ('ASC', 'DESC')}
# The same newest messages by id alone, and with the metadata a Slack thread is told by: what a row carries is opened
# (message_seal), so a row's 200 messages read in full only for their ids were most of the Inbox's time
THREAD_ID_QUERIES = {(key, what): THREAD_QUERIES[key, 'DESC'].replace(COLUMNS, what, 1) for key in THREAD_SQL for what in ('id', 'id,metadata')}

# The same ids for many threads of the same kinds in one read: ? the kinds, then [[account, thread value], ...]; each row
# a place in that list and its ids
MANY_THREAD_IDS = {key: "SELECT t.key,(SELECT json_group_array(id) FROM (SELECT id FROM events WHERE +account_id=json_extract(t.value,'$[0]') "
                   "AND deleted=0 AND " + sql + "=json_extract(t.value,'$[1]') "
                   "AND kind IN (SELECT value FROM json_each(?)) "
                   f"ORDER BY occurred_at DESC,id DESC LIMIT {THREAD_IDS})) FROM json_each(?) t"
                   for key, sql in THREAD_SQL.items()}


def _thread_query(db, row, field, since=('', 0), order='DESC', limit=THREAD_IDS):
    """Up to limit messages of row's thread (field: check_now.thread_field) at or after since, in this order."""
    return db.execute(THREAD_QUERIES[field[0], order], (row['account_id'], field[1], _same_kinds(row['kind']), *since, limit))


def _thread_id_query(db, row, field, what='id'):
    """_thread_query's newest messages with only these columns ('id', or 'id,metadata')."""
    return db.execute(THREAD_ID_QUERIES[field[0], what], (row['account_id'], field[1], _same_kinds(row['kind']), '', 0, THREAD_IDS))


def _same_kinds(kind):
    group = check_now.source_group(kind)
    return json.dumps([k for k in KINDS if check_now.source_group(k) == group])


def _key(row, meta):
    return check_now._thread_key(row['account_id'], row['kind'], meta, row['id'])


def conversation_id(row):
    """Owner dashboard key for rows of the same conversation."""
    if not row:
        return None
    m, kind = _meta(row), row['kind']
    key = (kind, _key(row, m))
    if kind == 'slack.message' and m.get('conversation_type') == 'dm' and (parent := m.get('thread_ts')) and parent != m.get('message_ts'):
        key += (parent,)
    return thread_id(key)


def sent_rows(db, anchor):
    """Keep recent sent copies within reach when a reply window is opened from a much older source."""
    from machine.store.conversation import slack_member
    m, kind = _meta(anchor), anchor['kind']
    field = check_now.thread_field(kind, m)
    if not field or kind == 'intercom.conversation':  # its own event already includes its turns
        return []
    found = []
    key = _key(anchor, m)
    for r in _thread_query(db, anchor, field):
        other = _meta(r)
        if r['kind'] == kind and (other.get('sent_job') or other.get('sent_echo')) and _key(r, other) == key and (
                kind != 'slack.message' or m.get('conversation_type') != 'dm' or slack_member(m, other)):
            found.append(r['id'])
            if len(found) == 20:
                break
    return found


def _latest(db, anchor):
    meta = _meta(anchor)
    key = _key(anchor, meta)
    field = check_now.thread_field(anchor['kind'], meta)
    rows = _thread_query(db, anchor, field) if field else [anchor]
    for row in rows:
        meta = _meta(row)
        if _key(row, meta) == key and last_word(row['kind'], meta, row['title']):
            return row, meta, key
    return None


def latest_of(db, anchors):
    """_latest for many conversations, {thread: (row, meta, key, its newest THREAD_IDS ids)}, in a few reads in all:
    each read may wait for the other work in the process, so one or more per conversation made the Inbox slow."""
    found, ids, keys, asked = {}, {}, {}, {}
    for anchor in anchors:
        meta = _meta(anchor)
        key = _key(anchor, meta)
        thread = thread_id(key)
        if thread in keys:
            continue
        keys[thread] = key
        if field := check_now.thread_field(anchor['kind'], meta):
            asked.setdefault((field[0], _same_kinds(anchor['kind'])), []).append((thread, [anchor['account_id'], field[1]]))
        else:
            ids[thread] = [anchor['id']]
    for (name, kinds), threads in asked.items():
        for place, newest in db.execute(MANY_THREAD_IDS[name], (kinds, json.dumps([t[1] for t in threads]))):
            ids[threads[place][0]] = json.loads(newest)
    for part in (slice(0, 1), slice(1, 20), slice(20, None)):  # nearly always the newest; older only past automated ones
        looked = {i: thread for thread, newest in ids.items() if thread not in found for i in newest[part]}
        rows = {r['id']: r for r in db.execute(f'SELECT {COLUMNS} FROM events WHERE id IN (SELECT value FROM json_each(?))',
                                               (json.dumps(list(looked)),))} if looked else {}
        for i, thread in looked.items():
            if thread in found or i not in rows:
                continue
            meta = _meta(rows[i])
            if _key(rows[i], meta) == keys[thread] and last_word(rows[i]['kind'], meta, rows[i]['title']):
                found[thread] = rows[i], meta, keys[thread], ids[thread]
    return found


def todo_threads(db, suggestion_id):
    """Each Inbox thread a to-do has direct evidence on, one indexed lookup per distinct thread."""
    seen = set()
    for row in db.execute(f'SELECT {COLUMNS} FROM events WHERE deleted=0 AND id IN '
                          "(SELECT value FROM json_each((SELECT event_ids FROM suggestions WHERE id=?)))", (suggestion_id,)):
        if row['kind'] not in KINDS or not last_word(row['kind'], _meta(row), row['title']):
            continue
        thread = thread_id(_key(row, _meta(row)))
        if thread not in seen:
            seen.add(thread)
            if found := _latest(db, row):
                yield thread, found[0]


def linked(db, row, statuses, suggestion_id=None, slack_thread=None):
    """To-dos on the Inbox thread, including older evidence than the row's preview window."""
    field = check_now.thread_field(row['kind'], _meta(row))
    group = check_now.source_group(row['kind'])
    kinds = [k for k in KINDS if check_now.source_group(k) == group]
    found = db.execute(
        '''SELECT s.id,s.status,s.snoozed_until,s.due,s.due_at FROM suggestions s
           WHERE s.status IN (SELECT value FROM json_each(:statuses))
           AND (:suggestion IS NULL OR s.id=:suggestion)
           AND EXISTS(SELECT 1 FROM ref_suggestion_events r JOIN events e ON e.id=r.ref
                      WHERE r.suggestion_id=s.id AND e.deleted=0
                      AND e.kind IN (SELECT value FROM json_each(:kinds))
                      AND CASE WHEN :path IS NULL THEN e.id=:event
                               ELSE e.account_id=:account AND json_extract(e.metadata,:path)=:thread END)
           ORDER BY s.created_at DESC,s.id''',
        {'statuses': json.dumps(statuses), 'kinds': json.dumps(kinds), 'event': row['id'], 'suggestion': suggestion_id,
         'account': row['account_id'], 'path': '$.' + field[0] if field else None,
         'thread': field[1] if field else None}).fetchall()
    return found if slack_thread is None else [todo for todo in found if _in_slack_thread(db, row, field, todo['id'], slack_thread)]


def _in_slack_thread(db, row, field, suggestion_id, wanted):
    """Whether a to-do has a message of this Slack thread, in row's channel. A message's stamps are sealed on a hosted
    Machine, so SQL can't compare them: the rows are read and decided here."""
    for event in db.execute(f'SELECT {COLUMNS} FROM events WHERE deleted=0 AND account_id=? AND id IN '
                            '(SELECT ref FROM ref_suggestion_events WHERE suggestion_id=?)', (row['account_id'], suggestion_id)):
        meta = _meta(event)
        if check_now.thread_field(event['kind'], meta) == field and str(meta.get('thread_ts') or meta.get('message_ts') or '') == str(wanted):
            return True
    return False
