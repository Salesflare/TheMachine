"""A Docs connection's documents as the owner's knowledge (docs.page; connectors/docs.py hands its sync and history here):
a Google Doc's or a Word file's text, one event a document (source id page:<file id>), a new version on each edit, kept
and searched like an Obsidian note or a Notion page (machine/kinds.py notes: FTS, embeddings, note-find and a to-do's
preparation). Context only, never news: what asks something of the owner (a comment, a mention, a share, a suggested
edit) comes in as its own docs.* event, as before.

- Live: only once the first sync is in, so setup never waits on it, through Drive's changes feed (a page token kept on
  the checkpoint). A read takes TEXT_DOCS documents a run, the rest wait in the queue (file id and timing only, never a
  title); one edited in the last SETTLE_MINUTES is still being written and waits for a later run. A read that fails for
  a while (a 429, a 5xx, the network) or keeps failing leaves its file in the queue, backing off (tries, after), and the
  token moves on: no page of changes is asked twice, and no later removal waits on one file.
- Which documents: Google Docs the owner owns, that were shared with them, or that they edited last. Never one in a
  shared drive (driveId): losing a drive's membership names none of its files, so such a doc stays an on-demand read
  (keeping it is a follow-up). Sheets, Slides and PDFs stay readable on demand only (read_text).
- People: who owns a Google Doc and who edited it last (the file's owners and lastModifyingUser, from the read the text
  comes with), or who edited a Word file last (lastModifiedBy), the owner left out, as the event's `people`: the Graph
  links the document to them (graph.touches) and through them to their organization; machine/graph/doc_links.py to projects. Never a
  sharer's list: no permissions are read.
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
- Word files (Microsoft): only those in the owner's own OneDrive, whose delta reports each one deleted or moved away;
  one shared with the owner is still read for its comments, its text never kept (nothing would tell when it is
  unshared). Live through the drive delta the sync already reads, from the file it already downloads for comments (its
  queue holds drive and item ids only). Gone: the delta says deleted, or Graph answers 404 or 410 for the item, or 403
  for it while the owner's drive still answers (word); purged like a Google Doc. A refused or expired download link is
  never a removal: the item is read again for a fresh link (Microsoft.fetch), and one refused twice is passed by this
  run. A stale delta (410) lists the drive again from the start, a few pages a run (microsoft_reconcile): new and
  edited files read, deleted ones purged, kept ones the finished listing never showed purged, and only then its own
  token counts, so nothing in between is skipped. A 429 or 5xx (Graph's or the download link's), or a refusal for the
  whole connection, is raised to the sync's or history's rest with the token and the files waiting kept. History lists
  the owner's drive once and reads the Word files changed in its window, HISTORY_DOCS a step (history_microsoft).
- Scopes: the ones the connection already has (drive.readonly, or drive.file and documents.readonly for Google;
  Files.Read.All for Microsoft). With drive.file only, Google shows the documents this app made.
- A Fleet-shared connection brings in no documents: its owner's own Machine does.
- On for every Machine; `doc_pages: false` in the config turns it off (enabled): then no document's text is read,
  kept, backfilled or embedded, and Docs syncs comments, shares, suggested edits and reads on demand only. Turned off
  after it was on, the kept text goes, RETIRE_DOCS a sync (retire)."""
import contextlib
import datetime as dt
import json
import threading
import time

from machine import doc_blocks
from machine.kinds import of

KIND = 'docs.page'
DOC_KINDS = of(service='docs')  # this connection's events on a file: its text, shares, comments, suggested edits
TEXT_DOCS = 8
TEXT_KEEP = 20_000  # characters of a document's text kept, as a Notion page's
SETTLE_MINUTES = 15
QUEUE_KEEP = 2000
CHANGES_PAGES = 5  # pages of Drive's changes feed a run (100 changes each); the rest the next run
# The file formats kept, as a number: a history walk that finished on an older one walks its window once more for
# the formats added since only (machine/app/history.py, state 'formats' and 'new_only'), so files that never change
# again come in too. 1: Sheets, Slides, PDFs, text and CSV files besides Docs and Word.
FORMATS = 1
NEW_MIMES = ('application/vnd.google-apps.spreadsheet', 'application/vnd.google-apps.presentation')  # == docs.SHEET_MIME, SLIDES_MIME
NEW_KEPT = ('.pdf', '.txt', '.md', '.csv')
HISTORY_DOCS = 3  # documents a history step reads: one list call and three reads, far inside Drive's and Graph's limits
RECONCILE_PAGES = 5  # pages of OneDrive's listing a run after its delta went stale (200 items each); the rest the next run
GONE = (404, 410)
# Google's reasons for a 403 that say this file is closed to the owner (a quota's 403 is a 429: connectors/docs.py call)
ACCESS_REASONS = ('insufficientFilePermissions', 'appNotAuthorizedToFile', 'forbidden', 'notFound')
FIELDS = 'id,name,mimeType,trashed,driveId,modifiedTime,webViewLink,sharedWithMeTime,owners(me),lastModifyingUser(me)'
QUEUE_FIELDS = ('id', 'at', 'owned', 'tries', 'after')  # a waiting doc: its id and timing, never its title or link
BACKOFF_MAX_MINUTES = 24 * 60


