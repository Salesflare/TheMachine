"""The phone's notifications through The Machine's own Android app (docs/sources.md, Android; mobile/README.md,
Notifications): the app reads them with Android's notification access and uploads them in batches to its owner's
Machine. Apart from the OpenClaw phone (machine/sources/android.py, transport openclaw-feed), which keeps working.

- A phone gets a device token from the signed-in app session (phone_notifications_register, an owner action from the
  dashboard's own origin with its CSRF token, as the app's notification buttons send them). Only its SHA-256 is kept
  (phone_devices.token_hash); Remove on the Android card (phone_notifications_remove) ends it.
- POST /api/phone/notifications takes a batch with that token (X-Phone-Token), over the same sign-in the dashboard
  has (the hosted gate's cookie, or Tailscale on the owner's Network), so both checks hold. Nothing else is open.
- Each notification waits in android_inbox, sealed the same way as the Gateway plugin's (message_seal INBOX), and
  sync_android_app turns them into events with the same code (Store.android_feed_batch).
- Bounded: a batch is at most BATCH_BYTES and BATCH_MAX notifications, a phone at most PER_HOUR an hour and
  REQUESTS_PER_MINUTE requests, the inbox at most INBOX_MAX waiting rows; a notification is one row per key, time and
  change (dedupe), and a row the app already took (android_receipts) is never taken again.
- One-time codes never reach the inbox (ONE_TIME_CODE), nor the app's own notifications or ongoing ones. Nothing a
  notification says is logged.
- The app also sends the phone's calls in the same batches (`calls`), once the owner said yes to them on
  the phone: they wait in the same inbox and become android.call events (machine/sources/phone_calls.py)."""
import datetime as dt
import hashlib
import json
import math
import re
import secrets
import threading
import time

from machine.sending import phone_reply
from machine.sources import phone_calls, phone_threads
from machine.sources.android import ONE_TIME_CODE, settle_left
from machine.sources.phone_words import TRANSPORT
from timeutil import now


OWN_PACKAGES = frozenset({'computer.themachine.app', 'ai.openclaw.app'})  # the apps that bring notifications in
TOKEN_PREFIX = 'tmph1_'
TOKEN = re.compile(r'tmph1_[A-Za-z0-9_-]{43}')
DEVICE_ID = re.compile(r'ph_[0-9a-f]{16}')
PACKAGE = re.compile(r'[A-Za-z][A-Za-z0-9_]*(?:\.[A-Za-z0-9_]+)+|android')
BATCH_BYTES = 256 * 1024
BATCH_MAX = 100
PER_HOUR = 3000
REQUESTS_PER_MINUTE = 30
INBOX_MAX = 5000
KEY_MAX, TITLE_MAX, TEXT_MAX, SUB_TEXT_MAX = 512, 1000, 4000, 200
# Android's notification categories (Notification.CATEGORY_*): what the overlap rule reads (exclusions.COVERS, mail and
# chat messages a connection brings in itself). Anything else the app sends is kept as none.
CATEGORIES = frozenset({'alarm', 'call', 'email', 'error', 'event', 'msg', 'navigation', 'progress', 'promo', 'recommendation',
                        'reminder', 'service', 'social', 'status', 'sys', 'transport', 'missed_call', 'stopwatch',
                        'location_sharing', 'workout', 'voicemail', 'car_emergency', 'car_warning', 'car_information'})
AHEAD_MS = 3600 * 1000  # a phone's clock ahead of the Machine's: a time later than this from now counts as now + AHEAD_MS
PHONES_MAX = 10  # phones with a live token per Machine: a new one beyond it ends the oldest
SILENT_HOURS = 4  # a phone with notification access silent this long (four missed hourly heartbeats): Needs you says so
# The app says it is alive at most this often (an empty batch), so the card knows the phone is still there
HEARTBEAT_SECONDS = 3600
# The phones push: each upload wakes the account's read (App.collector_wake), so the Machine reads the inbox on its own
# only this often, for the quiet check (SILENT_HOURS), never at the account's 15-second poll
READ_SECONDS = 600
OPEN_SECONDS = 600  # a phone whose app was open this lately is not "not connected": its check-in is on its way
_OPEN = {}  # phone id -> when its app last asked for the status (time.monotonic), in memory: a restart forgets it


