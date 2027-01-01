"""Google Search Console: how the owner's sites do in Google Search (clicks, impressions, position, the searches and pages
that bring people in). Read only: sites.list and searchanalytics.query of the Search Console API
(https://developers.google.com/webmaster-tools/v1/api_reference_index).

On a self-hosted Machine that isn't linked to an account it reads through gog with the owner's own Google app, which refuses a changing request itself (--readonly). The
sign-in (machine/sources/search_console_setup.py) is one of two:
- the Google sign-in this address has in gog already, when that one holds Search Console;
- else one of its own ("own_signin"), which asks Google for Search Console alone, read only. It lives in a gog folder of its
  own (home_of), so the sign-in for mail and calendar is never opened, changed or replaced.

    {"id": "search_console", "service": "search_console", "transport": "gog-search", "boundary": "work:Acme",
     "email": "sam@acme.example", "client": "default", "own_signin": true, "sites": ["sc-domain:acme.example"],
     "poll_seconds": 43200}

Elsewhere (a hosted Machine, or one linked to an account) it is Sign in with Google through the control plane, which comes
back by itself. An account signed in with the own app stays so until it is signed in again. The control plane's is for Search Console alone: transport "broker", the provider search_console (machine/sources/google_api.py). It comes in
without `sites`: with one site there is nothing to choose, else the dashboard asks right after (search_console_site_required).

What comes in, per site the owner follows:
- search_console.day: one per finished day: its clicks, impressions, click rate and average position. Google settles a day
  after two or three days, and only settled days are read, so a day is written once.
- search_console.trend: one per site, rewritten when there is a new day: the last WINDOW days against the WINDOW before, the
  clicks by week, the top searches and pages, and the ones that clearly moved.
Both are reference numbers, never news: they come in as already reviewed, so they never make a to-do.

One question a site tells whether there is a new day; only then are the searches and pages read (four more). The first run
stores bootstrap_days (default 30); with Pages on (config `living_pages`) a year comes in once.
"""
import datetime as dt
import hashlib
import json
import logging
import os
import re
import shutil
import subprocess
import time
import urllib.parse
from pathlib import Path

from machine import kinds as kind_rows
from machine.sources import google_api

KINDS = {kind: row['name'] for kind, row in kind_rows.KINDS.items() if row['service'] == 'search_console'}  # machine/kinds.py says
VIEWS = {kind: 'card' for kind in KINDS}
APP = 'Search Console'
PROVIDER = 'search_console'  # the control plane's sign-in for it, and its broker
SCOPE = 'https://www.googleapis.com/auth/webmasters.readonly'
SETUP = {
    'label': 'Google Search Console',
    'what': 'How your sites do in Google Search: clicks, searches and pages.',
    'account': {'id': 'search_console', 'service': 'search_console', 'transport': 'gog-search', 'boundary': 'work', 'poll_seconds': 43200},
    'note': 'Pick a Google account, allow Search Console and choose your sites. Only reads.',
    'picks': ('sites', 'Sites'),
    'hints': {'search_console_signin_expired': 'the Google sign-in for Search Console ended: connect it again'},
    'errors': {
        'search_console_signin_expired': ('Google ended this sign-in', 'connect Search Console again'),
        'search_console_permission': ('Google didn’t give access to Search Console', 'start again, and leave Search Console ticked on Google’s page'),
        'search_console_api_disabled': ('Google’s Search Console API is off in your Google Cloud project',
                                        'open Google Cloud, press Enable, wait a minute, then try again'),
        'search_console_no_site': ('This Google account has no sites in Search Console', 'pick the account you open Search Console with'),
        'search_console_site_required': ('No sites chosen yet', 'choose them on its card in Connections'),
        'search_console_network': ('Google didn’t answer', 'try again in a minute'),
        'search_console': ('Google didn’t answer as expected', 'try again in a minute')},
}
LOG = logging.getLogger('personal-assistant')
SCOPES = (SCOPE, 'https://www.googleapis.com/auth/webmasters')
SITE = 'https://search.google.com/search-console/performance/search-analytics?resource_id='
WINDOW = 28          # days in the overview and in the ones before it: whole weeks, as Search Console compares
WEEKS = 12           # of clicks by week in the overview
OLDER_DAYS = 365
TOP = 10             # searches and pages in the overview
MOVED = 5            # of those that clearly moved, each way
MOVED_CLICKS, MOVED_SHARE = 10, .3  # "clearly": at least this many clicks, and this much of what it was
ROWS = 1000          # searches or pages compared
PRIVATE = 'credentials'  # the folder that holds the own sign-ins: one that exports and backups treat as keys
FIELDS = ('siteUrl', 'startDate', 'endDate', 'dimensions', 'type', 'searchType', 'dataState', 'aggregationType', 'rowLimit', 'startRow')
# Google's limits for these reads: 1,200 a minute per site and per user, 40,000 a minute per project, and a load quota over
# ten minutes and a day (https://developers.google.com/webmaster-tools/limits). A read asks one thing at a time and stops
# after READ_SECONDS; the sites left come in the next ones, with a pause between them (sync). A quota used up waits as Google says.
READ_SECONDS, QUOTA_WAIT = 6, 900
NO_PROGRAM = (FileNotFoundError, NotADirectoryError, PermissionError)


