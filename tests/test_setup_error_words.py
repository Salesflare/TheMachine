"""A source whose setup check fails says so in the owner's words (onboarding.setup_problem, the Connections card's
error): its label and what to do, never an account ID or a raw code. "phone-android does not work yet: android_offline"
reached the card once. Run for every service in the registry, with every code its own errors, its hints and HINTS
know, HTTP codes and one nobody knows, through the view the dashboard draws (ConnectApp.connect_view), self-hosted
and hosted, and through the hosted agent's filter. The code itself still reaches the log, the terminal and the
control plane."""
import re
import types
import unittest
from pathlib import Path
from unittest import mock

import onboarding
from machine import services as service_registry
from machine.app.connect import ConnectApp

ROOT = Path(__file__).resolve().parents[1]
# android_offline, node_id, Google_Docs, HTTP_429, x:HTTP_429; not an environment variable a self-hoster types
# into a credential file (MATON_API_KEY=…)
CODE = re.compile(r'\b[A-Za-z0-9]+(?:_[A-Za-z0-9]+)+\b(?!=)|\b\w+:\w+')
HYPHEN_ID = re.compile(r'\b[a-z0-9]+-(?:[a-z0-9]+-)*[a-z0-9]+\b')
WORDS = {'sign-in', 'one-time', 'e-mail', 're-link'}  # hyphenated words of everyday text, not IDs
# What the hosted agent drops from a fix (themachine-cloud agent/parts/10_small_things.py TERMINAL): a hosted page
# has no terminal. A copy: the two repos share no code.
TERMINAL = re.compile(r'\b(?:assistant|openclaw|systemctl|journalctl|gog|gh|install\.sh)\s+[a-z-]{2,}|\brerun\b|\brun:|`')


def codes(service):
    setup = onboarding.setup_of(service)
    return sorted({prefix for prefix, _ in onboarding.HINTS} | set(setup.get('errors') or {}) | set(setup.get('hints') or {})
                  | {'unheard_of_code', 'HTTP_429', service + ':HTTP_429', service + ':HTTP_500', service + '_http:HTTP_403',
                     service + onboarding.NOT_SET_UP})


def shown(service, error, hosted=False):
    """What the card says (connections-cards.js: error, then fix): from the view the dashboard gets."""
    session = {'source': service, 'label': onboarding.label(service), 'group': 'other', 'ui': onboarding.WebUI(wait=1),
               'hosted': hosted}
    with mock.patch('machine.setup.google_pair.connect', side_effect=onboarding.setup_problem(service, error)):  # what connect raises
        ConnectApp.connect_run(types.SimpleNamespace(config_path='/nonexistent/config.json'), session)
    view = ConnectApp.connect_view(None, session)
    return view, f'{view["error"]}. {view["fix"] or ""}'


class SetupErrorWords(unittest.TestCase):
    def test_every_connector_setup_error_reads_without_ids_or_codes_and_says_what_to_do(self):
        services = sorted(s for s, row in service_registry.SERVICES.items() if row.get('name') and s not in service_registry.INTERNAL)
        self.assertGreater(len(services), 30)
        for service in services:
            for error in codes(service):
                problem = onboarding.setup_problem(service, error)
                with self.subTest(service=service, error=error):
                    self.assertEqual(problem.code, error)
                    self.assertTrue(problem.fix)
                    words = onboarding.hint(error) or any(error.startswith(p) for p in {**(onboarding.setup_of(service).get('errors') or {}),
                                                                                        **(onboarding.setup_of(service).get('hints') or {})})
                    if not words:  # no words of its own: one the hosted agent passes on (a terminal hint it swaps itself)
                        self.assertEqual(problem.fix, onboarding.FALLBACK)
                        self.assertNotRegex(problem.fix, TERMINAL)
                for hosted in (False, True):
                    with self.subTest(service=service, error=error, hosted=hosted):
                        view, text = shown(service, error, hosted)
                        self.assertEqual(view['state'], 'failed')
                        self.assertTrue(view['fix'])
                        self.assertNotRegex(text, CODE)
                        if re.search(r'[_:]', error):  # a code, not a plain word (calendar, timeout)
                            self.assertNotIn(error, text)
                        self.assertEqual([w for w in HYPHEN_ID.findall(text) if w not in WORDS], [])
                        self.assertNotIn(service + '-', text)  # an account ID (personal-android, phone-android)

    def test_a_code_without_words_of_its_own_still_says_what_to_do(self):
        problem = onboarding.setup_problem('trello', 'trello_brand_new_failure')
        self.assertEqual((problem.message, problem.fix), ('Couldn’t connect Trello', onboarding.FALLBACK))
        self.assertNotRegex(onboarding.FALLBACK, TERMINAL)
        self.assertEqual(onboarding.setup_problem('salesflare', 'salesflare:HTTP_403').fix,
                         'Salesflare refused that key; use the key of a user who can see the accounts')
        self.assertEqual(onboarding.setup_problem('salesflare', 'salesflare:HTTP_502').fix,
                         'Salesflare had a problem on its side; try again in a minute')

    def test_its_raw_code_reaches_the_log_the_terminal_and_the_control_plane(self):
        with self.assertLogs('personal-assistant', 'WARNING') as logged:
            view, text = shown('android', 'android_offline')
        self.assertIn('code=android_offline', '\n'.join(logged.output))
        self.assertEqual(text, 'Your phone isn’t connected. open the OpenClaw app on it. New phone? Pair it first')
        self.assertEqual(view['learn'], 'android#phone-not-connected')
        import cli
        said = str(cli.setup_failed(onboarding.setup_problem('outlook', 'microsoft_signin:no_lasting_access')))
        self.assertEqual(said.splitlines()[-1], '  code: microsoft_signin:no_lasting_access')  # a line of its own
        from machine.app.fleet import FleetApp
        app = types.SimpleNamespace(config_path='/nonexistent/config.json')
        with mock.patch.object(onboarding, 'connect_delivered', side_effect=onboarding.setup_problem('outlook', 'outlook:HTTP_403')), \
                self.assertLogs('personal-assistant', 'WARNING') as logged:
            result = FleetApp.fleet_connect_delivered(app, {'command': 'connect', 'args': {'source': 'microsoft'}})
        self.assertEqual((result['ok'], result['code']), (False, 'outlook:HTTP_403'))
        self.assertNotIn('HTTP_403', result['error'])
        self.assertIn('code=outlook:HTTP_403', '\n'.join(logged.output))

    def test_a_help_page_an_error_names_is_there(self):
        for service, errors in onboarding.ERRORS.items():
            for error, (*_, learn) in errors.items():
                page, _, section = learn.partition('#')
                with self.subTest(service=service, error=error):
                    text = (ROOT / 'docs/help' / f'{page}.md').read_text(encoding='utf-8')
                    self.assertIn(section, [re.sub(r'[^a-z0-9]+', '-', line[3:].lower()).strip('-')
                                            for line in text.splitlines() if line.startswith('## ')])


if __name__ == '__main__':
    unittest.main()
