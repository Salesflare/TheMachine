"""Documents as a connection: Google Docs and Drive, or Word on OneDrive and SharePoint.

What comes in (each an event, linked to people like mail): a doc someone shared with the owner (docs.shared), a comment
or reply on a doc the owner owns or a thread they are in (docs.comment), a comment anywhere that @mentions them
(docs.mention), and new suggested edits on a doc they own (docs.suggestion; tracked changes in Word). And, as the
owner's knowledge, never news, the text of supported Google Drive and OneDrive files (docs.page, doc_pages.py):
kept current as it changes, gone when the doc is deleted or no longer shared with the owner. OneDrive's own files
come through its delta; the shared list adds files when Graph provides it.

The sign-in is the one the Machine already has for that address: Google through its token broker (google_api.py), and
Microsoft through its broker or the owner's own app (ms_graph.py). Gmail's and gog's scopes stay as they are. Reading
documents needs one more scope, which the owner grants with its own consent (Connect Google Docs, or Connect Microsoft
documents), and nothing else asks for it. Microsoft documents need no Outlook: without one on that address, the Docs
connection has a sign-in of its own (`own_grant`, microsoft_grants.docs), with only the Docs scopes, which the
Outlook mail and calendar connectors never use:

- Google: https://www.googleapis.com/auth/drive.readonly (Drive file list, comments, a doc's text and its suggestions).
  Posting an owner-approved reply to a comment needs https://www.googleapis.com/auth/drive, a second, separate consent;
  without it a reply stays a draft to post by hand.
- Microsoft: Files.ReadWrite.All, asked in the one Docs consent (it also reads: the owner's OneDrive, and files shared
  with them on OneDrive and SharePoint); a connection from before reads with Files.Read.All only, until Allow edits.
  Microsoft Graph has no way to reply to a Word comment, so a reply there is always a draft to post by hand.
  Its list of files shared with the owner (sharedWithMe) returns nothing after November 2026 and has no replacement in
  these scopes. An empty or refused list is no problem of the connection: shares, and mentions in other people's files,
  then come in as Microsoft's own mails (source-notes/outlook.md). The owner's own files are read as before.

Abilities (abilities.py): Brings in signals is the sync above. Can do things is the rest: find a doc and read its text
when a to-do needs it (find, read_text), and the writes below. Without Brings in signals it is action-only: nothing is
synced, and refresh only checks what it may do. Microsoft finds files of any kind in the owner's OneDrive, and reads the
text of Word, PDF and plain text files; what it finds is never a doc to edit (doc_write_files). Google, without drive.readonly (a restricted scope), works with two
narrow ones instead: documents.readonly reads a Google Doc by its id (a link in a to-do's messages, or one found), and
drive.file makes a new doc and finds, syncs and reads the docs this app made. A linked Google Sheet or Slides file is read
by its id too (google_files.py), with spreadsheets.readonly and presentations.readonly from Allow Sheets and Slides, or
with a wider scope the owner's gog sign-in already holds. Gmail's and gog's scopes never change.

Writes, each only after the owner's OK on exactly that: drive.replies.create through Replier, for an approved doc_reply
(next_actions.py), and a new doc or a pinned edit through Writer, for an approved doc_write (doc_writes.py). Writing docs
needs Google's drive scope (the same one as replies; a new doc also works with drive.file), and Microsoft's
Files.ReadWrite.All, which comes with connecting Microsoft OneDrive (Allow edits only for a connection from before).
A linked Sheet or Slides file is edited with drive.file, once the owner gave access to it (file_writes.py).
"""
import datetime as dt
import hashlib
import http.client
import io
import json
import re
import types
import urllib.error
import urllib.parse
import urllib.request
import zipfile
from xml.etree import ElementTree
from xml.parsers import expat

import doc_pages
import google_links
import passages

KINDS = {'docs.comment': 'Doc comment', 'docs.mention': 'Doc mention', 'docs.suggestion': 'Suggested edit',
         'docs.shared': 'Shared doc', doc_pages.KIND: 'Document'}
# How each kind reads in the message viewer (email, chat, notification or card) and the app its link opens in
# (machine/store/message_view.py; docs/adding-a-source.md, "How a message reads")
VIEWS = {'docs.comment': 'card', 'docs.mention': 'card', 'docs.suggestion': 'card', 'docs.shared': 'card', doc_pages.KIND: 'card'}
APP = {'docs.google.com': 'Google Docs', 'sharepoint.com': 'OneDrive', 'onedrive.live.com': 'OneDrive'}
SETUP = {
    # Microsoft only for now, so the tile says so; a Google Docs one gets its own name once the broker offers it
    'label': 'Microsoft OneDrive',
    'account': {'id': 'docs', 'service': 'docs', 'transport': 'broker', 'boundary': 'work', 'poll_seconds': 900},
    # Word files only for now, hosted and self-hosted alike: Google Docs come through the token broker, which doesn't
    # offer their consent yet (docs/help/docs.md)
    'what': 'Word files: comments, shares, and new docs or edits you approve.',
    'note': 'Signs in with Microsoft for that address, with or without Outlook. Press Connect documents on your setup '
            'page, or Sign in with Microsoft here.',
    'ask': [('email', 'The Microsoft address that owns the files')],
    # a hosted Machine: its account page's Docs tile has the consent (Connect documents); on a paired self-hosted one,
    # + Add signs in with Microsoft through the control plane (fleet.SIGNIN_OF, microsoft_grants.docs)
    'account_page': 'docs',
    'hints': {'docs_not_connected': 'Press Connect Microsoft documents to let it read Word files',
              'docs_no_signin': 'Sign in with Microsoft for this address',
              'docs_signin_expired': 'Sign in again for this address'}}
READ_SCOPE = 'https://www.googleapis.com/auth/drive.readonly'
REPLY_SCOPE = 'https://www.googleapis.com/auth/drive'
MS_SCOPE = 'Files.Read.All'
DOCS_READ_SCOPE = 'https://www.googleapis.com/auth/documents.readonly'  # a Google Doc's text by its id (not restricted)
DOCS_SCOPE = 'https://www.googleapis.com/auth/documents'  # a Google Doc by its id, and an owner-approved edit to it (not restricted)
GOOGLE_DOCS = 'google_docs'  # Google Docs with its own sign-in and broker (google_docs_broker): documents and drive.file only
MAX_FOUND = 10
FILE_SCOPE = 'https://www.googleapis.com/auth/drive.file'  # Google: only files this app created (a new doc)
WRITE_KEY = 'themachine_write'  # a new Google Doc's appProperties key: the write's token, to find it again
MS_WRITE_SCOPE = 'Files.ReadWrite.All'
DOCX_MIME = 'application/vnd.openxmlformats-officedocument.wordprocessingml.document'
DOC_MIME = 'application/vnd.google-apps.document'
EXPORT = {DOC_MIME: 'text/plain', 'application/vnd.google-apps.presentation': 'text/plain',
          'application/vnd.google-apps.spreadsheet': 'text/csv'}
EXPORTED = {DOC_MIME: 'Google Doc', 'application/vnd.google-apps.presentation': 'Google Slides',
            'application/vnd.google-apps.spreadsheet': 'Google Sheet'}
WORD = ('.docx', '.docm')
PLAIN = ('.txt', '.md', '.csv')
KEPT = WORD + ('.pdf',) + PLAIN  # the OneDrive formats whose text is kept (doc_pages.is_word)
SHEET_MIME, SLIDES_MIME = 'application/vnd.google-apps.spreadsheet', 'application/vnd.google-apps.presentation'
KEPT_MIMES = (DOC_MIME, SHEET_MIME, SLIDES_MIME)  # Google files whose text is kept: Sheets and Slides with drive.readonly only (doc_pages.kinds_read)
MAX_PDF = 10_000_000  # a PDF's text is read from at most this much (chat_files.FILE_BYTES, the same reader)
LOOKBACK_DAYS = 30   # docs changed this recently are checked for new comments
OVERLAP_HOURS = 2    # each run rereads comments this far back, so one made during the last run is not missed
MAX_FILES = 40       # docs checked per run, most recently changed first
MAX_SHARED = 25
MAX_SHARED_PAGES = 20
MAX_DOWNLOAD = 15_000_000
RATE_REASONS = ('userRateLimitExceeded', 'rateLimitExceeded', 'dailyLimitExceeded', 'quotaExceeded')  # Drive's 403s that are quota
MAX_TEXT = 200_000   # characters of a doc's text handed to a run
SEEN_KEEP = 2000
DOWNLOAD_HOSTS = ('.sharepoint.com', '.1drv.com', '.livefilestore.com', '.onedrive.com', '.sharepoint.us', '.sharepoint.de')
W = '{http://schemas.openxmlformats.org/wordprocessingml/2006/main}'
R = '{http://schemas.openxmlformats.org/officeDocument/2006/relationships}'


def notion(account):
    """The Notion connector (connectors/notion.py) for a Notion connection, else None: Docs' reads, replies and writes
    hand a Notion page to it, so doc_reply and doc_write work the same way for both."""
    if not isinstance(account, dict) or account.get('service') != 'notion':
        return None
    from machine.sources.connectors import load_connector  # noqa: PLC0415
    return load_connector('notion')


