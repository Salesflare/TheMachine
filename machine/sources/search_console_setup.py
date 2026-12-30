"""Google Search Console's setup (onboarding.STEPS['search_console']): pick one of the Google accounts connected here, allow
Search Console once, pick the sites.

A Google sign-in made again replaces the one before it, with what was asked and ticked that time. So this one never
touches the sign-in for mail and calendar: gog keeps it in a folder of its own (connectors/search_console.home_of), with the
same Google app, asking for Search Console only. Closing Google's page, a box left unticked or the wrong account leaves
everything as it was: the new sign-in is made in a folder beside the old one and takes its place once it reads.
An address whose sign-in holds Search Console already is asked for nothing.

Kept apart from onboarding.py, which it uses for the shared setup helpers (loaded when a step runs)."""
import base64
import json
import logging
import re
import shutil
import threading
import time
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

from machine.sources import google_step

# What the dashboard shows of this setup besides its errors; a text with {} is matched around the names in it
ASKS = {'account': 'Which Google account do you use for Search Console?', 'other': 'Another Google account', 'sites': 'Which sites do you want to follow?',
        'follow': ('Follow {} site', 'Follow {} sites'), 'clicks': 'Clicks, last 28 days', 'domain': 'Domain property, all its addresses', 'address': 'URL prefix',
        'less': 'Untick one and nothing new comes in. What’s here stays.',
        'first': 'Search Console signs in with the same Google app', 'older': 'update the Google sign-in tool (`gogcli`), then try again', 'again': 'start again'}
LOG = logging.getLogger('personal-assistant')
API_OFF = 'search_console_api_disabled'
# Where the API is turned on: the page Google's own error names, and the one gog names when the project isn't known
API_PAGE = 'https://console.developers.google.com/apis/api/searchconsole.googleapis.com/overview?project={}'
API_LIBRARY = 'https://console.cloud.google.com/apis/library/searchconsole.googleapis.com'
READERS = 4                       # sites asked about at once
FIRST_WAIT, LAST_WAIT = 6, 120    # seconds before the list shows, and until the last clicks
CALL_WAIT = 20                    # and for one site


def step(config, account, ui):
    import onboarding as ob
    from connectors import search_console as sc
    from machine.sources.connectors import CONNECTOR_HELPERS as helpers
    if account.get('transport') == 'broker':  # signed in through the control plane: only its sites are chosen here
        if not getattr(ui, 'changing', False):
            raise ob.SetupError('Search Console signs in with Google', 'press Reconnect on its card in Connections')
        return change_sites(ob, sc, config, account, None, ui, helpers)
    if config.get('manage_url'):
        raise ob.SetupError('Search Console isn’t available on this Machine yet')
    gog = ob.settle(config, 'gog')
    known = ob.gog_accounts(gog) if gog else []
    clients = ob.gog_clients(gog) if gog else []
    password = Path((config.get('credentials') or {}).get('gog-password') or '/nonexistent').expanduser()
    new = not any(a.get('id') == account['id'] for a in config.get('accounts') or [])
    if getattr(ui, 'changing', False) and not new:
        return change_sites(ob, sc, config, account, gog, ui, helpers)
    if not known or not clients or not password.is_file():
        raise ob.SetupError('Connect Gmail or Google Calendar first', ASKS['first'])
    if new:  # it starts from one that is here already (new_account): never its sign-in or its sites
        account.pop('sites', None)
        account.pop('own_signin', None)
    account['email'], account['client'] = pick_account(ob, account, ui, known, clients, new)
    ob.left_accounts.settle(config, account)  # its id, now that it is known who it is: its folder is named after it
    place = sc.home_of(config, account['id'])
    staged = place.with_name(place.name + '.new')
    try:
        sites = held(ob, sc, config, account, gog, ui, helpers)
        signed = sites is None
        if signed:
            sites = sign_in(ob, sc, helpers, config, account, gog, ui, staged)
        if not sites:
            raise ob.setup_problem('search_console', 'search_console_no_site')
        if not (getattr(ui, 'reconnect', False) and set(account.get('sites') or []) & set(sites)):  # Reconnect: only the sign-in
            account['sites'] = pick_sites(sc, helpers, config, account, ui, sites, staged if signed else None)
        if getattr(ui, 'cancelled', False):  # Cancel while Google was still answering
            raise ob.SetupError('Stopped')
        if signed:
            put(staged, place)
            account['own_signin'] = True
        elif not account['own_signin']:
            shutil.rmtree(place, ignore_errors=True)  # the address's own sign-in reads it now: an ended one of ours goes
    finally:
        shutil.rmtree(staged, ignore_errors=True)  # stopped or refused: the new sign-in goes, one it had stays


