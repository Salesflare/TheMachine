"""Email addresses that bounce, recorded per address so the rest of the app can use it (docs/help/people.md, "Bounced").

Detection reads the structure of a delivery report, never its wording:

- a multipart/report (report-type=delivery-status) or any message/delivery-status part: per recipient its
  Final-Recipient (or Original-Recipient), Action and Status (RFC 3464). Gmail's "Delivery Status Notification",
  Outlook and Exchange's "Undeliverable:" reports and other mail servers' reports all have it;
- the X-Failed-Recipients header (Exim, Gmail), which only names recipients that failed for good;
- the original message's Message-ID from the attached message/rfc822 or text/rfc822-headers part, else the report's
  own In-Reply-To or References (Gmail threads the report with what bounced).

Only when a report has no recipient field is its text read, and then only for the failed address and its status code.
Messages collected before this existed keep only their text: a one-time pass (backfill) reads those from mail-system
senders (mailer-daemon, postmaster, Exchange's own sender) the same way, the report fields as they show in the text.

Kinds: a 5.x.x status (or Action: failed with no status) is a hard bounce, except a full mailbox (x.2.2) or a message
too large (x.3.4). 4.x.x and Action: delayed are soft: they count only when the same address soft-bounces three times
over seven days or more (SOFT_TIMES, SOFT_DAYS).

email_bounces holds the flag per address: when, which kind, the report's event and the original message. It clears by
itself (cleared_at) when a later message comes from that address, or a later send to it is not followed by a bounce
within 48 hours (CLEAR_HOURS). The owner's own addresses are never flagged.

Tables (CREATE TABLE IF NOT EXISTS only, beside the old ones)."""
from __future__ import annotations

import base64
import datetime as dt
import email.parser
import email.policy
import email.utils
import hashlib
import json
import re

from machine import own_addresses
from machine import mail_quotes, stamps
from machine.store import event_pages
from machine.text import mime_parts, same_text
from timeutil import now

SCHEMA = '''
CREATE TABLE IF NOT EXISTS email_bounce_events(event_id INTEGER NOT NULL,address TEXT NOT NULL,kind TEXT NOT NULL,status TEXT,
  original_id TEXT,thread_id TEXT,account_id TEXT,at TEXT NOT NULL,via TEXT NOT NULL,PRIMARY KEY(event_id,address));
CREATE INDEX IF NOT EXISTS email_bounce_events_address ON email_bounce_events(address,at);
CREATE TABLE IF NOT EXISTS email_bounces(address TEXT PRIMARY KEY,kind TEXT NOT NULL,status TEXT,bounced_at TEXT NOT NULL,event_id INTEGER,
  original_id TEXT,thread_id TEXT,account_id TEXT,cleared_at TEXT,cleared_by TEXT,cleared_event INTEGER,updated_at TEXT NOT NULL);
CREATE TABLE IF NOT EXISTS email_bounce_scan(id INTEGER PRIMARY KEY CHECK(id=1),last_event INTEGER NOT NULL,backfilled_at TEXT);
CREATE TABLE IF NOT EXISTS email_bounce_cc(address TEXT NOT NULL,event_id INTEGER NOT NULL,PRIMARY KEY(address,event_id));
CREATE TABLE IF NOT EXISTS email_bounce_cc_scan(id INTEGER PRIMARY KEY CHECK(id=1),last_event INTEGER NOT NULL,flagged TEXT NOT NULL);
CREATE TABLE IF NOT EXISTS email_bounce_backfill(account_id TEXT PRIMARY KEY,look_back TEXT NOT NULL);
'''
SOFT_TIMES = 3           # soft bounces of one address that make it count
SOFT_DAYS = 7            # ...spread over at least this many days
CLEAR_HOURS = 48         # a send this long ago with no bounce since: the address works again
PER_PASS = 2000          # new messages read per pass
MAIL_KINDS = ('gmail.message',)
SOFT_PERMANENT = ('2.2', '3.4')  # x.2.2 mailbox full, x.3.4 message too large: about this message, not the address
SYSTEM = re.compile(r'^(?:mailer-daemon|mail-daemon|postmaster|microsoftexchange[0-9a-f]{32})@', re.I)
STATUS = re.compile(r'^([245])\.(\d{1,3})\.(\d{1,3})$')
ADDRESS = re.compile(r'(?:(?<![A-Za-z0-9.!#$%&\'*+/=?^_`{|}~-])[A-Za-z0-9.!#$%&\'*+/=?^_`{|}~-]+|[A-Za-z0-9.!#$%&\'*+/=?^_`{|}~-]{1,64})@[A-Za-z0-9-]+(?:\.[A-Za-z0-9-]+)+')
CODE = re.compile(r'\b([245]\.\d{1,3}\.\d{1,3})\b')
FIELD = re.compile(r'^(final-recipient|original-recipient|action|status|diagnostic-code)\s*:\s*(.*)$', re.I)


def ensure(db):
    for statement in SCHEMA.split(';'):
        if statement.strip():
            db.execute(statement)


def backfill_state(db, account):
    row = db.execute('SELECT look_back FROM email_bounce_backfill WHERE account_id=?', (account,)).fetchone()
    return json.loads(row[0]) if row else None