def provider(config, account):
    """google, microsoft or notion: as set, else the provider of the owner's mail or calendar sign-in on this address."""
    if account.get('service') in ('notion', 'obsidian'):
        return account['service']
    if account.get('provider') in ('google', 'microsoft'):
        return account['provider']
    email = str(account.get('email') or '').lower()
    for a in config.get('accounts', []):
        if str(a.get('email') or '').lower() == email and a.get('service') in ('outlook', 'outlook_calendar'):
            return 'microsoft'
    return 'google'


def signin(config, account, helpers):
    """The sign-in to call with: the docs account itself, carrying the transport and credential of the owner's own Google
    or Microsoft connection on the same address, or its own sign-in (own_grant: Microsoft documents without Outlook,
    kept under the same address in mail_grants.py). Never one from a Fleet grant (someone else's)."""
    email = str(account.get('email') or '').strip().lower()
    if not email:
        raise helpers.SourceError('docs_no_email')
    kind = provider(config, account)
    if kind == 'google' and account.get('own_grant') and account.get('transport') == 'broker':
        # its own Google sign-in (a hosted Machine's Connect Google Docs), never Gmail's: kept as provider google_docs
        return {'id': account['id'], 'email': email, 'transport': 'broker', 'provider': GOOGLE_DOCS,
                **{k: account[k] for k in ('connected_at',) if account.get(k)}}
    if kind == 'microsoft' and account.get('own_grant') and account.get('transport') == 'broker':
        return {'id': account['id'], 'email': email, 'transport': 'broker',
                **{k: account[k] for k in ('connected_at',) if account.get(k)}}
    services = ('outlook', 'outlook_calendar') if kind == 'microsoft' else ('gmail', 'calendar')
    found = next((a for a in config.get('accounts', []) if a.get('service') in services and not a.get('shared')
                  and email in (str(a.get('email') or '').lower(), str(a.get('signin') or '').lower()) and a.get('transport') in ('broker', 'graph')), None)
    transport = account.get('transport') if account.get('transport') in ('broker', 'graph') else None
    if not found and not transport:
        raise helpers.SourceError('docs_no_signin')
    base = found or account
    if kind == 'google' and base.get('transport') != 'broker':
        raise helpers.SourceError('docs_no_signin')  # gog's own sign-in keeps its scopes: Google Docs come through the broker
    return {'id': account['id'], 'email': email, 'transport': base.get('transport'),
            **{k: base[k] for k in ('credential', 'connected_at') if base.get(k)}}


def google_scopes(config, helpers, sign):
    """The scopes the owner granted this Google sign-in, at its own broker (Gmail's, or Google Docs' own)."""
    import google_api  # noqa: PLC0415
    return set(google_api.scopes(config, helpers.credential, sign, provider=sign.get('provider') or 'google'))


class Google:
    def __init__(self, config, account, helpers):
        import google_api
        self.api, self.config, self.account, self.helpers = google_api, config, account, helpers
        self.signin = signin(config, account, helpers)

    def granted(self):
        """The scopes this sign-in has (asked once; unknown: none)."""
        if not hasattr(self, '_granted'):
            try:
                self._granted = google_scopes(self.config, self.helpers, self.signin)
            except Exception:  # noqa: BLE001 - unknown: the call itself says what is missing
                self._granted = set()
        return self._granted

    def read_scope(self):
        """drive.readonly when granted (every doc), else drive.file (the docs this app made), else drive.readonly, whose
        refusal says Connect Google Docs."""
        granted = self.granted()
        return READ_SCOPE if READ_SCOPE in granted or FILE_SCOPE not in granted else FILE_SCOPE

    def call(self, method, params, scope=None, raw=False, limit=None, body=None, write=False, content_type=None):
        scope = scope or self.read_scope()
        try:
            return self.api.call(self.config, self.helpers.credential, self.signin, method, params, scope, body=body,
                                 write=write, raw=raw, limit=limit, provider=self.signin.get('provider') or 'google',
                                 **({'content_type': content_type} if content_type else {}))
        except self.api.BrokerError as error:
            if error.category == 'google_scope_not_granted':
                raise self.helpers.SourceError('docs_not_connected', error.status) from None
            if error.status == 401:
                raise self.helpers.SourceError('docs_signin_expired', 401) from None
            # Drive's quota answers 403 with a rate-limit reason: a 429, never a file closed to the owner (doc_pages.refused)
            status = 429 if error.status == 403 and getattr(error, 'reason', None) in RATE_REASONS else error.status
            failure = self.helpers.SourceError('docs_' + str(error.category), status,
                                               retry_after=getattr(error, 'retry_after', None) or (60 if status == 429 else None))
            failure.reason = getattr(error, 'reason', None)
            raise failure from None

    def me(self):
        about = self.call('drive.about.get', {'fields': 'user(displayName,emailAddress)'})
        return (about.get('user') or {}) if isinstance(about, dict) else {}

    def files(self, query, order, limit, fields):
        found, token = [], ''
        while len(found) < limit:
            params = {'q': query, 'orderBy': order, 'pageSize': min(100, limit), 'spaces': 'drive',
                      'includeItemsFromAllDrives': True, 'supportsAllDrives': True, 'corpora': 'allDrives',
                      'fields': 'nextPageToken,incompleteSearch,files(' + fields + ')'}
            if token:
                params['pageToken'] = token
            page = self.call('drive.files.list', params)
            found += [f for f in page.get('files') or [] if isinstance(f, dict) and f.get('id')]
            token = page.get('nextPageToken') or ''
            if not token:
                break
        return found[:limit]

    def files_page(self, query, order, limit, fields, token=None):
        params = {'q': query, 'orderBy': order, 'pageSize': limit, 'spaces': 'drive',
                  'includeItemsFromAllDrives': True, 'supportsAllDrives': True, 'corpora': 'allDrives',
                  'fields': 'nextPageToken,incompleteSearch,files(' + fields + ')'}
        if token:
            params['pageToken'] = token
        page = self.call('drive.files.list', params)
        if page.get('incompleteSearch'):
            raise self.helpers.SourceError('docs_incomplete_search')
        return [f for f in page.get('files') or [] if isinstance(f, dict) and f.get('id')], page.get('nextPageToken')

    def comments(self, file_id, since):
        found, token = [], ''
        for _ in range(10):
            params = {'startModifiedTime': zulu(since), 'pageSize': 100, 'includeDeleted': False,
                      'fields': 'nextPageToken,comments(id,author(displayName,emailAddress,me),content,htmlContent,'
                                'quotedFileContent(value),createdTime,modifiedTime,resolved,deleted,'
                                'replies(id,author(displayName,emailAddress,me),content,htmlContent,createdTime,modifiedTime,deleted,action))'}
            if token:
                params['pageToken'] = token
            try:
                page = self.call('drive.comments.list', {'fileId': file_id, **params})
            except self.helpers.SourceError as error:
                if error.status in (403, 404):
                    return found  # comments closed to this sign-in, or the file is gone
                raise
            found += [c for c in page.get('comments') or [] if isinstance(c, dict) and c.get('id')]
            token = page.get('nextPageToken') or ''
            if not token:
                break
        return found

    def suggestions(self, file_id):
        """{suggestion id: the text it inserts or deletes} in a Google Doc."""
        try:
            doc = self.call('docs.documents.get', {'documentId': file_id, 'suggestionsViewMode': 'SUGGESTIONS_INLINE'})
        except self.helpers.SourceError as error:
            if error.status in (400, 403, 404):
                return {}
            raise
        return doc_suggestions(doc)

    def text(self, file_id):
        if self.read_scope() != READ_SCOPE and self.granted() & {DOCS_READ_SCOPE, DOCS_SCOPE}:
            return self.doc_text(file_id)  # no drive.readonly: a Google Doc by its id, with documents(.readonly)
        info = self.call('drive.files.get', {'fileId': file_id, 'supportsAllDrives': True,  # who owns and last edited it: doc_pages.google_people
                                             'fields': 'id,name,mimeType,webViewLink,owners(displayName,emailAddress,me),lastModifyingUser(displayName,emailAddress,me)'})
        mime = EXPORT.get(info.get('mimeType'))
        if not mime:
            raise self.helpers.SourceError('docs_text_unsupported')
        data = self.call('drive.files.export', {'fileId': file_id, 'mimeType': mime}, raw=True, limit=MAX_DOWNLOAD)
        return info, data.decode('utf-8', 'replace')


    def doc_text(self, file_id):
        """A Google Doc's title, link and text through the Docs API (documents.readonly): Google Docs only."""
        try:
            doc = self.call('docs.documents.get', {'documentId': file_id}, scope=self.docs_scope())
        except self.helpers.SourceError as error:
            category = {400: 'docs_text_unsupported', 404: 'docs_gone', 410: 'docs_gone'}.get(error.status)
            if error.status == 403 and error.category != 'docs_not_connected':  # a quota's 403 is a 429 already (call)
                reason = str(getattr(error, 'reason', None) or '')
                category = None if reason in ('SERVICE_DISABLED', 'accessNotConfigured') or 'SCOPE' in reason else 'docs_no_access'
            if category:
                raise self.helpers.SourceError(category, error.status) from None
            raise
        import doc_writes  # noqa: PLC0415
        paragraphs = doc_writes.google_paragraphs(doc)
        text = '\n'.join(p['text'] for p in paragraphs)
        # its headings too, so each kept part says its section (doc_pages.page, passages.py)
        blocks = [{'text': p['text'], 'heading': passages.heading(p.get('style'))} for p in paragraphs]
        return {'name': doc.get('title'), 'webViewLink': doc_writes.google_link(file_id), 'blocks': blocks}, text

    def docs_scope(self):
        """The Docs API scope for a doc by its id: documents.readonly when granted (reads only), else documents."""
        return DOCS_READ_SCOPE if DOCS_READ_SCOPE in self.granted() or DOCS_SCOPE not in self.granted() else DOCS_SCOPE

    def find(self, words):
        """Docs matching these words: Drive's full-text search with drive.readonly, else among the docs this app made
        (drive.file), by name."""
        quoted = words.replace('\\', '\\\\').replace("'", "\\'")
        wide = self.read_scope() == READ_SCOPE
        query = f"trashed = false and {'fullText' if wide else 'name'} contains '{quoted}'"
        found = self.files(query, '' if wide else 'modifiedTime desc', MAX_FOUND, 'id,name,mimeType,webViewLink,modifiedTime')
        return [{'file_id': f['id'], 'title': f.get('name') or '', 'type': EXPORTED[f['mimeType']], 'url': f.get('webViewLink'),
                 'at': f.get('modifiedTime')}
                for f in found if f.get('mimeType') in EXPORT]


