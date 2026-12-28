"""Notion as a connection: comments, mentions, tasks assigned to the owner and new pages, and, after the owner's OK,
a reply to a comment, a new private page, an edit to a page and marking a task done.

What comes in (each an event, linked to people like mail), from the pages the integration may see:
- notion.comment: someone else's comment on a page the owner made, or a reply in a discussion they are in.
- notion.mention: a comment that @mentions the owner.
- notion.task: a database item a person property assigns to the owner, with its due date and status. It shows in
  Calendar through its to-do's due date. Once Notion says it is done (a status in the Complete group or named
  Done or Closed, or its Done checkbox checked: done_box), the same event says so and its to-do closes (Store.close_done_notion).
- notion.page: a page with its text (Markdown: headings, lists, to-do boxes; TEXT_KEEP characters), one event a page,
  a new version on each edit (as an Obsidian note's). The owner's own: one they made or edited last, in the last
  FRESH_DAYS, read once it has been quiet SETTLE_MINUTES; the first sync's are context (reviewed), never news. And a
  new page someone else added (Notion's API has no "shared with me": a page that newly shows up for the integration,
  made by someone else, is the closest it tells), with what it says; a database row only when an integration made it.
  At most TEXT_PAGES pages' text a run.
- notion.notes, notion.transcript: a meeting's own record, as Granola's (machine/meetings/meeting_notes.py NOTION): a page with Notion AI
  meeting notes (its summary and notes, and its transcript block), or a transcript page (timestamped speaker turns, as a
  transcription tool writes into a meeting database's rows; to-do boxes in it kept). One record a meeting notes block
  (two on a page are two meetings), matched to the calendar meeting by its times, or with only the page's creation
  time, to the one meeting going on then (meeting_notes.match start_guessed).
A page that came in is read again on any later edit, whoever makes it: its events take the new text, and one whose text
is gone is emptied. A read cut short (characters, block reads, nesting) says truncated.
- notion.edit: someone else changed a page on which the owner has an open comment (they asked for a change): a quiet
  heads-up, never a buzz (machine/todo_kinds.py notion_edits).
The first sync goes back 7 days (bootstrap_days). A 403 or 404 on one page, block, database, comment thread or person
(GONE: deleted, or no longer shared with the integration) leaves that one out and the rest are read; a search cursor
kept from an earlier run that Notion no longer takes starts the search over, once. A page gone, unshared or in the
trash when a to-do reads, edits, replies on or marks it done is docs_gone (Source.gone), said plainly, never retried.
A page Notion says is gone for the integration (404 on the page itself: deleted or unshared; or in the trash) takes
everything this connection kept about it (forget_pages): its text, meeting records, task, comments and heads-ups become
tombstones, their earlier versions and vectors go. Unsharing changes no edit time, so each run also asks for
RECHECK_PAGES kept pages again, in turn (recheck). A 403 is a capability the integration lacks, the whole connection's:
it never forgets a page, nor does a 401, a 429 or a 5xx (the sync's own retry).

API version VERSION (2026-03-11, after 2025-09-03): a database holds one or more data sources, and a database item's
parent is its data source ({type: data_source_id, data_source_id, database_id}). A task's schema (its status groups and
options) is read from that data source (GET data_sources/{id}), so a database with several data sources reads like any
other. A trashed page or block says in_trash; a block goes after another one by position.after_block.

Two ways in:
- Sign in with Notion (the usual one): The Machine's public integration, through the hosting control plane, which
  exchanges the code with the integration's client secret and hands the result here sealed, as the credential, JSON:
  {access_token, refresh_token?, expires_at, bot_id, workspace_id, workspace_name, owner_id?, owner_email?}. Notion
  needs the client secret to refresh, which only the control plane has, so a refresh goes through it (POST
  /api/notion/token for a hosted Machine, <Network>/notion-token for a paired one): it uses the refresh token for that
  one call and keeps nothing. The new pair is kept here, in the same private credential file.
- A pasted internal integration token (the fallback), from https://www.notion.so/profile/integrations: the owner
  shares pages with it in Notion. The owner is found among the workspace's people by one of their own addresses.

The integration's capabilities, and only these: read content (pages, blocks, databases), update content (an approved
edit, marking a task done), insert content (a new page), read comments, insert comments (an approved reply), and user
information with email addresses (people are linked to the Graph by their address; without one, by an exact full name
that only one person in the Graph has).

Abilities (machine/abilities.py): Brings in signals is the sync. Can do things: reading one page for a to-do or a meeting prep
(read_text, find), and the writes, each only after the owner's OK on exactly that (connectors/docs.py hands Docs'
transports to this module for a Notion connection): Replier for a doc_reply, Writer for a doc_write (machine/sending/doc_writes.py).
An edit writes only into the page as the owner saw it: its version is a digest of its blocks, read again right
before the write, and a page that changed since is left alone."""
import datetime as dt
import hashlib
import http.client
import json
import os
from pathlib import Path
import re
import tempfile
import threading
import time
import urllib.error
import urllib.parse
import urllib.request

from machine import kinds as kind_rows

KINDS = {kind: row['name'] for kind, row in kind_rows.KINDS.items() if row['service'] == 'notion'}  # machine/kinds.py says
# How each kind reads in the message viewer (email, chat, notification or card) and the app its link opens in
# (machine/store/message_view.py; docs/adding-a-source.md, "How a message reads")
VIEWS = {kind: 'card' for kind in KINDS}
APP = 'Notion'
TOKEN_URL = 'https://www.notion.so/profile/integrations'
SETUP = {
    'label': 'Notion',
    'what': 'Pages, comments, mentions and tasks. Replies and edits you approve.',
    'account': {'id': 'notion', 'service': 'notion', 'transport': 'api', 'boundary': 'work', 'credential': 'notion',
                'poll_seconds': 600},
    # Sign in with Notion answers this same prompt with its sign-in (JSON); pasting an internal integration token is
    # the fallback. No workspace to type: the token says which one it is (GET /v1/users/me).
    'secret': 'Notion token',
    'token_url': TOKEN_URL,
    # Signed in at the hosting control plane (hosted: its account page; self-hosted: paired, from Connections, + Add)
    'account_page': 'source-notion',
    'note': 'Sign in with Notion from Connections, + Add. Or make an internal integration at '
            'https://www.notion.so/profile/integrations, share your pages with it and paste its token here.',
    'hints': {'notion_signin_expired': 'Notion asks you to sign in again',
              'notion_owner_unknown': 'Allow the integration to read user information with email addresses'},
    'errors': {'notion_signin_expired': ('Notion didn’t accept that sign-in', 'sign in with Notion again'),
               'notion_http:HTTP_401': ('Notion didn’t accept that token', 'copy it again from Notion and paste it here'),
               'notion_credential_unavailable': ('That doesn’t look like a Notion token', 'copy it again from Notion and paste it here'),
               'notion_owner_unknown': ('Notion didn’t say who you are in that workspace',
                                        'allow the integration to read user information with email addresses'),
               'notion_network': ('Notion didn’t answer', 'try again in a minute'),
               'account_identity_mismatch': ('That token is for another Notion workspace', 'add it as another Notion account')},
}
API = 'https://api.notion.com/v1/'
VERSION = '2026-03-11'
REFRESH_EARLY = 300  # seconds before the access token runs out that it is refreshed
TOKEN = re.compile(r'[A-Za-z0-9_.~+/=-]{8,2048}')
PASTED = re.compile(r'(?:secret_|ntn_)[A-Za-z0-9]{20,200}')
ID = re.compile(r'[0-9a-f]{32}')
LINK = re.compile(r'https://(?:www\.)?notion\.(?:so|site)/[^\s"\'<>)]*?([0-9a-f]{32})(?=[?#\s"\'<>)]|$)')
OVERLAP_HOURS = 2
MAX_PAGES = 40       # pages looked at per run, most recently edited first
FEW_PAGES = 5         # a pasted token that sees at most this many pages says so on its card (visible)
MAX_SEARCH = 4       # search pages of 50 per run
MAX_BLOCKS = 25      # top-level blocks whose inline comments are read, on a page the owner made
MAX_TEXT = 200_000
MAX_FOUND = 10
SEEN_KEEP = 2000
PEOPLE_KEEP = 500
TEXT_BLOCKS = ('paragraph', 'heading_1', 'heading_2', 'heading_3', 'bulleted_list_item', 'numbered_list_item', 'to_do',
               'quote', 'callout', 'toggle')
NEW_BLOCK = {'h1': 'heading_1', 'h2': 'heading_2', 'h3': 'heading_3', 'p': 'paragraph'}
MARKS = {'heading_1': '# ', 'heading_2': '## ', 'heading_3': '### ', 'bulleted_list_item': '- ', 'numbered_list_item': '1. ',
         'quote': '> '}
