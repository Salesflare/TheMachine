"""The same thing changed in two connected systems, counted in plain code (flag `takeover`, off): a card in Trello and the deal of the same
name in Salesforce on the same day. Only to see whether that happens often enough to take over; nothing is offered for it and nothing is kept.

`assistant drains` counts it when asked, and gives numbers and the systems' names only, never what was changed.

Shortcut is the only one that says which changes are the owner's. In Trello and Salesforce a colleague's change counts too, and things that
merely have the same name as well: the number is the most it can be."""
from __future__ import annotations

import collections
import datetime as dt
import json

from machine import feature_flags, kinds, services
from machine.routines import drains, takeover, work_only

OFTEN = 6  # as often as this is worth saying
NAMES, DEAL = ('trello', 'shortcut', 'salesforce'), 'salesforce.opportunity'
SYSTEMS = {kind: name for name in NAMES for kind in kinds.of(service=name, view='card') if name != 'salesforce' or kind == DEAL}
APART = dt.timedelta(days=1)        # the same change, when the second comes within this
AT_ONCE = dt.timedelta(minutes=1)   # a link between the two does it already
# + before the kind: read by the account and time. The metadata as a whole: a deal's name is sealed in it
CHANGED = ('SELECT kind,occurred_at,title,metadata FROM events '
           'WHERE account_id=:account AND occurred_at>=:since AND deleted=0 AND +kind IN (SELECT value FROM json_each(:kinds))')


def report(db, config, now, tz):
    """{'systems': how many of these are connected for Work, 'pairs': [{'systems', 'times', 'weeks', 'at_once', 'enough'}]}, or None while the flag is off.
    enough: OFTEN times, in as many weeks as work that comes back. Only reads."""
    if not feature_flags.on(config, takeover.FLAG):
        return None
    work = work_only.accounts(config.get('accounts'))
    accounts = [a for a in config.get('accounts') or [] if a.get('provider') in NAMES and a['id'] in work]
    out = {'systems': len({a['provider'] for a in accounts}), 'pairs': []}
    if out['systems'] < 2:
        return out
    things, since = collections.defaultdict(list), (now - dt.timedelta(days=takeover.MONTHS_DAYS)).astimezone(dt.timezone.utc).isoformat(timespec='seconds')
    for account in accounts:
        for r in db.execute(CHANGED, {'account': account['id'], 'since': since, 'kinds': json.dumps(list(SYSTEMS))}):
            meta = drains._json(r['metadata'], {})
            name, when = ' '.join(str(meta.get('opportunity') or r['title'] or '').casefold().split()), drains._utc(r['occurred_at'])
            if when and len(name) >= 4 and meta.get('from_me') is not False:  # None: the system doesn't say
                things[name].append((when, SYSTEMS[r['kind']]))
    found = collections.defaultdict(list)
    for changes in things.values():
        free = None
        for (at, system), (then, other) in zip(ordered := sorted(changes), ordered[1:]):
            if system != other and then - at <= APART and (free is None or at >= free):  # once a day at most for one thing
                found[tuple(sorted((system, other)))].append((at, then - at))
                free = at + APART
    for pair, times in sorted(found.items()):
        by_hand = [at for at, gap in times if gap > AT_ONCE]
        weeks = len({at.astimezone(tz).isocalendar()[:2] for at in by_hand})
        out['pairs'].append({'systems': list(pair), 'times': len(by_hand), 'weeks': weeks, 'at_once': len(times) - len(by_hand),
                             'enough': len(by_hand) >= OFTEN and weeks >= takeover.WEEKS})
    return out


def lines(found):
    if not found or found['systems'] < 2:
        return []
    out = [f'The same thing changed in two systems within a day, the last {takeover.MONTHS_DAYS} days (at most: Trello and Salesforce don’t say who changed it)']
    for p in found['pairs']:
        names = ' and '.join(services.SERVICES[s]['name'] for s in p['systems'])
        out.append(f"{'*' if p['enough'] else ' '} {p['times']:>3} times in {p['weeks']} week{'s' if p['weeks'] != 1 else ''}  {names}"
                   + (f", and {p['at_once']} times within a minute: something carries those over already" if p['at_once'] else ''))
    return [*out, *([] if found['pairs'] else ['    never']), '']
