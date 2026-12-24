"""Intercom: customer conversations in your Intercom workspace, and replies the owner approved.

Reading calls only GET /me, GET /conversations/<id>, GET /contacts/<id> and the conversation search (a read-only
POST); any other method or path is refused before the token is read. It never assigns, closes, tags or writes a note.
A to-do's run can also search contacts and read help articles (machine/sources/live_lookup.py), with the same token and as narrowly.

Replies (Replier) are the one write: POST /conversations/<id>/reply with type admin, message_type comment and the
admin_id of the person who signed in with Intercom for replies, plus the files on the approved draft (attachment_files,
the bytes themselves, never a web address), nothing else. They use their own token in their own
credential file (reply_credential), set only by enable_replies from that person's own sign-in. A token shared
through a Fleet (an account with "shared" from a grant) only ever reads. A reply goes out only after the owner
pressed Send on that exact text and those files (intercom_send.IntercomTransport).

Signed in with Intercom: the hosting control plane's Intercom app "The Machine" (its cloud/intercom.py), started on a
hosted Machine's account page or dashboard, or on a paired self-hosted Machine's dashboard (machine/fleet/core.py connect_start),
the token then sealed for that Machine alone. Its config, with the token in a credential file:
    {"id": "intercom", "service": "intercom", "transport": "api", "boundary": "work:Acme",
     "credential": "intercom", "poll_seconds": 600}
The credential file holds the token alone, or an INTERCOM_ACCESS_TOKEN= line (set "credential_variable").
Connecting reads the workspace from the token (GET /me) and keeps its ID and name, the admin and the region
(US, EU or Australia). Every sync checks the workspace and admin again, exactly. Connecting an account that
already has a workspace with a token from another workspace is refused: add that one as another account.

Coverage: conversations updated in the last `bootstrap_days` (7), read in frozen search windows whose cursor
commits with the conversations, newest first. Polls overlap six hours, the whole window is reread daily, and an expired
cursor replays its window. A window that takes longer than LIVE_EVERY makes way for new conversations and is read on in
turns with them (set_aside), so a workspace of any size catches up. After a time without a good read, the first one
starts where the last one ended (GAP_DAYS at most); what is over LATE_DAYS old by then is kept as history. Intercom returns at most 500 parts per conversation. The opening message keeps up
to 20,000 characters and the latest history fills the rest of a 40,000-character body; anything cut is
flagged. Attachments on received messages aren't collected. Each conversation keeps who it is assigned to (an admin, a
team, or nobody):
a to-do comes only from one assigned to the owner or to nobody, and closes when a teammate takes it (assistant.py
intercom_taken), or when someone on the team closed or answered it after the to-do was made, or before it but read in
only after it (handled_facts, Store.close_handled_intercom). The first sync after an update rereads the conversations of open to-dos once, so
those facts are there for them too (REREAD).
"""
import base64
import binascii
import datetime as dt
import hashlib
import html
import http.client
import json
import re
import time
import urllib.error
import urllib.parse
import urllib.request

from machine import google_links
from machine.mail_quotes import message_html
from machine.shared_accounts import received  # an account from a Fleet grant: someone else's token, read-only (plugin.received)

KINDS = {'intercom.conversation': 'Intercom'}
# How each kind reads in the message viewer (email, chat, notification or card) and the app its link opens in
# (machine/store/message_view.py; docs/adding-a-source.md, "How a message reads")
VIEWS = {'intercom.conversation': 'chat'}
APP = 'Intercom'
# For `assistant connect intercom`: the account it adds and what it asks (see docs/adding-a-source.md).
SETUP = {'label': 'Intercom', 'what': 'Customer conversations in your Intercom workspace.',
         'account': {'id': 'intercom', 'service': 'intercom', 'transport': 'api', 'boundary': 'work',
                     'credential': 'intercom', 'poll_seconds': 600},
         'note': 'Sign in with Intercom from Connections, + Add.',
         # What Sign in with Intercom answers with (the app The Machine, hosted or on a paired self-hosted Machine)
         'secret': 'Intercom access token',
         'account_page': 'source-intercom',
         # Always work, for the company the workspace names: connecting doesn't ask (connect() sets work:<workspace name>)
         'boundary': 'workspace',
         'hints': {'account_identity_mismatch': 'that token is for another Intercom workspace; add it as another account',
                   'intercom:HTTP_401': 'Intercom turned the sign-in down; sign in with Intercom again'}}
VERSION = '2.11'
# Intercom keeps each workspace in one region, with its own API and app address.
REGIONS = {'us': ('https://api.intercom.io', 'https://app.intercom.com'),
           'eu': ('https://api.eu.intercom.io', 'https://app.eu.intercom.com'),
           'au': ('https://api.au.intercom.io', 'https://app.au.intercom.com')}
