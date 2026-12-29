"""A connection card's title and subtitle (Connections), for every kind of connection there is: the built-in ones, every
connector file and everything + Add offers, read from the registry, so a new connector is checked the day it lands.

Each kind is tried with the accounts it can come with: a bare one (only an id like personal-signal and a device
boundary like personal:signal), one with a config key as its name, one with an address, one whose provider told its
name, and two of the same kind. Its title is never an id or a config key; its subtitle never names the provider or
its kind again, never a raw key, and never repeats a word of the title."""
from pathlib import Path
import re
import sys
import unittest
import machine.main as machine_main

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT))
import onboarding  # noqa: E402
from machine import names  # noqa: E402
from machine.sources import connectors  # noqa: E402

SLUG = re.compile(r'[a-z0-9]+(?:[-_.][a-z0-9]+)+|[a-z0-9_-]+')
SCOPE = {'work', 'personal', 'and'}  # 'and': Work and personal, a task app's (machine/services.py both)
LABELS = {'work:acme.com': 'Work · acme.com', 'work:Acme': 'Work · Acme'}


def registry():
    """Every kind of connection: names.SERVICES, the connector files and what + Add lists."""
    kinds = set(names.SERVICES) | set(connectors.connector_services())
    kinds |= {onboarding.SERVICES.get(n, n) for n in onboarding.sources()}
    return sorted(kinds)


def fixtures(service):
    """The accounts a kind can come with (made-up)."""
    base = {'service': service, 'transport': 'api'}
    return [
        ('bare', {**base, 'id': f'personal-{service}', 'boundary': f'personal:{service}'}, [], {}),
        ('key as name', {**base, 'id': f'work-{service}', 'display_name': f'work-{service}', 'boundary': 'work:acme.com'}, [], {}),
        ('kind as name', {**base, 'id': f'{service}-2', 'display_name': service, 'boundary': 'personal:me'}, [], {}),
        ('address', {**base, 'id': f'{service}-mail', 'email': 'sam@acme.com', 'boundary': 'work:acme.com'}, [], {}),
        ('handle', {**base, 'id': f'{service}-h', 'handle': 'acmehq', 'login': 'acmehq', 'boundary': 'work:Acme'}, [], {}),
        ('named', {**base, 'id': f'{service}-n', 'display_name': 'Acme on ' + (names.SERVICES.get(service) or service), 'boundary': 'work:Acme'}, [], {}),
        ('plain work', {**base, 'id': f'{service}-w', 'display_name': names.SERVICES.get(service) or service, 'boundary': 'work'}, [], {}),
        ('told', {**base, 'id': f'{service}-t', 'boundary': f'personal:{service}'}, [], {'account_name': 'Sam Example'}),
        ('second', {**base, 'id': f'{service}-b', 'boundary': 'personal:me'}, [{**base, 'id': f'{service}-a'}, {**base, 'id': f'{service}-b'}], {}),
        # made of the owner's devices (The Machine app's phones, status_connectors): by their models, one or several,
        # also as the second of its kind, and with none that tells a model
        ('devices', {**base, 'id': f'{service}-d', 'boundary': 'personal:phone'}, [{**base, 'id': f'{service}-a'}, {**base, 'id': f'{service}-d'}],
         {'device_names': ['Pixel 11 Pro XL']}),
        ('several devices', {**base, 'id': f'{service}-e', 'boundary': 'personal:phone'}, [],
         {'device_names': ['Pixel 11 Pro XL', 'Galaxy S26', 'Pixel 11 Pro XL', 'Moto G']}),
        ('no device yet', {**base, 'id': f'{service}-f', 'boundary': 'personal:phone'}, [{**base, 'id': f'{service}-a'}, {**base, 'id': f'{service}-f'}],
         {'device_names': [service, '']}),
    ]