class Refused(Exception):
    """An upload this Machine doesn't take: status, a short reason (no text from the request), and Retry-After."""

    def __init__(self, status, reason, retry_after=None):
        super().__init__(reason)
        self.status, self.reason, self.retry_after = status, reason, retry_after


def token_hash(token):
    return hashlib.sha256(str(token).encode()).hexdigest()


def label_of(value):
    return ' '.join(re.sub(r'[\x00-\x1f\x7f<>]', ' ', str(value or '')).split())[:60] or 'Android phone'


def app_account(config):
    """The Android account the app's phones feed, or None (not set up, or disconnected since)."""
    return next((a for a in config.get('accounts', []) if a.get('service') == 'android' and a.get('transport') == TRANSPORT), None)


def new_account(config):
    """An Android account for the app's phones, named as the owner's other ids are not needed: 'phone', or 'phone-2'."""
    taken = {a.get('id') for a in config.get('accounts', [])}
    name = next(n for n in ('phone', *(f'phone-{i}' for i in range(2, 100))) if n not in taken)
    return {'id': name, 'service': 'android', 'transport': TRANSPORT, 'boundary': 'personal:me', 'poll_seconds': 15}


def register(store, label, replaces=None, notes=True):
    """A new phone: (device id, token). The token is shown once, to the app that asked; only its hash stays
    (Store.phone_register). replaces: the same phone's earlier device id (the app set up again), which ends. More than
    PHONES_MAX: the oldest ends. notes False: set up for its calls alone, its notifications off and declined from
    the start (the card and the tile say off until the phone says they are on; Needs you never asks)."""
    device, token = 'ph_' + secrets.token_hex(8), TOKEN_PREFIX + secrets.token_urlsafe(32)
    store.phone_register(device, token_hash(token), label_of(label), replaces if DEVICE_ID.fullmatch(str(replaces or '')) else None, PHONES_MAX,
                         notes=notes)
    return device, token


def phones(db, account_id=None):
    """The phones with a live token, for the Android card: id, name, when it was last heard from, whether its
    notifications are off (access_off), whether its owner never said yes to them (declined: calls only), and whether it
    sends its calls now (calls: what it said last, phone_calls.state, and not away by the same test as Needs you's
    "Phone disconnected", connectors.phone_out_of_rhythm on account_id's rhythm, a new phone's day without one: a phone that lost its token or its call log
    permission before it could say "off", or an app from before that never says it, isn't Connected for days). away: not
    heard from by that same test, and not only because its notification access is off (that has its own line)."""
    from machine.sources.connectors import phone_out_of_rhythm
    stamp = dt.datetime.fromisoformat(now())
    return [{**dict(r), 'access_off': bool(r['access_off_at']), 'declined': bool(r['notes_declined']),
             'away': bool(r['notes_declined'] or not r['access_off_at']) and phone_out_of_rhythm(db, account_id, r['last_seen'] or r['created_at'], stamp),
             'calls': r['calls_state'] == 'on' and bool(r['last_seen']) and not phone_out_of_rhythm(db, account_id, r['last_seen'], stamp),
             'chats': r['replies'] == 'on'}
            for r in db.execute('SELECT id,label,created_at,last_seen,access_off_at,notes_declined,calls_state,replies FROM phone_devices '
                                'WHERE ended_at IS NULL ORDER BY created_at')]


def waiting(phone_rows):
    """No phone has sent anything yet (not even its heartbeat), or none is left: the card, the + Add tile and the page
    say they wait for the phone, never Connected. A phone's first upload ends it."""
    return not any(p['last_seen'] for p in phone_rows)


def notes_on(phone_rows):
    """The app's phones count as connected for notifications: one was heard from with its access on."""
    return any(p['last_seen'] and not p['access_off'] for p in phone_rows)


def access_off_items(connectors):
    """Needs you (machine/app/status.py status_fresh): each phone on an app-feed card (the store's snapshot,
    Store.connector_views) whose notification access went off after its owner said yes, so nothing comes in from it.
    A phone whose owner never said yes (declined: it sends only its calls) is never asked about."""
    return [{'id': 'phone-access-' + p['id'], 'text': f"Notification access is off on {p['label']}. Turn it on in The Machine app.",
             'url': None, 'action': None}
            for c in connectors if c.get('transport') == 'app-feed' for p in c.get('phones') or [] if p.get('access_off') and not p.get('declined')]


