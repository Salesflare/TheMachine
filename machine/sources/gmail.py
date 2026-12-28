"""Gmail as a source: its API client (Gmail), a message as an event (message_event, list_headers) and its sync
(sync_gmail). Moved out of assistant.py as is."""
import base64
import datetime as dt
import html
import json
import re
import time
import urllib.parse

from machine.meetings import bookings
from machine import bounce_reports
from machine.sources import doc_shared, google_api
from machine import reactions
from machine.config import LOG
from machine.sources.exclusions import email_subject_excluded
from machine.sources.rows import SKIPPED, Skips
from machine.sources import read_gaps
from machine.text import QUOTED_HISTORY_KEPT, _address, mail_people, message_body, mime_parts, trim_quoted_history
from machine.sources import ms_graph
from machine.sources.reading import MICROSOFT_SERVICES, SourceError, gog_read, transient
import timeutil
from timeutil import now
from machine.sources import linkedin_notice, verified_sender



def gmail_link(email, message):
    """A Gmail message's link, on a computer and on a phone alike: /mail/u/?authuser=<address>#all/<message>, the
    address encoded (it picks the account among the ones signed in) and the API's hex message id. The phone's Gmail
    app opens this form; the old mobile-site link (/mail/mu/mp/...#cv/...) ended in an unrelated msgid: search."""
    return 'https://mail.google.com/mail/u/?authuser=' + urllib.parse.quote(str(email)) + '#all/' + str(message)


class Gmail:
    def __init__(self, config, account):
        self.config, self.account = config, account

    def get(self, resource, params=None):
        methods = {'profile': 'gmail.users.getProfile', 'messages': 'gmail.users.messages.list',
                   'history': 'gmail.users.history.list'}
        method = methods.get(resource, 'gmail.users.threads.get' if resource.startswith('threads/') else 'gmail.users.messages.get')
        values = {'userId': 'me', **(params or {})}
        if resource.startswith(('messages/', 'threads/')):
            values['id'] = resource.split('/')[1]
        return gog_read(self.config, self.account, 'gmail', 'v1', method, values,
                        'https://www.googleapis.com/auth/gmail.readonly')

    def profile(self):
        profile = self.get('profile')
        if not google_api.same_mailbox(profile.get('emailAddress'), self.account['email']):
            raise google_api.mismatch(profile.get('emailAddress'), profile)
        if not profile.get('historyId'):
            raise SourceError('missing_history_id')
        return profile


def list_headers(headers):
    """What says a message went to a list: List-Unsubscribe (only that it is there, never its link or address), List-Id
    and Precedence; X-Original-From (or -Sender), who wrote a mail a list relayed; and Auto-Submitted (or X-Autoreply), that a program
    sent it; X-The-Machine, that The Machine's own mailer sent it (machine_notice). Lowercased header names, as
    message_event reads them."""
    found = {}
    if headers.get('list-unsubscribe', '').strip():
        found['list_unsubscribe'] = True
    if headers.get('list-id', '').strip():
        found['list_id'] = ' '.join(headers['list-id'].split())[:200]
    if headers.get('precedence', '').strip():
        found['precedence'] = headers['precedence'].strip().lower()[:20]
    original = (headers.get('x-original-from') or headers.get('x-original-sender') or '').strip()
    if original:
        found['original_from'] = ' '.join(original.split())[:300]  # who wrote it, when a list relayed it (a Google Group)
    # that a group or list relayed it, though it kept the writer's From or rewrote it to its own (mail_cleanup.relay_of)
    for key, header, size in (('google_group', 'x-google-group-id', 40), ('mailing_list', 'mailing-list', 200), ('mailman', 'x-mailman-version', 40)):
        if headers.get(header, '').strip():
            found[key] = ' '.join(headers[header].split())[:size]
    if any(headers.get(h, '').partition(';')[0].strip().lower() not in ('', 'no') for h in ('auto-submitted', 'x-autoreply', 'x-autorespond')):  # "no" may carry parameters
        found['auto_submitted'] = True  # an auto-reply or other mail a program sent (RFC 3834)
    if headers.get(NOTICE_HEADER, '').strip():
        found['machine_notice'] = True  # The Machine's own mailer sent it (machine_notice)
    return found


