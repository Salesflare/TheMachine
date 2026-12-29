"""Connections, Disconnected lately: the connections the owner disconnected, those whose data is still here, and those whose data is
being deleted (machine/connection_data.py, which writes the note read here)."""
from __future__ import annotations

import json
from pathlib import Path

from machine import names, services
from machine.fleet import left_accounts
from machine.kinds import CARD, KINDS

NOTE = 'connection-deletions.json'  # next to the database: what was asked and is not done yet
# Filed under the mailbox they were placed on, but no connection brought them in: the owner's or The Machine's own
OWN = tuple(kind for kind, row in KINDS.items() if row['family'] == CARD and not row['service'])


def folder(config):
    return Path(config['database']).expanduser().parent


def items(config):
    """What was asked and is not done yet, oldest first."""
    try:
        found = json.loads((folder(config) / NOTE).read_text())
    except (OSError, ValueError, KeyError, TypeError):
        return []
    return [i for i in found if isinstance(i, dict) and i.get('id') and i.get('accounts')] if isinstance(found, list) else []


def _service(account):
    return account.get('service') or 'gmail'


def left(db, config):
    """The disconnected connections whose messages are still here: left_accounts' newest note of each id, or its id and service for
    one from before notes. Not one that is being deleted, The Machine's own notes or the owner's orders."""
    here = {a.get('id') for a in config.get('accounts') or [] if isinstance(a, dict)} | {i for x in items(config) for i in x['accounts']}
    notes = {n['id']: n for n in left_accounts.everyone(config)}
    found = {}
    for account, kind in db.execute('SELECT account_id,kind FROM kinds_held ORDER BY 1,2').fetchall():
        service = (KINDS.get(kind) or {}).get('service')
        if account in here or account in found or kind in OWN or service == 'shop':
            continue
        if account not in notes and not (services.SERVICES.get(service) or {}).get('group'):
            continue
        if db.execute('SELECT 1 FROM events WHERE account_id=? AND kind=? LIMIT 1', (account, kind)).fetchone():
            found[account] = notes.get(account) or {'id': account, 'service': service}
    return list(found.values())


def rows(db, config, receipts, t=None):
    """Connections, Disconnected lately: names.disconnected_rows, and one row per disconnected connection whose data is still here
    (`account`: Delete data) or is being deleted (state 'deleting', with `done` of `total`). A sign-in's receipt that is the
    same account folds into its row."""
    out = names.disconnected_rows(receipts, t)
    made = []
    for account in left(db, config):
        service = services.SERVICES.get(_service(account)) or {}
        provider = names.SIGNINS.get(str(service.get('signin') or ''))
        card = names.account_card(account, [account], t=t)
        said = next((r for r in out if r['state'] == 'removed' and r['mark'] == provider
                     and str(account.get('email') or '').casefold() in (r['card_title'].casefold(), '')), None)
        if said:
            said['folded'] = True
        made.append({**card, 'mark': _service(account), 'provider_name': service.get('short') or card['card_title'], 'group': service.get('group') or 'other',
                     'state': 'removed', 'at': account.get('at') or (said or {}).get('at') or '', 'account': account['id']})
    for item in items(config):
        if item['state'] == 'deleting':
            made.append({**item['card'], 'state': 'deleting', 'at': item['at'], 'done': item.get('done', 0), 'total': item.get('total', 0)})
    out = [{k: v for k, v in r.items()} for r in out if not r.get('folded')]
    return sorted([*out, *made], key=lambda r: r['at'], reverse=True)


def card(account):
    """How its row reads while it is deleted, when nothing else here can say whose it was."""
    service = services.SERVICES.get(_service(account)) or {}
    made = names.account_card(account, [account])
    return {**made, 'mark': _service(account), 'provider_name': service.get('short') or made['card_title'], 'group': service.get('group') or 'other'}
