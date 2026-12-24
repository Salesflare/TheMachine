"""Delivery evidence for the owner's messages, used by the viewer, its refresh and the Inbox."""
from collections import defaultdict
from contextlib import closing
import json
from pathlib import Path
import sqlite3

from machine.chat_stores import signal_store
from machine.chat_stores import telegram_store
from machine.kinds import KINDS, of
from machine.sources import imessage, whatsapp_delivery

LAYER = 2
REFRESH_LIMIT = whatsapp_delivery.REFRESH_LIMIT
KINDS_WITH_RECEIPTS = frozenset(of(flag='receipts'))
MIRRORS = {
    'signal': (signal_store.DB_NAME, 'sent_at', """
        SELECT j.value->>0, CASE max(CASE WHEN r.read_at IS NOT NULL THEN 2
                                         WHEN r.delivered_at IS NOT NULL THEN 1 ELSE 0 END)
                           WHEN 2 THEN 'read' WHEN 1 THEN 'delivered' ELSE 'sent' END
        FROM json_each(?) j JOIN signal_messages m ON m.chat_id=j.value->>1 AND m.author='me' AND m.sent_at=j.value->>2
        LEFT JOIN signal_receipts r ON r.sent_at=m.sent_at AND (m.chat_id=r.sender_id OR m.chat_id GLOB 'g:*')
        WHERE m.from_me=1 AND m.deleted=0 GROUP BY j.key
    """),
    'telegram': (telegram_store.DB_NAME, 'message_id', """
        SELECT j.value->>0, CASE WHEN m.msg_id<=c.read_outbox_max_id THEN 'read' ELSE 'sent' END
        FROM json_each(?) j JOIN messages m ON m.chat_id=j.value->>1 AND m.msg_id=j.value->>2
        JOIN chats c ON c.id=m.chat_id WHERE m.from_me=1 AND m.deleted=0 AND c.skipped=''
    """),
}


def _linkedin(db, rows):
    checked, states = {}, {}
    for row, m in rows:
        account, event, conversation = row['account_id'], row['id'], m.get('conversation_id')
        key = (account, conversation)
        if key not in checked:
            checked[key] = db.execute("SELECT id FROM events WHERE account_id=? AND json_extract(metadata,'$.conversation_id')=? "
                                      "AND linkedin_seen_ms IS NOT NULL AND deleted=0 AND json_extract(metadata,'$.from_me')=1 "
                                      "ORDER BY occurred_at DESC,id DESC LIMIT 1", key).fetchone()
        if checked[key] and checked[key][0] == event:
            states[event] = 'read'
            continue
        job = m.get('sent_job') or (m.get('sent_echo') or {}).get('job') or m.get('linkedin_sent_job')
        mid = m.get('message_id')
        jobs = db.execute("SELECT payload FROM action_jobs WHERE status='sent' AND message_id=? "
                          "UNION SELECT payload FROM action_jobs WHERE status='sent' AND id=?", (mid, job))
        for (payload,) in jobs:
            action = json.loads(payload or '{}')
            if action.get('kind') == 'linkedin' and action.get('account_id') == account:
                states[event] = 'sent'
                break
    return states


def for_messages(db, accounts, rows):
    """Only rows with positive evidence get a state. No mirror is opened for a shared account."""
    own = {a['id']: a for a in accounts if not a.get('shared')}
    mirrors, whats, linkedin, apple = defaultdict(list), [], [], {}
    for row in rows:
        kind, account = row['kind'], row['account_id']
        if kind not in KINDS_WITH_RECEIPTS or account not in own:
            continue
        service = KINDS[kind]['service']
        if own[account].get('service') != service:
            continue
        raw = row['metadata']
        m = raw if isinstance(raw, dict) else json.loads(raw or '{}')
        if m.get('from_me') is not True:
            continue
        if service == 'whatsapp':
            whats.append(row)
        elif service == 'linkedin':
            linkedin.append((row, m))
        elif service == imessage.SERVICE and m.get('message_id'):
            apple[str(m['message_id'])] = row['id']  # what Messages on the Mac said of it (imessage_receipts)
        elif service in MIRRORS and own[account].get('store'):
            ident = m.get(MIRRORS[service][1])
            if m.get('chat_id') and type(ident) is int:
                mirrors[account, service].append((row['id'], str(m['chat_id']), ident))
    states = {**whatsapp_delivery.for_messages(db, accounts, whats), **_linkedin(db, linkedin)}
    if apple:
        mine = [a for a, v in own.items() if v.get('service') == imessage.SERVICE]
        states.update({apple[guid]: state for guid, state in imessage.receipts(db, mine, sorted(apple)).items() if state != 'failed'})
    for (account, service), keys in mirrors.items():
        name, _, query = MIRRORS[service]
        try:
            path = (Path(own[account]['store']).expanduser() / name).absolute()
            with closing(sqlite3.connect(path.as_uri() + '?mode=ro', uri=True, timeout=.15)) as mirror:
                states.update(mirror.execute(query, (json.dumps(keys),)))
        except (OSError, sqlite3.Error):
            pass  # missing, busy or pre-receipt mirror: unknown
    return states