OPENING, BODY, MAX_PARTS = 20000, 40000, 500
OVERLAP, FULL_EVERY, MAX_PAGES = 6 * 3600, 86400, 500
LIVE_EVERY = 300     # seconds an unfinished window may keep new conversations waiting before it is set aside (set_aside)
GAP_DAYS = 90        # after a time without a good read, how far back the first one starts at most
LATE_DAYS = 30       # a conversation that quiet by the time it comes in is history, never a to-do (as late mail)
OLDER_KEEP = 20      # stretches set aside; past it the two oldest are read as one
REREAD = 50  # open to-dos' conversations read again once, the first sync after handled_facts came (sync)
CONVERSATION = re.compile(r'/conversations/[0-9]{1,20}')
CONTACT = re.compile(r'/contacts/[0-9A-Za-z]{1,64}')
REPLY = re.compile(r'/conversations/([0-9]{1,20})/reply')
REPLY_FIELDS = {'type', 'admin_id', 'message_type', 'body'}
REPLY_BODY = 20000
REPLY_FILES = 10     # Intercom takes at most ten files on a reply
FILE_TIMEOUT = 120   # seconds a reply with files gets per step: up to 18 MB, a third more as base64


def readable(method, path):
    # Search is a read-only POST. No other POST or mutation is admitted.
    return (method == 'GET' and (path == '/me' or CONVERSATION.fullmatch(path) is not None or CONTACT.fullmatch(path) is not None)) or \
        (method == 'POST' and path == '/conversations/search')


def replies_on(account):
    """Replies are on: the owner's own sign-in gave a separate reply token and their admin id."""
    return (not received(account) and bool(account.get('reply_credential')) and account['reply_credential'] != account.get('credential')
            and re.fullmatch(r'[0-9]{1,20}', str(account.get('reply_admin_id') or '')) is not None)


def approved_files(sent, files):
    """What goes out is exactly the approved files (the draft's attachments: name, type, size, sha256), in their order:
    each one's bytes are hashed again here. One missing, added, renamed or changed, or any other field, is refused."""
    if not isinstance(sent, list) or len(sent) != len(files) or len(files) > REPLY_FILES:
        return False
    for item, file in zip(sent, files):
        if (not isinstance(item, dict) or set(item) != {'name', 'content_type', 'data'} or item['name'] != file['name']
                or item['content_type'] != file['type'] or not isinstance(item['data'], str)):
            return False
        try:
            data = base64.b64decode(item['data'], validate=True)
        except (ValueError, binascii.Error):
            return False
        if len(data) != file['size'] or hashlib.sha256(data).hexdigest() != file['sha256']:
            return False
    return True


def repliable(method, path, payload, account, files=()):
    """The one write: a comment in one conversation, as the admin who signed in for replies, with exactly the approved
    files when the draft has any. Never a note, never as someone else, never any other field (assigning, closing,
    tagging, attachment_urls)."""
    return (method == 'POST' and REPLY.fullmatch(path) is not None and replies_on(account) and isinstance(payload, dict)
            and set(payload) == (REPLY_FIELDS | {'attachment_files'} if files else REPLY_FIELDS)
            and (not files or approved_files(payload['attachment_files'], files)) and payload['type'] == 'admin'
            and payload['message_type'] == 'comment' and payload['admin_id'] == str(account['reply_admin_id'])
            and isinstance(payload['body'], str) and 0 < len(payload['body']) <= REPLY_BODY)


class NoRedirect(urllib.request.HTTPRedirectHandler):
    def redirect_request(self, req, fp, code, msg, headers, newurl):
        return None  # never send the token on to another address