# The own sign-in -----------------------------------------------------------------------------------------------------------

def home_of(config, account_id):
    """The gog folder of an own sign-in."""
    name = re.sub(r'[^A-Za-z0-9_-]', '-', str(account_id)) or 'search_console'
    return Path(config['database']).expanduser().parent / PRIVATE / 'search-console' / name


def gog_env(config, account, credential, home=None):
    """gog's environment for this account's sign-in. home: another folder, while a new sign-in is being made."""
    env = {**os.environ, 'GOG_KEYRING_BACKEND': 'file', 'GOG_KEYRING_PASSWORD': credential(config, 'gog-password')}
    env.pop('DBUS_SESSION_BUS_ADDRESS', None)
    if home or account.get('own_signin'):
        for name in ('GOG_CONFIG_DIR', 'GOG_DATA_DIR', 'GOG_STATE_DIR', 'GOG_CACHE_DIR'):
            env.pop(name, None)  # they would win over GOG_HOME and lead back to the sign-in for mail
        env['GOG_HOME'] = str(home or home_of(config, account['id']))
    return env


def forget(config, account):
    """Disconnected: its own sign-in goes from this computer. Nothing is withdrawn at Google: that would end the mail and
    calendar sign-ins of the same Google app too."""
    if account.get('own_signin'):
        shutil.rmtree(home_of(config, account['id']), ignore_errors=True)


# Reading -------------------------------------------------------------------------------------------------------------------

def reason(text):
    """What Google refused, without contents: its own word for it (badRequest) and the fields of the request it names."""
    word = re.search(r'\((?:\d{3} )?([a-z][A-Za-z]{3,40})\)|\b(?:\d{3})[: ]+([a-z]+[A-Z][A-Za-z]{2,40})\b', text)
    return ' '.join(([word[1] or word[2]] if word else []) + [f for f in FIELDS if re.search(rf'\b{f}\b', text)])


def failure(SourceError, text, asked=''):
    """gog's words for what Google answered, as a label without content. asked: which request it was. That and the reason
    stand in the log beside the label (SourceError.route)."""
    low, route = text.lower(), ' '.join(filter(None, (asked, reason(text)))) or None
    if 'no auth for' in low or 'invalid_grant' in low or 'expired or revoked' in low:
        return SourceError('search_console_signin_expired', retry_after=3600)
    if 'api is not enabled' in low or 'accessnotconfigured' in low or 'api has not been used' in low:
        return SourceError('search_console_api_disabled', 403, retry_after=3600)
    if 'insufficient permissions for search console' in low or 'insufficient authentication scopes' in low:
        return SourceError('search_console_permission', 403, retry_after=3600, route=route)
    if 'sufficient permission for site' in low:
        return SourceError('search_console_no_site', 403, route=route)
    status = re.search(r'\b(?:error |http |status )?(400|401|403|404|429|5\d\d)\b', low)
    if re.search(r'quota ?exceeded|ratelimitexceeded', low) or status and status[1] == '429':
        return SourceError('search_console_http', 429, retry_after=QUOTA_WAIT, route=route)
    if status:
        return SourceError('search_console_http', int(status[1]), route=route)
    if re.search(r'dial tcp|no such host|timeout|connection re|network is unreachable|eof', low):
        return SourceError('search_console_network', route=route)
    return SourceError('search_console_http', route=route)