# The Machine's own purely informational mail to its owner: the morning digest and what still waits (notify.mail) and
# fix notices. The control plane's mailer sends it from NOTICE_DOMAIN and stamps NOTICE_HEADER on it, and only on it:
# billing, a trial ending, an invite or an account change come from the same address without it and may need a to-do.
NOTICE_HEADER = 'x-the-machine'
NOTICE_DOMAIN = 'themachine.computer'
MAIL_KINDS = frozenset({'gmail.message', 'ms_graph.message', 'outlook.message'})


def machine_notice(kind, metadata):
    """Informational mail The Machine itself sent the owner, known by its sender (an address at NOTICE_DOMAIN) together
    with its mailer's NOTICE_HEADER, never by its words. It tells the owner about what the dashboard already has: never
    read by the review (Store.commit_page marks it reviewed), so it costs no model turn and never shows in the last
    check's list. Both parts are needed: the header alone anyone can add, and the same address also sends mail that
    may need a to-do (billing, a trial ending, an invite), which has no header.
    A phone notification is one when the sync found it in the owner's chat with The Machine's own Telegram bot
    (android.own_bot_chat): the same notices, reflected by the phone."""
    if kind == 'android.notification' and isinstance(metadata, dict):
        return metadata.get('machine_notice') is True
    if kind not in MAIL_KINDS or not isinstance(metadata, dict):
        return False
    if set(metadata.get('labels') or ()) & {'SENT', 'DRAFT'} or metadata.get('from_me'):
        return False
    local, _, domain = _address(metadata.get('from')).rpartition('@')
    if not local or not (domain == NOTICE_DOMAIN or domain.endswith('.' + NOTICE_DOMAIN)):
        return False
    return bool(metadata.get('machine_notice'))


ATTACHMENTS_LISTED = 10  # names kept per message


def attachment_names(payload):
    """The files a message carries, by name and type only (never their bytes): the review can't open them, so this
    tells it a statement or invoice is in a file (AGENTS.md, "Bills to pay by hand") and a to-do's own run reads
    it. Pictures shown inline in the body (a logo, a signature) are left out."""
    found = []
    for part in mime_parts(payload):
        name = ' '.join(str(part.get('filename') or '').split())
        kind = str(part.get('mimeType') or '').lower()
        headers = {h.get('name', '').lower(): str(h.get('value', '')).lower() for h in part.get('headers', []) if isinstance(h, dict)}
        inline = headers.get('content-disposition', '').startswith('inline') or bool(headers.get('content-id'))
        if name and not (inline and kind.startswith('image/')) and len(found) < ATTACHMENTS_LISTED:
            found.append({'name': name[:120], 'type': kind[:80]})
    return found


def unreadable(payload):
    """Why a message with no text of its own has none to read: 'encrypted' or 'signed' (S/MIME, PGP: what it says is inside
    one sealed part) or 'winmail' (Outlook's winmail.dat); '' when it just is empty. Not looked for in messages attached to it."""
    def kinds():
        for part in mime_parts(payload, lambda p: not str(p.get('mimeType') or '').lower().startswith('message/')):
            kind = str(part.get('mimeType') or '').lower()
            if not kind.startswith('message/'):
                yield kind, next((str(h.get('value', '')).lower() for h in part.get('headers') or () if isinstance(h, dict)
                                  and str(h.get('name', '')).lower() == 'content-type'), '')

    for kind, header in kinds():
        if kind in ('application/pkcs7-mime', 'application/x-pkcs7-mime'):
            return 'signed' if re.search(r'smime-type\s*=\s*"?(?:signed|compressed)-', header) else 'encrypted'
        if kind in ('multipart/encrypted', 'application/pgp-encrypted'):
            return 'encrypted'
        if kind in ('application/ms-tnef', 'application/vnd.ms-tnef'):
            return 'winmail'
    return ''


REACTION_PART = 'text/vnd.google.email-reaction+json'  # Gmail's emoji reaction: {"emoji": "👍", "version": 1}


def email_reaction(payload):
    """The emoji of an emoji reaction mail (Gmail's, also as Outlook or IMAP read it: REACTION_PART, by its structure,
    never its words), or None. In-Reply-To says which message it reacts to (machine/reactions.py)."""
    def find(part, depth=0):
        if str(part.get('mimeType') or '').lower() == REACTION_PART:
            return part
        for child in part.get('parts') or () if depth < 8 else ():
            found = find(child, depth + 1) if isinstance(child, dict) else None
            if found:
                return found
        return None

    part = find(payload or {})
    data = str(((part or {}).get('body') or {}).get('data') or '')
    try:
        said = json.loads(base64.urlsafe_b64decode(data + '=' * (-len(data) % 4))) if data else None
    except ValueError:
        return None
    emoji = said.get('emoji') if isinstance(said, dict) else None
    return emoji if isinstance(emoji, str) and 0 < len(emoji.strip()) <= reactions.EMOJI else None


