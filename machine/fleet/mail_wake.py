"""Outlook new-mail wakes. Each Outlook mailbox asks Microsoft Graph to tell the control plane when new mail arrives in
its inbox (a change notification); the control plane passes that on as a content-free wake (its cloud/mail_wake.py,
`wakes` in the Network inbox), and the mailbox is checked at once (outlook_woken) instead of at its next 5-minute round.

- A route from the control plane (POST /mail-wake {op: route}): a random id and secret. The control plane knows the
  Machine it wakes, never the mailbox; which mailbox a route is for is kept only here (fleet_meta KEY).
- The subscription is this mailbox's own, made with its own sign-in (Mail.ReadWrite, which it has; no new consent):
  RESOURCE, changeType created, at the route's address, with the route as clientState.
- Renewed when less than RENEW_SECONDS remain (Graph keeps mail subscriptions about 3 days), or when Graph's lifecycle
  notice asks for it (outlook_woken with renew); made anew when Graph no longer has it or the route is gone; the route
  touched with each renewal. A mailbox no longer connected: its route dropped (its subscription runs out by itself).
- A failure is tried again after BACKOFF_SECONDS, quietly: the 5-minute check goes on as before, so nothing is missed."""
from __future__ import annotations

import datetime as dt
import logging

from machine.sources import ms_graph
from machine.sources.reading import credential
from machine import timeutil

LOG = logging.getLogger('personal-assistant')
KEY = 'mail_wakes'  # {account id: {route, state, url, subscription, expires, renew, retry_at}}
RESOURCE = "me/mailFolders('inbox')/messages"
LIFETIME_MINUTES = 4200  # under Graph's limit for mail
RENEW_SECONDS = 24 * 3600
BACKOFF_SECONDS = 6 * 3600
EVERY_SECONDS = 300  # a round (App.mail_wake_worker); most rounds call nothing


def mailboxes(config):
    """{account id: account} of the Outlook mailboxes read through Graph (a broker's sign-in or this Machine's own)."""
    return {a['id']: a for a in config.get('accounts') or () if a.get('service') == 'outlook' and a.get('id')
            and a.get('email') and a.get('transport') in ('broker', 'graph')}


def _stamp(when):
    return when.astimezone(dt.timezone.utc).strftime('%Y-%m-%dT%H:%M:%SZ')


def _left(entry, now):
    try:
        until = dt.datetime.fromisoformat(str(entry.get('expires') or '').replace('Z', '+00:00'))
    except ValueError:
        return 0
    return (until - now).total_seconds() if until.tzinfo else 0


def round(relay, meta, set_meta, config, now=None, graph=None):
    """One pass, from the Fleet's loop: every Outlook mailbox has a live subscription, or waits out its backoff.
    Returns the kept state."""
    from machine.fleet import core as fleet
    now = now or timeutil.clock()
    graph = graph or (lambda account, method, params=None, body=None: ms_graph.call(
        config, credential, account, method, params, body, write=True, timeout=20))
    kept, accounts = dict(meta(KEY) or {}), mailboxes(config)
    before = dict(kept)
    for account_id in [k for k in kept if k not in accounts]:
        gone = kept.pop(account_id)
        try:
            if gone.get('route'):
                relay.call('POST', '/mail-wake', {'op': 'drop', 'route': gone['route']})
        except (fleet.Off, ValueError, OSError):
            pass  # unused for 7 days, the control plane drops it by itself
    for account_id, account in accounts.items():
        entry = dict(kept.get(account_id) or {})
        if float(entry.get('retry_at') or 0) > now.timestamp():
            continue
        try:
            _keep(relay, graph, account, entry, now)
        except (ms_graph.GraphError, fleet.Off, ValueError, KeyError, TypeError, OSError) as error:
            entry['retry_at'] = now.timestamp() + BACKOFF_SECONDS
            LOG.info('mail wake account=%s error=%s', account_id, getattr(error, 'category', type(error).__name__))
        kept[account_id] = entry
    if kept != before:
        set_meta(KEY, kept)
    return kept


def _keep(relay, graph, account, entry, now):
    """Changes `entry` in place, so a route made before a failure is kept for the next try."""
    from machine.fleet import core as fleet
    entry.pop('retry_at', None)
    if entry.get('subscription') and _left(entry, now) > RENEW_SECONDS and not entry.get('renew'):
        return entry
    expires = _stamp(now + dt.timedelta(minutes=LIFETIME_MINUTES))
    if entry.get('subscription') and entry.get('route'):
        try:
            relay.call('POST', '/mail-wake', {'op': 'touch', 'route': entry['route']})
            got = graph(account, 'subscriptions.update', {'id': entry['subscription']}, {'expirationDateTime': expires})
            entry.update(expires=got.get('expirationDateTime') or expires, renew=False)
            return entry
        except fleet.Off:  # the route is gone (unused for a week): a new one, and a subscription with it
            _quietly(graph, account, entry['subscription'])
            entry.clear()
        except ms_graph.GraphError as error:
            if error.status != 404:
                raise
            for gone in ('subscription', 'expires'):  # Graph removed it: made anew below, at the same route
                entry.pop(gone, None)
    if entry.get('route') and not entry.get('subscription'):
        try:  # a route kept from a try that failed: still there? (a week unused, the control plane dropped it)
            relay.call('POST', '/mail-wake', {'op': 'touch', 'route': entry['route']})
        except fleet.Off:
            entry.clear()
    if not entry.get('route'):
        made = relay.call('POST', '/mail-wake', {'op': 'route'})
        entry.clear()
        entry.update(route=str(made['route']), state=str(made['client_state']), url=str(made['url']))
    got = graph(account, 'subscriptions.create', None, {
        'changeType': 'created', 'resource': RESOURCE, 'notificationUrl': entry['url'], 'lifecycleNotificationUrl': entry['url'],
        'expirationDateTime': expires, 'clientState': entry['state']})
    entry.update(subscription=str(got['id']), expires=got.get('expirationDateTime') or expires, renew=False)
    return entry


def _quietly(graph, account, subscription):
    try:
        graph(account, 'subscriptions.delete', {'id': subscription})
    except (ms_graph.GraphError, ValueError, OSError):
        pass  # it runs out by itself; its notices go nowhere


def account_for(meta, route):
    """The account a route is for, or None (a route from before a disconnect: nothing to check)."""
    return next((k for k, v in (meta(KEY) or {}).items() if isinstance(v, dict) and v.get('route') == route), None)


def renew_soon(meta, set_meta, account_id):
    """Graph's lifecycle notice (reauthorizationRequired, subscriptionRemoved): renewed or made anew at the next round."""
    kept = dict(meta(KEY) or {})
    if account_id in kept:
        kept[account_id] = {**kept[account_id], 'renew': True, 'retry_at': 0}
        set_meta(KEY, kept)