def save_backfill(db, account, state):
    db.execute('INSERT INTO email_bounce_backfill(account_id,look_back) VALUES(?,?) '
               'ON CONFLICT(account_id) DO UPDATE SET look_back=excluded.look_back', (account, json.dumps(state)))


def _table(db):
    """Whether the bounces table is there; once it is, kept on the connection (each draft on the to-do list asked twice)."""
    if getattr(db, '_bounces_table', False):
        return True
    found = bool(db.execute("SELECT 1 FROM sqlite_master WHERE type='table' AND name='email_bounces'").fetchone())
    try:
        db._bounces_table = found
    except AttributeError:  # a plain sqlite3 connection: asked each time
        pass
    return found


def parse_time(value):
    when = dt.datetime.fromisoformat(str(value).replace('Z', '+00:00'))
    return when if when.tzinfo else when.replace(tzinfo=dt.timezone.utc)


def address_of(value):
    found = [a.strip().lower() for _, a in email.utils.getaddresses([str(value or '')]) if ADDRESS.fullmatch(a.strip())]
    return found[0] if found else ''


def addresses_in(value):
    if isinstance(value, list):
        value = ', '.join(map(str, value))
    return [a.strip().lower() for _, a in email.utils.getaddresses([str(value or '')]) if ADDRESS.fullmatch(a.strip())]


def system_sender(value):
    """A mail system's own sender (mailer-daemon, postmaster, Exchange's): who sends delivery reports."""
    return bool(SYSTEM.match(address_of(value)))


def system_rule_senders(rule):
    """The mail-system addresses (or local-part prefixes) named in a sender filter."""
    return [s for v in rule.get('senders') or () if (s := str(v).strip().lower())
            and re.fullmatch(r'[a-z0-9._+@-]+', s) and SYSTEM.match(s if '@' in s else s + '@')]


def kind_of(status, action=''):
    """'hard', 'soft' or None from a report's Status (x.y.z) and Action."""
    action = str(action or '').strip().lower()
    found = STATUS.match(str(status or '').strip())
    if action in ('delivered', 'relayed', 'expanded'):
        return None
    if action == 'delayed':
        return 'soft'
    if not found:
        return 'hard' if action == 'failed' else None
    if found[1] == '2':
        return None
    if found[1] == '4' or f'{found[2]}.{found[3]}' in SOFT_PERMANENT:
        return 'soft'
    return 'hard'


def _recipient(value):
    """An address from a Final-Recipient or Original-Recipient field ("rfc822; sam@example.com")."""
    value = str(value or '').split(';', 1)[-1].strip().strip('<>')
    return value.lower() if ADDRESS.fullmatch(value) else ''


def report_fields(text):
    """[{'address', 'action', 'status'}] from a delivery-status body: header blocks, one per recipient."""
    out, block = [], {}

    def flush():
        address = _recipient(block.get('final-recipient')) or _recipient(block.get('original-recipient'))
        if address:
            out.append({'address': address, 'action': (block.get('action') or '').strip().lower(), 'status': (block.get('status') or '').split()[0] if block.get('status') else ''})

    for line in str(text or '').replace('\r', '').split('\n'):
        if not line.strip():
            flush()
            block = {}
            continue
        found = FIELD.match(line.strip())
        if found:
            name = found[1].lower()
            if name in ('final-recipient', 'original-recipient') and block.get(name):
                flush()  # a new recipient without a blank line in between (a report's text as shown)
                block = {}
            block[name] = found[2]
    flush()
    seen, unique = set(), []
    for item in out:
        if item['address'] not in seen:
            seen.add(item['address'])
            unique.append(item)
    return unique


def _data(part):
    data = (part.get('body') or {}).get('data') or ''
    try:
        return base64.urlsafe_b64decode(data + '=' * (-len(data) % 4)).decode('utf-8', errors='replace')
    except ValueError:
        return ''


def _headers(part):
    return {h.get('name', '').lower(): str(h.get('value', '')) for h in part.get('headers') or ()}


def read_report(payload):
    """What a delivery report says, from Gmail's "full" payload (Outlook's comes in the same shape, ms_graph.payload):
    {'recipients': [{'address', 'kind', 'status'}], 'original_id', 'via'} or None when the message is no report."""
    payload = payload or {}
    top = _headers(payload)
    report = 'multipart/report' in top.get('content-type', '').lower() and 'delivery-status' in top.get('content-type', '').lower()
    fields, original, texts = [], '', []

    for part in mime_parts(payload):
        mime = str(part.get('mimeType') or '').lower()
        if mime in ('message/delivery-status', 'message/global-delivery-status'):
            report = True
            if part.get('parts'):  # parsed into header blocks (Outlook's MIME, ms_graph.payload)
                fields.extend(report_fields('\n\n'.join('\n'.join(f"{h.get('name')}: {h.get('value')}" for h in p.get('headers') or ()) for p in part['parts'])))
            fields.extend(report_fields(_data(part)))
        elif mime in ('message/rfc822', 'text/rfc822-headers', 'message/global', 'message/global-headers') and not original:
            inner = _headers(part.get('parts', [{}])[0]) if part.get('parts') else {}
            if not inner.get('message-id') and _data(part):
                inner = {k.lower(): str(v) for k, v in email.parser.HeaderParser(policy=email.policy.compat32).parsestr(_data(part)).items()}
            original = (inner.get('message-id') or '').strip()
        elif mime == 'text/plain' and not part.get('filename'):
            texts.append(_data(part))
    failed = addresses_in(top.get('x-failed-recipients', ''))
    if not report and not failed:
        return None
    recipients = []
    for f in fields:
        kind = kind_of(f['status'], f['action'])
        if kind:
            recipients.append({'address': f['address'], 'kind': kind, 'status': f['status'] or None})
    for address in failed:  # only permanent failures are named here
        if not any(r['address'] == address for r in recipients):
            recipients.append({'address': address, 'kind': 'hard', 'status': None})
    via = 'report' if fields else 'header' if failed else 'text'
    if not recipients and not fields:
        recipients = from_text('\n'.join(texts), loose=True)  # a report with no recipient fields: its text, for the address only
    if not original:
        original = (top.get('in-reply-to') or '').strip() or next(reversed((top.get('references') or '').split()), '')
    return {'recipients': recipients, 'original_id': original or None, 'via': via} if recipients else None


