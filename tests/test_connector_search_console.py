"""Google Search Console (connectors/search_console.py, machine/sources/search_console_setup.py), with a stand-in for gog that keeps
sign-ins on disk the way gog does: one per address and app, a new one replacing the last, in the folder GOG_HOME names.
Made-up sites and numbers; no live calls.

What matters most is held here: connecting it never touches the sign-in for mail and calendar, also when Google's page is
closed halfway, a box is left unticked or another account signs in. Then: only reading calls, a day stored once, the
overview's numbers, one refused site not stopping the others, and nothing offered on a hosted Machine."""
import datetime as dt
import hashlib
import json
import os
import stat
import sys
import tempfile
import types
import unittest
from pathlib import Path
from unittest.mock import patch

import machine.main as machine_main
import machine.sources.connectors as machine_sources_connectors
import onboarding
from connectors import search_console as sc
from machine.knowledge import page_figures
from machine.sources import search_console_setup as setup
from machine.sources import reading as sources

NOW = '2026-11-20T12:00:00+00:00'
LAST = '2026-11-17'  # the last settled day
READONLY = 'https://www.googleapis.com/auth/webmasters.readonly'
MAIL = ['https://www.googleapis.com/auth/calendar.readonly', 'https://www.googleapis.com/auth/gmail.modify']