class Source:
    def __init__(self, config, account, helpers):
        self.config, self.account, self.helpers = config, account, helpers
        self.opener = urllib.request.build_opener(NoRedirect())

    def allowed(self, method, path, payload):
        return readable(method, path)

    def token(self):
        return self.read_token(self.account.get('credential', 'intercom'), self.account.get('credential_variable'))

    def read_token(self, name, variable=None):
        SourceError = self.helpers.SourceError
        secret = self.helpers.credential(self.config, name)
        if not isinstance(secret, str):
            raise SourceError('missing_intercom_credential')
        if variable:
            values = {}
            for line in secret.splitlines():
                if '=' in line and not line.lstrip().startswith('#'):
                    key, value = line.split('=', 1)
                    values[key.strip()] = value.strip().strip('"').strip("'")
            secret = values.get(variable, '')
        secret = secret.strip()
        if not re.fullmatch(r'[A-Za-z0-9_=:.+/-]{8,512}', secret):
            raise SourceError('missing_intercom_credential')
        return secret

    def request(self, method, path, payload=None, region=None, timeout=30):
        SourceError = self.helpers.SourceError
        if not self.allowed(method, path, payload):
            raise SourceError('unsupported_intercom_method')
        region = region or self.account.get('region') or 'us'
        if region not in REGIONS:
            raise SourceError('intercom_invalid_region')
        request = urllib.request.Request(REGIONS[region][0] + path, method=method,
            data=json.dumps(payload, separators=(',', ':')).encode() if payload is not None else None,
            headers={'Authorization': 'Bearer ' + self.token(), 'Intercom-Version': VERSION,
                     'Content-Type': 'application/json', 'Accept': 'application/json', 'User-Agent': 'TheMachine/1'})
        try:
            with self.opener.open(request, timeout=timeout) as response:
                raw = response.read(20_000_001)
            if len(raw) > 20_000_000:
                raise SourceError('intercom_response_too_large')
            data = json.loads(raw)
        except urllib.error.HTTPError as error:
            retry = error.headers.get('Retry-After', '') if error.headers else ''
            delay = min(max(int(retry), 1), 86400) if retry.isdigit() else (60 if error.code == 429 else None)
            raise SourceError('intercom', error.code, delay) from None
        except (urllib.error.URLError, TimeoutError, OSError, http.client.HTTPException) as error:
            raise SourceError('network:' + type(error).__name__ + ':intercom_read') from None
        except (ValueError, UnicodeError):
            raise SourceError('intercom_invalid_json') from None
        if not isinstance(data, dict) or data.get('type') == 'error.list':
            raise SourceError('intercom_invalid_response')
        return data

    def connect(self):
        """At connect: reads which workspace, admin and region the token belongs to and keeps them, so every sync
        after can check them exactly. An account that already has a workspace keeps it."""
        SourceError = self.helpers.SourceError
        # A token is only known in its workspace's region: a 401 elsewhere means try the next one.
        regions = [self.account['region']] if self.account.get('region') in REGIONS else list(REGIONS)
        for region in regions:
            try:
                profile = self.request('GET', '/me', region=region)
                break
            except SourceError as error:
                if error.status != 401 or region == regions[-1]:
                    raise
        app = profile.get('app') if isinstance(profile.get('app'), dict) else {}
        workspace = app.get('id_code')
        if not isinstance(workspace, str) or not re.fullmatch(r'[A-Za-z0-9]{1,40}', workspace) \
                or not re.fullmatch(r'[0-9]{1,20}', str(profile.get('id', ''))):
            raise SourceError('intercom_invalid_profile')
        if self.account.get('workspace_id') and self.account['workspace_id'] != workspace:
            raise SourceError('account_identity_mismatch')
        name = ' '.join(str(app.get('name') or '').split())[:100]
        self.account.update(workspace_id=workspace, workspace_name=name or workspace, region=region, admin_id=str(profile['id']))
        if ':' not in str(self.account.get('boundary') or ''):  # always work: the company is the workspace, renamed later as any
            self.account['boundary'] = 'work:' + ' '.join((name or workspace).split())[:60]
        if isinstance(profile.get('email'), str) and '@' in profile['email']:
            self.account['email'] = profile['email'].lower()
        return profile

    def profile(self):
        """At every sync: the same workspace and admin as at connect, exactly."""
        profile = self.request('GET', '/me')
        app = profile.get('app') if isinstance(profile.get('app'), dict) else {}
        if (not self.account.get('workspace_id') or app.get('id_code') != self.account['workspace_id']
                or not self.account.get('admin_id') or str(profile.get('id', '')) != self.account['admin_id']):
            raise self.helpers.SourceError('account_identity_mismatch')
        return profile


def plain(value):
    """Text for comparing sent replies, regardless of how Intercom wraps their paragraphs."""
    return '\n'.join(line for line in message_html(value).split('\n') if line)


def assigned(value):
    """An assignee id as Intercom gives it, or None for nobody (null, 0, anything else)."""
    value = str(value if value is not None else '')
    return value if re.fullmatch(r'[1-9][0-9]{0,19}', value) else None


CUSTOMER = ('user', 'lead', 'contact')


def by_person(part):
    """{'at', 'admin_id', 'name'} for a part a person on the team wrote (an admin, not a bot, Fin or an AI answer), else None."""
    author = part.get('author') if isinstance(part.get('author'), dict) else {}
    aid = str(author.get('id') or '')
    if (author.get('type') != 'admin' or not re.fullmatch(r'[0-9]{1,20}', aid) or type(part.get('created_at')) is not int
            or author.get('from_ai_agent') or author.get('is_ai_answer') or part.get('from_ai_agent') or part.get('is_ai_answer')):
        return None
    return {'at': part['created_at'], 'admin_id': aid, 'name': ' '.join(str(author.get('name') or '').split())[:100]}