def from_text(text, loose=False):
    """The fallback when a report's structure can't be read: its fields as the text shows them. loose (only for a
    message whose structure says it is a report): else the addresses the text names, with the first status code in it."""
    found = report_fields(text)
    if found:
        return [{'address': f['address'], 'kind': k, 'status': f['status'] or None} for f in found for k in [kind_of(f['status'], f['action'])] if k]
    if not loose:
        return []
    codes = CODE.findall(str(text or ''))
    kind = kind_of(codes[0]) if codes else None
    if not kind:
        return []
    return [{'address': a.lower(), 'kind': kind, 'status': codes[0]} for a in dict.fromkeys(ADDRESS.findall(str(text or '')))][:3]


def from_event(event):
    """A collected message as a report: its own reading (metadata 'bounce', from the structure at collection), or for
    one collected before that, its text when it comes from a mail system's sender. None for anything else."""
    m = event['metadata'] if isinstance(event['metadata'], dict) else json.loads(event['metadata'] or '{}')
    if event['kind'] not in MAIL_KINDS or 'SENT' in (m.get('labels') or ()):
        return None
    if isinstance(m.get('bounce'), dict):
        return m['bounce']
    if not system_sender(m.get('from')):
        return None
    recipients = from_text(event['body'] or '')
    if not recipients:
        return None
    return {'recipients': recipients, 'original_id': (m.get('in-reply-to') or '').strip() or None, 'via': 'text'}


def structured(event):
    """Only collector-proven reports may survive a filter. Never use the legacy text fallback here."""
    m = event['metadata']
    return (event['kind'] in MAIL_KINDS and not event.get('deleted') and 'SENT' not in (m.get('labels') or ())
            and isinstance(m.get('bounce'), dict))


def filtered(db, config, events, *, historical=False):
    """Keep only the delivery evidence, with a stable ID outside the event ID space."""
    if not events:
        return
    from machine.graph import core as graph
    own = own_addresses.yours(db, config or {}) | own_addresses.mail_primaries((config or {}).get('accounts', []))
    gone = graph.forgotten(db)
    for e in sorted(events, key=lambda e: e['occurred_at']):
        if not structured(e) or graph.from_forgotten(e['kind'], e['metadata'], graph.Owner({}), gone):
            continue
        found = e['metadata']['bounce']
        recipients = [r for r in found['recipients'] if not gone('email:' + r['address'])]
        key = json.dumps([e['account_id'], e['source_id']])
        eid = -1 - (int.from_bytes(hashlib.sha256(key.encode()).digest()[:8], 'big') >> 1)
        for address, _ in record(db, {**e, 'id': eid}, {**found, 'recipients': recipients}, own):
            if not historical:
                import follow_ups
                requeue_lookup(db, address)
                follow_ups.bounced(db, eid, address, now=now())


# ------------------------------------------------------------------ recording

def record(db, event, found, own=()):
    """Keeps one report's recipients (email_bounce_events) and updates each address's flag. Returns the addresses that
    are flagged now ([(address, kind)]), the newly flagged ones first."""
    m = event['metadata'] if isinstance(event['metadata'], dict) else json.loads(event['metadata'] or '{}')
    own = {str(o).lower() for o in own}
    flagged = []
    for r in found.get('recipients') or ():
        address = str(r.get('address') or '').lower()
        if not address or address in own or r.get('kind') not in ('hard', 'soft'):
            continue
        if not db.execute('INSERT OR IGNORE INTO email_bounce_events(event_id,address,kind,status,original_id,thread_id,account_id,at,via) VALUES(?,?,?,?,?,?,?,?,?)',
                          (event['id'], address, r['kind'], r.get('status'), found.get('original_id'), m.get('thread_id'), event['account_id'],
                           event['occurred_at'], found.get('via') or 'report')).rowcount:
            continue
        from machine.store import action_outcomes  # the sent email it is about gets its delivery outcome
        action_outcomes.bounced(db, event, address, r['kind'], found.get('original_id'), m.get('thread_id'), event['account_id'])
        kind = r['kind']
        if kind == 'soft' and not repeated_soft(db, address):
            continue
        latest = db.execute('SELECT * FROM email_bounce_events WHERE address=? AND kind=? ORDER BY at DESC,event_id DESC LIMIT 1',
                            (address, kind)).fetchone()
        row = db.execute('SELECT bounced_at,cleared_at FROM email_bounces WHERE address=?', (address,)).fetchone()
        if row and row['cleared_at'] is None and row['bounced_at'] >= latest['at']:
            continue  # flagged already by this or a newer report
        if row and row['cleared_at'] and row['cleared_at'] > latest['at']:
            continue  # cleared after this report: it's older news
        db.execute('INSERT INTO email_bounces(address,kind,status,bounced_at,event_id,original_id,thread_id,account_id,updated_at) VALUES(?,?,?,?,?,?,?,?,?) '
                   'ON CONFLICT(address) DO UPDATE SET kind=excluded.kind,status=excluded.status,bounced_at=excluded.bounced_at,event_id=excluded.event_id,'
                   'original_id=excluded.original_id,thread_id=excluded.thread_id,account_id=excluded.account_id,cleared_at=NULL,cleared_by=NULL,'
                   'cleared_event=NULL,updated_at=excluded.updated_at',
                   (address, kind, latest['status'], latest['at'], latest['event_id'], latest['original_id'], latest['thread_id'],
                    latest['account_id'], latest['at']))
        flagged.append((address, kind, not row or row['cleared_at'] is not None))
    return [(a, k) for a, k, new in sorted(flagged, key=lambda x: not x[2])]