class Microsoft:
    def __init__(self, config, account, helpers):
        import ms_graph
        self.api, self.config, self.account, self.helpers = ms_graph, config, account, helpers
        self.signin = signin(config, account, helpers)

    def call(self, method, params=None, **write):
        try:
            return self.api.call(self.config, self.helpers.credential, self.signin, method, params, **write)
        except self.api.GraphError as error:
            # which call failed, as its path template (/drives/{drive}/items/{id}): never an id, a name or a token
            route = ((self.api.WRITE if write.get('write') else self.api.READ).get(method) or (None, None))[1]
            if method == 'drives.item' and error.category == 'outlook' and error.status in (404, 410):
                raise self.helpers.SourceError('docs_gone', error.status, route=route) from None  # Graph's own answer: gone
            if error.category == 'microsoft_scope_not_granted' or error.status == 403:
                raise self.helpers.SourceError('docs_not_connected', error.status, route=route) from None
            if 'signin_expired' in error.category or error.status == 401:
                raise self.helpers.SourceError('docs_signin_expired', error.status, retry_after=3600, route=route) from None
            raise self.helpers.SourceError('docs_microsoft', error.status, retry_after=error.retry_after, route=route) from None

    def me(self):
        drive = self.call('drive.get', {'$select': 'id,owner'})
        user = ((drive.get('owner') or {}).get('user') or {}) if isinstance(drive, dict) else {}
        return {'displayName': user.get('displayName'), 'emailAddress': user.get('email'), 'drive': drive.get('id')}

    def delta(self, token):
        """Changed items in the owner's own drive since `token` (None: just a starting point), and the next token.
        (None, None) when Microsoft no longer serves the token (410: resync required): what changed meanwhile it never
        says, so the sync lists the drive again (doc_pages.microsoft_reconcile) before a new token counts."""
        items, params = [], ({'token': token} if token else {'token': 'latest'})
        for _ in range(20):
            try:
                page = self.call('drive.delta', params)
            except self.helpers.SourceError as error:
                if not token or error.status != 410:
                    raise
                return None, None
            items += [i for i in page.get('value') or [] if isinstance(i, dict)]
            link = page.get('@odata.nextLink')
            if link:
                params = {'token': link_token(link)}
                continue
            return (items if token else []), link_token(page.get('@odata.deltaLink') or '')
        return items, link_token(page.get('@odata.nextLink') or '')

    def shared(self):
        """A complete shared list, or None if Graph refuses, gives an invalid response or needs more pages than we can
        read this sync. Only a complete list can confirm that a file is gone. Graph is retiring this endpoint."""
        items, params = [], {'$top': 100, 'allowexternal': True}
        for _ in range(MAX_SHARED_PAGES):
            try:
                page = self.call('drive.shared', params)
            except self.helpers.SourceError:
                return None
            if not isinstance(page, dict) or not isinstance(page.get('value'), list) or any(not isinstance(i, dict) for i in page['value']):
                return None
            items.extend(page['value'])
            link = page.get('@odata.nextLink')
            if not link:
                return items
            params = {'$link': link}
        return None

    def item(self, drive, item_id):
        return self.call('drives.item', {'drive': drive, 'id': item_id})

    def fetch(self, drive, item_id):
        """A file's item and bytes, for a text kept (doc_pages.word). Graph's own 404 or 410 for the item is docs_gone
        (call; never a sign-in broker's). Its download link is pre-signed and short-lived: one refused or expired (docs_download) is asked for once more, with
        the item read again. A 429 or 5xx from the link is Microsoft's for a while: the sync's or history's rest."""
        for attempt in (1, 2):
            item = self.item(drive, item_id)
            try:
                return item, self.download(item)
            except self.helpers.SourceError as error:
                busy = error.category == 'docs_download' and (error.status == 429 or (error.status or 0) >= 500)
                if busy:
                    raise self.helpers.SourceError('docs_microsoft', error.status, retry_after=60 if error.status == 429 else None) from None
                if error.category != 'docs_download' or attempt == 2:
                    raise

    class _NoRedirect(urllib.request.HTTPRedirectHandler):
        """A download link that redirects is refused: it could point away from Microsoft's hosts."""
        def redirect_request(self, *args, **kwargs):
            return None

    def download(self, item):
        """A file's bytes from its pre-signed download link (Microsoft's own file hosts only, no token sent along)."""
        link = str(item.get('@microsoft.graph.downloadUrl') or '')
        host = urllib.parse.urlsplit(link)
        if host.scheme != 'https' or not str(host.hostname or '').endswith(DOWNLOAD_HOSTS):
            raise self.helpers.SourceError('docs_unexpected_host')
        if int(item.get('size') or 0) > MAX_DOWNLOAD:
            raise self.helpers.SourceError('docs_file_too_large')
        try:
            with urllib.request.build_opener(self._NoRedirect).open(urllib.request.Request(link, method='GET'), timeout=60) as response:
                data = response.read(MAX_DOWNLOAD + 1)
        except urllib.error.HTTPError as error:
            error.close()
            raise self.helpers.SourceError('docs_download', error.code) from None
        except (urllib.error.URLError, TimeoutError, OSError, http.client.HTTPException):
            raise self.helpers.SourceError('docs_network') from None
        if len(data) > MAX_DOWNLOAD:
            raise self.helpers.SourceError('docs_file_too_large')
        return data

    def find(self, words):
        """Files of any kind in the owner's OneDrive that match these words (Graph's drive search), folders aside. `text`
        reads some of them; the rest are a name and a link."""
        page = self.call('drive.search', {'q': words.replace("'", "''"), '$top': 50})  # a quote in an OData string is doubled
        out = []
        for item in page.get('value') or []:
            drive = str((item.get('parentReference') or {}).get('driveId') or '') if isinstance(item, dict) else ''
            if drive and item.get('id') and 'folder' not in item and 'deleted' not in item:
                name = ' '.join(str(item.get('name') or '').split())[:200]
                out.append({'file_id': drive + '!' + str(item['id']), 'title': name, 'type': file_type(name, item.get('file')),
                            'url': item.get('webUrl'), 'at': item.get('lastModifiedDateTime')})
        return out[:MAX_FOUND]

    def text(self, file_id):
        drive, item_id = file_parts(file_id)
        item = self.item(drive, item_id)
        name = str(item.get('name') or '').lower()
        if not name.endswith(WORD + PLAIN + ('.pdf',)):
            raise self.helpers.SourceError('docs_text_unsupported')
        if name.endswith('.pdf') and int(item.get('size') or 0) > MAX_PDF:
            raise self.helpers.SourceError('docs_file_too_large')
        data = self.download(item)
        if name.endswith(WORD):
            return item, word_text(data)  # the document's text alone: a .docm's macros are never opened
        if name.endswith(PLAIN):
            return item, data.decode('utf-8', 'replace')
        import file_text  # noqa: PLC0415
        text = file_text.apart(data, MAX_TEXT + 1) if len(data) <= MAX_PDF else ''
        if not text:  # scanned, encrypted, or not really a PDF
            raise self.helpers.SourceError('docs_text_unsupported')
        return item, text


def file_type(name, file=None):
    """A found file's kind, for who reads the list: its extension, or its mime type."""
    extension = re.search(r'\.([A-Za-z0-9]{1,8})$', name)
    return extension[1].lower() if extension else str((file or {}).get('mimeType') or 'file')[:80]


def source_for(config, account, helpers):
    return (Microsoft if provider(config, account) == 'microsoft' else Google)(config, account, helpers)


# ------------------------------------------------------------------------------------------- parsing

def zulu(moment):
    return moment.astimezone(dt.timezone.utc).strftime('%Y-%m-%dT%H:%M:%S.000Z')


def stamp(value):
    try:
        parsed = dt.datetime.fromisoformat(str(value).replace('Z', '+00:00'))
    except (TypeError, ValueError):
        return None
    return parsed if parsed.tzinfo else parsed.replace(tzinfo=dt.timezone.utc)


