"""Standalone owner-approved LinkedIn initials, separate from the welcome sequence and Inbox replies.

The existing authenticated reader owns all LinkedIn reads and writes. This module owns the durable jobs:
one recipient, one immutable draft and one confirmation attempt. An uncertain attempt is only verified.
No collector checkpoints or unread state change here.
"""
import hashlib
import json
import re

import abilities
import linkedin_welcome
import timeutil
from machine.owner_error import OwnerError

PROFILE = re.compile(r'[A-Za-z0-9_-]{1,160}')
MEMBER = re.compile(r'urn:li:fsd_profile:[A-Za-z0-9_-]+')
TOKEN = re.compile(r'[A-Za-z0-9:_-]{1,120}')


def ensure(db):
    db.execute('''CREATE TABLE IF NOT EXISTS linkedin_initial_jobs(
        token TEXT PRIMARY KEY, account TEXT NOT NULL, owner TEXT NOT NULL, slug TEXT NOT NULL,
        member TEXT NOT NULL, kind TEXT NOT NULL, body TEXT NOT NULL, conversation TEXT,
        context_hash TEXT NOT NULL, revision TEXT NOT NULL, created_at TEXT NOT NULL,
        confirm_started INTEGER NOT NULL DEFAULT 0, confirmed_at TEXT, state TEXT NOT NULL,
        receipt TEXT, UNIQUE(account,member))''')


def digest(value):
    return hashlib.sha256(json.dumps(value, sort_keys=True, ensure_ascii=False, separators=(',', ':')).encode()).hexdigest()


def account(config, key, writing=True):
    found = linkedin_welcome.account(config, key)
    if not isinstance(key, str) or not key or not found or found['id'] != key or writing and not abilities.actions_on(found):
        raise OwnerError('This LinkedIn connection cannot send.')
    return found


def context(reader, profile, owner):
    if not PROFILE.fullmatch(str(profile)) or not MEMBER.fullmatch(str(owner)):
        raise OwnerError('Use an exact LinkedIn profile and owner.')
    code, out, _ = reader('initial-context', '--profile', profile, '--expected-owner', owner)
    if code or not isinstance(out, dict) or out.get('error') or out.get('complete') is not True:
        raise OwnerError('The LinkedIn profile and history could not be checked completely.')
    p, history = out.get('profile') or {}, out.get('messages')
    if out.get('owner') != owner or p.get('slug') != profile or not MEMBER.fullmatch(str(p.get('member'))):
        raise OwnerError('The LinkedIn profile or owner changed.')
    if not isinstance(history, list) or any(not isinstance(m, dict) or not isinstance(m.get('urn'), str) or
            not isinstance(m.get('text'), str) or not isinstance(m.get('fromMe'), bool) or
            not isinstance(m.get('at'), (int, float)) for m in history):
        raise OwnerError('The LinkedIn history is incomplete.')
    conversation = out.get('conversation')
    if conversation is not None and (not isinstance(conversation, str) or
            not conversation.startswith('urn:li:msg_conversation:(' + owner + ',')):
        raise OwnerError('The LinkedIn conversation belongs to another owner.')
    if p.get('relationship') not in (None, 'connected', 'invited'):
        raise OwnerError('The LinkedIn connection state could not be checked.')
    return out


def context_hash(found):
    return digest({'owner': found['owner'], 'profile': found['profile'], 'conversation': found.get('conversation'),
                   'messages': sorted(found['messages'], key=lambda m: (m['at'], m['urn']))})


def view(row):
    return {k: row[k] for k in ('token', 'account', 'owner', 'slug', 'member', 'kind', 'body', 'conversation',
                               'revision', 'confirm_started', 'confirmed_at', 'state')} | {
        'receipt': json.loads(row['receipt']) if row['receipt'] else None}


def load(db, token):
    ensure(db)
    row = db.execute('SELECT * FROM linkedin_initial_jobs WHERE token=?', (token,)).fetchone()
    if not row:
        raise OwnerError('This LinkedIn initial has no saved draft.')
    return row


