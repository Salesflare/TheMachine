"""A sent message kept at once (docs/help/people.md, the reply window): once a send went out (machine/app/action_runs.py, the
one path every approved message takes), it is stored as the conversation's own message right away, with the id the
provider gave for it, so it shows on reopen, after a reload and on other devices before any sync brings it in.

One path for every kind of send (machine/kinds.py SENDS; SENT_IDS has each one's ids, a test walks the registry):
- sent_key: the provider's id of the sent message, from the send's result (next_actions' transports: Slack's channel
  and ts, a WhatsApp, Telegram, Signal or Teams message id, a LinkedIn message URN, an X post or DM id, an Intercom
  part, a doc reply's id) or, for an email, its Message-ID and the mailbox's own id.
- synced_keys: the same ids read off a synced copy (each source's metadata). A copy the sync brings in later takes the
  kept one's place (claim, from Store.commit_page): the same row, now the source's, so it never shows twice.
- A send whose result names no id (a LinkedIn or X send confirmed without one) is matched on its conversation, its
  words and its time instead, within FALLBACK of when it went.
- An Intercom conversation is one event (its parts in its body): the reply is added to that conversation's own row as
  its newest part, and the next sync of the conversation, which has the part, replaces it in place.

What is kept is the owner's own words as sent, the provider's id, the record (to-do) it went from (job) and when: the
send's evidence (action_jobs) keeps the rest. Kept as reviewed: the owner's own send is no news to review; the synced
copy, when it comes, is reviewed as any synced message is."""
import datetime as dt
import hashlib
import json
import re

from machine.graph import core as graph
from timeutil import now
from machine import todo_states
from machine.kinds import KINDS, RECEIPT_SENDS, SENDS, SENT_IDS
from machine.sources import browser_history

LAYER = 2

ECHO = 'sent:'                        # a kept send's source_id until its synced copy takes its place
FALLBACK = dt.timedelta(minutes=10)   # maximum time after dispatch for a copy without a provider id
SKEW = dt.timedelta(seconds=1)       # some providers report whole seconds
SCAN = 50                            # recent candidates per account and kind
OWN = {'from_me': True, 'from': 'You', 'sender_display': 'You', 'sender_id': None,
       'sender_identity': 'authenticated_account_owner', 'sender_display_source': 'authenticated_account_owner'}
PLACE = ('chat_id', 'chat_name', 'chat_kind', 'conversation_id', 'group', 'source_url', 'account_handle', 'transport',
         'coverage', 'file_id', 'comment_id', 'doc_title', 'provider', 'owned', 'quoted', 'mime', 'join_url')


def _mid(value):
    """A Message-ID as both sides keep it: no angle brackets, any case."""
    return str(value or '').strip().strip('<>').strip().lower()


FIELD = re.compile(r'\{([^{}]+)\}')
MAIL = {k for k, v in KINDS.items() if v['send'] == 'email'}
TURN = {'intercom'}  # one event per conversation: the send is added to it as its newest part


def sent_key(action, job, result):
    """The provider's id of what this send put out, '' when its result named none (a stand-in made of the job's id)."""
    if action.get('kind') == 'email':
        mid = _mid(result.get('rfc_message_id') or job.get('rfc_message_id'))
        return 'mid:' + mid if mid else 'id:' + str(result.get('message_id') or '') if result.get('message_id') else ''
    if action.get('kind') in TURN:
        return 'intercom:' + str(action.get('conversation_id') or '')
    found = str(result.get('message_id') or '')
    return '' if not found or found.endswith(':' + str(job['id'])) else found


def synced_keys(kind, metadata, source_id=''):
    """The provider ids a synced message carries, as sent_key gives them; none for a kind nothing sends."""
    send = (KINDS.get(kind) or {}).get('send')
    if send not in SENT_IDS or not isinstance(metadata, dict):
        return set()
    found = set()
    for form in SENT_IDS[send]:  # each form whose fields the copy has all of
        said = {f: _mid(metadata.get(f)) if f == 'message-id' else str(source_id if f == 'source_id' else metadata.get(f) or '')
                for f in FIELD.findall(form)}
        if all(said.values()):
            found.add(FIELD.sub(lambda m: said[m.group(1)], form))
    return found


def _digest(text, n=40):
    return hashlib.sha256(str(text).encode()).hexdigest()[:n]


def job_ref(job):
    return _digest('job:' + job) if job else ''


