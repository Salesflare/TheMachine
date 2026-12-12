"""A Docs connection's documents as the owner's knowledge (docs.page; connectors/docs.py hands its sync and history here):
a Google Doc's or a Word file's text, one event a document (source id page:<file id>), a new version on each edit, kept
and searched like an Obsidian note or a Notion page (machine/kinds.py notes: FTS, embeddings, note-find and a to-do's
preparation). Context only, never news: what asks something of the owner (a comment, a mention, a share, a suggested
edit) comes in as its own docs.* event, as before.

- Live: only once the first sync is in, so setup never waits on it. Google through Drive's changes feed (a page token
  kept on the checkpoint), Microsoft through the drive delta the sync already reads, from the Word file it already
  downloads for comments. A Google read takes TEXT_DOCS documents a run, the rest wait in the queue; one edited in the
  last SETTLE_MINUTES is still being written and waits for a later run.
- Which documents: Google Docs the owner owns, that were shared with them, or that they edited last (a shared drive's);
  Word files in the owner's own OneDrive only, the ones whose removal its delta reports (a file shared with them never:
  nothing would tell when it is unshared). Sheets, Slides and PDFs stay readable on demand only (read_text).
- Gone: a document deleted, trashed or no longer shared with the owner (Drive's changes say removed: deletion or lost
  access; Microsoft's delta says deleted; a read is refused: 404, 410, or Google's 403 for that file, never a quota's)
  becomes a tombstone, and so does every other event of that connection on that file (a share, a comment, a suggested
  edit): their text, earlier versions and vectors go (machine/store/events.py commit_page). When Microsoft no longer
  serves the delta's token (410), the documents kept are checked one by one (microsoft_check) before the new token
  counts, so no deletion in between is missed.
- Errors that pass (a 429, a quota's 403, a 5xx, a network failure) are raised to the sync's or history's own rest,
  with nothing skipped: a history step keeps its cursor and its unread files.
- History (history_page, machine/app/history.py history_connector): every older document of the same kinds, newest
  first, HISTORY_DOCS a step, after the first look and between live reads, resting on a 429 like every other source.
  HISTORY_UPPER_DAYS (connectors/docs.py) is 0: history takes what was last changed before its walk began, the live
  sync what changes after.
- Scopes: the ones the connection already has (drive.readonly or drive.file and documents.readonly for Google,
  Files.Read.All for Microsoft). With drive.file only, Google shows the documents this app made.
- A Fleet-shared connection brings in no documents: its owner's own Machine does."""
import datetime as dt
import json

from machine.kinds import of

KIND = 'docs.page'
DOC_KINDS = of(service='docs')  # this connection's events on a file: its text, shares, comments, suggested edits
TEXT_DOCS = 8
TEXT_KEEP = 20_000  # characters of a document's text kept, as a Notion page's
SETTLE_MINUTES = 15
QUEUE_KEEP = 500
CHANGES_PAGES = 5  # pages of Drive's changes feed a run (100 changes each); the rest the next run
HISTORY_DOCS = 3  # documents a history step reads: one list call and three reads, far inside Drive's and Graph's limits
GONE = (404, 410)
# Google's reasons for a 403 that say this file is closed to the owner (a quota's 403 is a 429: connectors/docs.py call)
ACCESS_REASONS = ('insufficientFilePermissions', 'appNotAuthorizedToFile', 'forbidden', 'notFound')
CHECK_DOCS = 20  # documents kept checked a run after Microsoft's delta started over
FIELDS = 'id,name,mimeType,trashed,modifiedTime,webViewLink,sharedWithMeTime,owners(me),lastModifyingUser(me)'


def on(account):
    """Whether this connection brings in its documents: the owner's own, never one a Fleet shares."""
    return not account.get('shared')


def stamp(value):
    try:
        found = dt.datetime.fromisoformat(str(value).replace('Z', '+00:00'))
    except (TypeError, ValueError):
        return None
    return found if found.tzinfo else found.replace(tzinfo=dt.timezone.utc)


def page(account, provider, file_id, title, at, text, link, owned):
    """A document's text as its docs.page event: context (reviewed), never news."""
    text = str(text or '').strip()
    meta = {'provider': provider, 'file_id': file_id, 'doc_title': str(title or ''), 'owned': bool(owned),
            **({'source_url': link} if str(link or '').startswith('https://') else {}),
            **({'truncated': True} if len(text) > TEXT_KEEP else {})}
    return {'account_id': account['id'], 'source_id': 'page:' + file_id, 'kind': KIND, 'occurred_at': stamp(at).isoformat() if stamp(at) else str(at),
            'title': ' '.join(str(title or 'Untitled document').split())[:1000], 'body': text[:TEXT_KEEP],
            'metadata': meta, 'deleted': False, 'reviewed': True}


def tombstone(account, source_id, at, kind=KIND):
    """A document gone or no longer shared: that it was here and when, never its name or text."""
    return {'account_id': account['id'], 'source_id': source_id, 'kind': kind, 'occurred_at': at, 'title': '', 'body': '',
            'metadata': {}, 'deleted': True, 'gone': 'deleted', 'reviewed': True}