def file_parts(file_id):
    """(drive, item) of a OneDrive file id, <drive>!<item>. A business drive's id has a '!' of its own (b!...), and a
    personal drive's item id does (ABC123!105): a b! id splits at its second '!', any other at its first."""
    text = str(file_id)
    if text.startswith('b!'):
        drive, _, item = text[2:].partition('!')
        return 'b!' + drive, item
    drive, _, item = text.partition('!')
    return drive, item


def link_token(link):
    """The token of a Graph delta or next link (?token=… or (token='…'))."""
    found = re.search(r"token=(?:'([^']+)'|([^&)]+))", urllib.parse.unquote(str(link or '')))
    return (found[1] or found[2]) if found else ''


def short_id(*parts):
    return hashlib.sha256('\x00'.join(str(p) for p in parts).encode()).hexdigest()[:32]


def person(user):
    """(name, address) of a Drive or Graph user; the address only when the source shows it."""
    user = user if isinstance(user, dict) else {}
    name = ' '.join(str(user.get('displayName') or '').split())[:120]
    email = str(user.get('emailAddress') or user.get('email') or '').strip().lower()
    return name, (email if re.fullmatch(r'[^@\s<>]{1,64}@[^@\s<>]{1,253}', email) else '')


def sender(name, email):
    return f'{name} <{email}>' if name and email else email or name


def plain(text):
    return ' '.join(re.sub(r'<[^>]+>', ' ', str(text or '')).split())


def mentions(owner, comment):
    """Whether the comment (or its HTML) @mentions the owner's address."""
    text = (str(comment.get('content') or '') + ' ' + str(comment.get('htmlContent') or '')).lower()
    return bool(owner) and (('@' + owner) in text or ('+' + owner) in text or ('mailto:' + owner) in text)


def doc_suggestions(doc):
    """{suggestion id: inserted or deleted text} from a Docs API document read with SUGGESTIONS_INLINE."""
    found = {}

    def walk(node):
        if isinstance(node, dict):
            run = node.get('textRun')
            if isinstance(run, dict):
                for key, verb in (('suggestedInsertionIds', 'Add'), ('suggestedDeletionIds', 'Remove')):
                    for sid in run.get(key) or []:
                        text = ' '.join(str(run.get('content') or '').split())
                        found[str(sid)] = (found.get(str(sid), '') + ' ' + text).strip() if str(sid) in found else f'{verb}: {text}'
            for value in node.values():
                walk(value)
        elif isinstance(node, list):
            for value in node:
                walk(value)
    walk(doc.get('body') or {})
    walk(doc.get('tabs') or [])
    return {k: v[:300] for k, v in found.items()}


def parse_xml(raw):
    """ElementTree from bytes, refusing any DTD (so no entity expansion or external entities), as defusedxml does.
    A .docx comes from whoever shared it: untrusted. Same parser as connectors/rss.py."""
    builder = ElementTree.TreeBuilder()
    parser = expat.ParserCreate(namespace_separator='}')
    name = lambda tag: '{' + tag if '}' in tag else tag  # expat's 'ns}tag' as ElementTree's '{ns}tag'

    def refuse(*_):
        raise ElementTree.ParseError('XML with a DTD or entities is refused')
    parser.StartDoctypeDeclHandler = parser.EntityDeclHandler = parser.ExternalEntityRefHandler = refuse
    parser.StartElementHandler = lambda tag, attrs: builder.start(name(tag), {name(k): v for k, v in attrs.items()})
    parser.EndElementHandler = lambda tag: builder.end(name(tag))
    parser.CharacterDataHandler = builder.data
    parser.buffer_text = True
    try:
        parser.Parse(raw, True)
    except expat.ExpatError as error:
        raise ElementTree.ParseError(str(error)) from None
    return builder.close()


def _xml(data, name):
    try:
        with zipfile.ZipFile(io.BytesIO(data)) as package:
            if name not in package.namelist():
                return None
            info = package.getinfo(name)
            if info.file_size > 50_000_000:
                return None
            return parse_xml(package.read(name))
    except (zipfile.BadZipFile, ElementTree.ParseError, KeyError, OSError, ValueError):
        return None


def _text(node):
    return ' '.join(''.join(t.text or '' for t in node.iter() if t.tag in (W + 't', W + 'delText')).split())


def word_text(data):
    """A .docx file's text, a paragraph per line."""
    root = _xml(data, 'word/document.xml')
    if root is None:
        return ''
    return '\n'.join(line for line in (_text(p) for p in root.iter(W + 'p')) if line)


def word_blocks(data):
    """A .docx file's paragraphs with their heading levels (Heading1, Title), for its kept parts' sections."""
    root = _xml(data, 'word/document.xml')
    out = []
    for p in root.iter(W + 'p') if root is not None else ():
        line = _text(p)
        if line:
            style = p.find(f'{W}pPr/{W}pStyle')
            out.append({'text': line, 'heading': passages.heading(style.get(W + 'val') if style is not None else '')})
    return out


def kept_text(name, data):
    """(text, blocks, form) of a OneDrive file whose text is kept (doc_pages.is_word): a Word file with
    its headings, a PDF a page at a time, a CSV's rows with their ranges, a text or markdown file by its paragraphs."""
    name = str(name or '').lower()
    if name.endswith(WORD):
        blocks = word_blocks(data)
        return '\n'.join(b['text'] for b in blocks), blocks, None
    if name.endswith('.pdf'):
        import file_text  # noqa: PLC0415
        text = file_text.apart(data, passages.DOC_CHARS, pages=True) if len(data) <= MAX_PDF else ''
        return text.replace('\f', '\n\n'), passages.text_blocks(text), 'pdf'
    text = data.decode('utf-8', 'replace')
    if name.endswith('.csv'):
        return text, passages.csv_blocks(text[:passages.DOC_CHARS]), 'sheet'
    return text, passages.text_blocks(text[:passages.DOC_CHARS]), 'text'


def word_comments(data):
    """[{id, author, date, text, mailto}] of a .docx file's comments; mailto: the addresses its links point at
    (Word's @mentions)."""
    root = _xml(data, 'word/comments.xml')
    if root is None:
        return []
    rels = _xml(data, 'word/_rels/comments.xml.rels')
    targets = {r.get('Id'): str(r.get('Target') or '') for r in (rels if rels is not None else [])}
    out = []
    for c in root.iter(W + 'comment'):
        links = {targets.get(h.get(R + 'id'), '') for h in c.iter(W + 'hyperlink')}
        out.append({'id': c.get(W + 'id'), 'author': ' '.join(str(c.get(W + 'author') or '').split())[:120],
                    'date': c.get(W + 'date') or '', 'text': _text(c),
                    'mailto': {t[7:].split('?')[0].lower() for t in links if t.lower().startswith('mailto:')}})
    return out


def word_changes(data):
    """[{id, verb, author, date, text}] of a .docx file's tracked changes (Word's suggested edits)."""
    root = _xml(data, 'word/document.xml')
    if root is None:
        return []
    out = []
    for tag, verb in ((W + 'ins', 'Add'), (W + 'del', 'Remove')):
        for node in root.iter(tag):
            text = _text(node)
            if text:
                out.append({'id': f"{verb[0]}{node.get(W + 'id')}", 'verb': verb, 'author': str(node.get(W + 'author') or '')[:120],
                            'date': node.get(W + 'date') or '', 'text': text[:300]})
    return out


# ------------------------------------------------------------------------------------------- events

def event(account, kind, key, at, title, body, meta):
    return {'account_id': account['id'], 'source_id': kind.split('.')[1] + ':' + key, 'kind': kind, 'occurred_at': at,
            'title': ' '.join(str(title or 'Untitled document').split())[:1000], 'body': str(body or '')[:40000],
            'metadata': meta, 'deleted': False}


def google_comment_events(account, owner, info, comments, since, seen):
    """docs.comment and docs.mention events from one doc's comments: someone else's comment or reply on a doc the owner
    owns or a thread they are in, and any comment that @mentions them. Each (comment or reply, edit) once."""
    out = []
    owned = any(o.get('me') for o in info.get('owners') or [] if isinstance(o, dict))
    link = str(info.get('webViewLink') or '')
    for c in comments:
        if c.get('deleted'):
            continue
        thread = [c] + [r for r in c.get('replies') or [] if isinstance(r, dict) and not r.get('deleted')]
        mine_in = any((p.get('author') or {}).get('me') for p in thread)
        quoted = ' '.join(str((c.get('quotedFileContent') or {}).get('value') or '').split())[:500]
        for part in thread:
            author = part.get('author') or {}
            at = stamp(part.get('modifiedTime') or part.get('createdTime'))
            if author.get('me') or not at or at < since:
                continue
            mention = mentions(owner, part)
            if not (mention or owned or mine_in):
                continue
            key = short_id(info['id'], c['id'], part.get('id') if part is not c else '')
            edit = str(part.get('modifiedTime') or part.get('createdTime'))
            if seen.get(key) == edit:
                continue
            seen.pop(key, None)  # edited since: the newest end, so the trim keeps it
            seen[key] = edit
            name, email = person(author)
            said = plain(part.get('content') or part.get('htmlContent'))
            earlier = [f"{person(p.get('author'))[0] or 'Someone'}: {plain(p.get('content'))}" for p in thread[:thread.index(part)]][-5:]
            body = (f'On: “{quoted}”\n\n' if quoted else '') + ('\n'.join(earlier) + '\n\n' if earlier else '') + f'{name or "Someone"}: {said}'
            url = link + ('&' if '?' in link else '?') + 'disco=' + urllib.parse.quote(c['id']) if link.startswith('https://') else ''
            out.append(event(account, 'docs.mention' if mention else 'docs.comment', key, at.isoformat(), info.get('name'), body, {
                'provider': 'google', 'file_id': info['id'], 'comment_id': c['id'], 'reply_id': part.get('id') if part is not c else None,
                'doc_title': info.get('name'), 'from': sender(name, email), 'from_name': name, 'to': owner, 'owned': owned,
                'mention': mention, 'resolved': bool(c.get('resolved')), 'mime': info.get('mimeType'),
                'quoted': quoted, **({'source_url': url} if url else {})}))
    return out