RETIRE_DOCS = 200  # documents' kept text purged a sync once the flag is off
STATE_KEYS = ('changes', 'page_queue', 'page_rescan', 'page_skipped', 'reconcile')  # this module's checkpoint keys


def enabled(config):
    """Whether this Machine keeps its Google Docs' and Word files' text: on unless the `doc_pages` flag is set to false."""
    return isinstance(config, dict) and config.get('doc_pages') is not False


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


def google_people(info):
    """Who owns a Google Doc and who edited it last, from the file's own fields (owners, lastModifyingUser: the
    drive.readonly read the text comes with), never a sharer's list: [{'email', 'name', 'role'}], the owner left out."""
    found = [(o, 'owner') for o in (info.get('owners') or [])[:1]] + [(info.get('lastModifyingUser'), 'editor')]
    return person_list((p.get('emailAddress'), p.get('displayName'), role) for p, role in found if isinstance(p, dict) and not p.get('me'))


def microsoft_people(item):
    """Who edited a Word file in the owner's own OneDrive last (the item's lastModifiedBy), when Graph gives an address."""
    by = item.get('lastModifiedBy') if isinstance(item.get('lastModifiedBy'), dict) else {}
    user = by.get('user') if isinstance(by.get('user'), dict) else {}
    return person_list([(user.get('email'), user.get('displayName'), 'editor')])


def graph_touches(m, owner):
    """graph.touches for a document's own text: who owns it and who edited it last, by the address the file gives,
    seen only (weight 0.1, like a Notion page); never the Machine's owner or a bulk address."""
    from machine.mail_senders import bulk  # noqa: PLC0415
    emails = [str(p.get('email') or '').lower() for p in m.get('people') or () if isinstance(p, dict)]
    names = [p.get('name') or None for p in m.get('people') or () if isinstance(p, dict)]
    return [('email:' + e, n, 0.1, 'seen') for e, n in list(zip(emails, names))[:2] if '@' in e and not owner.mine(e) and not bulk(e)]


def person_list(found):
    """The people on a document by address (graph.touches docs.page links it to them): each address once."""
    out, seen = [], set()
    for email, name, role in found:
        email = str(email or '').strip().lower()
        if '@' in email and email not in seen:
            seen.add(email)
            out.append({'email': email, 'name': ' '.join(str(name or '').split())[:200], 'role': role})
    return out


def page(account, provider, file_id, title, at, text, link, owned, people=(), blocks=None, form=None):
    """A document's text as its docs.page event: context (reviewed), never news. people: who owns it and who edited it
    last besides the owner (google_people, microsoft_people), for the Graph. Its body keeps TEXT_KEEP characters; its
    passages (machine/search/passages.py) the whole text up to doc_blocks.DOC_CHARS, split by `blocks` when the reader knows its
    structure (headings, pages, a sheet's rows), else by the text's own paragraphs. form: what kind of file it is when
    it is not a document (pdf, sheet, slides, text), for where a part is."""
    text = str(text or '').strip()
    meta = {'provider': provider, 'file_id': file_id, 'doc_title': str(title or ''), 'owned': bool(owned),
            **({'source_url': link} if str(link or '').startswith('https://') else {}),
            **({'truncated': True} if len(text) > TEXT_KEEP else {}), **({'people': list(people)} if people else {}),
            **({'form': form} if form else {})}
    return {'account_id': account['id'], 'source_id': 'page:' + file_id, 'kind': KIND, 'occurred_at': stamp(at).isoformat() if stamp(at) else str(at),
            'title': ' '.join(str(title or 'Untitled document').split())[:1000], 'body': text[:TEXT_KEEP],
            'metadata': meta, 'deleted': False, 'reviewed': True,
            'passages': blocks if blocks is not None else doc_blocks.text_blocks(text[:doc_blocks.DOC_CHARS])}