def refused(SourceError, error, asked):
    """What the broker or Google said (google_api.BrokerError), as the same labels."""
    status, why = error.status, error.reason or ''
    route = ' '.join(filter(None, (asked, why))) or None
    if error.category in ('google_broker_not_connected', 'google_signin_unreadable') or status == 401:
        return SourceError('search_console_signin_expired', retry_after=error.retry_after or 3600)
    if error.category in ('google_broker_not_configured', 'google_broker_not_https'):
        return SourceError('search_console:not_set_up')
    if error.category == 'google_scope_not_granted' or 'SCOPE' in why or why == 'insufficientPermissions':
        return SourceError('search_console_permission', 403, retry_after=3600, route=route)
    if status == 429 or re.search('quota|ratelimit', why.lower().replace('_', '')):
        return SourceError('search_console_http', 429, retry_after=error.retry_after or QUOTA_WAIT, route=route)
    if error.category != 'search_console':
        return SourceError('search_console_network', route=route)
    if status == 403 and why in ('', 'forbidden', 'PERMISSION_DENIED'):
        return SourceError('search_console_no_site', 403, route=route)
    return SourceError('search_console_http', status, route=route)


class Source:
    timeout = 90  # seconds one request may take

    def __init__(self, config, account, helpers, home=None):
        self.config, self.account, self.helpers = config, account, helpers
        self.broker = account.get('transport') == 'broker'
        if self.broker and account.get('email') and not account.get('shared'):
            return
        if self.broker or not account.get('email') or not account.get('client'):
            raise helpers.SourceError('search_console:not_set_up')
        try:
            self.env = gog_env(config, account, helpers.credential, home)
        except (OSError, KeyError):
            raise helpers.SourceError('search_console:not_set_up') from None

    def call(self, *words):
        SourceError = self.helpers.SourceError
        command = [self.config.get('gog') or 'gog', 'searchconsole', *words, '--account', self.account['email'],
                   '--client', self.account['client'], '--json', '--readonly', '--no-input']
        try:
            result = subprocess.run(command, env=self.env, capture_output=True, text=True, timeout=self.timeout)
        except subprocess.TimeoutExpired:
            raise SourceError('search_console_network') from None
        except NO_PROGRAM:
            raise SourceError('search_console:not_installed') from None
        if result.returncode:
            raise failure(SourceError, result.stderr + result.stdout, ' '.join([words[0], *(w for w in words if w in ('DATE', 'QUERY', 'PAGE'))]))
        try:
            found = json.loads(result.stdout)
        except ValueError:
            raise SourceError('search_console_invalid_json') from None
        if not isinstance(found, dict):
            raise SourceError('search_console_invalid_json')
        return found

    def ask(self, method, params=None, body=None):
        """One read with the control plane's sign-in, for Search Console alone."""
        signin = {'id': self.account['id'], 'email': self.account['email'].strip().lower(), 'transport': 'broker'}
        try:
            found = google_api.call(self.config, self.helpers.credential, signin, method, params, SCOPE, body=body, timeout=self.timeout, provider=PROVIDER)
        except google_api.BrokerError as error:
            asked = ' '.join([method.rpartition('.')[2], *(body or {}).get('dimensions', ())])
            raise refused(self.helpers.SourceError, error, asked) from None
        if not isinstance(found, dict):
            raise self.helpers.SourceError('search_console_invalid_json')
        return found

    def sites(self):
        """The addresses of the sites this account may read, as Google writes them."""
        found = (self.ask('search_console.sites.list').get('siteEntry') if self.broker else self.call('sites', 'list').get('sites')) or []
        return [s['siteUrl'] for s in found if isinstance(s, dict) and s.get('siteUrl') and s.get('permissionLevel') != 'siteUnverifiedUser']

    def query(self, site, first, last, dimension, limit=ROWS):
        """[(day, search or page, clicks, impressions, position)] of settled days."""
        if self.broker:
            found = self.ask('search_console.searchanalytics.query', {'siteUrl': site}, {
                'startDate': first, 'endDate': last, 'dimensions': [dimension.lower()], 'type': 'web', 'dataState': 'final', 'rowLimit': limit})
        else:  # as flags, not --request: with that gog sends the search type under two names, which Google refuses (400)
            found = self.call('query', site, '--from', first, '--to', last, '--dimensions', dimension, '--type', 'WEB', '--data-state', 'FINAL',
                              '--max', str(limit))
        rows = found.get('rows') or []
        out = []
        for row in rows:
            try:
                out.append((' '.join(str(row['keys'][0]).split())[:300], float(row.get('clicks') or 0), float(row.get('impressions') or 0),
                            float(row.get('position') or 0)))
            except (KeyError, IndexError, TypeError, ValueError, AttributeError):
                raise self.helpers.SourceError('search_console_invalid_page') from None
        return out