FAKE = r'''#!%s
import base64, datetime as dt, json, os, pathlib, sys, urllib.parse
args, world = sys.argv[1:], pathlib.Path(%r)
said = json.loads((world / 'world.json').read_text())
home = os.environ.get('GOG_HOME')
if said.get('old_gog'):
    home = None  # one from before GOG_HOME: it goes on in the usual folder
data = pathlib.Path(home) / 'data' if home else world / 'gogcli'
ring = data / 'keyring'
with (world / 'calls.jsonl').open('a') as log:
    log.write(json.dumps({'args': args, 'own': bool(home)}) + '\n')
def flag(name, default=None):
    return args[args.index(name) + 1] if name in args else default
def stop(text):
    sys.stderr.write(text); sys.exit(1)
if os.environ.get('GOG_KEYRING_PASSWORD') != 'made-up':
    stop('keyring: wrong password')
def name(key):
    return ring / ('_gogcli_key_v1_' + base64.urlsafe_b64encode(key.encode()).decode().rstrip('='))
def tokens():
    return [json.loads(f.read_text()) for f in sorted(ring.glob('_gogcli_key_v1_*')) if f.read_text().startswith('{')] if ring.exists() else []
if args[:3] == ['auth', 'credentials', 'list']:
    print(json.dumps({'clients': [{'client': 'default' if f.stem == 'credentials' else f.stem.removeprefix('credentials-'), 'path': str(f), 'default': False, 'client_secret_in_keyring': True} for f in sorted(data.glob('credentials*.json'))]}))
elif args[:2] == ['auth', 'list']:
    print(json.dumps({'accounts': tokens()}))
elif args[:2] == ['auth', 'add']:
    email, client = args[2], flag('--client')
    if not name(f'client/{client}/client-secret').exists() or not (data / ('credentials.json' if client == 'default' else f'credentials-{client}.json')).exists():
        stop('no client secret')
    scopes = {'searchconsole': 'webmasters.readonly' if '--readonly' in args else 'webmasters'}[flag('--services')]
    if flag('--step') == '1':
        print('auth_url\thttps://accounts.google.com/o/oauth2/v2/auth?' + urllib.parse.urlencode({'scope': scopes, 'login_hint': email}))
        sys.exit()
    got = dict(urllib.parse.parse_qsl(urllib.parse.urlsplit(flag('--auth-url')).query))
    if not got.get('code'):
        stop('no code found in URL')
    if got.get('as', email) != email:
        stop(f"authorized as {got['as']}, expected {email}")
    # as gog: what was asked is written down, whatever was ticked, and it replaces what this address had
    ring.mkdir(parents=True, exist_ok=True)
    name(f'token:{client}:{email}').write_text(json.dumps({'email': email, 'client': client, 'services': ['searchconsole'], 'scopes': ['https://www.googleapis.com/auth/' + scopes],
                                                           'ticked': got.get('ticked', 'yes') == 'yes'}))
elif args[0] == 'searchconsole':
    if '--readonly' not in args:
        stop('a changing call')
    held = next((x for x in tokens() if x['email'] == flag('--account') and x['client'] == flag('--client')), None)
    if not held:
        stop('No auth for searchconsole ' + flag('--account'))
    if said.get('ended'):
        stop('oauth2: "invalid_grant" "Token has been expired or revoked."')
    if said.get('api_off'):
        stop('search console API is not enabled for this OAuth project. Enable it at https://console.cloud.google.com/apis/library/searchconsole.googleapis.com')
    if not held.get('ticked') or not any('webmasters' in s for s in held['scopes']):
        stop('insufficient permissions for Search Console API. Re-authorize with: gog auth add <email> --services searchconsole')
    if args[1:3] == ['sites', 'list']:
        print(json.dumps({'sites': [{'siteUrl': s, 'permissionLevel': 'siteUnverifiedUser' if s in said.get('unverified', []) else 'siteOwner'} for s in said['sites']]}))
        sys.exit()
    if '--request' in args:  # gog 0.43 sends --type (its own default too) as searchType next to whatever the request says
        stop('Google API error (400 badRequest): type and searchType fields cannot be used together')
    site, ask = args[2], {'startDate': flag('--from'), 'endDate': flag('--to'), 'dimensions': flag('--dimensions').split(',')}
    if site in said.get('refused', []):
        stop("googleapi: Error 403: User does not have sufficient permission for site '" + site + "'. See also: https://support.google.com/webmasters/answer/2451999.")
    if ask['dimensions'] == ['DATE']:
        day, rows = dt.date.fromisoformat(ask['startDate']), []
        while day.isoformat() <= min(ask['endDate'], said['last']):
            if day.isoformat() >= said.get('from', '2025-01-01') and said['sites'][site]:
                rows.append({'keys': [day.isoformat()], 'clicks': said['sites'][site], 'impressions': 1000, 'ctr': .01, 'position': 14.34})
            day += dt.timedelta(days=1)
    else:
        now = ask['endDate'] == said['last']
        rows = [{'keys': k, 'clicks': c, 'impressions': i, 'ctr': 0, 'position': p} for k, c, i, p in (said['now'] if now else said['before'])[ask['dimensions'][0]]]
    print(json.dumps({'site_url': site, 'rows': rows or None}))
else:
    stop('unsupported')
'''
NUMBERS = {'now': {'QUERY': [(['example tools'], 200, 900, 1.2), (['best crm 2026'], 34, 4100, 6.4), (['acme, the maker'], 12, 80, 2)],
                   'PAGE': [(['https://acme.example/'], 210, 2000, 3), (['https://www.acme.example/pricing?plan=a'], 40, 700, 5), (['https://shop.acme.example/pots'], 9, 90, 8)]},
           'before': {'QUERY': [(['example tools'], 195, 900, 1.2), (['old name'], 30, 300, 4), (['best crm 2026'], 20, 3000, 8)],
                      'PAGE': [(['https://acme.example/'], 200, 2000, 3), (['https://www.acme.example/pricing?plan=a'], 80, 700, 5)]}}


class Asked:
    """The dashboard's questions, answered in turn: by the text of a choice, or a function of the question."""
    interactive, web, marks, extra = True, True, False, None

    def __init__(self, *answers, reconnect=False):
        self.answers, self.reconnect, self.seen, self.google = list(answers), reconnect, [], None

    def say(self, text=''):
        pass

    def choose(self, prompt, options):
        if len(options) == 1:
            return options[0][0]
        self.seen.append((prompt, [text for _, text in options]))
        wanted = self.answers.pop(0)
        if isinstance(wanted, Exception):
            raise wanted
        return next(value for value, text in options if text == wanted)

    def ask(self, prompt, default='', always=False):
        self.google, self.extra = self.extra or self.google, None
        self.seen.append((prompt, None))
        wanted = self.answers.pop(0)
        if isinstance(wanted, Exception):
            raise wanted
        return wanted(self) if callable(wanted) else wanted


BACK = 'http://127.0.0.1:1/oauth2/callback?state=s&code=c'
SAM, KIM = 'sam@acme.example', 'kim@acme.example'


