"""iMessage and SMS from Messages on a Mac (docs/sources.md, iMessage): Messages keeps every conversation the Mac is
signed in to in its own database (~/Library/Messages/chat.db), so the Mac reads it there, read only, and sends a reply
the owner approved through Messages itself (machine/sending/imessage_send.py). Two ways in, one reader:

- 'imessage-mac': a self-hosted Machine on the Mac itself reads chat.db directly (sync_local), once the program it runs
  as has Full Disk Access (macOS keeps ~/Library/Messages behind it).
- 'imessage-desktop': any other Machine (hosted, Linux, Windows) gets it from The Machine desktop app on the Mac
  (desktop/src/imessage.rs), the way an Obsidian vault comes in (obsidian.py): the app runs ROWS against chat.db with
  macOS's own sqlite3 and sends the rows as they are (imessage_rows, an owner action over the link it already has).
  Every row becomes an event here, with the same code as on a Mac (event_of), so both ways read alike.

- A message is an imessage.message event: the conversation's name the title (a group's own name, or its members; a
  person's name from Contacts, else their number or address), its text the body. Newer macOS keeps the text only in
  attributedBody, an NSAttributedString in Apple's typedstream: body_text takes the string out of it.
- Group or private by Messages' own chat style (43 a group); a group's sender by their name too.
- A tapback (associated_message_type 2000-2006, taken back 3000-3006) is a reaction on the message it names
  (machine/reactions.py), never a message. Attachments are metadata only (name, type, size): no file leaves the Mac.
- One-time codes never come in as text (android.ONE_TIME_CODE). Messages' own system rows (item_type, a rename or
  someone added) stay out.
- Bounded: ROWS_MAX rows a read or batch, the rest in the next; a new connection starts BOOTSTRAP_DAYS back
  (start_rowid); a replaced own connector starts at the newest row, so nothing it brought in comes in twice.
- Delivery: an outgoing message's Delivered and Read come from the same rows (imessage_receipts), read again while they
  change (the second cursor, `since`), never as a new version of the message.
- The desktop app checks in with every batch, empty ones too: a Mac not heard from in SILENT_MINUTES is asleep or off,
  and its card says so calmly (imessage_offline: no failed read, no error report)."""
import datetime as dt
import hashlib
import json
import re
import secrets
import sqlite3
import sys
from pathlib import Path

from machine.sources.android import ONE_TIME_CODE
from machine.sources.reading import SourceError
from timeutil import now

