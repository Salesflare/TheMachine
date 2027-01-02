"""Zoom meeting notes: the AI Companion summary of each meeting the owner hosted, and its transcript when Zoom has one.
Read only: GET requests to api.zoom.us, nothing is ever written to Zoom. The matching calendar meeting shows the summary
in its Notes and the transcript in its Transcript, marked From Zoom, next to anything the owner added there, never over
it (machine/meetings/meeting_notes.py).

The sign-in is the owner's own (user-level OAuth, a Zoom Marketplace general app), never an account-wide
Server-to-Server app: it reads one person's meetings, not their whole company's. The app and its secret live with a token
broker (a hosting control plane, like the Google and Microsoft ones); the refresh token lives on this Machine only,
sealed in machine/sources/mail_grants.py, and is sent along to the broker for each short-lived access token. Zoom rotates it on every
refresh: the broker passes the new one back and it is kept here.

    "zoom_broker": {"url": "https://app.example.com/api/zoom/token"},
    "credentials": {"zoom-broker": "~/.local/share/personal-assistant/google-broker"}

The broker answers POST {"email", "refresh_token"} with {"access_token", "expires_in", "scopes", "refresh_token"}.

An existing Maton Zoom connection keeps reading with its saved credential:
    {"id": "zoom", "service": "zoom", "transport": "maton", "boundary": "work:Acme",
     "credential": "maton-zoom", "credential_variable": "MATON_ZOOM_KEY", "poll_seconds": 900}
Maton does not grant the summaries list or past-meeting instances, so past meetings are listed and each one's latest
instance is read (GET /past_meetings/{id}). Transcripts are not read: their download link is on zoom.us, which never
gets the Maton key. The Maton key only ever goes to api.maton.ai.

Scopes (granular, user level): user:read:user, meeting:read:list_summaries, meeting:read:summary,
meeting:read:list_meetings, meeting:read:list_past_instances, cloud_recording:read:meeting_transcript; and for the
owner's own My Notes, when granted: my_notes:read:note, my_notes:read:content (sync_my_notes). A meeting someone else
hosts has no summary this sign-in may read: the owner's My Notes of it are in their own account.

Each run lists the summaries made since the last one (an overlap window; the first run reads bootstrap_days back) and
reads each new or edited one. When the summaries list is not open to this sign-in, past meetings and their instances
are listed instead: Zoom's previous meetings, plus the recurring meetings and the personal meeting room, which that
list leaves out. Summaries exist only for meetings with AI Companion on, on a paid plan, not end-to-end encrypted.
"""
import datetime as dt
import hashlib
import http.client
import json
import re
import threading
import time
import urllib.error
import urllib.parse
import urllib.request

KINDS = {'zoom.summary': 'Zoom notes', 'zoom.transcript': 'Zoom transcript'}
# How each kind reads in the message viewer (email, chat, notification or card) and the app its link opens in
# (machine/store/message_view.py; docs/adding-a-source.md, "How a message reads")
VIEWS = {'zoom.summary': 'card', 'zoom.transcript': 'card'}
APP = 'Zoom'
SETUP = {
    'label': 'Zoom',
    'account': {'id': 'zoom', 'service': 'zoom', 'transport': 'broker', 'boundary': 'work', 'poll_seconds': 900},
    'what': 'Meeting summaries and transcripts from Zoom.',
    'note': 'Zoom is connected with Connect Zoom on your setup page, which signs in with your own Zoom account. '
            'It needs a Zoom sign-in broker (zoom_broker in config.json).',
    'ask': [('email', 'Your Zoom sign-in address')],
    'broker': True,  # signed in at the hosting control plane, not here
    'hints': {'zoom_signin_expired': 'Zoom asks you to connect again', 'zoom_broker_not_configured': 'Zoom needs a sign-in broker',
              'zoom_http:HTTP_403': 'Zoom refused: AI Companion summaries need a paid plan, and the app needs its read scopes'}}
