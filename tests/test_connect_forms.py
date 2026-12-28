"""Connections, + Add as the account's setup page: one form per source (onboarding.web_form), Work or Personal as two
choices, LinkedIn and X signed in right there while their connect waits, and GitHub's and WhatsApp's codes shown on the
dashboard, so nothing asks for work:<Company> or a command in a terminal."""
import datetime as dt
import json
import os
import signal
import stat
import subprocess
import tempfile
import time
import types
import unittest
from pathlib import Path
from unittest.mock import Mock, patch

import assistant
import onboarding
from seams import patch_everywhere  # noqa: E402

ACCOUNTS = [{'id': 'acme-gmail', 'service': 'gmail', 'email': 'owner@acme.example', 'boundary': 'work:Acme', 'boundary_by': 'owner'},
            {'id': 'acme-slack', 'service': 'slack', 'boundary': 'work:Acme'}]


class FormTest(unittest.TestCase):
    def setUp(self):
        self.temp = tempfile.TemporaryDirectory()
        self.addCleanup(self.temp.cleanup)
        self.path = Path(self.temp.name) / 'config.json'
        self.path.write_text(json.dumps({'accounts': ACCOUNTS, 'database': str(Path(self.temp.name) / 'events.sqlite'),
                                         'credentials': {}}))
        self.app = object.__new__(assistant.App)
        self.app.config, self.app.config_path = json.loads(self.path.read_text()), self.path
        patch.object(onboarding, '_assistant', assistant).start()
        patch_everywhere(assistant, 'restart_self', return_value=True).start()
        self.addCleanup(patch.stopall)

    def act(self, name, args):
        return self.app.action(name, args, owner_dashboard=True)

    def finish(self, view, until=lambda v: v['state'] != 'running'):
        for _ in range(400):
            if until(view):
                return view
            time.sleep(0.02)
            view = {**view, **self.act('connect_poll', {'session': view['session']})}
        self.fail('still running: ' + json.dumps(view))

    def forms(self):
        return {s['name']: s['form'] for s in self.act('connect_sources', {})['sources']}

    def test_a_local_start_refuses_a_different_waiting_source_and_replaces_its_own(self):
        with patch('threading.Thread.start'):
            first = self.act('connect_start', {'name': 'linkedin'})
            with self.assertRaisesRegex(ValueError, 'Another source is being added; finish or stop that one first'):
                self.act('connect_start', {'name': 'rss'})
            self.assertEqual(self.act('connect_running', {})['session'], first['session'])
            new = self.act('connect_start', {'name': 'linkedin'})
        self.assertNotEqual(new['session'], first['session'])
        self.assertEqual(self.act('connect_poll', {'session': first['session']})['state'], 'cancelled')
        self.assertEqual(self.act('connect_running', {})['session'], new['session'])

    def test_browser_setup_logs_each_end_once_with_only_its_code(self):
        for result, code, failure in (
                ('connected', '-', None),
                ('cancelled', '-', onboarding.SetupError('PRIVATE_PAGE_TEXT')),
                ('timed_out', 'signin_timeout', onboarding.SetupError('PRIVATE_PAGE_TEXT', code='signin_timeout')),
                ('failed', 'linkedin_security_check', onboarding.SetupError('PRIVATE_PAGE_TEXT', code='linkedin_security_check')),
                ('failed', 'setup_failed', onboarding.SetupError('PRIVATE_PAGE_TEXT', code='?private=query'))):
            ui = onboarding.WebUI()
            if result == 'cancelled':
                ui.cancel()
            session = {'source': 'linkedin', 'state': 'running', 'ui': ui}
            with (
                self.subTest(result=result, code=code),
                patch('machine.setup.google_pair.connect', return_value={'id': 'private-account-id'}, side_effect=failure),
                patch.object(self.app, 'take_accounts', return_value=(True, False)),
                self.assertLogs('personal-assistant', 'INFO') as captured,
            ):
                self.app.connect_run(session)
            self.assertEqual([r.getMessage() for r in captured.records],
                             [f'browser_login_end site=LinkedIn result={result} code={code}'])

    def test_each_source_asks_what_the_setup_page_asks_and_never_a_terminal_command(self):
        forms = self.forms()
        self.assertEqual((forms['linkedin']['ask'], forms['linkedin']['browser'], forms['linkedin']['secret']), ([], 'linkedin', None))
        self.assertEqual(forms['x']['ask'], [['handle', 'Your X handle, without @']])  # its usual handle takes the default
        self.assertEqual([k for k, _ in forms['trello']['ask']], ['board'])  # the key comes with Sign in with Trello
        self.assertEqual(forms['trello']['secret'], 'Trello token')
        self.assertEqual((forms['slack']['secret'], forms['crm']['secret']), (None, 'Salesflare API key'))
        self.assertEqual(forms['github']['ask'], [])  # its login is read from gh once signed in
        self.assertTrue(forms['whatsapp']['personal'] and forms['whatsapp']['ask'][0][0] == 'phone')
        # signed in without an address that says whose they are: Work goes with its company
        self.assertEqual({n for n, f in forms.items() if f['ask_company']}, {'whatsapp', 'github', 'trello', 'shortcut', 'notion', 'linear'})
        self.assertFalse(forms['intercom']['scope'] or forms['gateway']['scope'] or forms['android']['scope'])
        self.assertFalse(forms['todoist']['scope'])  # a task app holds Work and Personal alike: no question
        self.assertEqual(forms['rss']['company'], 'Acme')  # Work prefilled with the company the owner already has
        for name, form in forms.items():
            self.assertNotRegex(form['note'] or '', r'\bopenclaw\b|gh auth|assistant connect|wacli', name)

    def test_in_a_work_fleet_the_form_knows_its_company_and_that_there_is_a_team(self):
        self.assertFalse(any('team' in f for f in self.forms().values()))
        fleets = {'f1': {'id': 'f1', 'kind': 'work', 'name': 'Globex team', 'members': [
            {'role': 'owner', 'account_email': 'kim@globex.example'}, {'me': True, 'account_email': 'sam@gmail.com'}]}}
        self.app.fleet = types.SimpleNamespace(signins=lambda: None, fleets=lambda: fleets)
        forms = self.forms()
        self.assertEqual((forms['whatsapp']['company'], forms['whatsapp']['team'], forms['whatsapp']['personal']), ('Acme', True, True))  # their own Work account's first
        self.assertNotIn('team', forms['intercom'])  # no question there
        self.app.config['accounts'] = []
        self.assertEqual(self.forms()['whatsapp']['company'], 'Globex')  # the Fleet's domain
        fleets['f1']['members'][0]['account_email'] = 'kim@gmail.com'
        self.assertEqual(self.forms()['whatsapp']['company'], 'Globex team')  # no domain at all: its name
        fleets['f1']['kind'] = 'family'
        self.assertNotIn('team', self.forms()['whatsapp'])

    def test_a_form_connects_with_its_answers_marked_as_the_owners_and_its_key_kept_out_of_view(self):
        with patch.object(onboarding, 'check', return_value=None):
            view = self.act('connect_start', {'name': 'trello', 'form': True, 'answers': {'board': 'b' * 24, 'bogus': 'x'},
                                              'secret': 'ATTA-fake-token', 'scope': 'work', 'company': 'Globex'})
            view = self.finish(view)
        self.assertEqual(view['state'], 'done', view)
        saved = next(a for a in json.loads(self.path.read_text())['accounts'] if a['service'] == 'trello')
        self.assertEqual((saved['board'], saved['boundary'], saved['boundary_by']), ('b' * 24, 'work:Globex', 'owner'))
        self.assertNotIn('api_key', saved)
        self.assertNotIn('bogus', json.dumps(saved))
        self.assertIn('ATTA-fake-token', Path(json.loads(self.path.read_text())['credentials']['trello']).read_text())
        self.assertNotIn('ATTA-fake-token', json.dumps(view))
        self.assertNotIn('saving it as globex-trello (Work · Globex)', view['lines'])
        self.assertFalse(any('work:' in line for line in view['lines']))

    def test_personal_and_a_company_offered_already_take_no_question(self):
        with patch.object(onboarding, 'check', return_value=None):
            view = self.finish(self.act('connect_start', {'name': 'rss', 'form': True, 'answers': {'url': 'https://feed.example/rss'},
                                                         'scope': 'personal'}))
            self.assertEqual(view['state'], 'done', view)
            view = self.finish(self.act('connect_start', {'name': 'rss', 'form': True, 'answers': {'url': 'https://feed.example/2'},
                                                         'scope': 'work', 'company': 'Acme'}))
            self.assertEqual(view['state'], 'done', view)
        feeds = [a for a in json.loads(self.path.read_text())['accounts'] if a['service'] == 'rss']
        self.assertEqual([(a['boundary'], a['url']) for a in feeds], [('personal:me', 'https://feed.example/rss'), ('work:Acme', 'https://feed.example/2')])

    def test_work_needs_its_company_and_nothing_else_is_taken_as_a_boundary(self):
        for bad in ({}, {'scope': 'work'}, {'scope': 'work', 'company': 'work:Main'}, {'scope': 'work', 'company': '<b>'}, {'scope': 'team'}):
            with self.assertRaisesRegex(ValueError, 'Work with its company'):
                self.act('connect_start', {'name': 'rss', 'form': True, 'answers': {'url': 'https://feed.example/rss'}, **bad})

    def connect_as(self, service, email, args=None, answer=None, team=(), org=None, tid=None):
        """Connects a source that signs in as `email`, answering its one question (by option label) if it asks. org: what
        the provider says (a Workspace domain or a work tenant: True); tid: the Microsoft tenant its sign-in names."""
        steps = {**onboarding.STEPS, service: lambda config, account, ui: account.update(email=email, **({'tenant_id': tid} if tid else {}))}
        asked = []
        with patch.object(onboarding, 'check', return_value=None), patch.object(onboarding, 'STEPS', steps), \
                patch.object(onboarding, 'organization_of', return_value=org), \
                patch.object(assistant.App, 'team_domains', return_value=set(team), create=True):
            view = self.act('connect_start', {'name': service, 'form': True, 'answers': {}, **(args or {})})
            view = self.finish(view, lambda v: v['state'] != 'running' or v.get('question'))
            if view.get('question'):
                asked.append(view['question'])
                pick = view['question']['options'].index(answer)
                self.act('connect_answer', {'session': view['session'], 'question': view['question']['id'], 'value': pick})
                view = self.finish(view)
        self.assertEqual(view['state'], 'done', view)
        saved = next(a for a in json.loads(self.path.read_text())['accounts'] if a.get('email') == email and a['service'] == service)
        return saved, view, asked

    def test_mail_and_calendar_take_work_or_personal_from_the_address_when_it_says(self):
        # No question up front for a source that signs in as an address. A mail provider is Personal, an address on a
        # Work Fleet teammate's domain is Work, an address already marked keeps the owner's marking. A guess, so the
        # done form and its card offer Change.
        forms = self.forms()
        self.assertTrue(forms['gmail']['auto'] and forms['outlook']['auto'])
        self.assertFalse(forms['rss']['auto'] or forms['trello']['auto'])
        cases = [('gmail', 'sam.home@gmail.com', (), 'personal:me', 'guess'), ('outlook', 'kim@outlook.com', (), 'personal:me', 'guess'),
                 ('gmail', 'lee@globex.dev', ('globex.dev',), 'work:Globex', 'guess'),
                 ('calendar', 'owner@acme.example', (), 'work:Acme', 'owner')]
        for service, email, team, boundary, by in cases:
            with self.subTest(email=email):
                saved, view, asked = self.connect_as(service, email, team=team)
                self.assertEqual((saved['boundary'], saved['boundary_by'], asked), (boundary, by, []))
                self.assertEqual(view['guessed'], boundary if by == 'guess' else None)
        # An explicit pick still counts as the owner's
        saved, view, _ = self.connect_as('gmail', 'alex@initech.dev', {'scope': 'personal'})
        self.assertEqual((saved['boundary'], saved['boundary_by'], view['guessed']), ('personal:me', 'owner', None))

    def test_an_own_domain_alone_is_asked_never_guessed_work(self):
        # People use their own domain for personal mail too, and sharing follows Work: in doubt the one question is
        # asked (after Google's consent, the company prefilled), and the answer is the owner's.
        saved, view, asked = self.connect_as('gmail', 'jules@moreaudesign.io', answer='Personal')
        self.assertEqual(asked[0]['prompt'], 'Is this account work or personal?')
        self.assertEqual(asked[0]['options'][:2], ['Personal', 'Work'])  # no name made from the domain
        self.assertEqual((saved['boundary'], saved['boundary_by'], view['guessed']), ('personal:me', 'owner', None))
        self.assertTrue(saved['scope_check'])  # its mail is looked at once it is in (scope_check.py)
        saved, _, asked = self.connect_as('outlook', 'jules@moreaudesign.io', answer='Work')
        self.assertEqual((saved['boundary'], saved['boundary_by']), ('personal:me', 'owner'))  # the same address follows its marking
        self.assertEqual(asked, [])
        saved, _, _ = self.connect_as('gmail', 'max@hooli.dev', answer='Work')
        self.assertEqual((saved['boundary'], saved['boundary_by']), ('work:Hooli', 'owner'))
        for email in ('jo@jo-family.net', 'me@my-name.org'):
            self.assertEqual(onboarding.guess_boundary({'accounts': []}, email), (None, None))

    def test_an_address_naming_a_company_the_owner_is_in_is_that_companys(self):
        acct = lambda email, b, **k: {'id': email, 'email': email, 'boundary': b, 'boundary_by': 'owner', **k}  # noqa: E731
        config = {'owner_name': 'Jules Moreau', 'accounts': [acct('jules@initech.com', 'work:Initech'), acct('me@gmail.com', 'personal:me'),
                                                             acct('jules@moreau.com', 'work:Moreau'), acct('j@hooli.com', 'work:Hooli', scope='personal'),
                                                             acct('j@globex.com', 'work:Globex', boundary_by='guess')]}
        guess = lambda email, **k: onboarding.guess_boundary(config, email, **k)  # noqa: E731
        self.assertEqual(guess('jules@initech.io', tid='0a0b0c0d-1111-2222-3333-444455556666'), ('work:Initech', 'guess'))
        self.assertEqual(guess('initech.signups@outlook.com', tid=onboarding.CONSUMER_TENANT), ('work:Initech', 'guess'))
        # The owner's own name in a private address is no company, and a name only guessed or marked Personal is no proof
        self.assertEqual(guess('jules.moreau@outlook.com'), ('personal:me', 'guess'))
        self.assertEqual(guess('someone@outlook.com'), ('personal:me', 'guess'))
        for email in ('j@hooli.dev', 'j@globex.dev', 'j@initechs.io'):
            self.assertEqual(guess(email), (None, None), email)
        self.assertEqual(onboarding.guess_boundary({**config, 'owner_name': ''}, 'initech.signups@outlook.com'), ('personal:me', 'guess'))
        config['accounts'].append(acct('family@initech.org', 'personal:me'))
        self.assertEqual(guess('jules@initech.io'), (None, None))  # both Work and Personal on that name: in doubt

    def test_a_workspace_or_work_tenant_on_an_own_domain_is_still_asked_a_consumer_tenant_is_personal(self):
        # Google's hd and a Microsoft work tenant say the domain is an organization's, not that this mail is work: still
        # asked, Work first. Microsoft's consumer tenant is Outlook.com: Personal, whatever the domain.
        saved, view, asked = self.connect_as('gmail', 'robin@robin-studio.dev', answer='Personal', org=True)
        self.assertEqual((asked[0]['options'][0], asked[0]['options'][-1]), ('Work', 'Personal'))
        self.assertEqual((saved['boundary'], saved['boundary_by'], view['guessed']), ('personal:me', 'owner', None))
        saved, view, asked = self.connect_as('outlook', 'kai@kai-home.dev', tid=onboarding.CONSUMER_TENANT)
        self.assertEqual((saved['boundary'], saved['boundary_by'], view['guessed'], asked), ('personal:me', 'guess', 'personal:me', []))
        self.assertNotIn('scope_check', saved)
        self.assertEqual(onboarding.guess_boundary({'accounts': []}, 'kai@kai-home.dev', tid='0a0b0c0d-1111-2222-3333-444455556666'),
                         (None, None))  # a work tenant alone: asked

    def test_work_is_named_only_by_a_real_company_name_never_one_made_from_the_domain(self):
        import sqlite3

        from machine.work_or_personal import known_company
        db = Path(self.temp.name) / 'graph.sqlite'
        with sqlite3.connect(db) as c:
            c.execute('CREATE TABLE graph_nodes(id TEXT PRIMARY KEY,name TEXT NOT NULL)')
            c.executemany('INSERT INTO graph_nodes VALUES(?,?)', [('org:moreaudesign.io', 'Moreau Design'), ('org:hooli.dev', 'Hooli')])
        config = {'database': str(db), 'accounts': [{'id': 'x', 'email': 'pat@initech.dev', 'boundary': 'work:Initech Corp', 'boundary_by': 'owner'}]}
        self.assertEqual(known_company(config, {'email': 'jules@moreaudesign.io'}), 'Moreau Design')  # the Graph's name
        self.assertEqual(known_company(config, {'email': 'max@hooli.dev'}), '')  # only the domain read out
        self.assertEqual(known_company(config, {'email': 'sam@initech.dev'}), 'Initech Corp')  # the owner's own name for it
        self.assertEqual(known_company(config, {'email': 'me@gmail.com'}), '')
        self.assertEqual(known_company({'accounts': []}, {'email': 'jules@moreaudesign.io'}), '')  # no Graph yet

    def test_cards_read_plain_work_for_a_name_made_from_a_domain(self):
        import sqlite3

        from machine.work_or_personal import known_company, work_labels
        db = Path(self.temp.name) / 'labels.sqlite'
        with sqlite3.connect(db) as c:
            c.execute('CREATE TABLE graph_nodes(id TEXT PRIMARY KEY,name TEXT NOT NULL)')
            c.execute('INSERT INTO graph_nodes VALUES(?,?)', ('org:globex.dev', 'Globex Corporation'))
        acct = lambda i, email, b, by='owner': {'id': i, 'email': email, 'boundary': b, 'boundary_by': by}  # noqa: E731
        config = {'database': str(db), 'accounts': [acct('a', 'jules@moreaudesign.io', 'work:Moreaudesign'),
                                                    acct('b', 'pat@initech.dev', 'work:Initech Corp'), acct('c', 'me@gmail.com', 'personal:me'),
                                                    acct('d', 'lee@globex.dev', 'work:Globex', 'guess'), acct('e', '', 'work:Main')]}
        self.assertEqual(work_labels(config), {'work:Moreaudesign': 'Work · moreaudesign.io', 'work:Initech Corp': 'Work · Initech Corp',
                                               'work:Globex': 'Work · Globex Corporation', 'work:Main': 'Work'})
        config['accounts'] = config['accounts'][:3]
        self.assertEqual(work_labels(config), {'work:Moreaudesign': 'Work', 'work:Initech Corp': 'Work · Initech Corp'})
        # A name the owner kept as made from the domain is not a real name for another address there
        self.assertEqual(known_company(config, {'email': 'sam@moreaudesign.io'}), '')
        self.app.store, self.app.config = assistant.Store(str(Path(self.temp.name) / 'status.sqlite')), config
        status = self.act('status', {'full': True})
        self.assertEqual(status['work_labels']['work:Moreaudesign'], 'Work')  # what the cards read
        self.assertEqual(next(c for c in status['connectors'] if c['id'] == 'c')['scope_options'],  # and their pickers
                         [['work:Moreaudesign', 'Work'], ['work:Initech Corp', 'Work · Initech Corp'], ['personal:me', 'Personal']])
        self.assertEqual({a['id']: a.get('name') for a in status['areas']},  # the to-do area picker, the same way
                         {'personal': None, 'work:Initech Corp': 'Initech Corp', 'work:Moreaudesign': 'moreaudesign.io'})
        config['accounts'].append(acct('d', 'lee@globex.dev', 'work:Globex', 'guess'))  # the Graph knows Globex Corporation
        self.assertEqual(next(a for a in self.act('status', {'full': True})['areas'] if a['id'] == 'work:Globex'),
                         {'id': 'work:Globex', 'label': 'Work at Globex Corporation', 'name': 'Globex Corporation'})

    def test_organization_comes_from_the_tenant_or_googles_user_info_with_the_access_it_has(self):
        work = '0a0b0c0d-1111-2222-3333-444455556666'
        self.assertTrue(onboarding.organization_of({}, {'service': 'outlook', 'tenant_id': work}))
        self.assertFalse(onboarding.organization_of({}, {'service': 'outlook', 'tenant_id': onboarding.CONSUMER_TENANT}))
        self.assertIsNone(onboarding.organization_of({}, {'service': 'outlook_calendar'}))
        from machine.sources import reading as sources
        calls = []
        for answer, want in (({'email': 'a@b.dev', 'hd': 'b.dev'}, True), ({'email': 'a@b.dev'}, False)):
            with patch.object(sources, 'gog_read', side_effect=lambda *a: calls.append(a[2:]) or answer):
                self.assertIs(onboarding.organization_of({}, {'service': 'gmail', 'email': 'a@b.dev'}), want)
        self.assertEqual(calls[0], ('oauth2', 'v2', 'oauth2.userinfo.get', {}, 'https://www.googleapis.com/auth/userinfo.email'))
        with patch.object(sources, 'gog_read', side_effect=sources.SourceError('oauth2', 403)):
            self.assertIsNone(onboarding.organization_of({}, {'service': 'calendar', 'email': 'a@b.dev'}))
        from machine.sources import google_api
        self.assertEqual(google_api.url_for('oauth2.userinfo.get', {}), ('GET', 'https://www.googleapis.com/oauth2/v2/userinfo'))
        import io, urllib.error
        from machine.sources import ms_graph
        asked = []
        def answers(body):
            def urlopen(request, timeout=None):
                asked.append(request.full_url)
                if isinstance(body, Exception):
                    raise body
                return io.BytesIO(json.dumps(body).encode())
            return patch.object(ms_graph.urllib.request, 'urlopen', urlopen)
        with answers({'value': [{'id': work.upper()}]}):
            self.assertEqual(ms_graph.organization_id('opaque'), work)
        self.assertEqual(asked, ['https://graph.microsoft.com/v1.0/organization?$select=id'])
        # a personal account has none, and nothing here depends on it
        for body in ({'value': []}, {'value': [{'id': 'nope'}]}, [1], urllib.error.HTTPError('u', 400, 'no', {}, io.BytesIO(b'{}')), TimeoutError()):
            with answers(body):
                self.assertIsNone(ms_graph.organization_id('opaque'))

    def test_every_mail_provider_enrichment_knows_is_no_company(self):
        import re
        from machine.sources import enrichment
        names = re.search(r'\(\?:(g\(\?:oogle\)\?mail\|.*?)\)\\\.', enrichment.FREEMAIL.pattern, re.S).group(1)
        for name in re.sub(r"'\s*r'", '', names).replace('g(?:oogle)?mail', 'gmail|googlemail').replace('proton(?:mail)?', 'proton|protonmail').split('|'):
            self.assertEqual(onboarding.company_of(f'a@{name}.com'), '', name)

    def test_linkedin_waits_for_the_sign_in_the_dashboard_offers_then_goes_on_by_itself(self):
        # also on a hosted Machine: its form signs in right there, and "not signed in" never shows before they could
        for manage in (None, 'https://cp.example.org/setup'):
            with self.subTest(hosted=bool(manage)):
                self.app.config['manage_url'] = manage
                source = next(s for s in self.act('connect_sources', {})['sources'] if s['name'] == 'linkedin')
                self.assertFalse(source.get('account_page') or source.get('hosted_signin'))  # + Add's own form, not a link away
                checks = iter(['linkedin_signed_out', 'linkedin_signed_out', None])
                with patch.object(onboarding, 'check', side_effect=lambda config, account: next(checks)), patch.object(onboarding, 'SIGNIN_EVERY', 0.1):
                    view = self.act('connect_start', {'name': 'linkedin', 'form': True, 'scope': 'work', 'company': 'Acme'})
                    view = self.finish(view, lambda v: v.get('signin') or v['state'] != 'running')
                    self.assertEqual((view['state'], view['signin'], view['question'], view['error']), ('running', 'linkedin', None, None))
                    view = self.finish(view)
                self.assertEqual((view['state'], view['signin']), ('done', None))
                self.assertFalse(any('openclaw' in line for line in view['lines']), view['lines'])
                self.path.write_text(json.dumps({**json.loads(self.path.read_text()), 'accounts': ACCOUNTS}))  # connect it anew

    def test_cancel_stops_a_sign_in_wait(self):
        with patch.object(onboarding, 'check', return_value='x_signed_out'), patch.object(onboarding, 'SIGNIN_EVERY', 0.05):
            view = self.act('connect_start', {'name': 'x', 'form': True, 'answers': {'handle': 'acme'}, 'scope': 'work', 'company': 'Acme'})
            view = self.finish(view, lambda v: v.get('signin'))
            view.update(self.act('connect_cancel', {'session': view['session']}))
            view = self.finish(view)
        self.assertEqual(view['state'], 'cancelled')

    def test_the_sign_in_page_opens_in_the_machines_browser(self):
        with patch.object(assistant.browser_login.browser_cdp, 'open_tab', return_value='t1') as tab, \
                patch.object(assistant.browser_viewer, 'focus') as focus:
            self.assertTrue(self.act('connect_site_signin', {'site': 'linkedin'})['opened'])
            self.act('connect_site_signin', {'site': 'x'})
            self.act('connect_site_signin', {'site': 'facebook'})  # the Import birthdays from Facebook to-do
        self.assertEqual([c.args[1] for c in tab.call_args_list],
                         ['https://www.linkedin.com/login?_l=en_US', 'https://x.com/i/flow/login', 'https://www.facebook.com/login/'])
        self.assertEqual(focus.call_count, 3)
        for bad in ('chatgpt', 'https://evil.example', None):
            with self.assertRaises(ValueError):
                self.act('connect_site_signin', {'site': bad})
        with self.assertRaises(ValueError):
            self.app.action('connect_site_signin', {'site': 'linkedin'})  # not from the dashboard

    def test_linkedins_sign_in_page_opens_in_the_owners_language(self):
        # LinkedIn picks its sign-in page's language from the server's country; its _l parameter sets the owner's. English
        # needs one too: without it a hosted Machine abroad still showed the server country's language
        from machine.app import connect
        from machine.browser import site_language
        for language, locale, expected in (('nl', None, 'nl_NL'), ('de', None, 'de_DE'), ('fr', None, 'fr_FR'),
                                           ('es', None, 'es_ES'), ('it', None, 'it_IT'), ('pt-BR', None, 'pt_BR'), ('zh-CN', None, 'zh_CN'),
                                           ('ja', None, 'ja_JP'), ('ko', None, 'ko_KR'), ('ru', None, 'ru_RU'),
                                           ('en', None, 'en_US'), (None, None, 'en_US'), (None, 'nl-BE', 'nl_NL'),  # signup's guess
                                           ('en', 'nl-BE', 'en_US'), ('xx', None, 'en_US'), ('xx', 'nl-BE', 'nl_NL')):
            config = {k: v for k, v in (('language', language), ('locale', locale)) if v}
            self.assertEqual(connect.signin_url('linkedin', config), 'https://www.linkedin.com/login?_l=' + expected, (language, locale))
            self.assertEqual(connect.signin_url('x', config), 'https://x.com/i/flow/login')  # X's page has no such address
        nl = {'language': 'nl'}
        for url, expected in (('https://www.linkedin.com/login', 'https://www.linkedin.com/login?_l=nl_NL'),
                              ('https://www.linkedin.com/login/?_l=de_DE&session_redirect=%2Ffeed%2F',
                               'https://www.linkedin.com/login/?session_redirect=%2Ffeed%2F&_l=nl_NL'),  # its own _l replaced
                              ('https://linkedin.com/uas/login', 'https://linkedin.com/uas/login?_l=nl_NL'),
                              ('https://www.linkedin.com/checkpoint/challenge/AgE', None),  # a step under way: as it is
                              ('https://www.linkedin.com/feed/', None), ('http://www.linkedin.com/login', None),
                              ('https://notlinkedin.com/login', None), ('https://shop.example/login', None), ('', None)):
            self.assertEqual(site_language(url, nl), expected or url, url)
        self.app.config['language'] = 'nl'
        cdp = assistant.browser_login.browser_cdp
        with patch.object(cdp, '_http', return_value=[]), patch.object(cdp, 'open_tab', return_value='t1') as tab, \
                patch.object(assistant.browser_viewer, 'focus') as focus:
            self.act('connect_site_signin', {'site': 'linkedin'})
        self.assertEqual(tab.call_args.args[1], 'https://www.linkedin.com/login?_l=nl_NL')
        self.assertEqual(focus.call_args.args[0], 'https://www.linkedin.com/login?_l=nl_NL')

    def test_a_sign_in_under_way_is_brought_back_not_started_over(self):
        # Pressing Sign in again while LinkedIn waits for the code it emailed: that tab, as it is. Try again after
        # LinkedIn stopped it (fresh): its sign-in page again, in that same tab.
        cdp = assistant.browser_login.browser_cdp
        tabs = [{'type': 'page', 'id': 'feed', 'url': 'https://www.linkedin.com/feed/'},
                {'type': 'page', 'id': 'pin', 'url': 'https://www.linkedin.com/checkpoint/challenge/AgE'}]
        with patch.object(cdp, '_http', return_value=tabs), patch.object(cdp, 'open_tab') as opened, \
                patch.object(cdp, 'navigate') as navigate, patch.object(assistant.browser_viewer, 'focus') as focus:
            self.act('connect_site_signin', {'site': 'linkedin'})
            self.assertEqual((opened.call_count, navigate.call_count, focus.call_args.kwargs['target']), (0, 0, 'pin'))
            self.act('connect_site_signin', {'site': 'linkedin', 'fresh': True})
            self.assertEqual(navigate.call_args.args[1:], ('pin', 'https://www.linkedin.com/login?_l=en_US'))  # Try again too
            self.act('connect_site_signin', {'site': 'x'})  # none of X's: a new one
            self.assertEqual(opened.call_args.args[1], 'https://x.com/i/flow/login')

    def test_a_sign_in_page_loaded_in_the_servers_language_loads_again_once_in_the_owners(self):
        # a LinkedIn sign-in tab from before (no _l: the server country's language) is loaded again in the owner's
        # language, once; after that, and on a step under way (a code it emailed), Sign in brings the tab up as it is
        cdp = assistant.browser_login.browser_cdp
        self.app.config['language'] = 'nl'
        for url, navigates in (('https://www.linkedin.com/login/', 1), ('https://www.linkedin.com/login?_l=nl_NL', 0),
                               ('https://www.linkedin.com/checkpoint/challenge/AgE', 0)):
            self.app.__dict__.pop('signin_localized', None)
            tabs = [{'type': 'page', 'id': 'old', 'url': url}]
            with patch.object(cdp, '_http', return_value=tabs), patch.object(cdp, 'open_tab') as opened, \
                    patch.object(cdp, 'navigate') as navigate, patch.object(assistant.browser_viewer, 'focus'):
                self.act('connect_site_signin', {'site': 'linkedin'})
                self.act('connect_site_signin', {'site': 'linkedin'})  # pressed again: not reloaded again
            self.assertEqual((navigate.call_count, opened.call_count), (navigates, 0), url)
            if navigates:
                self.assertEqual(navigate.call_args.args[1:], ('old', 'https://www.linkedin.com/login?_l=nl_NL'))

    def test_hosted_github_whatsapp_and_the_phone_sign_in_on_the_dashboard_itself(self):
        self.app.config['manage_url'] = 'https://cp.example.org/setup'
        sources = {s['name']: s for s in self.act('connect_sources', {})['sources']}
        # their code (GitHub's, WhatsApp's QR or pairing code) shows in + Add's form, never a link away to the account
        for name in ('github', 'whatsapp'):
            with self.subTest(name):
                self.assertEqual((sources[name].get('hosted_signin'), sources[name].get('account_page')), (name, None))
        # the phone: The Machine app on it first, the OpenClaw app's setup code the other way, never the account page
        android = sources['android']
        self.assertEqual((android.get('phone_app'), android.get('hosted_signin'), android.get('account_page')), (True, 'android', None))
        # the phone's calls: their own tile right after it, from The Machine app only (no OpenClaw way, no account page)
        names = [s['name'] for s in self.act('connect_sources', {})['sources']]
        self.assertEqual(names[names.index('android') + 1], 'android_calls')
        calls = sources['android_calls']
        self.assertEqual((calls['service'], calls['group'], calls['phone_app'], calls['connected']), ('android', android['group'], True, 0))
        self.assertFalse(calls.get('hosted_signin') or calls.get('signin') or calls.get('account_page') or calls.get('broker'))
        self.assertNotIn('android_calls', [s['name'] for s in self.act('connect_sources', {})['suggested']])
        self.assertFalse(sources['linkedin'].get('account_page') or sources['linkedin'].get('hosted_signin'))

    def test_ticktick_sign_in_only_when_advertised_and_token_is_always_available(self):
        def ticktick():
            return next(s for s in self.app.connect_catalog() if s['name'] == 'ticktick')

        start = Mock(return_value='https://sign-in.example/ticktick')
        self.app.fleet = types.SimpleNamespace(signins=lambda: None, connect_start=start)
        self.assertNotIn('signin', ticktick())
        self.assertEqual(self.act('connect_signin', {'name': 'ticktick'}), {'state': 'unavailable'})
        start.assert_not_called()
        self.app.fleet.signins = lambda: {'ticktick'}
        self.assertEqual(ticktick()['signin'], 'ticktick')
        self.assertEqual(self.act('connect_signin', {'name': 'ticktick', 'another': True})['state'], 'started')
        start.assert_called_once_with('ticktick', another=True)

        self.app.config['manage_url'] = 'https://setup.example/machine'
        self.assertNotIn('hosted_signin', ticktick())
        self.app.config['ticktick_signin'] = True
        source = ticktick()
        self.assertEqual(source['hosted_signin'], 'ticktick')
        self.assertEqual(source['form']['secret'], 'TickTick API token')
        self.assertFalse(source['form']['scope'])

    def test_the_phone_counts_as_connected_for_notifications_only_while_a_phone_says_they_are_on(self):
        from machine.sources import phone_app
        self.app.store = assistant.Store(Path(self.temp.name) / 'events.sqlite')
        self.app.config['accounts'] = [*ACCOUNTS, phone_app.new_account(self.app.config)]
        android = lambda: next(s for s in self.act('connect_sources', {})['sources'] if s['name'] == 'android')['connected']
        calls, _ = phone_app.register(self.app.store, 'Moto G', notes=False)  # set up for its calls alone
        self.assertEqual(android(), 0)
        _, token = phone_app.register(self.app.store, 'Moto G', calls)  # notifications on: the app registers again
        self.assertEqual(android(), 0)  # nothing from the phone yet: its card waits for the phone, so the tile does too
        phone_app.accept(self.app.store, self.app.config, token, b'{"notifications": []}', phone_app.Limits())  # its heartbeat
        self.assertEqual(android(), 1)

    def test_every_tile_says_what_it_brings_in(self):
        # + Add's contract: every tile, on a self-hosted and a hosted Machine and with the phone app's account (its
        # Android calls tile), has a line under its name of what it brings in, in the house style
        from machine.sources import phone_app
        self.app.store = assistant.Store(Path(self.temp.name) / 'events.sqlite')
        self.app.config['accounts'] = [*ACCOUNTS, phone_app.new_account(self.app.config)]
        for hosted in (False, True):
            if hosted:
                self.app.config['manage_url'] = 'https://cp.example.org/setup'
            found = self.act('connect_sources', {})
            self.assertIn('android_calls', [s['name'] for s in found['sources']])
            for source in found['sources']:
                with self.subTest(hosted=hosted, source=source['name']):
                    what = source.get('what')
                    self.assertTrue(isinstance(what, str) and what.strip() and what.endswith('.') and len(what) <= 120, what)
                    self.assertNotIn('—', what)

    def test_the_phones_calls_are_connected_by_each_phone_that_sends_them_now(self):
        # the app sends calls once the phone holds a yes and Android's permission, also when it held both before an
        # update and no page was opened: the Android calls tile goes by what each live phone said last (call_log, or a
        # batch with calls from an app before it), names only those phones, and points at their card (via), never at
        # the OpenClaw phone's. Access taken back, or the phone removed: not connected any more.
        from machine.sources import phone_app
        self.app.store = assistant.Store(Path(self.temp.name) / 'events.sqlite')
        account = phone_app.new_account(self.app.config)
        self.app.config['accounts'] = [*ACCOUNTS, account]
        tile = lambda: next(s for s in self.act('connect_sources', {})['sources'] if s['name'] == 'android_calls')
        post = lambda token, **batch: phone_app.accept(self.app.store, self.app.config, token, json.dumps({'notifications': [], **batch}).encode(),
                                                       phone_app.Limits())
        pixel, pixel_token = phone_app.register(self.app.store, 'Pixel 9')
        moto, moto_token = phone_app.register(self.app.store, 'Moto G')
        post(pixel_token)
        post(moto_token)
        self.assertEqual((tile()['connected'], tile().get('via'), tile().get('phones')), (0, None, None))  # heard from, no calls
        call = {'id': 7, 'at_ms': 1_796_040_000_000, 'direction': 'missed', 'duration_s': 0, 'number': '(555) 010-0199', 'presentation': 'allowed'}
        post(moto_token, calls=[call])  # an app from before call_log: a batch with calls says they are on
        self.assertEqual((tile()['connected'], tile()['via'], tile()['phones']), (1, [account['id']], ['Moto G']))
        post(pixel_token, call_log='on')
        self.assertEqual(tile()['phones'], ['Pixel 9', 'Moto G'])
        post(pixel_token, call_log='off')  # call log access taken back in Android's settings
        self.assertEqual((tile()['connected'], tile()['phones']), (1, ['Moto G']))
        post(moto_token)  # nothing said: what it said last stays
        self.assertEqual(tile()['connected'], 1)
        # quiet past its rhythm, here a new phone's day (its token or its permission went before it could say off, or
        # an app that never says it): Phone disconnected, as Needs you says, never Connected; heard again, Connected
        from machine.sources import connectors
        quiet = (dt.datetime.now(dt.timezone.utc) - dt.timedelta(days=connectors.NEW_PHONE_DAYS, minutes=1)).isoformat()
        with self.app.store.connect() as db:
            db.execute('UPDATE phone_devices SET last_seen=? WHERE id=?', (quiet, moto))
        self.assertEqual((tile()['connected'], tile().get('phones'), tile().get('via'), tile()['away']), (0, None, None, ['Moto G']))
        post(moto_token)
        self.assertEqual((tile()['connected'], tile()['phones'], tile().get('away')), (1, ['Moto G'], None))
        self.app.store.phone_revoke(moto)  # Remove on its card
        self.assertEqual((tile()['connected'], tile().get('phones')), (0, None))
        self.assertEqual(next(s for s in self.act('connect_sources', {})['sources'] if s['name'] == 'android')['connected'], 1)
        with self.assertRaises(phone_app.Refused):
            post(pixel_token, call_log='maybe')

    def test_a_rerun_fix_reads_as_try_again(self):
        def connect(path, name, ui, account_id=None, restart=True):
            raise onboarding.SetupError('No url given', 'rerun: assistant connect rss')
        with patch.object(onboarding, 'connect', connect):
            view = self.finish(self.act('connect_start', {'name': 'rss'}))
        self.assertEqual(view['fix'], 'check what you filled in and try again')