@unittest.skipIf(os.name == 'nt', 'the stand-in for gog is a script')
class Base(unittest.TestCase):
    def setUp(self):
        self.temp = tempfile.TemporaryDirectory()
        self.addCleanup(self.temp.cleanup)
        self.root = Path(self.temp.name).resolve()
        self.gog = self.root / 'gog'
        self.gog.write_text(FAKE % (sys.executable, str(self.root)))
        self.gog.chmod(self.gog.stat().st_mode | stat.S_IXUSR)
        self.world(sites={'sc-domain:acme.example': 40}, last=LAST, **NUMBERS)
        self.main = self.root / 'gogcli'
        (self.main / 'keyring').mkdir(parents=True)
        (self.main / 'credentials-work.json').write_text('{"installed": {"client_id": "made-up"}}')
        self.ring('client/work/client-secret').write_text('locked')
        for email in (KIM, SAM):
            self.ring(f'token:work:{email}').write_text(json.dumps({'email': email, 'client': 'work', 'services': ['calendar', 'gmail'], 'scopes': MAIL}))
        (self.root / 'gog-password').write_text('made-up\n')
        self.config = {'accounts': [{'id': 'work-gmail', 'service': 'gmail', 'transport': 'gog', 'email': SAM, 'client': 'work', 'boundary': 'work:Acme'},
                                    {'id': 'work-calendar', 'service': 'calendar', 'transport': 'gog', 'email': SAM, 'client': 'work', 'boundary': 'work:Acme'}],
                       'database': str(self.root / 'data' / 'events.sqlite'), 'gog': str(self.gog), 'credentials': {'gog-password': str(self.root / 'gog-password')}}
        (self.root / 'data').mkdir()
        self.path = self.root / 'config.json'
        self.path.write_text(json.dumps(self.config))
        patch.object(onboarding, 'gog_accounts', lambda gog: [(a['email'], a['client']) for a in map(self.token, (KIM, SAM))]).start()
        environ = {k: v for k, v in os.environ.items() if not k.startswith('GOG_')}
        patch.dict(os.environ, {**environ, 'GOG_KEYRING_PASSWORD': 'made-up'}, clear=True).start()
        self.addCleanup(patch.stopall)
        self.helpers = types.SimpleNamespace(**{**vars(machine_sources_connectors.CONNECTOR_HELPERS), 'now': lambda: NOW})
        patch.object(machine_sources_connectors.CONNECTOR_HELPERS, 'now', lambda: NOW).start()

    def world(self, **said):
        path = self.root / 'world.json'
        path.write_text(json.dumps({**(json.loads(path.read_text()) if path.exists() else {}), **said}))

    def ring(self, key):
        import base64
        return self.main / 'keyring' / ('_gogcli_key_v1_' + base64.urlsafe_b64encode(key.encode()).decode().rstrip('='))

    def token(self, email):
        return json.loads(self.ring(f'token:work:{email}').read_text())

    def calls(self):
        return [json.loads(line) for line in (self.root / 'calls.jsonl').read_text().splitlines()]

    def snapshot(self):
        """Every byte of the sign-in for mail and calendar."""
        return {str(f): hashlib.sha256(f.read_bytes()).hexdigest() for f in sorted(self.main.rglob('*')) if f.is_file()}

    def connect(self, *answers, account_id=None, **more):
        ui = Asked(*answers, **more)
        account = onboarding.connect(self.path, 'search_console', ui, account_id, restart=False)
        return account, ui


