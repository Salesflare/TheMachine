"""A Docs connection's documents as the owner's knowledge (docs.page; connectors/docs.py hands its sync and history here):
a Google Doc's text, one event a document (source id page:<file id>), a new version on each edit, kept and searched
like an Obsidian note or a Notion page (machine/kinds.py notes: FTS, embeddings, note-find and a to-do's preparation).
Context only, never news: what asks something of the owner (a comment, a mention, a share, a suggested edit) comes in as
its own docs.* event, as before. Word files stay readable on demand only; keeping their text is a follow-up.

- Live: only once the first sync is in, so setup never waits on it, through Drive's changes feed (a page token kept on
  the checkpoint). A read takes TEXT_DOCS documents a run, the rest wait in the queue (file id and timing only, never a
  title); one edited in the last SETTLE_MINUTES is still being written and waits for a later run. A read that fails for
  a while (a 429, a 5xx, the network) or keeps failing leaves its file in the queue, backing off (tries, after), and the
  token moves on: no page of changes is asked twice, and no later removal waits on one file.
- Which documents: Google Docs the owner owns, that were shared with them, or that they edited last. Never one in a
  shared drive (driveId): losing a drive's membership names none of its files, so such a doc stays an on-demand read
  (keeping it is a follow-up). Sheets, Slides and PDFs stay readable on demand only (read_text).
- Gone: a document deleted, trashed or no longer shared with the owner (Drive's changes say removed: deletion or lost
  access), or refused when read (404, 410, or Google's 403 for that file, never a quota's; in the live sync, history or
  a run's own read, machine/app/docs.py) is purged (purge): a tombstone for its text and for every other event of that
  connection on that file (a share, a comment, a suggested edit), committed at once, whatever another read does after.
  Their text, earlier versions and vectors go (machine/store/events.py commit_page).
- History's errors that pass (a 429, a quota's 403, a 5xx, a network failure) are raised to its own rest, with
  nothing skipped: its cursor stays as it was. A page token Drive rejects (400) starts the same window over.
- History (history_page, machine/app/history.py history_connector): every older document of the same kinds, newest
  first, HISTORY_DOCS a step, after the first look and between live reads, resting on a 429 like every other source.
  HISTORY_UPPER_DAYS (connectors/docs.py) is 0: history takes what was last changed before its walk began, the live
  sync what changes after.
- Scopes: the ones the connection already has (drive.readonly, or drive.file and documents.readonly). With drive.file
  only, Google shows the documents this app made.
- A Fleet-shared connection brings in no documents: its owner's own Machine does.
- Behind the `doc_pages` config flag (enabled, off by default): off, no document's text is read, kept, backfilled or
  embedded, and Docs syncs as it did before (comments, shares, suggested edits, reads on demand). Turned off after it
  was on, the kept text goes, RETIRE_DOCS a sync (retire)."""
import datetime as dt
import json

from machine.kinds import of

KIND = 'docs.page'
DOC_KINDS = of(service='docs')  # this connection's events on a file: its text, shares, comments, suggested edits
TEXT_DOCS = 8
TEXT_KEEP = 20_000  # characters of a document's text kept, as a Notion page's
SETTLE_MINUTES = 15
QUEUE_KEEP = 2000
CHANGES_PAGES = 5  # pages of Drive's changes feed a run (100 changes each); the rest the next run
HISTORY_DOCS = 3  # documents a history step reads: one list call and three reads, far inside Drive's limits
GONE = (404, 410)
# Google's reasons for a 403 that say this file is closed to the owner (a quota's 403 is a 429: connectors/docs.py call)
ACCESS_REASONS = ('insufficientFilePermissions', 'appNotAuthorizedToFile', 'forbidden', 'notFound')
FIELDS = 'id,name,mimeType,trashed,driveId,modifiedTime,webViewLink,sharedWithMeTime,owners(me),lastModifyingUser(me)'
QUEUE_FIELDS = ('id', 'at', 'owned', 'tries', 'after')  # a waiting doc: its id and timing, never its title or link
BACKOFF_MAX_MINUTES = 24 * 60


RETIRE_DOCS = 200  # documents' kept text purged a sync once the flag is off
STATE_KEYS = ('changes', 'page_queue', 'page_rescan')  # this module's checkpoint keys


def enabled(config):
    """Whether this Machine keeps its Google Docs' text: the `doc_pages` flag, off by default."""
    return isinstance(config, dict) and config.get('doc_pages') is True


def retire(store, account, now):
    """With the flag off: up to RETIRE_DOCS documents' kept text of this connection purged (its comments and shares
    stay), and this module's checkpoint keys cleared (None: connectors/docs.py sync drops them)."""
    with store.connect() as db:
        ids = [json.loads(r[0] or '{}').get('file_id') for r in db.execute(
            'SELECT metadata FROM events WHERE account_id=? AND kind=? AND deleted=0 LIMIT ?', (account['id'], KIND, RETIRE_DOCS))]
    purge(store, account, [i for i in ids if i], now.isoformat(), (KIND,))
    return dict.fromkeys(STATE_KEYS)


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