def tombstone(account, source_id, at, kind=KIND):
    """A document gone or no longer shared: that it was here and when, never its name or text."""
    return {'account_id': account['id'], 'source_id': source_id, 'kind': kind, 'occurred_at': at, 'title': '', 'body': '',
            'metadata': {}, 'deleted': True, 'gone': 'deleted', 'reviewed': True}


def refused(error):
    """Whether a read's error says the file is gone or closed to the owner now, not that the read failed for a while.
    Never a token broker's or download link's 404. For Microsoft, only Graph's answer for the item (docs_gone)."""
    return (error.status in GONE and error.category not in ('docs_google_broker', 'docs_microsoft', 'docs_download', 'docs_gog')) \
        or error.category in ('docs_gone', 'docs_no_access') \
        or error.status == 403 and getattr(error, 'reason', None) in ACCESS_REASONS


def gone(store, account, at, file_ids, kinds=DOC_KINDS):
    """Tombstones for every event this connection still holds on these files: its text (docs.page) and its shares,
    comments and suggested edits, whose titles and quotes say what the file did. By file id, exactly, never a pattern."""
    files = {str(f) for f in file_ids}
    if not files:
        return []
    with store.connect() as db:  # file_id is sealed in metadata: read back opened, matched here
        rows = db.execute('SELECT kind,source_id,metadata FROM events WHERE account_id=? AND deleted=0 AND kind IN (SELECT value FROM json_each(?))',
                          (account['id'], json.dumps(list(kinds)))).fetchall()
    out = []
    for r in rows:
        try:
            fid = str((json.loads(r['metadata'] or '{}') or {}).get('file_id') or '')
        except (TypeError, ValueError):
            continue
        if fid in files:
            out.append(tombstone(account, r['source_id'], at, r['kind']))
    return out


REMOVED_KEEP = 5000
_removed: dict = {}  # (account id, file id) -> when its removal was handled (time.monotonic), a day at least
_removing = threading.Lock()


@contextlib.contextmanager
def keeping(account, events, since):
    """These events without the documents removed after `since`, when their read began. While the caller writes them no
    removal is looked for: one handled before is left out here, one after finds the row."""
    if not any(e.get('kind') == KIND for e in events):
        yield events
        return
    with _removing:
        yield [e for e in events if e.get('kind') != KIND or _removed.get((account['id'], str(e['metadata'].get('file_id'))), -1.0) < since]


# A file whose text Google never gives: too large to export, or its export switched off. Passed by until it changes.
NEVER = ('exportSizeLimitExceeded', 'cannotExportFile', 'fileNotExportable', 'fileNotDownloadable', 'cannotDownloadFile')
SKIP_KEEP, FILE_TRIES = 500, 3


def never(error):
    return getattr(error, 'reason', None) in NEVER or error.category == 'docs_response_too_large'


def pass_by(skipped, file_id, at, error):
    """This version of a file is not read again; why, by Google's label. Never its title."""
    skipped.pop(file_id, None)
    skipped[file_id] = {'at': at, 'why': getattr(error, 'reason', None) or str(error)}
    for old in list(skipped)[:-SKIP_KEEP]:
        del skipped[old]


def passed_by(skipped, file_id, at):
    return file_id in skipped and skipped[file_id].get('at') == at


def stuck(source, state, file_id, error):
    """Whether only this file keeps failing, FILE_TRIES steps in a row, while the connection answers: then the walk goes on
    without it. Never a rest Google asks for, nor a failure of the sign-in or the network (they fail this ask too)."""
    if error.status in (401, 429):
        return False
    try:
        source.me()
    except source.helpers.SourceError:
        return False
    tries = state.setdefault('tries', {})
    tries[file_id] = tries.get(file_id, 0) + 1
    return tries[file_id] >= FILE_TRIES