ZOOM_NOTES = re.compile(r'href=["\'](https://(?:[a-z0-9-]+\.)*zoom\.us/launch/hub\?[^"\'\s<>]+)["\']', re.I)


def zoom_notes_link(sender, htmls):
    """The link to a meeting's notes in Zoom that Zoom's notes mail carries (its View in Zoom): the owner's My Notes
    first, else the meeting summary. None for any other mail."""
    if _address(sender) != 'no-reply@zoom.us':
        return None
    found = {}
    for value in htmls:
        for link in ZOOM_NOTES.findall(value):
            link = html.unescape(link)
            found.setdefault(urllib.parse.parse_qs(urllib.parse.urlsplit(link).query).get('type', [''])[0], link)
    return found.get('my_notes') or found.get('summary')


def message_event(account, raw, config=None, *, filtered_bounces=False):
    headers = {h['name'].lower(): h.get('value', '')
               for h in raw.get('payload', {}).get('headers', [])}
    excluded_subject = email_subject_excluded(config or {}, headers.get('subject', ''))
    report = bounce_reports.read_report(raw.get('payload')) if filtered_bounces or not excluded_subject else None
    if excluded_subject and not (report and filtered_bounces and 'SENT' not in (raw.get('labelIds') or ())):
        return None
    bodies = {'text/plain': [], 'text/html': []}

    for part in mime_parts(raw.get('payload', {})):
        # Attachment bytes, credentials and raw protocol dumps are not retained.
        if not part.get('filename') and part.get('mimeType') in bodies:
            data = part.get('body', {}).get('data', '')
            if data:
                try:
                    bodies[part['mimeType']].append(base64.urlsafe_b64decode(data + '=' * (-len(data) % 4))
                                                   .decode('utf-8', errors='replace'))
                except ValueError:
                    raise SourceError('invalid_message_encoding') from None
    # Account-local literal exclusions, before selecting/truncating the body.
    # Check both MIME alternatives: a marker in HTML can be absent from plain text.
    terms = [term.casefold() for term in account.get('excluded_terms', []) if term]
    content = [raw.get('snippet', ''),
               *(h.get('value','') for h in raw.get('payload',{}).get('headers',[])),
               *bodies['text/plain'], *bodies['text/html']]
    if terms and report:
        content += [report.get('original_id') or '', *(r['address'] for r in report['recipients']),
                    *(r['status'] or '' for r in report['recipients'])]
    if any(term in html.unescape(value).casefold() for term in terms for value in content):
        return None
    if excluded_subject:
        return {'account_id': account['id'], 'source_id': raw['id'], 'kind': 'gmail.message', 'subject_filtered': True,
                'occurred_at': dt.datetime.fromtimestamp(int(raw['internalDate']) / 1000, dt.timezone.utc).isoformat(),
                'metadata': {'bounce': report, 'from': headers.get('from', ''), 'thread_id': raw.get('threadId')}}
    subject, people = headers.get('subject', ''), mail_people(headers)
    body, quoted = trim_quoted_history(message_body(raw.get('payload'), subject, people), subject, people)
    metadata = {key: headers.get(key, '') for key in ['from', 'to', 'cc', 'date', 'message-id', 'in-reply-to']}
    for key in ('reply-to', 'bcc', 'sender'):  # the viewer's Details: Bcc on sent mail, a Sender that isn't the From
        if headers.get(key):
            metadata[key] = headers[key]
    metadata.update(list_headers(headers))
    if unreadable(raw.get('payload')) in ('encrypted', 'signed') or any(
            k in headers for k in ('x-gm-cse', 'x-gm-confidential-mode', 'x-confidential-mode')):
        metadata['reaction_protected'] = True
    if verified_sender.verified(account, raw.get('payload', {}).get('headers')):
        metadata[verified_sender.KEY] = True
    if report:
        metadata['bounce'] = report
    # Sealed at rest with the rest of what a message says (not in message_seal.PLAIN_METADATA). Empty: it had none, so
    # the checks that close a to-do can say so; a message collected before has no list, and then nobody can tell.
    metadata['attachments'] = attachment_names(raw.get('payload'))
    chips = doc_shared.chips('\n'.join(bodies['text/html']))
    if chips:  # the documents it links by name (machine/sources/doc_shared.py): its text no longer says which words were the name
        metadata[doc_shared.DOCUMENTS] = chips
    booked = bookings.read(bodies['text/html'])
    if booked:  # a booking's structured data (flights, hotels, trains, cars): the trip notes are built from it (machine/knowledge/trip_notes.py)
        metadata['bookings'] = booked
    person = linkedin_notice.read(headers, bodies['text/html']) if metadata.get(verified_sender.KEY) else None
    if person:  # who one of LinkedIn's own mails is about, sealed with the rest: kept only with the flag on (machine/people/linkedin_mail.py)
        metadata[linkedin_notice.KEY] = person
    emoji = email_reaction(raw.get('payload'))
    if emoji:  # an emoji reaction: a badge on the mail it reacts to, never a mail of its own (machine/reactions.py)
        metadata[reactions.KEY] = reactions.mark(headers.get('in-reply-to'), emoji)
    notes = zoom_notes_link(headers.get('from', ''), bodies['text/html'])
    if notes:  # a Zoom notes mail's link to the notes: the meeting shows it when the mail has no summary in it (machine/meetings/meeting_mail.py)
        metadata['notes_url'] = notes
    metadata.update(thread_id=raw.get('threadId'), labels=sorted(raw.get('labelIds', [])),
                    source_url=raw.get('webLink') if account.get('service') in ('outlook', 'imap') else
                    gmail_link(account['email'], raw['id']),
                    truncated=len(body) > 40000, quoted_history_chars=quoted,
                    quoted_history_shortened=quoted > QUOTED_HISTORY_KEPT)
    sealed = '' if body.strip() else unreadable(raw.get('payload'))
    if sealed:
        metadata['unreadable'] = sealed
    return {'account_id': account['id'], 'source_id': raw['id'], 'kind': 'gmail.message',
            'occurred_at': dt.datetime.fromtimestamp(int(raw['internalDate']) / 1000, dt.timezone.utc).isoformat(),
            'title': headers.get('subject', '(no subject)')[:1000],
            'body': '' if sealed else (body or raw.get('snippet', ''))[:40000], 'metadata': metadata,
            'deleted': False}