def handled_facts(raw, parts, truncated):
    """What Intercom says for certain about whether the team handled a conversation (Store.close_handled_intercom):
    team_closed, the team member who closed it while it is closed now; team_reply, the latest reply a team member sent
    to the customer (a comment, never a note); customer_at, the last time the customer wrote anything. Bots, Fin and
    automatic messages never count. With parts cut off (truncated) neither can be known: None."""
    ordered = sorted(parts, key=lambda p: (p.get('created_at') or 0, str(p.get('id', ''))))
    closes = [p for p in ordered if p.get('part_type') == 'close']
    closed = by_person(closes[-1]) if raw.get('state') == 'closed' and closes and not truncated else None
    replies = [{**r, 'id': str(p.get('id') or '')[:100]} for p in ordered if p.get('part_type') == 'comment' and (r := by_person(p))]
    source = raw.get('source') if isinstance(raw.get('source'), dict) else {}
    opened = [raw.get('created_at')] if (source.get('author') or {}).get('type') in CUSTOMER else []
    customer = [p.get('created_at') for p in ordered if isinstance(p.get('author'), dict) and p['author'].get('type') in CUSTOMER]
    customer = [t for t in opened + customer if type(t) is int]
    return {'team_closed': closed, 'team_reply': None if truncated or not replies else replies[-1],
            'customer_at': max(customer) if customer else None}