def refs(kind, meta, source):
    """Opaque references for the dashboard's temporary bubble; no provider ids need to leave the store."""
    job = meta.get('sent_job') or (meta.get('sent_echo') or {}).get('job')
    return list(filter(None, [job_ref(job), *(_digest(k) for k in sorted(synced_keys(kind, meta, source)))]))


def _thread(kind, m):
    if kind == 'slack.message' and m.get('channel_id') and m.get('thread_ts') in (None, '', m.get('message_ts')):
        return 'sl:' + m['channel_id']  # a top-level message belongs to the channel
    return graph.thread_key(kind, m)[0] or next((f'{k}:{m[k]}' for k in ('chat_id', 'conversation_id', 'comment_id') if m.get(k)), '')


def source_id(kind, m, key, job_id):
    """Where a kept send waits for its synced copy: by its provider id, else by its conversation and job."""
    return ECHO + (_digest(key) if key else '~' + _digest(_thread(kind, m), 24) + ':' + str(job_id))


def _kind(send, answered, account):
    """The kind the send's copy has in the account it went from: the answered message's when that account's is it."""
    service = (account or {}).get('service')
    if answered['account_id'] == (account or {}).get('id') or (KINDS.get(answered['kind']) or {}).get('service') == service:
        return answered['kind']
    return next((k for k, v in KINDS.items() if v['send'] == send and v.get('service') == service), answered['kind'])


def _raw(key):
    """The provider's own message id at the end of a key ('slack:C1:17.2' is 17.2); a LinkedIn URN whole."""
    return key if key.startswith('urn:') else key.rsplit(':', 1)[-1]


def echo(action, job, result, answered, account, at):
    """The sent message as its conversation keeps it (an event for commit_page), or None when it can't be placed.
    answered: the message the send answered or followed up (its record's evidence, metadata read), in that
    conversation; account: the account it went from; at: when it went (ISO)."""
    send, body = action['kind'], str(action.get('body') or '')
    key, m = sent_key(action, job, result), dict(answered['metadata'] or {})
    kind = _kind(send, answered, account)
    sent = {'job': job['id'], 'key': key}
    if send in TURN:
        name, stamp = 'You', int(dt.datetime.fromisoformat(at).timestamp())
        roles = dict(m.get('author_roles') or {})
        roles[name] = 'team'
        admin = str((account or {}).get('reply_admin_id') or (account or {}).get('admin_id') or '')
        meta = {**m, 'author_roles': roles, 'last_author_type': 'admin', 'last_admin_id': admin, 'updated_at': stamp, 'sent_echo': sent}
        return {**{k: answered[k] for k in ('account_id', 'source_id', 'kind', 'title')}, 'occurred_at': at, 'deleted': False,
                'body': str(answered.get('body') or '') + f'\n{stamp} · {name} · comment: {body}', 'metadata': meta}
    if send == 'email':
        threaded = bool(action.get('in_reply_to'))
        meta = {'from': (account or {}).get('email') or '', 'to': ', '.join(action.get('to') or []), 'cc': ', '.join(action.get('cc') or []),
                'date': '', 'message-id': '<' + key[4:] + '>' if key.startswith('mid:') else '', 'in-reply-to': action.get('in_reply_to') or '',
                'references': action.get('references') or '', 'labels': ['SENT'],
                **({'thread_id': m['thread_id']} if threaded and m.get('thread_id') and kind == answered['kind'] else {})}
        title = str(action.get('subject') or answered.get('title') or '')
    elif send == 'slack':
        channel, ts = (key.split(':')[1:] + ['', ''])[:2] if key else (m.get('channel_id'), '')
        thread = action.get('thread') or {}
        same = m.get('channel_id') == channel
        # a DM by its other person's id, as Slack's sync stores it ("DM U0…"): the answered message's metadata comes
        # with names shown (slack_named), and a DM kept by name alone has no one left to follow up with
        meta = {'channel_id': channel, 'channel_name': ('DM ' + m['dm_user_id'] if m.get('dm_user_id') else m.get('channel_name')) if same
                else (thread.get('channel_name') or 'DM ' + str(action.get('user_id') or '')),
                'conversation_type': m.get('conversation_type') if same else ('channel' if thread and not thread.get('dm') else 'dm'),
                'user_id': (account or {}).get('user_id'), 'bot_id': None, 'subtype': None, 'message_ts': ts,
                'thread_ts': str(thread.get('ts') or action.get('thread_ts') or ts), 'edited_at': None, 'reply_count': 0, 'latest_reply': None, 'truncated': False,
                **({'slack_connect': True} if same and m.get('slack_connect') else {})}
        title = ('#' + str(meta['channel_name'] or '') + ': ' + (body.splitlines()[0] if body else '(message)'))[:1000]
    else:
        meta = {**{k: m[k] for k in PLACE if k in m}, **OWN}
        if key:
            meta['message_id'] = _raw(key)
            if send == 'signal' and meta['message_id'].isdigit():
                meta['sent_at'] = int(meta['message_id'])
            if send == 'telegram' and meta['message_id'].isdigit():
                meta['message_id'] = int(meta['message_id'])
            if send == 'x' and kind == 'x.mention':
                meta['tweet_id'] = meta.pop('message_id')
            if send == 'doc_reply':
                meta['reply_id'] = meta.pop('message_id')
        if send == 'x' and kind == 'x.mention':
            meta['in_reply_to_id'] = action.get('reply_to')
        title = f"{m.get('chat_name') or ''}: {body.splitlines()[0] if body else ''}"[:1000] if send == 'teams' else str(answered.get('title') or '')
        if send == 'doc_reply':
            body = 'You: ' + body
    meta['sent_echo'] = sent
    return {'account_id': action['account_id'], 'source_id': source_id(kind, meta, key, job['id']), 'kind': kind, 'occurred_at': at,
            'title': title, 'body': body[:40000], 'metadata': meta, 'deleted': False}