ROUND_SECONDS = ms_graph.ROUND_SECONDS  # an Outlook mail round's time for Graph, its reads' retries included (ms_graph.budget)
FAILED_IN_A_ROW = 3  # messages whose reads failed one after another: Graph is down, the rest waits for the next round
SET_ASIDE_TRIES, SET_ASIDE_DAYS = 5, 7  # a new Gmail message Gmail keeps failing on: tried so often, then once a day for so long
WAITING_MAX = 100  # this many messages waiting: they are read before any new change is listed
READ_AT_MAX = 500
RECENT_MAX = 20  # new Outlook mail gets its own page, ahead of the changes
LATER = object()  # what Round.take gives for a message that waits for the next round


class Round:
    """One Outlook mail round against a Graph that fails part of its reads: for hours a mailbox can get a 5xx or no answer
    on about half of its requests, each served on another try. ms_graph retries every read a few times (budget); a message
    whose read still fails waits in the checkpoint ('waiting': since when, how often tried) and is read
    again next round, while the cursor moves on and what was read is kept. After FAILED_IN_A_ROW failed messages, or once
    the round's time is up, the rest waits too. A waiting message is never dropped: it waits until it reads or is gone
    (404), and its 'since' shows one that keeps failing. A round that got nothing from Graph fails as before (transient,
    so only reported when that keeps happening); one that listed or read anything is a success, partial or not.
    Gmail: a message it answers with a server error waits the same way. A try counts only in a round that read another
    message, so trouble at Gmail itself never uses them up: after SET_ASIDE_TRIES it is read again once a day, for
    SET_ASIDE_DAYS, then counted as skipped. A round where several failed and none was read is a failure, as before."""

    def __init__(self, state, microsoft):
        self.microsoft = microsoft
        waiting = state.get('waiting')
        self.waiting = {k: v for k, v in waiting.items() if isinstance(v, dict)} if isinstance(waiting, dict) else {}
        self.answered, self.failed, self.error, self.done, self.missed = 0, 0, None, set(), []

    def full(self):
        return len(self.waiting) >= WAITING_MAX

    def stopped(self):
        left = ms_graph.left()
        return self.failed >= FAILED_IN_A_ROW or (left is not None and left <= 0)

    def take(self, source_id, read):
        """read() for this message, or LATER when it waits for the next round."""
        if self.stopped():
            self.wait(source_id, tried=False)
            return LATER
        try:
            result = read()
        except SourceError as error:
            if not (transient(error) if self.microsoft else (error.status or 0) >= 500):
                raise
            self.failed, self.error = self.failed + 1, error
            self.missed.append(source_id)
            self.wait(source_id, tried=self.microsoft)
            return LATER
        self.failed = 0
        self.answered += 1
        self.done.add(source_id)
        self.waiting.pop(source_id, None)
        return result

    def due(self, source_id):
        return str(self.waiting[source_id].get('next') or '') <= now()

    def settle(self):
        """Gmail, at the round's end: the tries that count, and how many messages were given up."""
        given_up = 0
        for source_id in self.missed if self.answered and not self.microsoft else ():
            entry = self.waiting[source_id]
            entry['tries'] += 1
            if entry['tries'] >= SET_ASIDE_TRIES + SET_ASIDE_DAYS:
                del self.waiting[source_id]
                given_up += 1
            elif entry['tries'] >= SET_ASIDE_TRIES:
                entry['next'] = (dt.datetime.fromisoformat(now()) + dt.timedelta(days=1)).isoformat()
        return given_up

    def gone(self, source_id):
        """Graph answered that this message is no more (404): it is tombstoned and waits no longer."""
        self.answered += 1
        self.done.add(source_id)
        self.waiting.pop(source_id, None)

    def wait(self, source_id, tried):
        entry = self.waiting.get(source_id) or {'since': now(), 'tries': 0}
        self.waiting[source_id] = {**entry, 'tries': int(entry.get('tries') or 0) + int(tried)}
        self.done.add(source_id)