def event(account, raw, helpers):
    SourceError = helpers.SourceError
    if not re.fullmatch(r'[0-9]{1,20}', str(raw.get('id', ''))) or type(raw.get('updated_at')) is not int:
        raise SourceError('intercom_invalid_conversation')
    container = raw.get('conversation_parts') or {}
    parts = container.get('conversation_parts') if isinstance(container, dict) else None
    if not isinstance(parts, list) or not all(isinstance(p, dict) for p in parts):
        raise SourceError('intercom_missing_parts')
    source = raw.get('source') if isinstance(raw.get('source'), dict) else {}
    root = message_html(google_links.keep_links(source.get('body')))
    lines = []
    for part in sorted(parts, key=lambda p: (p.get('created_at') or 0, str(p.get('id', '')))):
        author = part.get('author') if isinstance(part.get('author'), dict) else {}
        lines.append(f"{part.get('created_at', '')} · {author.get('name') or author.get('email') or author.get('type', '')} · "
                     f"{part.get('part_type', '')}: {message_html(google_links.keep_links(part.get('body')))}")
    history = '\n'.join(lines)
    # The opening message gets up to 20,000 characters; the latest history fills the rest.
    opening = root[:OPENING]
    room = BODY - len(opening) - 1
    body = opening + '\n' + (history[-room:] if room > 0 else '')
    reported = container.get('total_count') if type(container.get('total_count')) is int else len(parts)
    truncated = len(root) > OPENING or len(history) > room or reported > len(parts) or len(parts) >= MAX_PARTS
    cid = str(raw['id'])
    # Who wrote last (a customer, or a teammate): a reply from the customer after the owner's brings the card back.
    said = [p for p in parts if p.get('part_type') in ('comment', 'open') and isinstance(p.get('author'), dict)]
    last = max(said, key=lambda p: (p.get('created_at') or 0, str(p.get('id', ''))))['author'] if said else (source.get('author') or {})
    app = REGIONS.get(account.get('region') or 'us', REGIONS['us'])[1]
    # The customer: who opened it, or, when Intercom's Operator bot or a teammate did, the first customer who wrote in it.
    people = [source.get('author') or {}] + [p.get('author') for p in sorted(parts, key=lambda p: (p.get('created_at') or 0, str(p.get('id', ''))))]
    customer = next((a for a in people if isinstance(a, dict) and a.get('type') in ('user', 'lead', 'contact') and '@' in str(a.get('email') or '')), {})
    # Who it is assigned to: an admin, or a team inbox with no one in it yet (team_assignee_id alone), or nobody. The admins
    # who wrote in it, by id, name who that is, and let a Machine whose Intercom a teammate shared find its owner's admin.
    admins = {}
    for part in parts:
        author = part.get('author') if isinstance(part.get('author'), dict) else {}
        aid = str(author.get('id') or '')
        if author.get('type') == 'admin' and re.fullmatch(r'[0-9]{1,20}', aid) and aid not in admins and len(admins) < 20:
            admins[aid] = {'email': str(author.get('email') or '').lower()[:200], 'name': ' '.join(str(author.get('name') or '').split())[:100]}
    # Who wrote each part, by the name the text shows (message_view.intercom_turns): the customer, someone on the team,
    # or a bot (Fin, Operator, an AI answer). Its turns then read as a chat with sides.
    roles = {}
    addresses = {}
    for author in people:
        if not isinstance(author, dict):
            continue
        name = author.get('name') or author.get('email') or author.get('type', '')
        addr = str(author.get('email') or '').lower()[:200]
        if '@' in addr and name and len(addresses) < 40:
            label = str(name)[:100]
            addresses[label] = addr if addresses.get(label, addr) == addr else ''
        if not name or name in roles or len(roles) >= 40:
            continue
        kind = author.get('type')
        roles[str(name)[:100]] = ('customer' if kind in CUSTOMER else 'bot' if kind == 'bot' or author.get('from_ai_agent')
                                  or author.get('is_ai_answer') else 'team')
    assignee = assigned(raw.get('admin_assignee_id'))
    metadata = {'conversation_id': cid, 'state': raw.get('state'), 'open': raw.get('open'), 'priority': raw.get('priority'),
                'admin_assignee_id': assignee, 'team_assignee_id': assigned(raw.get('team_assignee_id')),
                'assignee_name': (admins.get(assignee) or {}).get('name') or None, 'assignee_email': (admins.get(assignee) or {}).get('email') or None,
                'admin_emails': {k: v['email'] for k, v in admins.items() if '@' in v['email']},
                'created_at': raw.get('created_at'), 'updated_at': raw['updated_at'],
                'from': str((source.get('author') or {}).get('email') or ''),
                'from_name': ' '.join(str((source.get('author') or {}).get('name') or '').split())[:100],
                'contact_email': str(customer.get('email') or '').lower(),
                # The Intercom contacts on it, so a person's page finds their conversations from any address they used
                'contact_ids': [str(c['id'])[:64] for c in ((raw.get('contacts') or {}).get('contacts') or [] if isinstance(raw.get('contacts'), dict) else [])
                                if isinstance(c, dict) and c.get('id')][:10],
                'contact_name': ' '.join(str(customer.get('name') or '').split())[:100],
                'author_roles': roles, 'author_addresses': addresses, 'channel': str(source.get('type') or '')[:40],
                # How the first message came: customer_initiated, admin_initiated, operator_initiated, automated, campaigns_initiated
                'delivered_as': str(source.get('delivered_as') or '')[:40],
                'subject': ' '.join(plain(raw.get('title') or source.get('subject') or '').split())[:300],
                'last_author_type': str(last.get('type') or '') if isinstance(last, dict) else '',
                # the teammate who wrote last, by admin id: whether that is the owner (review.owner_wrote) needs no name
                'last_admin_id': str(last.get('id') or '')[:20] if isinstance(last, dict) and last.get('type') == 'admin' else '',
                'parts_returned': len(parts),
                'parts_reported': reported, 'truncated': truncated, 'source_redacted': bool(source.get('redacted')),
                **handled_facts(raw, parts, reported > len(parts) or len(parts) >= MAX_PARTS),
                'source_url': f"{app}/a/inbox/{account['workspace_id']}/inbox/shared/all/conversation/{cid}"}
    return {'account_id': account['id'], 'source_id': cid, 'kind': 'intercom.conversation',
            'occurred_at': helpers.iso(raw['updated_at']),
            'title': (raw.get('title') or source.get('subject') or root.split('\n')[0] or 'Support conversation')[:1000],
            'body': body, 'metadata': metadata, 'deleted': False}


def recipient(source, found, known):
    """A conversation the team opened (a teammate's message, a video, a campaign) that its customer never wrote in has
    no customer by its authors: name it by the Intercom contact it went to (GET /contacts/{id}), so the Inbox's row and
    the Graph show who it is with, not the teammate. known: this sync's answers by contact id, and ':refused' (no
    permission, so it asks once) or ':read' (the permission is there), keys no contact id can be. A contact Intercom won't give leaves the conversation as it was."""
    m = found['metadata']
    ids = m.get('contact_ids') or []
    if m.get('contact_name') or m.get('contact_email') or not ids or not CONTACT.fullmatch('/contacts/' + ids[0]):
        return found
    if known.get(':refused'):
        return found
    if ids[0] not in known:
        try:
            got = source.request('GET', '/contacts/' + ids[0])
        except source.helpers.SourceError as error:
            if error.status == 429 or (error.status or 0) >= 500 or str(error.category).startswith('network'):
                raise  # the page is tried again next poll
            if error.status in (401, 403):
                known[':refused'] = True  # no permission to read contacts: not asked again this sync
            else:
                known[ids[0]], known[':read'] = {}, True  # gone or unreadable, but the permission is there
            return found
        known[':read'] = True
        known[ids[0]] = got if got.get('type') == 'contact' and str(got.get('id')) == ids[0] else {}
    contact = known[ids[0]]
    m['contact_name'] = ' '.join(str(contact.get('name') or '').split())[:100]
    m['contact_email'] = str(contact.get('email') or '').strip().lower()[:200] if '@' in str(contact.get('email') or '') else ''
    if m['contact_name'] or m['contact_email']:
        m['contact_found'] = 'recipient'  # kept beside its reading, never a new version (Store's Intercom digest)
    return found