def refused(error):
    """Whether a read's error says the file is gone or closed to the owner now, not that the read failed for a while."""
    return error.status in GONE or error.category in ('docs_gone', 'docs_no_access') \
        or error.status == 403 and getattr(error, 'reason', None) in ACCESS_REASONS


def gone(store, account, at, file_ids=(), item_ids=()):
    """Tombstones for every event this connection still holds on these files: its text (docs.page) and its shares,
    comments and suggested edits, whose titles and quotes say what the file did. By Google file id, or Microsoft item id
    (a Word file's id is <drive>!<item>; a deleted item may come without its drive), exactly, never a pattern."""
    files, items = {str(f) for f in file_ids}, {str(i) for i in item_ids}
    if not files and not items:
        return []
    with store.connect() as db:  # file_id is sealed in metadata: read back opened, matched here
        rows = db.execute(f"SELECT kind,source_id,metadata FROM events WHERE account_id=? AND deleted=0 AND kind IN ({','.join('?' * len(DOC_KINDS))})",
                          (account['id'], *DOC_KINDS)).fetchall()
    out = []
    for r in rows:
        try:
            fid = str((json.loads(r['metadata'] or '{}') or {}).get('file_id') or '')
        except (TypeError, ValueError):
            continue
        if fid and (fid in files or '!' in fid and fid.split('!', 1)[1] in items):
            out.append(tombstone(account, r['source_id'], at, r['kind']))
    return out


def held_pages(store, account_id):
    """The Microsoft file ids (<drive>!<item>) of this connection's documents still held."""
    with store.connect() as db:
        return sorted(r[0][len('page:'):] for r in db.execute('SELECT source_id FROM events WHERE account_id=? AND kind=? AND deleted=0',
                                                               (account_id, KIND)) if '!' in r[0])


def wanted(f):
    """A Google Doc the owner owns, that was shared with them, or that they edited last."""
    return any(isinstance(o, dict) and o.get('me') for o in f.get('owners') or []) or bool(f.get('sharedWithMeTime')) \
        or bool((f.get('lastModifyingUser') or {}).get('me'))


def google(docs, store, source, account, state, now):
    """(events, checkpoint keys) of one live read of Google documents: Drive's changes since the kept page token, the
    documents gone as tombstones and up to TEXT_DOCS changed ones read. The first read only takes a starting token."""
    token = state.get('changes')
    if not token:
        start = source.call('drive.changes.getStartPageToken', {'supportsAllDrives': True})
        return [], {'changes': start.get('startPageToken'), 'page_queue': []}
    queue = {q['id']: q for q in state.get('page_queue') or [] if isinstance(q, dict) and q.get('id')}
    removed = set()
    for _ in range(CHANGES_PAGES):
        if len(queue) >= QUEUE_KEEP:
            break  # full: the token stays where the waiting ones end, so nothing past them is skipped
        found = source.call('drive.changes.list', {
            'pageToken': token, 'pageSize': 100, 'includeRemoved': True, 'includeItemsFromAllDrives': True,
            'supportsAllDrives': True, 'spaces': 'drive', 'fields': f'nextPageToken,newStartPageToken,changes(fileId,removed,file({FIELDS}))'})
        for change in found.get('changes') or []:
            f = change.get('file') if isinstance(change.get('file'), dict) else {}
            file_id = str(change.get('fileId') or f.get('id') or '')
            if not file_id:
                continue
            if change.get('removed') or f.get('trashed'):
                removed.add(file_id)
                queue.pop(file_id, None)
            elif f.get('mimeType') == docs.DOC_MIME and wanted(f):
                queue.pop(file_id, None)  # changed again: the newest end
                queue[file_id] = {'id': file_id, 'at': f.get('modifiedTime'), 'name': f.get('name'), 'link': f.get('webViewLink'),
                                  'owned': any(isinstance(o, dict) and o.get('me') for o in f.get('owners') or [])}
        token = found.get('nextPageToken') or found.get('newStartPageToken') or token
        if not found.get('nextPageToken'):
            break
    at = now.isoformat()
    events = gone(store, account, at, removed)
    if events:  # confirmed now: kept whatever a read below does (a failing one keeps the token and the queue as they were)
        store.commit_page(account['id'], None, events, record_sync=False)
        events = []
    reads, waiting = 0, []
    for q in list(queue.values()):
        changed = stamp(q.get('at'))
        if reads >= TEXT_DOCS or changed and changed > now - dt.timedelta(minutes=SETTLE_MINUTES):
            waiting.append(q)
            continue
        reads += 1
        events += read_google(store, source, account, q, at)
    return events, {'changes': token, 'page_queue': waiting}


def read_google(store, source, account, q, at):
    """One Google Doc's text as its event; a tombstone when it is gone or closed to the owner now."""
    try:
        info, text = source.text(q['id'])
    except source.helpers.SourceError as error:
        if refused(error):
            return gone(store, account, at, [q['id']])
        if error.category == 'docs_text_unsupported':
            return []
        raise
    return [page(account, 'google', q['id'], q.get('name') or info.get('name'), q.get('at') or at, text,
                 q.get('link') or info.get('webViewLink'), q.get('owned'))]