class CardNames(unittest.TestCase):
    def test_the_registry_holds_every_connector(self):
        kinds = registry()
        for service in ('gmail', 'calendar', 'slack', 'signal', 'telegram', 'whatsapp', 'x', 'intercom', 'docs', 'teams', 'zoom', 'salesflare'):
            self.assertIn(service, kinds)
        self.assertGreater(len(kinds), 25)

    def test_every_kind_reads_as_a_name_with_a_plain_subtitle(self):
        for service in registry():
            kinds = names.kind_words(service)
            for case, account, accounts, state in fixtures(service):
                with self.subTest(service=service, case=case):
                    card = names.account_card(account, accounts or [account], state, LABELS)
                    title, subtitle = card['card_title'], card['card_subtitle']
                    self.assertTrue(title.strip())
                    self.assertNotEqual(title, account['id'])
                    self.assertFalse(SLUG.fullmatch(title) and '@' not in title, f'{title!r} reads as a key')
                    parts = subtitle.split(' · ') if subtitle else []
                    self.assertEqual(len(parts), len(set(parts)), subtitle)
                    self.assertNotIn(parts[0] if parts else '', ('work', 'personal'), f'{subtitle!r}: Work and Personal read capitalized')
                    for part in parts:
                        self.assertNotEqual(part, service)
                        self.assertFalse(SLUG.fullmatch(part) and '@' not in part and part not in ('acme.com',), f'{part!r} in {subtitle!r} is a raw key')
                        self.assertFalse(names.words(part) & kinds - SCOPE, f'{subtitle!r} names the kind again')
                    shared = (names.words(title) & names.words(subtitle)) - SCOPE
                    self.assertFalse(shared, f'{title!r} / {subtitle!r} repeat {shared}')
                    self.assertLessEqual(len(parts), 3, subtitle)  # Work (· its company) and one detail at most
                    self.assertIn(parts[0] if parts else 'Work', ('Work and personal',) if service in onboarding.BOTH else ('Work', 'Personal'), subtitle)
                    if 'device_names' in state:  # a device's name, never the provider's with a counter ('Android 2')
                        self.assertNotRegex(title, r'\s\d+$', title)

    def test_the_app_phone_reads_as_its_model_beside_the_openclaw_phone(self):
        """The owner's Connections, Other: the OpenClaw phone and The Machine app's phone. The app's card once read
        "Android 2"; it reads as the phone's model, and several phones in words."""
        openclaw = {'id': 'android', 'service': 'android', 'transport': 'openclaw-feed', 'boundary': 'personal:phone', 'display_name': 'Pixel 10 Pro XL'}
        app = {'id': 'phone', 'service': 'android', 'transport': 'app-feed', 'boundary': 'personal:phone', 'poll_seconds': 15}
        accounts = [openclaw, app]
        card = lambda *models: names.account_card(app, accounts, {'device_names': list(models)}, {})
        self.assertEqual(names.account_card(openclaw, accounts, None, {}), {'card_title': 'Pixel 10 Pro XL', 'card_subtitle': 'Personal'})
        self.assertEqual(card('Pixel 11 Pro XL'), {'card_title': 'Pixel 11 Pro XL', 'card_subtitle': 'Personal'})
        self.assertEqual(card('Pixel 11 Pro XL', 'Galaxy S26')['card_title'], 'Pixel 11 Pro XL and Galaxy S26')
        self.assertEqual(card('Pixel 11 Pro XL', 'Pixel 11 Pro XL')['card_title'], 'Pixel 11 Pro XL')  # the same model once
        self.assertEqual(card('Pixel 11 Pro XL', 'Galaxy S26', 'Moto G')['card_title'], 'Pixel 11 Pro XL and 2 more')
        self.assertEqual(card()['card_title'], 'Android phone')  # every phone removed
        self.assertEqual(card('Android')['card_title'], 'Android phone')  # a phone that tells no model
        self.assertEqual(names.account_card({**app, 'display_name': 'Work phone'}, accounts, {'device_names': ['Pixel 11 Pro XL']}, {})['card_title'],
                         'Work phone')  # a name the owner gave it wins

    def test_what_the_owner_saw(self):
        accounts = [{'id': 'personal-signal', 'service': 'signal', 'boundary': 'personal:signal', 'transport': 'signal_mirror'},
                    {'id': 'telegram-telegram', 'service': 'telegram', 'boundary': 'personal:telegram', 'display_name': 'Sam’s Telegram'},
                    {'id': 'acme-x', 'service': 'x', 'boundary': 'work:acme.com', 'display_name': 'Acme on X', 'handle': 'acme'},
                    {'id': 'machine-x', 'service': 'x', 'boundary': 'work:BrightLabs', 'display_name': 'Bright Labs on X', 'handle': 'HeyBrightLabs'}]
        card = lambda i, state=None: names.account_card(accounts[i], accounts, state, {'work:acme.com': 'Work · acme.com', 'work:BrightLabs': 'Work · BrightLabs'})
        self.assertEqual(card(0), {'card_title': 'Signal', 'card_subtitle': 'Personal'})
        self.assertEqual(card(0, {'account_name': 'Sam Example'}), {'card_title': 'Sam’s Signal', 'card_subtitle': 'Personal'})
        self.assertEqual(card(1), {'card_title': 'Sam’s Telegram', 'card_subtitle': 'Personal'})
        self.assertEqual(card(2), {'card_title': 'Acme', 'card_subtitle': 'Work'})
        self.assertEqual(card(2, {'account_name': 'Acme Inc'}), {'card_title': 'Acme Inc', 'card_subtitle': 'Work'})
        self.assertEqual(card(3), {'card_title': 'Bright Labs', 'card_subtitle': 'Work'})  # @HeyBrightLabs says the title again
        named = {**accounts[3], 'display_name': 'Robin Example', 'handle': 'rex'}
        self.assertEqual(names.account_card(named, [named], None, {}), {'card_title': 'Robin Example', 'card_subtitle': 'Work · BrightLabs · @rex'})
        oddly = {'id': 'openclaw-gateway', 'service': 'gateway', 'boundary': 'owner:system', 'email': 'the-machine'}
        self.assertEqual(names.account_card(oddly, [oddly]), {'card_title': 'Machine health', 'card_subtitle': ''})

    def test_a_detail_shows_only_what_the_title_does_not(self):
        cal = {'id': 'family-calendar', 'service': 'calendar', 'boundary': 'personal:Robin', 'display_name': 'Robin’s calendar', 'email': 'sam@acme.com'}
        self.assertEqual(names.account_card(cal, [cal]), {'card_title': 'Robin’s calendar', 'card_subtitle': 'Personal · sam@acme.com'})
        mail = {'id': 'work-gmail', 'boundary': 'work:Acme', 'email': 'sam@acme.com'}
        self.assertEqual(names.account_card(mail, [mail], None, {'work:Acme': 'Work · Acme'}), {'card_title': 'sam@acme.com', 'card_subtitle': 'Work'})
        other = {'id': 'work-gmail', 'boundary': 'work:Globex', 'email': 'sam@acme.com'}
        self.assertEqual(names.account_card(other, [other], None, {'work:Globex': 'Work · Globex'}), {'card_title': 'sam@acme.com', 'card_subtitle': 'Work · Globex'})
        # calendars and Exchange on a plain work boundary: never "Calendar · work" or "Exchange · work"
        for service, title in (('exchange', 'Exchange'), ('calendar', 'Google Calendar'), ('ics', 'Other calendar'), ('caldav', 'Team calendar')):
            plain = {'id': f'work-{service}', 'service': service, 'boundary': 'work', 'display_name': title}
            self.assertEqual(names.account_card(plain, [plain]), {'card_title': title, 'card_subtitle': 'Work'}, service)
        # a workspace named after its company: the company is in the title, so the subtitle is just Work
        desk = {'id': 'intercom', 'service': 'intercom', 'boundary': 'work:Acme', 'display_name': 'Acme'}
        self.assertEqual(names.account_card(desk, [desk], None, {'work:Acme': 'Work · Acme'}), {'card_title': 'Acme', 'card_subtitle': 'Work'})
        health = {'id': 'openclaw-gateway', 'service': 'gateway', 'boundary': 'owner:system'}
        self.assertEqual(names.account_card(health, [health]), {'card_title': 'Machine health', 'card_subtitle': ''})