def _time(value):
    return dt.datetime.fromisoformat(value.replace('Z', '+00:00'))


def _body(text):
    return ' '.join(str(text or '').split())


def _dispatch(db, job, default):
    row = db.execute("SELECT at FROM action_states WHERE job_id=? AND state='sending' ORDER BY rowid DESC LIMIT 1", (job,)).fetchone()
    return min(_time(row['at']), _time(default)) if row else _time(default)


def _row(row):
    return dict(row, metadata=json.loads(row['metadata'] or '{}'))


def _matches(local, synced, owner_slack_ids, start):
    """Exact receipt first. Without one, only owned messages with the same thread and text after dispatch qualify."""
    from machine.store.review import own_message
    m, kind = synced['metadata'], synced['kind']
    if local['kind'] != kind or local['account_id'] != synced['account_id']:
        return False
    job = local['metadata']['sent_echo']
    if m.get('sent_job'):
        return m['sent_job'] == job['job']
    if job.get('id') and job['id'] == synced['source_id']:
        return True
    if job['key']:
        return job['key'] in synced_keys(kind, m, synced['source_id'])
    thread, said = _thread(kind, local['metadata']), _body(local['body'])
    if not thread or not said or not own_message(synced, owner_slack_ids) or thread != _thread(kind, m) or said != _body(synced['body']):
        return False
    at = _time(synced['occurred_at'])
    return start - SKEW <= at <= start + FALLBACK


def _local_rows(db, account, kind, prefix):
    return db.execute('SELECT * FROM events WHERE account_id=? AND kind=? AND source_id>=? AND source_id<? AND deleted=0 '
                      'ORDER BY occurred_at DESC,id DESC LIMIT ?', (account, kind, prefix, prefix[:-1] + ';', SCAN))


def mailbox_id(db, job):
    """The mailbox's own id of an email that went out. Gmail may give a sent email another Message-ID than the one it went with; this id stays."""
    row = db.execute("SELECT message_id FROM action_jobs WHERE id=? AND status='sent'", (job,)).fetchone()
    return str(row['message_id'] or '') if row else ''


def kept_copy(db, account, event, owner_slack_ids):
    """Claim each new synced source once; re-reading it must not consume the next identical send."""
    kind, m, source = event['kind'], event['metadata'], event['source_id']
    send = (KINDS.get(kind) or {}).get('send')
    if event['deleted'] or str(source).startswith(ECHO) or send not in SENT_IDS or send in TURN:
        return None
    if db.execute('SELECT 1 FROM events WHERE account_id=? AND source_id=?', (account, source)).fetchone():
        return None
    for key in sorted(synced_keys(kind, m, source)):
        if row := db.execute('SELECT id,metadata FROM events WHERE account_id=? AND kind=? AND source_id=? AND deleted=0',
                             (account, kind, ECHO + _digest(key))).fetchone():
            return row
    if kind in MAIL:
        for job in db.execute("SELECT rfc_message_id FROM action_jobs WHERE status='sent' AND message_id=?", (source,)):
            if row := db.execute('SELECT id,metadata FROM events WHERE account_id=? AND kind=? AND source_id=? AND deleted=0',
                                 (account, kind, ECHO + _digest('mid:' + _mid(job['rfc_message_id'])))).fetchone():
                return row
    if thread := _thread(kind, m):
        prefix = ECHO + '~' + _digest(thread, 24) + ':'
        for row in _local_rows(db, account, kind, prefix):
            local = _row(row)
            start = _dispatch(db, local['metadata']['sent_echo']['job'], local['occurred_at'])
            if _matches(local, event, owner_slack_ids, start):
                return row
    return None