def outlook_copy(source, ref, row):
    """A kept, complete, non-draft message can take its new labels from the listing. None asks for a full read."""
    if not row or source.account.get('excluded_terms'):
        return None  # literal exclusions need the original MIME alternatives and headers
    meta, listed = json.loads(row['metadata']), ref['outlook']
    old_labels = meta.get('labels')
    if (not isinstance(meta.get('attachments'), list) or not isinstance(old_labels, list)
            or 'DRAFT' in old_labels or listed.get('isDraft') is not False
            or listed.get('conversationId') != meta.get('thread_id') or not isinstance(listed.get('isRead'), bool)
            or not listed.get('parentFolderId')
            or (not row['body'] and not meta.get('unreadable'))):
        return None  # drafts can change content or turn into sent mail; incomplete copies need their contents
    if email_subject_excluded(source.config, row['title']):
        return None
    fresh = source.get('messages/' + ref['id'], {'format': 'minimal', 'outlookListing': listed})
    return {'account_id': source.account['id'], 'source_id': ref['id'], 'kind': row['kind'],
            'occurred_at': row['occurred_at'], 'title': row['title'], 'body': row['body'],
            'metadata': {**meta, 'labels': sorted(fresh['labelIds']), 'source_url': fresh['webLink']}, 'deleted': False}


GONE_EVERY = 3600  # seconds between checks for mail deleted for good, in Outlook and IMAP (their changes don't say)
GONE_DAYS = 30  # how far back that check looks
GONE_ROWS = 2000  # kept messages it compares, newest first


