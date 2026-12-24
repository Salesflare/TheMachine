"""A delivery report read from a mail: who it is about and whether the address is gone or only full for now. Plain code over the
message, for the mail sources; machine/people/bounces.py records what it says."""
from __future__ import annotations

import base64
import datetime as dt
import email.parser
import email.policy
import email.utils
import json
import re

from machine.text import mime_parts

LAYER = 0  # a message in, a report out

MAIL_KINDS = ('gmail.message',)
SOFT_PERMANENT = ('2.2', '3.4')  # x.2.2 mailbox full, x.3.4 message too large: about this message, not the address
SYSTEM = re.compile(r'^(?:mailer-daemon|mail-daemon|postmaster|microsoftexchange[0-9a-f]{32})@', re.I)
STATUS = re.compile(r'^([245])\.(\d{1,3})\.(\d{1,3})$')
ADDRESS = re.compile(r'(?:(?<![A-Za-z0-9.!#$%&\'*+/=?^_`{|}~-])[A-Za-z0-9.!#$%&\'*+/=?^_`{|}~-]+|[A-Za-z0-9.!#$%&\'*+/=?^_`{|}~-]{1,64})@[A-Za-z0-9-]+(?:\.[A-Za-z0-9-]+)+')
CODE = re.compile(r'\b([245]\.\d{1,3}\.\d{1,3})\b')
FIELD = re.compile(r'^(final-recipient|original-recipient|action|status|diagnostic-code)\s*:\s*(.*)$', re.I)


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