API = 'https://api.zoom.us/v2'
MATON_API = 'https://api.maton.ai/zoom/v2'
PAGE = 300
OVERLAP_HOURS = 24  # a summary is made, or edited, a while after its meeting: reread a day back each time
MAX_MEETINGS = 60  # per run, at most this many summaries are read (the rest next run)
ONE_OFF, RECURRING, PERSONAL_ROOM = (1, 2), (3, 8), 4  # Zoom's meeting types: instant and scheduled; recurring; the personal room
MAX_ROOMS = 40  # recurring meetings and the personal room the fallback looks at per run: one or two GETs each
SCHEDULED_PAGES = 5  # pages of scheduled meetings the fallback reads for the recurring ones
# A meeting Zoom answered with an error (5xx) on FAIL_LIMIT tries in a row, at least FAIL_SPACING_MINUTES apart, is left
# alone FAIL_REST_HOURS, then tried again from where its own reading stopped
FAIL_LIMIT, FAIL_SPACING_MINUTES, FAIL_REST_HOURS = 3, 10, 24
FAIL_RESTS_HOLD = 3  # from its third rest on, a meeting that keeps failing no longer holds up the one-time look-back
FAIL_LOOKBACK_DAYS = 30  # how far back a meeting back from failing is read, at most (or bootstrap_days, when longer)
FAILING_KEEP = 100
TRANSCRIPT_BYTES = 2_000_000
TRANSCRIPT_CHARS = 400_000  # a long meeting's whole transcript: the meeting's Transcript (machine/meetings/meeting_notes.py)
SEEN_KEEP = 500
# The owner's own My Notes (also of meetings someone else hosted): the list scope and the content scope, each under its
# granular or its classic name
MY_NOTES_SCOPES = (('my_notes:read:note', 'my_notes:read'), ('my_notes:read:content', 'my_notes_content:read'))
NOTES_MEETINGS = 30  # calendar meetings a run asks My Notes for, newest first
NOTE_EARLY, NOTE_LATE = dt.timedelta(hours=1), dt.timedelta(hours=12)  # a note made this near a meeting is of that meeting
_tokens = {}  # the last of each: which sign-in kept here it is from (mail_grants.mark), so one from before a new sign-in no longer counts
_lock = threading.Lock()


def forget_token(email):
    """Drop the access token kept for this address (a Disconnect). Under _lock, so a refresh already asking (it holds
    the lock until it keeps its answer) finishes first and its token goes too, never kept after this."""
    with _lock:
        _tokens.pop(str(email or '').strip().lower(), None)


def broker_token(config, account, helpers, fresh=False):
    """A short-lived access token through the broker, sending the sign-in kept here and keeping the rotated one."""
    from machine.sources import mail_grants
    email = str(account.get('email') or '').strip().lower()
    if not email:
        raise helpers.SourceError('zoom_no_email')
    with _lock:
        hit, sign = _tokens.get(email), mail_grants.mark(config, 'zoom', email)
        if hit and not fresh and sign in (None, hit[-1]) and hit[1] > time.monotonic():
            return hit[0]
        url = (config.get('zoom_broker') or {}).get('url')
        if not url or not str(url).startswith('https://'):
            raise helpers.SourceError('zoom_broker_not_configured')
        try:
            kept = mail_grants.get(config, 'zoom', email)
        except mail_grants.GrantError:
            raise helpers.SourceError('zoom_signin_unreadable') from None
        if not kept:
            raise helpers.SourceError('zoom_signin_expired')
        try:
            secret = helpers.credential(config, 'zoom-broker')
        except Exception:
            raise helpers.SourceError('zoom_broker_credential') from None
        request = urllib.request.Request(url, method='POST', data=json.dumps({'email': email, 'refresh_token': kept}).encode(),
                                         headers={'Authorization': 'Bearer ' + secret.strip(), 'Content-Type': 'application/json',
                                                  'Accept': 'application/json'})
        try:
            with urllib.request.urlopen(request, timeout=30) as response:
                answer = json.loads(response.read(200_000))
        except urllib.error.HTTPError as error:
            retry = error.headers.get('Retry-After', '') if error.headers else ''
            error.close()
            if error.code in (401, 404):
                raise helpers.SourceError('zoom_signin_expired', error.code) from None
            raise helpers.SourceError('zoom_broker', error.code, retry_after=int(retry) if retry.isdigit() else None) from None
        except (urllib.error.URLError, TimeoutError, OSError, ValueError, http.client.HTTPException):
            raise helpers.SourceError('zoom_broker_unreachable') from None
        access = answer.get('access_token') if isinstance(answer, dict) else None
        if not isinstance(access, str) or not access:
            raise helpers.SourceError('zoom_broker')
        rotated = answer.get('refresh_token')
        if isinstance(rotated, str) and rotated and rotated != kept:
            mail_grants.rotate(config, 'zoom', email, kept, rotated)
        scopes = answer.get('scopes')
        _tokens[email] = (access, time.monotonic() + max(0, int(answer.get('expires_in') or 0) - 120),
                          frozenset(str(s) for s in scopes) if isinstance(scopes, list) else frozenset(), sign)
        return access


def granted(config, account, helpers, wanted):
    """Whether the sign-in was granted one of these scopes, as the broker said with its last token."""
    broker_token(config, account, helpers)
    hit = _tokens.get(str(account.get('email') or '').strip().lower())
    return bool(hit and hit[2] & set(wanted))


def maton_key(config, account, helpers):
    """The Maton key for this account: the credential file, or one VARIABLE=value line of it."""
    try:
        secret = helpers.credential(config, account['credential'])
    except Exception:
        raise helpers.SourceError('zoom_credential_unavailable') from None
    variable = account.get('credential_variable')
    if variable:
        found = re.findall(r'^' + re.escape(variable) + r'=(.*)$', secret, re.M)
        if len(found) != 1:
            raise helpers.SourceError('zoom_credential_unavailable')
        secret = found[0]
    return secret.strip()


def retry_later(error):
    """A rate limit or a Zoom outage: the run fails and the next one tries again, never passing the meeting by."""
    status = getattr(error, 'status', None) or 0
    return status == 429 or status >= 500


