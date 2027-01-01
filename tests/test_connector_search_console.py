"""Google Search Console (connectors/search_console.py, machine/sources/search_console_setup.py), with a stand-in for gog that keeps
sign-ins on disk the way gog does: one per address and app, a new one replacing the last, in the folder GOG_HOME names.
Made-up sites and numbers; no live calls.

What matters most is held here: connecting it never touches the sign-in for mail and calendar, also when Google's page is
closed halfway, a box is left unticked or another account signs in. Then: only reading calls, a day stored once, the
overview's numbers, one refused site not stopping the others, and a hosted Machine offering it only with the control
plane's own sign-in for it, which reads the same numbers (Broker)."""
import datetime as dt
import hashlib
import json
import os
import stat
import sys
import tempfile
import time
import types
import unittest
from pathlib import Path
from unittest.mock import Mock, patch

import assistant
import machine.main as machine_main
import machine.sources.connectors as machine_sources_connectors
import onboarding
from connectors import search_console as sc
from machine.knowledge import page_figures
from machine.sources import google_api
from machine.sources import search_console_setup as setup
from machine.sources import reading as sources
from seams import patch_everywhere

NOW = '2026-11-20T12:00:00+00:00'
CALL = sc.Source.call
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
    if said.get('no_clicks') and ask['dimensions'] == ['DATE']:
        stop('dial tcp: lookup searchconsole.googleapis.com: no such host')
    if said.get('quota') and said['quota'] <= (world / 'calls.jsonl').read_text().count('"query"'):
        stop('Google API error (403 quotaExceeded): Search Analytics load quota exceeded.')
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

BROKER = {'search_console_broker': {'url': 'https://cloud.example/api/search-console/token'}}