SERVICE, KIND = 'imessage', 'imessage.message'
LOCAL, DESKTOP = 'imessage-mac', 'imessage-desktop'
TRANSPORTS = (LOCAL, DESKTOP)
CHAT_DB = Path('~/Library/Messages/chat.db')
CONTACTS = Path('~/Library/Application Support/AddressBook')
APPLE_EPOCH = 978307200  # 2001-01-01 in Unix seconds: Messages counts from there
ROWS_MAX = 500
BOOTSTRAP_DAYS = 7
GROUP_STYLE = 43
TEXT_MAX = 40000
SILENT_MINUTES = 30
LABEL_MAX = 80
CONNECTION = re.compile(r'[0-9a-f]{32}')
# A chat's guid as Messages keeps it ('iMessage;-;+15555550100', 'any;+;chat123', 'SMS;-;name@example.com'): what a
# send names and the desktop app puts in a query, so nothing else
CHAT_GUID = re.compile(r'[A-Za-z]{2,12};[+-];[A-Za-z0-9+_.@:-]{1,200}')
# What is read: also a sender that texts under a name ('SMS;-;My Bank', a number ending in '(smsft)'), which can't be answered
READ_GUID = re.compile(r'[A-Za-z]{2,12};[+-];[^;\x00-\x1f\x7f]{1,200}')
GUID = re.compile(r'[A-Za-z0-9:/_-]{1,100}')
# Tapbacks: Messages' associated_message_type, 2006 an emoji of one's own (associated_message_emoji)
TAPBACKS = {2000: '❤️', 2001: '👍', 2002: '👎', 2003: '😂', 2004: '‼️', 2005: '❓'}
# A row's last change: its delivery, read, edit or unsend (Apple time, nanoseconds)
CHANGED = "max(coalesce(m.date_delivered,0),coalesce(m.date_read,0),coalesce(m.date_edited,0),coalesce(m.date_retracted,0))"
# The rows a read takes, the same text in desktop/src/imessage.rs (tests/test_imessage.py holds the two to it): rows of
# the last week changed after ({since}, {since_row}), in that order (a page of changes ends at its last row, so none is
# skipped), then new rows after {after}. {emoji}: the column, or NULL on a macOS before it had one.
ROWS_SQL = (
    "SELECT m.ROWID AS rowid,m.guid AS guid,m.text AS text,hex(m.attributedBody) AS body_hex,m.is_from_me AS from_me,"
    "m.date AS date,m.date_delivered AS delivered,m.date_read AS read,m.date_edited AS edited,m.date_retracted AS retracted,"
    "m.error AS error,m.service AS service,m.item_type AS item_type,m.associated_message_guid AS assoc_guid,"
    "m.associated_message_type AS assoc_type,{emoji} AS assoc_emoji,h.id AS handle,c.guid AS chat_guid,"
    "c.display_name AS chat_name,c.style AS chat_style,m.thread_originator_guid AS reply_guid,"
    "(SELECT group_concat(h2.id,char(10)) FROM chat_handle_join ch JOIN handle h2 ON h2.ROWID=ch.handle_id WHERE ch.chat_id=c.ROWID) AS members,"
    "(SELECT json_group_array(json_object('name',a.transfer_name,'mime',a.mime_type,'bytes',a.total_bytes)) FROM message_attachment_join j "
    "JOIN attachment a ON a.ROWID=j.attachment_id WHERE j.message_id=m.ROWID) AS files "
    "FROM message m JOIN chat_message_join cm ON cm.message_id=m.ROWID JOIN chat c ON c.ROWID=cm.chat_id "
    "LEFT JOIN handle h ON h.ROWID=m.handle_id "
    "WHERE m.ROWID>{after} OR (m.date>{recent} AND (" + CHANGED + ">{since} OR (" + CHANGED + "={since} AND m.ROWID>{since_row}))) "
    "ORDER BY m.ROWID>{after},CASE WHEN m.ROWID>{after} THEN 0 ELSE " + CHANGED + " END,m.ROWID LIMIT {limit}")
# Where a new connection starts: the newest row older than {before} (BOOTSTRAP_DAYS back), and the newest row of all
START_SQL = 'SELECT coalesce((SELECT max(ROWID) FROM message WHERE date<{before}),0) AS start,coalesce((SELECT max(ROWID) FROM message),0) AS newest'
# The owner's own message just sent into {chat}: the newest outgoing row after {after}
SENT_SQL = ("SELECT m.guid AS guid FROM message m JOIN chat_message_join cm ON cm.message_id=m.ROWID JOIN chat c ON c.ROWID=cm.chat_id "
            "WHERE c.guid='{chat}' AND m.is_from_me=1 AND m.ROWID>{after} ORDER BY m.ROWID DESC LIMIT 1")
# Contacts' names for numbers and addresses, from each AddressBook database on the Mac (when Full Disk Access lets it)
CONTACTS_SQL = ("SELECT trim(coalesce(r.ZFIRSTNAME,'')||' '||coalesce(r.ZLASTNAME,'')) AS name,r.ZORGANIZATION AS org,p.ZFULLNUMBER AS value "
                "FROM ZABCDPHONENUMBER p JOIN ZABCDRECORD r ON r.Z_PK=p.ZOWNER UNION ALL "
                "SELECT trim(coalesce(r.ZFIRSTNAME,'')||' '||coalesce(r.ZLASTNAME,'')) AS name,r.ZORGANIZATION AS org,e.ZADDRESS AS value "
                "FROM ZABCDEMAILADDRESS e JOIN ZABCDRECORD r ON r.Z_PK=e.ZOWNER")
SCHEMA = ('CREATE TABLE IF NOT EXISTS imessage_receipts(account_id TEXT NOT NULL,message_id TEXT NOT NULL,state TEXT NOT NULL,'
          'PRIMARY KEY(account_id,message_id))',)
