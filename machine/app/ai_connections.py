"""What a connected AI learns about the owner's sources (list_connections, machine/app/ai_access.py; docs/ai-connections.md): the ones
they connected, each with how it is doing (connection_state.py), and the ones this Machine can add.

Only the owner's own connections in the connection's area, never one shared with them from a Fleet, their browsing
history or the Machine's own log. A connection limited to Work or Personal isn't told there are others: `area` says what
it sees, and `available` is the same list for everyone. Never an error code, a path or a setting."""
import datetime as dt

from machine import ai_access
from machine.graph import core as graph
from machine import i18n
from machine import own_addresses
from machine import timeutil
from machine import names, services
from machine import connection_state

OURS = 'gateway'  # The Machine's own log: no source of the owner's


def as_is(text, *args):
    return i18n.fill(text, args)


def own(app, ids):
    """The owner's own connections among these account ids."""
    return [a for a in own_addresses.own_accounts(app.config) if a.get('id') in ids and names.account_service(a) != OURS]


def local(stamp):
    try:
        at = dt.datetime.fromisoformat(str(stamp).replace('Z', '+00:00'))
    except ValueError:
        return None
    return at.astimezone(timeutil.local_tz()).isoformat(timespec='minutes')


def called(account, accounts):
    """The connection's name as its card has it, marked as text from others unless it is the owner's address or the
    service's name."""
    title, service = names.card_title(account, accounts, t=as_is), names.service_name(names.account_service(account)) or ''
    ours = title == account.get('email') or title.startswith(service) and title[len(service):].strip().isdigit() or title in (service, *names.UNNAMED.values())
    return title if ours else ai_access.untrusted(title, 'connection')


def name_keys(account, accounts):
    """The display name as listed, with or without its untrusted wrapper."""
    return {called(account, accounts).casefold(), names.card_title(account, accounts, t=as_is).casefold()}


def connected(app, db, accounts):
    import onboarding
    out = []
    by_id = {a['id']: a for a in accounts}
    for view in app.store.connector_views(db, accounts):
        account = by_id[view['id']]
        state = connection_state.of(view, account, as_is)
        since, progress = state['since'] and local(state['since']), connection_state.progress(view)
        out.append({'id': account['id'], 'service': onboarding.connect_name(account), 'name': called(account, accounts),
                    'area': graph.account_side(account), 'group': view.get('group') or 'other', 'state': state['code'],
                    'says': state['words'], **({'since': since} if since else {}), **({'progress': progress} if progress else {})})
    return out


def way_in(source, paired, hosted):
    """(how, whether it can be added now) for a source of + Add: signin (at its provider), key (a key or password typed
    on the Machine's page), code (a code or QR code), app (from The Machine's phone or desktop app, or the browser extension) or
    address (a public address). One that only signs in through the account needs a self-hosted Machine paired with it."""
    service, form = source['service'], source.get('form') or {}
    if added := services.SERVICES.get(service, {}).get('connect'):
        return added, True
    if source.get('hosted_signin') or source.get('signin') and paired and not source.get('signin_off'):
        return 'signin', True
    if source.get('broker'):
        return 'signin', hosted
    if form.get('secret'):
        return 'key', True
    return ('signin' if source.get('signin') or source.get('account_page') or form.get('browser') else 'address'), True


def available(app):
    """The sources this Machine can add, as + Add lists them (connect.ConnectApp.connect_catalog)."""
    hosted, paired = str(app.config.get('manage_url') or '').startswith('https://'), getattr(app, 'fleet', None) is not None
    out = []
    for source in app.connect_catalog():
        if source['service'] == OURS or source.get('via'):
            continue
        how, can_add = way_in(source, paired, hosted)
        out.append({'service': source['name'], 'name': source['label'], 'group': source.get('group') or 'other', 'brings': source.get('what'),
                    'how': how, 'can_add': can_add, **({} if can_add or paired or hosted else {'needs': 'Pair this Machine with an account first'})})
    return out


def listed(app, connection, service=None, group=None):
    """list_connections' answer. service: a source by its name or key ("whatsapp", "Google Calendar")."""
    ids, want = app.ai_accounts(connection)
    asked = ' '.join(str(service or '').replace('_', ' ').split()).casefold()
    plain = lambda text: str(text or '').replace('_', ' ').casefold()
    offers = [x for x in available(app) if (not group or x['group'] == group) and (not asked or asked in (plain(x['service']), plain(x['name'])))]
    with app.store.connect() as db:
        have = connected(app, db, own(app, ids))
    keys = {x['service'] for x in offers}
    have = [x for x in have if (not group or x['group'] == group) and (not asked or x['service'] in keys or asked == plain(x['service']))]
    return {'area': want or 'both', 'connected': have, 'available': offers}