class Redirects(urllib.request.HTTPRedirectHandler):
    """Zoom sends a download on to where the file is. The sign-in goes along on Zoom's own hosts only."""
    def redirect_request(self, req, fp, code, msg, headers, newurl):
        found = super().redirect_request(req, fp, code, msg, headers, newurl)
        if found is not None and not zoom_host(newurl):
            found.remove_header('Authorization')
        return found


def zoom_host(url):
    host = urllib.parse.urlsplit(url)
    return host.scheme == 'https' and (host.hostname == 'zoom.us' or str(host.hostname).endswith('.zoom.us'))


def fetch(request, timeout=30):
    return urllib.request.build_opener(Redirects()).open(request, timeout=timeout)


class Source:
    def __init__(self, config, account, helpers):
        self.config, self.account, self.helpers = config, account, helpers
        self.maton = account.get('transport') == 'maton'

    def get(self, path, params=None, raw=False, url=None, limit=10_000_000):
        """One GET to Zoom's API (or a transcript's download link on zoom.us). Never any other method or host."""
        if self.maton and url:
            raise self.helpers.SourceError('zoom_unexpected_host')  # the Maton key only ever goes to Maton
        target = url or (MATON_API if self.maton else API) + path + ('?' + urllib.parse.urlencode(params) if params else '')
        host = urllib.parse.urlsplit(target)
        if self.maton:
            if host.scheme != 'https' or host.hostname != 'api.maton.ai':
                raise self.helpers.SourceError('zoom_unexpected_host')
        elif not zoom_host(target):
            raise self.helpers.SourceError('zoom_unexpected_host')
        for attempt in (0, 1):
            token = maton_key(self.config, self.account, self.helpers) if self.maton else broker_token(self.config, self.account, self.helpers, fresh=bool(attempt))
            headers = {'Authorization': 'Bearer ' + token, 'Accept': '*/*' if raw else 'application/json', 'User-Agent': 'TheMachine/1'}
            if self.maton and self.account.get('connection_id'):
                headers['Maton-Connection'] = self.account['connection_id']
            request = urllib.request.Request(target, method='GET', headers=headers)
            try:
                with (fetch if url else urllib.request.urlopen)(request, timeout=30) as response:
                    body = response.read(limit + 1)
                if len(body) > limit:
                    raise self.helpers.SourceError('zoom_response_too_large')
                return body if raw else json.loads(body or b'{}')
            except urllib.error.HTTPError as error:
                retry = error.headers.get('Retry-After', '') if error.headers else ''
                error.close()
                if error.code == 401 and not attempt and not self.maton:
                    continue  # the access token expired early: one fresh one
                delay = min(3600, max(1, int(retry))) if retry.isdigit() else (60 if error.code == 429 else None)
                raise self.helpers.SourceError('zoom_http', error.code, retry_after=delay) from None
            except (urllib.error.URLError, TimeoutError, OSError, http.client.HTTPException):
                raise self.helpers.SourceError('zoom_network') from None
            except (ValueError, UnicodeError):
                raise self.helpers.SourceError('zoom_invalid_json') from None
        raise self.helpers.SourceError('zoom_http', 401)

    def me(self):
        found = self.get('/users/me')
        if not isinstance(found, dict) or not found.get('id'):
            raise self.helpers.SourceError('zoom_invalid_user')
        return found

    def listed(self, start, end):
        """(uuid, last modified) of the summaries made in the window, newest first, or None when this sign-in may not
        list them (the fallback then lists past meetings)."""
        found, token = [], ''
        for _ in range(10):
            params = {'from': zulu(start), 'to': zulu(end), 'page_size': PAGE}
            if token:
                params['next_page_token'] = token
            try:
                page = self.get('/meetings/meeting_summaries', params)
            except self.helpers.SourceError as error:
                if error.status in (400, 403, 404) and not found:
                    return None
                raise
            for item in page.get('summaries') or []:
                if isinstance(item, dict) and isinstance(item.get('meeting_uuid'), str):
                    found.append((item['meeting_uuid'], str(item.get('summary_last_modified_time') or item.get('summary_created_time') or '')))
            token = page.get('next_page_token') or ''
            if not token:
                break
        return found

    def _listing(self, path, params=None):
        """One list the fallback reads, or None when this sign-in may not read it."""
        try:
            return self.get(path, params)
        except self.helpers.SourceError as error:
            if error.status in (400, 403, 404):
                return None
            raise

    def meetings(self, cursor=0):
        """The owner's meetings whose past instances the fallback reads: Zoom's previous meetings, then the owner's
        personal meeting room and recurring meetings, which that list leaves out (a call in the owner's own room, a
        weekly team meeting). At most MAX_ROOMS of those a run: the room always, the recurring ones in turns from
        `cursor`. Returns (previous meetings, this run's rooms, how many recurring ones there are)."""
        found = [m for m in (self.get('/users/me/meetings', {'type': 'previous_meetings', 'page_size': PAGE}).get('meetings') or [])
                 if isinstance(m, dict) and m.get('id')]
        ids = {str(m['id']) for m in found}
        rooms, recurring, token = [], [], ''
        pmi = (self._listing('/users/me') or {}).get('pmi')
        if pmi and str(pmi) not in ids:
            rooms.append({'id': pmi, 'type': PERSONAL_ROOM})
            ids.add(str(pmi))
        for _ in range(SCHEDULED_PAGES):
            page = self._listing('/users/me/meetings', {'type': 'scheduled', 'page_size': PAGE, **({'next_page_token': token} if token else {})}) or {}
            for m in page.get('meetings') or []:
                if isinstance(m, dict) and m.get('id') and m.get('type') in RECURRING and str(m['id']) not in ids:
                    recurring.append(m)
                    ids.add(str(m['id']))
            token = page.get('next_page_token') or ''
            if not token:
                break
        cursor = cursor if isinstance(cursor, int) and 0 <= cursor < len(recurring) else 0
        rooms += (recurring[cursor:] + recurring[:cursor])[:max(0, MAX_ROOMS - len(rooms))]
        return found, rooms, len(recurring)

    def past(self, start, end, cursor=0, seen=(), failing=None, oldest=None):
        """The fallback: instances of the owner's past meetings in the window not read yet (`seen`), each a (uuid, '')
        to try, the personal room and this run's recurring meetings first. Sets self.rooms_next: (where the next run's
        turn of recurring meetings starts, whether every one has had a turn and been read), and self.cut when it
        stopped before the last meeting: at MAX_MEETINGS, or at a rate limit (self.limited, for sync to back off on;
        it counts against no meeting). A meeting Zoom answers with an error is passed and goes last on the next runs
        (self.failing: meeting id -> [errors in a row, when, where its window started]); after FAIL_LIMIT in a row it
        rests FAIL_REST_HOURS. Once it answers, its window reaches back to where it started, so nothing is lost: at most
        FAIL_LOOKBACK_DAYS, or to `oldest` (a first run's look-back) when that is further. From its FAIL_RESTS_HOLD-th
        rest on it no longer holds up the turn, so a meeting broken for good doesn't keep the look-back on forever."""
        previous, rooms, total = self.meetings(cursor)
        found, self.cut, self.limited = [], False, None
        self.failing = {k: (v + [None])[:3] for k, v in (failing or {}).items() if isinstance(v, list) and len(v) in (2, 3)}
        cursor = cursor if isinstance(cursor, int) and 0 <= cursor < total else 0
        turn = [m for m in rooms if m.get('type') in RECURRING]
        visited, held = 0, False
        resting = {k for k, (n, at, _) in self.failing.items()
                   if n >= FAIL_LIMIT and stamp(at) and end - stamp(at) < dt.timedelta(hours=FAIL_REST_HOURS)}
        floor = min(oldest or end, end - dt.timedelta(days=FAIL_LOOKBACK_DAYS))
        holds = lambda n: n < FAIL_LIMIT + FAIL_RESTS_HOLD - 1  # errors in a row at its third rest: FAIL_LIMIT + 2
        order = sorted(rooms + previous, key=lambda m: str(m['id']) in self.failing)  # stable: ones that failed before last
        for meeting in order:
            key = str(meeting['id'])
            if meeting.get('type') in RECURRING and meeting in turn:
                visited += 1
            if key in resting:
                held = held or holds(self.failing[key][0])  # not read: its turn isn't done
                continue
            # never short of this run's own window (a long gap): the cap only bounds how far before it a failing one reaches
            begin = min(start, max(floor, stamp(self.failing[key][2]) or start)) if key in self.failing else start
            began = stamp(meeting.get('start_time'))
            # A one-off's start is its only one; a recurring meeting's is its first or next, so it says nothing here
            if began and meeting.get('type') in ONE_OFF and (began > end or began < begin - dt.timedelta(days=1)):
                continue  # a one-off meeting from before the window, or still to come: nothing new there
            try:
                instances = self.instances(meeting)
            except self.helpers.SourceError as error:
                if not retry_later(error):
                    raise
                if error.status == 429:  # the whole sign-in is slowed down: stop here, read what was found, back off
                    self.limited, self.cut = error, True
                    break
                n, at, since = self.failing.pop(key, [0, None, None])
                spaced = not stamp(at) or end - stamp(at) >= dt.timedelta(minutes=FAIL_SPACING_MINUTES)
                self.failing[key] = [n + 1, end.isoformat(), since or begin.isoformat()] if spaced else [n, at, since or begin.isoformat()]
                held = held or holds(self.failing[key][0])
                continue
            self.failing.pop(key, None)
            if instances is None:
                continue
            for item in instances.get('meetings') or []:
                at = stamp((item or {}).get('start_time'))
                if (at and begin <= at <= end and isinstance(item.get('uuid'), str) and (item['uuid'], '') not in found
                        and source_id('summary', item['uuid']) not in seen):
                    found.append((item['uuid'], ''))
            if len(found) >= MAX_MEETINGS:
                self.cut = any(str(m['id']) not in resting for m in order[order.index(meeting) + 1:])
                break
        # the most recent failures are kept (a checkpoint is saved with its keys sorted: their order says nothing)
        self.failing = dict(sorted(self.failing.items(), key=lambda item: str(item[1][1] or ''))[-FAILING_KEEP:])
        self.rooms_next = ((cursor + visited) % total if total else 0, cursor + visited >= total and not held)
        return found

    def instances(self, meeting):
        """A meeting's past instances ({'meetings': [...]}), or None when it has none this sign-in may read. A rate
        limit or an outage is raised (retry_later)."""
        try:
            return self.get(f"/past_meetings/{int(meeting['id'])}/instances")
        except (ValueError, TypeError):
            return None
        except self.helpers.SourceError as error:
            if retry_later(error):
                raise
            if error.status not in (400, 403):
                return None
        try:  # the instances list is not granted to this sign-in: the meeting's latest instance
            latest = self.get(f"/past_meetings/{int(meeting['id'])}")
        except self.helpers.SourceError as error:
            if retry_later(error):
                raise
            return None
        return {'meetings': [latest] if isinstance(latest, dict) else []}

    def summary(self, uuid):
        try:
            return self.get(f'/meetings/{meeting_path(uuid)}/meeting_summary')
        except self.helpers.SourceError as error:
            if error.status in (400, 404):
                return None  # no summary for this meeting (AI Companion was off, or it is not ready yet)
            raise

    def my_notes(self, meeting_id):
        """The owner's own My Notes for a Zoom meeting ID (also one someone else hosted): [{note_id, note_name,
        created_time, modified_time}]."""
        try:
            page = self.get('/my_notes/notes', {'meeting_id': meeting_id})
        except self.helpers.SourceError as error:
            if error.status in (400, 403, 404):
                return []
            raise
        return [n for n in page.get('notes') or [] if isinstance(n, dict) and isinstance(n.get('note_id'), str) and n['note_id']]

    def note(self, note_id, transcript=True):
        """One of the owner's My Notes: its AI notes, their own and (transcript) its transcript, or None."""
        try:
            found = self.get(f"/my_notes/notes/{urllib.parse.quote(note_id, safe='')}/content", {'include': 'transcript'} if transcript else None)
        except self.helpers.SourceError as error:
            if error.status in (400, 403, 404):
                return None
            raise
        return found if isinstance(found, dict) else None

    def transcript(self, uuid):
        """The meeting's transcript as plain text, or None when Zoom has none for it or this sign-in may not read it."""
        try:
            found = self.get(f'/meetings/{meeting_path(uuid)}/transcript')
            link = found.get('download_url') if isinstance(found, dict) and found.get('can_download', True) else None
            if not isinstance(link, str) or not link:
                return None
            return vtt_text(self.get('', url=link, raw=True, limit=TRANSCRIPT_BYTES).decode('utf-8', 'replace'))
        except self.helpers.SourceError as error:
            if error.status in (400, 403, 404, 422):
                return None
            raise