class Asked:
    """The dashboard's questions, answered in turn: by the text of a choice, or a function of the question."""
    interactive, web, marks, extra = True, True, False, None

    def __init__(self, *answers, reconnect=False, changing=False):
        self.changing = changing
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

    def choose_many(self, prompt, rows, button=(), count='', note=''):
        """Answered with the names to tick, or None for Continue as the list stands."""
        self.rows, self.note = [dict(r) for r in rows], note
        self.seen.append((prompt, [r['name'] for r in rows]))
        wanted = self.answers.pop(0)
        if isinstance(wanted, Exception):
            raise wanted
        return [r['value'] for r in rows if (r['on'] if wanted is None else r['name'] in wanted)]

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
        with self.assertRaisesRegex(onboarding.SetupError, 'Stopped'):  # signed in again in a terminal, then stopped at the sites
            self.connect(back, onboarding.SetupError('Stopped'), account_id=account['id'])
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

    MIXED = {'https://www.acme.example/': 30, 'sc-domain:pots.example': 2, 'sc-domain:acme.example': 40, 'https://garden.example/blog/': 9,
             'sc-domain:shop.acme.example': 35, 'https://quiet.example/': 0}

    def test_the_list_names_each_site_and_ticks_the_visited_ones_once(self):
        self.world(sites=self.MIXED)
        account, ui = self.connect('Work · Acme', SAM, BACK, None)
        self.assertEqual([(r['name'], r['about'], r['at'], r['part_of'], r['n'], r['on']) for r in ui.rows], [
            ('acme.example', 'Domain property, all its addresses', '', '', 1120, True),
            ('shop.acme.example', 'Domain property, all its addresses', '', 'acme.example', 980, False),
            ('www.acme.example', 'URL prefix', 'https://www.acme.example/', 'acme.example', 840, False),
            ('garden.example/blog', 'URL prefix', 'https://garden.example/blog/', '', 252, True),
            ('pots.example', 'Domain property, all its addresses', '', '', 56, True),
            ('quiet.example', 'URL prefix', 'https://quiet.example/', '', 0, False)])
        self.assertEqual((account['sites'], ui.note), (['sc-domain:acme.example', 'https://garden.example/blog/', 'sc-domain:pots.example'], ''))

    def test_signing_in_again_keeps_the_sites_and_change_keeps_the_sign_in(self):
        self.world(sites=self.MIXED)
        account, _ = self.connect('Work · Acme', SAM, BACK, None)
        again, ui = self.connect(account_id=account['id'], reconnect=True)
        self.assertEqual((again['sites'], ui.google, ui.seen), (account['sites'], None, []))
        home = sc.home_of(self.config, account['id'])
        was = {str(f): f.read_bytes() for f in home.rglob('*') if f.is_file()}
        changed, ui = self.connect(['pots.example', 'www.acme.example'], account_id=account['id'], reconnect=True, changing=True)
        self.assertEqual([r['name'] for r in ui.rows if r['on']], ['acme.example', 'garden.example/blog', 'pots.example'])  # as followed now
        self.assertIn('stays', ui.note)
        self.assertEqual((changed['sites'], ui.google), (['https://www.acme.example/', 'sc-domain:pots.example'], None))
        self.assertEqual({str(f): f.read_bytes() for f in home.rglob('*') if f.is_file()}, was)
        self.world(ended=True)
        with self.assertRaisesRegex(onboarding.SetupError, 'ended this sign-in'):
            self.connect(account_id=account['id'], reconnect=True, changing=True)

    def test_an_only_site_asks_nothing_until_changed(self):
        account, ui = self.connect('Work · Acme', SAM, BACK)
        self.assertEqual((account['sites'], ui.answers), (['sc-domain:acme.example'], []))
        _, ui = self.connect(None, account_id=account['id'], reconnect=True, changing=True)
        self.assertEqual([r['name'] for r in ui.rows], ['acme.example'])

    def test_no_clicks_anywhere_ticks_all_and_a_site_not_theirs_to_read_is_left_out(self):
        self.world(sites={'sc-domain:new.example': 0, 'https://www.new.example/': 0, 'sc-domain:young.example': 0, 'sc-domain:gone.example': 3}, refused=['sc-domain:gone.example'])
        account, ui = self.connect('Work · Acme', SAM, BACK, None)
        self.assertEqual([(r['name'], r['on']) for r in ui.rows], [('new.example', True), ('www.new.example', False), ('young.example', True)])
        self.assertEqual(len(account['sites']), 2)

    def test_an_account_with_many_sites_shows_before_all_clicks_are_in(self):
        self.world(sites={f'sc-domain:site{n:03}.example': n for n in range(200)})

        class Later(Asked):
            def choose_many(self, prompt, rows, **more):
                self.first = [r['n'] for r in rows]
                until = time.monotonic() + 60
                while any(r['n'] is None for r in rows) and time.monotonic() < until:
                    time.sleep(.05)
                return super().choose_many(prompt, rows, **more)
        ui = Later('Work · Acme', SAM, BACK, None)
        with patch.object(setup, 'FIRST_WAIT', .3):
            account = onboarding.connect(self.path, 'search_console', ui, None, restart=False)
        self.assertGreater(ui.first.count(None), 100)
        self.assertEqual([r['name'] for r in ui.rows][:2], ['site199.example', 'site198.example'])
        self.assertEqual((len(ui.rows), len(account['sites'])), (200, 199))  # all but the one without clicks

    def test_google_not_answering_the_clicks_still_lists_and_follows(self):
        self.world(sites={f'sc-domain:site{n}.example': n for n in range(28)}, no_clicks=True)
        account, ui = self.connect('Work · Acme', SAM, BACK, None)
        self.assertEqual((len(ui.rows), {r['n'] for r in ui.rows}, len(account['sites'])), (28, {False}, 28))
        self.assertLess(len([c for c in self.calls() if c['args'][:2] == ['searchconsole', 'query']]), 9)

    def test_change_on_the_dashboard_fills_in_while_it_shows_and_saves_only_the_sites(self):
        """The whole way: connect_start with change, the rows as the page gets them, a list as the answer, the account saved."""
        self.world(sites={f'sc-domain:site{n:02}.example': n for n in range(28)})
        account, _ = self.connect('Work · Acme', SAM, BACK, ['site03.example'])
        app = object.__new__(assistant.App)
        app.config, app.config_path = json.loads(self.path.read_text()), self.path
        act = lambda name, args: app.action(name, args, owner_dashboard=True)
        with patch.object(setup, 'FIRST_WAIT', .1), patch_everywhere(assistant, 'restart_self', return_value=True):
            view = act('connect_start', {'name': 'search_console', 'account': account['id'], 'change': True})
            seen, until = [], time.monotonic() + 60
            while time.monotonic() < until and (not view.get('question') or None in [r['n'] for r in view['question']['options']]):
                seen += [len(view['question']['options'])] if view.get('question') else []
                time.sleep(.05)
                view = {**view, **act('connect_poll', {'session': view['session']})}
            rows = view['question']['options']
            self.assertEqual((view['change'], view['question']['kind'], len(rows), set(seen) <= {28}), (True, 'many', 28, True))
            self.assertEqual((rows[0]['name'], [r['name'] for r in rows if r['on']]), ('site27.example', ['site03.example']))
            self.assertNotIn('value', rows[0])
            answer = {'session': view['session'], 'question': view['question']['id']}
            for bad in (['0'], [True], {'a': 1}, [0] * 5001):
                with self.assertRaises(ValueError):
                    act('connect_answer', {**answer, 'value': bad})
            act('connect_answer', {**answer, 'value': [r['id'] for r in rows if r['name'] in ('site03.example', 'site27.example')]})
            while view['state'] == 'running' and time.monotonic() < until:
                time.sleep(.05)
                view = {**view, **act('connect_poll', {'session': view['session']})}
        self.assertEqual(view['state'], 'done', view)
        saved = next(a for a in json.loads(self.path.read_text())['accounts'] if a['id'] == account['id'])
        self.assertEqual(sorted(saved['sites']), ['sc-domain:site03.example', 'sc-domain:site27.example'])
        self.assertEqual({k: v for k, v in saved.items() if k != 'sites'}, {k: v for k, v in account.items() if k != 'sites'})
        from machine.sources.connectors import connector_says
        self.assertEqual(connector_says(saved, 'search_console')['picks'], {'label': 'Sites', 'n': 2})
        self.assertNotIn('picks', connector_says({**saved, 'shared': {'by': 'x'}}, 'search_console'))

    def test_in_a_terminal_numbers_all_or_enter(self):
        rows = [{'value': v, 'name': v, 'about': 'URL prefix', 'at': f'https://{v}/', 'part_of': '', 'n': 7, 'on': v != 'b'} for v in 'abc']
        ui, said = onboarding.UI(), []
        ui.say = said.append
        for typed, picked in (('1 3', 'ac'), ('2,3', 'bc'), ('all', 'abc'), ('', 'ac'), ('9', None)):
            with patch('builtins.input', side_effect=[typed, 'all']):
                self.assertEqual(ui.choose_many('Which', rows, count='Clicks'), list(picked or 'abc'), typed)
        self.assertEqual(said[0], '  1. * a (URL prefix, https://a/)  7')
        self.assertEqual(onboarding.UI(interactive=False).choose_many('Which', rows), ['a', 'c'])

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

    def test_a_hosted_machine_offers_it_only_with_its_own_sign_in(self):
        names = lambda config: [s['name'] for s in onboarding.catalog(config)]
        self.assertIn('search_console', names(self.config))
        self.assertNotIn('search_console', names({**self.config, 'manage_url': 'https://account.example'}))
        self.assertIn('search_console', names({**self.config, 'manage_url': 'https://account.example', **BROKER}))
        from machine.knowledge import page_figures  # nor does a page ask to connect it
        offered = lambda **config: page_figures.connected(types.SimpleNamespace(config={'accounts': [], **config}), None, None)['not_connected']
        self.assertIn('search_console', offered())
        self.assertNotIn('search_console', offered(manage_url='https://account.example'))
        self.assertIn('search_console', offered(manage_url='https://account.example', **BROKER))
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

    def test_many_sites_come_in_a_few_at_a_time_and_a_quota_waits_as_google_says(self):
        sites = [f'sc-domain:site{n}.example' for n in range(6)]
        self.world(sites={s: 5 for s in sites})
        self.account['sites'] = sites
        went = []
        with patch.object(sc, 'READ_SECONDS', 0):
            while not went or self.store.checkpoint('acme-search')['page_token']:
                self.sync()
                went.append(len(self.rows('trend')))
        self.assertEqual(went, [1, 2, 3, 4, 5, 6])  # one site a read; the collector comes back in seconds while page_token is there
        self.sync()
        self.assertEqual(len(self.rows('trend')), 6)
        # no longer followed: nothing new comes in, what is there stays; a new pick starts a new round
        self.account['sites'] = ['sc-domain:site1.example', 'sc-domain:new.example']
        self.world(sites={**{s: 5 for s in sites}, 'sc-domain:new.example': 5}, last='2026-11-18')
        self.sync()
        self.assertEqual({r['title'].split()[0] for r in self.rows('trend') if r['occurred_at'][:10] == '2026-11-18'}, {'site1.example', 'new.example'})
        self.assertEqual(len(self.rows('trend')), 7)
        # the quota ends halfway: what is in is kept, and the next read waits the quarter of an hour Google asks for
        self.account['sites'] = sites
        self.world(last='2026-11-19', quota=sum('query' in c['args'] for c in self.calls()) + 6)
        self.sync()
        self.assertTrue(self.store.checkpoint('acme-search')['round'])
        with self.assertRaises(sources.SourceError) as caught:
            self.sync()
        self.assertEqual((str(caught.exception), caught.exception.retry_after), ('search_console_http:HTTP_429', 900))

    def test_an_address_beside_its_domain_keeps_its_own_numbers_and_says_so(self):
        self.world(sites={'sc-domain:acme.example': 40, 'https://www.acme.example/': 30})
        self.account['sites'] = ['sc-domain:acme.example', 'https://www.acme.example/']
        self.sync()
        trends = {json.loads(r['metadata'])['brand']: r for r in self.rows('trend')}
        self.assertNotIn('Part of', trends['acme.example']['body'])
        self.assertTrue(trends['www.acme.example']['body'].endswith('Part of acme.example: its numbers count these too, never add them up'))
        self.assertEqual(json.loads(trends['www.acme.example']['metadata'])['part_of'], 'acme.example')

    def test_many_sites_all_refused_is_a_failure_not_a_quiet_success(self):
        sites = [f'sc-domain:site{n}.example' for n in range(3)]
        self.account['sites'] = sites
        with patch.object(sc, 'READ_SECONDS', 0):
            with patch.object(sc, 'read', side_effect=sources.SourceError('search_console_http', 400)), self.assertRaises(sources.SourceError):
                self.sync()  # the first of them already
            with patch.object(sc, 'read', side_effect=sources.SourceError('search_console_no_site', 403)):
                self.sync()
                self.sync()
                with self.assertRaises(sources.SourceError):  # the round's last
                    self.sync()

    def test_a_first_read_that_fails_comes_back_soon(self):
        from machine.app.sync import failed_wait
        refused, row = sources.SourceError('search_console_http', 400), lambda failures, success=None: {'failures': failures, 'last_success': success}
        waits = [sources.outage_backoff(refused, failed_wait(refused, r, 43200), n, failed_wait(refused, r, 43200))
                 for n, r in enumerate((None, row(1), row(2), row(3)))]
        self.assertEqual(waits, [300, 1800, 7200, 43200])
        self.assertEqual(failed_wait(refused, row(1, '2026-11-18T00:00:00+00:00'), 43200), 43200)  # it has read before
        self.assertEqual(failed_wait(refused, row(1), 300), 300)  # never later than its poll
        self.assertEqual(failed_wait(sources.SourceError('search_console_http', 429), None, 43200), 43200)
        self.assertEqual(failed_wait(sources.SourceError('x_security_check'), None, 43200), 43200)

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
        refused = sc.failure(sources.SourceError, "Google API error (400 badRequest): type and searchType fields cannot be used together for 'https://secret.example/'", 'query DATE')
        self.assertEqual((str(refused), refused.route), ('search_console_http:HTTP_400', 'query DATE badRequest type searchType'))