class Replier(Source):
    """Replies as the owner's own Intercom admin, with the reply token alone. Reads (GET /me, the conversation) check
    the reply token and the conversation first, and find the reply afterwards. files: the approved draft's attachments,
    the only ones its reply may carry (approved_files)."""

    def __init__(self, config, account, helpers, files=()):
        super().__init__(config, account, helpers)
        self.files = tuple(files)
        if received(account):
            raise helpers.SourceError('intercom_replies_shared')
        if not replies_on(account):
            raise helpers.SourceError('intercom_replies_off')

    def allowed(self, method, path, payload):
        return readable(method, path) or repliable(method, path, payload, self.account, self.files)

    def token(self):
        return self.read_token(self.account['reply_credential'])

    def me(self):
        """The reply token is still the same person in the same workspace."""
        profile = self.request('GET', '/me')
        app = profile.get('app') if isinstance(profile.get('app'), dict) else {}
        if (not self.account.get('workspace_id') or app.get('id_code') != self.account['workspace_id']
                or str(profile.get('id', '')) != str(self.account['reply_admin_id'])):
            raise self.helpers.SourceError('account_identity_mismatch')
        return profile

    def conversation(self, cid):
        detail = self.request('GET', '/conversations/' + str(cid))
        if str(detail.get('id')) != str(cid):
            raise self.helpers.SourceError('intercom_conversation_identity_mismatch')
        return detail

    def reply(self, cid, body, data=()):
        """data: the bytes of each of self.files, in their order. The text and its files go in one request."""
        payload = {'type': 'admin', 'admin_id': str(self.account['reply_admin_id']), 'message_type': 'comment', 'body': reply_html(body)}
        if data:
            payload['attachment_files'] = [{'name': f['name'], 'content_type': f['type'], 'data': base64.b64encode(d).decode()}
                                           for f, d in zip(self.files, data)]
        return self.request('POST', f'/conversations/{cid}/reply', payload, timeout=FILE_TIMEOUT if data else 30)

    def mine(self, detail):
        """This admin's comments in the conversation: (part id, created_at, plain text, how many files it has)."""
        container = detail.get('conversation_parts') if isinstance(detail.get('conversation_parts'), dict) else {}
        parts = container.get('conversation_parts') if isinstance(container.get('conversation_parts'), list) else []
        return [(str(p.get('id')), p.get('created_at'), plain(p.get('body')),
                 len(p['attachments']) if isinstance(p.get('attachments'), list) else 0) for p in parts if isinstance(p, dict)
                and p.get('part_type') == 'comment' and isinstance(p.get('author'), dict)
                and p['author'].get('type') == 'admin' and str(p['author'].get('id')) == str(self.account['reply_admin_id'])]


def reply_html(body):
    """Plain text as Intercom's HTML: a paragraph per blank-line block, line breaks kept, nothing else."""
    blocks = [b for b in re.split(r'\n\s*\n', str(body).strip()) if b.strip()]
    return ''.join('<p>' + '<br>'.join(html.escape(line) for line in b.strip().split('\n')) + '</p>' for b in blocks)


def reply_profile(config, account, token, helpers):
    """Who a reply token is (GET /me with it, in the account's region): (admin id, name) in the account's own workspace."""
    token = token.strip() if isinstance(token, str) else ''
    if not re.fullmatch(r'[A-Za-z0-9_=:.+/-]{8,512}', token):
        raise helpers.SourceError('missing_intercom_credential')
    probe = Source(config, account, helpers)
    probe.token = lambda: token  # this token only, never the account's read token
    profile = probe.request('GET', '/me')
    app = profile.get('app') if isinstance(profile.get('app'), dict) else {}
    admin = str(profile.get('id', ''))
    if not account.get('workspace_id') or app.get('id_code') != account['workspace_id'] or not re.fullmatch(r'[0-9]{1,20}', admin):
        raise helpers.SourceError('account_identity_mismatch')
    name = ' '.join(str(profile.get('name') or profile.get('email') or '').split())[:100]
    return admin, name


def check(config, account, helpers):
    """Connect-time check: GET /me only, no store or checkpoint writes. Keeps the region and admin on the account."""
    Source(config, account, helpers).connect()