def purge(store, account, file_ids, at, kinds=DOC_KINDS):
    """Confirmed removals (gone, unshared, refused) of this connection's files, committed at once on their own: no later
    failure of another read, a sync or a history step takes them back. Returns how many events went."""
    with _removing:  # noted, then looked for: a history step that read one before this keeps nothing of it (keeping)
        now = time.monotonic()
        if len(_removed) > REMOVED_KEEP:
            for key in [k for k, when in _removed.items() if when < now - 86400]:
                del _removed[key]
        _removed.update({(account['id'], str(f)): now for f in file_ids})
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
    rescan, all_removed, skipped = dict(state.get('page_rescan') or {}), set(), dict(state.get('page_skipped') or {})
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
            elif f.get('mimeType') in docs.KEPT_MIMES and f.get('driveId'):  # a shared drive's: on demand only, never kept
                shared.add(file_id)
                queue.pop(file_id, None)
            elif f.get('mimeType') in kinds_read(docs, source) and wanted(f) and not passed_by(skipped, file_id, f.get('modifiedTime')):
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
            events += read_google(docs, store, source, account, q, at)
        except source.helpers.SourceError as error:  # stays queued, backing off; the token and the other docs go on
            if error.status == 429:  # Google's quota: what was read and every unread doc kept, then the collector's rest
                store.commit_page(account['id'], {**(store.checkpoint(account['id']) or {}), 'changes': token,
                                                  'page_queue': waiting + rest[n:], 'page_rescan': rescan or None,
                                                  'page_skipped': skipped or None}, events, record_sync=False)
                raise
            if never(error):
                pass_by(skipped, q['id'], q.get('at'), error)
                continue
            tries = int(q.get('tries') or 0) + 1
            wait = min(SETTLE_MINUTES * 2 ** tries, BACKOFF_MAX_MINUTES)
            waiting.append({**q, 'tries': tries, 'after': (now + dt.timedelta(minutes=wait)).isoformat()})
            resting = error.status == 429 or (error.status or 0) >= 500 or error.category == 'docs_network'  # Google's: no more reads now
    return events, {'changes': token, 'page_queue': waiting, 'page_rescan': rescan or None, 'page_skipped': skipped or None,
                    'removed': sorted(all_removed)}


RESCAN_PAGE = 100  # docs a reconciliation lists a step, when the queue has room for them all