def shared_event(account, owner, provider_name, file_id, title, at, by, link, mime=None):
    name, email = by
    return event(account, 'docs.shared', short_id(file_id, 'shared'), at, title,
                 f'{name or email or "Someone"} shared “{title}” with you.',
                 {'provider': provider_name, 'file_id': file_id, 'doc_title': title, 'from': sender(name, email), 'from_name': name,
                  'to': owner, 'mime': mime, **({'source_url': link} if str(link or '').startswith('https://') else {})})


def suggestion_event(account, owner, provider_name, file_id, title, at, items, by, link):
    """New suggested edits on one doc the owner owns: one event per run that found some, listing them."""
    name, email = by
    lines = [f'- {t}' for t in items[:20]] + ([f'- and {len(items) - 20} more'] if len(items) > 20 else [])
    return event(account, 'docs.suggestion', short_id(file_id, 'suggestions', at, len(items)), at, title,
                 f'{len(items)} new suggested edit{"s" if len(items) != 1 else ""} on “{title}”'
                 + (f', by {name or email}' if name or email else '') + ':\n' + '\n'.join(lines),
                 {'provider': provider_name, 'file_id': file_id, 'doc_title': title, 'from': sender(name, email), 'from_name': name,
                  'to': owner, 'owned': True, 'count': len(items), **({'source_url': link} if str(link or '').startswith('https://') else {})})


def trim(seen):
    return dict(list(seen.items())[-SEEN_KEEP:]) if len(seen) > SEEN_KEEP else seen


def sync_google(store, config, account, helpers, state, now):
    source = Google(config, account, helpers)
    owner = str(account['email']).lower()
    since = stamp(state.get('since'))
    start = (since - dt.timedelta(hours=OVERLAP_HOURS)) if since else now - dt.timedelta(days=int(config.get('bootstrap_days', 7)))
    cycle = dict(state.get('google_cycle') or {'at': now.isoformat()})
    if since is None:
        start = stamp(cycle['at']) - dt.timedelta(days=int(config.get('bootstrap_days', 7)))
    window = zulu(stamp(cycle['at']) - dt.timedelta(days=LOOKBACK_DAYS))
    seen, marks = dict(state.get('seen') or {}), dict(state.get('suggested') or {})
    events = []
    fields = 'id,name,mimeType,webViewLink,modifiedTime,sharedWithMeTime,sharingUser(displayName,emailAddress,me),owners(displayName,emailAddress,me),lastModifyingUser(displayName,emailAddress,me)'
    shared, next_shared = ([], None) if cycle.get('shared_done') else source.files_page(
        "sharedWithMe = true and trashed = false", 'sharedWithMeTime desc', MAX_SHARED, fields, cycle.get('shared'))
    if next_shared and shared and (stamp(shared[-1].get('sharedWithMeTime')) or start) < start:
        next_shared = None  # newest share first: the next page is older still, past what this sync looks at
    cycle.update(shared=next_shared, shared_done=not next_shared)
    for f in shared:
        at = stamp(f.get('sharedWithMeTime'))
        key = short_id(f['id'], 'shared')
        if at and at >= start and key not in seen and not (f.get('sharingUser') or {}).get('me'):
            seen[key] = 'shared'
            events.append(shared_event(account, owner, 'google', f['id'], f.get('name'), at.isoformat(),
                                       person(f.get('sharingUser') or (f.get('owners') or [{}])[0]), f.get('webViewLink'), f.get('mimeType')))
    recent, next_recent = ([], None) if cycle.get('recent_done') else source.files_page(
        f"trashed = false and modifiedTime > '{window}' and ('me' in owners or sharedWithMe = true)",
        'modifiedTime desc', MAX_FILES, fields, cycle.get('recent'))
    cycle.update(recent=next_recent, recent_done=not next_recent)
    for f in recent:
        events += google_comment_events(account, owner, f, source.comments(f['id'], start), start, seen)
        owned = any(o.get('me') for o in f.get('owners') or [] if isinstance(o, dict))
        changed = stamp(f.get('modifiedTime'))
        if owned and f.get('mimeType') == DOC_MIME and changed and changed >= start:
            found = source.suggestions(f['id'])
            known = set(marks.get(f['id']) or [])
            new = [text for sid, text in found.items() if sid not in known]
            if found or f['id'] in marks:
                marks.pop(f['id'], None)  # read again: the newest end, so the trim keeps an active doc's marks
                marks[f['id']] = sorted(found)[:500]
            editor = f.get('lastModifyingUser') or {}
            if new and since is not None and not editor.get('me'):  # the first run only learns what is already there
                events.append(suggestion_event(account, owner, 'google', f['id'], f.get('name'), changed.isoformat(), new,
                                               person(editor), f.get('webViewLink')))
    more = not (cycle['shared_done'] and cycle['recent_done'])
    if doc_pages.on(account) and doc_pages.enabled(config):
        pages, kept = doc_pages.google(_parts(), store, source, account, state, now)
    else:  # the flag off: no document's text; one kept from before it was turned off goes
        pages, kept = [], doc_pages.retire(store, account, now)
    gone = set(kept.pop('removed', ()))  # purged in this sync: a share, comment or suggestion read before it is not kept
    events = [e for e in events if str((e.get('metadata') or {}).get('file_id') or '') not in gone]
    return events + pages, {'seen': trim(seen), 'suggested': dict(list(marks.items())[-200:]),
                            'google_cycle': cycle if more else None, 'more': more, 'caught_up_at': cycle['at'], **kept}