def page(accounts, labels=None):
    """The cards Connections shows for these accounts, as status makes them: each named, then told apart on its tab."""
    from machine.store import views
    cards = [{'id': x['id'], 'group': views.source_group(names.account_service(x)),
              **names.account_card(x, accounts, None, labels or LABELS)} for x in accounts]
    return names.tell_apart(cards, accounts)


class ScopePicker(unittest.TestCase):
    """The Work or personal picker on a card (names.scope_choices) for every kind of connection: each company, then
    Personal. A personal boundary named after a source (personal:whatsapp, personal:obsidian) or a device is plain
    Personal, and a family member's own (personal:Robin) shows only on its own card, never as a choice for another."""
    FAMILY = {'id': 'robin-cal', 'service': 'calendar', 'boundary': 'personal:Robin', 'calendar_id': 'robin@example.net'}

    def test_no_picker_shows_a_source_id_or_a_raw_boundary_suffix(self):
        kinds = registry()
        others = [self.FAMILY, {'id': 'w', 'service': 'gmail', 'boundary': 'work:Acme'},
                  *({'id': f'p-{k}', 'service': k, 'boundary': f'personal:{k}'} for k in kinds),
                  *({'id': f'd-{d}', 'service': 'android', 'boundary': f'personal:{d}'} for d in names.DEVICE_SCOPES)]
        raw = set(kinds) | set(names.DEVICE_SCOPES) | {a['id'] for a in others}
        for service in kinds:
            for case, account, accounts, _ in fixtures(service):
                with self.subTest(service=service, case=case):
                    picker = names.scope_choices(account, [*others, *accounts, account], LABELS, t=lambda s: s)
                    if service == 'gateway':  # The Machine's own health: no picker
                        self.assertEqual(picker, {})
                        continue
                    labels = [label for _, label in picker['scope_options']]
                    self.assertEqual(len(labels), len(set(labels)), labels)
                    self.assertIn(picker['scope_current'], [v for v, _ in picker['scope_options']])
                    self.assertEqual(sum(label == 'Personal' for label in labels), 1, labels)
                    for label in labels:
                        self.assertRegex(label, r'^(Work|Personal)( · |$)')
                        self.assertFalse(names.words(label) & {w.casefold() for w in raw}, f'{label!r} shows a source id')
                        self.assertNotIn('Robin', label, 'a family member’s boundary is no choice for another connection')
                    if account['boundary'].startswith('personal'):
                        self.assertEqual(picker['scope_current'], 'personal:me')

    def test_a_family_members_calendar_keeps_its_own_boundary_on_its_own_card(self):
        accounts = [self.FAMILY, {'id': 'obsidian', 'service': 'obsidian', 'boundary': 'personal:obsidian'}]
        picker = names.scope_choices(self.FAMILY, accounts, {}, t=lambda s: s)
        self.assertEqual(picker, {'scope_options': [['personal:me', 'Personal'], ['personal:Robin', 'Personal · Robin']],
                                  'scope_current': 'personal:Robin'})
        self.assertEqual(names.scope_choices({'id': 'gateway', 'service': 'gateway', 'boundary': 'owner:system'}, accounts), {})

    def test_new_connections_marked_personal_join_plain_personal(self):
        from machine.sources import browser_history, obsidian, phone_app
        for module in (browser_history, phone_app):
            self.assertEqual(module.new_account({'accounts': []})['boundary'], 'personal:me')
        self.assertEqual(obsidian.new_account({'accounts': []}, 'Notes')['boundary'], 'personal:me')
        config = {'accounts': [self.FAMILY, {'id': 'o', 'service': 'obsidian', 'boundary': 'personal:obsidian'},
                               {'id': 'w', 'service': 'gmail', 'email': 'sam@acme.com', 'boundary': 'work:Acme'}]}
        for service in ('gmail', 'calendar', 'obsidian', 'whatsapp'):
            self.assertEqual([b for b in onboarding.boundaries(config, service) if b.startswith('personal')], ['personal:me'])

    def test_personal_picked_in_setup_suggests_the_personal_address_also_on_an_older_boundary(self):
        class Picks:  # the terminal's setup: Personal for the new calendar
            interactive, marks = True, True
            def choose(self, prompt, options):
                return 'personal:me'
            def ask(self, prompt, default=''):
                return default
            def say(self, *_):
                pass
        gog = {'service': 'gmail', 'transport': 'gog', 'client': 'default'}
        config = {'database': '/nonexistent/machine.sqlite', 'credentials': {'gog-password': 'x'}, 'accounts': [{**gog, 'id': 'w', 'email': 'sam@acme.example', 'boundary': 'work:Acme'},
                               {**gog, 'id': 'h', 'email': 'sam@home.example', 'boundary': 'personal:home'}]}
        account = onboarding.new_account(config, 'calendar', ui=Picks())
        self.assertEqual((account['boundary'], account['email']), ('personal:me', 'sam@home.example'))