def meeting_path(uuid):
    """Zoom's rule for a meeting UUID in a path: encoded twice when it starts with / or holds //."""
    once = urllib.parse.quote(uuid, safe='')
    return urllib.parse.quote(once, safe='') if uuid.startswith('/') or '//' in uuid else once


def zulu(moment):
    return moment.astimezone(dt.timezone.utc).strftime('%Y-%m-%dT%H:%M:%SZ')


def stamp(value):
    try:
        parsed = dt.datetime.fromisoformat(str(value).replace('Z', '+00:00'))
    except (TypeError, ValueError):
        return None
    return parsed if parsed.tzinfo else parsed.replace(tzinfo=dt.timezone.utc)


def vtt_text(vtt):
    """A WebVTT transcript as 'Speaker: words' lines: cue numbers and timings dropped, a speaker's run joined."""
    lines, last = [], None
    for block in re.split(r'\r?\n\r?\n', vtt):
        text = [line for line in block.splitlines() if line.strip() and '-->' not in line
                and not line.strip().isdigit() and not line.startswith('WEBVTT')]
        if not text:
            continue
        line = ' '.join(t.strip() for t in text)
        who, sep, said = line.partition(': ')
        if sep and len(who) <= 80 and who == last and lines:
            lines[-1] += ' ' + said
        else:
            lines.append(line)
            last = who if sep else None
    return '\n'.join(lines)