def app_on(phone, phones, agent):
    """Whether a page's User-Agent is The Machine app on this phone: Android's names the model, which is also the label
    the app registers with (Build.MODEL). One that hides the model ('K') is the only phone there is."""
    if ' TheMachineApp/' not in agent or 'Android' not in agent:
        return False
    model = re.search(r'Android [^;)]*; ([^;)]+?)(?: Build/[^;)]*)?[;)]', agent)
    return label_of(model[1]) == phone['label'] if model and model[1] != 'K' else len(phones) == 1


def settle_open(connectors, agent='', clock=time.monotonic):
    """The connections' cards as this page gets them (StatusApp.status_fresh). "Open The Machine on it" is never said on
    the phone where it is open, nor anywhere until OPEN_SECONDS after: the card waits for that phone's check-in
    instead. With several phones, silent_phone names the one it is about. The same list when nothing changes."""
    at, out = clock(), []
    for c in connectors:
        phones = c.get('phones') or [] if c.get('transport') == TRANSPORT else []
        _OPEN.update({p['id']: at for p in phones if app_on(p, phones, agent)})
        if phones and c.get('error') == 'android_offline':
            left = [p for p in phones if p.get('away') and not (p['id'] in _OPEN and at - _OPEN[p['id']] < OPEN_SECONDS)]
            if not left:
                c = {**c, 'error': None, 'silent_since': None, 'phone_waiting': True}
            elif len(phones) > 1:
                c = {**c, 'silent_phone': left[0]['label']}
        out.append(c)
    return out if any(a is not b for a, b in zip(out, connectors)) else connectors


def gate_passed(config, client, headers):
    """An upload a hosted Machine's gate passed on without the owner's sign-in (the app's 30-day sign-in ran out): the
    control plane lets through only POST /api/phone/notifications with a well-formed X-Phone-Token, the body capped and
    rate limited, and this Machine's Caddy (it alone holds the proxy secret) marks it X-Machine-Route: phone and drops
    the owner's login. The token is then the only key, checked in accept: the gate never sees a hash. Never on a Machine
    we don't host (its own Tailscale or Caddy could pass the header on)."""
    from machine.sources.gateway import hosted
    return (client == '127.0.0.1' and headers.get('X-Machine-Route') == 'phone' and TOKEN.fullmatch(headers.get('X-Phone-Token') or '')
            is not None and hosted(config))


def device_for(db, token):
    if not TOKEN.fullmatch(str(token or '')):
        return None
    return db.execute('SELECT * FROM phone_devices WHERE token_hash=? AND ended_at IS NULL', (token_hash(token),)).fetchone()


class Limits:
    """Per phone, in memory: REQUESTS_PER_MINUTE requests and PER_HOUR notifications, each over a sliding window. A
    restart starts them afresh; the inbox cap (INBOX_MAX) holds across restarts. The browser extension's uploads
    (browser_history.py) count the same way with their own allowances (per_minute, per_hour)."""

    def __init__(self, per_minute=None, per_hour=None):
        self.lock, self.seen = threading.Lock(), {}
        self.per_minute, self.per_hour = per_minute, per_hour

    def take(self, device, count, clock=time.monotonic, request=True):
        """request=False: the request was already counted (admit), only its notifications are."""
        at = clock()
        with self.lock:
            requests, notes = self.seen.setdefault(device, ([], []))
            requests[:] = [t for t in requests if at - t < 60]
            notes[:] = [(t, n) for t, n in notes if at - t < 3600]
            if request and len(requests) >= (self.per_minute or REQUESTS_PER_MINUTE):
                raise Refused(429, 'too_many_requests', 60)
            if sum(n for _, n in notes) + count > (self.per_hour or PER_HOUR):
                raise Refused(429, 'too_many_notifications', 600)
            if request:
                requests.append(at)
            notes.append((at, count))
            if len(self.seen) > 1000:  # more phones than a Machine has (ended ones): forget the one heard from first
                self.seen.pop(next(iter(self.seen)))