MEETING_BLOCKS = ('meeting_notes', 'transcription')  # Notion AI meeting notes (transcription: its earlier name)
# A page's text (notion.page): the owner's own pages edited in the last FRESH_DAYS, and pages someone else added. A page
# edited in the last SETTLE_MINUTES is still being written: a later run reads it. At most TEXT_PAGES pages' text a run
# (the rest wait for the next), each at most TEXT_CALLS block reads (100 blocks a read) and TEXT_KEEP characters.
FRESH_DAYS = 2
SETTLE_MINUTES = 15
TEXT_PAGES = 8
TEXT_CALLS = 10
TEXT_KEEP = 20_000
TRANSCRIPT_KEEP = 40_000  # of a Notion AI meeting's transcript (an event's body holds 40,000)
RECHECK_PAGES = 10  # kept pages asked for again each run (recheck), in turn: one GET each, about 60 an hour
# History (history_page, machine/app/history.py): every page the integration may see, back to the connection's history
# depth, as context to search and read, never news. HISTORY_PAGES a step (one search call and at most TEXT_CALLS block
# reads each, so a step is at most about 30 calls, and steps come at least 20 s apart: about 1.5 a second at most,
# under Notion's 3 a second per connection, which the live sync shares). It reads only what the live sync leaves:
# pages last edited before HISTORY_UPPER_DAYS ago (the owner's own newer ones are the sync's, FRESH_DAYS).
HISTORY_PAGES = 3
HISTORY_UPPER_DAYS = FRESH_DAYS
HISTORY_PEOPLE_KEEP = 200
FIXED = '￼'  # a mention or an equation in a paragraph: never part of a change
DONE_WORDS = re.compile(r'(?i)\s*(?:done|complete|completed|closed|finished|resolved|cancell?ed|archived)\s*')
DUE_WORDS = re.compile(r'(?i)due|deadline|date|when')
DONE_BOX = re.compile(r'(?i)\b(?:done|completed?|finished|closed|resolved)\b')  # what a checkbox that says done is called
STATUS_NAME = re.compile(r'(?i)status|state|stage')
# The calls this connector makes, as (method, path pattern). Writes only through Writer and Replier.
READS = (('GET', r'users/me'), ('GET', r'users/[0-9a-f-]{32,36}'), ('GET', r'users'), ('POST', r'search'),
         ('GET', r'comments'), ('GET', r'blocks/[0-9a-f-]{32,36}/children'), ('GET', r'pages/[0-9a-f-]{32,36}'),
         ('GET', r'databases/[0-9a-f-]{32,36}'), ('GET', r'data_sources/[0-9a-f-]{32,36}'))
WRITES = (('POST', r'comments'), ('PATCH', r'blocks/[0-9a-f-]{32,36}'), ('PATCH', r'blocks/[0-9a-f-]{32,36}/children'),
          ('PATCH', r'pages/[0-9a-f-]{32,36}'), ('POST', r'pages'))
# One page, block, database, comment thread or person this integration may no longer read (403) or Notion no longer has
# (404: deleted, or no longer shared with the integration): about that one, never the round's failure. The sign-in's own
# (401, notion_signin_expired) and the rest stay the connection's.
GONE = (403, 404)


def signin(secret):
    """The sign-in from Sign in with Notion, or None for a pasted token."""
    if not secret.startswith('{'):
        return None
    try:
        value = json.loads(secret)
    except ValueError:
        return None
    if not isinstance(value, dict) or not isinstance(value.get('access_token'), str) or not TOKEN.fullmatch(value['access_token']) \
            or not isinstance(value.get('refresh_token', ''), str) or (value.get('refresh_token') and not TOKEN.fullmatch(value['refresh_token'])) \
            or not isinstance(value.get('expires_at', 0), (int, float)) or not isinstance(value.get('bot_id', ''), str):
        return None
    return value


def plain_id(value):
    """A Notion id without its dashes, lowercased; '' for anything else."""
    text = str(value or '').replace('-', '').lower()
    return text if ID.fullmatch(text) else ''


def dashed(value):
    v = plain_id(value)
    return f'{v[:8]}-{v[8:12]}-{v[12:16]}-{v[16:20]}-{v[20:]}' if v else ''


def stamp(value):
    try:
        parsed = dt.datetime.fromisoformat(str(value).replace('Z', '+00:00'))
    except (TypeError, ValueError):
        return None
    return parsed if parsed.tzinfo else parsed.replace(tzinfo=dt.timezone.utc)


def short_id(*parts):
    return hashlib.sha256('\x00'.join(str(p) for p in parts).encode()).hexdigest()[:32]


def oneline(text, size=1000):
    return ' '.join(str(text or '').split())[:size]


def rich_plain(runs):
    """The text of a rich text array as the owner reads it (a mention by its name)."""
    return ''.join(str(r.get('plain_text') or (r.get('text') or {}).get('content') or '') for r in runs or () if isinstance(r, dict))


def mentioned(runs, user_id):
    """Whether a rich text array @mentions this person."""
    return bool(user_id) and any(isinstance(r, dict) and r.get('type') == 'mention' and (r.get('mention') or {}).get('type') == 'user'
                                 and plain_id(((r.get('mention') or {}).get('user') or {}).get('id')) == user_id for r in runs or ())


def page_title(page):
    """A page's title (its title property), or a database item's."""
    for prop in ((page or {}).get('properties') or {}).values():
        if isinstance(prop, dict) and prop.get('type') == 'title':
            return oneline(rich_plain(prop.get('title')), 200)
    return ''


def notion_links(text):
    """The Notion page ids linked in a text (notion.so/...<id>), in order, once each."""
    return list(dict.fromkeys(LINK.findall(str(text or ''))))


def refresh_place(config, helpers):
    """(url, credential name) where this Machine refreshes a Notion sign-in: its own control plane. Hosted: its broker's
    host, with its broker credential. Self-hosted and paired: the Network, with its own device token."""
    if config.get('manage_url'):
        base = (config.get('google_broker') or {}).get('url') or config['manage_url']
        parts = urllib.parse.urlsplit(str(base))
        if parts.scheme != 'https' or not parts.netloc:
            raise helpers.SourceError('notion_signin_expired')
        return f'https://{parts.netloc}/api/notion/token', 'google-broker'
    from machine.fleet import core as fleet  # noqa: PLC0415
    home = fleet.settings(config)
    if not home or not str(home.get('url') or '').startswith('https://') or not (config.get('credentials') or {}).get('fleet'):
        raise helpers.SourceError('notion_signin_expired')
    return home['url'].rstrip('/') + '/notion-token', 'fleet'


_lock = threading.Lock()


class NoRedirect(urllib.request.HTTPRedirectHandler):
    def redirect_request(self, req, fp, code, msg, headers, newurl):
        return None  # Never forward the credential to a redirect target.