def repeated_soft(db, address):
    """Three soft bounces or more of one address since it last worked, spread over seven days or more."""
    row = db.execute('SELECT cleared_at FROM email_bounces WHERE address=?', (address,)).fetchone()
    since = row['cleared_at'] if row and row['cleared_at'] else ''
    count, first, last = db.execute("SELECT count(*),min(at),max(at) FROM email_bounce_events WHERE address=? AND kind='soft' AND at>?",
                                   (address, since)).fetchone()
    return count >= SOFT_TIMES and (parse_time(last) - parse_time(first)) >= dt.timedelta(days=SOFT_DAYS)


_SCAN_STATE = 'SELECT last_event,backfilled_at FROM email_bounce_scan WHERE id=1'
_CC_STATE = 'SELECT last_event,flagged FROM email_bounce_cc_scan WHERE id=1'
_REPORT_COLUMNS = 'id,kind,account_id,occurred_at,version,metadata'


def scan_due(db, limit=PER_PASS):
    """Read the cursor's next page and parse just reports, opening bodies only for the legacy fallback."""
    state = db.execute(_SCAN_STATE).fetchone()
    scope = " FROM events WHERE kind='gmail.message' AND deleted=0 AND history=0"
    if state is None:
        top = db.execute('SELECT coalesce(max(id),0) FROM events').fetchone()[0]
        rows = db.execute('SELECT ' + _REPORT_COLUMNS + scope + " AND id<=? AND ("
                          "lower(json_extract(metadata,'$.from')) LIKE '%mailer-daemon@%' OR lower(json_extract(metadata,'$.from')) LIKE '%mail-daemon@%' "
                          "OR lower(json_extract(metadata,'$.from')) LIKE '%postmaster@%' OR lower(json_extract(metadata,'$.from')) LIKE '%microsoftexchange%') "
                          'ORDER BY occurred_at,id', (top,)).fetchall()
    else:
        rows = db.execute('SELECT ' + _REPORT_COLUMNS + scope + ' AND id>? ORDER BY id LIMIT ?', (state['last_event'], limit)).fetchall()
        if not rows:
            return None
        top = rows[-1]['id']
    reports = []
    for row in rows:
        try:
            m = json.loads(row['metadata'] or '{}')
            event = dict(row)
            if not isinstance(m.get('bounce'), dict) and system_sender(m.get('from')) and 'SENT' not in (m.get('labels') or ()):
                body = db.execute('SELECT body FROM events WHERE id=? AND version=?', (row['id'], row['version'])).fetchone()
                if not body:
                    return None  # changed during the read; keep the cursor for the next pass
                event['body'] = body[0]
            found = from_event(event)
        except (ValueError, TypeError):
            continue
        if found:
            reports.append((row, found))
    return state, top, rows, reports


def scan(db, own=(), limit=PER_PASS, plan=None):
    """Record the planned reports and advance their cursor together."""
    if plan is None:
        ensure(db)
        plan = scan_due(db, limit)
    if plan is None:
        return []
    state, top, rows, reports = plan
    if db.execute(_SCAN_STATE).fetchone() != state or not event_pages.still_current(db, rows):
        return []
    out = [(row['id'], a, k) for row, found in reports for a, k in record(db, row, found, own)]
    if state is None:
        db.execute("INSERT INTO email_bounce_scan(id,last_event,backfilled_at) VALUES(1,?,strftime('%Y-%m-%dT%H:%M:%SZ','now'))", (top,))
    else:
        db.execute('UPDATE email_bounce_scan SET last_event=? WHERE id=1', (top,))
    return out