def change_sites(ob, sc, config, account, gog, ui, helpers):
    """Other sites on the sign-in it has (Change on its card): nothing is signed in again."""
    try:
        sites = sc.Source(config, account, helpers).sites()
    except helpers.SourceError as error:
        raise problem(ob, config, account, gog, ui, error) from None
    picked = pick_sites(sc, helpers, config, account, ui, sites) if sites else []
    if not picked:
        raise ob.setup_problem('search_console', 'search_console_no_site')
    if getattr(ui, 'cancelled', False):
        raise ob.SetupError('Stopped')
    account['sites'] = picked


def put(staged, place):
    """The new sign-in takes its place, last of all."""
    old = place.with_name(place.name + '.old')
    shutil.rmtree(old, ignore_errors=True)
    if place.exists():
        place.rename(old)
    staged.rename(place)
    shutil.rmtree(old, ignore_errors=True)


def pick_account(ob, account, ui, known, clients, new):
    """(address, Google app): the one it had when it is set up again (its figures are that account's), else one connected here,
    or another."""
    apps = {email: client for email, client in reversed(known) if client in clients}
    email = '' if new else account.get('email')
    if not email:
        email = ui.choose(ASKS['account'], [(e, e) for e in dict.fromkeys(e for e, _ in known)] + [('', ASKS['other'])]) \
            or ui.ask('Google account', always=True)
    if not re.fullmatch(r'[^@\s]+@[^@\s]+', email or ''):
        raise ob.SetupError('No Google account given', ASKS['again'])
    kept = account.get('client') if account.get('client') in clients and account.get('email') == email else None
    return email, kept or apps.get(email) or clients[0]


def held(ob, sc, config, account, gog, ui, helpers):
    """The sites a sign-in that is here already reads, or None: its own from before, else the address's one in gog when it
    says it holds Search Console. gog lists what was asked for, not what was ticked, so it is read once to know. With the API
    off in the owner's Google project it stops here: signing in again wouldn't help."""
    for own in ([True] if account.get('own_signin') else []) + [False]:
        tried = {**account, 'own_signin': own}
        try:
            if own or granted(sc, config, account, helpers):
                sites = sc.Source(config, tried, helpers).sites()
                account['own_signin'] = own
                return sites
        except helpers.SourceError as error:
            if API_OFF in str(error):
                raise problem(ob, config, account, gog, ui, error) from None
    return None


def granted(sc, config, account, helpers):
    import next_actions
    try:
        return bool(set(sc.SCOPES) & next_actions.granted_scopes(config, helpers.credential, account))
    except (next_actions.OwnerError, OSError, ValueError, KeyError, TypeError):
        return False