class Source:
    """Notion's API with the owner's sign-in or token: only READS, and WRITES for Writer and Replier."""

    def __init__(self, config, account, helpers):
        self.config, self.account, self.helpers = config, account, helpers
        self.name = account.get('credential', 'notion')
        try:
            secret = helpers.credential(config, self.name)
        except Exception:  # noqa: BLE001 - no file yet: the prompt asks for it
            raise helpers.SourceError('notion_credential_unavailable') from None
        secret = str(secret or '').strip()
        self.signin = signin(secret)
        if self.signin is None and not PASTED.fullmatch(secret):
            raise helpers.SourceError('notion_credential_unavailable')
        self.token = self.signin['access_token'] if self.signin else secret
        self.opener = urllib.request.build_opener(NoRedirect())
        self.people = {}
        self.bots = set()  # the people (person) Notion says are integrations: a meeting notes app, a transcription tool
        if self.signin and self.signin.get('expires_at') and self.signin['expires_at'] - REFRESH_EARLY < time.time():
            self.refresh()

    def refresh(self):
        """A new access token, one read at a time: a refresh token works once, and the sync, history and a to-do's run may
        all find the old one ended. One that another read, or a new sign-in, just put in the credential file is taken."""
        with _lock:
            try:
                kept = signin(str(self.helpers.credential(self.config, self.name) or '').strip())
            except Exception:  # noqa: BLE001 - the file as it was read at the start
                kept = None
            if kept and self.signin and kept['access_token'] != self.signin['access_token']:
                self.signin, self.token = kept, kept['access_token']
                if not kept.get('expires_at') or kept['expires_at'] - REFRESH_EARLY >= time.time():
                    return
            self.ask_new()

    def ask_new(self):
        """The token from the control plane (it holds the integration's secret and keeps nothing), kept in the
        credential file. A sign-in that can't be refreshed any more: notion_signin_expired."""
        if not self.signin or not self.signin.get('refresh_token'):
            raise self.helpers.SourceError('notion_signin_expired')
        url, name = refresh_place(self.config, self.helpers)
        try:
            bearer = str(self.helpers.credential(self.config, name)).strip()
        except Exception:  # noqa: BLE001
            raise self.helpers.SourceError('notion_signin_expired') from None
        request = urllib.request.Request(url, method='POST', data=json.dumps(
            {'refresh_token': self.signin['refresh_token'], 'bot_id': self.signin.get('bot_id') or ''}).encode(),
            headers={'Authorization': 'Bearer ' + bearer, 'Content-Type': 'application/json', 'Accept': 'application/json'})
        try:
            with self.opener.open(request, timeout=30) as response:
                answer = json.loads(response.read(200_001))
        except urllib.error.HTTPError as error:
            error.close()
            if error.code in (400, 401, 404, 409):
                raise self.helpers.SourceError('notion_signin_expired', error.code) from None
            raise self.helpers.SourceError('notion_http', error.code, retry_after=60 if error.code == 429 else None) from None
        except (urllib.error.URLError, TimeoutError, OSError, http.client.HTTPException):
            raise self.helpers.SourceError('notion_network') from None
        except (ValueError, UnicodeError):
            raise self.helpers.SourceError('notion_invalid_json') from None
        access = answer.get('access_token') if isinstance(answer, dict) else None
        if not isinstance(access, str) or not TOKEN.fullmatch(access):
            raise self.helpers.SourceError('notion_signin_expired')
        rotated, expires = answer.get('refresh_token'), answer.get('expires_in')
        self.signin = {**self.signin, 'access_token': access,
                       **({'refresh_token': rotated} if isinstance(rotated, str) and TOKEN.fullmatch(rotated) else {}),
                       'expires_at': int(time.time() + expires) if isinstance(expires, int) and expires > 0 else 0}
        self.token = access
        self.keep()

    def keep(self):
        """The refreshed sign-in, written over the credential file (mode 600, replaced whole). One handed in by the
        service manager (CREDENTIALS_DIRECTORY) is read-only: then only this run uses the new token."""
        directory = os.environ.get('CREDENTIALS_DIRECTORY')
        if directory and (Path(directory) / self.name).exists():
            return
        place = (self.config.get('credentials') or {}).get(self.name)
        if not place:
            return
        path = Path(place).expanduser()
        fd, temp = tempfile.mkstemp(dir=path.parent, prefix='.' + path.name + '.')
        try:
            with os.fdopen(fd, 'w') as handle:
                handle.write(json.dumps(self.signin, separators=(',', ':')) + '\n')
            os.chmod(temp, 0o600)
            os.replace(temp, path)
        except OSError:
            if os.path.exists(temp):
                os.unlink(temp)
            raise self.helpers.SourceError('notion_credential_unwritable') from None

    def call(self, method, path, body=None, query=None, write=False, again=True):
        allowed = WRITES if write else READS
        if not any(method == m and re.fullmatch(p, path) for m, p in allowed):
            raise self.helpers.SourceError('notion_path_not_allowed')
        url = API + path + ('?' + urllib.parse.urlencode(query) if query else '')
        data = json.dumps(body, ensure_ascii=False).encode() if body is not None else None
        request = urllib.request.Request(url, method=method, data=data, headers={
            'Authorization': 'Bearer ' + self.token, 'Notion-Version': VERSION, 'Accept': 'application/json',
            'User-Agent': 'TheMachine/1', **({'Content-Type': 'application/json'} if data is not None else {})})
        route = re.sub(r'[0-9a-f-]{32,36}', '{id}', path)
        try:
            with self.opener.open(request, timeout=30) as response:
                raw = response.read(10_000_001)
            if len(raw) > 10_000_000:
                raise self.helpers.SourceError('notion_response_too_large', route=route)
            return json.loads(raw)
        except urllib.error.HTTPError as error:
            retry = error.headers.get('Retry-After', '') if error.headers else ''
            error.close()
            if error.code == 401 and self.signin and again:  # ran out early: one refresh, then it says so
                self.refresh()
                return self.call(method, path, body, query, write, again=False)
            if error.code == 401 and self.signin:
                raise self.helpers.SourceError('notion_signin_expired', 401, route=route) from None
            delay = min(3600, max(1, int(retry))) if retry.isdigit() else (60 if error.code == 429 else None)
            raise self.helpers.SourceError('notion_http', error.code, retry_after=delay, route=route) from None
        except (urllib.error.URLError, TimeoutError, OSError, http.client.HTTPException):
            raise self.helpers.SourceError('notion_network', route=route) from None
        except (ValueError, UnicodeError):
            raise self.helpers.SourceError('notion_invalid_json', route=route) from None

    # ------------------------------------------------------------------------------------------- who and where
    def verify(self):
        """GET /users/me: the integration's bot, its workspace and, for a sign-in, the person who signed in. A pasted
        token's owner is found among the workspace's people by one of the owner's own addresses. Keeps the workspace
        and the owner on the account (never the token)."""
        me = self.call('GET', 'users/me')
        bot = (me.get('bot') or {}) if isinstance(me, dict) else {}
        if not isinstance(me, dict) or me.get('type') != 'bot':
            raise self.helpers.SourceError('notion_invalid_me')
        self.bot_user = plain_id(me.get('id'))  # its own comments (an approved reply) are never news
        workspace = oneline(bot.get('workspace_name') or (self.signin or {}).get('workspace_name'), 100)
        space_id = plain_id((self.signin or {}).get('workspace_id')) or str(self.account.get('workspace_id') or '')
        if self.account.get('workspace_id') and space_id and self.account['workspace_id'] != space_id:
            raise self.helpers.SourceError('account_identity_mismatch')
        owner = (bot.get('owner') or {}) if isinstance(bot.get('owner'), dict) else {}
        user = owner.get('user') if owner.get('type') == 'user' and isinstance(owner.get('user'), dict) else {}
        member = plain_id(user.get('id') or (self.signin or {}).get('owner_id'))
        name = oneline(user.get('name'), 100)
        email = str(((user.get('person') or {}).get('email')) or (self.signin or {}).get('owner_email') or '').strip().lower()
        if not member:
            member, name, email = self.find_owner()
        if self.account.get('member_id') and member != self.account['member_id']:
            raise self.helpers.SourceError('account_identity_mismatch')
        self.account.update(member_id=member, workspace_name=workspace or 'Notion',
                            **({'workspace_id': space_id} if space_id else {}),
                            **({'member_name': name} if name else {}), **({'member_email': email} if '@' in email else {}))
        return {'id': member, 'name': name, 'email': email}

    def find_owner(self):
        """(id, name, email) of the owner among the workspace's people, by one of their own addresses."""
        mine = {str(a.get('email') or '').lower() for a in self.config.get('accounts', []) if '@' in str(a.get('email') or '')}
        mine |= {str(e).lower() for e in self.config.get('owner_emails') or () if '@' in str(e)}
        if self.account.get('member_email'):
            mine.add(self.account['member_email'])
        cursor = None
        for _ in range(10):
            try:
                page = self.call('GET', 'users', query={'page_size': 100, **({'start_cursor': cursor} if cursor else {})})
            except self.helpers.SourceError as error:
                if error.status == 403:
                    raise self.helpers.SourceError('notion_owner_unknown', 403) from None
                raise
            for u in page.get('results') or ():
                email = str(((u or {}).get('person') or {}).get('email') or '').lower()
                if u.get('type') == 'person' and email in mine:
                    return plain_id(u.get('id')), oneline(u.get('name'), 100), email
            cursor = page.get('next_cursor')
            if not page.get('has_more') or not cursor:
                break
        raise self.helpers.SourceError('notion_owner_unknown')

    def person(self, user_id, known):
        """(name, email) of a Notion person by id, asked once and kept in `known` (the checkpoint's people)."""
        uid = plain_id(user_id)
        if not uid:
            return '', ''
        if uid in known:
            return tuple(known[uid])
        try:
            u = self.call('GET', 'users/' + uid)
        except self.helpers.SourceError as error:
            if error.status in GONE:
                known[uid] = ['', '']
                return '', ''
            raise
        name = oneline(u.get('name'), 120) if isinstance(u, dict) else ''
        if isinstance(u, dict) and u.get('type') == 'bot':
            self.bots.add(uid)
        email = str(((u.get('person') or {}).get('email')) or '').strip().lower() if isinstance(u, dict) and u.get('type') == 'person' else ''
        known[uid] = [name, email if re.fullmatch(r'[^@\s<>]{1,64}@[^@\s<>]{1,253}', email) else '']
        return tuple(known[uid])

    # ------------------------------------------------------------------------------------------- reads
    def pages(self, since, cursor=None):
        """Pages edited since `since`, newest first, at most MAX_SEARCH searches: (pages, next cursor or None). A cursor
        kept from an earlier run that Notion no longer takes (400 or 404) starts the search over from the newest page,
        once: at most MAX_SEARCH + 1 calls."""
        found, kept, n = [], bool(cursor), 0
        while n < MAX_SEARCH:
            n += 1
            try:
                page = self.call('POST', 'search', body={'filter': {'property': 'object', 'value': 'page'},
                                                          'sort': {'direction': 'descending', 'timestamp': 'last_edited_time'},
                                                          'page_size': 50, **({'start_cursor': cursor} if cursor else {})})
            except self.helpers.SourceError as error:
                if not (kept and error.category == 'notion_http' and error.status in (400, 404)):
                    raise
                cursor, kept, n = None, False, 0
                continue
            kept = False  # only the kept cursor can have run out; the ones Notion just gave are fresh
            results = [p for p in page.get('results') or () if isinstance(p, dict) and plain_id(p.get('id'))]
            fresh = [p for p in results if (stamp(p.get('last_edited_time')) or since) >= since]
            found += fresh
            cursor = page.get('next_cursor')
            if len(fresh) < len(results) or not page.get('has_more') or not cursor:
                return found, None
        return found, cursor

    def comments(self, block_id):
        """The open comments on a page or block, oldest first (Notion lists only unresolved ones)."""
        out, cursor = [], None
        for _ in range(5):
            try:
                page = self.call('GET', 'comments', query={'block_id': dashed(block_id), 'page_size': 100,
                                                           **({'start_cursor': cursor} if cursor else {})})
            except self.helpers.SourceError as error:
                if error.status in GONE:
                    return out  # comments closed to this integration, or the page is gone
                raise
            out += [c for c in page.get('results') or () if isinstance(c, dict) and c.get('id')]
            cursor = page.get('next_cursor')
            if not page.get('has_more') or not cursor:
                break
        return out

    def children(self, block_id, limit=1000, budget=None):
        """A block's children, 100 a read; with budget ({'calls': n}), at most n reads, counted down across calls. One
        that stops with more left (the limit or the budget) sets budget['cut']."""
        out, cursor = [], None
        while True:
            if budget is not None and budget['calls'] <= 0:
                budget['cut'] = True
                break
            if budget is not None:
                budget['calls'] -= 1
            page = self.call('GET', f'blocks/{plain_id(block_id)}/children',
                             query={'page_size': 100, **({'start_cursor': cursor} if cursor else {})})
            out += [b for b in page.get('results') or () if isinstance(b, dict) and b.get('id')]
            cursor = page.get('next_cursor')
            if not page.get('has_more') or not cursor:
                break
            if len(out) >= limit:
                if budget is not None:
                    budget['cut'] = True
                break
        return out[:limit]

    def page(self, page_id):
        return self.call('GET', 'pages/' + plain_id(page_id))

    def gone(self, error):
        """A page Notion no longer has or shares with the integration (GONE) as docs_gone, the category every Docs
        provider gives such a file (doc_writes.CANT_OPEN, machine/app/docs.py): said plainly, never tried again. Any
        other error as it was."""
        if error.category == 'notion_http' and error.status in GONE:
            return self.helpers.SourceError('docs_gone', error.status, route=error.route)
        return error

    def live(self, page_id):
        """The page, docs_gone when it is gone, unshared or in the trash."""
        try:
            page = self.page(page_id)
        except self.helpers.SourceError as error:
            raise self.gone(error) from None
        if page.get('in_trash') or page.get('archived'):
            raise self.helpers.SourceError('docs_gone', 404)
        return page

    def schema(self, parent, cache):
        """The schema (status groups and options) of the data source a database item sits in, or {} when Notion won't
        give it: gone, or refused (400). The task is then read from its own properties. A parent that names only its
        database (older answers) is looked up through the database: its one data source, or {} when it has several."""
        key = plain_id(parent.get('data_source_id'))
        if not key and parent.get('type') == 'database_id' and plain_id(parent.get('database_id')):
            base = plain_id(parent['database_id'])
            if 'db:' + base not in cache:
                try:
                    found = self.call('GET', 'databases/' + base)
                except self.helpers.SourceError as error:
                    if error.status not in GONE + (400,):
                        raise
                    found = {}
                sources = [plain_id((s or {}).get('id')) for s in (found or {}).get('data_sources') or () if isinstance(s, dict)]
                cache['db:' + base] = sources[0] if len(sources) == 1 and sources[0] else ''
            key = cache['db:' + base]
        if not key:
            return {}
        if key not in cache:
            try:
                cache[key] = self.call('GET', 'data_sources/' + key)
            except self.helpers.SourceError as error:
                if error.status not in GONE + (400,):
                    raise
                cache[key] = {}
        return cache[key]

    def text(self, page_id):
        """A page's title, link and text: its blocks, a line each, two levels deep. A page gone, unshared or in the
        trash: docs_gone."""
        page = self.live(page_id)
        try:
            text = self.blocks_text(page_id)['text']
        except self.helpers.SourceError as error:
            raise self.gone(error) from None  # gone since it was read a moment ago
        return {'name': page_title(page), 'webViewLink': page.get('url')}, text

    def blocks_text(self, page_id, chars=MAX_TEXT, budget=None, markdown=False, deep=1):
        """A page's blocks as text: {text, cut, top, meetings}. text: a line each, `deep` levels below the top, until it
        passes `chars` characters or the budget's reads run out (children). cut: something was left out (those limits,
        or blocks below `deep`). top: the page's own blocks, when all were read. meetings: each Notion AI meeting notes
        block on it, {id, text (its title, summary and notes), start_at, end_at (its calendar event's, where Notion gives
        them), transcript_block}; its transcript is read on its own (sync). markdown: headings, lists, to-do boxes."""
        budget = budget if budget is not None else {'calls': 10 ** 6}
        lines, size, meetings, top = [], [0], [], {}

        def walk(block_id, depth, meeting):
            blocks = self.children(block_id, 400, budget)
            if depth == 0:
                top.update(blocks=blocks, whole=not budget.get('cut'))
            for b in blocks:
                if size[0] > chars:
                    budget['cut'] = True
                    return
                kind = b.get('type')
                body = b.get(kind) if isinstance(b.get(kind), dict) else {}
                said = rich_plain(body.get('rich_text') or body.get('text'))
                parts, inside = [], meeting
                if kind == 'child_page':
                    said = body.get('title') or ''
                elif kind in ('file', 'pdf'):  # a file on the page: its name (Notion's own link to it runs out in an hour)
                    said = '[file] ' + (oneline(body.get('name'), 200) or oneline(rich_plain(body.get('caption')), 200))
                elif kind in MEETING_BLOCKS:
                    when = body.get('calendar_event') if isinstance(body.get('calendar_event'), dict) else {}
                    held = body.get('children') if isinstance(body.get('children'), dict) else {}
                    inside = {'id': plain_id(b['id']), 'lines': [],
                              **{k: str(when[f])[:40] for k, f in (('start_at', 'start_time'), ('end_at', 'end_time')) if stamp(when.get(f))},
                              **({'transcript_block': plain_id(held['transcript_block_id'])} if plain_id(held.get('transcript_block_id')) else {})}
                    meetings.append(inside)
                    said = '# ' + (oneline(rich_plain(body.get('title')), 200) or 'Meeting notes')
                    parts = [plain_id(held.get(k)) for k in ('summary_block_id', 'notes_block_id') if plain_id(held.get(k))]
                elif markdown and said.strip():
                    said = ('- [x] ' if body.get('checked') else '- [ ] ') if kind == 'to_do' else MARKS.get(kind, '')
                    said += rich_plain(body.get('rich_text'))
                if said.strip():
                    lines.append(('  ' * depth) + said)
                    if inside is not None:  # a meeting's own lines: its block and what is below it
                        inside['lines'].append(('  ' * depth) + said)
                    size[0] += len(said) + 1
                nested = parts or (b.get('has_children') and kind not in ('child_page', 'child_database'))
                if nested and depth >= deep:
                    budget['cut'] = True  # below what this read goes into
                elif nested:
                    for part in parts or [b['id']]:
                        walk(part, depth + 1, inside)
        walk(page_id, 0, None)
        return {'text': '\n'.join(lines), 'cut': bool(budget.get('cut')) or size[0] > chars, 'top': top['blocks'] if top.get('whole') else None,
                'meetings': [{**{k: v for k, v in m.items() if k != 'lines'}, 'text': '\n'.join(m['lines'])} for m in meetings]}

    def find(self, words):
        page = self.call('POST', 'search', body={'query': words, 'filter': {'property': 'object', 'value': 'page'}, 'page_size': MAX_FOUND})
        return [{'file_id': plain_id(p['id']), 'title': page_title(p), 'url': p.get('url'), 'at': p.get('last_edited_time')}
                for p in page.get('results') or () if isinstance(p, dict) and plain_id(p.get('id'))][:MAX_FOUND]