class NeverTheSame(unittest.TestCase):
    def assertApart(self, cards):
        seen = {}
        for card in cards:
            key = (names.page_tab(card['group']), card['card_title'], card['card_subtitle'])
            self.assertNotIn(key, seen, f'{card["id"]} and {seen.get(key)} both read {key[1:]!r}')
            seen[key] = card['id']

    def test_no_two_cards_on_a_tab_read_the_same_for_any_kind(self):
        # every kind twice under one name, as two workspaces of one company would be, and once more bare
        accounts = []
        for service in registry():
            base = {'service': service, 'transport': 'api', 'boundary': 'work:Acme', 'display_name': 'Acme'}
            accounts += [{**base, 'id': f'{service}-1', 'email': 'sam@acme.com'}, {**base, 'id': f'{service}-2', 'email': 'robin@acme.com'},
                         {**base, 'id': f'{service}-3'}, {'service': service, 'transport': 'api', 'id': f'{service}-bare', 'boundary': 'personal:me'}]
        cards = page(accounts)
        self.assertApart(cards)
        # nothing of their own differs: told apart all the same
        twins = [{'id': f'slack-{n}', 'service': 'slack', 'boundary': 'work:Acme', 'display_name': 'Acme'} for n in (1, 2)]
        self.assertApart(page(twins))

    def test_what_the_owner_saw(self):
        slack = {'id': 'acme-slack', 'service': 'slack', 'boundary': 'work:Acme', 'display_name': 'Acme', 'email': 'sam@acme.com', 'slack_host': 'acme.slack.com'}
        x = {'id': 'acme-x', 'service': 'x', 'boundary': 'work:Acme', 'display_name': 'Acme on X', 'email': '@acme', 'handle': 'acme'}
        desk = {'id': 'acme-intercom', 'service': 'intercom', 'boundary': 'work:Acme', 'display_name': 'Acme', 'workspace_name': 'Acme'}
        shown = {c['id']: (c['card_title'], c['card_subtitle']) for c in page([slack, x, desk])}
        # Slack and X on Chat: the provider; Intercom alone with that name on Other sources: as it was
        self.assertEqual(shown, {'acme-slack': ('Acme', 'Work · Slack'), 'acme-x': ('Acme', 'Work · X'), 'acme-intercom': ('Acme', 'Work')})
        # two workspaces of one name: each by its address
        eu = {**slack, 'id': 'acme-eu-slack', 'slack_host': 'acme-eu.slack.com'}
        shown = {c['id']: c['card_subtitle'] for c in page([slack, eu])}
        self.assertEqual(shown, {'acme-slack': 'Work · acme.slack.com', 'acme-eu-slack': 'Work · acme-eu.slack.com'})
        # without one: by who is signed in
        shown = {c['id']: c['card_subtitle'] for c in page([{**slack, 'slack_host': ''}, {**eu, 'slack_host': '', 'email': 'robin@acme.com'}])}
        self.assertEqual(shown, {'acme-slack': 'Work · sam@acme.com', 'acme-eu-slack': 'Work · robin@acme.com'})
        # the same address on Email and Calendar: their own tabs tell them apart already
        mail = {'id': 'work-mail', 'boundary': 'work:Acme', 'email': 'sam@acme.com'}
        cal = {**mail, 'id': 'work-cal', 'service': 'calendar'}
        self.assertEqual([c['card_subtitle'] for c in page([mail, cal])], ['Work', 'Work'])

    def test_a_github_card_reads_its_name_else_its_handle(self):
        hub = {'id': 'github', 'service': 'github', 'transport': 'gh', 'boundary': 'work:Acme', 'display_name': 'GitHub', 'email': 'SamExample', 'login': 'SamExample'}
        self.assertEqual(names.account_card(hub, [hub], None, LABELS), {'card_title': '@SamExample', 'card_subtitle': 'Work · Acme'})
        self.assertEqual(names.account_card(hub, [hub], {'account_name': 'Sam Example'}, LABELS), {'card_title': 'Sam Example', 'card_subtitle': 'Work · Acme'})
        named = {**hub, 'login': 'robin-x', 'email': 'robin-x'}  # a login that looks like a key is still a handle
        self.assertEqual(names.account_card(named, [named], None, LABELS)['card_title'], '@robin-x')
        self.assertEqual(names.account_card(named, [named], {'account_name': 'Sam Example'}, LABELS)['card_subtitle'], 'Work · Acme · @robin-x')


