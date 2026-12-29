"""The owner's Inbox choices, linked by the same thread key as the Inbox list."""
import json
import uuid

import timeutil
from machine import kinds as kinds_registry
from machine import todo_states
from machine.store import archive_on_done, inbox_threads, thread_snoozes


CHATS = kinds_registry.of(family=kinds_registry.CHAT)
MAIL_KINDS = kinds_registry.of(family=kinds_registry.MAIL)  # which mailboxes can be archived in: archive_on_done.accounts


def ensure(db):
    db.execute("""CREATE TABLE IF NOT EXISTS inbox_state(
        id TEXT PRIMARY KEY, thread TEXT NOT NULL, account_id TEXT NOT NULL,
        event_id INTEGER NOT NULL, message_at TEXT NOT NULL,
        latest_id INTEGER NOT NULL, latest_at TEXT NOT NULL,
        state TEXT NOT NULL, until TEXT, at TEXT NOT NULL, source TEXT NOT NULL,
        decisions TEXT NOT NULL, previous_id TEXT, ended_at TEXT, ended_by TEXT, ended_event INTEGER)""")
    db.execute('CREATE UNIQUE INDEX IF NOT EXISTS inbox_state_active ON inbox_state(thread) WHERE ended_at IS NULL')
    db.execute('CREATE INDEX IF NOT EXISTS inbox_state_filter ON inbox_state(state,until,latest_id) WHERE ended_at IS NULL')
    db.execute('CREATE INDEX IF NOT EXISTS inbox_state_latest ON inbox_state(state,latest_at,latest_id) WHERE ended_at IS NULL')
    db.execute('CREATE INDEX IF NOT EXISTS inbox_state_history ON inbox_state(thread,at)')
    for column in ('event_id', 'latest_id', 'ended_event'):  # a deletion goes by the message
        db.execute(f'CREATE INDEX IF NOT EXISTS inbox_state_{column} ON inbox_state({column})')
    if 'seen_at' not in {r[1] for r in db.execute('PRAGMA table_info(inbox_state)')}:
        db.execute('ALTER TABLE inbox_state ADD COLUMN seen_at TEXT')  # a thread back from snooze, opened since


def get(db, thread):
    return db.execute('SELECT * FROM inbox_state WHERE thread=? AND ended_at IS NULL', (thread,)).fetchone()


def active(db, threads):
    """{thread: its row (get)} for many threads, in one read."""
    return {r['thread']: r for r in db.execute(
        'SELECT * FROM inbox_state WHERE ended_at IS NULL AND thread IN (SELECT value FROM json_each(?))', (json.dumps(list(threads)),))}


def status(row, stamp):
    if row is None or row['state'] == 'snoozed' and row['until'] <= stamp:
        return 'open'
    return row['state']


def returned(row, stamp):
    """The snooze ran out with nothing newer in the thread: it sits in Inbox at the time it came back, as Gmail's."""
    return bool(row and row['state'] == 'snoozed' and row['latest_at'] < row['until'] <= stamp)


def came_back(db, thread):
    """The thread's last Inbox snooze, ended by someone else writing (ingest) and not opened since: the thread reads as
    new until opened, as a new message's does. None once a newer choice was made or it was opened."""
    row = db.execute('SELECT * FROM inbox_state WHERE thread=? ORDER BY at DESC LIMIT 1', (thread,)).fetchone()
    if row and row['ended_by'] == 'incoming' and row['state'] == 'snoozed' and not row['seen_at']:
        return row
    return None


def seen(db, row, stamp):
    """The owner opened a thread back from snooze: it no longer reads as new."""
    if row and not row['seen_at'] and (returned(row, stamp) or row['ended_by'] == 'incoming'):
        db.execute('UPDATE inbox_state SET seen_at=? WHERE id=?', (stamp, row['id']))


def end(db, row, stamp, why, event_id=None):
    if row:
        db.execute('UPDATE inbox_state SET ended_at=?,ended_by=?,ended_event=? WHERE id=?',
                   (stamp, why, event_id, row['id']))
        thread_snoozes.end_inbox_move(db, row['id'], stamp, why)
        archive_on_done.ended(db, row['id'], why, stamp)