# ------------------------------------------------------------------------------------------- tasks

def in_database(page):
    """The parent of a database item (its data source's, or its database's in answers before 2025-09-03), else None."""
    parent = (page or {}).get('parent')
    return parent if isinstance(parent, dict) and parent.get('type') in ('data_source_id', 'database_id') else None


def done_box(props):
    """The checkbox that says a database item is done: one named so; without one, the first, unless a select gives the
    item's status (then a box is about something else: Billable, Urgent). None: no box says it."""
    boxes = [n for n, p in props.items() if isinstance(p, dict) and p.get('type') == 'checkbox']
    named = next((n for n in boxes if DONE_BOX.search(n)), None)
    if named or any(isinstance(p, dict) and p.get('type') == 'select' and STATUS_NAME.search(n) for n, p in props.items()):
        return named
    return next(iter(boxes), None)


def task_of(page, owner, schema):
    """{due, status, done} of a database item a person property assigns to the owner, else None."""
    if not in_database(page):
        return None
    props = page.get('properties') or {}
    if not any(isinstance(p, dict) and p.get('type') == 'people' and any(plain_id((u or {}).get('id')) == owner for u in p.get('people') or ())
               for p in props.values()):
        return None
    due, status, done = None, '', None
    dates = [(n, p) for n, p in props.items() if isinstance(p, dict) and p.get('type') == 'date' and (p.get('date') or {}).get('start')]
    if dates:
        name, prop = sorted(dates, key=lambda d: not DUE_WORDS.search(d[0]))[0]
        due = str((prop.get('date') or {}).get('end') or prop['date']['start'])[:25]
    groups = {}
    for n, p in ((schema or {}).get('properties') or {}).items():
        if isinstance(p, dict) and p.get('type') == 'status':
            for g in (p.get('status') or {}).get('groups') or ():
                for oid in g.get('option_ids') or ():
                    groups[oid] = str(g.get('name') or '')
    box = done_box(props)
    for n, p in props.items():
        if not isinstance(p, dict):
            continue
        if p.get('type') == 'status' and isinstance(p.get('status'), dict):
            status = oneline(p['status'].get('name'), 60)
            group = groups.get(p['status'].get('id'))
            done = (group.lower() == 'complete') if group else bool(DONE_WORDS.fullmatch(status))
        elif n == box and done is None:
            done = bool(p.get('checkbox'))
            status = status or ('Checked' if done else 'Not checked')
        elif p.get('type') == 'select' and STATUS_NAME.search(n) and status in ('', 'Checked', 'Not checked'):
            status = oneline((p.get('select') or {}).get('name'), 60) or status
            done = bool(done or DONE_WORDS.fullmatch(status))
    return {'due': due, 'status': status, 'done': bool(done)}


def done_change(page, schema):
    """(property name, the value that marks this item done) for a PATCH of its properties, or None."""
    props = page.get('properties') or {}
    for n, p in props.items():
        if isinstance(p, dict) and p.get('type') == 'status':
            spec = (((schema or {}).get('properties') or {}).get(n) or {}).get('status') or {}
            complete = next((g for g in spec.get('groups') or () if str(g.get('name') or '').lower() == 'complete'), None)
            options = {o.get('id'): o.get('name') for o in spec.get('options') or ()}
            chosen = next((options[i] for i in (complete or {}).get('option_ids') or () if options.get(i) and DONE_WORDS.fullmatch(options[i])),
                          next((options[i] for i in (complete or {}).get('option_ids') or () if options.get(i)), None))
            chosen = chosen or next((o for o in options.values() if o and DONE_WORDS.fullmatch(o)), None)
            if chosen:
                return n, {'status': {'name': chosen}}
    if box := done_box(props):
        return box, {'checkbox': True}
    for n, p in props.items():
        if isinstance(p, dict) and p.get('type') == 'select' and STATUS_NAME.search(n):
            options = [o.get('name') for o in (((schema or {}).get('properties') or {}).get(n) or {}).get('select', {}).get('options') or ()]
            chosen = next((o for o in options if o and DONE_WORDS.fullmatch(o)), None)
            if chosen:
                return n, {'select': {'name': chosen}}
    return None