def deleted_for_good(store, config, account, state):
    """Outlook and IMAP mail deleted for good at its source, as tombstones (events.tombstone): their changes list what
    is new or changed, never what was deleted, as Gmail's history does. At most once every GONE_EVERY seconds the
    messages kept from the last GONE_DAYS days are compared with the mailbox: one missing there and proven gone
    (ms_graph.gone, imap_mail.gone) is deleted here too (the sources guide, "Deleted at the source"). Moved to another
    folder or the trash is not deleted. Sets state['gone_checked_at']; a check that fails waits for the next one."""
    if (account.get('service') not in (*MICROSOFT_SERVICES, 'imap') or not account.get('email')
            or state.get('mode') != 'incremental'):  # a mailbox read in Gmail's shapes (sync_gmail), its changes followed
        return []
    clock = timeutil.clock()
    try:
        last = dt.datetime.fromisoformat(str(state.get('gone_checked_at')))
    except ValueError:
        last = None
    if last is not None and last.tzinfo and dt.timedelta(0) <= clock - last < dt.timedelta(seconds=GONE_EVERY):
        return []
    state['gone_checked_at'] = clock.isoformat()
    after = clock - dt.timedelta(days=GONE_DAYS)
    with store.connect() as db:
        rows = db.execute("SELECT source_id,occurred_at,metadata FROM events WHERE account_id=? AND kind='gmail.message' AND deleted=0 "
                          'AND occurred_at>=? ORDER BY occurred_at DESC LIMIT ?', (account['id'], after.isoformat(), GONE_ROWS)).fetchall()
    kept = []
    for row in rows:
        try:
            meta = json.loads(row['metadata'] or '{}')
        except ValueError:
            meta = {}
        kept.append({'id': row['source_id'], 'at': row['occurred_at'], 'message_id': (meta if isinstance(meta, dict) else {}).get('message-id') or ''})
    if not kept:
        return []
    try:
        found = gog_read(config, account, 'gmail', 'v1', ms_graph.GONE_METHOD, {'messages': kept, 'after': after.isoformat()},
                         'https://www.googleapis.com/auth/gmail.readonly').get('gone') or []
    except SourceError as error:
        LOG.info('mail deletion check skipped for %s: %s', account.get('service'), error)
        return []
    return [e for e in (store.tombstone(account['id'], source_id) for source_id in found[:GONE_ROWS]) if e]


# Mail a live read brings in long after it happened is history, never a signal (Store.commit_page `late`): a mailbox's
# change listing also lists old messages that were only moved, archived or labeled (Outlook by lastModifiedDateTime,
# where a moved message gets a new id; Gmail by labelsAdded). A mailbox archive run once brought in tens of thousands of
# messages from years back, and the review made to-dos from them for days.
LATE_DAYS = 30  # the live window: past the first import's days and a mailbox read again after weeks away


def late_line(config, at):
    """The moment before which mail a live read brings in at `at` is late: LATE_DAYS before, or the first import's own
    days (bootstrap_days) when longer."""
    days = max(LATE_DAYS, int((config or {}).get('bootstrap_days') or 0))
    return dt.datetime.fromisoformat(str(at).replace('Z', '+00:00')) - dt.timedelta(days=days)


def past(events, config, at):
    """These events, those from before late_line marked `late`: for a stretch read long after it happened, any source."""
    line = late_line(config, at)
    return [{**e, 'late': True} if _before(e['occurred_at'], line) else e for e in events]


def _before(occurred_at, line):
    try:
        found = dt.datetime.fromisoformat(str(occurred_at).replace('Z', '+00:00'))
    except ValueError:
        return False
    return (found if found.tzinfo else found.replace(tzinfo=dt.timezone.utc)) < line


def late(events, config):
    """The page's messages that happened before late_line, marked `late` (kept as history, reviewed, never a to-do)."""
    line = late_line(config, now())
    return [{**e, 'late': True} if e.get('kind') == 'gmail.message' and not e.get('deleted') and e.get('occurred_at')
            and _before(e['occurred_at'], line) else e for e in events]


def sync_gmail(store, config, account):
    microsoft = account.get('service') in MICROSOFT_SERVICES and bool(account.get('email'))
    if not microsoft:
        return _sync_mail(store, config, account, False)
    with ms_graph.budget(ROUND_SECONDS):
        return _sync_mail(store, config, account, True)