def copied_due(db, open_flags, own, limit):
    """The next CC page (CC is sealed), or a reset when an address was newly flagged."""
    since = {r['address']: r['bounced_at'] for r in open_flags}
    flagged = '\n'.join(sorted(since))
    state = db.execute(_CC_STATE).fetchone()
    last = state['last_event'] if state and since.keys() <= set(state['flagged'].split('\n')) else 0
    copies, rows = [], []
    if since:
        own = sorted({str(o).lower() for o in own if o})
        mine = ''.join(" OR instr(lower(json_extract(metadata,'$.from')),?)>0" for _ in own)
        by = '+' if last else ''  # after the first look: by id, only the new ones
        rows = db.execute(f"SELECT id,occurred_at,version,metadata FROM events WHERE id>? AND {by}kind='gmail.message' AND deleted=0 AND {by}occurred_at>? "
                          f"AND (instr(metadata,'\"SENT\"')>0{mine}) ORDER BY id LIMIT ?", (last, min(since.values()), *own, limit)).fetchall()
        for r in rows:
            m = json.loads(r['metadata']) if isinstance(r['metadata'], str) else r['metadata'] or {}
            for address in set(addresses_in(m.get('cc'))) & since.keys():
                if r['occurred_at'] > since[address]:
                    copies.append((address, r['id']))
        last = rows[-1]['id'] if rows else last
    if not state or tuple(state) != (last, flagged):
        return state, last, flagged, copies, rows
    return None


def _clear_proof(db, b, r, settled, own):
    address = b['address']
    if db.execute('SELECT 1 FROM email_bounce_events WHERE event_id=? AND address=?', (r['id'], address)).fetchone():
        return None
    m = json.loads(r['metadata']) if isinstance(r['metadata'], str) else r['metadata']
    sent = 'SENT' in (m.get('labels') or ()) or address_of(m.get('from')) in own
    if not sent and address_of(m.get('from')) == address:
        return 'reply'
    if sent and r['occurred_at'] <= settled and address in addresses_in(m.get('to')) + addresses_in(m.get('cc')):
        end = (parse_time(r['occurred_at']) + dt.timedelta(hours=CLEAR_HOURS)).isoformat()
        if not db.execute('SELECT 1 FROM email_bounce_events WHERE address=? AND at>? AND at<=?',
                          (address, r['occurred_at'], end)).fetchone():
            return 'delivered'
    return None


def clear_due(db, now, own=(), seen=None):
    """The flags a later mail clears, and the next CC page. seen: what the caller's last look read (_mail_about)."""
    flags = db.execute('SELECT address,bounced_at,event_id FROM email_bounces WHERE cleared_at IS NULL').fetchall()
    cc = copied_due(db, flags, own, PER_PASS)
    settled = (parse_time(now) - dt.timedelta(hours=CLEAR_HOURS)).isoformat()
    later = _mail_about(db, flags, cc[3] if cc else (), {} if seen is None else seen)
    proofs = []
    for b in flags:
        for r in later.get(b['address'], ()):
            if how := _clear_proof(db, b, r, settled, own):
                proofs.append((b, r['id'], how))
                break
    return (cc, proofs) if cc or proofs else None


def clear(db, now, own=(), plan=None):
    """Clear only flags whose selected proof still holds; save CC rows with their cursor."""
    if plan is None:
        if not _table(db):
            return []
        plan = clear_due(db, now, own)
    if plan is None:
        return []
    cc, proofs = plan
    if cc:
        state, last, flagged, copies, rows = cc
        if db.execute(_CC_STATE).fetchone() != state or not event_pages.still_current(db, rows):
            return []
        db.executemany('INSERT OR IGNORE INTO email_bounce_cc(address,event_id) VALUES(?,?)', copies)
        db.execute('INSERT INTO email_bounce_cc_scan(id,last_event,flagged) VALUES(1,?,?) ON CONFLICT(id) DO UPDATE SET last_event=excluded.last_event,'
                   'flagged=excluded.flagged', (last, flagged))
    cleared = []
    settled = (parse_time(now) - dt.timedelta(hours=CLEAR_HOURS)).isoformat()
    for flag, eid, how in proofs:
        b = db.execute('SELECT address,bounced_at,event_id FROM email_bounces WHERE address=? AND cleared_at IS NULL', (flag['address'],)).fetchone()
        if b != flag:
            continue
        r = db.execute("SELECT id,occurred_at,metadata FROM events WHERE id=? AND kind='gmail.message' AND deleted=0 AND occurred_at>?",
                       (eid, b['bounced_at'])).fetchone()
        if r and _clear_proof(db, b, r, settled, own) == how:
            db.execute('UPDATE email_bounces SET cleared_at=?,cleared_by=?,cleared_event=?,updated_at=? WHERE address=?',
                       (r['occurred_at'], how, eid, now, b['address']))
            cleared.append((b['address'], how))
    return cleared