# Sites and words ------------------------------------------------------------------------------------------------------------

def domain_of(site):
    """The domain of a site that covers a whole domain, or ''."""
    return site.removeprefix('sc-domain:').lower() if site.startswith('sc-domain:') else ''


def part_of(site, sites):
    """The one of these sites that counts all of this one's visits already, or '': the widest whole domain it falls in."""
    host = domain_of(site) or (urllib.parse.urlsplit(site).hostname or '').lower()
    return min((s for s in sites if s != site and (d := domain_of(s)) and (host == d or host.endswith('.' + d))), key=len, default='')


def labels(sites):
    """{site: its name}: acme.example, www.acme.example/blog; its whole address when two would read the same."""
    out = {}
    for site in sorted(sites, key=lambda s: not domain_of(s)):
        name = domain_of(site) or re.sub(r'^https?://', '', site).rstrip('/')
        out[site] = site if name in out.values() else name
    return out


def count(value):
    return f'{value:,.0f}'


def added(rows):
    """(clicks, impressions, position) of days together: Google weighs a position by its impressions."""
    clicks, seen = sum(r[1] for r in rows), sum(r[2] for r in rows)
    return clicks, seen, sum(r[2] * r[3] for r in rows) / seen if seen else 0


def rate(clicks, seen):
    return f'{100 * clicks / seen:.1f}%' if seen else '0.0%'


def day_text(row):
    _, clicks, seen, position = row
    return f'Clicks: {count(clicks)}\nImpressions: {count(seen)}\nClick rate: {rate(clicks, seen)}' + (f'\nAverage position: {position:.1f}' if seen else '')


def against(now, was):
    if not was:
        return ''
    change = round(100 * (now - was) / was)
    return f' ({"up" if change > 0 else "down"} {abs(change)}% from {count(was)})' if change else f' (the same as before, {count(was)})'


def page_name(site, page):
    """A page as people write it: its path on the site itself, else its address without https."""
    parts = urllib.parse.urlsplit(page)
    own = domain_of(site) or (urllib.parse.urlsplit(site).hostname or '')
    host = (parts.hostname or '').lower()
    path = urllib.parse.unquote(parts.path or '/') + (f'?{parts.query}' if parts.query else '')
    return (path if host.removeprefix('www.') == own.removeprefix('www.') else host + path)[:90]


def best(rows, name=str):
    return ', '.join(f'{name(r[0])} ({count(r[1])} clicks · {count(r[2])} impressions · position {r[3]:.1f})' for r in rows[:TOP])