def sync_microsoft(store, config, account, helpers, state, now):
    source = Microsoft(config, account, helpers)
    parts = _parts()
    owner = str(account['email']).lower()
    since = stamp(state.get('since'))
    start = (since - dt.timedelta(hours=OVERLAP_HOURS)) if since else now - dt.timedelta(days=int(config.get('bootstrap_days', 7)))
    seen, marks = dict(state.get('seen') or {}), dict(state.get('suggested') or {})
    events = []
    pages, read_at = doc_pages.on(account) and doc_pages.enabled(config), now.isoformat()
    retired = {} if pages else doc_pages.retire(store, account, now)  # before Graph: a failing connection retires too
    skipped = dict(state.get('shared_skipped') or {}) if pages else {}
    shared_after = state.get('shared_after') or ''
    shared_docs = {}
    # A refused list is asked again an hour later, within the two hours every poll looks back: no share is missed meanwhile.
    again = stamp(state.get('shared_again'))
    deferred = again and now < again
    listed = None if deferred else source.shared()
    if listed is None and not deferred:
        again = now + dt.timedelta(hours=1)
    held = doc_pages.held_shared(store, account['id']) if pages and listed is not None else {}
    current = set()
    for index, item in enumerate(listed or []):
        remote = item.get('remoteItem') if isinstance(item.get('remoteItem'), dict) else item
        share = (remote.get('shared') or {}) if isinstance(remote.get('shared'), dict) else {}
        drive = str((remote.get('parentReference') or {}).get('driveId') or '')
        if not remote.get('id') or not drive:
            continue
        file_id = drive + '!' + str(remote['id'])
        at = stamp(share.get('sharedDateTime'))
        key = short_id(file_id, 'shared')
        holder = share.get('sharedBy') or share.get('owner') or {}
        by = person(holder.get('user') if isinstance(holder, dict) else {})
        if (index < MAX_SHARED * 2 and 'deleted' not in remote and at and at >= start
                and key not in seen and by[1] != owner):
            seen[key] = 'shared'
            events.append(shared_event(account, owner, 'microsoft', file_id, remote.get('name'), at.isoformat(), by, remote.get('webUrl'),
                                       (remote.get('file') or {}).get('mimeType')))
        changed = stamp(remote.get('lastModifiedDateTime'))
        if pages and isinstance(item.get('remoteItem'), dict) and doc_pages.is_word(parts, remote):
            current.add(file_id)
            version = [changed.isoformat() if changed else None, remote.get('eTag') or item.get('eTag')]
            if held.get(file_id) != version and skipped.get(file_id) != version:
                shared_docs[file_id] = (drive, str(remote['id']), version)
        elif not pages and index < MAX_SHARED * 2 and str(remote.get('name') or '').lower().endswith(WORD) and changed and changed >= start:
            shared_docs[file_id] = (drive, str(remote['id']), None)
    if listed is not None and pages:
        doc_pages.purge(store, account, held.keys() - current, read_at)
        skipped = {f: v for f, v in skipped.items() if f in current}
    # The owner's own drive. Its Word files' text (docs.page) is kept while the doc_pages flag is on, for the owner's own
    # connection only; a stale delta (410) lists the drive again first (doc_pages.microsoft_reconcile), and the token it
    # ends with counts only then. With the flag off, as before: no text, a stale delta starts over.
    rec = state.get('reconcile') if pages else None
    old_pending, token = state.get('word_pending') or [], state.get('word_next')
    pending = [entry for entry in old_pending if entry[2]]  # never read a shared item again without a fresh list
    if not old_pending:
        own, removed = [], set()
        if not rec:
            changes, token = source.delta(state.get('delta'))
            if changes is None and pages:
                rec = {'link': None, 'unseen': sorted(doc_pages.held(store, account['id'])), 'since': state.get('since')}
            elif changes is None:  # no text kept: a new starting point, as before
                changes, token = source.delta(None)
            if not rec:
                own = [[str((i.get('parentReference') or {}).get('driveId') or ''), str(i['id']), True] for i in changes
                       if i.get('id') and doc_pages.is_word(parts, i)]
                removed = doc_pages.microsoft_removed(source, changes) if pages else set()
        if rec:
            own, removed, token, rec = doc_pages.microsoft_reconcile(parts, store, source, account, rec)
        doc_pages.purge(store, account, removed, read_at)  # confirmed now: kept whatever a read below does
        pending = own
    # Share the existing budget. Keep room for shared files even when the owner's delta is busy.
    reserve = min(MAX_FILES, len(shared_docs), doc_pages.TEXT_DOCS)
    own_count = min(len(pending), MAX_FILES - reserve)
    shared_ids = sorted(shared_docs, key=lambda f: (f <= shared_after, f))[:MAX_FILES - own_count]
    batch = pending[:own_count] + [(shared_docs[f][0], shared_docs[f][1], False) for f in shared_ids]
    for drive, item_id, owned in batch:
        file_id = drive + '!' + item_id
        try:
            if pages:
                got = doc_pages.word(source, drive, item_id)
            else:  # the flag off: read as before, a refused file passed by
                item = source.item(drive, item_id)
                got = item, source.download(item)
        except helpers.SourceError as error:
            if pages and not owned and error.category == 'docs_file_too_large':
                doc_pages.purge(store, account, [file_id], read_at, (doc_pages.KIND,))
                skipped[file_id] = shared_docs[file_id][2]
            if error.status == 423 or error.category in doc_pages.SKIPPED or not pages and error.status in (403, 404):
                continue
            raise
        if got is None:  # gone, or closed to the owner: this connection's copies of it go
            doc_pages.purge(store, account, [file_id], read_at)
            events = [e for e in events if e['metadata'].get('file_id') != file_id]
            skipped.pop(file_id, None)
            continue
        item, data = got
        if pages:
            kept = (doc_pages.word_page(parts, account, file_id, item, data, read_at, owned=owned)
                    if owned or doc_pages.is_word(parts, item) else None)
            if not owned:
                if kept is None:
                    doc_pages.purge(store, account, [file_id], read_at, (doc_pages.KIND,))
                    skipped[file_id] = shared_docs[file_id][2]
                else:
                    kept['metadata']['shared_version'] = shared_docs[file_id][2]
                    skipped.pop(file_id, None)
            if kept:
                events.append(kept)
        title, link = item.get('name'), item.get('webUrl')
        for c in word_comments(data):
            at = stamp(c['date']) or stamp(item.get('lastModifiedDateTime'))
            mention = owner in c['mailto']
            if not at or not c['text'] or (not owned and (not mention or at < start)):
                continue
            key = short_id(file_id, 'comment', c['id'], c['date'], c['author'])
            if key in seen:
                continue
            seen[key] = 'comment'
            if since is None and at < start:
                continue
            events.append(event(account, 'docs.mention' if mention else 'docs.comment', key, at.isoformat(), title,
                                f"{c['author'] or 'Someone'}: {c['text']}",
                                {'provider': 'microsoft', 'file_id': file_id, 'comment_id': c['id'], 'doc_title': title,
                                 'from': c['author'], 'from_name': c['author'], 'to': owner, 'owned': owned, 'mention': mention,
                                 **({'source_url': link} if str(link or '').startswith('https://') else {})}))
        if owned:
            found = {ch['id'] + ':' + ch['date']: f"{ch['verb']}: {ch['text']}" for ch in word_changes(data)}
            known = set(marks.get(file_id) or [])
            new = [text for sid, text in found.items() if sid not in known]
            authors = {ch['author'] for ch in word_changes(data)}
            if found or file_id in marks:
                marks.pop(file_id, None)  # read again: the newest end, so the trim keeps an active doc's marks
                marks[file_id] = sorted(found)[:500]
            editor = person((item.get('lastModifiedBy') or {}).get('user'))
            if new and since is not None and editor[1] != owner:
                changed = stamp(item.get('lastModifiedDateTime')) or now
                events.append(suggestion_event(account, owner, 'microsoft', file_id, title, changed.isoformat(), new,
                                               editor if editor[0] or editor[1] else (', '.join(sorted(authors))[:120], ''), link))
    remaining = pending[own_count:]
    more = bool(remaining or rec)
    cycle_at = state.get('word_cycle_at') or now.isoformat()
    return events, {'seen': trim(seen), 'suggested': dict(list(marks.items())[-200:]),
                    'delta': state.get('delta') if remaining or rec else token, 'word_pending': remaining,
                    'word_next': token if remaining else None, **retired,
                    'reconcile': rec, 'word_cycle_at': cycle_at if more else None,
                    'shared_again': again.isoformat() if again and now < again else None,
                    'shared_skipped': skipped or None,
                    'shared_after': shared_ids[-1] if shared_ids and len(shared_docs) > len(shared_ids) else None,
                    'more': more, 'caught_up_at': cycle_at}


def _parts():
    """What doc_pages uses of this connector, handed over: the connector loader (machine/sources/connectors.py
    load_connector) runs this file as a module it never puts in sys.modules, so nothing may look it up there."""
    return types.SimpleNamespace(DOC_MIME=DOC_MIME, WORD=WORD, KEPT=KEPT, KEPT_MIMES=KEPT_MIMES, SHEET_MIME=SHEET_MIME, SLIDES_MIME=SLIDES_MIME,
                                 READ_SCOPE=READ_SCOPE, word_text=word_text, kept_text=kept_text,
                                 link_token=link_token, zulu=zulu,
                                 provider=provider, Google=Google, Microsoft=Microsoft)


def sync(store, config, account, helpers):
    state = dict(store.checkpoint(account['id']) or {})
    now = stamp(helpers.now())
    kind = provider(config, account)
    events, kept = (sync_microsoft if kind == 'microsoft' else sync_google)(store, config, account, helpers, state, now)
    more = kept.pop('more', False)
    caught_up_at = kept.pop('caught_up_at', now.isoformat())
    state.update(kept, provider=kind, coverage_complete=not more, replies=replies_on(config, account, helpers),
                 writes=sorted(writes_on(config, account, helpers)), files=reads_files(config, account, helpers),
                 coverage=('Word and OneDrive' if kind == 'microsoft' else 'Google Docs') + (' catching up.' if more else ' caught up.'))
    if not more:
        state['since'] = caught_up_at
    for key in doc_pages.STATE_KEYS:  # doc_pages' keys only while it keeps documents (retire)
        if state.get(key) is None:
            state.pop(key, None)
    store.commit_page(account['id'], state, events)
    return {'mode': 'incremental', 'events': len(events)}


HISTORY_UPPER_DAYS = 0  # history takes every document changed before its walk began; the live sync what changes after
HISTORY_STORE = True  # history_page is handed the store: a doc refused there is purged at once (doc_pages.purge)


def history_page(config, account, helpers, state, upper, target, store=None):
    """One step of older documents' text (Google Docs, or Word files in the owner's own OneDrive), as history
    (doc_pages.history_page)."""
    return doc_pages.history_page(_parts(), config, account, helpers, state, upper, target, store)


def check(config, account, helpers):
    """A real read without storing anything: the docs sign-in is the owner's address and may read their files."""
    source = source_for(config, account, helpers)
    me = source.me()
    email = str(me.get('emailAddress') or '').lower()
    if email and email != str(account.get('email') or '').lower():
        raise helpers.SourceError('account_identity_mismatch')
    return None


def replies_on(config, account, helpers):
    """Google only, with the separate reply consent: posting a reply to a comment. Microsoft Graph cannot reply to a
    Word comment, and a Fleet-shared connection only reads. Notion: its own (connectors/notion.py)."""
    if notion(account):
        return notion(account).replies_on(config, account, helpers)
    if account.get('shared') or provider(config, account) != 'google':
        return False
    try:
        return REPLY_SCOPE in google_scopes(config, helpers, signin(config, account, helpers))
    except Exception:  # noqa: BLE001 - unknown means off: the draft stays a draft to post by hand
        return False


def read_text(config, account, file_id, helpers):
    """A doc's title, link and text (at most MAX_TEXT characters), read once for a run the owner started."""
    if notion(account):
        return notion(account).read_text(config, account, file_id, helpers)
    info, text = source_for(config, account, helpers).text(file_id)
    return {'title': info.get('name'), 'url': info.get('webViewLink') or info.get('webUrl'), 'text': text[:MAX_TEXT],
            'truncated': len(text) > MAX_TEXT}