def _mail_about(db, flags, pending_copies, seen):
    """{address: [mail rows]} for the open flags: each mail since its bounce that comes from it, goes to it, or copied it
    (email_bounce_cc), oldest first. One read of the mailbox for all of them: one read per flag held the write lock
    of bounce_step for seconds with a few dozen flags, and every writer waited behind it. seen: a dict the caller keeps
    between looks; with it only the first look after an address was flagged or cleared reads the mailbox, the others
    what came in since."""
    if not flags:
        return {}
    since = {b['address']: b['bounced_at'] for b in flags}
    copies = {}
    for address in since:
        for event_id, in db.execute('SELECT event_id FROM email_bounce_cc WHERE address=?', (address,)):
            copies.setdefault(event_id, set()).add(address)
    for address, event_id in pending_copies:
        copies.setdefault(event_id, set()).add(address)
    if seen.get('since') != since:
        seen.update(since=since, last=0, mail={})
    top = db.execute('SELECT coalesce(max(id),0) FROM events').fetchone()[0]
    # from and to are kept in the clear; a mail that only copied the address comes from email_bounce_cc (copied)
    by = '+' if seen['last'] else ''  # as in copied_due
    for event_id, sender, to in db.execute("SELECT id,lower(json_extract(metadata,'$.from')),lower(json_extract(metadata,'$.to')) FROM events "
                                           f"WHERE {by}kind='gmail.message' AND deleted=0 AND {by}occurred_at>? AND id>?",
                                           (min(since.values()), seen['last'])):
        if about := {a for a in since if (sender and a in sender) or (to and a in to)}:
            seen['mail'][event_id] = about
    seen['last'] = top
    found, wanted, rows = {}, sorted({*seen['mail'], *copies}), []
    for i in range(0, len(wanted), 500):
        part = wanted[i:i + 500]
        rows += db.execute("SELECT id,occurred_at,metadata FROM events WHERE +kind='gmail.message' AND deleted=0 AND id IN "
                           f"({','.join('?' * len(part))})", part).fetchall()
    for r in sorted(rows, key=lambda r: r['occurred_at']):
        for address in sorted(seen['mail'].get(r['id'], set()) | copies.get(r['id'], set())):
            if address in since and r['occurred_at'] > since[address]:
                found.setdefault(address, []).append(r)
    return found


# ------------------------------------------------------------------ reading

def flags(db, addresses):
    """{address: {'at', 'kind', 'status', 'event_id'}} for the ones flagged now."""
    wanted = sorted({str(a).lower() for a in addresses if a})
    if not wanted or not _table(db):
        return {}
    marks = ','.join('?' for _ in wanted)
    return {r['address']: {'at': r['bounced_at'], 'kind': r['kind'], 'status': r['status'], 'event_id': r['event_id']}
            for r in db.execute(f'SELECT * FROM email_bounces WHERE cleared_at IS NULL AND address IN ({marks})', wanted)}


def bounce_event_ids(db, ids):
    """The ids among these that are delivery reports."""
    ids = [int(i) for i in ids]
    if not ids or not _table(db):
        return set()
    return {r[0] for r in db.execute(f"SELECT DISTINCT event_id FROM email_bounce_events WHERE event_id IN ({','.join('?' * len(ids))})", ids)}


def person_emails(db, address):
    """The emails of the person this address is theirs: the shown ones (the messages', the owner's own), in order."""
    from machine.graph import core as graph
    try:
        row = graph.resolve(db, 'email:' + str(address).lower())
    except Exception:  # noqa: BLE001 - no graph yet
        row = None
    if not row:
        return [str(address).lower()]
    info = json.loads(row['info'] or '{}')
    found = [str(e.get('value') if isinstance(e, dict) else e).lower() for e in info.get('emails') or ()]
    found += [i.split(':', 1)[1].lower() for i in info.get('identifiers') or () if str(i).startswith('email:')]
    return list(dict.fromkeys([a for a in found if ADDRESS.fullmatch(a)] or [str(address).lower()]))


def working(db, address):
    """Another address of the same person that hasn't bounced, or None."""
    others = [a for a in person_emails(db, address) if a != str(address).lower()]
    bad = flags(db, others)
    return next((a for a in others if a not in bad), None)


def _follow_up_resend(db, address, failed, alternatives):
    """A resend of the bounced message, in a different thread of the same mailbox."""
    from next_actions import base_subject

    failure = db.execute('SELECT account_id,original_id,thread_id,bounced_at FROM email_bounces WHERE address=? AND cleared_at IS NULL',
                         (address,)).fetchone()
    if not failure:
        return None
    bounced_at = parse_time(failure['bounced_at'])
    for original, meta in failed:
        sent_at = parse_time(original['occurred_at'])
        if original['account_id'] != failure['account_id'] or sent_at > bounced_at:
            continue
        if (meta['message-id'].strip() == failure['original_id'] if failure['original_id'] else meta['thread_id'] == failure['thread_id']):
            break
    else:
        return None
    if meta.get('truncated') or meta.get('unreadable'):
        return None
    subject = base_subject(original['title'])
    candidates = [(r, m) for r, m in alternatives if r['account_id'] == original['account_id']
                  and m['thread_id'] != meta['thread_id'] and subject == base_subject(r['title'])
                  and not (m.get('truncated') or m.get('unreadable'))
                  and dt.timedelta(0) < parse_time(r['occurred_at']) - sent_at <= dt.timedelta(days=7)]
    if not candidates:
        return None
    ids = [original['id'], *(r['id'] for r, _ in candidates)]
    bodies = dict(db.execute('SELECT id,body FROM events WHERE id IN (SELECT value FROM json_each(?))', (json.dumps(ids),)))
    body = bodies[original['id']]
    if body and body.strip():
        return next(((r, m) for r, m in candidates if same_text(body, bodies[r['id']])), None)
    return None