class DisconnectedRows(unittest.TestCase):
    """Disconnected lately (machine/sources/mail_grants.py receipts) names its rows like the cards above: every sign-in provider there
    is, kept under an address or under ids (Slack's team and user, Stripe's account), never reads as a key."""

    def receipts(self, provider):
        return [{'provider': provider, 'email': 'sam@acme.com', 'at': '2026-11-07T10:00:00+00:00', 'state': 'removed'},
                {'provider': provider, 'email': 'tabc1234:uabc1234', 'at': '2026-11-06T10:00:00+00:00', 'state': 'removed'},
                {'provider': provider, 'email': 'acct_1abc234', 'at': '2026-11-05T10:00:00+00:00', 'state': 'pending'}]

    def test_every_provider_reads_as_a_name_and_its_kind(self):
        from machine.sources import mail_grants
        for provider in mail_grants.PROVIDERS:
            with self.subTest(provider=provider):
                rows = names.disconnected_rows(self.receipts(provider))
                self.assertTrue(rows)
                for row in rows:
                    title, subtitle = row['card_title'], row['card_subtitle']
                    self.assertTrue(title.strip())
                    self.assertFalse(SLUG.fullmatch(title) and '@' not in title, f'{title!r} reads as a key')
                    self.assertNotIn(provider if '_' in provider else '\0', title + subtitle)
                    for value in (title, subtitle, row['provider_name']):
                        self.assertNotRegex(value, r'tabc1234|uabc1234|acct_|_', f'{value!r} shows an id or a key')
                    self.assertFalse(names.words(title) & names.words(subtitle), f'{title!r} / {subtitle!r} repeat')
                    self.assertIn(row['mark'], names.SIGNIN_NAMES)
                    self.assertIn(row['state'], ('removed', 'pending'))

    def test_a_google_account_shows_once_by_its_provider(self):
        # the owner removed a Gmail address that had Google Meet signed in too: one row, Google, never google_meet
        rows = names.disconnected_rows([
            {'provider': 'google_meet', 'email': 'sam@acme.com', 'at': '2026-11-07T10:00:05+00:00', 'state': 'removed'},
            {'provider': 'google', 'email': 'Sam@acme.com', 'at': '2026-11-07T10:00:00+00:00', 'state': 'removed'},
            {'provider': 'microsoft', 'email': 'sam@contoso.com', 'at': '2026-11-01T10:00:00+00:00', 'state': 'removed'},
            {'provider': 'slack', 'email': 'tabc1234:uabc1234', 'at': '2026-11-02T10:00:00+00:00', 'state': 'removed'},
            {'provider': 'unknown', 'email': 'x@acme.com', 'at': '2026-11-02T10:00:00+00:00', 'state': 'removed'}])
        self.assertEqual([(r['card_title'], r['card_subtitle'], r['mark']) for r in rows],
                         [('sam@acme.com', 'Google account', 'google'), ('Slack', '', 'slack'),
                          ('sam@contoso.com', 'Microsoft account', 'microsoft')])
        self.assertEqual(rows[0]['at'], '2026-11-07T10:00:05+00:00')

    def test_the_page_shows_the_row_like_a_connection(self):
        js = (ROOT / 'dashboard' / 'connections-cards.js').read_text(encoding='utf-8')
        row = js[js.index('function renderDisconnected'):].split('\n', 2)
        row = row[0] + row[1]
        for part in ('connLogo({service:r.mark})', '<span class="conn-name">${r.card_title}</span>', "htmlT('Removed {}',time(r.at,true))"):
            self.assertIn(part, row)
        for gone in ('r.email', 'r.provider}', 'Removed, confirmed', 'time(r.at)}'):
            self.assertNotIn(gone, row)
        self.assertIn("result['disconnected'] = connections_left.rows(", (ROOT / 'machine' / 'store' / 'views.py').read_text(encoding='utf-8'))
        self.assertIn('names.disconnected_rows(', (ROOT / 'machine' / 'store' / 'connections_left.py').read_text(encoding='utf-8'))

    def test_one_whose_data_is_still_here_never_reads_as_an_id(self):
        # the row with Delete data (connections_left.rows): of every service, also one from before accounts left a note, of
        # which only the id and service are known, and while its data is being deleted
        import sqlite3
        from unittest import mock
        from machine import services
        from machine.store import connections_left
        db = sqlite3.connect(':memory:'); self.addCleanup(db.close)
        for service, spec in services.SERVICES.items():
            if not spec.get('group'):
                continue
            account = {'id': 'home-tabc1234_x', 'service': service, 'boundary': 'personal:me'}
            with self.subTest(service=service), mock.patch.object(connections_left, 'left', return_value=[account, {'id': account['id'], 'service': service},
                                                                                                         {**account, 'email': 'sam@acme.com'}]), \
                    mock.patch.object(connections_left, 'items', return_value=[{'state': 'deleting', 'at': '', 'card': connections_left.card(account)}]):
                rows = connections_left.rows(db, {}, [])
                self.assertEqual([r['state'] for r in rows].count('deleting'), 1)
                self.assertEqual(len(rows), 4)
                for row in rows:
                    title = row['card_title']
                    self.assertTrue(title.strip())
                    self.assertFalse(SLUG.fullmatch(title) and '@' not in title, f'{title!r} reads as a key')
                    for value in (title, row['card_subtitle'], row['provider_name']):
                        self.assertNotRegex(value, r'tabc1234|_', f'{value!r} shows an id or a key')