COVERAGE = 'Messages on the Mac from the week before it was connected, and everything after. Attachments as names only.'
# Setup's words (onboarding.HINTS, ERRORS and WEB_NOTES): code -> hint, and code -> (message, fix, help page)
HINTS = (('imessage_offline', 'your Mac is asleep or off; it catches up when it wakes'),
         ('imessage_no_access', 'give The Machine Full Disk Access on your Mac: System Settings, Privacy & Security'),
         ('imessage_not_mac', 'iMessage is read on a Mac; turn it on in The Machine desktop app there'))
ERRORS = {'imessage_offline': ('Your Mac isn’t connected', 'open The Machine desktop app on it. It catches up by itself',
                               'imessage#your-mac-isn-t-connected'),
          'imessage_no_access': ('Your Machine can’t read Messages', 'give it Full Disk Access: System Settings, Privacy & Security',
                                 'imessage#full-disk-access')}
NOTE = 'On your Mac. Your Machine needs Full Disk Access to read Messages.'


def ensure(db):
    for statement in SCHEMA:
        db.execute(statement)


def rows_sql(after, since, recent, limit=ROWS_MAX, emoji=True, since_row=0):
    return ROWS_SQL.format(after=int(after), since=int(since), since_row=int(since_row), recent=int(recent), limit=int(limit),
                           emoji='m.associated_message_emoji' if emoji else 'NULL')


def apple_ns(stamp):
    """A datetime as Messages counts it: nanoseconds since 2001."""
    return int((stamp.timestamp() - APPLE_EPOCH) * 1_000_000_000)


def when(value):
    """Messages' time (nanoseconds since 2001; seconds on a database from before macOS 10.13) as an aware datetime."""
    value = int(value or 0)
    seconds = value / 1_000_000_000 if value > 10 ** 11 else value
    return dt.datetime.fromtimestamp(APPLE_EPOCH + seconds, dt.timezone.utc)


# ------------------------------------------------------------------ attributedBody (Apple's typedstream)

def body_text(blob):
    """The text of an attributedBody: the NSString inside the archived NSAttributedString, or '' when there is none.
    The string follows the class name and a '+' (0x2B), its length one byte, or 0x81 and two, 0x82 and four (little
    endian), then UTF-8."""
    if not blob:
        return ''
    at = blob.find(b'NSString')
    if at < 0:
        return ''
    plus = blob.find(b'\x2b', at + 8, at + 16)
    if plus < 0:
        return ''
    i = plus + 1
    if i >= len(blob):
        return ''
    size = blob[i]
    if size == 0x81:
        size, i = int.from_bytes(blob[i + 1:i + 3], 'little'), i + 3
    elif size == 0x82:
        size, i = int.from_bytes(blob[i + 1:i + 5], 'little'), i + 5
    else:
        i += 1
    return blob[i:i + size].decode('utf-8', 'replace')


def text_of(row):
    """A row's words: its text, else what its attributedBody holds. Messages' object marks (U+FFFC, where an
    attachment sits) go."""
    text = row.get('text')
    if not isinstance(text, str) or not text.strip():
        try:
            text = body_text(bytes.fromhex(row.get('body_hex') or ''))
        except ValueError:
            text = ''
    return text.replace('￼', '').strip()


# ------------------------------------------------------------------ names

def key_of(handle):
    """How a number or address is compared with Contacts (desktop/src/imessage.rs key_of): an address lowercased, a
    number by its last nine digits, so +32 470 12 34 56 and 0470123456 are one."""
    handle = str(handle or '').strip()
    if '@' in handle:
        return handle.lower()
    digits = re.sub(r'\D', '', handle)
    return digits[-9:] if len(digits) >= 7 else digits


def contact_name(name, org):
    name = ' '.join(str(name or '').split()) or ' '.join(str(org or '').split())
    return name[:LABEL_MAX]