def summary_text(found):
    """The summary as plain text: Zoom's full Markdown when it has it, else the older overview, sections and next steps
    (the owner's edited version first)."""
    content = found.get('summary_content')
    if isinstance(content, str) and content.strip():
        return content.strip()
    edited = found.get('edited_summary') if isinstance(found.get('edited_summary'), dict) else {}
    parts = []
    overview = edited.get('summary_overview') or found.get('summary_overview')
    if overview:
        parts.append(str(overview).strip())
    details = edited.get('summary_details') or found.get('summary_details')
    if isinstance(details, str) and details.strip():
        parts.append(details.strip())
    elif isinstance(details, list):
        for item in details:
            if isinstance(item, dict) and item.get('summary'):
                parts.append((f"{item['label']}\n" if item.get('label') else '') + str(item['summary']).strip())
    steps = next_steps(found)
    if steps:
        parts.append('Next steps\n' + '\n'.join('- ' + s for s in steps))
    return '\n\n'.join(parts)


def next_steps(found):
    edited = found.get('edited_summary') if isinstance(found.get('edited_summary'), dict) else {}
    steps = edited.get('next_steps') or found.get('next_steps') or []
    return [' '.join(str(s).split()) for s in steps if isinstance(s, str) and s.strip()][:40] if isinstance(steps, list) else []


