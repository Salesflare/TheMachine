"""The accounts the owner disconnected: what they brought in stays, so leaving a Work Fleet later can still tell whose it is
(machine/work_removal.py). onboarding.save, which every disconnect goes through (the dashboard's and a hosted Machine's account
page), notes each in config.json's `left_accounts`: its id, service, who it is there (address, workspace, user) and Work
or Personal marking, where its chats' own store is (WhatsApp) and when. Never a secret, nor anything it read. No table.

A note is only ever added, under a key of its own: the running app takes a new key without a restart
(machine/app/workers.live_changes). `order` says which came last; `own`, that all kept under its id is that account's.

An id's history is one account's: a new connection takes an id with history only when it is that same account (settle)."""
from __future__ import annotations

import contextlib
import functools
import json
import sqlite3
from pathlib import Path

from machine.sources import google_api
import timeutil

WHO = ('team_id', 'user_id', 'workspace_id', 'workspace', 'admin_id', 'member_id', 'stripe_account', 'identity_sha256', 'login', 'node_id')
FIELDS = ('id', 'service', 'email', 'signin', 'handle', 'owner_emails', 'calendar_id', *WHO, 'brand_ids', 'boundary', 'boundary_by', 'store')
NEW = 'new_id'  # on an account onboarding.new_account just made, until settle
OWN = 'own_id'  # on a connected account: its id held no other account's messages when it was connected


def _said(account, field):
    return str(account.get(field) or '').strip().lower()


def same(one, other):
    """Whether two connections are one account at the service: who it says it is there, else its address."""
    if (one.get('service') or 'gmail') != (other.get('service') or 'gmail') or _said(one, 'calendar_id') != _said(other, 'calendar_id'):
        return False
    brands = [set(a.get('brand_ids') or ()) for a in (one, other)]
    if all(brands):  # Trakkr says no more of itself than the brands it follows
        return bool(brands[0] & brands[1])
    both = [f for f in WHO if _said(one, f) and _said(other, f)]
    if both:
        return all(_said(one, f) == _said(other, f) for f in both)
    mine, theirs = ({_said(a, f) for f in ('email', 'signin', 'handle')} - {''} for a in (one, other))
    return bool(mine & theirs)


def everyone(config):
    """Every note, oldest first."""
    found = config.get('left_accounts')
    return sorted((n for n in (found.values() if isinstance(found, dict) else ()) if isinstance(n, dict) and n.get('id')), key=lambda n: n.get('order') or 0)


def asked(config, sql, *args):
    """The rows, none when there is no database yet, None when it can't be read."""
    path = Path(str(config.get('database') or '')).expanduser()
    if not config.get('database') or not path.is_file():
        return []
    try:
        with contextlib.closing(sqlite3.connect(path, timeout=5)) as db:
            return db.execute(sql, args).fetchall()
    except sqlite3.Error:
        return None


def brands(config, account):
    """The brands a Trakkr connection is known to read (connectors/trakkr.py, by their keys): those it said when it was connected and those it
    brought in. None when its messages can't be read now."""
    rows = asked(config, "SELECT source_id FROM events WHERE account_id=? AND source_id>='trend:' AND source_id<'trend;'", account.get('id'))
    return None if rows is None else {r[0].removeprefix('trend:') for r in rows} | set(account.get('brand_ids') or ())


def _used(config, account_id):
    """Whether messages are kept under this id; None when they can't be read."""
    rows = asked(config, 'SELECT 1 FROM events WHERE account_id=? LIMIT 1', account_id)
    return None if rows is None else bool(rows)


def made(account, named):
    """An account onboarding.new_account just made, maybe from another one here. named: its id was given, not chosen."""
    return {**{k: v for k, v in account.items() if k != OWN}, **({} if named else {NEW: True})}