def prepare(connect, config, args, reader=None):
    key, owner, profile, body, token = (args.get(k) for k in ('account', 'owner', 'profile', 'body', 'token'))
    li = account(config, key)
    if not TOKEN.fullmatch(str(token)) or not isinstance(body, str) or not body.strip() or body != body.strip() or len(body) > 8000:
        raise OwnerError('Use a send ID and a nonempty LinkedIn message of at most 8000 characters.')
    with connect() as db:
        ensure(db)
        prior = db.execute('SELECT * FROM linkedin_initial_jobs WHERE token=?', (token,)).fetchone()
        if prior:
            if (prior['account'], prior['owner'], prior['slug'], prior['body']) != (key, owner, profile, body):
                raise OwnerError('This send ID already belongs to another draft.')
            return view(prior)
    reader = reader or linkedin_welcome.Reader(config, li)
    found = context(reader, profile, owner)
    p = found['profile']
    if p['relationship'] == 'invited':
        raise OwnerError('This person already has a pending invitation.')
    kind = 'message' if p['relationship'] == 'connected' else 'invite'
    if kind == 'message' and not found.get('conversation'):
        raise OwnerError('The existing one-to-one conversation could not be found.')
    if kind == 'invite' and found.get('conversation'):
        raise OwnerError('This person already has a conversation. Check it before sending an invitation.')
    if kind == 'invite' and (len(body) > 200 or body != ' '.join(body.split())):
        raise OwnerError('An invitation note is a single paragraph of at most 200 characters.')
    revision = digest({'token': token, 'account': key, 'owner': owner, 'member': p['member'], 'kind': kind,
                       'body': body, 'context': context_hash(found)})
    with connect() as db:
        db.execute('BEGIN IMMEDIATE')
        ensure(db)
        if db.execute('SELECT 1 FROM linkedin_initial_jobs WHERE account=? AND member=?', (key, p['member'])).fetchone():
            raise OwnerError('This person already has a saved initial. Verify that existing job.')
        db.execute('''INSERT INTO linkedin_initial_jobs(token,account,owner,slug,member,kind,body,conversation,
            context_hash,revision,created_at,state) VALUES(?,?,?,?,?,?,?,?,?,?,?,'prepared')''',
            (token, key, owner, profile, p['member'], kind, body, found.get('conversation'), context_hash(found), revision, timeutil.now()))
        return view(load(db, token))


def receipt_matches(row, out):
    if not isinstance(out, dict) or out.get('state') != 'sent':
        return False
    if (out.get('token'), out.get('owner'), out.get('member'), out.get('body')) != (
            row['token'], row['owner'], row['member'], row['body']):
        return False
    if row['kind'] == 'message':
        return out.get('conversation') == row['conversation'] and isinstance(out.get('message'), str) and out['message'].startswith('urn:li:msg_message:')
    return out.get('profile') == row['slug'] and isinstance(out.get('status'), int) and 200 <= out['status'] < 300


def status(connect, config, token, reader=None):
    with connect() as db:
        row = load(db, token)
        if not row['confirm_started'] or row['state'] == 'sent':
            return view(row)
    li = account(config, row['account'], writing=False)
    reader = reader or linkedin_welcome.Reader(config, li)
    code, out, _ = reader('initial-status', '--send-id', row['token'])
    if code or not receipt_matches(row, out):
        return view(row)
    with connect() as db:
        db.execute("UPDATE linkedin_initial_jobs SET state='sent',receipt=? WHERE token=?", (json.dumps(out), token))
        return view(load(db, token))


def confirm(connect, config, args, reader=None):
    with connect() as db:
        row = load(db, args.get('token'))
    if args.get('revision') != row['revision']:
        raise OwnerError('This LinkedIn draft changed. Nothing was sent.')
    if row['confirm_started']:
        # A lost HTTP response cannot submit another write. The caller uses the status action to reconcile.
        return view(row)
    li = account(config, row['account'])
    reader = reader or linkedin_welcome.Reader(config, li)
    found = context(reader, row['slug'], row['owner'])
    if context_hash(found) != row['context_hash']:
        raise OwnerError('The LinkedIn profile or conversation changed. Nothing was sent.')
    with connect() as db:
        db.execute('BEGIN IMMEDIATE')
        changed = db.execute("UPDATE linkedin_initial_jobs SET confirm_started=1,confirmed_at=?,state='uncertain' "
                             'WHERE token=? AND confirm_started=0', (timeutil.now(), row['token'])).rowcount
        if not changed:
            return view(load(db, row['token']))
    command = ('invite', '--profile', row['slug'], '--note', row['body']) if row['kind'] == 'invite' else (
        'send', '--conversation', row['conversation'], '--text', row['body'])
    # The reader rechecks /me and the exact recipient inside its existing shared browser lease before one POST.
    try:
        code, out, _ = reader(*command, '--expected-owner', row['owner'], '--expected-recipient', row['member'],
                              '--initial-profile', row['slug'], '--expected-history', row['context_hash'],
                              '--send-id', row['token'], '--yes', '--json')
    except (OSError, RuntimeError):
        out = None
    with connect() as db:
        if isinstance(out, dict) and out.get('sent') == 'skipped':
            db.execute("UPDATE linkedin_initial_jobs SET state='skipped',receipt=? WHERE token=?", (json.dumps(out), row['token']))
    return status(connect, config, row['token'], reader)