def contacts(home=None):
    """{key_of(value): name} from every AddressBook database on this Mac; {} when none can be read."""
    root = (Path(home) if home else Path.home()) / str(CONTACTS).removeprefix('~/')
    found = {}
    for path in sorted([*root.glob('AddressBook-v22.abcddb'), *root.glob('Sources/*/AddressBook-v22.abcddb')]):
        try:
            with sqlite3.connect(path.absolute().as_uri() + '?mode=ro', uri=True, timeout=2) as db:
                for name, org, value in db.execute(CONTACTS_SQL):
                    if value and (shown := contact_name(name, org)):
                        found.setdefault(key_of(value), shown)
        except sqlite3.Error:
            continue
    return found


def handle_label(handle):
    """A number or address as a line shows it when Contacts has no name for it: as Messages wrote it, without
    control characters."""
    return ' '.join(re.sub(r'[\x00-\x1f\x7f]', ' ', str(handle or '')).split())[:LABEL_MAX]


def person(handle, names):
    return names.get(key_of(handle)) or handle_label(handle) or 'Unknown sender'


def chat_label(row, names):
    """What a conversation is called: a group's own name, else its members' names; a person's name, else their number."""
    if row.get('chat_style') == GROUP_STYLE:
        own = ' '.join(str(row.get('chat_name') or '').split())[:LABEL_MAX]
        if own:
            return own
        members = [person(h, names) for h in str(row.get('members') or '').split('\n') if h]
        shown = ', '.join(members[:3]) + (f' +{len(members) - 3}' if len(members) > 3 else '')
        return shown or 'Group chat'
    member = row.get('handle') or str(row.get('members') or '').split('\n')[0] or str(row.get('chat_guid') or '').rpartition(';')[2]
    return person(member, names)


# ------------------------------------------------------------------ rows into events

def files_of(row):
    try:
        files = json.loads(row.get('files') or '[]')
    except (TypeError, ValueError):
        return []
    out = []
    for f in files if isinstance(files, list) else []:
        if isinstance(f, dict) and (f.get('name') or f.get('mime')):
            out.append({'name': handle_label(f.get('name'))[:200], 'mime': str(f.get('mime') or '')[:100],
                        'bytes': f['bytes'] if isinstance(f.get('bytes'), int) else None})
    return out[:20]


def media_of(files):
    mime = (files[0]['mime'] if files else '') or ''
    return 'photo' if mime.startswith('image/') else 'video' if mime.startswith('video/') else 'audio' if mime.startswith('audio/') else 'file'


def target_of(guid):
    """The message a tapback is on: its associated_message_guid less Messages' part marks ('p:0/GUID', 'bp:GUID')."""
    guid = str(guid or '')
    return guid.rpartition('/')[2] if '/' in guid else guid.rpartition(':')[2]