def file_links(text):
    """The Google Sheets and Slides files linked in a text: {file id: {kind, spots}} (google_files.links), and the Drive
    links that don't say what they are (kind any)."""
    import google_files  # noqa: PLC0415
    return {**{f: {'kind': google_links.ANY, 'spots': []} for f in google_links.ids(text, google_links.ANY)}, **google_files.links(text)}


def reads_files(config, account, helpers):
    """The linked Google files this sign-in reads besides Docs (google_files.reads: sheets, slides), sorted. Google only,
    never one a Fleet shares; unknown means none."""
    import google_files  # noqa: PLC0415
    if account.get('shared') or not (gog_google(account) or account.get('service') == 'docs' and provider(config, account) == 'google'):
        return []
    try:
        return google_files.reads((GogGoogle if gog_google(account) else Google)(config, account, helpers).granted())
    except Exception:  # noqa: BLE001
        return []


def read_file(config, account, file_id, kind, helpers, spots=(), asked=None):
    """A linked Google Sheet's cells or Slides file's text, read once for a run the owner started, through this Google
    sign-in (Google Docs' own, or the owner's gog one) with a scope it already holds."""
    import google_files  # noqa: PLC0415
    source = (GogGoogle if gog_google(account) else Google)(config, account, helpers)
    if kind == google_links.ANY:
        return any_file(source, config, account, file_id, helpers, asked)
    scope = google_files.scope_for(kind, source.granted())
    if not scope:
        raise helpers.SourceError('docs_files_not_granted')
    return google_files.Reader(source, kind, scope).read(file_id, spots, asked)


def any_file(source, config, account, file_id, helpers, asked):
    """A linked Drive file that may be a Doc, a Sheet or Slides: read as the first of these it is, of the kinds this
    sign-in may read."""
    import google_files  # noqa: PLC0415
    refusal = None
    for kind in (google_links.DOC, google_links.SHEETS, google_links.SLIDES):
        scope = kind != google_links.DOC and google_files.scope_for(kind, source.granted())
        try:
            if kind == google_links.DOC and not gog_google(account):
                return {**read_text(config, account, file_id, helpers), 'kind': google_links.DOC}  # read as a Docs link (docs.py linked_file)
            if scope:
                return google_files.Reader(source, kind, scope).read(file_id, (), asked)
        except helpers.SourceError as error:
            if error.category not in ('docs_text_unsupported', 'docs_file_kind', 'docs_gone'):
                raise
            if kind == google_links.DOC and doc_pages.refused(error):
                refusal = error  # no other kind opens it either: the Doc's refusal, so its kept copy goes (linked_file)
    raise refusal or helpers.SourceError('docs_drive_kind')


def find(config, account, words, helpers):
    """Docs of this connection that match the words (at most MAX_FOUND), for a run the owner started: read-only."""
    if notion(account):
        return notion(account).find(config, account, words, helpers)
    words = ' '.join(str(words or '').split())[:200]
    if not words:
        raise helpers.SourceError('docs_find_empty')
    return source_for(config, account, helpers).find(words)


def doc_links(text):
    """The Google Doc ids linked in a text, in order, once each, in any form of the link (google_links.py)."""
    return google_links.ids(text, google_links.DOC)


def doc_links_of(account, text):
    """The doc ids linked in a text that this connection opens: Notion page ids for Notion, else Google Doc ids."""
    found = notion(account)
    return found.notion_links(text) if found else doc_links(text)


def refresh(store, config, account, helpers):
    """An action-only connection (Brings in signals off): nothing read, only what it may do now (replies and writes),
    kept on its checkpoint for its card, without counting as a sync."""
    state = dict(store.checkpoint(account['id']) or {})
    state.update(provider=provider(config, account), replies=replies_on(config, account, helpers),
                 writes=sorted(writes_on(config, account, helpers)), files=reads_files(config, account, helpers),
                 coverage='Action-only: nothing synced.')
    store.commit_page(account['id'], state, [], record_sync=False)


class Replier(Google):
    """The one write: a reply to one comment, as the owner, only with the reply consent. Notion's own for a Notion page."""

    def __new__(cls, config, account, helpers):
        found = notion(account)
        return found.Replier(config, account, helpers) if found else super().__new__(cls)

    def __init__(self, config, account, helpers):
        if account.get('shared') or provider(config, account) != 'google':
            raise helpers.SourceError('docs_replies_unsupported')
        super().__init__(config, account, helpers)

    def comment(self, file_id, comment_id):
        return self.call('drive.comments.get', {'fileId': file_id, 'commentId': comment_id,
                                                'fields': 'id,deleted,replies(id,author(me),content,createdTime)'})

    def mine(self, comment):
        return [(str(r.get('id')), str(r.get('createdTime') or ''), ' '.join(str(r.get('content') or '').split()))
                for r in comment.get('replies') or [] if isinstance(r, dict) and (r.get('author') or {}).get('me')]

    def reply(self, file_id, comment_id, body):
        return self.call('drive.replies.create', {'fileId': file_id, 'commentId': comment_id, 'fields': 'id,content,createdTime'},
                         scope=REPLY_SCOPE, body={'content': body}, write=True)


def google_reason(text):
    """Google's label for a refusal in its error body (google_api.error_reason): SERVICE_DISABLED, storageQuotaExceeded..."""
    import google_api  # noqa: PLC0415
    return google_api.error_reason(text)


def gog_google(account):
    """The owner's own Google sign-in through gog (a Gmail account, not one a Fleet shares): a place for a new Google Doc
    with the scopes that sign-in already has (drive or drive.file). Nothing asks gog for more."""
    return (account.get('service', 'gmail') == 'gmail' and account.get('transport') == 'gog' and bool(account.get('email'))
            and not account.get('shared'))


class GogGoogle:
    """Google Docs and Drive calls with the owner's gog sign-in (`gog api call`), like the calendar and Gmail writes:
    reads with --readonly, a write only with --allow-write, and only the scope it is given."""
    VERSIONS = {'drive': 'v3', 'docs': 'v1', 'sheets': 'v4', 'slides': 'v1'}

    def __init__(self, config, account, helpers):
        self.config, self.account, self.helpers = config, account, helpers
        self.signin = account

    def granted(self):
        """The scopes this sign-in has (asked once; unknown: none)."""
        if not hasattr(self, '_granted'):
            import next_actions  # noqa: PLC0415
            try:
                self._granted = set(next_actions.granted_scopes(self.config, self.helpers.credential, self.account))
            except Exception:  # noqa: BLE001
                self._granted = set()
        return self._granted

    def drive_scope(self):
        """The Drive scope this sign-in already has for docs: drive, else drive.file. Every call uses it (gog's sign-in
        may not hold drive.readonly), never a scope it doesn't have."""
        return REPLY_SCOPE if REPLY_SCOPE in self.granted() else FILE_SCOPE

    def call(self, method, params, scope=READ_SCOPE, body=None, write=False, **_):
        scope = self.drive_scope() if scope in (READ_SCOPE, REPLY_SCOPE, FILE_SCOPE) and not method.startswith(('sheets.', 'slides.')) else scope
        import os  # noqa: PLC0415
        import subprocess  # noqa: PLC0415
        import tempfile  # noqa: PLC0415
        api = method.split('.', 1)[0]
        try:
            env = {**os.environ, 'GOG_KEYRING_BACKEND': 'file', 'GOG_KEYRING_PASSWORD': self.helpers.credential(self.config, 'gog-password')}
        except (FileNotFoundError, KeyError):
            raise self.helpers.SourceError('docs:not_set_up') from None
        env.pop('DBUS_SESSION_BUS_ADDRESS', None)
        with tempfile.NamedTemporaryFile('w', suffix='.json') as file:
            file.write(json.dumps(body if body is not None else {}, ensure_ascii=False))
            file.flush()
            command = [self.config.get('gog') or 'gog', 'api', 'call', api, self.VERSIONS[api], method, '--params', json.dumps(params),
                       *(['--body', '@' + file.name] if body is not None else []), '--scope', scope, '--account', self.account['email'],
                       *(['--client', self.account['client']] if self.account.get('client') else []),
                       *(['--allow-write', '--force'] if write else ['--readonly']), '--no-input', '--json']
            try:
                result = subprocess.run(command, env=env, capture_output=True, text=True, timeout=60)
            except subprocess.TimeoutExpired:
                raise self.helpers.SourceError('docs_timeout') from None
            except (FileNotFoundError, NotADirectoryError, PermissionError):
                raise self.helpers.SourceError('docs:not_installed') from None
        if result.returncode:
            said = (result.stderr or '') + '\n' + (result.stdout or '').replace('\\"', '"')
            found = re.search(r'"code":\s*(\d{3})\b', said) or re.search(r'\b(4\d\d|5\d\d)\b', result.stderr or '')
            error = self.helpers.SourceError('docs_google', int(found[1]) if found else None)
            error.reason = google_reason(said)  # Google's own label for it (SERVICE_DISABLED, storageQuotaExceeded...), never text
            raise error
        try:
            return json.loads(result.stdout or '{}')
        except ValueError:
            raise self.helpers.SourceError('docs_google') from None