LIMITS = Limits()
# Tokens this Machine doesn't know, all together: their own small allowance, so a stranger guessing never uses up a
# real phone's (Limits is per known phone) and the 401s stay cheap
UNKNOWN_PER_MINUTE = 20
UNKNOWN = Limits()
BODY_SECONDS = 15  # the whole body arrives within this, however slowly it trickles: else the connection ends


def admit(store, config, token, limits=LIMITS, unknown=UNKNOWN, clock=time.monotonic):
    """Before the body is read (machine/web/handler.py phone_upload): the phone's row, its request counted, or Refused.
    An unknown token gets 401 at once, under UNKNOWN's own small limit (429 past it), and its body is never read."""
    with store.connect() as db:
        device = device_for(db, token)
    if not device:
        with unknown.lock:
            at, seen = clock(), unknown.seen.setdefault('unknown', ([], []))[0]
            seen[:] = [t for t in seen if at - t < 60]
            if len(seen) >= UNKNOWN_PER_MINUTE:
                raise Refused(429, 'too_many_requests', 60)
            seen.append(at)
        raise Refused(401, 'unknown_phone')
    if not app_account(config):
        raise Refused(410, 'turned_off')
    limits.take(device['id'], 0)
    return device


def read_body(connection, rfile, size, seconds=BODY_SECONDS, clock=time.monotonic):
    """The body, read in pieces within `seconds` in all; None when it doesn't arrive whole in time (or the connection
    ends), so a slow sender can't hold a Machine thread."""
    deadline, parts, got = clock() + seconds, [], 0
    try:
        while got < size:
            left = deadline - clock()
            if left <= 0:
                return None
            connection.settimeout(left)
            part = rfile.read1(min(65536, size - got)) if hasattr(rfile, 'read1') else rfile.read(min(65536, size - got))
            if not part:
                return None
            parts.append(part)
            got += len(part)
    except OSError:  # socket.timeout too
        return None
    return b''.join(parts)


def text_of(item):
    """What the notification says, as the Gateway's feed has it: 'Title - Text' (the feed's own envelope)."""
    title = ' '.join(str(item.get('title') or '').split())[:TITLE_MAX]
    body = str(item.get('text') or '').strip()[:TEXT_MAX]
    return f'{title} - {body}' if title and body else title or body


def envelope(device, item, clock=time.time, chats=False):
    """One notification from the app as android_inbox keeps it (the Gateway plugin's envelope, android-feed.ts), or None
    for one that never comes in: the app's own, ongoing, or a malformed one (ValueError). Its time is at most an hour
    ahead of the Machine's (AHEAD_MS), so a phone's wrong clock can't hold a notification above every later one.
    sub_text: Android's line for the account it is about (an address, a workspace), when the app sends one: sealed in
    the inbox as the text is. category: Android's (CATEGORIES), else None. chats: take its chat's messages too, for an app
    phone_threads reads; one malformed there comes in as a plain notification."""
    if not isinstance(item, dict):
        raise ValueError('notification')
    key, package, at_ms, change = item.get('key'), item.get('package'), item.get('posted_at_ms'), item.get('change', 'posted')
    if (not isinstance(key, str) or not 0 < len(key) <= KEY_MAX or not isinstance(package, str) or len(package) > 255
            or not PACKAGE.fullmatch(package) or not isinstance(at_ms, int) or isinstance(at_ms, bool) or not 0 < at_ms < 10 ** 14
            or change not in ('posted', 'removed')):
        raise ValueError('notification')
    if package in OWN_PACKAGES or item.get('ongoing') is True:
        return None
    at = min(at_ms, int(clock() * 1000) + AHEAD_MS)  # the identity below keeps the phone's own time: a retry is the same row
    sub = item.get('subtext')
    if sub is not None and not isinstance(sub, str):
        raise ValueError('notification')
    sub = '' if change == 'removed' else ' '.join((sub or '').split())[:SUB_TEXT_MAX]
    text = '' if change == 'removed' else text_of(item)
    sensitive = bool(ONE_TIME_CODE.search(text))
    if sensitive:
        text = '[One-time security code omitted]'
    # With the phone: Android's keys ('0|com.example.chat|1|null|10123') repeat across phones, which stay apart
    key_hash = hashlib.sha256(f'{device}\n{key}'.encode()).hexdigest()
    # One row per phone, key, time and change: the same notification sent twice (a retried batch) is one row
    identity = hashlib.sha256(f'{device}\n{key_hash}\n{at_ms}\n{change}'.encode()).hexdigest()[:40]
    entry = {'id': 'app:' + identity, 'at_ms': at, 'change': change, 'package_name': package, 'notification_key_hash': key_hash,
             'text': text, 'security_code_omitted': sensitive, 'device': device,
             'category': category if isinstance(category := item.get('category'), str) and category in CATEGORIES else None}
    if sub and not ONE_TIME_CODE.search(sub):
        entry['sub_text'] = sub
    if chats and change == 'posted':
        try:
            chat = phone_threads.parse(device, package, key, item.get('chat'), int(clock() * 1000))
        except ValueError:
            chat = None
        if chat:
            entry['chat'] = json.dumps(chat)
    return entry