def event_of(account, row, names):
    """One chat.db row as an event, or None for a row that stays out (Messages' own system rows). Raises SourceError for
    one that can't be read (counted, never failing the read)."""
    from machine import quotes, reactions
    guid, chat = str(row.get('guid') or ''), str(row.get('chat_guid') or '')
    if not GUID.fullmatch(guid) or not READ_GUID.fullmatch(chat) or not isinstance(row.get('date'), int):
        raise SourceError('imessage_invalid_message')
    if row.get('item_type') not in (0, None):
        return None
    from_me = bool(row.get('from_me'))
    group = row.get('chat_style') == GROUP_STYLE
    title = chat_label(row, names)
    sender = 'You' if from_me else person(row.get('handle'), names) if group or row.get('handle') else title
    body, files = text_of(row), files_of(row)
    kind = row.get('assoc_type') if isinstance(row.get('assoc_type'), int) else 0
    tapback = 2000 <= kind <= 2006 or 3000 <= kind <= 3006
    if 1000 <= kind < 2000 or (kind and not tapback):
        return None  # a sticker on a message, or a kind of row Messages adds that is no message
    retracted = bool(row.get('retracted'))
    if not body and files and not tapback:
        body = 'Sent ' + ('an ' if media_of(files) == 'audio' else 'a ') + ('voice message' if media_of(files) == 'audio' else media_of(files))
    sensitive = bool(ONE_TIME_CODE.search(body))
    if sensitive:
        body = '[One-time security code omitted]'
    handle = None if from_me else handle_label(row.get('handle')) or None
    metadata = {'chat_name': title, 'chat_id': chat, 'chat_kind': 'group' if group else 'dm', 'message_id': guid,
                'from_me': from_me, 'sender_id': handle,
                'sender_identity': 'authenticated_account_owner' if from_me else 'source_label_unverified',
                'from': sender, 'sender_display': sender,
                'sender_display_source': 'authenticated_account_owner' if from_me else 'contacts' if names.get(key_of(row.get('handle'))) else 'source_label_unverified',
                'service_name': {'iMessage': 'iMessage', 'SMS': 'SMS', 'RCS': 'RCS'}.get(row.get('service'), 'iMessage'),
                'edited': bool(row.get('edited')), 'revoked': retracted, 'no_content': not body,
                'attachments': files, 'media_type': media_of(files) if files and not tapback else '', 'media_collected': False,
                'security_code_omitted': sensitive, 'truncated': len(body) > TEXT_MAX, 'transport': account.get('transport', LOCAL),
                'coverage': COVERAGE}
    if tapback:
        emoji = '' if kind >= 3000 else TAPBACKS.get(kind) or str(row.get('assoc_emoji') or '')
        metadata[reactions.KEY] = reactions.mark(target_of(row.get('assoc_guid')), emoji)
        metadata['media_type'], metadata['attachments'] = '', []
        body = body or (f'Reacted {emoji}' if emoji else 'Removed a reaction')
    elif GUID.fullmatch(str(row.get('reply_guid') or '')):  # an inline reply: the message it answers (machine/quotes.py)
        metadata[quotes.KEY] = quotes.mark(row['reply_guid'])
    return {'account_id': account['id'], 'source_id': hashlib.sha256(('imessage\n' + guid).encode()).hexdigest(),
            'kind': KIND, 'occurred_at': when(row['date']).isoformat(), 'title': title[:1000], 'body': body[:TEXT_MAX],
            'metadata': metadata, 'deleted': retracted or not (body or tapback)}


def receipt_of(row):
    """An outgoing row's delivery: failed, read, delivered or sent; None for an incoming one."""
    if not row.get('from_me'):
        return None
    return 'failed' if row.get('error') else 'read' if row.get('read') else 'delivered' if row.get('delivered') else 'sent'


def take(store, account, rows, names, state, after, since, since_row=0):
    """Rows as a read gave them into events, the receipts beside them and the checkpoint, in one commit. Returns how
    many events were stored."""
    from machine.sources.rows import Skips
    skipped = Skips('imessage_invalid_message')
    events = [e for e, _ in skipped.every(rows, lambda row: event_of(account, row, names)) if e]
    events = list({e['source_id']: e for e in events}.values())
    receipts = [(account['id'], str(r['guid']), state_) for r in rows if (state_ := receipt_of(r)) and GUID.fullmatch(str(r.get('guid') or ''))]
    skipped.check()
    state.update(mode='incremental', after=int(after), since=int(since), since_row=int(since_row), coverage=COVERAGE,
                 source_latest_message=max([e['occurred_at'] for e in events] + ([state['source_latest_message']] if state.get('source_latest_message') else [])) if events else state.get('source_latest_message'))

    def keep(db, rules, left):
        db.executemany('INSERT INTO imessage_receipts(account_id,message_id,state) VALUES(?,?,?) ON CONFLICT(account_id,message_id) DO UPDATE SET state=excluded.state', receipts)

    store.commit_page(account['id'], state, events, empty_receipt=False, after=keep)
    return len(events)


def changed(row):
    """A row's last change (ROWS_SQL CHANGED)."""
    return max([0, *(row[k] for k in ('delivered', 'read', 'edited', 'retracted') if isinstance(row.get(k), int))])