class Broker(Base):
    """Signed in through the control plane, on a hosted or paired Machine: Google's API itself, never gog."""
    def setUp(self):
        super().setUp()
        self.account = {'id': 'acme-web', 'service': 'search_console', 'transport': 'broker', 'boundary': 'work:Acme', 'email': SAM, 'sites': ['sc-domain:acme.example']}
        self.config = {**self.config, **BROKER, 'accounts': [self.account]}
        self.asked, self.fail = [], None
        patch.object(google_api, 'call', self.google).start()
        patch.object(sc.Source, 'call', side_effect=AssertionError('gog')).start()
        self.store = machine_main.Store(self.root / 'data' / 'events.sqlite')

    def google(self, config, credential, signin, method, params, scope, body=None, timeout=None, provider=None):
        self.asked.append((method, params, body))
        self.assertEqual((signin, scope, provider), ({'id': 'acme-web', 'email': SAM, 'transport': 'broker'}, READONLY, 'search_console'))
        if self.fail:
            raise self.fail
        said = json.loads((self.root / 'world.json').read_text())
        if method == 'search_console.sites.list':
            return {'siteEntry': [{'siteUrl': s, 'permissionLevel': 'siteOwner'} for s in said['sites']]} if said['sites'] else {}
        if body['dimensions'] != ['date']:
            when = 'now' if body['endDate'] == said['last'] else 'before'
            return {'rows': [{'keys': k, 'clicks': c, 'impressions': i, 'ctr': 0, 'position': p} for k, c, i, p in said[when][body['dimensions'][0].upper()]]}
        day, rows = dt.date.fromisoformat(body['startDate']), []
        while day.isoformat() <= min(body['endDate'], said['last']):
            rows.append({'keys': [day.isoformat()], 'clicks': said['sites'][params['siteUrl']], 'impressions': 1000, 'ctr': .01, 'position': 14.34})
            day += dt.timedelta(days=1)
        return {'rows': rows}

    def stored(self, account):
        store = machine_main.Store(self.root / 'data' / (account['transport'] + '.sqlite'))
        sc.sync(store, self.config, account, self.helpers)
        with store.connect() as db:
            return [tuple(r) for r in db.execute("SELECT kind,occurred_at,body FROM events WHERE kind LIKE 'search_console.%' ORDER BY kind,occurred_at")]

    def test_it_stores_what_gog_would_with_reading_calls_only(self):
        ours = self.stored(self.account)
        patch.stopall()  # and now the same site through gog
        self.setUp()
        self.ring(f'token:work:{SAM}').write_text(json.dumps({**self.token(SAM), 'scopes': [READONLY], 'ticked': True}))
        patch.object(google_api, 'call', side_effect=AssertionError('broker')).start()
        real = types.FunctionType(CALL.__code__, CALL.__globals__, 'call', CALL.__defaults__)
        with patch.object(sc.Source, 'call', real):
            theirs = self.stored({**self.account, 'transport': 'gog-search', 'client': 'work'})
        self.assertTrue(ours)
        self.assertEqual(ours, theirs)

    def test_only_two_methods_and_both_read(self):
        self.stored(self.account)
        self.assertEqual({m for m, _, _ in self.asked}, {'search_console.searchanalytics.query'})
        sc.check(self.config, dict(self.account), self.helpers)
        self.assertEqual({m for m, _, _ in self.asked}, {'search_console.searchanalytics.query', 'search_console.sites.list'})
        self.assertEqual({m for m in google_api.READ if m.startswith('search_console')}, {m for m, _, _ in self.asked})
        self.assertEqual({(b['type'], b['dataState']) for _, _, b in self.asked if b}, {('web', 'final')})
        base = 'https://www.googleapis.com/webmasters/v3/sites'
        self.assertEqual(google_api.url_for('search_console.sites.list', None), ('GET', base))
        self.assertEqual(google_api.url_for('search_console.searchanalytics.query', {'siteUrl': 'https://acme.example/a?b'}),
                         ('POST', base + '/https%3A%2F%2Facme.example%2Fa%3Fb/searchAnalytics/query'))  # the address stays one part of the path

    def test_the_only_site_is_followed_and_more_are_the_owners_choice(self):
        fresh = {k: v for k, v in self.account.items() if k != 'sites'}
        self.world(sites={'sc-domain:acme.example': 5})
        one = dict(fresh)
        sc.check(self.config, one, self.helpers)
        self.assertEqual(one['sites'], ['sc-domain:acme.example'])
        self.world(sites={'sc-domain:acme.example': 5, 'https://garden.example/': 0})
        more = dict(fresh)
        sc.check(self.config, more, self.helpers)
        self.assertNotIn('sites', more)
        self.asked.clear()
        with self.assertRaises(sources.SourceError) as caught:
            sc.sync(self.store, self.config, more, self.helpers)
        self.assertEqual((caught.exception.category, self.asked), ('search_console_site_required', []))
        self.assertTrue(sources.signin_ended(caught.exception))  # theirs to do, never an error report
        self.world(sites={})
        with self.assertRaises(sources.SourceError) as caught:
            sc.check(self.config, dict(fresh), self.helpers)
        self.assertEqual(caught.exception.category, 'search_console_no_site')

    def test_choosing_sites_keeps_the_sign_in_and_never_asks_gog(self):
        self.world(sites={'sc-domain:acme.example': 5, 'https://garden.example/': 0, 'sc-domain:shop.example': 9})
        account = {k: v for k, v in self.account.items() if k != 'sites'}
        for config in (self.config, {**self.config, 'manage_url': 'https://account.example'}):
            with patch.object(onboarding, 'gog_accounts', side_effect=AssertionError('gog')):
                chosen = dict(account)
                setup.step(config, chosen, Asked(['acme.example', 'garden.example'], changing=True))
                self.assertEqual(chosen, {**account, 'sites': ['sc-domain:acme.example', 'https://garden.example/']})
                with self.assertRaisesRegex(onboarding.SetupError, 'signs in with Google'):
                    setup.step(config, dict(account), Asked(reconnect=True))

    def test_a_linked_machine_signs_in_through_the_control_plane_also_with_its_own_google_app(self):
        app = object.__new__(assistant.App)
        def signs_in(accounts, offered=('search_console', 'zoom')):
            app.config, app.fleet = {**self.config, 'accounts': accounts}, Mock(signins=lambda: offered)
            return next(s for s in app.connect_catalog() if s['service'] == 'search_console').get('signin')
        gmail = {'id': 'work-gmail', 'service': 'gmail', 'transport': 'gog', 'email': SAM, 'client': 'work', 'boundary': 'work:Acme'}
        self.assertEqual(signs_in([gmail]), 'search_console')  # it comes back by itself; nothing to paste
        self.assertEqual(signs_in([]), 'search_console')
        self.assertEqual(signs_in([{**gmail, 'transport': 'broker'}]), 'search_console')
        self.assertIsNone(signs_in([], ('zoom',)))  # not open for them there: today's form
        self.assertIsNone(signs_in([], None))
        self.assertIsNone(signs_in([gmail], ('zoom',)))
        app.config, app.fleet = {**self.config, 'accounts': [gmail]}, None  # not linked: the step with its own app
        self.assertNotIn('signin', next(s for s in app.connect_catalog() if s['service'] == 'search_console'))

    def test_signed_in_again_through_the_control_plane_its_sites_and_numbers_stay(self):
        sites = ['sc-domain:acme.example', 'https://garden.example/']
        self.world(sites={**dict.fromkeys(sites, 40), 'sc-domain:shop.example': 9})
        self.ring(f'token:work:{SAM}').write_text(json.dumps({**self.token(SAM), 'scopes': [READONLY], 'ticked': True}))
        (self.root / 'fleet.token').write_text('made-up-device\n')
        before = {**self.account, 'transport': 'gog-search', 'client': 'work', 'own_signin': True, 'boundary_by': 'owner', 'sites': sites}
        mail = {'id': 'work-gmail', 'service': 'gmail', 'transport': 'gog', 'email': SAM, 'client': 'work', 'boundary': 'work:Acme'}
        config = {k: v for k, v in self.config.items() if k not in BROKER}
        config = {**config, 'accounts': [mail, before], 'credentials': {**config['credentials'], 'fleet': str(self.root / 'fleet.token')}}
        self.path.write_text(json.dumps(config))
        own = sc.home_of(config, 'acme-web')
        (own / 'data').mkdir(parents=True)

        def rows():
            with self.store.connect() as db:
                return [tuple(r) for r in db.execute("SELECT id,kind,occurred_at,body FROM events WHERE kind LIKE 'search_console.%' ORDER BY id")]
        real = types.FunctionType(CALL.__code__, CALL.__globals__, 'call', CALL.__defaults__)
        with patch.object(sc.Source, 'call', real):  # through gog, on a sign-in the address holds
            sc.sync(self.store, config, {**before, 'own_signin': False}, self.helpers)
        had = rows()
        self.assertTrue(had)
        grant = {'provider': 'search_console', 'email': SAM, 'refresh_token': 'made-up-refresh-token', 'scopes': [READONLY]}
        self.fail = google_api.BrokerError('google_scope_not_granted', 403)  # a box left unticked: all as it was
        with self.assertRaises(onboarding.SetupError):
            onboarding.connect_delivered(self.path, {'source': 'search_console', 'grant': grant})
        self.assertEqual((json.loads(self.path.read_text())['accounts'], own.exists()), ([mail, before], True))
        self.fail = None
        onboarding.connect_delivered(self.path, {'source': 'search_console', 'grant': grant})
        config = json.loads(self.path.read_text())
        now = {k: v for k, v in before.items() if k not in ('client', 'own_signin')}
        self.assertEqual(config['accounts'], [mail, {**now, 'transport': 'broker'}])
        self.assertFalse(own.exists())
        sc.sync(self.store, config, config['accounts'][1], self.helpers)
        self.assertEqual(rows(), had)  # the same numbers, once

    def test_a_hosted_card_changes_its_sites_here_and_signs_in_there(self):
        self.world(sites={'sc-domain:acme.example': 5, 'https://garden.example/': 0})
        self.path.write_text(json.dumps({**self.config, 'manage_url': 'https://account.example/setup'}))
        app = object.__new__(assistant.App)
        app.config, app.config_path = json.loads(self.path.read_text()), self.path
        act = lambda name, args: app.action(name, args, owner_dashboard=True)
        with self.assertRaisesRegex(ValueError, 'account page'):
            act('connect_start', {'name': 'search_console', 'account': 'acme-web'})
        view, until = act('connect_start', {'name': 'search_console', 'account': 'acme-web', 'change': True}), time.monotonic() + 30
        while view['state'] == 'running' and not view.get('question') and time.monotonic() < until:
            time.sleep(.05)
            view = {**view, **act('connect_poll', {'session': view['session']})}
        self.assertEqual([r['name'] for r in view['question']['options']], ['acme.example', 'garden.example'], view)
        act('connect_cancel', {'session': view['session']})

    def test_a_sign_in_of_its_own_goes_once_the_new_one_reads(self):
        old = sc.home_of(self.config, 'acme-web')
        (old / 'data').mkdir(parents=True)
        account = {**self.account, 'own_signin': True}
        self.fail = google_api.BrokerError('google_signin_expired', 401)
        with self.assertRaises(sources.SourceError):
            sc.check(self.config, account, self.helpers)
        self.assertTrue(old.exists())
        self.fail = None
        sc.check(self.config, account, self.helpers)
        self.assertEqual((old.exists(), 'own_signin' in account, account['sites']), (False, False, ['sc-domain:acme.example']))

    def test_what_google_or_the_broker_says_in_our_words(self):
        error = google_api.BrokerError
        for said, label, status in (
                (error('google_signin_expired', 401, 10800), 'search_console_signin_expired', None),
                (error('google_broker_not_connected', 404), 'search_console_signin_expired', None),
                (error('google_scope_not_granted', 403), 'search_console_permission', 403),
                (error('google_broker_not_configured'), 'search_console:not_set_up', None),
                (error('search_console', 403, reason='ACCESS_TOKEN_SCOPE_INSUFFICIENT'), 'search_console_permission', 403),
                (error('search_console', 403, reason='forbidden'), 'search_console_no_site', 403),
                (error('search_console', 403, reason='SERVICE_DISABLED'), 'search_console_http', 403),  # our project, not theirs to fix
                (error('search_console', 403, reason='quotaExceeded'), 'search_console_http', 429),
                (error('search_console', 429), 'search_console_http', 429),
                (error('search_console', 500), 'search_console_http', 500),
                (error('google_broker_unreachable'), 'search_console_network', None)):
            self.fail = said
            with self.assertRaises(sources.SourceError) as caught:
                sc.Source(self.config, self.account, self.helpers).sites()
            self.assertEqual((caught.exception.category, caught.exception.status), (label, status), str(said))
        for bad in ({'email': ''}, {'shared': {'by': 'x'}}):
            with self.assertRaisesRegex(sources.SourceError, 'not_set_up'):
                sc.Source(self.config, {**self.account, **bad}, self.helpers)

    def test_delivered_by_the_control_plane_and_forgotten_alone(self):
        self.world(sites={'sc-domain:acme.example': 5})
        config = {'accounts': [], 'credentials': {'fleet': '/not-used'}, 'database': self.config['database']}
        grant = {'provider': 'search_console', 'email': SAM, 'refresh_token': 'fixture-refresh', 'scopes': [READONLY]}
        with patch('onboarding.load', return_value=config), patch('machine.fleet.core.settings', return_value={'url': 'https://example.test/network'}), \
                patch('machine.sources.mail_grants.put'), patch('onboarding.save'), patch('onboarding.check', side_effect=lambda c, a, *r, **k: None):
            self.assertTrue(onboarding.connect_delivered('fixture.json', {'source': 'search_console', 'grant': grant})['ok'])
        [added] = config['accounts']
        self.assertEqual((added['service'], added['transport'], added['email']), ('search_console', 'broker', SAM))
        self.assertTrue(added['boundary'].startswith('work'))
        self.assertEqual(config['search_console_broker'], {'url': 'https://example.test/network/search_console-token'})
        app = object.__new__(assistant.App)
        app.config, app.fleet = config, Mock()
        with patch('machine.sources.mail_grants.forget', return_value=True) as forget:
            app.forget_device_grant(added)
        forget.assert_called_once_with(config, 'search_console', SAM)


if __name__ == '__main__':
    unittest.main()