def gone(store, account, at, file_ids, kinds=DOC_KINDS):
    """Tombstones for every event this connection still holds on these files: its text (docs.page) and its shares,
    comments and suggested edits, whose titles and quotes say what the file did. By file id, exactly, never a pattern."""
    files = {str(f) for f in file_ids}
    if not files:
        return []
    with store.connect() as db:  # file_id is sealed in metadata: read back opened, matched here
        rows = db.execute(f"SELECT kind,source_id,metadata FROM events WHERE account_id=? AND deleted=0 AND kind IN ({','.join('?' * len(kinds))})",
                          (account['id'], *kinds)).fetchall()
    out = []
    for r in rows:
        try:
            fid = str((json.loads(r['metadata'] or '{}') or {}).get('file_id') or '')
        except (TypeError, ValueError):
            continue
        if fid in files:
            out.append(tombstone(account, r['source_id'], at, r['kind']))
    return out


def purge(store, account, file_ids, at, kinds=DOC_KINDS):
    """Confirmed removals (gone, unshared, refused) of this connection's files, committed at once on their own: no later
    failure of another read, a sync or a history step takes them back. Returns how many events went."""
    events = gone(store, account, at, file_ids, kinds)
    if events:
        store.commit_page(account['id'], None, events, record_sync=False)
    return len(events)


def wanted(f):
    """A Google Doc the owner owns, that was shared with them, or that they edited last."""
    return any(isinstance(o, dict) and o.get('me') for o in f.get('owners') or []) or bool(f.get('sharedWithMeTime')) \
        or bool((f.get('lastModifyingUser') or {}).get('me'))


def owned(f):
    return any(isinstance(o, dict) and o.get('me') for o in f.get('owners') or [])


def google(docs, store, source, account, state, now):
    """(events, checkpoint keys) of one live read of Google documents: Drive's changes since the kept page token, the
    documents gone purged and up to TEXT_DOCS changed ones read. The first read only takes a starting token."""
    token = state.get('changes')
    if not token:
        start = source.call('drive.changes.getStartPageToken', {'supportsAllDrives': True})
        return [], {'changes': start.get('startPageToken'), 'page_queue': []}
    queue = {q['id']: {k: q[k] for k in QUEUE_FIELDS if q.get(k) is not None} for q in state.get('page_queue') or [] if isinstance(q, dict) and q.get('id')}
    at = now.isoformat()
    rescan, all_removed = dict(state.get('page_rescan') or {}), set()
    for _ in range(CHANGES_PAGES):  # always polled, whatever waits: removals never stall behind unread docs
        found = source.call('drive.changes.list', {
            'pageToken': token, 'pageSize': 100, 'includeRemoved': True, 'includeItemsFromAllDrives': True,
            'supportsAllDrives': True, 'spaces': 'drive', 'fields': f'nextPageToken,newStartPageToken,changes(fileId,removed,file({FIELDS}))'})
        removed, shared = set(), set()
        for change in found.get('changes') or []:
            f = change.get('file') if isinstance(change.get('file'), dict) else {}
            file_id = str(change.get('fileId') or f.get('id') or '')
            if not file_id:
                continue
            if change.get('removed') or f.get('trashed'):
                removed.add(file_id)
                queue.pop(file_id, None)
            elif f.get('mimeType') == docs.DOC_MIME and f.get('driveId'):  # a shared drive's: on demand only, never kept
                shared.add(file_id)
                queue.pop(file_id, None)
            elif f.get('mimeType') == docs.DOC_MIME and wanted(f):
                queue.pop(file_id, None)  # changed again: the newest end
                queue[file_id] = {'id': file_id, 'at': f.get('modifiedTime'), 'owned': owned(f)}
        purge(store, account, removed, at)  # confirmed on this page: kept whatever a later page or read does
        purge(store, account, shared, at, (KIND,))  # moved into a shared drive: its kept text goes, its comments stay
        # more changed docs than the queue holds: the longest waiting leave it, nothing purged, and a reconciliation
        # (rescan) lists every doc changed since the oldest of them again once there is room. Queued before the token moves.
        over = list(queue)[:max(0, len(queue) - QUEUE_KEEP)]
        for file_id in over:
            oldest, since = stamp(queue.pop(file_id).get('at')) or now, stamp(rescan.get('since'))
            rescan = {'since': min(oldest, since or oldest).isoformat()}  # from its start again: none it passed is missed
        all_removed |= removed
        token = found.get('nextPageToken') or found.get('newStartPageToken') or token
        if not found.get('nextPageToken'):
            break
    if rescan and QUEUE_KEEP - len(queue) >= RESCAN_PAGE:
        rescan = reconcile(docs, source, queue, rescan) or {}
    events, reads, waiting, resting = [], 0, [], False
    rest = list(queue.values())
    for n, q in enumerate(rest):
        changed, after = stamp(q.get('at')), stamp(q.get('after'))
        if resting or reads >= TEXT_DOCS or changed and changed > now - dt.timedelta(minutes=SETTLE_MINUTES) or after and after > now:
            waiting.append(q)
            continue
        reads += 1
        try:
            events += read_google(store, source, account, q, at)
        except source.helpers.SourceError as error:  # stays queued, backing off; the token and the other docs go on
            if error.status == 429:  # Google's quota: what was read and every unread doc kept, then the collector's rest
                store.commit_page(account['id'], {**(store.checkpoint(account['id']) or {}), 'changes': token,
                                                  'page_queue': waiting + rest[n:], 'page_rescan': rescan or None}, events, record_sync=False)
                raise
            tries = int(q.get('tries') or 0) + 1
            wait = min(SETTLE_MINUTES * 2 ** tries, BACKOFF_MAX_MINUTES)
            waiting.append({**q, 'tries': tries, 'after': (now + dt.timedelta(minutes=wait)).isoformat()})
            resting = error.status == 429 or (error.status or 0) >= 500 or error.category == 'docs_network'  # Google's: no more reads now
    return events, {'changes': token, 'page_queue': waiting, 'page_rescan': rescan or None, 'removed': sorted(all_removed)}