def cursors(rows, after, since, since_row=0, full=False):
    """The cursors after a read of ROWS_SQL (desktop/src/imessage.rs cursors): (after, since, since_row). The last new
    row; and of the changes, the last one taken when the page ended among them (full, no new row in it), else the
    newest change on the page with the last row of it, so a change is never skipped and only read again at a tie."""
    rows = [r for r in rows if isinstance(r.get('rowid'), int)]
    new_after = max([after, *(r['rowid'] for r in rows if r['rowid'] > after)])
    if full and rows and all(r['rowid'] <= after for r in rows):
        return new_after, changed(rows[-1]), rows[-1]['rowid']
    top = max([since, *(changed(r) for r in rows)])
    return new_after, top, max([since_row if top == since else 0, *(r['rowid'] for r in rows if changed(r) == top)])


# ------------------------------------------------------------------ accounts

def app_account(config):
    """The iMessage account the desktop app feeds, or None."""
    return next((a for a in config.get('accounts', []) if a.get('service') == SERVICE and a.get('transport') == DESKTOP), None)


def new_account(config, transport, name=None):
    """iMessage's account: 'imessage' (or 'imessage-2'), Personal until the owner says Work on its card (a message
    still goes by what it is about), with a connection id the desktop app sends with every request."""
    taken = {a.get('id') for a in config.get('accounts', [])}
    ident = next(n for n in ('imessage', *(f'imessage-{i}' for i in range(2, 100))) if n not in taken)
    account = {'id': ident, 'service': SERVICE, 'transport': transport, 'boundary': 'personal:me',
               'poll_seconds': 600 if transport == DESKTOP else 60, 'connection': secrets.token_hex(16)}
    label = ' '.join(str(name or '').split())[:LABEL_MAX]
    if label:
        account['display_name'] = label
    return account


def own_connectors(config):
    """An iMessage connection the owner built themselves (an own connector, connectors/<name>.py with no row in
    machine/services.py, whose name says iMessage, or one named imessage itself from before this one shipped, which
    keeps its own file and transport): the built-in one offers to take its place."""
    from machine.sources.connectors import own_connector

    def own(account):
        service = str(account.get('service') or '')
        if service == SERVICE:
            return account.get('transport') not in TRANSPORTS
        return 'imessage' in service.lower() and own_connector(service)
    return [a for a in config.get('accounts', []) if own(a) and not a.get('shared')]


def on_mac():
    return sys.platform == 'darwin'


def connect(config_path, ui, account_id=None, restart=True, home=None):
    """`assistant connect imessage` and + Add, iMessage (onboarding.connect hands it here): on a self-hosted Machine on a
    Mac, Messages read right here once chat.db opens (Full Disk Access); anywhere else it comes from the desktop app on
    the Mac, set up in the app. An own iMessage connector stops reading (replaced_by) and this one starts at Messages'
    newest message, so nothing comes in twice."""
    import onboarding
    config = onboarding.load(config_path)
    again = next((a for a in config.get('accounts', []) if account_id and a.get('id') == account_id and a.get('transport') == LOCAL), None)
    hosted = str(config.get('manage_url') or '').startswith('https://')
    if hosted or (not on_mac() and home is None):
        raise onboarding.SetupError('iMessage connects from The Machine desktop app on your Mac', 'open its Settings and turn on iMessage', 'imessage')
    problem = readable(home)
    if problem:
        raise onboarding.SetupError('Your Machine can’t read Messages on this Mac yet',
                                    'give the program it runs as Full Disk Access: System Settings, Privacy & Security, Full Disk Access. Then try again',
                                    'imessage#full-disk-access', problem)
    if again:
        account = again
    else:
        account = new_account(config, LOCAL)
        replaced = own_connectors(config)
        if replaced:
            account['replaces'] = [a['id'] for a in replaced]
            for own in replaced:
                own['replaced_by'] = account['id']
        config['accounts'] = [*config.get('accounts', []), account]
        onboarding.save(config_path, config)
    ui.say('  ✓ iMessage connected')
    if restart:
        onboarding.restart_and_sync(config, [account['id']], ui, config_path=config_path)
    return account


# ------------------------------------------------------------------ the Mac's own reader (imessage-mac)

def database(home=None):
    return (Path(home) if home else Path.home()) / str(CHAT_DB).removeprefix('~/')