def synced_copy(db, local, owner_slack_ids, taken=(), linked_only=False):
    """The source's copy of a kept send, including one already present before the send was kept."""
    job = local['metadata']['sent_echo']
    if local['kind'] in MAIL and 'id' not in job:
        job['id'] = mailbox_id(db, job['job'])
    at = _time(local['occurred_at'])
    start = _dispatch(db, job['job'], local['occurred_at'])
    # An exact id can also recover a delayed confirmation of a send.
    since = min(at, start) - (FALLBACK if job['key'] else SKEW)
    until = max(at, start) + FALLBACK
    rows = db.execute('SELECT * FROM events WHERE account_id=? AND kind=? AND occurred_at BETWEEN ? AND ? AND deleted=0 '
                      'AND source_id NOT LIKE ? AND ' + browser_history.SHOWN.format(e='events') + ' ORDER BY occurred_at,id LIMIT ?',
                      (local['account_id'], local['kind'], since.isoformat(), until.isoformat(), ECHO + '%', SCAN))
    for r in rows:
        candidate = _row(r)
        if r['id'] not in taken and (not linked_only or job['key'] or candidate['metadata'].get('sent_job')) \
                and _matches(local, candidate, owner_slack_ids, start):
            return r
    return None


def present(db, rows, owner_slack_ids):
    """Show legacy duplicate copies as one without changing any stored evidence."""
    locals_, prefixes, found, taken = {}, set(), {}, set()
    for r in rows:
        source = r['source_id']
        if not source.startswith(ECHO):
            continue
        locals_[r['id']] = r
        if source.startswith(ECHO + '~'):
            prefix = (r['account_id'], r['kind'], source.rsplit(':', 1)[0] + ':')
            if prefix not in prefixes:  # include the other sends even when they are on another page
                prefixes.add(prefix)
                locals_.update((peer['id'], peer) for peer in _local_rows(db, *prefix))
    for r in sorted(locals_.values(), key=lambda r: (r['source_id'].startswith(ECHO + '~'), r['occurred_at'], r['id'])):
        if copy := synced_copy(db, _row(r), owner_slack_ids, taken):
            found[r['id']] = dict(copy)
            taken.add(copy['id'])
    return list({r['id']: r for r in (found.get(r['id'], r) for r in rows)}.values()), found


def keep(store, config, action, job, result):
    """Keeps a send that went out (action_runs, once its job is 'sent') as its conversation's message: the event id, or
    None when it has no conversation here (no message of that kind among its record's evidence) or is already kept."""
    send = action.get('kind')
    if send not in SENDS or send not in SENT_IDS:
        return None
    accounts = config.get('accounts', [])
    account = next((a for a in accounts if a.get('id') == action.get('account_id')), None)
    with store.connect() as db:
        row = db.execute('SELECT event_ids,account_ids FROM suggestions WHERE id=?', (job['suggestion_id'],)).fetchone()
    if not row:
        return None
    ids, where = json.loads(row['event_ids'] or '[]'), json.loads(row['account_ids'] or '[]')
    found = [e for e in store.events(list(dict.fromkeys([*where, action['account_id']])), event_ids=[i for i in ids if isinstance(i, int)])
             if (KINDS.get(e['kind']) or {}).get('send') == send] if ids else []
    if not found:
        return None
    answered = found[0]  # newest first
    at = now()
    event = echo(action, job, result, answered, account, at)
    if event is None:
        return None
    if send in TURN:
        with store.connect() as db:
            if intercom_synced(db, action, job['id'], answered, account, at):
                return None
    else:
        with store.connect() as db:
            if db.execute('SELECT 1 FROM events WHERE account_id=? AND source_id=?', (event['account_id'], event['source_id'])).fetchone():
                return None  # kept already (a send confirmed again)
            if copy := synced_copy(db, event, store.owner_user_ids):
                meta = json.loads(copy['metadata'])
                if not meta.get('sent_job'):
                    store.update_event_details(db, copy['id'], {**meta, 'sent_job': job['id']})
                return None  # a quick sync brought it in already
        event['reviewed'] = True
    store.commit_page(event['account_id'], None, [event], record_sync=False)
    with store.connect() as db:
        kept = db.execute('SELECT id FROM events WHERE account_id=? AND source_id=?', (event['account_id'], event['source_id'])).fetchone()
    if kept and send in TURN:
        store.read_through(kept['id'])  # read up to the owner's own turn, when it was up to date before
    return kept['id'] if kept else None


