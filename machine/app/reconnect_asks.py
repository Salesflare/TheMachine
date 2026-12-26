"""Reconnect to add something: an account signed in before a newer feature asked for more (Outlook's colleague and
contact photos), now that its sign-in service offers it. One to-do per account and feature in For you, in the account's
area, in words that fit the account (a personal Outlook.com one has no colleagues: only its contacts' photos):
Reconnect leads and opens that account's sign-in (a hosted Machine's own, or a paired self-hosted one's); it closes itself as done once the sign-in has what the feature
needs, and Not needed closes it for good. Created once, never again, and never pushed or mailed: it waits on the dashboard.

Whoever finds out what a sign-in lacks notes it here (note), only for what its sign-in service offers now (a broker's
`offered`), so nothing asks before the service can grant it: ms_photos.check for Outlook, and Intercom's sync for its
contacts (intercom: the app The Machine reads them since 2026-12, so a workspace that approved it before must approve it
again; asked only once a lookup is refused, never of every account). The enrichment worker then makes the to-dos (todos).
Only a connector from a Fleet grant (shared_connectors.received: someone else's sign-in) is never asked; the owner's own
one that they share with a Fleet is theirs to reconnect, and is asked like any other.
A new kind of ask is a key in PROVIDERS with its title() and summary()."""
from __future__ import annotations

import sqlite3

from machine import i18n
from machine.sources import ms_graph
from machine.shared_accounts import received
from machine.store.machine_cards import RECONNECT_KIND, reconnect_reword, reconnect_source, reconnected
from machine import todo_states

OUTLOOK_PHOTOS = 'outlook-photos'
INTERCOM_CONTACTS = 'intercom-contacts'
PROVIDERS = {OUTLOOK_PHOTOS: 'microsoft', INTERCOM_CONTACTS: 'intercom'}  # the hosted sign-in its Reconnect opens (the dashboard's data-hosted-reconnect)


def personal(ask, account):
    """An Outlook.com account (not Microsoft 365): it has no colleagues, so reconnecting brings only its contacts' photos
    (ms_photos.check never asks it for colleagues)."""
    return PROVIDERS.get(ask) == 'microsoft' and ms_graph.personal(account or {})


def title(ask, own=False):
    """The to-do's title in the owner's language: what reconnecting brings, never a bare "Reconnect". own: a personal
    account's (personal)."""
    if ask == OUTLOOK_PHOTOS and own:
        return i18n.t('Reconnect Microsoft to show your contacts’ photos')
    return {OUTLOOK_PHOTOS: i18n.t('Reconnect Microsoft to show your colleagues’ and contacts’ photos'),
            INTERCOM_CONTACTS: i18n.t('Reconnect Intercom to show your customers’ names')}.get(ask, '')


def summary(ask, email, own=False):
    """The to-do's one line under its title: which account, and why."""
    if ask == OUTLOOK_PHOTOS and own:
        return i18n.t('Reconnect {} to show your contacts’ photos. Read-only.', email)
    return {OUTLOOK_PHOTOS: i18n.t('Reconnect {} to show colleagues’ and contacts’ photos. Read-only.', email),
            INTERCOM_CONTACTS: i18n.t('Intercom can’t read contacts, so conversations show Unknown sender. Reconnect {} to fix it. '
                                      'Read-only.', email)}.get(ask, '')


def ensure(db):
    db.execute('CREATE TABLE IF NOT EXISTS reconnect_asks(account TEXT NOT NULL, ask TEXT NOT NULL, since TEXT NOT NULL, '
               'checked_at TEXT NOT NULL, PRIMARY KEY(account, ask))')


def note(db, account, ask, missing, at):
    """What a check of the account's sign-in found: `missing` (what its service offers and it lacks) keeps or starts the
    ask; nothing missing ends it, and its open to-do closes itself as done."""
    ensure(db)
    if missing:
        db.execute('INSERT INTO reconnect_asks(account,ask,since,checked_at) VALUES(?,?,?,?) '
                   'ON CONFLICT(account,ask) DO UPDATE SET checked_at=excluded.checked_at', (account, ask, at, at))
        return
    db.execute('DELETE FROM reconnect_asks WHERE account=? AND ask=?', (account, ask))
    reconnected(db, account, ask, at)


def intercom(store, config, at):
    """Intercom's contacts, as each own account's last sync found them (its checkpoint's `contacts`, connectors/intercom.py):
    refused keeps or starts the ask, read ends it. An account whose sync looked no contact up yet is left as it is."""
    for account in config.get('accounts') or []:
        if not isinstance(account, dict) or account.get('service') != 'intercom' or received(account) or not account.get('id'):
            continue
        found = (store.checkpoint(account['id']) or {}).get('contacts')
        if found in ('refused', 'read'):
            with store.connect() as db:
                note(db, account['id'], INTERCOM_CONTACTS, found == 'refused', at)


def todos(store, config):
    """A to-do for each open ask of the owner's own accounts still here (never one from a Fleet grant), once ever per
    account and ask (Store.machine_card): one closed as done or Not needed never comes back. Returns how many are new."""
    own = {a['id']: a for a in config.get('accounts') or [] if isinstance(a, dict) and a.get('id') and not received(a)}
    try:
        with store.connect() as db:
            ensure(db)
            rows = db.execute('SELECT r.account,r.ask FROM reconnect_asks r WHERE NOT EXISTS(SELECT 1 FROM events e WHERE e.kind=? '
                              "AND e.source_id='reconnect:'||r.ask||':'||r.account) ORDER BY r.since", (RECONNECT_KIND,)).fetchall()
            reword(db, own)
    except sqlite3.Error:
        return 0
    made = 0
    for account_id, ask in rows:
        account, provider = own.get(account_id), PROVIDERS.get(ask)
        if not account or not provider or not title(ask):
            continue
        email, mine = str(account.get('email') or ''), personal(ask, account)
        made += store.machine_card(account_id, RECONNECT_KIND, reconnect_source(account_id, ask), title(ask, mine), summary(ask, email, mine),
                                   summary(ask, email, mine), {'ask': ask, 'provider': provider, 'email': email}, quiet=True)
    return made


def reword(db, own):
    """An open to-do whose words no longer fit what reconnecting brings (one that asked a personal account for its
    colleagues' photos) gets the right ones, in place, unless the owner renamed it."""
    for card, account_id, source, old in db.execute(
            "SELECT s.id,e.account_id,e.source_id,s.title FROM suggestions s JOIN events e ON e.id=json_extract(s.event_ids,'$[0]') "
            f"WHERE e.kind=? AND s.status IN {todo_states.sql(todo_states.NOT_STARTED)} AND coalesce(s.title_source,'')!='user'", (RECONNECT_KIND,)).fetchall():
        ask, account = str(source).split(':')[1], own.get(account_id)
        if not account or not title(ask):
            continue
        mine = personal(ask, account)
        new, line = title(ask, mine), summary(ask, str(account.get('email') or ''), mine)
        if new[:90] != old:
            reconnect_reword(db, card, new, line)