def open_db(home=None):
    """chat.db read only, or SourceError: imessage_not_mac off a Mac, imessage_no_access when macOS keeps it behind Full
    Disk Access (or Messages was never used here)."""
    path = database(home)
    if not on_mac() and home is None:
        raise SourceError('imessage_not_mac')
    try:
        db = sqlite3.connect(path.absolute().as_uri() + '?mode=ro', uri=True, timeout=5)
        db.row_factory = sqlite3.Row
        db.execute('SELECT 1 FROM message LIMIT 1').fetchall()
    except sqlite3.Error:
        raise SourceError('imessage_no_access') from None
    return db


def readable(home=None):
    """Setup's test: chat.db opens and reads (Full Disk Access is on). Returns None, or the error's code."""
    try:
        open_db(home).close()
    except SourceError as error:
        return error.category
    return None


_START = START_SQL.replace('{before}', '?')  # START_SQL's text is also the desktop app's


def query(db, sql, args=()):
    return [dict(r) for r in db.execute(sql, args)]


def read_rows(db, after, since, stamp, since_row=0):
    recent = apple_ns(stamp - dt.timedelta(days=BOOTSTRAP_DAYS))
    try:
        return query(db, rows_sql(after, since, recent, since_row=since_row))
    except sqlite3.OperationalError as error:
        if 'no such column' not in str(error):
            raise
        return query(db, rows_sql(after, since, recent, emoji=False, since_row=since_row))  # a macOS before emoji tapbacks


def start_rowid(db, stamp, newest=False):
    """Where a new connection starts: BOOTSTRAP_DAYS back, or at the newest row when an own connector brought the rest in."""
    row = query(db, _START, (apple_ns(stamp - dt.timedelta(days=BOOTSTRAP_DAYS)),))[0]
    return row['newest'] if newest else row['start']


def sync_local(store, config, account, home=None):
    """One read of chat.db on this Mac: ROWS_MAX rows after the cursor, and `more` while there are more."""
    stamp = dt.datetime.fromisoformat(now())
    state = store.checkpoint(account['id']) or {}
    db = open_db(home)
    try:
        if 'after' not in state:
            state.update(after=start_rowid(db, stamp, newest=bool(account.get('replaces'))), since=apple_ns(stamp))
        after, since, since_row = int(state['after']), int(state['since']), int(state.get('since_row') or 0)
        rows = read_rows(db, after, since, stamp, since_row)
    except sqlite3.Error:
        raise SourceError('imessage_no_access') from None
    finally:
        db.close()
    names = contacts(home) if rows else {}
    new_after, new_since, new_row = cursors(rows, after, since, since_row, full=len(rows) >= ROWS_MAX)
    state.update(transport=LOCAL)
    stored = take(store, account, rows, names, state, new_after, new_since, new_row)
    return {'mode': 'incremental', 'events': stored, 'more': len(rows) >= ROWS_MAX}


# ------------------------------------------------------------------ the desktop app's batches (imessage-desktop)

class Refused(Exception):
    """A batch this Machine doesn't take: a short reason, no text from the request."""


ROW_FIELDS = {'rowid': int, 'guid': str, 'text': (str, type(None)), 'body_hex': (str, type(None)), 'from_me': int, 'date': int,
              'delivered': (int, type(None)), 'read': (int, type(None)), 'edited': (int, type(None)), 'retracted': (int, type(None)),
              'error': (int, type(None)), 'service': (str, type(None)), 'item_type': (int, type(None)), 'assoc_guid': (str, type(None)),
              'assoc_type': (int, type(None)), 'assoc_emoji': (str, type(None)), 'handle': (str, type(None)), 'chat_guid': str,
              'chat_name': (str, type(None)), 'chat_style': (int, type(None)), 'members': (str, type(None)), 'files': (str, type(None)),
              'reply_guid': (str, type(None))}  # none from a desktop app before it