RESCAN_PAGE = 100  # docs a reconciliation lists a step, when the queue has room for them all


def reconcile(docs, source, queue, rescan):
    """One step of a reconciliation after the queue overflowed: the owner's Google Docs changed since `since`, oldest
    first, queued again (a doc already waiting keeps its place). Returns the rescan to go on with, or None when done."""
    query = (f"mimeType = '{docs.DOC_MIME}' and trashed = false and modifiedTime >= '{docs.zulu(stamp(rescan['since']))}' "
             "and ('me' in owners or sharedWithMe = true)")
    try:
        files, cursor = source.files_page(query, 'modifiedTime', RESCAN_PAGE, FIELDS, rescan.get('cursor'))
    except source.helpers.SourceError as error:
        if error.status != 400 or not rescan.get('cursor'):
            raise
        return {'since': rescan['since']}  # Drive no longer takes the page token: from the start again
    for f in files:
        if f.get('id') and not f.get('driveId') and wanted(f) and f['id'] not in queue:
            queue[f['id']] = {'id': f['id'], 'at': f.get('modifiedTime'), 'owned': owned(f)}
    return {'since': rescan['since'], 'cursor': cursor} if cursor else None


def read_google(store, source, account, q, at):
    """One Google Doc's text as its event, its title and link from the read itself; purged when it is refused."""
    try:
        info, text = source.text(q['id'])
    except source.helpers.SourceError as error:
        if refused(error):
            purge(store, account, [q['id']], at)
            return []
        if error.category == 'docs_text_unsupported':
            return []
        raise
    return [page(account, 'google', q['id'], info.get('name'), q.get('at') or at, text, info.get('webViewLink'), q.get('owned'))]


def history_page(docs, config, account, helpers, state, upper, target, store=None):
    """One step of older Google Docs (machine/app/history.py history_connector), last changed before `upper` and back to
    `target`, newest first. One refused is purged (store). Returns (events, done)."""
    if not enabled(config) or not on(account) or docs.provider(config, account) != 'google':
        return [], True
    source = docs.Google(config, account, helpers)
    query = (f"mimeType = '{docs.DOC_MIME}' and trashed = false and modifiedTime < '{docs.zulu(stamp(upper))}' "
             f"and modifiedTime >= '{docs.zulu(stamp(target))}' and ('me' in owners or sharedWithMe = true)")
    try:
        files, cursor = source.files_page(query, 'modifiedTime desc', HISTORY_DOCS, FIELDS, state.get('cursor'))
    except helpers.SourceError as error:
        if error.status != 400 or not state.get('cursor'):
            raise
        state['cursor'] = None  # Drive no longer takes the page token: the same window again, stored rows skipped (history=True)
        return [], False
    events = []
    for f in files:
        if f.get('driveId'):  # a shared drive's: on demand only (google)
            continue
        try:
            info, text = source.text(f['id'])
        except helpers.SourceError as error:
            if refused(error) and store is not None:
                purge(store, account, [f['id']], stamp(helpers.now()).isoformat())
            if refused(error) or error.category == 'docs_text_unsupported':
                continue
            raise
        events.append(page(account, 'google', f['id'], info.get('name') or f.get('name'), f.get('modifiedTime'), text,
                           info.get('webViewLink') or f.get('webViewLink'), owned(f)))
    state['cursor'] = cursor
    return events, not cursor