def settle(config, account):
    """A new connection, now that it is known who it is: another id when its own has the history of another account, or of
    one nobody can tell (disconnected before notes existed). The same account goes on under the id it had last, also one
    with a number or from another area: what it reads again is the message already here, never a second one. Its own
    entry keeps that the id held nothing but its own then (OWN)."""
    if not account.pop(NEW, None):
        return
    notes = everyone(config)
    here = {a.get('id') for a in config.get('accounts') or [] if isinstance(a, dict) and a is not account}
    had = {}  # id -> its notes, for the ids no other account was ever noted under; the one it had last comes last
    for note in notes:
        if note['id'] not in here:
            had[note['id']] = [*had.pop(note['id'], ()), note]
    had = {i: found for i, found in had.items() if all(same(n, account) for n in found)}
    used = any(n['id'] == account['id'] for n in notes) or _used(config, account['id'])
    own = [i for i, found in had.items() if all(n.get('own') for n in found)]
    if own or (had and used):  # an id that may hold more than this account's: only when the new one is not free either
        account['id'] = own[-1] if own else account['id'] if account['id'] in had else list(had)[-1]
        if own:
            account[OWN] = True
        return
    taken = here | {n['id'] for n in notes}
    base, number = account['id'], 2
    while used:
        account['id'], number = f'{base}-{number}', number + 1
        used = account['id'] in taken or _used(config, account['id'])
    if used is not None:  # None: the messages can't be read now, so nobody knows
        account[OWN] = True


def free(config, base):
    """An id like `base` that no account has, was ever noted under or left a message under; None when that can't be read now."""
    taken, name, number = {a.get('id') for a in [*(config.get('accounts') or []), *everyone(config)] if isinstance(a, dict)}, base, 2
    while True:
        used = _used(config, name)
        if used is None or not used and name not in taken:
            return None if used is None else name
        name, number = f'{base}-{number}', number + 1


def settles(check):
    """onboarding.check: every connect reads the new account once before it uses its id, and some learn there who it is."""
    @functools.wraps(check)
    def checked(config, account):
        try:
            return check(config, account)
        finally:
            settle(config, account)
    return checked


def _own(account, before):
    """Whether all that is kept under this account's id came from this account: its id held nothing when it was connected
    (settle), and only this same account ever came back under it. One connected before that was kept: not known."""
    return bool(account.get(OWN)) and all(n.get('own') and same(n, account) for n in before)


def saving(before, config, by):
    """config is about to replace the file `before` (its text, None for a first one): the accounts the owner takes out
    are noted in it."""
    for account in config.get('accounts') or []:
        if isinstance(account, dict) and account.get(NEW):
            settle(config, account)  # one saved without a check
    try:
        accounts = google_api.upgrade(json.loads(before)).get('accounts') or [] if before is not None and by == 'owner' else []
    except (ValueError, AttributeError):
        return
    stay = {a.get('id') for a in config.get('accounts') or [] if isinstance(a, dict)}
    for account in accounts:
        if not isinstance(account, dict) or not account.get('id') or account['id'] in stay:
            continue
        notes, kept = everyone(config), config.setdefault('left_accounts', {})
        earlier = [n for n in notes if n['id'] == account['id']]
        note = {k: account[k] for k in FIELDS if account.get(k)}
        note['order'], note['at'] = max((n.get('order') or 0 for n in notes), default=0) + 1, timeutil.stamp()
        if _own(account, earlier):
            note['own'] = True
        kept[f"{account['id']}#{len(earlier) + 1}" if earlier else account['id']] = note


def take(config, ids):
    """Ids whose data is being deleted (machine/connection_data.py): a note that says nothing of whose they were, so no account
    connected meanwhile gets one (settle, free) and loses what it brings in."""
    notes, kept = everyone(config), config.setdefault('left_accounts', {})
    last = max((n.get('order') or 0 for n in notes), default=0)
    for number, account_id in enumerate(ids, 1):
        kept[account_id] = {'id': account_id, 'order': last + number}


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