def source_id(kind, uuid):
    return kind + ':' + hashlib.sha256(uuid.encode()).hexdigest()[:32]


def events_for(account, found, transcript, helpers):
    uuid = str(found.get('meeting_uuid') or '')
    begun = stamp(found.get('meeting_start_time')) or stamp(found.get('summary_start_time'))
    if not uuid or not begun:
        raise helpers.SourceError('zoom_invalid_summary')
    ended = stamp(found.get('meeting_end_time')) or stamp(found.get('summary_end_time'))
    topic = ' '.join(str(found.get('meeting_topic') or found.get('summary_title') or 'Zoom meeting').split())
    link = found.get('summary_doc_url')
    host = urllib.parse.urlsplit(link) if isinstance(link, str) else None
    meta = {'meeting_id': str(found.get('meeting_id') or ''), 'start_at': begun.isoformat(),
            'end_at': ended.isoformat() if ended else None, 'host_email': str(found.get('meeting_host_email') or '').lower(),
            'next_steps': next_steps(found), 'edited_at': str(found.get('summary_last_modified_time') or ''),
            **({'source_url': link} if host and host.scheme == 'https' and str(host.hostname).endswith('zoom.us') else {})}
    out = [{'account_id': account['id'], 'source_id': source_id('summary', uuid), 'kind': 'zoom.summary',
            'occurred_at': begun.isoformat(), 'title': topic[:1000], 'body': summary_text(found)[:40000],
            'metadata': meta, 'deleted': False}]
    if transcript:
        out.append({'account_id': account['id'], 'source_id': source_id('transcript', uuid), 'kind': 'zoom.transcript',
                    'occurred_at': begun.isoformat(), 'title': topic[:1000], 'body': transcript[:TRANSCRIPT_CHARS],
                    'metadata': {**{k: meta[k] for k in ('meeting_id', 'start_at', 'end_at', 'host_email')},
                                 'truncated': len(transcript) > TRANSCRIPT_CHARS}, 'deleted': False})
    return out


def note_transcript(found):
    """A My Notes transcript ({items, speakers}) as 'Speaker: words' lines, a speaker's run joined."""
    if not isinstance(found, dict):
        return ''
    names = {s.get('speaker_id'): ' '.join(str(s.get('display_name') or '').split()) for s in found.get('speakers') or [] if isinstance(s, dict)}
    lines, last = [], None
    for item in found.get('items') or []:
        said = ' '.join(str((item or {}).get('text') or '').split()) if isinstance(item, dict) else ''
        if not said:
            continue
        who = names.get(item.get('speaker_id')) or ''
        if lines and who == last:
            lines[-1] += ' ' + said
        else:
            lines.append(f'{who}: {said}' if who else said)
            last = who
    return '\n'.join(lines)


def note_events(account, event, begun, ended, meeting_id, listed, found, people=None, transcript=True):
    """The events of one of the owner's My Notes: its notes (Zoom's AI notes, then the owner's own) and (transcript)
    its transcript, tied to the calendar meeting it was found for (calendar_event_id: meeting_notes.match)."""
    note_id = listed['note_id']
    notes = '\n\n'.join(x.strip() for x in (found.get('generated_note_content'), found.get('manual_note_content')) if isinstance(x, str) and x.strip())
    said = note_transcript(found.get('transcript')) if transcript else ''
    link = found.get('note_url') or listed.get('note_link')
    host = urllib.parse.urlsplit(link) if isinstance(link, str) else None
    topic = ' '.join(str(found.get('note_name') or listed.get('note_name') or event.get('title') or 'Zoom meeting').split())
    meta = {'meeting_id': meeting_id, 'start_at': begun.isoformat(), 'end_at': ended.isoformat(), 'calendar_event_id': str(event.get('source_id') or ''),
            'note_id': note_id, 'my_notes': True, 'edited_at': str(listed.get('modified_time') or ''), **(people or {}),
            'host_email': str(((people or {}).get('organizer') or {}).get('email') or '').lower(),
            **({'source_url': link} if host and host.scheme == 'https' and str(host.hostname).endswith('zoom.us') else {})}
    out = []
    if notes:
        out.append({'account_id': account['id'], 'source_id': source_id('notes', note_id), 'kind': 'zoom.summary', 'occurred_at': begun.isoformat(),
                    'title': topic[:1000], 'body': notes[:40000], 'metadata': meta, 'deleted': False})
    if said:
        out.append({'account_id': account['id'], 'source_id': source_id('transcript', note_id), 'kind': 'zoom.transcript', 'occurred_at': begun.isoformat(),
                    'title': topic[:1000], 'body': said[:TRANSCRIPT_CHARS], 'deleted': False,
                    'metadata': {**{k: v for k, v in meta.items() if k not in ('edited_at', 'source_url')},
                                 **({'source_url': meta['source_url']} if 'source_url' in meta else {}), 'truncated': len(said) > TRANSCRIPT_CHARS}})
    return out