def next_window(state, stamp, days):
    """The frozen window to read now: what changed since the last read, and in turn with it the newest stretch set
    aside. Newest first either way."""
    older, last = state.get('older') or [], state.get('watermark')
    if state.pop('older_next', None) and older:
        state['older'] = older[1:]
        return {**older[0], 'older': True, 'pages': 0, 'cursors': [], 'opened': stamp}
    full = stamp >= state.get('next_full', 0)
    # after a longer time without a good read it starts where that one ended, not a week back: the rest was never read
    since = max(stamp - GAP_DAYS * 86400, last - OVERLAP) if last else stamp - days * 86400
    return {'after': min(since, stamp - days * 86400) if full else since, 'before': stamp, 'full': full, 'first': not last,
            'since': last, 'pages': 0, 'cursors': [], 'opened': stamp}


def set_aside(state, window, stamp):
    """An unfinished window makes way for new conversations: what it didn't get to is kept in state['older'], and read on
    from there once those are in. False when it can't be cut yet (all it read is of one second): it goes on as it is."""
    if window.get('oldest') is None or window['oldest'] + 1 >= window['before']:
        return False
    after = window['after']
    if not window.get('older') and not window['full'] and window.get('since'):
        after = max(after, window['since'])  # before it is the overlap: read before
    if after <= window['oldest']:
        kept = {'after': after, 'before': window['oldest'] + 1, 'full': window['full'], 'first': bool(window.get('first'))}
        older = [kept] + (state.get('older') or [])
        if len(older) > OLDER_KEEP:
            older[-2:] = [{'after': min(o['after'] for o in older[-2:]), 'before': max(o['before'] for o in older[-2:]),
                           'full': any(o['full'] for o in older[-2:]), 'first': any(o['first'] for o in older[-2:])}]
        state['older'] = older
    window_read(state, window, stamp)
    return True


def window_read(state, window, stamp):
    """The window is read, or what is left of it is kept in state['older']: the watermark may move past it."""
    if not window.get('older'):
        state.update(watermark=window['before'], older_next=True)
        if window['full']:
            state['next_full'] = stamp + FULL_EVERY
    state.pop('window', None)