def put(db, thread, row, state, until, stamp, source, decisions, previous=None, move=True):
    """move: whether the mailbox follows. False when the owner is asked about it first (archive_on_done)."""
    end(db, previous, stamp, 'replace')
    choice = 'inbox-' + uuid.uuid4().hex
    db.execute("""INSERT INTO inbox_state(id,thread,account_id,event_id,message_at,latest_id,latest_at,state,until,at,source,decisions,previous_id)
                  VALUES(?,?,?,?,?,?,?,?,?,?,?,?,?)""",
               (choice, thread, row['account_id'], row['id'], row['occurred_at'], row['id'], row['occurred_at'],
                state, until, stamp, source, json.dumps(decisions), previous['id'] if previous else None))
    if move and row['kind'] == 'gmail.message':
        meta = inbox_threads._meta(row)
        if meta.get('thread_id'):  # source_id is the connector's Gmail message id
            anchor = db.execute('SELECT source_id FROM events WHERE id=?', (row['id'],)).fetchone()[0]
            thread_snoozes.inbox_move(db, choice, row['account_id'], meta['thread_id'], state, until, stamp, anchor,
                                     previous['id'] if previous else None)
    return choice


LATEST = ('SELECT ' + ','.join('e.' + c for c in inbox_threads.COLUMNS.split(',')) +
          ',s.until FROM inbox_state s JOIN events e ON e.id=s.latest_id '
          'WHERE s.ended_at IS NULL AND s.state=:state AND e.deleted=0 '
          'AND s.account_id IN (SELECT value FROM json_each(:accounts)) '
          'AND e.kind IN (SELECT value FROM json_each(:kinds)) ')
# Keep each sort and cursor on its own index. Construct statements once from fixed fragments.
LATEST_QUERIES = {
    ('snoozed', False): LATEST + 'AND s.until>:after ORDER BY s.until,s.latest_id LIMIT :limit',
    ('snoozed', True): LATEST + 'AND s.until>:after AND (s.until,s.latest_id)>(:at,:id) ORDER BY s.until,s.latest_id LIMIT :limit',
    ('done', False): LATEST + 'ORDER BY s.latest_at DESC,s.latest_id DESC LIMIT :limit',
    ('done', True): LATEST + 'AND (s.latest_at,s.latest_id)<(:at,:id) ORDER BY s.latest_at DESC,s.latest_id DESC LIMIT :limit',
}


def latest(db, state, accounts, kinds, before=None, after=None, limit=-1):
    """Indexed state rows joined to the newest message, never the messages of every closed thread."""
    at, event_id = before or (None, None)
    return db.execute(LATEST_QUERIES[state, before is not None],
                      {'state': state, 'accounts': json.dumps(accounts), 'kinds': json.dumps(kinds),
                       'after': after, 'at': at, 'id': event_id, 'limit': limit})


def woke(db, before, stamp):
    """Elapsed snoozes use their wake time as their Inbox position until something newer happens in the thread."""
    fields = ','.join('e.' + c for c in inbox_threads.COLUMNS.split(','))
    return db.execute(f'SELECT {fields},s.until AS sort_at FROM inbox_state s JOIN events e ON e.id=s.latest_id '
                      'WHERE s.ended_at IS NULL AND s.state=\'snoozed\' AND e.deleted=0 AND s.until<=? '
                      'AND (s.until,s.latest_id)<(?,?) ORDER BY s.until DESC,s.latest_id DESC',
                      (stamp, *(before or ('9999', 0))))


def decision(store, db, suggestion_id, choice, source, result, decision_id):
    """Mirror owner's To-do decisions, within the decision's transaction. Snoozing a to-do snoozes only the to-do,
    never its conversation: only the Inbox's own Snooze does that (InboxApp.inbox_change). The last to-do done closes
    an email conversation, never a chat: a chat goes on, and stays in the Inbox until it is marked done there."""
    config = store.config or {}
    if config.get('inbox') is False or source not in ('dashboard', 'telegram') or result.get('duplicate'):
        return
    if choice not in ('complete', 'accept', 'reopen', 'undo'):
        return
    stamp, asks, closed = timeutil.now(), archive_on_done.on(config), []
    for thread, row in inbox_threads.todo_threads(db, suggestion_id):
        previous = get(db, thread)
        if choice == 'complete' and result['status'] == todo_states.COMPLETED:
            if row['kind'] not in CHATS and not inbox_threads.linked(db, row, todo_states.OPEN) and not _new_since(store, db, suggestion_id, row):
                # One snoozed in the Inbox is out of Gmail's inbox already: only its label goes, as ever
                move = not asks or bool(previous and previous['state'] == 'snoozed' and row['kind'] == 'gmail.message')
                made = put(db, thread, row, 'done', None, stamp, 'todo', [decision_id], previous, move)
                if not move and row['kind'] in MAIL_KINDS:
                    closed.append((made, row))
        elif previous and (choice in ('reopen', 'undo') or result.get('unsnoozed')):
            end(db, previous, stamp, 'undo')
    if closed and (said := archive_on_done.done(store, db, suggestion_id, decision_id, closed, source, stamp)):
        result['archive'] = said


