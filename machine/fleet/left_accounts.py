"""The accounts the owner disconnected: what they brought in stays, so leaving a Work Fleet later can still tell whose it is
(work_removal.py). onboarding.save, which every disconnect goes through (the dashboard's and a hosted Machine's account
page), notes each in config.json's `left_accounts`: its id, service, address and Work or Personal marking. Never a
secret, nor anything it read. No table.

A note is only ever added, under a key of its own: the running app takes a new key without a restart
(machine/app/workers.live_changes)."""
from __future__ import annotations

import json

import google_api

FIELDS = ('id', 'service', 'email', 'handle', 'owner_emails', 'boundary', 'boundary_by')


def note(before, config):
    """config is about to replace the file `before` (its text): the accounts that go are noted in it."""
    try:
        accounts = google_api.upgrade(json.loads(before)).get('accounts') or []
    except (ValueError, AttributeError):
        return
    stay = {a.get('id') for a in config.get('accounts') or [] if isinstance(a, dict)}
    for account in accounts:
        if not isinstance(account, dict) or not account.get('id') or account['id'] in stay:
            continue
        said = {k: account[k] for k in FIELDS if account.get(k)}
        kept = config.setdefault('left_accounts', {})
        if said not in kept.values():
            n = sum(1 for v in kept.values() if isinstance(v, dict) and v.get('id') == said['id'])
            kept[f"{said['id']}#{n + 1}" if n else said['id']] = said  # its name was used again since: both stay


def notes(config):
    """The accounts noted, as they were, without those connected under the same id now."""
    here = {a.get('id') for a in config.get('accounts') or [] if isinstance(a, dict)}
    found = config.get('left_accounts')
    return [n for n in (found.values() if isinstance(found, dict) else ()) if isinstance(n, dict) and n.get('id') and n['id'] not in here]


def drop(config, ids):
    """What these brought in went: so do their notes."""
    kept = {k: n for k, n in (config.get('left_accounts') or {}).items() if not (isinstance(n, dict) and n.get('id') in ids)}
    if kept:
        config['left_accounts'] = kept
    else:
        config.pop('left_accounts', None)


def stored(db):
    """{account id: service} of the connections with messages here, disconnected ones too. Not The Machine's own notes,
    this computer's or the owner's orders."""
    from machine import services  # noqa: PLC0415 - not on the installer's path
    from machine.kinds import KINDS  # noqa: PLC0415
    found = {}
    for account, kind in db.execute('SELECT DISTINCT account_id,kind FROM events WHERE deleted=0 ORDER BY 1,2'):
        service = (KINDS.get(kind) or {}).get('service')
        if (services.SERVICES.get(service) or {}).get('group') and service != 'shop':
            found.setdefault(account, service)
    return found