def zoom_meetings(store, start, end):
    """The owner's calendar meetings that ended in the window and name a Zoom meeting ID (their join link), oldest
    first: [(event, start, end, ids, its people, covered)]. covered: a meeting summary of the owner's own is its record
    already (a meeting they hosted: meeting_notes.for_event)."""
    from machine.meetings import meeting_mail
    from machine.meetings import meeting_notes  # the app's own matching, loaded when needed
    out, have = [], set()
    with store.connect() as db:
        rows = db.execute("SELECT id,source_id,title,body,occurred_at,metadata FROM events WHERE kind='calendar.event' AND deleted=0 "
                          'AND occurred_at>=? AND occurred_at<=? ORDER BY occurred_at,id',
                          ((start - dt.timedelta(days=1)).isoformat(), end.isoformat())).fetchall()
        for event in map(dict, rows):
            begun, ended, m = meeting_notes._span(event)
            if not begun or m.get('all_day') or m.get('status') == 'cancelled' or not start <= ended <= end or not meeting_mail._owned(m):
                continue
            ids = sorted(meeting_notes.zoom_ids(m.get('location'), event.get('body')))
            if not ids or (tuple(ids), begun) in have:
                continue
            have.add((tuple(ids), begun))
            record = meeting_notes.for_event(db, event['id'], begun.date().isoformat(), ('zoom.summary',))
            covered = bool(record) and not json.loads(record.get('metadata') or '{}').get('my_notes')
            out.append((event, begun, ended, ids, meeting_notes._people_meta(m), covered))
    out.sort(key=lambda x: _place(x))
    return out


def _place(meeting):
    """Where a meeting of zoom_meetings stands in the look-back: (when it ended, in UTC, its event id)."""
    return [meeting[2].astimezone(dt.timezone.utc).isoformat(), meeting[0]['id']]


def note_meeting(made, meetings):
    """Of the calendar meetings with a note's Zoom meeting ID, the one it was made in: the one whose time holds when it
    was made, else the only one it was made around (NOTE_EARLY before to NOTE_LATE after); None when that's not clear
    (back-to-back meetings in one Zoom room)."""
    for early, late in ((dt.timedelta(0), dt.timedelta(0)), (NOTE_EARLY, NOTE_LATE)):
        fits = [x for x in meetings if x[1] - early <= made <= x[2] + late]
        if fits:
            return fits[0] if len(fits) == 1 else None
    return None


def sync_my_notes(store, config, account, helpers, source, start, end, state):
    """The owner's own My Notes of their calendar's Zoom meetings that ended in the window, those they joined but did not
    host too: Zoom keeps them in the owner's account, not in the host's meeting summary. Asked by the meeting's Zoom ID
    (Zoom lists My Notes by meeting only), oldest meeting first, NOTES_MEETINGS a run: notes_back keeps the place of the
    last one tried until every meeting of the look-back had its turn. A note goes to the meeting it was made in
    (note_meeting), and is read when it is new or edited; its transcript only with zoom_transcripts on. Only when the
    sign-in was granted the My Notes scopes (MY_NOTES_SCOPES). Returns how many events it kept."""
    if source.maton or not all(granted(config, account, helpers, wanted) for wanted in MY_NOTES_SCOPES):
        return 0
    transcripts = config.get('zoom_transcripts', True) is not False
    meetings = zoom_meetings(store, start, end)
    back = state.get('notes_back')
    todo = [x for x in meetings if not x[5] and (not back or _place(x) > list(back))]
    seen, count, reads, notes, last, cut = dict(state.get('notes_seen') or {}), 0, 0, {}, None, False
    for meeting in todo[:NOTES_MEETINGS]:
        event, begun, ended, ids, people, _ = meeting
        for meeting_id in ids[:2]:
            if meeting_id not in notes:
                notes[meeting_id] = source.my_notes(meeting_id)
            room = [x for x in meetings if meeting_id in x[3]]
            for listed in notes[meeting_id]:
                made, key = stamp(listed.get('created_time')), source_id('notes', listed['note_id'])
                edited = str(listed.get('modified_time') or 'read')
                if not made or note_meeting(made, room) is not meeting or seen.get(key) == edited:
                    continue
                if reads >= MAX_MEETINGS:
                    cut = True
                    break
                reads += 1
                found = source.note(listed['note_id'], transcripts)
                events = note_events(account, event, begun, ended, meeting_id, listed, found, people, transcripts) if found else []
                if not events:
                    continue  # nothing in it yet: asked again next run
                seen.pop(key, None)
                seen[key] = edited
                seen = dict(list(seen.items())[-SEEN_KEEP:])
                state['notes_seen'] = seen
                store.commit_page(account['id'], state, events)
                count += len(events)
            if cut:
                break
        if cut:
            break
        last = meeting
    state['notes_seen'] = seen
    if cut or len(todo) > NOTES_MEETINGS:
        state['notes_back'] = _place(last) if last else back or ['', 0]
    else:
        state.pop('notes_back', None)
    return count