def _new_since(store, db, suggestion_id, row):
    """Whether the thread's newest message is someone else's, waits for its check and isn't what the to-do was about: it
    came in after it, the owner may not have seen it, and Done would take it out of Gmail's inbox too."""
    if row['history'] or row['analyzed_version'] >= row['version'] or db.execute(
            'SELECT 1 FROM ref_suggestion_events WHERE suggestion_id=? AND ref=?', (suggestion_id, row['id'])).fetchone():
        return False
    return not _owners(store, row['kind'], inbox_threads._meta(row))


def _owners(store, kind, meta):
    from machine.store.review import intercom_admin_ids, owner_wrote
    from machine import own_addresses
    accounts = (store.config or {}).get('accounts', [])
    return owner_wrote(kind, meta, store.owner_user_ids, intercom_ids=intercom_admin_ids(accounts),
                       primary=own_addresses.mail_primaries(accounts))


def end_todo_snoozes(db):
    """Conversations under Snoozed only because a to-do on them was snoozed outside the Inbox (the mirror before
    to-do snoozes stopped moving conversations) come out, and a mail thread moved with them returns. Ones snoozed in
    the Inbox stay."""
    stamp = timeutil.now()
    for row in db.execute("SELECT * FROM inbox_state WHERE ended_at IS NULL AND state='snoozed' AND (source='todo' "
                          "OR source='undo' AND decisions<>'[]' AND decisions NOT LIKE '%\"inbox-%')").fetchall():
        end(db, row, stamp, 'todo')


def end_todo_chats(db):
    """Chats under Done only because their last to-do was done (the mirror before chats stayed in the Inbox) come back."""
    stamp = timeutil.now()
    for row in db.execute("SELECT s.* FROM inbox_state s JOIN events e ON e.id=s.event_id WHERE s.ended_at IS NULL AND s.state='done' "
                          "AND s.source='todo' AND e.kind IN (SELECT value FROM json_each(?))", (json.dumps(CHATS),)).fetchall():
        end(db, row, stamp, 'todo')


def ingest(store, db, event, event_id):
    """One indexed lookup per changed conversation reading. Ordinary edits and outgoing messages never wake it."""
    config = store.config or {}
    if event['deleted'] or config.get('inbox') is False:
        return
    kind, meta = event['kind'], event['metadata']
    if kind not in inbox_threads.KINDS:
        return
    row = {**event, 'id': event_id}
    previous = get(db, inbox_threads.thread_id(inbox_threads._key(row, meta)))
    if not previous or (event['occurred_at'], event_id) <= (previous['message_at'], previous['event_id']):
        return
    if not inbox_threads.last_word(kind, meta, event['title']):
        return
    stamp = timeutil.now()
    if _owners(store, kind, meta):
        if (event['occurred_at'], event_id) > (previous['latest_at'], previous['latest_id']):
            db.execute('UPDATE inbox_state SET latest_id=?,latest_at=? WHERE id=?',
                       (event_id, event['occurred_at'], previous['id']))
    else:  # someone else wrote: the conversation is back in the Inbox; its to-dos under Later stay there till their time
        end(db, previous, stamp, 'incoming', event_id)


def gone(db, event_id, account_id, kind, meta):
    """The newest message of a conversation the owner snoozed or marked done was deleted at its source: the choice holds
    on the newest one left. It hung on a message no list shows, so the conversation was in none of them, not even
    once its snooze ran out. With no message left the choice ends."""
    if kind not in inbox_threads.KINDS:
        return
    row = {'id': event_id, 'account_id': account_id, 'kind': kind, 'metadata': meta}
    saved = get(db, inbox_threads.thread_id(inbox_threads._key(row, meta)))
    if not saved or saved['latest_id'] != event_id:
        return
    left = inbox_threads.check_now.thread_field(kind, meta) and inbox_threads._latest(db, row)
    if left:
        db.execute('UPDATE inbox_state SET latest_id=?,latest_at=? WHERE id=?', (left[0]['id'], left[0]['occurred_at'], saved['id']))
    else:
        end(db, saved, timeutil.now(), 'gone', event_id)


def end_gone(db):
    """The ones left on a deleted message before gone looked after them."""
    for r in db.execute('SELECT e.id,e.account_id,e.kind,e.metadata FROM inbox_state s JOIN events e ON e.id=s.latest_id '
                        'WHERE s.ended_at IS NULL AND e.deleted=1').fetchall():
        gone(db, r['id'], r['account_id'], r['kind'], inbox_threads._meta(r))


def became(db, old, new):
    """A message is part of another one now (an HD photo's second message): a conversation kept by it is kept by that one."""
    db.execute('UPDATE inbox_state SET event_id=CASE WHEN event_id=? THEN ? ELSE event_id END,latest_id=CASE WHEN latest_id=? THEN ? ELSE latest_id END '
               'WHERE event_id=? OR latest_id=?', (old, new, old, new, old, old))