def intercom_synced(db, action, job_id, row, account, at):
    """Intercom sync replaces one conversation row. Check the latest reply by the sending admin, not any team turn."""
    from machine.store.message_view import intercom_turns
    m = row['metadata']
    last = m.get('team_reply') or {}
    if last.get('id'):
        return bool(db.execute("SELECT 1 FROM action_jobs WHERE id=? AND status='sent' AND message_id=?",
                               (job_id, f"intercom:{action['conversation_id']}:{last['id']}")).fetchone())
    admin = str(action.get('admin_id') or (account or {}).get('reply_admin_id') or (account or {}).get('admin_id') or '')
    if not admin or str(last.get('admin_id')) != admin or not (stamp := last.get('at')):
        return False
    start = _dispatch(db, job_id, at).timestamp()
    return start - 1 <= stamp <= start + FALLBACK.total_seconds() and any(
        t['role'] == 'team' and not t.get('note') and t['from'] == last.get('name')
        and _time(t['occurred_at']).timestamp() == stamp and _body(t['body']) == _body(action.get('body'))
        for t in intercom_turns(m, row['body'], row['occurred_at'])
    )


def _reply_copy(db, job, account, anchor, owner_slack_ids):
    """Find a sent reply even if it synced behind the viewer's paging cursor."""
    action = json.loads(job['payload'])
    if not anchor or not account or (KINDS.get(anchor['kind']) or {}).get('send') != action.get('kind'):
        return None
    answered = _row(anchor)
    if action['kind'] in TURN:
        m = answered['metadata']
        if str(m.get('conversation_id')) != str(action.get('conversation_id')):
            return None
        if (m.get('sent_echo') or {}).get('job') == job['id'] or intercom_synced(db, action, job['id'], answered, account, job['updated_at']):
            return anchor['id']
        return None
    local = echo(action, job, job, answered, account, job['updated_at'])
    row = db.execute('SELECT id FROM events WHERE account_id=? AND source_id=? AND deleted=0',
                     (local['account_id'], local['source_id'])).fetchone()
    if row:
        return row['id']  # event_views checks for duplicates already in the store
    copy = synced_copy(db, local, owner_slack_ids, linked_only=True)
    return copy['id'] if copy else None


def reply_copy(db, job, accounts, owner_slack_ids, event):
    action = json.loads(job['payload'])
    account = next((a for a in accounts if a['id'] == action.get('account_id')), None)
    anchor = db.execute('SELECT events.* FROM events JOIN suggestions s ON s.id=? WHERE events.id=? AND events.deleted=0 '
                        'AND events.id IN (SELECT value FROM json_each(s.event_ids)) AND ' + browser_history.SHOWN.format(e='events'),
                        (job['suggestion_id'], int(event))).fetchone()
    return _reply_copy(db, dict(job), account, anchor, owner_slack_ids)