def writes_on(config, account, helpers):
    """What this Docs connection may write after the owner's OK: {'create', 'edit'}, a part, or nothing. Google: the
    drive scope (the same consent as posting replies) for both, drive.file for a new doc only. Microsoft:
    Files.ReadWrite.All, from Allow edits. A gog Google sign-in: a new doc only, when it has drive or drive.file
    already. A Fleet-shared connection only reads; unknown means nothing."""
    if notion(account):
        return notion(account).writes_on(config, account, helpers)
    if account.get('service') == 'obsidian':
        import obsidian_writes  # noqa: PLC0415
        return obsidian_writes.writes_on(config, account, helpers)
    if account.get('shared'):
        return set()
    if gog_google(account):
        try:
            import next_actions  # noqa: PLC0415
            granted = next_actions.granted_scopes(config, helpers.credential, account)
        except Exception:  # noqa: BLE001 - unknown means off
            return set()
        return {'create'} if granted & {REPLY_SCOPE, FILE_SCOPE} else set()
    try:
        sign = signin(config, account, helpers)
        if provider(config, account) == 'microsoft':
            import ms_graph
            granted = {str(s).rsplit('/', 1)[-1] for s in ms_graph.scopes(config, helpers.credential, sign)}
            return {'create', 'edit'} if MS_WRITE_SCOPE in granted else set()
        granted = google_scopes(config, helpers, sign)
        # drive does both; documents edits a doc by its id, drive.file makes a new one (a Google Docs sign-in has these two);
        # a linked Sheet or Slides file is edited with drive.file where its account page turns that on (file_writes.can_write)
        import file_writes  # noqa: PLC0415
        from machine.sources.connectors import docs_files_write_offered  # noqa: PLC0415
        offered = docs_files_write_offered(config, account)
        return (({'create'} if granted & {REPLY_SCOPE, FILE_SCOPE} else set()) | ({'edit'} if granted & {REPLY_SCOPE, DOCS_SCOPE} else set())
                | {kind for kind in file_writes.KINDS if file_writes.can_write(kind, granted, offered)})
    except Exception:  # noqa: BLE001 - unknown means off: the change stays text in the to-do
        return set()


class Writer:
    """The doc writes (doc_writes.py decides what): a new doc, or an edit pinned to the version the owner approved.
    Notion's own (connectors/notion.py) for a Notion connection, Obsidian's (obsidian_writes.py) for a vault."""

    def __new__(cls, config, account, helpers):
        if account.get('service') == 'obsidian':
            import obsidian_writes  # noqa: PLC0415
            return obsidian_writes.Writer(config, account, helpers)
        found = notion(account)
        return found.Writer(config, account, helpers) if found else super().__new__(cls)

    def __init__(self, config, account, helpers):
        if account.get('shared'):
            raise helpers.SourceError('docs_writes_unsupported')
        self.provider, self.helpers, self.config, self.account = provider(config, account), helpers, config, account
        self.gog = gog_google(account)
        self.source = (GogGoogle if self.gog else Microsoft if self.provider == 'microsoft' else Google)(config, account, helpers)

    def scope(self):
        """Google: drive when granted (any doc), else drive.file (only docs this app created)."""
        if self.gog:
            return self.source.drive_scope()
        granted = self.granted()
        return REPLY_SCOPE if REPLY_SCOPE in granted or FILE_SCOPE not in granted else FILE_SCOPE

    def granted(self):
        """The Google sign-in's scopes (unknown: none)."""
        import google_api
        try:
            return google_scopes(self.config, self.helpers, self.source.signin)
        except google_api.BrokerError:
            return set()

    def docs_write_scope(self):
        """An edit through the Docs API: drive when granted, else documents (a Google Docs sign-in's)."""
        return DOCS_SCOPE if not self.gog and REPLY_SCOPE not in self.granted() and DOCS_SCOPE in self.granted() else REPLY_SCOPE

    def make(self, token, title, body, upload, fill):
        """A new Google Doc in the owner's My Drive, tagged with this write's token (appProperties) so an unclear outcome
        is found again (written), never made twice. Drive takes no pre-generated id for a Google Doc ("pre-generated IDs
        aren't supported for the creation of Google Workspace files": a 403 on 2026-11-03), so Drive picks the id. Through
        the broker one upload of its HTML; with gog (JSON bodies only) an empty doc, then its text in one batchUpdate
        pinned to that empty doc."""
        if not self.gog:
            return self.upload(*upload)
        made = self.source.call('drive.files.create', {'fields': 'id,name,webViewLink'}, scope=self.scope(), write=True,
                                body={'name': title, 'mimeType': DOC_MIME, 'appProperties': {WRITE_KEY: token}})
        if made.get('id'):
            self.fill(str(made['id']), fill)
        return made

    def fill(self, file_id, fill):
        """Writes the new doc's text into it while it is still empty (never twice: a doc with text is left as it is)."""
        doc = self.document(file_id)
        if ''.join(str((e.get('textRun') or {}).get('content') or '') for b in ((doc.get('body') or {}).get('content') or [])
                   for e in ((b.get('paragraph') or {}).get('elements') or [])).strip():
            return False
        self.update(file_id, fill, str(doc.get('revisionId') or ''))
        return True

    # Google Docs
    def document(self, file_id):
        # a Google Docs sign-in (documents, drive.file) reads any doc by its id with documents, not only the ones it made
        scope = DOCS_SCOPE if not self.gog and DOCS_SCOPE in self.granted() and READ_SCOPE not in self.granted() else None
        return self.source.call('docs.documents.get', {'documentId': file_id}, **({'scope': scope} if scope else {}))

    def file_call(self, kind, method, params, body=None, write=False):
        """A linked Google Sheet or Slides file (file_writes.py): a read with the narrowest scope that reads it, a write
        with file_writes.write_scope (drive.file, or a wider scope a sign-in from before holds). Never through gog."""
        import file_writes  # noqa: PLC0415
        import google_files  # noqa: PLC0415
        if self.gog or self.provider != 'google':
            raise self.helpers.SourceError('docs_edit_unsupported')
        granted = self.granted()
        if write:
            return self.source.call(method, params, scope=file_writes.write_scope(kind, granted), write=True, body=body)
        scope = google_files.scope_for(kind, granted)
        if not scope:
            raise self.helpers.SourceError('docs_files_not_granted')
        return google_files.Reader(self.source, kind, scope).call(method, params)

    def file_opens(self, kind, file_id):
        """Whether a write to this Sheet or Slides file can go through: always with a scope from before; with drive.file
        only once the owner gave access to it (Give access, file_writes.access_link). Drive's 403 or 404: not yet."""
        import file_writes  # noqa: PLC0415
        if file_writes.write_scope(kind, self.granted()) != FILE_SCOPE:
            return True
        try:
            self.source.call('drive.files.get', {'fileId': file_id, 'fields': 'id', 'supportsAllDrives': True}, scope=FILE_SCOPE)
        except self.helpers.SourceError as error:
            if error.status in (403, 404):
                return False
            raise
        return True

    def update(self, file_id, requests, revision):
        return self.source.call('docs.documents.batchUpdate', {'documentId': file_id}, scope=self.docs_write_scope(), write=True,
                                body={'requests': requests, 'writeControl': {'requiredRevisionId': revision}})

    def written(self, token):
        """The doc this write made (its appProperties token), or None: how an unclear create is checked."""
        found = self.source.call('drive.files.list', {
            'q': f"appProperties has {{ key='{WRITE_KEY}' and value='{token}' }} and trashed = false",
            'fields': 'files(id,name)', 'pageSize': 2, 'spaces': 'drive'}, scope=self.scope())
        files = (found.get('files') or []) if isinstance(found, dict) else []
        return files[0] if files else None

    def upload(self, data, content_type):
        return self.source.call('drive.files.upload', {'uploadType': 'multipart', 'fields': 'id,name,webViewLink'},
                                scope=self.scope(), body=data, content_type=content_type, write=True)

    def find(self, file_id):
        try:
            return self.source.call('drive.files.get', {'fileId': file_id, 'fields': 'id,name,trashed', 'supportsAllDrives': True},
                                    scope=self.scope())
        except self.helpers.SourceError as error:
            if error.status == 404:
                return None
            raise

    # Word on OneDrive and SharePoint
    def item_and_bytes(self, file_id):
        drive, item_id = file_parts(file_id)
        item = self.source.item(drive, item_id)
        if not str(item.get('name') or '').lower().endswith('.docx'):
            raise self.helpers.SourceError('docs_edit_unsupported')
        return item, self.source.download(item)

    def put(self, file_id, data, etag):
        drive, item_id = file_parts(file_id)
        if not etag:
            raise self.helpers.SourceError('docs_microsoft', 412)
        return self.source.call('drives.item.content', {'drive': drive, 'id': item_id}, body=data, content_type=DOCX_MIME,
                                write=True, headers={'If-Match': etag})

    def lookup(self, name):
        try:
            return self.source.call('drive.root.item', {'name': name})
        except self.helpers.SourceError as error:
            if error.status == 404:
                return None
            raise

    def create(self, name, data):
        return self.source.call('drive.root.upload', {'name': name, '@microsoft.graph.conflictBehavior': 'fail'}, body=data,
                                content_type=DOCX_MIME, write=True)