def _sync_mail(store, config, account, microsoft):
    source = Gmail(config, account)
    if microsoft:  # the address /me gave this connection before a restart, while it holds (ms_graph.IDENTITY_SECONDS)
        ms_graph.restore_identity(config, account, (store.checkpoint(account['id']) or {}).get('identity'))
    profile = source.profile()  # Fail closed on account routing before every batch.
    state = store.checkpoint(account['id']) or {}
    checked = ms_graph.checked_identity(config, account) if microsoft else None
    excluded, skipped = set(), Skips('invalid_message')  # a message it can't take is counted, never holding up the page
    if not state:
        state = {'mode': 'bootstrap', 'base_history': str(profile['historyId']),
                 'after': int(time.time()) - config.get('bootstrap_days', 7) * 86400}
        store.commit_page(account['id'], state, [], record_sync=False)
    turn, events, listed, more = Round(state, microsoft), [], False, False
    recent_modified = {}

    def read(source_id):
        return lambda: skipped.take(lambda raw: message_event(account, raw, config, filtered_bounces=True),
                                    source.get('messages/' + source_id, {'format': 'full'}))

    def listing(resource, params):
        """The page of messages or changes, or None when this round reads only what waits (Outlook: Graph failed it)."""
        if turn.full():
            return None
        try:
            return source.get(resource, params)
        except SourceError as error:
            if not turn.microsoft or not transient(error):
                raise
            turn.error = error
            return None

    def take(source_id, load):
        try:
            event = turn.take(source_id, load)
        except SourceError as error:
            if error.status != 404:
                raise
            turn.gone(source_id)
            event = store.tombstone(account['id'], source_id)
        if event is None:
            excluded.add(source_id)
        elif event is not SKIPPED and event is not LATER:
            events.append(event)

    def outlook_page(resource, params, read_at):
        nonlocal listed, more
        page = listing(resource, params)
        if page is None:
            return None, read_at
        listed, more = True, more or page['more']
        # An inclusive time cursor repeats its boundary. Only IDs at that time count. An ID in the retry
        # queue is also accounted for: the queue and both checkpoints commit with the rows they took.
        seen = set(read_at.get('ids') or [])
        refs = []
        for ref in page['messages']:
            source_id, modified = ref['id'], ref['outlook'].get('lastModifiedDateTime')
            if ref['stamp'] == read_at.get('stamp') and source_id in seen:
                continue
            if source_id in turn.done and (source_id in turn.waiting or recent_modified.get(source_id) == modified):
                continue  # the received pass took this change, or the retry will read it
            refs.append(ref)
            if resource == 'messages':
                recent_modified[source_id] = modified
        if refs:
            with store.connect() as db:
                kept = {r['source_id']: r for r in db.execute(
                    'SELECT source_id,kind,occurred_at,title,body,metadata FROM events WHERE account_id=? '
                    "AND +kind='gmail.message' AND deleted=0 AND source_id IN (SELECT value FROM json_each(?))",
                    (account['id'], json.dumps([r['id'] for r in refs])))}
            for ref in refs:
                source_id = ref['id']
                take(source_id, lambda: outlook_copy(source, ref, kept.get(source_id)) or read(source_id)())
        cursor = page['cursor']
        ids = (read_at.get('ids') or []) if cursor == read_at.get('stamp') else []
        boundary = dict.fromkeys([*ids, *(r['id'] for r in page['messages'] if r['stamp'] == cursor)])
        return page, {'stamp': cursor, 'ids': list(boundary)[:READ_AT_MAX]}

    def resync():
        # An expired Gmail cursor or a cursor from another mail provider: replay the retained window,
        # never infer deletions from a partial mailbox scan. After longer than that window without a good read, the mail
        # from before it is read behind it (read_gaps).
        read_gaps.outage(store, config, account['id'], timeutil.clock())
        after = max(int(state['after']), int(time.time()) - config.get('bootstrap_days', 7) * 86400)
        store.commit_page(account['id'], {'mode': 'resync', 'base_history': str(profile['historyId']),
                                          'after': after, 'resync_reason': 'expired_history',
                                          **({'waiting': turn.waiting} if turn.waiting else {})}, late(events, config),
                          record_sync=False, excluded_source_ids=excluded)
        return {'mode': 'resync', 'events': len(events)}

    if state['mode'] in ['bootstrap', 'resync']:
        params = {'q': 'after:' + str(state['after']), 'maxResults': 40}
        if state.get('page_token'):
            params['pageToken'] = state['page_token']
        try:
            page = listing('messages', params)
        except SourceError as error:
            if error.status == 400 and state.get('page_token'):
                state.pop('page_token')
                store.commit_page(account['id'], state, [], record_sync=False)
            raise
        next_state = dict(state)
        if page is not None:
            listed = True
            for ref in page.get('messages', []):
                if ref['id'] in turn.done:
                    continue
                event = turn.take(ref['id'], read(ref['id']))
                if event is SKIPPED or event is LATER: continue
                if event is None:
                    excluded.add(ref['id'])
                else:
                    events.append(event)
            next_state = {**state, 'page_token': page['nextPageToken']} if page.get('nextPageToken') else {
                'mode': 'incremental', 'history_id': state['base_history'], 'after': state['after'],
                'resync_reason': state.get('resync_reason')}
            if state['mode'] == 'bootstrap' and not page.get('nextPageToken'):
                next_state['backfilled_at'] = now()  # the mailbox's first import is in: its first review starts now (App.mail_backfill)
    elif microsoft:
        next_state = dict(state)
        next_state.pop('page_token', None)  # an old Outlook change listing's moving offset is not a cursor
        recent = state.get('outlook_recent') or {'stamp': profile['historyId']}
        page, boundary = outlook_page('messages', {'q': 'after:' + recent['stamp'], 'maxResults': RECENT_MAX,
                                                   'outlookRecent': True, 'outlookTie': recent.get('tie')}, recent)
        if page is not None:
            next_state['outlook_recent'] = {**boundary, 'tie': page['tie']}
            if not turn.stopped():
                try:
                    page, boundary = outlook_page('history', {'startHistoryId': state['history_id'], 'maxResults': 100,
                                                               'outlookTie': state.get('outlook_history_tie')},
                                                  state.get('read_at') or {})
                except SourceError as error:
                    if error.status == 404:
                        return resync()
                    raise
                if page is not None:
                    next_state.update(history_id=page['cursor'], outlook_history_tie=page['tie'], read_at=boundary)
    else:
        params = {'startHistoryId': state['history_id'], 'maxResults': 100}
        if state.get('page_token'):
            params['pageToken'] = state['page_token']
        try:
            page = listing('history', params)
        except SourceError as error:
            if error.status == 404:
                return resync()
            raise
        next_state = dict(state)
        if page is not None:
            listed = True
            changes = {}
            for record in page.get('history', []):
                for kind in ['messagesAdded', 'labelsAdded', 'labelsRemoved', 'messagesDeleted']:
                    for item in record.get(kind, []):
                        changes[item['message']['id']] = kind
            for source_id, kind in changes.items():
                if kind == 'messagesDeleted':
                    event = store.tombstone(account['id'], source_id)
                    if event:
                        events.append(event)
                else:
                    take(source_id, read(source_id))
            next_state = {**state, 'page_token': page['nextPageToken']} if page.get('nextPageToken') else {
                **state, 'history_id': str(page.get('historyId', profile['historyId']))}
            if not page.get('nextPageToken'):
                next_state.pop('page_token', None)
    waiting = sorted((k for k in turn.waiting if k not in turn.done and turn.due(k)), key=lambda k: int(turn.waiting[k].get('tries') or 0))
    for source_id in waiting[:WAITING_MAX]:  # the least tried first
        take(source_id, read(source_id))
    skipped.check()
    if given_up := turn.settle():
        skipped['failed_message'] += given_up
    skipped.note(next_state)
    next_state.pop('identity', None)
    if checked:
        next_state['identity'] = checked
    if turn.waiting:
        next_state['waiting'] = turn.waiting
    else:
        next_state.pop('waiting', None)
    nothing = not (listed or turn.answered) if microsoft else len(turn.missed) > 1 and not turn.answered
    if turn.error and nothing:  # nothing read this round: a failure, keeping what waits
        store.commit_page(account['id'], next_state, late(events, config), record_sync=False, excluded_source_ids=excluded)
        raise turn.error
    if not (microsoft and (turn.error or turn.stopped())):  # a round Graph failed or that used its time: the next one checks
        taken = {e['source_id'] for e in events}
        events += [e for e in deleted_for_good(store, config, account, next_state) if e['source_id'] not in taken]
    # Gmail reads every minute (machine/app/sync.py gmail_pace): an empty read only moves last_success, no Recent syncs row
    store.commit_page(account['id'], next_state, late(events, config), excluded_source_ids=excluded, empty_receipt=microsoft)
    result = {'mode': next_state['mode'], 'events': len(events), 'filtered': len(excluded), 'skipped': sum(skipped.values())}
    if turn.waiting:
        result['waiting'] = len(turn.waiting)
        result['waiting_since'] = min(str(v.get('since') or '') for v in turn.waiting.values())
    if more or (turn.error and turn.answered):
        result['more'] = True  # there is another page, or Graph answered despite leaving some messages for later
    return result