def accept(store, config, token, body, limits=LIMITS, device=None):
    """A batch from a phone (POST /api/phone/notifications): {'notifications': [...]}, empty to say it is still there,
    with "access": "off" when Android's notification access went off on it, and "notes": "declined" beside it when its
    owner never said yes to its notifications (calls only; Store.phone_inbox_add's 'none'); "call_log": "on" or "off",
    whether it sends its calls now (phone_calls.state). With the phone_chats flag on, the answer says so ("chats": "on"; without
    it the phone stops sending message lists), and to a phone that said "replies": "on" it hands over one approved reply
    ("reply"); from one that didn't say on, no message list is taken; "replied" says what came of the ones before (machine/sending/phone_reply.py). Returns {'accepted': n,
    'duplicates': n}; raises Refused, whose reasons the app reads (401 unknown_phone, 410 turned_off: it forgets its
    token). Writes nothing it can't read whole. device: the row admit gave before the body was read (its request
    already counted)."""
    if len(body) > BATCH_BYTES:
        raise Refused(413, 'too_big')
    admitted = device is not None
    if not admitted:
        with store.connect() as db:
            device = device_for(db, token)
    if not device:
        raise Refused(401, 'unknown_phone')
    account = app_account(config)
    if not account:
        raise Refused(410, 'turned_off')  # Android disconnected on the Machine: the app stops and forgets its token
    try:
        batch = json.loads(body)
        items = batch['notifications']
        calls = batch.get('calls', [])  # once the owner said yes to calls on the phone (phone_calls.py)
        access = batch.get('access', 'on')
        if (not isinstance(items, list) or len(items) > BATCH_MAX or access not in ('on', 'off') or not isinstance(calls, list)
                or len(calls) > phone_calls.CALLS_MAX):
            raise ValueError('batch')
        # off with "notes": "declined": its owner never said yes to its notifications (calls only), sent so that a
        # Machine from before reads plain off
        access = 'none' if access == 'off' and batch.get('notes') == 'declined' else access
        chats = phone_threads.on(config)
        replies = batch.get('replies') if batch.get('replies') in ('on', 'off') else None
        replied = phone_reply.replied(batch)
        entries = [e for e in (envelope(device['id'], item, chats=chats and replies == 'on') for item in items) if e]
        entries += [phone_calls.envelope(device['id'], item, time.time) for item in calls]
        call_log = phone_calls.state(batch)
    except (ValueError, KeyError, TypeError, AttributeError):
        raise Refused(400, 'invalid_batch') from None
    limits.take(device['id'], len(items) + len(calls), request=not admitted)
    accepted = store.phone_inbox_add(account['id'], device['id'], entries, INBOX_MAX, access=access, calls=call_log, replies=replies)
    for job, outcome in replied if accepted is not False else ():  # also when the inbox is full: what went out is known
        phone_reply.OUTBOX.answer(device['id'], job, outcome)
    if accepted is False:
        raise Refused(401, 'unknown_phone')  # disconnected or removed while this batch came in: nothing of it kept
    if accepted is None:
        raise Refused(503, 'inbox_full', 300)  # the Machine is behind: the phone keeps them and tries again
    waiting = phone_reply.OUTBOX.take(device['id'], 1) if chats and replies == 'on' else []
    return {'accepted': accepted, 'duplicates': len(entries) - accepted,
            **({'chats': 'on'} if chats else {}), **({'reply': waiting[0]} if waiting else {})}