def follow_up_route(db, suggestion_id):
    """The single reachable recipient of a follow-up with evidence of a send to both addresses in this mailbox."""
    rows = db.execute("SELECT e.id,e.account_id,e.title,e.metadata,e.source_id,e.occurred_at FROM follow_up_cards f JOIN suggestions s ON s.id=f.suggestion_id "
                      "JOIN json_each(s.event_ids) ids JOIN events e ON e.id=ids.value "
                      "WHERE f.suggestion_id=? AND f.channel='email' AND f.state='open' AND e.kind='gmail.message' AND e.deleted=0 "
                      "ORDER BY e.occurred_at DESC,e.id DESC LIMIT 20", (suggestion_id,))
    sent = {}
    for row in rows:
        m = json.loads(row['metadata'])
        if 'SENT' not in (m.get('labels') or ()):
            continue
        to = addresses_in(m.get('to'))
        if len(to) != 1 or m.get('cc') or m.get('bcc') or not m.get('thread_id') or not m.get('message-id'):
            return None
        sent.setdefault(to[0], []).append((row, m))
    bad = flags(db, sent)
    reachable = sent.keys() - bad.keys()
    if not bad or len(reachable) != 1:
        return None
    to = next(iter(reachable))
    latest = {a: sends[0] for a, sends in sent.items()}
    row, m = latest[to]
    if any(to not in person_emails(db, a) or other['account_id'] != row['account_id'] or meta['thread_id'] == m['thread_id']
           for a, (other, meta) in latest.items() if a in bad):
        if len(bad) != 1:
            return None
        address = next(iter(bad))
        resend = _follow_up_resend(db, address, sent[address], sent[to])
        if not resend:
            return None
        row, m = resend
    return {'to': to, 'bad': set(bad), 'account_id': row['account_id'], 'thread_id': m['thread_id'],
            'in_reply_to': m['message-id'].strip(), 'subject': row['title'], 'source_id': row['source_id'], 'at': row['occurred_at']}


def steer(db, raw, options, *, route=None):
    """A draft's recipients before it is checked (next_actions.validate): a bounced To becomes the same person's working
    address when they have one; the thread's addresses to pick from list working ones first. Returns (raw, options)."""
    if not _table(db):
        return raw, options
    options = list(options or [])
    bad = flags(db, options)
    if bad:
        swapped = []
        for o in options:
            swapped.append(working(db, o) or o if o in bad else o)
        options = sorted(dict.fromkeys(swapped), key=lambda o: o in bad)

    def one(action):
        if not isinstance(action, dict) or action.get('kind') != 'email':
            return action
        to_list = action.get('to', [])
        if not isinstance(to_list, list):
            return action
        if (route and action.get('account_id') == route['account_id'] and len(to_list) <= 2
                and not action.get('cc') and not action.get('bcc') and all(isinstance(a, str) for a in to_list)):
            from next_actions import REPLY_PREFIX
            if (not to_list and options == [route['to']] or to_list and {a.lower() for a in to_list} <= route['bad'] | {route['to']}) \
                    and not mail_quotes.forwarding(action):
                routed = {k: v for k, v in action.items() if k != 'quote'}
                subject = ' '.join(route['subject'].split())
                if not REPLY_PREFIX.match(subject):
                    subject = 'Re: ' + subject
                return {**routed, 'to': [route['to']], 'thread_id': route['thread_id'], 'in_reply_to': route['in_reply_to'],
                        'references': route['in_reply_to'], 'subject': subject[:250]}
        if 'to' not in action:
            return action
        to = [str(a) for a in action['to']]
        bad_to = flags(db, to)
        if not bad_to:
            return action
        taken = {a.lower() for a in to + list(action.get('cc') or []) + list(action.get('bcc') or []) if isinstance(a, str)}
        out = []
        for a in to:
            alt = working(db, a) if a.lower() in bad_to else None
            if alt and alt not in taken:
                out.append(alt)
                taken.add(alt)
            elif alt:
                continue  # the working one is on it already
            else:
                out.append(a)
        return {**action, 'to': out}

    if isinstance(raw, list):
        raw = [one(a) for a in raw]
    elif isinstance(raw, dict) and isinstance(raw.get('choices'), list):
        raw = {**raw, 'choices': [one(a) for a in raw['choices']]}
    elif isinstance(raw, dict) and isinstance(raw.get('actions'), list):
        raw = {**raw, 'actions': [one(a) for a in raw['actions']]}
    else:
        raw = one(raw)
    return raw, options


PEOPLE = stamps.Kept(4)  # bounced_people between connections, by the graph_nodes stamp


def bounced_people(db):
    """[(bounced address, its person's emails)] for the bounces not cleared, oldest first. The to-do list marks every
    draft (mark_draft), and each looked up every bounced address in the Graph again (a scan of all people when the
    address is no node): kept on the connection while it has made no change and the bounces are the same, and between
    connections until the graph's people change (each status poll looked them all up again, some 30 ms)."""
    addresses = tuple(r['address'] for r in db.execute('SELECT address FROM email_bounces WHERE cleared_at IS NULL ORDER BY bounced_at'))
    key = (addresses, db.total_changes)
    kept = getattr(db, '_bounced_people', None)
    if kept and kept[0] == key:
        return kept[1]
    found = PEOPLE.get(addresses, stamps.stamp(db, ('graph_nodes',)), lambda: [(a, person_emails(db, a)) for a in addresses])
    try:
        db._bounced_people = (key, found)
    except AttributeError:  # a plain sqlite3 connection: no room for it, looked up each time
        pass
    return found


