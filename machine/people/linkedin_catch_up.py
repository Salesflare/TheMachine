"""LinkedIn's Catch Up (My Network, Catch up), read once a day: who changed jobs and whose birthday it is, for the people already in the Graph (docs/sources.md, LinkedIn; flag `linkedin_catch_up`, off). Never work
anniversaries: the reader doesn't ask for them.

It is read as the connections are (machine/people/linkedin_connections.py), through the owner's own signed-in browser, and
shares their pace, hours, pauses and stops: each page is one of the day's steps, and after a refusal, a security check
or a sign-in page neither reads for a day. Unlike the connections it also reads in the days between two passes. An answer
in a form the reader doesn't know stops only Catch Up, for ODD_DAYS, and says so in the log, as does one that stays empty
for EMPTY_DAYS after it had people.

The page an item is on says what kind it is, never its words. An item goes to the one person it fits (whom), and nobody new
is made. A job change is told by machine/people/job_news.py, which keeps one move one, whichever way LinkedIn tells it; a
birthday is a birthday as any source gives it (person_birthday.offer). LinkedIn gives no dates and says where someone went only in a
sentence: the connections bring their new title and company. The first round's job changes are no news. What is worth
a to-do is decided in machine/app/linkedin_catch_up.py."""
from __future__ import annotations

import datetime as dt
import hashlib
import re

from machine.config import LOG
from machine.graph import core as graph
from machine.people import crm, job_news, linkedin_check, linkedin_connections as pace, person_birthday
from machine.store import history
from timeutil import local_tz, now as now_iso

FLAG = 'linkedin_catch_up'
SOURCE, ROUTE = 'linkedin_catch_up', 'catch_up'
KINDS = ('job', 'birthday')  # one page each, in this order
ODD_DAYS, EMPTY_DAYS = 7, 14
SIGN_IN = frozenset({'linkedin_signed_out', 'linkedin_security_check'})
REFUSALS = 3  # days in a row LinkedIn refuses before it isn't asked any more
ON_PAGE_DAYS = 30


def due(state, current):
    """The pages still to read today, [] when none: read already, or stopped for an answer it doesn't know."""
    mine, day = state.get('catch_up') or {}, current.astimezone(local_tz()).date().isoformat()
    if mine.get('stopped_until', '') > current.isoformat():
        return []
    return [k for k in KINDS if k not in mine.get('read', ())] if mine.get('day') == day else list(KINDS)


def stopped(db, account):
    """'sign_in' or 'refused' when it is no longer read, for LinkedIn's card on Connections; else None."""
    return (pace.get_state(db, account['id']).get('catch_up') or {}).get('off')


def turn_on(db, account_id):
    """The owner turns it back on. A day's wait after a refusal still holds."""
    state = pace.get_state(db, account_id)
    for key in ('off', 'refused', 'sync_failed', 'error', 'check'):
        (state.get('catch_up') or {}).pop(key, None)
    pace.put_state(db, account_id, state)
    linkedin_check.finished(db, account_id, now_iso())


def held(mine, live):
    """Whether it stays off. After a sign-in page or a check it is read again once the messages' own sync, which meets the
    same page, stopped and works again: the owner signed in."""
    if mine.get('off') == 'sign_in':
        if live:
            mine['sync_failed'] = True
        elif mine.pop('sync_failed', None):
            del mine['off']
    return bool(mine.get('off'))


def whom(found, item, twins=1):
    """The one Graph person an item is about (found: linkedin_connections.index), or None: by their profile, which every item
    links. A birthday may also find them by a full name only they have, as a connection does; a name is too little to say
    that someone moved."""
    if item['kind'] == 'birthday':
        return pace.match(found, item, twins)
    return next((found['links'][key][0] for key in sorted(pace.keys(item)) if found['links'].get(key)), None)


def born(item, today):
    """The birthday an item gives (--MM-DD), or None: LinkedIn only says today or yesterday, never a date."""
    days = item.get('days_ago')
    return f'--{today - dt.timedelta(days=days):%m-%d}' if days in (0, 1) and type(days) is int else None


def fresh(mine, node, current):
    """Whether this job change wasn't on the page in the past ON_PAGE_DAYS: it has no date and stays there for a while. Kept as
    a fingerprint, never who it is."""
    key = hashlib.sha256(node.encode()).hexdigest()[:16]
    past = (current - dt.timedelta(days=ON_PAGE_DAYS)).date().isoformat()
    seen = {k: v for k, v in (mine.get('seen') or {}).items() if v >= past}
    new = key not in seen
    seen[key] = current.date().isoformat()
    mine['seen'] = seen
    return new


def keep(db, node, item, current, account, mine):
    """Keeps one item on its person. Returns whether it is news."""
    stamp = current.isoformat()
    if item['kind'] == 'birthday':
        value = born(item, current.astimezone(local_tz()).date())
        had = value and person_birthday.get(db, node)
        if not value or had and (had['source'] == person_birthday.SOURCE or had['value'][-5:] == value[-5:]):
            return False  # the owner's word, or a day the page has already, perhaps with the year
        return person_birthday.offer(db, node, value, SOURCE, stamp)
    new = fresh(mine, node, current)
    # Only THAT they moved: where to is in LinkedIn's sentence. Their headline brings it, with the connections (job_news)
    return new and bool(mine.get('since')) and job_news.moved(db, node, {}, stamp, ROUTE, account=account, now=stamp) == 'new'


