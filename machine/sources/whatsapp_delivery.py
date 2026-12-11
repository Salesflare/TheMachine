"""Read known outgoing states from send acknowledgments and the local WhatsApp mirror."""
from collections import defaultdict
from contextlib import closing
import hashlib
import json
from pathlib import Path
import sqlite3

REFRESH_LIMIT = 150  # the newest rendered messages that can still advance, in one refresh URL
STATES = {0: 'sent', 1: 'delivered', 2: 'read'}


def ack_key(account, provider_id):
    """Scope an outbox server acknowledgment to the account and provider message id."""
    if provider_id and provider_id.startswith('whatsapp:'):
        return hashlib.sha256(json.dumps([account, provider_id]).encode()).hexdigest()
    return None


def for_messages(db, accounts, rows):
    """{event id: state} of outgoing WhatsApp messages with evidence."""
    stores = {a['id']: a['store'] for a in accounts if a.get('service') == 'whatsapp' and a.get('store') and not a.get('shared')}
    states, keys, acks = {}, defaultdict(list), {}
    for row in rows:
        if row['kind'] != 'whatsapp.message':
            continue
        m = row['metadata']
        m = m if isinstance(m, dict) else json.loads(m or '{}')
        if m.get('from_me') is not True or not m.get('message_id'):
            continue
        account = row['account_id']
        acks[row['id']] = ack_key(account, 'whatsapp:' + str(m['message_id']))
        if account in stores and m.get('chat_id'):
            keys[account].append((row['id'], m['chat_id'], m['message_id']))
    if acks:
        confirmed = {r[0] for r in db.execute('SELECT a.whatsapp_ack FROM json_each(?) j '
                                              'JOIN action_jobs a ON a.whatsapp_ack=j.value', (json.dumps(list(acks.values())),))}
        states = {event: 'sent' for event, key in acks.items() if key in confirmed}
    for account, messages in keys.items():
        try:
            path = (Path(stores[account]).expanduser() / 'wacli.db').absolute()
            with closing(sqlite3.connect(path.as_uri() + '?mode=ro', uri=True, timeout=.15)) as mirror:
                for event, state in mirror.execute('''
                    SELECT json_extract(j.value,'$[0]'), d.state
                    FROM json_each(?) j JOIN message_delivery d
                    ON d.chat_jid=json_extract(j.value,'$[1]') AND d.msg_id=json_extract(j.value,'$[2]')
                ''', (json.dumps(messages),)):
                    if state in STATES:
                        states[event] = STATES[state]
        except (OSError, sqlite3.Error):
            pass  # old or temporarily unavailable mirror; no guess at delivery
    return states