def reconcile(docs, source, queue, rescan):
    """One step of a reconciliation after the queue overflowed: the owner's Google Docs changed since `since`, oldest
    first, queued again (a doc already waiting keeps its place). Returns the rescan to go on with, or None when done."""
    query = (f"{mime_query(docs, source)} and trashed = false and modifiedTime >= '{docs.zulu(stamp(rescan['since']))}' "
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


def read_google(docs, store, source, account, q, at):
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
    return [page(account, 'google', q['id'], info.get('name'), q.get('at') or at, text, info.get('webViewLink'), q.get('owned'),
                 google_people(info), *google_blocks(docs, info, text))]


def kinds_read(docs, source):
    """The Google files whose text this sign-in keeps: Docs, and with drive.readonly also Sheets (as Drive exports
    them: the first tab's cells) and Slides (their text). Drive's changes feed tells when each goes."""
    return docs.KEPT_MIMES if docs.READ_SCOPE in source.granted() else (docs.DOC_MIME,)


def mime_query(docs, source, mimes=None):
    return '(' + ' or '.join(f"mimeType = '{m}'" for m in (mimes or kinds_read(docs, source))) + ')'


def google_blocks(docs, info, text):
    """(blocks, form) of a Google file read: a Doc's paragraphs with their headings when the Docs API read it, a
    Sheet's rows with their ranges, a Slides file's text; (None, None) for a Doc's plain export (its paragraphs)."""
    mime = info.get('mimeType')
    if info.get('blocks') is not None:
        return info['blocks'], None
    if mime == docs.SHEET_MIME:
        return doc_blocks.csv_blocks(text[:doc_blocks.DOC_CHARS]), 'sheet'
    if mime == docs.SLIDES_MIME:
        return None, 'slides'
    return None, None


def history_page(docs, config, account, helpers, state, upper, target, store=None):
    """One step of older documents (machine/app/history.py history_connector), last changed before `upper` and back to
    `target`: Google Docs newest first, Word files from one listing of the owner's drive. One refused is purged (store).
    Returns (events, done)."""
    if not enabled(config) or not on(account):
        return [], True
    if docs.provider(config, account) == 'microsoft':
        return history_microsoft(docs, docs.Microsoft(config, account, helpers), account, state, stamp(upper), stamp(target),
                                 store, stamp(helpers.now()).isoformat())
    source = docs.Google(config, account, helpers)
    mimes = [m for m in kinds_read(docs, source) if not state.get('new_only') or m in NEW_MIMES]
    if not mimes:  # the formats walk without drive.readonly: nothing new to read here
        return [], True
    query = (f"{mime_query(docs, source, mimes)} and trashed = false and modifiedTime < '{docs.zulu(stamp(upper))}' "
             f"and modifiedTime >= '{docs.zulu(stamp(target))}' and ('me' in owners or sharedWithMe = true)")
    try:
        files, cursor = source.files_page(query, 'modifiedTime desc', HISTORY_DOCS, FIELDS, state.get('cursor'))
    except helpers.SourceError as error:
        if error.status != 400 or not state.get('cursor'):
            raise
        state['cursor'] = None  # Drive no longer takes the page token: the same window again, stored rows skipped (history=True)
        return [], False
    events, skipped = [], state.setdefault('skipped', {})
    for f in files:
        if f.get('driveId') or passed_by(skipped, f['id'], f.get('modifiedTime')):  # a shared drive's: on demand only (google)
            continue
        try:
            info, text = source.text(f['id'])
        except helpers.SourceError as error:
            if refused(error) and store is not None:
                purge(store, account, [f['id']], stamp(helpers.now()).isoformat())
            if refused(error) or error.category == 'docs_text_unsupported':
                continue
            if never(error) or stuck(source, state, f['id'], error):  # one file never holds up the older ones
                pass_by(skipped, f['id'], f.get('modifiedTime'), error)
                continue
            raise
        events.append(page(account, 'google', f['id'], info.get('name') or f.get('name'), f.get('modifiedTime'), text,
                           info.get('webViewLink') or f.get('webViewLink'), owned(f), google_people(info),
                           *google_blocks(docs, {'mimeType': f.get('mimeType'), **info}, text)))
    state['cursor'] = cursor
    state.pop('tries', None)
    return events, not cursor


# ------------------------------------------------------------------------------------------- Word files (Microsoft)

SKIPPED = ('docs_file_too_large', 'docs_unexpected_host', 'docs_download')  # this file not readable here now: passed by


def held(store, account_id):
    """{Microsoft file id (<drive>!<item>): when its kept text last changed} of this connection's Word files still held."""
    with store.connect() as db:
        return {r[0][len('page:'):]: r[1] for r in db.execute('SELECT source_id,occurred_at FROM events WHERE account_id=? AND kind=? AND deleted=0',
                                                               (account_id, KIND)) if '!' in r[0]}


def word(source, drive, item_id):
    """(item, bytes) of a file, or None when it is gone or closed to the owner: Graph says 404 or 410 for the item
    (docs_gone), or 403 for the item while the owner's drive still answers (asked once, drive.get). When the drive
    refuses too, it is the whole connection: that error is raised, retried later with nothing moved on."""
    try:
        return source.fetch(drive, item_id)
    except source.helpers.SourceError as error:
        if error.category == 'docs_gone':
            return None
        if error.category != 'docs_not_connected' or error.status != 403:
            raise
    source.me()
    return None


def word_page(docs, account, file_id, item, data, at):
    """A file in the owner's own drive whose text is kept (is_word), as its event: a Word file with its headings, a
    PDF by its pages, a CSV by its rows. None for a PDF or text file with no text to keep (scanned, too large)."""
    text, blocks, form = docs.kept_text(item.get('name'), data)
    if form and not text.strip():
        return None
    return page(account, 'microsoft', file_id, item.get('name'), item.get('lastModifiedDateTime') or at, text,
                item.get('webUrl'), True, microsoft_people(item), blocks, form)


def is_word(docs, item):
    """A file of the owner's drive whose text is kept: a Word file, a PDF, a text, markdown or CSV file (docs.KEPT).
    OneDrive's delta tells when each of them is deleted or moved away, as for a Word file."""
    return 'deleted' not in item and 'folder' not in item and str(item.get('name') or '').lower().endswith(docs.KEPT)


def owner_drive(source):
    """The owner's drive id, asked of Graph once and only when an item comes without one (a deleted item may)."""
    found = {}

    def drive():
        if 'id' not in found:
            found['id'] = str(source.me().get('drive') or '')
        return found['id']
    return drive


def item_file(item, drive):
    """A drive item's file id (<drive>!<item>), exactly: its own drive, else the owner's (drive())."""
    own = str((item.get('parentReference') or {}).get('driveId') or '')
    return (own or drive()) + '!' + str(item['id'])


def microsoft_removed(source, items):
    """The file ids of the items OneDrive's delta says are deleted (or moved out of the owner's drive)."""
    drive = owner_drive(source)
    return {item_file(i, drive) for i in items if isinstance(i, dict) and i.get('id') and 'deleted' in i}


def microsoft_reconcile(docs, store, source, account, rec, waiting):
    """One step of listing the owner's drive again after its delta went stale (410): what changed while the old token
    went unread, found without skipping. `rec` holds the listing's next link, the kept files not listed yet (`unseen`,
    ids only) and when the live sync was last caught up (`since`). Up to RECONCILE_PAGES pages a run, fewer once
    `waiting` and what it queued reach QUEUE_KEEP. Returns (to read: [drive, item, True], removed file ids, the new
    token once the listing ends or None, the next `rec` or None when done). A kept Word file is queued when its listed
    edit is newer than the kept text, a new one when it changed since `since` (older ones are history's); a deleted one
    is removed, and so is every kept one the finished listing never showed."""
    kept, since = held(store, account['id']), stamp(rec.get('since'))
    unseen, link, drive = set(rec.get('unseen') or ()), rec.get('link'), owner_drive(source)
    queue, removed = [], set()
    for _ in range(RECONCILE_PAGES):
        if waiting + len(queue) >= QUEUE_KEEP:
            break
        try:
            found = source.call('drive.delta', {'token': link} if link else {})
        except source.helpers.SourceError as error:
            if error.status != 410 or not link:
                raise
            return [], set(), None, {'link': None, 'unseen': sorted(kept), 'since': rec.get('since')}  # listed again from the start
        for item in found.get('value') or []:
            if not isinstance(item, dict) or not item.get('id'):
                continue
            if 'deleted' in item:
                removed.add(item_file(item, drive))
            elif is_word(docs, item):
                own = str((item.get('parentReference') or {}).get('driveId') or '') or drive()
                file_id = own + '!' + str(item['id'])  # a business drive's id has a '!' itself: kept apart, never split
                unseen.discard(file_id)
                changed, had = stamp(item.get('lastModifiedDateTime')), stamp(kept.get(file_id))
                if changed and (changed > had if had else since and changed >= since):
                    queue.append([own, str(item['id']), True])
        nxt = found.get('@odata.nextLink')
        if not nxt:
            return queue, removed | unseen, docs.link_token(found.get('@odata.deltaLink') or '') or None, None
        link = docs.link_token(nxt)
    return queue, removed, None, {'link': link, 'unseen': sorted(unseen), 'since': rec.get('since')}


def history_microsoft(docs, source, account, state, upper, target, store, at):
    """The owner's whole OneDrive, listed once through a delta from the start (a page a step), and its Word files last
    changed in the walk's window read HISTORY_DOCS a step from the queue that listing fills (drive and item ids only).
    The step's state changes only once its reads are done: an error that passes keeps the link and the unread files."""
    queue, walk = list(state.get('queue') or []), target.isoformat()
    link, listed = state.get('link'), state.get('listed')
    if not queue and listed != walk:  # a deeper walk lists the drive again
        try:
            found = source.call('drive.delta', {'token': link} if link else {})
        except source.helpers.SourceError as error:
            if error.status != 410 or not link:
                raise
            state.update(link=None, queue=[])  # Microsoft no longer serves it: listed again from the start
            return [], False
        for item in found.get('value') or []:
            changed = stamp(item.get('lastModifiedDateTime')) if isinstance(item, dict) else None
            drive = str((item.get('parentReference') or {}).get('driveId') or '') if changed else ''
            new = not state.get('new_only') or str(item.get('name') or '').lower().endswith(NEW_KEPT)
            if drive and item.get('id') and 'file' in item and is_word(docs, item) and new and target <= changed < upper:
                queue.append([drive, str(item['id'])])
        nxt = found.get('@odata.nextLink')
        link, listed = (docs.link_token(nxt) if nxt else None), (None if nxt else walk)
    events = []
    for drive, item_id in queue[:HISTORY_DOCS]:
        try:
            got = word(source, drive, item_id)
        except source.helpers.SourceError as error:
            if error.status == 423 or error.category in SKIPPED:
                continue
            raise
        if got is None:
            if store is not None:
                purge(store, account, [drive + '!' + item_id], at)
            continue
        kept = word_page(docs, account, drive + '!' + item_id, got[0], got[1], at)
        events += [kept] if kept else []
    state.update(link=link, listed=listed, queue=queue[HISTORY_DOCS:])
    return events, listed == walk and not state['queue']