def moved(db, to):
    """{address: the bounced one it stands in for}: a draft's To that is a working address of someone whose other address
    bounced ("Bounced, now to <address>")."""
    to = addresses_in(to)
    if not to or not _table(db):
        return {}
    out = {}
    # From each bounced address to its person's other ones (an address the owner added is no identifier to look up by)
    for address, emails in bounced_people(db):
        for other in emails:
            if other in to and other != address:
                out[other] = address
    bad = flags(db, list(out))
    return {a: b for a, b in out.items() if a not in bad}


def mark_draft(db, action):
    """A draft as the send sheet shows it: 'bounced' {address: when} for its recipients that bounced, 'moved' {address:
    the bounced one} when it goes to someone's working address instead of one that bounced."""
    if not isinstance(action, dict) or action.get('kind') != 'email':
        return action
    found = flags(db, list(action.get('to') or []) + list(action.get('to_options') or []))
    instead = moved(db, action.get('to') or [])
    if found:
        action = {**action, 'bounced': {a: f['at'] for a, f in found.items()}}
    if instead:
        action = {**action, 'moved': instead}
    return action


def retarget(db, action, *, route=None):
    """A ready email draft whose To bounced, sent to the same person's working address instead: the draft under a new
    revision (so it waits for the owner's Send again), or None when there is no working address to move to."""
    if not isinstance(action, dict) or action.get('kind') != 'email':
        return None
    new = steer(db, action, [], route=route)[0]
    if [str(a).lower() for a in new.get('to') or ()] == [str(a).lower() for a in action.get('to') or ()]:
        return None
    import next_actions
    new = {k: v for k, v in new.items() if k != 'revision'}
    if route and action.get('reply_to_id') and new.get('thread_id') == route['thread_id']:
        new['reply_to_id'] = route['source_id']
    new['revision'] = hashlib.sha256(next_actions.canonical(new).encode()).hexdigest()[:12]
    return new


def requeue_lookup(db, address):
    """A bounced person is looked up again by people enrichment (person_profiles): their work contact is due now."""
    try:
        if not db.execute("SELECT 1 FROM sqlite_master WHERE type='table' AND name='person_profiles'").fetchone():
            return 0
        ids = ['email:' + a for a in person_emails(db, address)]
        marks = ','.join('?' for _ in ids)
        return db.execute(f"UPDATE person_profiles SET fetched_at='1970-01-01T00:00:00+00:00' WHERE identifier IN ({marks}) AND status<>'error'", ids).rowcount
    except Exception:  # noqa: BLE001 - a lookup is a bonus, never a reason to fail
        return 0


def matters(db, event_id, address):
    """Why a bounce on this report matters, for the review: {'projects': [open projects on its thread], 'awaited':
    a to-do's email that waits for their reply} or {}."""
    row = db.execute('SELECT thread_id,original_id,account_id FROM email_bounce_events WHERE event_id=? AND address=?', (event_id, address)).fetchone()
    if not row:
        return {}
    out = {}
    if row['thread_id']:
        names = [r[0] for r in db.execute(
            "SELECT DISTINCT p.name FROM events e JOIN event_projects ep ON ep.event_id=e.id JOIN projects p ON p.id=ep.project_id "
            "WHERE e.kind='gmail.message' AND e.account_id=? AND json_extract(e.metadata,'$.thread_id')=? AND p.closed_at IS NULL "
            "AND (p.outcome IS NULL OR p.outcome='')", (row['account_id'], row['thread_id']))]
        if names:
            out['projects'] = names[:3]
    try:  # an email sent from a to-do, in that thread: its reply is awaited (the payload is read in Python: it may be sealed)
        jobs = db.execute("SELECT j.suggestion_id,j.rfc_message_id,j.payload,s.title FROM action_jobs j JOIN suggestions s ON s.id=j.suggestion_id "
                          "WHERE j.status='sent' ORDER BY j.updated_at DESC LIMIT 500").fetchall()
    except Exception:  # noqa: BLE001 - no outbox: the projects are enough
        jobs = []
    for j in jobs:
        try:
            payload = json.loads(j['payload'] or '{}')
        except (TypeError, ValueError):
            continue
        if payload.get('kind') != 'email':
            continue
        if (row['original_id'] and j['rfc_message_id'] == row['original_id']) or (
                row['thread_id'] and payload.get('thread_id') == row['thread_id'] and payload.get('account_id') == row['account_id']):
            out['awaited'] = {'suggestion_id': j['suggestion_id'], 'title': j['title']}
            break
    return out


def hint(db, event_id):
    """What a review sees on a delivery report: who it bounced for, whether it matters, and their other address."""
    rows = db.execute('SELECT address,kind,status FROM email_bounce_events WHERE event_id=?', (int(event_id),)).fetchall() if _table(db) else []
    out = []
    for r in rows:
        from machine.graph import core as graph
        person = graph.resolve(db, 'email:' + r['address'])
        item = {'address': r['address'], 'kind': r['kind'], 'person': person['name'] if person else None,
                'person_id': person['id'] if person else None, 'other_address': working(db, r['address'])}
        item.update(matters(db, event_id, r['address']))
        out.append(item)
    return out