def sync_android_app(store, config, account):
    """The app's phones' notifications into events, as sync_android_feed does for the Gateway's: whole notification-key
    groups, 100 at a time, the inbox rows deleted and receipted in the same transaction as the events."""
    with store.connect() as db:
        rows = db.execute("SELECT rowid AS arrival_order,* FROM android_inbox WHERE json_extract(payload,'$.device') IS NOT NULL AND "
                          "json_extract(payload,'$.notification_key_hash') IN (SELECT json_extract(payload,'$.notification_key_hash') "
                          "FROM android_inbox WHERE json_extract(payload,'$.device') IS NOT NULL AND json_extract(payload,'$.call') IS NULL "
                          "GROUP BY json_extract(payload,'$.notification_key_hash') ORDER BY min(rowid) LIMIT 100) ORDER BY rowid").fetchall()
        # the phone's calls (phone_calls.py): one event each, oldest first
        calls = db.execute("SELECT rowid AS arrival_order,* FROM android_inbox WHERE json_extract(payload,'$.call') IS NOT NULL "
                           "ORDER BY rowid LIMIT ?", (phone_calls.CALLS_MAX,)).fetchall()
        acked = {r['id'] for r in (*rows, *calls) if db.execute('SELECT 1 FROM android_receipts WHERE id=? AND account_id=?', (r['id'], account['id'])).fetchone()}
        live = phones(db, account['id'])
    chats, plain = phone_threads.split([r for r in rows if r['id'] not in acked])
    events, consumed = store.android_feed_batch(account, plain, transport='machine_app')
    said, read = phone_threads.events(store, account, chats)
    events, consumed = [*events, *said], [*consumed, *read]
    called, taken = phone_calls.events(store, config, account, [r for r in calls if r['id'] not in acked])
    events, consumed = [*events, *called], [*consumed, *taken, *acked]
    state = store.checkpoint(account['id']) or {}
    if not state.get('empty_syncs_gone'):  # once: the empty reads a Machine from before kept every 15 seconds; the card
        store.drop_empty_syncs(account['id'])  # shows only reads that brought something
        state['empty_syncs_gone'] = True
    heard = max((p['last_seen'] for p in live if p['last_seen']), default=None)
    # A phone that went quiet is no failed read (connectors.silent_failure reads it as "Phone disconnected"): any live
    # one past SILENT_HOURS since its last word (or its token, never heard from). One that says its notification access
    # went off has its own line on the card instead, never both; one that sends only its calls is still heard from.
    cutoff = (dt.datetime.fromisoformat(now()) - dt.timedelta(hours=SILENT_HOURS)).isoformat()
    silent = sorted(p['last_seen'] or p['created_at'] for p in live if (p['declined'] or not p['access_off'])
                    and (p['last_seen'] or p['created_at']) < cutoff)
    if silent:
        state['reconciliation_error'] = 'android_offline'
    else:
        state.pop('reconciliation_error', None)
    state.update(mode='incremental', transport='machine_app', phones=len(live), phone_last_seen=heard, phone_silent_since=silent[0] if silent else None,
                 coverage='Notifications the phone shows while The Machine app has notification access, and its calls once allowed. One-time codes stay out.')
    # No phone yet (or every one removed): a read that worked; the card says to open the app on the phone. A read that
    # found nothing is no sync on the card's Recent syncs (empty_receipt): the phones push, so most reads find nothing
    store.commit_page(account['id'], state, events, android_inbox_ids=consumed, empty_receipt=False)
    # Rows a read held back to settle (android.settle_left) come in no upload of their own: the next read is when the
    # first of them settles (App.collector), never READ_SECONDS later
    held, gone = {}, set(consumed)
    for r in rows:
        if r['id'] not in gone:
            held.setdefault(json.loads(r['payload'])['notification_key_hash'], []).append(r['received_at'])
    current = dt.datetime.fromisoformat(now())
    settles = min((settle_left(at, current) for at in held.values()), default=None)
    return {'mode': 'incremental', 'events': len(events), 'more': (len(rows) >= 100 or len(calls) >= phone_calls.CALLS_MAX) and bool(consumed),
            **({'settles_in': max(1, math.ceil(settles))} if settles is not None else {})}