class Connecting(Base):
    def setUp(self):
        super().setUp()
        self.before = self.snapshot()

    def tearDown(self):
        self.assertEqual(self.snapshot(), self.before, 'the sign-in for mail and calendar was touched')
        saved = [a for a in json.loads(self.path.read_text())['accounts'] if a['service'] != 'search_console']
        self.assertEqual(saved, self.config['accounts'])

    def nothing_left(self):
        left = self.root / 'data' / 'credentials' / 'search-console'
        self.assertEqual([p.name for p in left.iterdir()] if left.exists() else [], [])
        self.assertFalse(any(a['service'] == 'search_console' for a in json.loads(self.path.read_text())['accounts']))

    def test_one_consent_for_search_console_alone_in_its_own_folder(self):
        account, ui = self.connect('Work · Acme', SAM, BACK)
        self.assertEqual((account['email'], account['client'], account['own_signin'], account['sites']), (SAM, 'work', True, ['sc-domain:acme.example']))
        self.assertIn('scope=webmasters.readonly&', ui.google['google']['url'] + '&')
        for call in self.calls():
            if call['args'][:2] == ['auth', 'add']:
                self.assertTrue(call['own'])
                self.assertEqual(call['args'][call['args'].index('--services') + 1], 'searchconsole')
                self.assertIn('--readonly', call['args'])
        home = sc.home_of(self.config, account['id'])
        self.assertEqual(stat.S_IMODE((home / 'data').stat().st_mode), 0o700)
        from machine.export import moving
        self.assertTrue(all(moving._secret_place(f, f.relative_to(self.root)) for f in home.rglob('*') if f.is_file()))

    def test_googles_page_closed_leaves_nothing(self):
        with self.assertRaisesRegex(onboarding.SetupError, 'Stopped'):
            self.connect('Work · Acme', SAM, onboarding.SetupError('Stopped'))
        self.nothing_left()

    def test_a_box_left_unticked_says_so_and_leaves_nothing(self):
        with self.assertRaises(onboarding.SetupError) as caught:
            self.connect('Work · Acme', SAM, BACK + '&ticked=no')
        self.assertIn('leave Search Console ticked', caught.exception.fix)
        self.nothing_left()

    def test_another_account_or_a_no_on_googles_page_asks_again_and_leaves_nothing(self):
        for back, why in ((BACK + '&as=' + KIM, 'other'), ('http://127.0.0.1:1/oauth2/callback?error=access_denied', 'denied'), ('nonsense', 'address')):
            asked = []

            def stopped(ui):
                asked.append(ui.google['google'])
                raise onboarding.SetupError('Stopped')
            with self.assertRaisesRegex(onboarding.SetupError, 'Stopped'):
                self.connect('Work · Acme', SAM, back, stopped)
            self.assertEqual([g['why'] for g in asked], [why])
            self.nothing_left()
        account, _ = self.connect('Work · Acme', SAM, BACK + '&as=' + KIM, BACK)  # and then the right one
        self.assertEqual(account['email'], SAM)

    def test_the_api_off_in_their_project_says_what_to_turn_on(self):
        self.world(api_off=True)
        with self.assertRaisesRegex(onboarding.SetupError, 'off in your Google Cloud project') as caught:
            self.connect('Work · Acme', SAM, BACK)
        self.assertIn('press Enable', caught.exception.fix)
        self.assertEqual(caught.exception.open, {'url': 'https://console.cloud.google.com/apis/library/searchconsole.googleapis.com', 'name': 'Google Cloud'})
        self.nothing_left()
        # with the project's number in the Google app's ID: that project's own page
        (self.main / 'credentials-work.json').write_text('{"installed": {"client_id": "123456789012-madeup.apps.googleusercontent.com"}}')
        self.before = self.snapshot()
        with self.assertRaises(onboarding.SetupError) as caught:
            self.connect('Work · Acme', SAM, BACK)
        self.assertEqual(caught.exception.open['url'], 'https://console.developers.google.com/apis/api/searchconsole.googleapis.com/overview?project=123456789012')

    def test_with_the_api_off_a_sign_in_that_holds_it_is_not_asked_again(self):
        account, _ = self.connect('Work · Acme', SAM, BACK)
        self.world(api_off=True)
        ui = Asked(reconnect=True)
        with self.assertRaisesRegex(onboarding.SetupError, 'off in your Google Cloud project'):
            onboarding.connect(self.path, 'search_console', ui, account_id=account['id'], restart=False)
        self.assertIsNone(ui.google)
        self.world(api_off=False)  # turned on: the sign-in it had works again
        self.assertEqual(sc.Source(json.loads(self.path.read_text()), account, self.helpers).sites(), ['sc-domain:acme.example'])

    def test_an_older_gog_is_stopped_before_it_signs_in(self):
        self.world(old_gog=True)
        with self.assertRaisesRegex(onboarding.SetupError, 'too old'):
            self.connect('Work · Acme', SAM, BACK)
        self.assertFalse([c for c in self.calls() if c['args'][:2] == ['auth', 'add']])
        self.nothing_left()

    def test_the_google_app_gog_calls_default(self):
        (self.main / 'credentials-work.json').rename(self.main / 'credentials.json')
        self.ring('client/work/client-secret').rename(self.ring('client/default/client-secret'))
        self.before = self.snapshot()
        with patch.object(onboarding, 'gog_accounts', lambda gog: [(SAM, 'default')]):
            account, _ = self.connect('Work · Acme', SAM, BACK)
        self.assertEqual((account['client'], account['sites']), ('default', ['sc-domain:acme.example']))

    def test_another_address_after_a_disconnect_reads_from_its_own_folder(self):
        first, _ = self.connect('Work · Acme', SAM, BACK)
        store = machine_main.Store(self.root / 'data' / 'events.sqlite')
        sc.sync(store, json.loads(self.path.read_text()), first, self.helpers)
        onboarding.disconnect(self.path, first['id'])
        second, _ = self.connect('Work · Acme', KIM, BACK)
        self.assertNotEqual(second['id'], first['id'])
        self.assertEqual(sc.Source(json.loads(self.path.read_text()), second, self.helpers).sites(), ['sc-domain:acme.example'])
        self.assertEqual([p.name for p in (self.root / 'data' / 'credentials' / 'search-console').iterdir()], [sc.home_of(self.config, second['id']).name])

    def test_redoing_it_in_a_terminal_keeps_its_google_account(self):
        account, _ = self.connect('Work · Acme', SAM, BACK)
        again, ui = self.connect(f'redo {account["id"]} ({SAM})')
        self.assertEqual((again['id'], again['email']), (account['id'], SAM))
        self.assertNotIn('Which Google account do you use for Search Console?', [prompt for prompt, _ in ui.seen])

    def test_cancel_while_google_answers_connects_nothing_and_keeps_what_was(self):
        def cancelled(ui):
            ui.cancelled = True
            return BACK
        with self.assertRaisesRegex(onboarding.SetupError, 'Stopped'):
            self.connect('Work · Acme', SAM, cancelled)
        self.nothing_left()
        account, _ = self.connect('Work · Acme', SAM, BACK)
        self.world(ended=True, sites={'sc-domain:acme.example': 40, 'sc-domain:pots.example': 2})
        home = sc.home_of(self.config, account['id'])
        was = {f.name: f.read_bytes() for f in home.rglob('*') if f.is_file()}

        def back(ui):
            self.world(ended=False)
            return BACK
        with self.assertRaisesRegex(onboarding.SetupError, 'Stopped'):  # signed in again, then stopped at the sites
            self.connect(back, onboarding.SetupError('Stopped'), account_id=account['id'], reconnect=True)
        self.assertEqual({f.name: f.read_bytes() for f in home.rglob('*') if f.is_file()}, was)
        self.assertEqual([p.name for p in home.parent.iterdir()], [home.name])

    def test_no_sites_or_cancelling_at_the_sites_leaves_no_sign_in(self):
        self.world(sites={'sc-domain:acme.example': 40}, unverified=['sc-domain:acme.example'])
        with self.assertRaisesRegex(onboarding.SetupError, 'no sites'):
            self.connect('Work · Acme', SAM, BACK)
        self.nothing_left()
        self.world(sites={'sc-domain:acme.example': 40, 'sc-domain:pots.example': 2}, unverified=[])
        with self.assertRaisesRegex(onboarding.SetupError, 'Stopped'):
            self.connect('Work · Acme', SAM, BACK, onboarding.SetupError('Stopped'))
        self.nothing_left()

    def test_the_sites_offered_leave_out_what_would_count_twice(self):
        self.world(sites={'https://www.acme.example/': 30, 'sc-domain:pots.example': 2, 'sc-domain:acme.example': 40, 'https://garden.example/blog/': 9})
        account, ui = self.connect('Work · Acme', SAM, BACK, 'All: acme.example, garden.example/blog, pots.example')
        self.assertEqual(ui.seen[-1], ('Which sites do you want to follow?', ['All: acme.example, garden.example/blog, pots.example', 'acme.example', 'garden.example/blog',
                                                                             'pots.example']))
        self.assertEqual(account['sites'], ['sc-domain:acme.example', 'https://garden.example/blog/', 'sc-domain:pots.example'])
        # signing in again keeps its sign-in while that works, and leads with the sites it has
        again, ui = self.connect('The same as now: acme.example, garden.example/blog, pots.example', account_id=account['id'], reconnect=True)
        self.assertEqual((again['sites'], ui.google), (account['sites'], None))

    def test_a_domain_and_its_own_addresses_ask_nothing(self):
        self.world(sites={'https://www.acme.example/': 30, 'sc-domain:acme.example': 40, 'https://shop.acme.example/': 9})
        account, ui = self.connect('Work · Acme', SAM, BACK)
        self.assertEqual((account['sites'], ui.answers), (['sc-domain:acme.example'], []))

    def test_many_sites_stay_a_short_list(self):
        self.world(sites={f'sc-domain:site{n}.example': n for n in range(30)})
        account, ui = self.connect('Work · Acme', SAM, BACK, 'The 5 most visited: site19.example, site18.example, site17.example…')
        self.assertEqual((len(account['sites']), len(ui.seen[-1][1])), (5, 8))

    def test_a_failed_new_sign_in_keeps_the_one_it_had(self):
        account, _ = self.connect('Work · Acme', SAM, BACK)
        home = sc.home_of(self.config, account['id'])
        was = {f.name: f.read_bytes() for f in home.rglob('*') if f.is_file()}
        self.world(ended=True)
        with self.assertRaises(onboarding.SetupError):
            self.connect(BACK + '&ticked=no', account_id=account['id'], reconnect=True)
        self.assertEqual({f.name: f.read_bytes() for f in home.rglob('*') if f.is_file()}, was)
        self.assertEqual([p.name for p in home.parent.iterdir()], [home.name])

    def test_a_new_sign_in_that_fails_its_last_check_gives_the_old_one_back(self):
        account, _ = self.connect('Work · Acme', SAM, BACK)
        home = sc.home_of(self.config, account['id'])
        (home / 'data' / 'mark').write_text('the one from before')
        was = {str(f.relative_to(home)): f.read_bytes() for f in home.rglob('*') if f.is_file()}
        self.world(ended=True)

        def back(ui):  # Google says yes and the new one lists the sites; then the check of the whole connection fails
            self.world(ended=False)
            return BACK
        with patch.object(onboarding, 'check', return_value='search_console_permission'), self.assertRaises(onboarding.SetupError):
            self.connect(back, account_id=account['id'], reconnect=True)
        self.assertEqual({str(f.relative_to(home)): f.read_bytes() for f in home.rglob('*') if f.is_file()}, was)
        self.world(ended=True)
        self.connect(back, account_id=account['id'], reconnect=True)  # one that works takes its place
        self.assertFalse((home / 'data' / 'mark').exists())

    def test_disconnecting_removes_only_its_own_sign_in(self):
        account, _ = self.connect('Work · Acme', SAM, BACK)
        onboarding.disconnect(self.path, account['id'])
        self.nothing_left()

    def test_a_hosted_machine_offers_nothing(self):
        names = lambda config: [s['name'] for s in onboarding.catalog(config)]
        self.assertIn('search_console', names(self.config))
        self.assertNotIn('search_console', names({**self.config, 'manage_url': 'https://account.example'}))
        from machine.knowledge import page_figures  # nor does a page ask to connect it
        offered = lambda **config: page_figures.connected(types.SimpleNamespace(config={'accounts': [], **config}), None, None)['not_connected']
        self.assertIn('search_console', offered())
        self.assertNotIn('search_console', offered(manage_url='https://account.example'))
        self.path.write_text(json.dumps({**self.config, 'manage_url': 'https://account.example'}))
        with self.assertRaisesRegex(onboarding.SetupError, 'isn’t available'):
            self.connect('Work · Acme')