def sign_in(ob, sc, helpers, config, account, gog, ui, new):
    """One Google consent, for Search Console only, in a folder of its own (new). The sites it opens."""
    shutil.rmtree(new, ignore_errors=True)
    copy_app(ob, config, gog, account['client'], new)
    env = sc.gog_env(config, account, helpers.credential, new)
    alone(ob, gog, env, account['client'], new)
    args = [gog, 'auth', 'add', account['email'], '--client', account['client'], '--services', 'searchconsole', '--readonly', '--force-consent', '--remote']

    def start():
        first = ob.run(args + ['--step', '1'], env=env, timeout=60)
        url = next(iter(re.findall(r'https://accounts\.google\.com/\S+', first.stdout + '\n' + first.stderr)), None)
        if first.returncode or not url:
            raise ob.SetupError('The Google sign-in could not start', 'try again in a minute')
        return url

    def finish(landed):
        return google_step.refused(ob.run(args + ['--step', '2', '--auth-url', landed], env=env, timeout=120))
    google_step.sign_in(ob, ui, account['email'], False, start, finish)
    try:
        sites = sc.Source(config, account, helpers, new).sites()
    except helpers.SourceError as error:  # a box left unticked, or the API off in the owner's Google project
        raise problem(ob, config, account, gog, ui, error) from None
    return sites


def problem(ob, config, account, gog, ui, error):
    """The SetupError for a failed read. With the API off it opens the page in Google Cloud that has the Enable button, of the
    project the Google app is in when its ID says which (Google's IDs start with the project's number)."""
    found = ob.setup_problem('search_console', str(error))
    if API_OFF in str(error) and gog:
        try:
            number = re.search(r'"client_id"\s*:\s*"(\d+)-', Path(app_of(ob, config, gog, account['client'])['path']).read_text())
        except (OSError, ValueError, KeyError, TypeError, StopIteration):
            number = None
        found.open = {'url': API_PAGE.format(number[1]) if number else API_LIBRARY, 'name': 'Google Cloud'}
        if not getattr(ui, 'web', False):
            found.fix += f' ({found.open["url"]})'  # a terminal has no link beside it
    return found


def app_of(ob, config, gog, client):
    """gog's row of the Google app it signs in with: {'client', 'path', 'client_secret_in_keyring'}."""
    listed = ob.run([gog, 'auth', 'credentials', 'list', '--json'], env=ob.gog_env(config), timeout=20)
    return next(c for c in json.loads(listed.stdout)['clients'] if c['client'] == client)


def copy_app(ob, config, gog, client, new):
    """The Google app gog signs in with, into the new folder: its file, and its secret as gog's keyring holds it (still
    locked, with the same password). No account's sign-in is copied."""
    try:
        found = app_of(ob, config, gog, client)
        source = Path(found['path'])
        data = new / 'data'
        data.mkdir(parents=True, mode=0o700)
        shutil.copyfile(source, data / source.name)  # gog's own name for it: credentials.json for the app called default
        (data / source.name).chmod(0o600)
        if found.get('client_secret_in_keyring'):
            (data / 'keyring').mkdir(mode=0o700)
            name = '_gogcli_key_v1_' + base64.urlsafe_b64encode(f'client/{client}/client-secret'.encode()).decode().rstrip('=')
            shutil.copyfile(source.parent / 'keyring' / name, data / 'keyring' / name)
            (data / 'keyring' / name).chmod(0o600)
    except (OSError, ValueError, KeyError, TypeError, StopIteration):
        raise ob.SetupError('The Google app of this Machine could not be read', ASKS['older']) from None


def alone(ob, gog, env, client, new):
    """Stops unless gog really works in the new folder: an older gog that doesn't know such a folder would write over the
    sign-in for mail."""
    apps = ob.run([gog, 'auth', 'credentials', 'list', '--json'], env=env, timeout=20)
    signed = ob.run([gog, 'auth', 'list', '--json', '--no-input'], env=env, timeout=20)
    try:
        paths = [Path(c['path']).resolve() for c in json.loads(apps.stdout)['clients'] if c['client'] == client]
        ok = bool(paths) and all(new.resolve() in p.parents for p in paths) and not json.loads(signed.stdout).get('accounts')
    except (ValueError, KeyError, TypeError, AttributeError):
        ok = False
    if not ok:
        raise ob.SetupError('The Google sign-in tool on this computer is too old for Search Console', ASKS['older'])