def parse(args):
    """A batch from the desktop app: (rows, names, after, since, since_row, problem). Rows keep only the fields ROWS_SQL names, each
    of its type (the app sends a row's text taken out of attributedBody, desktop/src/imessage.rs prepared); names are
    {key_of(handle): name} for the handles in them. after and since None: a check-in without a read."""
    rows, names, problem = args.get('rows') or [], args.get('names') or {}, args.get('problem')
    if not isinstance(rows, list) or len(rows) > ROWS_MAX or not isinstance(names, dict) or len(names) > 5000:
        raise Refused('Invalid batch')
    if problem not in (None, 'imessage_no_access', 'imessage_no_messages'):
        raise Refused('Invalid batch')
    kept = []
    for row in rows:
        if not isinstance(row, dict):
            raise Refused('Invalid batch')
        clean = {k: row.get(k) for k in ROW_FIELDS if isinstance(row.get(k), ROW_FIELDS[k]) and not isinstance(row.get(k), bool)}
        if not all(k in clean for k in ('rowid', 'guid', 'date', 'chat_guid')):
            raise Refused('Invalid batch')
        if len(clean.get('body_hex') or '') > 4 * TEXT_MAX or len(clean.get('text') or '') > TEXT_MAX or len(clean.get('files') or '') > 20000:
            raise Refused('Invalid batch')
        kept.append(clean)
    names = {str(k)[:200]: contact_name(v, '') for k, v in names.items() if isinstance(v, str) and contact_name(v, '')}
    after, since = args.get('after'), args.get('since')
    if after is None and since is None and not kept:  # chat.db doesn't open there yet: a check-in, the cursors stay
        return kept, names, None, None, 0, problem
    since_row = args.get('since_row', 0)
    if not all(isinstance(v, int) and not isinstance(v, bool) and v >= 0 for v in (after, since, since_row)):
        raise Refused('Invalid batch')
    return kept, names, after, since, since_row, problem


def heard(state, problem, at):
    """The checkpoint after the desktop app checked in: when the Mac was last heard from, and whether it can read."""
    state.update(transport=DESKTOP, mac_last_seen=at, mac_problem=problem)
    state.pop('reconciliation_error', None)
    state.pop('mac_silent_since', None)
    return state


def sync(store, config, account):
    """A read of an iMessage account: the Mac's own database for imessage-mac; for the desktop app's (which pushes), only
    whether the Mac is still there: not heard from in SILENT_MINUTES, the card says the Mac isn't connected
    (imessage_offline), which is no failed read and nothing to report."""
    if account.get('transport') == LOCAL:
        return sync_local(store, config, account)
    state = store.checkpoint(account['id']) or {}
    seen = state.get('mac_last_seen')
    cutoff = (dt.datetime.fromisoformat(now()) - dt.timedelta(minutes=SILENT_MINUTES)).isoformat()
    if seen and seen < cutoff:
        state.update(reconciliation_error='imessage_offline', mac_silent_since=seen)
    else:
        state.pop('reconciliation_error', None)
        state.pop('mac_silent_since', None)
    state.update(mode='incremental', transport=DESKTOP, coverage=COVERAGE)
    store.commit_page(account['id'], state, [], empty_receipt=False)
    return {'mode': 'incremental', 'events': 0}


def offline(account, state):
    """silent_failure's answer for a desktop-fed account: its Mac went quiet (imessage_offline), or says it can't read
    Messages (imessage_no_access, the owner gives Full Disk Access there); else None."""
    if account.get('service') != SERVICE:
        return None
    if state.get('reconciliation_error') == 'imessage_offline':
        return {'error': 'imessage_offline', 'silent_since': state.get('mac_silent_since')}
    if state.get('mac_problem') == 'imessage_no_access':
        return {'error': 'imessage_no_access', 'silent_since': state.get('mac_last_seen')}
    return None


def receipts(db, account_ids, guids):
    """{guid: state} for the owner's own messages kept here."""
    if not guids or not account_ids:
        return {}
    out = {}
    for chunk in range(0, len(guids), 500):
        part = guids[chunk:chunk + 500]
        out.update(db.execute("SELECT message_id,state FROM imessage_receipts WHERE account_id IN (SELECT value FROM json_each(?)) AND message_id IN (SELECT value FROM json_each(?))",
                              (json.dumps(list(account_ids)), json.dumps(part))).fetchall())
    return out