class Held(Base):
    def test_an_address_that_holds_it_already_is_asked_nothing(self):
        both = {**self.token(SAM), 'scopes': [*MAIL, 'https://www.googleapis.com/auth/webmasters'], 'ticked': True}
        self.ring(f'token:work:{SAM}').write_text(json.dumps(both))
        before = self.snapshot()
        account, ui = self.connect('Work · Acme', SAM)
        self.assertEqual((account['own_signin'], ui.google), (False, None))
        self.assertEqual(self.snapshot(), before)

    def test_work_or_personal_is_its_own_and_not_the_addresss(self):
        account, _ = self.connect('Work · Acme', SAM, BACK)
        self.assertEqual(onboarding.set_boundary(self.path, account['id'], 'personal'), [account['id']])
        self.assertEqual(onboarding.set_boundary(self.path, 'work-gmail', 'Acme'), ['work-gmail', 'work-calendar'])
        boundaries = {a['id']: a['boundary'] for a in json.loads(self.path.read_text())['accounts']}
        self.assertEqual((boundaries[account['id']], boundaries['work-gmail']), ('personal:me', 'work:Acme'))

    def test_one_that_only_says_it_holds_it_gets_the_consent(self):
        self.ring(f'token:work:{SAM}').write_text(json.dumps({**self.token(SAM), 'scopes': [*MAIL, READONLY], 'ticked': False}))
        before = self.snapshot()
        account, ui = self.connect('Work · Acme', SAM, BACK)
        self.assertTrue(account['own_signin'] and ui.google)
        self.assertEqual(self.snapshot(), before)