def reader(config, account):
    from machine.sources.connectors import CONNECTOR_HELPERS, load_connector
    return load_connector('linkedin').Source(config, account, CONNECTOR_HELPERS).catch_up


def step(connect, config, account, read=None, current=None, connected=lambda: True):
    """Reads one of today's pages when its turn has come: {'wait': code}, {'error': code}, or {'kind', 'seen',
    'matched', 'new', 'birthdays': the people whose birthday it gave}. As linkedin_connections.step."""
    from machine.sources.reading import SourceError
    current = dt.datetime.fromisoformat(current or now_iso())
    with connect() as db:
        state = pace.get_state(db, account['id'])
        live = db.execute('SELECT error FROM checkpoints WHERE account_id=?', (account['id'],)).fetchone()
        imported = history.first_import_done(db, account['id'])
        check = linkedin_check.state(db, account['id'])
    mine = state.setdefault('catch_up', {})
    before = dict(mine)
    if check == 'asked' and not mine.get('off'):  # met by a sequence or another read: LinkedIn's card says so, and its button is a way on
        mine.update(off='sign_in', check=True)
    elif not check and mine.pop('check', None):
        mine.pop('off', None)
    if mine.get('off') and not held(mine, live and live[0]):  # the owner signed in: the sync works again
        mine.pop('check', None)
        with connect() as db:
            linkedin_check.works(db, account['id'])
        check = None
    if mine != before:
        with connect() as db:
            pace.put_state(db, account['id'], state)
    if mine.get('off'):
        return {'wait': 'off'}
    left = due(state, current)
    if not left:
        return {'wait': 'read'}
    if not imported:
        return {'wait': 'first_import'}
    if live and live[0]:
        return {'wait': 'live_error'}  # signed out or blocked: its own sync says so, and the owner hears it (source_stopped)
    why = pace.wait(state, account, current)
    if why and why != 'rest':
        return {'wait': why}
    if check:  # the owner finished it: read again once the sync has
        return {'wait': 'security_check'}
    kind, mine = left[0], dict(state.get('catch_up') or {})
    day = current.astimezone(local_tz()).date().isoformat()
    if mine.get('day') != day:
        mine.update(day=day, read=[])
    error = odd = None
    try:
        page = (read or reader(config, account))(kind)
        odd = page.get('odd')
    except SourceError as failed:
        error = failed.category
    if not connected():
        return {'wait': 'disconnected'}
    pace.after(state, current, failed=error, own=False)
    state['catch_up'] = mine
    if error in SIGN_IN:
        mine['off'] = 'sign_in'
        if error == linkedin_check.ERROR:
            mine['check'] = True
            with connect() as db:
                linkedin_check.met(db, account['id'], current.isoformat())
    elif error and error.startswith('linkedin_query_failed'):
        mine['refused'] = int(mine.get('refused') or 0) + 1
        if mine['refused'] >= REFUSALS:
            mine['off'] = 'refused'
            LOG.error('linkedin catch up off after refusals=%d', mine['refused'])
    elif not error:
        mine.pop('refused', None)
    if odd:
        mine.update(error='linkedin_catch_up_odd', stopped_until=(current + dt.timedelta(days=ODD_DAYS)).isoformat())
        LOG.error('linkedin catch up unreadable kind=%s why=%s', kind, re.sub(r'[^a-z0-9-]', '', str(odd))[:40])
    elif not error:  # what the page looked like and LinkedIn's own red numbers, for the log: numbers only
        LOG.info('linkedin catch up page kind=%s %s', kind, ' '.join(f'{k}={int(v)}' for name in ('shape', 'badge') for k, v in sorted((page.get(name) or {}).items())))
    if error or odd:
        with connect() as db:
            pace.put_state(db, account['id'], state)
        return {'error': error or mine['error']}
    items = [{**i, 'kind': kind} for i in page['items'] if isinstance(i, dict) and i.get('name')]
    new, matched, births = 0, 0, []
    with connect() as db:
        crm.ensure(db)  # before the transaction: it is a script
        db.execute('BEGIN IMMEDIATE')
        found = pace.index(db) if items else None
        names = [graph.plain_name(i['name']) for i in items]
        for item, full in zip(items, names):
            node = whom(found, item, names.count(full))
            if not node:
                continue
            matched += 1
            new += bool(keep(db, node, item, current, account['id'], mine))
            if kind == 'birthday':
                births.append(node)
        mine['read'] = [*mine['read'], kind]
        mine.pop('error', None)
        mine.pop('stopped_until', None)
        if items:
            mine.update(had_at=current.isoformat(), empty_said=False)
        elif mine.get('had_at') and not mine.get('empty_said') and dt.datetime.fromisoformat(mine['had_at']) + dt.timedelta(days=EMPTY_DAYS) < current:
            mine['empty_said'] = True
            LOG.error('linkedin catch up empty for days=%d', EMPTY_DAYS)
        if set(KINDS) <= set(mine['read']):
            mine.setdefault('since', current.isoformat())  # the first round is in: from now on a job change is news
        pace.put_state(db, account['id'], state)
    return {'kind': kind, 'seen': len(items), 'matched': matched, 'new': new, 'birthdays': births}