# ------------------------------------------------------------------------------------------- events

def event(account, kind, key, at, title, body, meta, reviewed=False):
    return {'account_id': account['id'], 'source_id': kind.split('.')[1] + ':' + key, 'kind': kind, 'occurred_at': at,
            'title': oneline(title or 'Untitled', 1000), 'body': str(body or '')[:40000], 'metadata': meta, 'deleted': False,
            **({'reviewed': True} if reviewed else {})}


def sender(name, email):
    return f'{name} <{email}>' if name and email else email or name


def graph_email(store, name):
    """The address of the one Graph person with exactly this full name (two words or more), else ''. How someone whose
    Notion address the integration may not read is still linked, carefully: never a first name, never a name two people
    share."""
    name = oneline(name, 120)
    if len(name.split()) < 2 or not hasattr(store, 'connect'):
        return ''
    try:
        with store.connect() as db:
            rows = db.execute("SELECT info FROM graph_nodes WHERE kind='person' AND name=? COLLATE NOCASE LIMIT 3", (name,)).fetchall()
    except Exception:  # noqa: BLE001  (a Graph that is busy or not built yet: nobody linked, never a failed sync)
        return ''
    if len(rows) != 1:
        return ''
    try:
        ids = json.loads(rows[0][0] or '{}').get('ids') or []
    except (ValueError, TypeError):
        return ''
    emails = sorted({i[6:] for i in ids if isinstance(i, str) and i.startswith('email:')})
    return emails[0] if len(emails) == 1 else ''


def comment_events(account, store, source, owner, page, comments, start, seen, people, asked):
    """notion.comment and notion.mention events from one page's open comments, and the owner's open asks on it
    (`asked`: page id -> the time of their latest open comment, for the edit heads-up)."""
    out = []
    page_id = plain_id(page['id'])
    owned = plain_id((page.get('created_by') or {}).get('id')) == owner
    title = page_title(page) or 'Untitled'
    link = str(page.get('url') or '')
    threads = {}
    for c in comments:
        threads.setdefault(plain_id(c.get('discussion_id')) or plain_id(c.get('id')), []).append(c)
    for discussion, thread in threads.items():
        thread.sort(key=lambda c: str(c.get('created_time') or ''))
        mine = [c for c in thread if plain_id((c.get('created_by') or {}).get('id')) == owner]
        if mine:
            last = max(str(c.get('created_time') or '') for c in mine)
            asked[page_id] = max(asked.get(page_id, ''), last)
        for i, c in enumerate(thread):
            author = plain_id((c.get('created_by') or {}).get('id'))
            at = stamp(c.get('created_time'))
            if not author or author in (owner, getattr(source, 'bot_user', ''), plain_id((source.signin or {}).get('bot_id'))) or not at or at < start:
                continue
            key = short_id(page_id, discussion, plain_id(c.get('id')))
            edited = str(c.get('last_edited_time') or c.get('created_time'))
            if seen.get(key) == edited:
                continue
            mention = mentioned(c.get('rich_text'), owner)
            in_it = any(plain_id((p.get('created_by') or {}).get('id')) == owner for p in thread[:i])
            if not (mention or owned or in_it):
                continue
            seen.pop(key, None)  # edited since: the newest end, so the trim keeps it
            seen[key] = edited
            name, email = source.person(author, people)
            matched = '' if email else graph_email(store, name)
            said = rich_plain(c.get('rich_text'))
            earlier = [f"{source.person(plain_id((p.get('created_by') or {}).get('id')), people)[0] or 'Someone'}: {rich_plain(p.get('rich_text'))}"
                       for p in thread[:i]][-5:]
            body = ('\n'.join(earlier) + '\n\n' if earlier else '') + f'{name or "Someone"}: {said}'
            url = link + ('&' if '?' in link else '?') + 'd=' + discussion if link.startswith('https://') else ''
            out.append(event(account, 'notion.mention' if mention else 'notion.comment', key, at.isoformat(), title, body, {
                'provider': 'notion', 'file_id': page_id, 'comment_id': discussion, 'reply_id': plain_id(c.get('id')),
                'doc_title': title, 'from': sender(name, email or matched), 'from_name': name,
                **({'from_email': email or matched} if email or matched else {}), **({'matched_by': 'name'} if matched else {}),
                'to': account.get('member_email') or '', 'owned': owned, 'mention': mention, **({'source_url': url} if url else {})}))
    return out


def trim(mapping, keep):
    return dict(list(mapping.items())[-keep:]) if len(mapping) > keep else mapping


def wanted(page, task, owner, us, start, since, now, seen, texts, older=()):
    """Why a page comes in with its text, or None: 'added' (someone else added it since the last sync, the first sync
    excepted), 'refresh' (it came in before and changed since, whoever changed it, or history brought it in: `older`),
    'own' (the owner made it or edited it last, in the last FRESH_DAYS, and this edit isn't read yet), 'wait' (any of
    those, edited in the last SETTLE_MINUTES: a later run reads it, as the search's overlap finds it again). Never a
    task of theirs."""
    if task:
        return None
    page_id = plain_id(page['id'])
    known = kept(texts, page_id)
    creator = plain_id((page.get('created_by') or {}).get('id'))
    editor = plain_id((page.get('last_edited_by') or {}).get('id'))
    created, edited = stamp(page.get('created_time')), stamp(page.get('last_edited_time'))
    changed = known.get('at') != page.get('last_edited_time')
    why = None
    if created and created >= start and creator and creator not in us and since is not None and not known \
            and short_id(page_id, 'page') not in seen and (page.get('created_by') or {}).get('object') == 'user':
        why = 'added'  # a database row comes in only as a meeting's notes, or made by an integration (sync)
    elif known.get('keys') and changed:
        why = 'refresh'  # its events say what it said: an edit, or emptying it, replaces that
    elif owner in (creator, editor) and edited and edited >= now - dt.timedelta(days=FRESH_DAYS) and changed:
        why = 'own'
    elif page_id in older and changed:
        why = 'refresh'  # its history row takes the new text, as history: context, never news
    return 'wait' if why and edited and edited > now - dt.timedelta(minutes=SETTLE_MINUTES) else why


def kept(texts, page_id):
    """What the state keeps of a page read before: {at (its last_edited_time then), digest, keys ([kind, key] of the
    events with its text), added (it came in as added by someone else)}, else {}."""
    found = texts.get(page_id)
    return found if isinstance(found, dict) else {}


def page_records(source, account, page, read, meta, why, added, owner, since, now, people, budget):
    """The events a page's read makes: [(kind, key, at, body, meta, reviewed)]. A meeting's own record, as Granola's
    (machine/meetings/meeting_notes.py NOTION), for each Notion AI meeting notes block (notion.notes, and notion.transcript of its
    transcript) or a transcript page (notion.transcript); else the page (notion.page; added: as someone else added it,
    and a database row only when an integration made it). Empty bodies are left out."""
    from machine.meetings import meeting_notes  # noqa: PLC0415 - top-level module: the same transcript test a meeting's own record gets
    page_id = plain_id(page['id'])
    creator = plain_id((page.get('created_by') or {}).get('id'))
    name, email = source.person(creator, people)
    made = stamp(page.get('created_time')) or now
    news = not (why == 'own' and since is None)  # the first sync's own pages are context, never news
    cut = {'truncated': True} if read['cut'] else {}
    out = []

    def record(kind, key, body, when, keep, cut_too=False):
        # matched to the calendar meeting at that time (meeting_notes.match): Notion's own meeting times when it gives
        # them, else when the page was made, which only a meeting going on then (and only one) takes
        begun, ended = stamp(when.get('start_at')), stamp(when.get('end_at'))
        m = {**meta, 'start_at': (begun or made).isoformat(), **({'start_guessed': True} if not begun else {}),
             **({'end_at': ended.isoformat()} if begun and ended and ended > begun else {}),
             **({'from_name': name} if name else {}), **({'from_email': email} if email else {}),
             **({'host_email': email} if email and creator == owner else {}),
             **({'truncated': True} if cut_too or len(body) > keep else {})}
        out.append((kind, key, (begun or made).isoformat(), body[:keep], m, not news))

    meetings = read['meetings']
    for m in meetings:
        notes = read['text'] if len(meetings) == 1 else m['text']  # one meeting: the page around it is its notes too
        record('notion.notes', m['id'], notes, m, TEXT_KEEP, read['cut'])
        if m.get('transcript_block'):
            try:
                spoken = source.blocks_text(m['transcript_block'], TRANSCRIPT_KEEP, budget, markdown=True)
            except source.helpers.SourceError as error:
                if error.status not in GONE:
                    raise
                continue
            record('notion.transcript', m['id'], spoken['text'], m, TRANSCRIPT_KEEP, spoken['cut'])
    if not meetings and meeting_notes.looks_like_transcript(read['text']):
        record('notion.transcript', page_id, read['text'], {}, TEXT_KEEP, read['cut'])  # as a transcription tool writes one
    elif not meetings and added and (not (name or email) or in_database(page) and creator not in source.bots):
        pass  # a CRM entry, a ticket: a row only comes in as a meeting's notes, or made by an integration (a notes app)
    elif not meetings:
        text = read['text']
        if added:
            text = f'{name or "Someone"} added “{meta["doc_title"]}” in Notion.' + (f'\n\n{text}' if text.strip() else '')
            m = {**meta, **cut, 'from': sender(name, email), 'from_name': name, **({'from_email': email} if email else {}),
                 'to': account.get('member_email') or ''}
            out.append(('notion.page', page_id, made.isoformat(), text[:TEXT_KEEP + 200], m, False))  # news
        else:
            out.append(('notion.page', page_id, (stamp(page.get('last_edited_time')) or now).isoformat(), text[:TEXT_KEEP],
                        {**meta, **cut, 'own': True}, not news))
    return [r for r in out if r[3].strip()]