class Reading(Base):
    def setUp(self):
        super().setUp()
        self.ring(f'token:work:{SAM}').write_text(json.dumps({**self.token(SAM), 'scopes': [READONLY], 'ticked': True}))
        self.account = {'id': 'acme-search', 'service': 'search_console', 'transport': 'gog-search', 'boundary': 'work:Acme', 'email': SAM, 'client': 'work',
                        'sites': ['sc-domain:acme.example']}
        self.store = machine_main.Store(self.root / 'data' / 'events.sqlite')

    def sync(self, **config):
        return sc.sync(self.store, {**self.config, **config}, self.account, self.helpers)

    def rows(self, kind):
        with self.store.connect() as db:
            return [dict(r) for r in db.execute('SELECT * FROM events WHERE kind=? ORDER BY occurred_at', ('search_console.' + kind,))]

    def test_a_teams_graph_never_gets_the_figures(self):
        from machine.fleet import shared_connectors
        from machine.shared_graph import core as shared_graph
        self.sync()
        with self.store.connect() as db:
            shared_graph.ensure(db)
            work = shared_graph.Scope(db, ['acme-search'], ['acme.example'], [SAM])  # a Work account, shared with the Work Fleet
            personal = shared_graph.Scope(db, ['another-account'], ['acme.example'], [SAM])  # a Personal one isn't among its accounts
            for row in self.rows('day') + self.rows('trend'):
                self.assertEqual(shared_graph.visibility(db, work, row), 'private')
                self.assertIsNone(shared_graph.visibility(db, personal, row))
            records, threads, _, _ = shared_graph.collect(db, work, b'k' * 32, b's' * 32)
            self.assertEqual((records, threads), ({}, {}))
        self.assertFalse(shared_connectors.shareable(self.account))  # and the connection can't be shared either

    def test_first_run_stores_a_month_and_an_overview_as_reviewed_reference(self):
        self.sync()
        days, [trend] = self.rows('day'), self.rows('trend')
        self.assertEqual((len(days), days[0]['occurred_at'][:10], days[-1]['occurred_at'][:10]), (28, '2026-10-21', LAST))
        self.assertEqual((days[-1]['title'], days[-1]['body']), ('acme.example in Google Search, 2026-11-17',
                                                                'Clicks: 40\nImpressions: 1,000\nClick rate: 4.0%\nAverage position: 14.3'))
        lines = dict(line.split(': ', 1) for line in trend['body'].splitlines())
        self.assertEqual(lines['Clicks'], '1,120 (the same as before, 1,120)')
        self.assertEqual(lines['Average position'], '14.3 (was 14.3; lower is better)')
        self.assertTrue(lines['Clicks by week (first day)'].endswith('2026-11-11 280'))
        self.assertEqual(lines['Searches with more clicks'], 'best crm 2026 (34 clicks, was 20), acme, the maker (12 clicks, was 0)')
        self.assertEqual(lines['Searches with fewer clicks'], 'old name (0 clicks, was 30)')
        self.assertEqual(lines['Pages with fewer clicks'], '/pricing?plan=a (40 clicks, was 80)')
        self.assertEqual(lines['Top pages'], '/ (210 clicks · 2,000 impressions · position 3.0), /pricing?plan=a (40 clicks · 700 impressions · position 5.0), '
                                             'shop.acme.example/pots (9 clicks · 90 impressions · position 8.0)')
        self.assertIn('resource_id=sc-domain%3Aacme.example', json.loads(trend['metadata'])['source_url'])
        with self.store.connect() as db:
            self.assertEqual(db.execute('SELECT COUNT(*) FROM events WHERE analyzed_version<version').fetchone()[0], 0)  # reviewed: never a to-do
        self.assertEqual(self.store.checkpoint('acme-search')['account_name'], 'acme.example')

    def test_a_later_run_asks_once_when_there_is_no_new_day(self):
        self.sync()
        asked = len(self.calls())
        self.assertEqual(self.sync()['events'], 0)
        self.assertEqual(len(self.calls()) - asked, 1)
        self.world(last='2026-11-18')
        self.sync()
        self.assertEqual((len(self.rows('day')), len(self.rows('trend'))), (29, 1))
        self.assertTrue(all('--readonly' in c['args'] and c['args'][1] in ('query', 'sites') for c in self.calls() if c['args'][0] == 'searchconsole'))

    def test_a_site_without_visits_is_quiet_and_one_refused_does_not_stop_the_others(self):
        self.world(sites={'sc-domain:acme.example': 40, 'sc-domain:new.example': 0, 'sc-domain:gone.example': 3}, refused=['sc-domain:gone.example'])
        self.account['sites'] = ['sc-domain:gone.example', 'sc-domain:new.example', 'sc-domain:acme.example']
        self.sync()
        self.assertEqual({json.loads(r['metadata'])['brand'] for r in self.rows('day')}, {'acme.example'})
        self.assertEqual(self.store.checkpoint('acme-search')['account_name'], 'gone.example +2')
        self.account['sites'] = ['sc-domain:gone.example']
        with self.assertRaises(sources.SourceError) as caught:
            self.sync()
        self.assertEqual(str(caught.exception), 'search_console_no_site:HTTP_403')

    def test_an_ended_sign_in_asks_the_owner(self):
        self.world(ended=True)
        with self.assertRaises(sources.SourceError) as caught:
            self.sync()
        self.assertEqual(str(caught.exception), 'search_console_signin_expired')
        self.assertNotIn(SAM, str(caught.exception))

    def test_pages_get_a_year_once_and_read_the_numbers(self):
        self.sync(living_pages=True)
        self.assertGreater(len(self.rows('day')), 350)
        asked = len(self.calls())
        self.sync(living_pages=True)
        self.assertEqual(len(self.calls()) - asked, 1)
        rows = [{**r, 'metadata': json.loads(r['metadata'])} for r in self.rows('day') + self.rows('trend')]
        found = page_figures.brand_source('search_console', self.account, 'acme.example', rows, False)
        key = 'search_console/acme.example/'
        self.assertEqual({k.removeprefix(key): (m['unit'], m['good']) for k, m in found['metrics'].items()},
                         {'clicks': ('', 'up'), 'impressions': ('', 'up'), 'click_rate': ('%', 'up'), 'average_position': ('', 'down')})
        self.assertEqual(found['tables'][key + 'searches']['rows'](28)[:2], [['example tools', '200'], ['best crm 2026', '34']])
        self.assertEqual(found['tables'][key + 'pages']['rows'](28)[0], ['/', '210'])

    def test_names_and_a_cut_list(self):
        self.assertEqual(sc.labels(['https://acme.example/', 'sc-domain:acme.example']), {'sc-domain:acme.example': 'acme.example', 'https://acme.example/': 'https://acme.example/'})
        full = [(f'q{n}', 50, 100, 1) for n in range(sc.ROWS)]
        self.assertEqual(sc.moved(full, [('other', 60, 100, 1)])[1], '')  # cut off: whether it is gone isn't known
        self.assertEqual(sc.against(5, 0), '')
        self.assertEqual(dt.date.fromisoformat(sc.back('2026-03-01', 1)), dt.date(2026, 2, 28))

    def test_gogs_words_become_labels_without_content(self):
        for text, label in (('oauth2: "invalid_grant" x', 'search_console_signin_expired'), ('googleapi: Error 429: Quota exceeded', 'search_console_http:HTTP_429'),
                            ('dial tcp: lookup searchconsole.googleapis.com: no such host', 'search_console_network'), ('odd', 'search_console_http')):
            self.assertEqual(str(sc.failure(sources.SourceError, text)), label)
        self.assertEqual(setup.ALL, 5)


if __name__ == '__main__':
    unittest.main()