def moved(rows, before, name=str):
    """(more, fewer): the ones whose clicks clearly changed, most first, as text. One missing on a side had no clicks there,
    unless that side was cut off at ROWS: then it isn't known, and stays out."""
    now, was = {r[0]: r[1] for r in rows}, {r[0]: r[1] for r in before}
    changes = []
    for key in now.keys() | was.keys():
        if key not in now and len(rows) >= ROWS or key not in was and len(before) >= ROWS:
            continue
        a, b = was.get(key, 0), now.get(key, 0)
        if abs(b - a) >= MOVED_CLICKS and abs(b - a) >= MOVED_SHARE * max(a, 1):
            changes.append((b - a, key, a, b))
    say = lambda found: ', '.join(f'{name(key)} ({count(b)} clicks, was {count(a)})' for _, key, a, b in found[:MOVED])
    return say(sorted((c for c in changes if c[0] > 0), key=lambda c: (-c[0], c[1]))), say(sorted((c for c in changes if c[0] < 0), key=lambda c: (c[0], c[1])))


def trend_text(site, days, last, queries, pages):
    """The overview. days: the days read, oldest first; queries, pages: (the last WINDOW days, the ones before)."""
    first, before = back(last, WINDOW - 1), back(last, 2 * WINDOW - 1)
    now, was = [d for d in days if d[0] >= first], [d for d in days if before <= d[0] < first]
    clicks, seen, position = added(now)
    old_clicks, old_seen, old_position = added(was)
    lines = [f'Clicks: {count(clicks)}{against(clicks, old_clicks)}', f'Impressions: {count(seen)}{against(seen, old_seen)}',
             f'Click rate: {rate(clicks, seen)}' + (f' (was {rate(old_clicks, old_seen)})' if old_seen else '')]
    if seen:
        lines.append(f'Average position: {position:.1f}' + (f' (was {old_position:.1f}; lower is better)' if old_seen else ''))
    weeks = []
    for n in range(WEEKS - 1, -1, -1):
        start, end = back(last, 7 * n + 6), back(last, 7 * n)
        if days and start >= days[0][0]:
            weeks.append(f'{start} {count(sum(d[1] for d in days if start <= d[0] <= end))}')
    if len(weeks) > 1:
        lines.append('Clicks by week (first day): ' + ', '.join(weeks))
    name = lambda page: page_name(site, page)
    more, fewer = moved(*queries)
    page_more, page_fewer = moved(*pages, name)
    for label, text in (('Searches with more clicks', more), ('Searches with fewer clicks', fewer), ('Pages with more clicks', page_more),
                        ('Pages with fewer clicks', page_fewer), ('Top searches', best(queries[0])), ('Top pages', best(pages[0], name))):
        if text:
            lines.append(f'{label}: {text}')
    return '\n'.join(lines)


# The sync -------------------------------------------------------------------------------------------------------------------

def back(day, days):
    return (dt.date.fromisoformat(day) - dt.timedelta(days=days)).isoformat()


def recent_clicks(source, site, today):
    """A site's clicks in the last WINDOW settled days, as its overview counts them."""
    days = source.query(site, back(today, WINDOW + 4), today, 'DATE')
    return round(sum(d[1] for d in days if d[0] > back(max(days)[0], WINDOW)))


def key(*parts):
    return hashlib.sha256('\n'.join(parts).encode()).hexdigest()[:32]


def event(account, kind, site, name, day, title, body, more):
    return {'account_id': account['id'], 'source_id': f'{kind}:' + key(site, *([day] if kind == 'day' else [])), 'kind': f'search_console.{kind}',
            'occurred_at': day + 'T00:00:00+00:00', 'title': title, 'body': body, 'deleted': False, 'reviewed': True,
            'metadata': {'brand': name, **more, 'source_url': SITE + urllib.parse.quote(site, safe='')}}