def page_gone(source, page_id):
    """True when Notion says this page is gone for the integration: deleted or no longer shared with it (404), or in the
    trash. False when it is there. None on a 403: a capability the integration lacks is the whole connection's, never
    one page's. Anything else (401, 429, 5xx, the network) is raised to the sync's own handling."""
    try:
        found = source.page(page_id)
    except source.helpers.SourceError as error:
        if error.category == 'notion_http' and error.status == 404:
            return True
        if error.category == 'notion_http' and error.status == 403:
            return None
        raise
    return bool(found.get('in_trash') or found.get('archived'))


def held(store, account_id):
    """{page id: [(kind, source id)]} of this connection's events still kept, by the page each is about (file_id)."""
    with store.connect() as db:
        rows = db.execute(f"SELECT kind,source_id,metadata FROM events WHERE account_id=? AND deleted=0 AND kind IN ({','.join('?' * len(KINDS))})",
                          (account_id, *KINDS)).fetchall()
    out = {}
    for r in rows:
        try:
            fid = plain_id((json.loads(r['metadata'] or '{}') or {}).get('file_id'))
        except (TypeError, ValueError, AttributeError):
            continue
        if fid:
            out.setdefault(fid, []).append((r['kind'], r['source_id']))
    return out


PAGE_MAPS = ('texts', 'tasks', 'asked', 'edits')  # the checkpoint's maps by page id


def forget_pages(store, account, page_ids, at, state, local=()):
    """Everything this connection kept about pages Notion says are gone (page_gone): its text, meeting records, task,
    comments and heads-ups become tombstones, so their text, earlier versions and vectors go (Store.commit_page). This
    account's only. Committed now whatever the rest of the run does, with the checkpoint as it was saved (`state`)
    less those pages (its maps, and a cycle's pending snapshot, which would bring a task back), so no later run brings
    them back from it. local: the run's own copies of the maps, those pages taken out too."""
    gone = {plain_id(p) for p in page_ids} - {''}
    for mapping in [*local, *[state[k] for k in PAGE_MAPS if isinstance(state.get(k), dict)]]:
        for page_id in gone:
            mapping.pop(page_id, None)
    if isinstance(state.get('cycle'), dict) and state['cycle'].get('pending'):
        state['cycle'] = {**state['cycle'], 'pending': [p for p in state['cycle']['pending'] if plain_id(p.get('id')) not in gone]}
    rows = [row for page_id, found in held(store, account['id']).items() if page_id in gone for row in found] if gone else []
    store.commit_page(account['id'], state, [{
        'account_id': account['id'], 'source_id': source_id, 'kind': kind, 'occurred_at': at, 'title': '', 'body': '',
        'metadata': {}, 'deleted': True, 'gone': 'deleted', 'reviewed': True} for kind, source_id in rows], record_sync=False)


def recheck(store, source, account, state, at, local):
    """RECHECK_PAGES kept pages asked for again (page_gone), in turn from where the last run stopped: unsharing a page
    changes no edit time, so the search never brings it back to say so. Those gone are forgotten (forget_pages) and
    where the round got is saved with them, even when a later ask or the rest of the sync fails: a failed ask is asked
    first next time, and its 429 waits Notion's Retry-After (the sync's own retry). A 403 stops the round where it is,
    for a later run. Returns the pages found gone."""
    pages = sorted(held(store, account['id']))
    after = str(state.get('recheck') or '')
    turn = ([p for p in pages if p > after] + [p for p in pages if p <= after])[:RECHECK_PAGES]
    gone = []
    if not turn:
        return set()
    try:
        for page_id in turn:
            found = page_gone(source, page_id)
            if found is None:
                break
            if found:
                gone.append(page_id)
            state['recheck'] = page_id
    finally:
        forget_pages(store, account, gone, at, state, local)
    return set(gone)


def sync(store, config, account, helpers):
    source = Source(config, account, helpers)
    me = source.verify()
    owner = me['id']
    # the owner and this connection itself: a page it made or an edit it applied (each one approved) is never news
    us = {owner, getattr(source, 'bot_user', ''), plain_id((source.signin or {}).get('bot_id'))} - {''}
    state = dict(store.checkpoint(account['id']) or {})
    now = stamp(helpers.now())
    since = stamp(state.get('since'))
    cycle = dict(state.get('cycle') or {'at': now.isoformat()})
    start = (since - dt.timedelta(hours=OVERLAP_HOURS)) if since else stamp(cycle['at']) - dt.timedelta(days=int(config.get('bootstrap_days', 7)))
    seen, people = dict(state.get('seen') or {}), dict(state.get('people') or {})
    source.bots = set(state.get('bots') or ())
    asked, tasks, edits = dict(state.get('asked') or {}), dict(state.get('tasks') or {}), dict(state.get('edits') or {})
    texts = dict(state.get('texts') or {})
    gone = recheck(store, source, account, state, now.isoformat(), (texts, tasks, asked, edits))
    cycle = dict(state.get('cycle') or cycle)  # its pending snapshot without the pages just found gone
    # A cycle whose search reached its end only works through what it left pending: searching again would bring back
    # the pages already read and keep the queue full for ever
    found, cursor = ([], None) if cycle.get('searched') else source.pages(start, cycle.get('cursor'))
    pending = list(cycle.get('pending') or []) + [p for p in found if plain_id(p['id']) not in {plain_id(q['id']) for q in cycle.get('pending') or []}]
    pending = [p for p in pending if plain_id(p['id']) not in gone]  # found gone this run: never read back in
    work, rest = pending[:MAX_PAGES], pending[MAX_PAGES:]
    schemas, events, reads = {}, [], 0
    with store.connect() as db:  # pages history brought in (history_page): kept current, and the owner's fresh edit is news
        older = {r[0].split(':', 1)[1] for r in db.execute(
            'SELECT source_id FROM events WHERE account_id=? AND history=1 AND source_id IN (SELECT value FROM json_each(?))',
            (account['id'], json.dumps(['page:' + plain_id(p['id']) for p in work])))}
    for n, page in enumerate(work):
        page_id = plain_id(page['id'])
        if page_id in gone:
            continue  # found gone this run (a page listed twice)
        # in the trash, as listed (a pending snapshot may be old): asked again, and only if it still is, forgotten now
        if (page.get('in_trash') or page.get('archived')) and page_gone(source, page_id):
            forget_pages(store, account, [page_id], now.isoformat(), state, (texts, tasks, asked, edits))
            gone.add(page_id)
            continue
        title = page_title(page) or 'Untitled'
        link = str(page.get('url') or '')
        meta = {'provider': 'notion', 'file_id': page_id, 'doc_title': title, **({'source_url': link} if link.startswith('https://') else {})}
        creator = plain_id((page.get('created_by') or {}).get('id'))
        created = stamp(page.get('created_time'))
        table = in_database(page)
        task = task_of(page, owner, None) if table else None  # classified once: a task never comes in as a page too
        why = wanted(page, task, owner, us, start, since, now, seen, texts, older)
        if why in ('own', 'added', 'refresh') and reads >= TEXT_PAGES:  # this run has read its share: this page and the rest next run
            rest = work[n:] + rest
            break
        # a task assigned to the owner: new, or its status, due date or title changed
        if task:  # its schema only for the owner's own tasks: which status counts as done
            task = task_of(page, owner, source.schema(table, schemas))
        if task:
            mark = [task['status'], task['due'], short_id(title), task['done']]
            before = tasks.get(page_id)
            if before != mark and not (before is None and task['done']):
                tasks[page_id] = mark
                when = f"Due {task['due'][:10]}." if task['due'] else 'No due date.'
                body = (f'Assigned to you in Notion. {when}' + (f" Status: {task['status']}." if task['status'] else '')
                        + (' Done in Notion.' if task['done'] else ''))
                events.append(event(account, 'notion.task', page_id, (stamp(page.get('last_edited_time')) or now).isoformat(), title, body,
                                    {**meta, 'task': True, 'due': task['due'], 'status': task['status'], 'done': task['done']},
                                    reviewed=bool(before is not None and (task['done'] or before[3]))))
            elif before is None:
                tasks[page_id] = mark
        elif page_id in tasks and table:
            tasks.pop(page_id)  # no longer the owner's
        # its text: one event a page (or a meeting's record), a new version on an edit, emptied when its text is gone
        key = short_id(page_id, 'page')
        read = None
        if why in ('own', 'added', 'refresh'):
            reads += 1
            known = kept(texts, page_id)
            added = why == 'added' or bool(known.get('added'))
            try:
                read = source.blocks_text(page_id, TEXT_KEEP, {'calls': TEXT_CALLS}, markdown=True, deep=2)
                made = page_records(source, account, page, read, meta, why, added, owner, since, now, people, {'calls': TEXT_CALLS})
            except helpers.SourceError as error:
                if error.status not in GONE:
                    raise
                read, made = None, None  # deleted, or no longer shared with the integration, since it was listed
                if page_gone(source, page_id):  # the page itself, asked once more: never a block or a capability's 403
                    forget_pages(store, account, [page_id], now.isoformat(), state, (texts, tasks, asked, edits))
                    gone.add(page_id)
                    continue
            if made is not None:
                if why == 'added':
                    seen[key] = 'page'
                digest = short_id(title, *[r[3] for r in made])[:16]
                keys = [[r[0], r[1]] for r in made]
                texts.pop(page_id, None)  # read: the newest end, so the trim keeps it
                texts[page_id] = {'at': page.get('last_edited_time'), 'digest': digest, 'keys': keys, **({'added': True} if added else {})}
                if digest != known.get('digest'):  # touched, its title and text as they were: nothing new to review
                    for kind, k, at, body, m, reviewed in made:
                        events.append(event(account, kind, k, at, title, body, m, reviewed=reviewed)
                                      | ({'signal': True} if why == 'own' and not reviewed and page_id in older else {}))
                    for kind, k in known.get('keys') or ():
                        if [kind, k] not in keys:  # its text is gone (emptied, or a meeting block removed): so is what it said
                            events.append(event(account, kind, k, (stamp(page.get('last_edited_time')) or now).isoformat(), title, '',
                                                {**meta, 'emptied': True}, reviewed=True))
        elif why != 'wait' and key not in seen and created and creator and creator not in us:
            seen[key] = 'page'
        # comments: on the page, and inline on the first blocks of a page the owner made (those its text read already)
        comments = source.comments(page_id)
        if creator == owner:
            blocks = (read or {}).get('top')
            if blocks is None:
                try:
                    blocks = source.children(page_id, MAX_BLOCKS)
                except helpers.SourceError as error:
                    if error.status not in GONE:
                        raise
                    blocks = []  # deleted, or no longer shared with the integration, since it was listed: the rest are read
            for block in blocks[:MAX_BLOCKS]:
                comments += source.comments(block['id'])
        events += comment_events(account, store, source, owner, page, comments, start, seen, people, asked)
        # someone changed a page the owner asked to have changed (an open comment of theirs): a quiet heads-up
        editor = plain_id((page.get('last_edited_by') or {}).get('id'))
        edited = str(page.get('last_edited_time') or '')
        if page_id in asked and editor and editor not in us and edited > asked[page_id] and edits.get(page_id) != edited:
            edits[page_id] = edited
            name, email = source.person(editor, people)
            events.append(event(account, 'notion.edit', page_id + ':' + short_id(edited)[:12], (stamp(edited) or now).isoformat(), title,
                                f'{name or "Someone"} changed “{title}”, which you asked to have changed.',
                                {**meta, 'heads_up': True, 'from': sender(name, email), 'from_name': name,
                                 **({'from_email': email} if email else {}), 'to': account.get('member_email') or ''}))
    # what this run found gone stays gone: nothing it read of those pages before (a page listed twice) is saved again
    events = [e for e in events if plain_id((e.get('metadata') or {}).get('file_id')) not in gone]
    rest = [p for p in rest if plain_id(p['id']) not in gone]
    for mapping in (texts, tasks, asked, edits):
        for page_id in gone:
            mapping.pop(page_id, None)
    more = bool(rest or cursor)
    state.update(seen=trim(seen, SEEN_KEEP), people=trim(people, PEOPLE_KEEP), asked=trim(asked, 500), tasks=trim(tasks, 1000),
                 edits=trim(edits, 500), texts=trim(texts, 1000), bots=sorted(source.bots & set(people)), cycle={'at': cycle['at'], 'cursor': cursor, 'pending': rest, 'searched': not cursor} if more else None,
                 coverage_complete=not more, writes=sorted(writes_on(config, account, helpers)), replies=True,
                 coverage='Notion catching up.' if more else 'Notion caught up.')
    state.update(visible(source, state, now))
    if not more:
        state['since'] = cycle['at']
    store.commit_page(account['id'], state, events)
    return {'mode': 'incremental', 'events': len(events), 'more': more}