class StatusCarriesThem(unittest.TestCase):
    def test_the_card_shows_what_the_machine_named_it(self):
        js = (ROOT / 'dashboard' / 'connections-cards.js').read_text(encoding='utf-8')
        self.assertIn('const connTitle=c=>c.card_title||', js)
        # the row: its name, then the subtitle, which is only ever the Machine's: a page-side fallback once read "Acme"
        # over "Work · Acme"
        row = '<span class="conn-name">${connTitle(c)}</span><small>${c.card_subtitle?html`<span class="conn-sub">${c.card_subtitle}</span>&nbsp;· `:\'\'}'
        self.assertIn(row, js)
        self.assertNotIn('connSubtitle', js)
        self.assertIn('display_names.account_card(', (ROOT / 'machine' / 'app' / 'status.py').read_text(encoding='utf-8'))

    def test_status_gives_each_card_its_title_and_subtitle(self):
        import tempfile
        temp = tempfile.TemporaryDirectory(); self.addCleanup(temp.cleanup)
        app = object.__new__(machine_main.App)
        signal = {'id': 'personal-signal', 'service': 'signal', 'boundary': 'personal:signal', 'transport': 'signal_mirror'}
        mail = {'id': 'work', 'email': 'owner@acme.example', 'service': 'gmail', 'boundary': 'work:Acme'}
        app.store, app.config_path, app.config = machine_main.Store(Path(temp.name) / 'events.sqlite'), None, {'accounts': [mail, signal]}
        app.store.commit_page('personal-signal', {'account_name': 'Sam Example'}, [])
        cards = {c['id']: (c.get('card_title'), c.get('card_subtitle')) for c in app.status_built(None)['connectors']}
        self.assertEqual(cards, {'work': ('owner@acme.example', 'Work'), 'personal-signal': ('Sam’s Signal', 'Personal')})
        # The Machine app's phone beside the OpenClaw one: status names it by the model the phone registered with
        from machine.sources import phone_app
        openclaw = {'id': 'android', 'service': 'android', 'transport': 'openclaw-feed', 'boundary': 'personal:phone', 'display_name': 'Pixel 10 Pro XL'}
        app.config['accounts'] += [openclaw, phone_app.new_account(app.config)]
        phone_app.register(app.store, 'Pixel 11 Pro XL')
        cards = {c['id']: c.get('card_title') for c in app.status_built(None)['connectors']}
        self.assertEqual((cards['android'], cards['phone']), ('Pixel 10 Pro XL', 'Pixel 11 Pro XL'))
        from machine.app import status
        self.assertEqual(status.checkpoint_state({'state': '{"account_name": "Sam Example"}'}), {'account_name': 'Sam Example'})
        self.assertEqual(status.checkpoint_state({'state': 'not json'}), {})
        self.assertEqual(status.checkpoint_state({}), {})