def read(source, account, site, name, today, through, bootstrap, part=''):
    """(events, last settled day) of one site; no events when there is no new day. part: the followed domain whose numbers
    hold this one's too. Each site keeps its own numbers and nothing here adds sites up; the overview says it for who does."""
    days = sorted(source.query(site, back(today, 7 * WEEKS + 4), today, 'DATE'))
    if not days or days[-1][0] == through:
        return [], through
    last = days[-1][0]
    from_ = back(through, -1) if through else back(today, bootstrap)
    events = [event(account, 'day', site, name, d[0], f'{name} in Google Search, {d[0]}', day_text(d), {'day': d[0]}) for d in days if d[0] >= from_]
    first, before = back(last, WINDOW - 1), back(last, 2 * WINDOW - 1)
    searches, pages = [(source.query(site, first, last, d), source.query(site, before, back(first, 1), d)) for d in ('QUERY', 'PAGE')]
    return events + [event(account, 'trend', site, name, last, f'{name} in Google Search, last {WINDOW} days',
                           trend_text(site, days, last, searches, pages) + (f'\nPart of {part}: its numbers count these too, never add them up' if part else ''),
                           {'from': first, 'to': last, **({'part_of': part} if part else {})})], last


def sync(store, config, account, helpers):
    """A round goes over every site. One read does as many as fit in READ_SECONDS; the ones left (`round`) come in the next,
    seconds later (`page_token`: read_has_more). Other sites followed since: a new round."""
    source, sites = Source(config, account, helpers), list(account.get('sites') or [])
    if not sites:
        raise helpers.SourceError('search_console_site_required' if source.broker else 'search_console:not_set_up')
    state, following = dict(store.checkpoint(account['id']) or {}), key(*sorted(sites))
    left = list(state.get('round') or []) if state.get('following') == following else []
    refused = state.get('refused', 0) if left else 0  # in this round, over its reads
    left = left or list(sites)
    through, older, names = dict(state.get('through') or {}), dict(state.get('older') or {}), labels(sites)
    today, events, bootstrap, until, went = helpers.now()[:10], [], int(config.get('bootstrap_days', 30)), time.monotonic() + READ_SECONDS, 0
    while left and (not went or time.monotonic() < until):
        site = left[0]
        try:
            found, last = read(source, account, site, names[site], today, through.get(site), bootstrap, names.get(part_of(site, sites), ''))
            if config.get('living_pages') is True and last and not older.get(site):
                found = found + [event(account, 'day', site, names[site], d[0], f'{names[site]} in Google Search, {d[0]}', day_text(d), {'day': d[0]})
                                 for d in source.query(site, back(today, OLDER_DAYS), back(today, bootstrap + 1), 'DATE')]
                older[site] = True
            events += found
            if last:
                through[site] = last
        except helpers.SourceError as error:
            if error.category not in ('search_console_no_site', 'search_console_http') or error.status == 429:
                if went:
                    break  # what is in is kept; the next read meets it again, and says so
                raise  # the sign-in or the network: the same for every site
            LOG.warning('search_console site error=%s route=%s', error, error.route)  # one site gone or refused: the others go on
            refused += 1
            if refused == len(sites) or error.status == 400 and not through and went + 1 == refused and time.monotonic() >= until:
                raise  # each of them, or a request Google doesn't take from any site: never a connection that looks fine
        left.pop(0)
        went += 1
    state.update(through={s: d for s, d in through.items() if s in sites}, older={s: True for s in older if s in sites}, mode='incremental',
                 coverage_complete=True, page_token='sites' if left else None, round=left, following=following, refused=refused,
                 account_name=names[sites[0]] + (f' +{len(sites) - 1}' if len(sites) > 1 else ''))
    return {'mode': 'incremental', 'events': store.commit_page(account['id'], state, events)}


def check(config, account, helpers):
    """A real read without storing anything: the sign-in opens Search Console and has a site to read. One that came through
    the control plane follows its only site right away, and drops a sign-in of its own from before."""
    source = Source(config, account, helpers)
    sites = source.sites()
    if not sites:
        raise helpers.SourceError('search_console_no_site', 403)
    if source.broker:
        if len(sites) == 1 and not account.get('sites'):
            account['sites'] = sites
        if account.pop('own_signin', None) is not None:
            shutil.rmtree(home_of(config, account['id']), ignore_errors=True)
    return None