def visible(source, state, now):
    """How many pages a pasted token sees, when FEW_PAGES or fewer (checkpoint `visible`, None otherwise): Notion shows an
    integration only what the owner shared with it there, which looks like nothing to read. One small search: every sync
    while few, else once a day. A sign-in picks its pages in Notion's own window and is not asked about."""
    if source.signin is not None:
        return {'visible': None}
    looked = stamp(state.get('visible_at'))
    if state.get('visible') is None and looked and now - looked < dt.timedelta(days=1):
        return {}
    try:
        found = source.call('POST', 'search', body={'filter': {'property': 'object', 'value': 'page'}, 'page_size': FEW_PAGES + 1})
    except source.helpers.SourceError:
        return {}  # as it was: the sync itself says what is wrong
    count = len([p for p in found.get('results') or () if isinstance(p, dict)])
    return {'visible': None if found.get('has_more') or count > FEW_PAGES else count, 'visible_at': now.isoformat()}


def check(config, account, helpers):
    """A real read without storing anything: the token works and says who the owner is in which workspace."""
    Source(config, account, helpers).verify()


def refresh(store, config, account, helpers):
    """An action-only connection (Brings in signals off): nothing read, only what it may do, kept for its card."""
    state = dict(store.checkpoint(account['id']) or {})
    state.update(provider='notion', replies=not account.get('shared'), writes=sorted(writes_on(config, account, helpers)),
                 coverage='Action-only: nothing synced.')
    store.commit_page(account['id'], state, [], record_sync=False)


def history_page(config, account, helpers, state, upper, target):
    """One small step of older pages, kept as history (machine/app/history.py history_connector): every page the
    integration may see, most recently edited first, last edited before `upper` and back to `target`, HISTORY_PAGES a
    step, each with its text as the live sync reads it (page_records; a meeting's notes as its own record). Never a task
    of the owner's (the sync's notion.task). Returns (events, done). state keeps Notion's search cursor, the last edit
    it reached (`at`; a cursor Notion no longer takes starts the search over, skipping what was edited since then:
    `resume`) and the people asked about. A 429 raises with its Retry-After, and all history rests."""
    source = Source(config, account, helpers)
    owner = str(account.get('member_id') or '')
    upper, target, resume = stamp(upper), stamp(target), stamp(state.get('resume'))
    cursor = state.get('cursor')
    try:
        found = source.call('POST', 'search', body={'filter': {'property': 'object', 'value': 'page'},
                                                   'sort': {'direction': 'descending', 'timestamp': 'last_edited_time'},
                                                   'page_size': HISTORY_PAGES, **({'start_cursor': cursor} if cursor else {})})
    except helpers.SourceError as error:
        if not (cursor and error.category == 'notion_http' and error.status in (400, 404)):
            raise
        state.update(cursor=None, resume=state.get('at'))  # Notion no longer takes it: from the newest again, to where it got
        return [], False
    people, events, old = dict(state.get('people') or {}), [], False
    for page in found.get('results') or ():
        edited = stamp(page.get('last_edited_time')) if isinstance(page, dict) and plain_id(page.get('id')) else None
        if not edited or edited >= upper or resume and edited >= resume:
            continue  # the live sync's, or read before a lost cursor
        if edited < target:
            old = True
            break
        state.pop('resume', None)
        state['at'] = edited.isoformat()
        if in_database(page) and task_of(page, owner, None):
            continue
        page_id, title, link = plain_id(page['id']), page_title(page) or 'Untitled', str(page.get('url') or '')
        meta = {'provider': 'notion', 'file_id': page_id, 'doc_title': title, **({'source_url': link} if link.startswith('https://') else {})}
        try:
            read = source.blocks_text(page_id, TEXT_KEEP, {'calls': TEXT_CALLS}, markdown=True, deep=2)
            made = page_records(source, account, page, read, meta, 'own', False, owner, None, edited, people, {'calls': TEXT_CALLS})
        except helpers.SourceError as error:
            if error.status not in GONE:
                raise
            continue  # deleted, or no longer shared with the integration, since it was listed
        mine = owner in (plain_id((page.get('created_by') or {}).get('id')), plain_id((page.get('last_edited_by') or {}).get('id')))
        for kind, key, at, body, m, _ in made:
            events.append(event(account, kind, key, at, title, body, m if mine else {k: v for k, v in m.items() if k != 'own'}, reviewed=True))
    state.update(people=trim(people, HISTORY_PEOPLE_KEEP), cursor=None if old else found.get('next_cursor'))
    return events, old or not found.get('has_more') or not found.get('next_cursor')


def read_text(config, account, file_id, helpers):
    """A page's title, link and text (at most MAX_TEXT characters), read once for a run the owner started."""
    info, text = Source(config, account, helpers).text(file_id)
    return {'title': info.get('name'), 'url': info.get('webViewLink'), 'text': text[:MAX_TEXT], 'truncated': len(text) > MAX_TEXT}


def find(config, account, words, helpers):
    words = oneline(words, 200)
    if not words:
        raise helpers.SourceError('docs_find_empty')
    return Source(config, account, helpers).find(words)


def writes_on(config, account, helpers):
    """What a Notion connection may write after the owner's OK: a new page, an edit, marking a task done. Its
    capabilities say whether Notion lets it; a refusal says so on the to-do. A Fleet-shared one only reads."""
    return set() if account.get('shared') else {'create', 'edit', 'done'}


def replies_on(config, account, helpers):
    return not account.get('shared')


# ------------------------------------------------------------------------------------------- the writes