class CodeTest(unittest.TestCase):
    """GitHub's device sign-in and WhatsApp's pairing code, shown on the dashboard instead of a terminal."""
    def script(self, folder, name, body):
        path = Path(folder) / name
        path.write_text('#!/bin/sh\n' + body)
        path.chmod(path.stat().st_mode | stat.S_IEXEC)
        return str(path)

    def watch(self, ui, run):
        seen = []

        def look():
            while not done:
                if ui.view()['code'] and ui.view()['code'] not in seen:
                    seen.append(ui.view()['code'])
                time.sleep(0.01)
        import threading
        done = False
        t = threading.Thread(target=look)
        t.start()
        try:
            return run(), seen
        finally:
            done = True
            t.join()

    def test_github_shows_its_device_code_until_signed_in(self):
        with tempfile.TemporaryDirectory() as folder:
            gh = self.script(folder, 'gh', 'case "$*" in\n  "auth status"*) exit 1 ;;\n'
                             '  "auth login"*) echo "! First copy your one-time code: AB12-CD34"; sleep 0.5; exit 0 ;;\nesac\n')
            ui = onboarding.WebUI(wait=5)
            _, seen = self.watch(ui, lambda: onboarding.gh_signin({'gh': gh}, ui))
        self.assertEqual(seen, [{'kind': 'device', 'code': 'AB12-CD34', 'url': 'https://github.com/login/device'}])
        self.assertIsNone(ui.view()['code'])

    def test_github_already_signed_in_shows_nothing(self):
        with tempfile.TemporaryDirectory() as folder:
            gh = self.script(folder, 'gh', 'exit 0\n')
            ui = onboarding.WebUI(wait=5)
            onboarding.gh_signin({'gh': gh}, ui)
        self.assertEqual(ui.view()['lines'], [])

    def test_github_sign_in_that_ends_without_a_yes(self):
        with tempfile.TemporaryDirectory() as folder:
            gh = self.script(folder, 'gh', 'case "$*" in\n  "auth status"*) exit 1 ;;\n  *) exit 1 ;;\nesac\n')
            with self.assertRaisesRegex(onboarding.SetupError, 'didn’t finish'):
                onboarding.gh_signin({'gh': gh}, onboarding.WebUI(wait=5))

    def test_whatsapp_shows_its_pairing_code_for_the_number_given(self):
        with tempfile.TemporaryDirectory() as folder:
            wacli = self.script(folder, 'wacli', f'echo "$@" > {folder}/args\necho "$WACLI_DEVICE_LABEL" > {folder}/label\n'
                                'echo \'{"event":"pair_code","data":{"code":"K7P2-9QX4"}}\'; sleep 0.5\n'
                                'echo \'{"event":"connected","data":{}}\'\n')
            ui = onboarding.WebUI(wait=5)
            ui.prefill({'Your WhatsApp phone number': '+32 470 12 34 56'})
            with patch.object(onboarding, 'whatsapp_linked', return_value='3247@s.whatsapp.net'):
                linked, seen = self.watch(ui, lambda: onboarding.whatsapp_pair(wacli, Path(folder) / 'store', ui))
            args = (Path(folder) / 'args').read_text().split()
            label = (Path(folder) / 'label').read_text().strip()
        self.assertEqual((linked, seen), ('3247@s.whatsapp.net', [{'kind': 'pair', 'code': 'K7P2-9QX4'}]))
        self.assertEqual(args[args.index('--phone') + 1], '32470123456')
        self.assertEqual(label, 'The Machine')  # the name the phone shows under Linked devices, not "wacli - Linux (host)"

    def test_whatsapp_on_the_dashboard_never_says_wacli(self):
        """Owners know it as WhatsApp on The Machine: the dashboard's install question, its lines, the error when it isn't
        there and the hints for a WhatsApp that stopped reading name no wacli (a terminal still does)."""
        with tempfile.TemporaryDirectory() as folder, \
                patch.object(onboarding, 'tool', return_value=None), \
                patch.object(onboarding.wacli_release, 'platform_key', return_value='linux_amd64'), \
                patch.object(onboarding.wacli_release, 'install', side_effect=OSError('wacli download failed')):
            ui = onboarding.WebUI(wait=5)
            asked = []
            ui._ask = lambda kind, prompt, default='', options=None: asked.append(prompt) or True
            with self.assertRaises(onboarding.SetupError) as stopped:
                onboarding.step_whatsapp({'database': str(Path(folder) / 'events.sqlite')}, {'id': 'wa'}, ui)
        shown = [*asked, *ui.view()['lines'], str(stopped.exception), stopped.exception.fix or '',
                 *(text for error, text in onboarding.HINTS if error.startswith('whatsapp'))]
        self.assertEqual(asked, ['Install WhatsApp on this Machine?'])
        self.assertTrue(all('wacli' not in text.lower() for text in shown), shown)
        catalog = json.loads((Path(onboarding.__file__).parent / 'i18n' / 'en.json').read_text())
        self.assertEqual([key for key in catalog if 'wacli' in key.lower()], [])  # nothing the dashboard translates says it

    def test_whatsapp_pairing_ends_soon_after_connected_while_history_keeps_coming(self):
        # wacli auth keeps receiving history after it links; the sync takes that over, so the link screen never waits on it
        with tempfile.TemporaryDirectory() as folder:
            wacli = self.script(folder, 'wacli', 'echo \'{"event":"connected","data":{}}\'; sleep 30\n')
            ui = onboarding.WebUI(wait=5)
            ui.prefill({'Your WhatsApp phone number': '+32 470 12 34 56'})
            began = time.monotonic()
            with patch.object(onboarding, 'WHATSAPP_HANDOFF', 1), patch.object(onboarding, 'whatsapp_linked', return_value='3247@s.whatsapp.net'):
                linked = onboarding.whatsapp_pair(wacli, Path(folder) / 'store', ui)
        self.assertEqual(linked, '3247@s.whatsapp.net')
        self.assertLess(time.monotonic() - began, 15)

    def test_a_sign_in_tool_that_ignores_stop_is_ended_not_left_as_a_failed_setup(self):
        # wacli auth still saving history once linked outlasted the grace: process.wait raised, and a linked WhatsApp
        # showed "The setup stopped unexpectedly"
        process = subprocess.Popen(['sh', '-c', 'trap "" TERM; sleep 30'], stdout=subprocess.DEVNULL)
        time.sleep(0.2)
        began = time.monotonic()
        onboarding.end_process(process, grace=0.5)
        self.assertIsNotNone(process.poll())
        self.assertLess(time.monotonic() - began, 10)

    def test_a_sign_in_never_waits_on_a_child_that_still_holds_the_pipe(self):
        # canceled, expired or ended by itself: closing the pipe waited for the tool's child (here 25 seconds)
        child = 'sleep 25 & echo $! > {}; echo started; '
        for how, rest, cancelled, wait, code in (('canceled', 'wait\n', True, 60, None), ('expired', 'wait\n', False, 1, None),
                                                 ('ended by itself', 'exit 3\n', False, 60, 3)):
            with self.subTest(how), tempfile.TemporaryDirectory() as folder:
                pid, lines = Path(folder) / 'pid', []
                tool = self.script(folder, 'tool', child.format(pid) + rest)
                ui = types.SimpleNamespace(cancelled=False)

                def seen(line):
                    lines.append(line.strip())
                    ui.cancelled = cancelled
                began = time.monotonic()
                with patch.object(onboarding, 'OUTPUT_WAIT', 0.5):
                    got = onboarding.follow([tool], ui, seen, wait=wait)
                took = time.monotonic() - began
                self.assertLess(took, 15)
                os.kill(int(pid.read_text()), signal.SIGTERM)  # still there: it is what would have been waited for
                self.assertEqual((got, lines), (code, ['started']))

    def test_whatsapp_says_linked_only_once_it_is(self):
        with tempfile.TemporaryDirectory() as folder:
            wacli = self.script(folder, 'wacli', 'echo \'{"event":"pair_code","data":{"code":"K7P2-9QX4"}}\'; sleep 0.3\n'
                                'echo \'{"event":"connected","data":{}}\'\n')
            ui = onboarding.WebUI(wait=5)
            ui.prefill({'Your WhatsApp phone number': '+32 470 12 34 56'})
            with patch.object(onboarding, 'whatsapp_linked', return_value=None):
                with self.assertRaisesRegex(onboarding.SetupError, 'WhatsApp was not linked') as stopped:
                    onboarding.whatsapp_pair(wacli, Path(folder) / 'store', ui)
        self.assertEqual(stopped.exception.fix, 'try again for a new code')
        self.assertFalse([line for line in ui.view()['lines'] if 'linked' in line.lower()], ui.view()['lines'])

    def test_a_whatsapp_code_nobody_entered_says_it_expired(self):
        with tempfile.TemporaryDirectory() as folder:
            # one process, as wacli is: a child of the shell would keep the pipe open after the shell is stopped
            wacli = self.script(folder, 'wacli', 'echo \'{"event":"pair_code","data":{"code":"K7P2-9QX4"}}\'; exec sleep 30\n')
            ui = onboarding.WebUI(wait=5)
            ui.prefill({'Your WhatsApp phone number': '+32 470 12 34 56'})
            follow = onboarding.follow
            with patch.object(onboarding, 'follow', lambda *a, **k: follow(*a, wait=1, **k)), \
                    patch.object(onboarding, 'whatsapp_linked', return_value=None):
                with self.assertRaisesRegex(onboarding.SetupError, 'The code expired') as stopped:
                    onboarding.whatsapp_pair(wacli, Path(folder) / 'store', ui)
        self.assertEqual(stopped.exception.fix, 'try again for a new code')

    def test_a_step_that_timed_out_says_so_and_what_to_do(self):
        from machine.setup import google_pair
        from machine.app.connect import ConnectApp
        app = types.SimpleNamespace(config_path='/nonexistent/config.json')
        session = {'source': 'whatsapp', 'label': 'WhatsApp', 'group': 'chat', 'ui': onboarding.WebUI(wait=5), 'account_id': 'personal-whatsapp'}
        with patch.object(google_pair, 'connect', side_effect=subprocess.TimeoutExpired(['wacli'], 10)):
            ConnectApp.connect_run(app, session)
        view = ConnectApp.connect_view(app, session)
        self.assertEqual((view['state'], view['error'], view['fix'], view['group']), ('failed', 'It took too long to answer', 'try again in a minute', 'chat'))

    def test_a_failed_setup_never_shows_the_steps_that_went_well(self):
        # "WhatsApp: linked" and "Connected. Reading your chats now." stayed above "The setup stopped unexpectedly":
        # read together, it looked like it worked
        from machine.setup import google_pair
        from machine.app.connect import ConnectApp
        app = types.SimpleNamespace(config_path='/nonexistent/config.json')
        session = {'source': 'whatsapp', 'label': 'WhatsApp', 'group': 'chat', 'ui': onboarding.WebUI(wait=5), 'account_id': 'personal-whatsapp'}

        def linked_then_broke(*args, **kwargs):
            session['ui'].say('  WhatsApp: linked')
            session['ui'].say('  Connected. Reading your chats now.')
            session['state'] = 'running'
            self.assertEqual(ConnectApp.connect_view(app, session)['lines'], ['WhatsApp: linked', 'Connected. Reading your chats now.'])
            raise RuntimeError('the sync service did not start')
        with patch.object(google_pair, 'connect', side_effect=linked_then_broke):
            ConnectApp.connect_run(app, session)
        view = ConnectApp.connect_view(app, session)
        self.assertEqual((view['state'], view['error']), ('failed', 'The setup stopped unexpectedly'))
        self.assertEqual(view['lines'], [])
        session['state'] = 'cancelled'
        self.assertEqual(ConnectApp.connect_view(app, session)['lines'], [])

    def test_whatsapp_number_must_have_its_country_code(self):
        ui = onboarding.WebUI(wait=5)
        ui.prefill({'Your WhatsApp phone number': '0470'})
        with self.assertRaisesRegex(onboarding.SetupError, 'country code'):
            onboarding.whatsapp_pair('/nonexistent/wacli', '/nonexistent', ui)

    def test_obsidians_page_answers_its_way_and_nothing_else(self):
        # + Add, Obsidian: each way's Set up starts its setup with the way answered (connections-obsidian.js); only
        # Obsidian Sync or a folder, and only for Obsidian. A hosted Machine has no folder to pick (obsidian_local.connect)
        from machine.app.connect import connect_form
        from machine.sources import obsidian_local
        source = {'service': 'obsidian', 'label': 'Obsidian', 'form': {'ask': [], 'scope': False}}
        for given, want in (('sync', 'sync'), ('folder', 'folder'), ('desktop', None), (['folder'], None), (None, None)):
            self.assertEqual(connect_form(source, {'answers': {'way': given}})[0].get(obsidian_local.WAY), want, given)
        self.assertNotIn(obsidian_local.WAY, connect_form({**source, 'service': 'rss'}, {'answers': {'way': 'sync'}})[0])
        ui = onboarding.WebUI(wait=5)
        ui.prefill(*connect_form(source, {'answers': {'way': 'folder'}}))
        self.assertEqual(ui.choose(obsidian_local.WAY, [('sync', 'Obsidian Sync'), ('folder', 'A folder on this computer')]), 'folder')


if __name__ == '__main__':
    unittest.main()