def pick_sites(sc, helpers, config, account, ui, sites, home=None):
    """The sites to follow, any number of them: a list with each site's clicks, the most visited first (ui.choose_many). An
    account's only site isn't asked about, unless the owner came to change them. home: where the new sign-in is, when it
    isn't in its place yet.

    The clicks are read a few sites at a time (READERS). The list shows after FIRST_WAIT with what is in by then; the rest
    fills in while it is on the screen, and what isn't in after LAST_WAIT stays unknown."""
    if len(sites) == 1 and not getattr(ui, 'changing', False):
        return list(sites)
    kept, rows, lock = {s for s in account.get('sites') or [] if s in sites}, site_rows(sc, sites), threading.Lock()
    source, today, stop, done = sc.Source(config, account, helpers, home), helpers.now()[:10], threading.Event(), threading.Event()
    source.timeout, until = CALL_WAIT, time.monotonic() + LAST_WAIT

    def read(row):
        clicks = False  # couldn't be read
        try:
            if not stop.is_set() and time.monotonic() < until:
                clicks = sc.recent_clicks(source, row['value'], today)
        except helpers.SourceError as error:
            LOG.info('search_console clicks error=%s route=%s', error, error.route)
            if error.category == 'search_console_no_site':
                clicks = None  # listed, but not theirs to read: it leaves the list
            elif error.status in (None, 429):
                stop.set()  # no answer, or too many questions: the list as it is, not a wait for each site
        with lock:
            row['n'] = clicks
            if clicks is None:
                rows.remove(row)
                for part in rows:
                    part['part_of'] = '' if part['part_of'] == row['name'] else part['part_of']
            tick(rows, kept)
            if all(r['n'] is not None for r in rows):
                rows[:] = ordered(rows)
                done.set()
    web = getattr(ui, 'web', False)
    with ThreadPoolExecutor(READERS) as pool:
        for row in sorted(rows, key=lambda r: bool(r['part_of'])):
            pool.submit(read, row)
        try:
            done.wait(FIRST_WAIT if web else LAST_WAIT)
            with lock:
                tick(rows, kept)
                rows[:] = ordered(rows)  # in one step: the page reads the list as it fills
            if not rows:
                return []
            return ui.choose_many(ASKS['sites'], rows, button=ASKS['follow'], count=ASKS['clicks'], note=ASKS['less'] if kept else '')
        finally:
            stop.set()


def site_rows(sc, sites):
    """A row of the list for each site: what Google calls it, and the domain it is part of."""
    names = sc.labels(sites)
    return [{'value': s, 'name': names[s], 'about': ASKS['domain'] if sc.domain_of(s) else ASKS['address'], 'at': '' if sc.domain_of(s) else s,
             'part_of': names.get(sc.part_of(s, sites), ''), 'n': None, 'on': False} for s in sites]


def ordered(rows):
    """The most visited first, and what is part of a domain right below it."""
    found = sorted(rows, key=lambda r: (-(r['n'] or 0), r['name']))
    return [r for main in found if not main['part_of'] for r in [main, *(p for p in found if p['part_of'] == main['name'])]]


def tick(rows, kept):
    """What is ticked at first: the sites followed now. Before there are any: each one with clicks that isn't part of a
    ticked domain, whose own clicks hold them already. One whose clicks aren't known (yet) counts as visited, and when no
    site has any, all of them are ticked."""
    seen = lambda r: type(r['n']) is not int or r['n'] > 0
    none, domains = not any(map(seen, rows)), set()
    for row in sorted(rows, key=lambda r: bool(r['part_of'])):
        row['on'] = row['value'] in kept if kept else row['part_of'] not in domains and (seen(row) or none)
        if row['on']:
            domains.add(row['name'])