def sync(store, config, account, helpers, source=None):
    SourceError = helpers.SourceError
    source = source or Source(config, account, helpers)
    source.profile()
    state = store.checkpoint(account['id']) or {}
    stamp = int(time.time())
    if not state.get('window'):
        state['window'] = next_window(state, stamp, int(config.get('bootstrap_days', 7)))
        if not state.get('mode'):
            state['mode'] = 'bootstrap'
    window = state['window']
    if 'opened' not in window:  # begun by a release that read oldest first: its cursor is of another order
        window.pop('cursor', None)
        window.update(pages=0, cursors=[], opened=stamp, since=state.get('watermark'), first=not state.get('watermark'))
    pagination = {'per_page': 10}
    if window.get('cursor'):
        pagination['starting_after'] = window['cursor']
    query = {'query': {'operator': 'AND', 'value': [
                {'field': 'updated_at', 'operator': '>=', 'value': window['after']},
                {'field': 'updated_at', 'operator': '<', 'value': window['before']}]},
             'sort': {'field': 'updated_at', 'order': 'descending'}, 'pagination': pagination}
    try:
        page = source.request('POST', '/conversations/search', query)
    except SourceError as error:
        if error.status == 400 and window.get('cursor'):
            # An expired cursor: replay the same frozen window; never advance its watermark.
            window.pop('cursor', None)
            window.update(pages=0, cursors=[])
            store.commit_page(account['id'], state, [], record_sync=False)
        raise
    rows, pages = page.get('conversations'), page.get('pages')
    if not isinstance(rows, list) or not isinstance(pages, dict):
        raise SourceError('intercom_invalid_page')
    events, skipped = [], helpers.Skips('intercom_invalid_conversation')  # one it can't take is counted, never failing the page
    known = {}  # contacts asked this sync (recipient)
    for row in rows:
        cid = str((row or {}).get('id', '')) if isinstance(row, dict) else ''
        if not re.fullmatch(r'[0-9]{1,20}', cid):
            raise SourceError('intercom_invalid_conversation')
        detail = skipped.read(source.request, 'GET', '/conversations/' + cid)
        if detail is skipped.SKIPPED:
            continue  # deleted since the search
        if str(detail.get('id')) != cid:
            raise SourceError('intercom_conversation_identity_mismatch')
        found = skipped.take(event, account, detail, helpers)
        if found is not skipped.SKIPPED:
            updated = detail['updated_at']
            window['oldest'] = min(window.get('oldest') or updated, updated)
            if updated < stamp - max(LATE_DAYS, int(config.get('bootstrap_days', 7))) * 86400:
                found['late'] = True
            events.append(recipient(source, found, known))
    skipped.check()
    next_page = pages.get('next') if isinstance(pages.get('next'), dict) else {}
    cursor = next_page.get('starting_after')

    def abandon_window(category):
        # Retrying the same broken page can never succeed: drop the frozen window (watermark unchanged),
        # so the next poll starts a fresh search. One set aside before is kept: nothing else reads that stretch.
        if window.get('older') and not set_aside(state, window, stamp):
            state['older'] = [{k: window[k] for k in ('after', 'before', 'full', 'first')}] + (state.get('older') or [])
        state.pop('window', None)
        store.commit_page(account['id'], state, [], record_sync=False)
        raise SourceError(category)
    if cursor is not None and not (isinstance(cursor, str) and re.fullmatch(r'[A-Za-z0-9_=+/-]{1,512}', cursor)):
        abandon_window('intercom_invalid_cursor')
    if not cursor and (next_page or (pages.get('page') or 1) < (pages.get('total_pages') or 1)):
        abandon_window('intercom_missing_cursor')
    window['pages'] += 1
    if cursor:
        if not rows or cursor in window['cursors']:
            abandon_window('intercom_invalid_cursor')
        window['cursors'].append(cursor)
        window['cursor'] = cursor
        if (window['pages'] >= MAX_PAGES or stamp - window['opened'] >= LIVE_EVERY) and not set_aside(state, window, stamp):
            window['cursors'] = window['cursors'][-MAX_PAGES:]
    else:
        window_read(state, window, stamp)
    pending = bool(state.get('window') or state.get('older'))
    if not (state.get('window') or {}).get('first') and not any(o['first'] for o in state.get('older') or []):
        state['mode'] = 'incremental'
    if not state.get('older'):
        state.pop('older', None)
        state.pop('older_next', None)
    if state.get('handled_facts') != 1 and hasattr(store, 'intercom_rereads'):
        # Once: open to-dos' conversations synced before handled_facts existed are read again, so a to-do whose
        # conversation the team already closed or answered can close too (Store.close_handled_intercom).
        have = {e['source_id'] for e in events}
        for cid in store.intercom_rereads(account['id'], REREAD):
            if cid in have or not re.fullmatch(r'[0-9]{1,20}', str(cid)):
                continue
            try:
                detail = source.request('GET', '/conversations/' + cid)
                if str(detail.get('id')) == cid:
                    events.append(recipient(source, event(account, detail, helpers), known))
            except SourceError as error:
                if error.status == 429 or (error.status or 0) >= 500 or str(error.category).startswith('network'):
                    raise  # tried again next poll; a conversation gone, out of reach or unreadable is left as it was
        state['handled_facts'] = 1
    if not state.get('contacts_named') and not known.get(':refused') and hasattr(store, 'intercom_unnamed'):
        # Conversations kept before their contact could be named (read before the sync looked contacts up, or while the
        # sign-in couldn't): each read again once, REREAD a sync, newest first. A refusal stops it where it is, until a
        # lookup works (after a reconnect, reconnect_asks.intercom); a contact without a name or address stays unnamed.
        have = {e['source_id'] for e in events}
        todo = store.intercom_unnamed(account['id'], state.get('contacts_below'), REREAD)
        for event_id, cid in todo:
            if cid not in have and re.fullmatch(r'[0-9]{1,20}', str(cid)):
                try:
                    detail = source.request('GET', '/conversations/' + cid)
                    if str(detail.get('id')) == cid:
                        events.append(recipient(source, event(account, detail, helpers), known))
                except SourceError as error:
                    if error.status == 429 or (error.status or 0) >= 500 or str(error.category).startswith('network'):
                        raise  # tried again next poll; a conversation gone, out of reach or unreadable is passed
            if known.get(':refused'):
                break
            state['contacts_below'] = event_id
        if len(todo) < REREAD and not known.get(':refused'):
            state['contacts_named'] = True  # all of them read again: none is looked for again
    if known.get(':refused') or known.get(':read'):
        # What the sign-in allows for contacts, as this sync found it: refused asks once to reconnect (an app connected
        # before it read contacts), read closes that ask as done (reconnect_asks.intercom). No lookup keeps the last.
        state['contacts'] = 'refused' if known.get(':refused') else 'read'
    state['reported_conversations'] = page.get('total_count')
    state.update(coverage_complete=not pending, coverage='Older Intercom conversations are still being collected.' if pending
                 else f"Intercom conversations updated in the last {int(config.get('bootstrap_days', 7))} days, caught up.")
    skipped.note(state)
    store.commit_page(account['id'], state, events)
    return {'mode': state['mode'], 'events': len(events), 'more': pending, 'skipped': sum(skipped.values())}
