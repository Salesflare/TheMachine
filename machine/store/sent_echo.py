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

import graph
from timeutil import now
from machine.kinds import KINDS, SENDS, SENT_IDS

LAYER = 2

ECHO = 'sent:'                        # a kept send's source_id until its synced copy takes its place
FALLBACK = dt.timedelta(minutes=10)   # a send without a provider id matches a synced copy this close in time
OWN = {'from_me': True, 'from': 'You', 'sender_display': 'You', 'sender_id': None,
       'sender_identity': 'authenticated_account_owner', 'sender_display_source': 'authenticated_account_owner'}
PLACE = ('chat_id', 'chat_name', 'chat_kind', 'conversation_id', 'group', 'source_url', 'account_handle', 'transport',
         'coverage', 'file_id', 'comment_id', 'doc_title', 'provider', 'owned', 'quoted', 'mime', 'join_url')


def _mid(value):
    """A Message-ID as both sides keep it: no angle brackets, any case."""
    return str(value or '').strip().strip('<>').strip().lower()


FIELD = re.compile(r'\{([^{}]+)\}')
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


def whatsapp_ref(key):
    """The same opaque reference on the confirmed send and its stored message."""
    return _digest(key) if key and key.startswith('whatsapp:') else ''


def _thread(kind, m):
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
        meta = {'channel_id': channel, 'channel_name': m.get('channel_name') if same else (thread.get('channel_name') or 'DM ' + str(action.get('user_id') or '')),
                'conversation_type': m.get('conversation_type') if same else ('channel' if thread and not thread.get('dm') else 'dm'),
                'user_id': (account or {}).get('user_id'), 'bot_id': None, 'subtype': None, 'message_ts': ts,
                'thread_ts': str(thread.get('ts') or ts), 'edited_at': None, 'reply_count': 0, 'latest_reply': None, 'truncated': False,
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


def kept_copy(db, account, event):
    """The row of a kept send this synced message is the copy of (events.claim_sent makes them one message, the
    source's), or None. Bounded: one lookup per provider id it carries, and for a send without one the few kept
    sends of its conversation (FALLBACK)."""
    meta = event.get('metadata')
    keys = synced_keys(event['kind'], meta, event['source_id'])
    if not keys or (KINDS.get(event['kind']) or {}).get('send') in TURN or str(event['source_id']).startswith(ECHO):
        return None
    marks = ','.join('?' * len(keys))
    row = db.execute(f'SELECT id FROM events WHERE account_id=? AND source_id IN ({marks}) LIMIT 1',
                     (account, *[ECHO + _digest(k) for k in sorted(keys)])).fetchone()
    if not row and meta.get('from_me') is not False:
        start = ECHO + '~' + _digest(_thread(event['kind'], meta), 24) + ':'
        at = dt.datetime.fromisoformat(str(event['occurred_at']).replace('Z', '+00:00'))
        said = ' '.join(str(event.get('body') or '').split())
        for r in db.execute('SELECT id,body,occurred_at FROM events WHERE account_id=? AND source_id>=? AND source_id<? AND kind=? '
                            'ORDER BY occurred_at LIMIT 20', (account, start, start[:-1] + ';', event['kind'])):
            when = dt.datetime.fromisoformat(str(r['occurred_at']).replace('Z', '+00:00'))
            if abs(when - at) <= FALLBACK and said and ' '.join(str(r['body'] or '').split()).removeprefix('You: ') == said.removeprefix('You: '):
                row = r
                break
    return row['id'] if row else None


def synced_first(db, event):
    """Whether a sync brought this send's copy in before it was kept: a message of its kind in the last FALLBACK that
    carries its provider id, or (none named) says the same in the same conversation. Bounded: the last few minutes."""
    since = (dt.datetime.fromisoformat(event['occurred_at']) - FALLBACK).isoformat()
    said, key, thread = ' '.join(str(event['body']).split()), event['metadata']['sent_echo']['key'], _thread(event['kind'], event['metadata'])
    for r in db.execute('SELECT source_id,body,metadata FROM events WHERE account_id=? AND kind=? AND occurred_at>=? AND source_id NOT LIKE ? '
                        'ORDER BY occurred_at DESC LIMIT 50', (event['account_id'], event['kind'], since, ECHO + '%')):
        m = json.loads(r['metadata'] or '{}')
        if key and key in synced_keys(event['kind'], m, r['source_id']):
            return True
        if not key and ' '.join(str(r['body'] or '').split()) == said and _thread(event['kind'], m) == thread:
            return True
    return False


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
    if send not in TURN:
        with store.connect() as db:
            if db.execute('SELECT 1 FROM events WHERE account_id=? AND source_id=?', (event['account_id'], event['source_id'])).fetchone():
                return None  # kept already (a send confirmed again)
            if synced_first(db, event):
                return None  # a quick sync brought it in already
        event['reviewed'] = True
    store.commit_page(event['account_id'], None, [event], record_sync=False)
    with store.connect() as db:
        kept = db.execute('SELECT id FROM events WHERE account_id=? AND source_id=?', (event['account_id'], event['source_id'])).fetchone()
    if kept and send in TURN:
        store.read_through(kept['id'])  # read up to the owner's own turn, when it was up to date before
    return kept['id'] if kept else None


def status(db, suggestion_id):
    """Where a reply sent from the reply window is (message_reply_status): sending, sent (with when), or not_sent."""
    job = db.execute('SELECT status,error,updated_at,message_id,whatsapp_ack FROM action_jobs WHERE suggestion_id=? ORDER BY created_at DESC LIMIT 1',
                     (suggestion_id,)).fetchone()
    if not job:
        return {'state': 'sending'}
    if job['status'] == 'sent':
        ref = whatsapp_ref(job['message_id'])
        return {'state': 'sent', 'at': job['updated_at'], **({'send_ref': ref} if ref else {}),
                **({'delivery': 'sent'} if job['whatsapp_ack'] else {})}
    if job['status'] in ('failed', 'blocked', 'cancelled'):
        return {'state': 'not_sent', 'error': job['error'] or ''}
    return {'state': 'sending'}