def sync(store, config, account, helpers):
    source = Source(config, account, helpers)
    state = dict(store.checkpoint(account['id']) or {})
    now = stamp(helpers.now())
    since = stamp(state.get('since'))
    first = now - dt.timedelta(days=int(config.get('bootstrap_days', 7)))
    start = (since - dt.timedelta(hours=OVERLAP_HOURS)) if since else first
    # The meetings this catch-up already tried, whatever came of it (read, no summary yet as with AI Companion off, or
    # nothing new): each is tried once per catch-up, so a backlog always moves on. Emptied when it ends: the next
    # catch-up tries the ones without a summary again
    tried = set(state.get('tried') or ())
    listed = source.listed(start, now)
    listed_by = 'summaries'
    if listed is None:
        # Recurring meetings and the personal room were left out before: until each has had its turn and been read,
        # runs look as far back as a first run does
        listed, listed_by = source.past(start if state.get('rooms_listed') else min(start, first), now, state.get('rooms_from', 0),
                                        {**(state.get('seen') or {}), **dict.fromkeys(tried, '')}, state.get('failing'), first), 'past_meetings'
        state['failing'] = source.failing
    seen = dict(state.get('seen') or {})
    # only the ones still to try count against the cap: read ones would otherwise hold back the rest for ever
    todo = [(uuid, edited) for uuid, key, edited in ((u, source_id('summary', u), e) for u, e in listed)
            if key not in tried and not (key in seen and (not edited or seen[key] == edited))]
    count = read = 0
    skipped = helpers.Skips('zoom_invalid_summary')
    for uuid, edited in todo[:MAX_MEETINGS]:
        key = source_id('summary', uuid)
        found = skipped.read(source.summary, uuid)  # one closed to this sign-in is counted and passed
        read += 1
        tried.add(key)
        if not isinstance(found, dict) or not found.get('meeting_uuid'):
            continue
        found_edit = str(found.get('summary_last_modified_time') or edited or found.get('summary_created_time') or '')
        if key in seen and seen[key] == found_edit:
            continue
        transcript = source.transcript(uuid) if config.get('zoom_transcripts', True) and not source.maton else None
        events = skipped.take(events_for, account, found, transcript, helpers)  # one it can't take is counted and passed
        events = [] if events is skipped.SKIPPED else events
        seen.pop(key, None)  # read again (edited): it moves to the newest end, so the trim keeps it
        seen[key] = found_edit or 'read'
        if len(seen) > SEEN_KEEP:
            seen = dict(list(seen.items())[-SEEN_KEEP:])
        store.commit_page(account['id'], {**state, 'seen': seen}, events)
        count += len(events)
    skipped.check().note(state)
    more = len(todo) > MAX_MEETINGS or getattr(source, 'cut', False)
    # Keep how it lists separate from the collector's continuation markers.
    state.update(seen=seen, tried=sorted(tried) if more else [], mode='incremental', listed_by=listed_by, coverage_complete=not more,
                 coverage='Older Zoom summaries are still being read.' if more else 'Zoom summaries caught up.')
    if not more:
        state['since'] = now.isoformat()
        if listed_by == 'past_meetings':  # only once this run's meetings are all read: a failed or cut run tries again
            state['rooms_from'], done = source.rooms_next
            state['rooms_listed'] = state.get('rooms_listed') or done
    # the first run with the My Notes scopes looks back as far as a first run does, until each meeting had its turn
    lookback = 'notes_seen' not in state or state.get('notes_back')
    count += sync_my_notes(store, config, account, helpers, source, min(start, first) if lookback else start, now, state)
    store.commit_page(account['id'], state, [])
    if getattr(source, 'limited', None):
        raise source.limited  # what was found is read and kept: the collector waits out the rate limit (Retry-After)
    return {'mode': 'incremental', 'events': count, 'read': read, 'more': more, 'skipped': sum(skipped.values())}


def check(config, account, helpers):
    """A real read without storing anything: who is signed in, and that their summaries can be listed."""
    source = Source(config, account, helpers)
    me = source.me()
    email = str(me.get('email') or '').lower()
    if email and account.get('email') and email != str(account['email']).lower():
        raise helpers.SourceError('account_identity_mismatch')
    now = stamp(helpers.now())
    if source.listed(now - dt.timedelta(days=1), now) is None:
        source.get('/users/me/meetings', {'type': 'previous_meetings', 'page_size': 1})
    return None