def recent_replies(db, anchor, accounts, owner_slack_ids):
    """Recent approved sends in this conversation, including ones outside the first page around an older source."""
    from machine.store.inbox_threads import conversation_id, sent_rows
    key = conversation_id(anchor)
    if not key:
        return []
    since = (_time(now()) - dt.timedelta(minutes=15)).isoformat()
    out = []
    for job in db.execute("""SELECT * FROM action_jobs WHERE updated_at>=? AND status IN ('queued','sending','uncertain','sent')
                             ORDER BY updated_at DESC LIMIT 32""", (since,)):
        action = json.loads(job['payload'])
        # An altered From or a forward is a separate send, not a bubble in this account's thread.
        if not action.get('reply_event') or action.get('account_id') != anchor['account_id'] or (
                action['kind'] == 'email' and not action.get('in_reply_to')):
            continue
        source = db.execute('SELECT id,kind,account_id,metadata FROM events WHERE id=? AND deleted=0 AND ' +
                            browser_history.SHOWN.format(e='events'), (action['reply_event'],)).fetchone()
        if conversation_id(source) != key:
            continue
        if job['status'] == 'sent':
            if eid := reply_copy(db, job, accounts, owner_slack_ids, source['id']):
                out.append({'event': eid})
        else:
            out.append({'sid': job['suggestion_id'], 'rev': job['revision'], 'anchor': source['id'], 'kind': source['kind'],
                        **({'chat': _row(source)['metadata'].get('chat_name') or ''} if action['kind'] != 'email' else {}),
                        'body': action.get('body', ''), 'occurred_at': job['updated_at'], 'from': 'You', 'pend': 'sending'})
    included = {r['event'] for r in out if 'event' in r}
    out.extend({'event': eid} for eid in sent_rows(db, anchor) if eid not in included)
    return out


def todo_replies(db, ids, job_id=None):
    """The last linked send still applicable to each requested to-do, read together for the dashboard."""
    if not ids:
        return {}
    rows = db.execute("""SELECT s.id,s.status,s.closed_decision_id,s.outcome,d.id marker,j.id checked,j.feedback reason
                         FROM json_each(?) wanted JOIN suggestions s ON s.id=wanted.value
                         JOIN decisions d ON d.rowid=(SELECT max(rowid) FROM decisions WHERE suggestion_id=s.id AND
                              ((id>='reply-sent:' AND id<'reply-sent;') OR (id>='reply-wait:' AND id<'reply-wait;')))
                         LEFT JOIN decisions j ON j.id='reply-checked:'||substr(d.id,12)
                         WHERE NOT EXISTS(SELECT 1 FROM decisions WHERE suggestion_id=s.id AND rowid>d.rowid AND
                              id<>'handled:reply:'||substr(d.id,12) AND
                              (choice IN ('complete','reject','undo','reopen','not_done','accept','other') OR id GLOB 'update:*'))""",
                      (json.dumps(ids),))
    result = {}
    for row in rows:
        prefix, job = row['marker'].split(':', 1)
        sid = row['id']
        if job_id is not None and job_id != job:
            continue
        if row['status'] == todo_states.COMPLETED and row['closed_decision_id'] == 'handled:reply:' + job:
            state = 'done'
        elif row['status'] not in todo_states.OPEN:
            continue
        elif prefix == 'reply-wait':
            if json.loads(row['outcome'] or '{}').get('state') != 'waiting':
                continue
            state = 'waiting'
        else:
            state = 'open' if row['checked'] else 'checking'
        result[sid] = {'todo_id': sid, 'todo_state': state, **({'todo_reason': row['reason']} if row['reason'] else {})}
    return result


def status(db, suggestion_id, accounts=(), owner_slack_ids=(), event=None):
    """Where a reply sent from the reply window is (message_reply_status): sending, sent (with when), or not_sent."""
    from machine.store import send_later
    job = db.execute('SELECT * FROM action_jobs WHERE suggestion_id=? ORDER BY created_at DESC LIMIT 1',
                     (suggestion_id,)).fetchone()
    if not job:
        return {'state': 'sending'}
    if job['status'] == 'sent':
        action = json.loads(job['payload'])
        send = action.get('kind')
        key = sent_key(action, dict(job), dict(job)) if send not in TURN else ''
        result = {'state': 'sent', 'at': job['updated_at'], 'job_ref': job_ref(job['id']),
                  **({'send_ref': _digest(key)} if key else {})}
        if job['whatsapp_ack'] or (send in RECEIPT_SENDS and send != 'whatsapp'):
            result['delivery'] = 'sent'
        if event is not None and (eid := reply_copy(db, job, accounts, owner_slack_ids, event)):
            result['event_id'] = eid
        if sid := action.get('reply_todo'):
            result.update(todo_replies(db, [sid], job['id']).get(sid, {}))
        return result
    if send_later.owner_cancelled(db, job):
        return {'state': 'cancelled'}
    option = send_later.cancel_option(job, json.loads(job['payload']).get('kind'))
    if job['status'] in ('failed', 'blocked', 'cancelled'):
        return {'state': 'not_sent', 'error': job['error'] or '', **option}
    return {'state': 'sending', **option}