def microsoft_gone(store, account, changes, at):
    """Tombstones for the Word files the owner's drive delta says are deleted (or moved out of the drive)."""
    items = [str(i['id']) for i in changes if isinstance(i, dict) and i.get('id') and 'deleted' in i]
    return gone(store, account, at, item_ids=items)


def microsoft_refused(source, error):
    """Whether a Word file's read error says that file is gone or closed to the owner now. 404 and 410 say so. A 403
    (Graph's for the item, or its download link's) may be that file or the whole connection: the owner's drive is asked
    once more (drive.get); when that answers, it was the file. When it fails too, its error is raised: the connection
    is retried later, the delta not moved on."""
    if error.status in GONE:
        return True
    if error.status != 403 or error.category not in ('docs_not_connected', 'docs_download'):
        return False
    source.me()
    return True


def microsoft_check(store, source, account, waiting, at):
    """(tombstones, still to check) after Microsoft's delta started over (410): CHECK_DOCS of the kept documents asked
    for one by one, a 404 or 410 is gone. Another error is raised, the list kept for the next run."""
    events = []
    for file_id in waiting[:CHECK_DOCS]:
        drive, _, item = file_id.partition('!')
        try:
            source.item(drive, item)
        except source.helpers.SourceError as error:
            if not microsoft_refused(source, error):
                raise
            events += gone(store, account, at, [file_id])
    return events, waiting[CHECK_DOCS:]


def microsoft_page(docs, account, file_id, item, data, owned, at):
    """A Word file the sync downloaded, as its event."""
    return page(account, 'microsoft', file_id, item.get('name'), item.get('lastModifiedDateTime') or at, docs.word_text(data),
                item.get('webUrl'), owned)


def history_page(docs, config, account, helpers, state, upper, target):
    """One step of older documents (machine/app/history.py history_connector), last changed before `upper` and back to
    `target`, newest first for Google, in the drive's order for Microsoft. Returns (events, done)."""
    if not on(account):
        return [], True
    if docs.provider(config, account) == 'microsoft':
        return history_microsoft(docs, docs.Microsoft(config, account, helpers), account, helpers, state, stamp(upper), stamp(target))
    source = docs.Google(config, account, helpers)
    query = (f"mimeType = '{docs.DOC_MIME}' and trashed = false and modifiedTime < '{docs.zulu(stamp(upper))}' "
             f"and modifiedTime >= '{docs.zulu(stamp(target))}' and ('me' in owners or sharedWithMe = true)")
    files, cursor = source.files_page(query, 'modifiedTime desc', HISTORY_DOCS, FIELDS, state.get('cursor'))
    events = []
    for f in files:
        q = {'id': f['id'], 'at': f.get('modifiedTime'), 'name': f.get('name'), 'link': f.get('webViewLink'),
             'owned': any(isinstance(o, dict) and o.get('me') for o in f.get('owners') or [])}
        try:
            info, text = source.text(f['id'])
        except helpers.SourceError as error:
            if refused(error) or error.category == 'docs_text_unsupported':
                continue
            raise
        events.append(page(account, 'google', f['id'], q['name'] or info.get('name'), q['at'], text, q['link'], q['owned']))
    state['cursor'] = cursor
    return events, not cursor


def history_microsoft(docs, source, account, helpers, state, upper, target):
    """The owner's whole OneDrive, listed once through a delta from the start (a page a step), and its Word files last
    changed in the walk's window read HISTORY_DOCS a step from the queue that listing fills."""
    queue, walk, step = list(state.get('queue') or []), target.isoformat(), {}  # a deeper walk lists the drive again
    if not queue and state.get('listed') != walk:
        try:
            found = source.call('drive.delta', {'token': state['link']} if state.get('link') else {})
        except helpers.SourceError as error:
            if error.status != 410 or not state.get('link'):
                raise
            state.update(link=None, queue=[])  # Microsoft no longer serves it: listed again from the start
            return [], False
        for item in found.get('value') or []:
            changed = stamp(item.get('lastModifiedDateTime')) if isinstance(item, dict) else None
            drive = str((item.get('parentReference') or {}).get('driveId') or '') if changed else ''
            if drive and item.get('id') and 'deleted' not in item and 'file' in item and target <= changed < upper \
                    and str(item.get('name') or '').lower().endswith(docs.WORD):
                queue.append([drive, str(item['id'])])
        link = found.get('@odata.nextLink')
        step = {'link': docs.link_token(link) if link else None, 'listed': None if link else walk}
    events = []
    for drive, item_id in queue[:HISTORY_DOCS]:
        try:
            item = source.item(drive, item_id)
            data = source.download(item)
        except helpers.SourceError as error:  # gone, or never readable; anything else waits with the step undone
            if error.status in GONE or error.category in ('docs_file_too_large', 'docs_unexpected_host', 'docs_download'):
                continue
            raise
        events.append(microsoft_page(docs, account, drive + '!' + item_id, item, data, True, item.get('lastModifiedDateTime')))
    state.update(step, queue=queue[HISTORY_DOCS:])
    return events, state.get('listed') == walk and not state['queue']