class ConnectedAiNames(unittest.TestCase):
    """Settings, Connected AIs: each card's name, for every AI the registry knows by its return address or app scheme
    and for names AIs give themselves when they register (client_name): never an id like mistral-mcp-client."""
    GIVEN = ('mistral-mcp-client', 'claude-code', 'codex', 'acme-mcp-client', 'my_agent.v2', 'agent', 'Desk agent', 'MyAgent', '')
    WHERE = ('https://chat.mistral.ai/oauth/callback', 'https://claude.ai/api/mcp/auth_callback', 'https://chatgpt.com/connector_platform_oauth_redirect',
             'cursor://anysphere.cursor-mcp/oauth/callback', 'http://127.0.0.1:33418/callback', 'https://agents.example/cb')

    def test_every_card_reads_as_a_name(self):
        from machine import ai_access
        uris = [f'https://app.{domain}/cb' for domain, _ in ai_access.KNOWN] + [f'{scheme}://cb' for scheme, _ in ai_access.KNOWN_SCHEMES]
        for given in self.GIVEN:
            for uri in (*self.WHERE, *uris, ai_access.OFFICIAL_CALLBACK + 'other'):
                with self.subTest(given=given, uri=uri):
                    name = ai_access.clean_name(ai_access.label({'name': ai_access.clean_name(given, 'MCP client')}, uri)[0])
                    self.assertTrue(name.strip())
                    self.assertFalse(re.fullmatch(r'[a-z0-9]+(?:[-_.][a-z0-9]+)*', name), f'{name!r} reads as an id')

    def test_known_ais_by_their_product_names(self):
        from machine import ai_access
        label = lambda given, uri='https://agents.example/cb': ai_access.label({'name': given}, uri)[:2]  # noqa: E731
        self.assertEqual(label('mistral-mcp-client', 'https://chat.mistral.ai/oauth/callback'), ('Le Chat', True))
        self.assertEqual(label('anything', 'https://chat.mistral.ai.evil.example/cb'), ('Anything', False))
        self.assertEqual(label('mistral-mcp-client'), ('Le Chat', False))  # the name it gives: readable, still unverified
        self.assertEqual(label('claude-code', 'http://127.0.0.1:4000/cb'), ('Claude Code', False))
        self.assertEqual(label('acme-mcp-client'), ('Acme MCP client', False))
        self.assertEqual(label('Desk agent'), ('Desk agent', False))
        self.assertEqual(label('MyAgent'), ('MyAgent', False))

    def test_a_connection_made_before_reads_as_its_ai(self):
        import tempfile
        from machine import ai_access
        temp = tempfile.TemporaryDirectory(); self.addCleanup(temp.cleanup)
        store = machine_main.Store(Path(temp.name) / 'events.sqlite')
        with store.connect() as db:
            ai_access.ensure(db)
            for cid, name, uri in (('aic_1', 'mistral-mcp-client', 'https://chat.mistral.ai/oauth/callback'),
                                   ('aic_2', 'acme-mcp-client', 'https://agents.example/cb'), ('aic_3', 'Claude', 'https://claude.ai/api/mcp/auth_callback')):
                db.execute("INSERT INTO ai_clients(id,name,redirect_uris,auth_method,created_at) VALUES(?,?,?,'none','2026-12-01T00:00:00+00:00')",
                           ('k' + cid, name, f'["{uri}"]'))
                db.execute("INSERT INTO ai_connections(id,name,kind,client_id,level,area,expires_at,created_at) "
                           "VALUES(?,?,'oauth',?,'read','both','2027-12-01T00:00:00+00:00','2026-12-01T00:00:00+00:00')", (cid, name, 'k' + cid))
            ai_access.ensure(db)
            self.assertEqual([c['name'] for c in sorted(ai_access.connections(db), key=lambda c: c['id'])], ['Le Chat', 'Acme MCP client', 'Claude'])


if __name__ == '__main__':
    unittest.main()