class Replier(Source):
    """The one comment write: a reply in one discussion, after the owner's Post on exactly that text."""

    def __init__(self, config, account, helpers):
        if account.get('shared'):
            raise helpers.SourceError('docs_replies_unsupported')
        super().__init__(config, account, helpers)

    def thread(self, file_id, discussion):
        for c in self.comments(file_id):
            if plain_id(c.get('discussion_id')) == plain_id(discussion):
                return c
        try:
            blocks = self.children(file_id, MAX_BLOCKS)
        except self.helpers.SourceError as error:
            if error.status not in GONE:
                raise
            return None  # the page is gone or no longer shared: so is the discussion
        for block in blocks:
            for c in self.comments(block['id']):
                if plain_id(c.get('discussion_id')) == plain_id(discussion):
                    return c
        return None

    def comment(self, file_id, comment_id):
        """The discussion, as Docs' transport reads it: its replies, or {'deleted': True} once it is resolved or gone."""
        found = self.thread(file_id, comment_id)
        if not found:
            return {'deleted': True}
        replies = [c for c in self.comments(file_id) if plain_id(c.get('discussion_id')) == plain_id(comment_id)] or [found]
        return {'id': comment_id, 'replies': replies}

    def mine(self, comment):
        """[(id, created, text)] of the replies posted through this connection: as its integration, or as the owner."""
        bot = plain_id((self.signin or {}).get('bot_id'))
        if not bot:
            me = self.call('GET', 'users/me')
            bot = plain_id(me.get('id')) if isinstance(me, dict) else ''
        ours = {bot, plain_id(self.account.get('member_id'))} - {''}
        return [(plain_id(r.get('id')), str(r.get('created_time') or ''), ' '.join(rich_plain(r.get('rich_text')).split()))
                for r in comment.get('replies') or () if isinstance(r, dict) and plain_id((r.get('created_by') or {}).get('id')) in ours]

    def reply(self, file_id, comment_id, body):
        posted = self.call('POST', 'comments', write=True, body={'discussion_id': dashed(comment_id), 'rich_text': runs(body)})
        return {'id': plain_id(posted.get('id'))} if isinstance(posted, dict) else {}


def runs(text):
    """Plain text as Notion rich text (2000 characters a run at most)."""
    text = str(text)
    return [{'type': 'text', 'text': {'content': text[i:i + 2000]}} for i in range(0, len(text), 2000)] or [{'type': 'text', 'text': {'content': ''}}]


def new_blocks(body):
    from machine.sending import doc_writes  # noqa: PLC0415 - top-level module: the same lines() a Google Doc or Word file gets
    return [{'object': 'block', 'type': NEW_BLOCK[style], NEW_BLOCK[style]: {'rich_text': runs(text)}} for style, text in doc_writes.lines(body)]


def paragraphs(blocks):
    """The page's top-level text blocks as Docs' paragraphs: [{text, editable, id, runs}]. A mention or an equation is a
    FIXED character; other blocks (images, tables, code, child pages) are left out."""
    out = []
    for b in blocks:
        kind = b.get('type')
        if kind not in TEXT_BLOCKS or not isinstance(b.get(kind), dict):
            continue
        text = ''
        for r in b[kind].get('rich_text') or ():
            text += str((r.get('text') or {}).get('content') or '') if r.get('type') == 'text' else FIXED
        out.append({'text': text, 'editable': not (b.get('in_trash') or b.get('archived')), 'id': plain_id(b['id']), 'kind': kind,
                    'runs': b[kind].get('rich_text') or []})
    return out


def version_of(page, blocks):
    """A page's version for an edit: a digest of its title and every top-level block as it is now. Notion stamps edits to
    the minute only, so the blocks themselves are compared."""
    parts = [page_title(page)] + [json.dumps([b.get('id'), b.get('type'), b.get('last_edited_time'), b.get(b.get('type'))],
                                             sort_keys=True, ensure_ascii=False) for b in blocks]
    return 'n:' + hashlib.sha256('\x00'.join(parts).encode()).hexdigest()[:40]


def replaced_runs(rich, start, end, new):
    """The block's rich text with [start, end) of its text replaced by `new`, every run around it as it was (its
    formatting and links); the new text takes the formatting of the first run it touches."""
    out, at, placed = [], 0, False
    for r in rich:
        size = len(str((r.get('text') or {}).get('content') or '')) if r.get('type') == 'text' else 1
        a, b = at, at + size
        at = b
        if b <= start or a >= end or r.get('type') != 'text':
            if a >= end and not placed and new:
                out.append({'type': 'text', 'text': {'content': new}})
                placed = True
            out.append(r)
            continue
        content = str(r['text'].get('content') or '')
        keep = {k: v for k, v in r.items() if k in ('type', 'annotations')}
        text = {k: v for k, v in r['text'].items() if k == 'link'}
        head, tail = content[:max(0, start - a)], content[max(0, end - a):]
        if head:
            out.append({**keep, 'text': {**text, 'content': head}})
        if not placed and new:
            out += [{**keep, 'text': {**text, 'content': new[i:i + 2000]}} for i in range(0, len(new), 2000)]
            placed = True
        if tail:
            out.append({**keep, 'text': {**text, 'content': tail}})
    if not placed and new:
        out.append({'type': 'text', 'text': {'content': new}})
    return out or [{'type': 'text', 'text': {'content': ''}}]


class Writer(Source):
    """The page writes (machine/sending/doc_writes.py decides what): a new private page, an edit pinned to the version the owner
    approved, a task marked done."""
    provider = 'notion'

    def __init__(self, config, account, helpers):
        if account.get('shared'):
            raise helpers.SourceError('docs_writes_unsupported')
        super().__init__(config, account, helpers)

    def snapshot(self, file_id):
        page = self.live(file_id)
        try:
            blocks = self.children(file_id)
        except self.helpers.SourceError as error:
            raise self.gone(error) from None
        return {'version': version_of(page, blocks), 'title': page_title(page), 'url': str(page.get('url') or ''),
                'paragraphs': paragraphs(blocks)}

    def edit(self, file_id, changes, version):
        """The approved changes, only into the page as it was approved: read again right before, nothing written when it
        changed since (409)."""
        current = self.snapshot(file_id)
        if current['version'] != version:
            return {'rejected': 409}
        paras = current['paragraphs']

        def place(needle):
            found = [k for k, p in enumerate(paras) if needle in p['text']]
            if len(found) != 1 or paras[found[0]]['text'].count(needle) != 1:
                raise ValueError(needle)
            return found[0], paras[found[0]]['text'].index(needle)
        edits, inserts = {}, []
        try:
            for order, change in enumerate(changes):
                if 'find' in change:
                    k, s = place(change['find'])
                    if FIXED in change['find']:
                        return {'rejected': 409}
                    edits.setdefault(k, []).append((s, s + len(change['find']), change['replace']))
                elif 'after' in change:
                    k, _ = place(change['after'])
                    inserts.append((paras[k]['id'], order, change['insert']))
                else:
                    inserts.append((None, order, change['append']))
        except ValueError:
            return {'rejected': 409}
        wrote = False
        try:
            for k, spans in edits.items():
                rich = paras[k]['runs']
                for s, e, new in sorted(spans, reverse=True):
                    rich = replaced_runs(rich, s, e, new)
                self.call('PATCH', 'blocks/' + paras[k]['id'], write=True, body={paras[k]['kind']: {'rich_text': rich}})
                wrote = True
            # after a paragraph: the later change first, so each lands right after its anchor in the owner's order; at the
            # end: in order
            anchored = sorted((x for x in inserts if x[0]), key=lambda x: -x[1])
            for after, _, text in anchored + [x for x in inserts if not x[0]]:
                blocks = new_blocks(text)
                for i in range(0, len(blocks), 100):
                    made = self.call('PATCH', f'blocks/{plain_id(file_id)}/children', write=True,
                                     body={'children': blocks[i:i + 100],
                                           **({'position': {'type': 'after_block', 'after_block': {'id': dashed(after)}}} if after else {})})
                    wrote = True
                    if after:  # the rest of a long insert follows the last block this one made
                        after = plain_id(((made or {}).get('results') or [{}])[-1].get('id')) or None
        except self.helpers.SourceError as error:
            if error.status not in GONE:
                raise
            # a block (or the page) gone between the read just before and this write: nothing written yet is the page
            # having changed since (409, a new draft); after part of it, unclear (reconcile reads the page, never again)
            return {} if wrote else {'rejected': 409}
        return {'message_id': 'docwrite:' + plain_id(file_id)}

    def create(self, title, body, parent=None):
        """A new private page: in the owner's Private section, or under the page they chose (parent)."""
        blocks = new_blocks(body)
        where = {'type': 'page_id', 'page_id': dashed(parent)} if plain_id(parent) else {'type': 'workspace', 'workspace': True}
        made = self.call('POST', 'pages', write=True, body={'parent': where, 'properties': {'title': {'title': runs(title)}},
                                                              'children': blocks[:100]})
        page_id = plain_id((made or {}).get('id'))
        for i in range(100, len(blocks), 100):
            self.call('PATCH', f'blocks/{page_id}/children', write=True, body={'children': blocks[i:i + 100]})
        return {'id': page_id, 'url': (made or {}).get('url')}

    def written(self, title, since):
        """The page this write made, found again by its title, made by this integration since the write started."""
        page = self.call('POST', 'search', body={'query': title, 'filter': {'property': 'object', 'value': 'page'}, 'page_size': 20})
        bot = plain_id((self.signin or {}).get('bot_id'))
        for p in page.get('results') or ():
            if page_title(p) == oneline(title, 200) and (stamp(p.get('created_time')) or since) >= since \
                    and (not bot or plain_id((p.get('created_by') or {}).get('id')) == bot):
                return {'id': plain_id(p['id']), 'url': p.get('url')}
        return None

    def task(self, file_id):
        """(page, schema, change) of an assigned task: what marks it done, or None when it is done already. A task page
        gone, unshared or in the trash: docs_gone."""
        page = self.live(file_id)
        schema = self.schema(in_database(page), {}) if in_database(page) else {}
        state = task_of(page, plain_id(self.account.get('member_id')), schema) or {}
        return page, schema, (None if state.get('done') else done_change(page, schema))

    def mark_done(self, file_id):
        page, _, change = self.task(file_id)
        if change is None:
            return {'message_id': 'docwrite:' + plain_id(file_id)}  # done in Notion already
        name, value = change
        self.call('PATCH', 'pages/' + plain_id(file_id), write=True, body={'properties': {name: value}})
        return {'message_id': 'docwrite:' + plain_id(file_id)}

