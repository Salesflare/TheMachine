"""One connection per account at a service (2026-12: a Notion workspace signed in to again a few weeks later became a
second connection, and every page, comment and task came in twice).

A new sign-in to an account that is connected already renews that connection (renewed, from onboarding.connect): its id,
its Work or Personal and its settings stay, only the sign-in is new.

A Notion workspace that is here twice from before becomes one at the next start (join_doubles): the older connection stays,
with the sign-in of the one that read last. What both read is kept once, the older one's copy, and every to-do, draft and
decision stays (Store.join_account). Not while an approved send still has to go out through the newer one: that send
goes first, as it was approved, and the next start joins them."""
import json
import logging
from pathlib import Path

import timeutil
from machine.fleet import left_accounts
from machine.shared_accounts import received

LOG = logging.getLogger('personal-assistant')
# What tells the workspace, where the person is the same one in every workspace: without it nobody can say it is the same
PLACE = {'notion': 'workspace_id'}
JOINED = ('notion',)  # names its messages by the page or comment itself, so both connections' copies are known as one
# What a new sign-in says of itself; everything else on a connection is the owner's or the first one's
SIGNIN = ('transport', 'email', 'handle', 'region', 'workspace_name', 'member_name', 'member_email', *left_accounts.WHO)


def same(one, other):
    """Whether two connections of the owner's own read one account."""
    if received(one) or received(other) or one.get('id') == other.get('id'):
        return False
    place = PLACE.get(one.get('service'))
    if place and not (one.get(place) and other.get(place)):
        return False
    if one.get('service') == other.get('service') == 'trello':  # a board is what is connected there
        return bool(one.get('board')) and one.get('board') == other.get('board')
    return left_accounts.same(one, other)


def twin(config, account):
    """The connection already here that reads the same account as this one, the oldest first, else None."""
    return next((a for a in config.get('accounts') or [] if isinstance(a, dict) and not a.get('retired') and (same(a, account) or _same_brand(config, a, account))), None)


def _same_brand(config, kept, account):
    """A Trakkr connection from before one said whose it is (connectors/trakkr.py check): its overview of that brand is here."""
    brand = account.get('workspace_id')
    return bool(brand) and kept.get('service') == account.get('service') == 'trakkr' and kept.get('id') != account.get('id') and not received(kept) \
        and bool(left_accounts.asked(config, 'SELECT 1 FROM events WHERE account_id=? AND source_id=? LIMIT 1', kept['id'], 'trend:' + brand))


def key_file(config, account):
    """Where this connection's key or sign-in is kept, else None."""
    place = (config.get('credentials') or {}).get(account.get('credential') or '')
    return Path(place).expanduser() if place else None


def _used(config, account):
    """Whether another connection reads with this one's key."""
    return any(a.get('id') != account.get('id') and a.get('credential') == account.get('credential') for a in config.get('accounts') or [])


def renewed(config, kept, new, write):
    """`kept` with the sign-in of `new`: in kept's own key file, or in the new one's when kept has none of its own. The key
    file left over goes. write: onboarding.write_private. Changes config's credentials, not its accounts."""
    out = json.loads(json.dumps(kept))
    out.update({k: new[k] for k in SIGNIN if new.get(k)})
    old, fresh = key_file(config, kept), key_file(config, new)
    if not fresh or not fresh.is_file():
        return out
    if old and old.is_file() and not kept.get('credential_variable') and not _used(config, kept) and old != fresh:
        write(old, fresh.read_text())
        if not _used(config, new):
            config['credentials'].pop(new['credential'], None)
            fresh.unlink()
        return out
    out['credential'] = new['credential']
    for field in ('credential_variable', 'connection_id'):
        out.pop(field, None)
        if new.get(field):
            out[field] = new[field]
    return out


def signed_in(config, account, existing, chosen, browser, write):
    """(account, whether it was here) for one that onboarding.connect just checked: connected already, it is that connection,
    signed in again. chosen: an id was given for it, or its service has its own way in. browser: it is signed in to there."""
    if not existing and not chosen and not browser and (kept := twin(config, account)):
        account, existing = renewed(config, kept, account, write), True
    if existing and account.get('service') == 'notion':  # more pages may have been picked: history walks once more
        account['connected_at'] = timeutil.stamp()
    return account, existing


def doubles(config):
    """[(the connection that stays, the one that goes)] in this config: each older one with its newer ones."""
    accounts = [a for a in config.get('accounts') or [] if isinstance(a, dict) and a.get('service') in JOINED and not a.get('retired')]
    found, gone = [], set()
    for i, kept in enumerate(accounts):
        for new in accounts[i + 1:]:
            # one shared with a Fleet is known there by its id
            if kept['id'] not in gone and new['id'] not in gone and not kept.get('shared') and not new.get('shared') and same(kept, new):
                found.append((kept, new))
                gone.add(new['id'])
    return found


def join_doubles(app):
    """Every double (doubles) becomes one, at a start, before anything reads. Returns how many."""
    if not getattr(app, 'config_path', None) or not doubles(app.config):
        return 0
    import onboarding  # noqa: PLC0415 - only for a double
    from machine.fleet import shared_connectors  # noqa: PLC0415 - only for a double
    config, done = onboarding.load(app.config_path), 0
    for kept, new in doubles(config):
        newest = app.store.join_account(new['id'], kept['id'], shared_connectors.OWN_HISTORY)
        if newest is None:
            LOG.info('double connection waits for its sends account=%s into=%s', new['id'], kept['id'])
            continue
        one = {**(renewed(config, kept, new, onboarding.write_private) if newest else kept), 'connected_at': timeutil.stamp()}  # what only one of them saw comes in too
        if one.get('signals') is False and new.get('signals') is not False:  # one of them read: so does the one that stays
            one = {k: v for k, v in one.items() if k != 'signals'}
        rules = [r for r in new.get('exclude') or [] if r not in (one.get('exclude') or [])]
        if rules:  # what the owner left out of either stays out
            one = {**one, 'exclude': (one.get('exclude') or []) + rules}
        config['accounts'] = [one if a['id'] == kept['id'] else a for a in config['accounts'] if a['id'] != new['id']]
        onboarding.save(app.config_path, config, by='system')
        done += 1
        LOG.info('double connection joined account=%s into=%s', new['id'], kept['id'])
    if done:
        app.config['credentials'] = config['credentials']
        app.config['accounts'][:] = config['accounts']  # in place: the store reads the same list
    return done
