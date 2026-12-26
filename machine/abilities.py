"""A connection's two abilities: Brings in signals, and Can do things (docs/help/connections.md, Abilities).

- signals: it syncs. What comes in (mail, chats, events, doc comments) is read, reviewed and becomes to-dos.
- actions: the Machine may use it for a to-do: reads on demand (a doc's text, a search for a doc), and drafts that go
  out or change something (an email, a reply, a calendar change, a doc), each still only after the owner's OK.

A connection has the abilities its kind allows (capable): every one brings in signals; one that can send, reply, change
events or work with docs can also do things, unless it came from a Fleet grant (shared_connectors.received: someone
else's sign-in only reads; the owner's own one they share with a Fleet still does). One with both
gets a switch for each on its card (switchable), at least one of them on (both off is Disconnect). A chat's or
Intercom's replies answer what came in, so there only Can do things has a switch. Off is stored on the account
as "signals": false or "actions": false in config.json; a key that isn't there is on, so every connection from before
keeps what it did (no migration step). A connection with signals off is action-only: no sync runs, and its card shows no
sync counts. The card never says "Brings in signals" or "Can do things": each switch says what it does for that kind
of connection (labels: "Read mail", "Send emails you approve")."""
from __future__ import annotations
from machine import services
from machine.owner_error import OwnerError
from machine.shared_accounts import received
from timeutil import now

LAYER = 1  # a connection's two abilities, from its account

SIGNALS, ACTIONS = 'signals', 'actions'
OWN_READS = 'Read its updates'  # Brings in signals' words for a connector the owner added (no row in machine/services.py)
ABILITIES = (SIGNALS, ACTIONS)
REPLY_SERVICES = ('slack', 'whatsapp', 'telegram', 'signal', 'imessage', 'linkedin', 'x', 'teams')
DOC_SERVICES = ('docs', 'notion')  # pages and docs: read for a to-do, a reply to a comment and a write after the owner's OK (machine/sending/doc_writes.py)
TASK_APPS = services.of(flag='both')  # their sync copies to-dos there and closes them (machine/todos/task_sync.py)
OPT_IN = ('obsidian',)  # Can do things is off until the owner turns it on (its vault's notes, written after their OK)


def can_act(account):
    """Whether this kind of connection can do things at all (switch or not): send mail, reply in a chat, change a
    calendar, or work with docs. Never one from a Fleet grant; the owner's own one that they share still can."""
    from machine.sources import gog_docs  # noqa: PLC0415 - as below
    from machine.sending import calendar_writes  # noqa: PLC0415 - next_actions and calendar_writes import this module's callers
    import next_actions  # noqa: PLC0415
    if not isinstance(account, dict) or received(account) or gog_docs.reads_here(account):  # Read my Google Docs only reads
        return False
    service = account.get('service', 'gmail')
    return bool(next_actions.mail_account(account) or calendar_writes.writable(account) or service in REPLY_SERVICES
                or service in DOC_SERVICES or service in OPT_IN and (account.get('transport') != 'obsidian-sync' or account.get('adopted')) or service == 'linear' or service in TASK_APPS
                or service == 'intercom' and next_actions.intercom_replies_on(account))


def switchable(account):
    """The abilities the owner can turn off on this connection's card: none with one ability; with both, both, except
    where its actions answer what it brings in (chat and Intercom replies, and task apps' copies and closes, which
    follow their sync), and an Obsidian vault (its writes are read back by its sync), which keep signals on."""
    has = capable(account)
    if len(has) < 2:
        return []
    service = account.get('service', 'gmail')
    return [ACTIONS] if service in REPLY_SERVICES or service in ('intercom', *OPT_IN) or service in TASK_APPS else list(ABILITIES)


def capable(account):
    """The abilities this connection's kind has: signals always, actions where it can act."""
    return {SIGNALS, *([ACTIONS] if can_act(account) else [])}


def on(account, ability):
    """Whether the owner left this ability on: off only as an explicit false (a connection from before is on), and for
    OPT_IN's Can do things on only as an explicit true."""
    if ability == ACTIONS and isinstance(account, dict) and account.get('service') in OPT_IN:
        return ability in capable(account) and account.get(ability) is True
    return isinstance(account, dict) and ability in capable(account) and account.get(ability) is not False


def signals_on(account):
    """It syncs. Not capability-checked: every connection can bring in signals."""
    return isinstance(account, dict) and account.get(SIGNALS) is not False


def actions_on(account):
    return on(account, ACTIONS)


def labels(account):
    """{ability: its switch's words} for the abilities this connection has: what each lets The Machine do there, by its
    service (machine/services.py SWITCHES): 'Read mail', 'Send emails you approve'. English; the page translates."""
    row = services.SERVICES.get(account.get('service', 'gmail')) or {}
    out = {SIGNALS: row.get('reads') or OWN_READS}
    if ACTIONS in capable(account):
        out[ACTIONS] = row['does']
    return out


def view(account):
    """The card's abilities: which it has, which are on, their switches' words, and whether it gets switches (only with
    both)."""
    has = capable(account)
    return {'abilities': [a for a in ABILITIES if a in has], 'signals': signals_on(account),
            'actions': ACTIONS in has and actions_on(account), 'ability_switches': switchable(account),
            'ability_labels': labels(account)}


def check(account, values):
    """The owner's switches for this account, checked: {signals: bool, actions: bool}, both of the abilities it has,
    at least one on. Returns the account's new fields (False where off, None to drop the key: on). Raises ValueError.
    Turning Can do things on for a task app keeps when (writes_since): only what is decided from then on goes there."""
    switches = switchable(account)
    if not switches:
        raise OwnerError('This connection has one ability. To stop it, disconnect it.')
    if not isinstance(values, dict) or set(values) != set(ABILITIES) or not all(isinstance(values[a], bool) for a in ABILITIES):
        raise ValueError('Give signals and actions, each on or off')
    if not any(values.values()):
        raise OwnerError('Keep one on. To stop it, disconnect it.')
    if any(not values[a] for a in ABILITIES if a not in switches):
        raise OwnerError('What it brings in stays on here. To stop it, disconnect it.')
    out = {a: None if values[a] else False for a in ABILITIES}
    if account.get('service') in OPT_IN:
        out[ACTIONS] = values[ACTIONS]  # stored as it is: on only when turned on
    if account.get('service') in TASK_APPS and values[ACTIONS] and not actions_on(account):
        out['writes_since'] = now()
    return out


def refuse(config, account_id):
    """Why the Machine may not do things with this account (its Can do things is off), else None. Names the switch by
    its words on the card ("Send emails you approve")."""
    account = next((a for a in (config or {}).get('accounts') or () if a.get('id') == account_id), None)
    if account is None or not can_act(account) or actions_on(account):
        return None
    import i18n  # noqa: PLC0415
    from machine import names  # noqa: PLC0415
    return i18n.t('“{}” is off for {}. Turn it on under Connections first.', i18n.t(labels(account)[ACTIONS]),
                  names.account_name(account, (config or {}).get('accounts') or (), account_id))
