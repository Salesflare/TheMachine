"""A source whose setup check fails says so in the owner's words (onboarding.setup_problem, the Connections card's
error): its label and what to do, never an account ID or a raw code. "phone-android does not work yet: android_offline"
reached the card once. Run for every service in the registry, with every code its own errors, its hints and HINTS
know, and one nobody knows, through the view the dashboard draws (ConnectApp.connect_view), self-hosted and hosted."""
import re
import types
import unittest
from unittest import mock

import onboarding
from machine import services as service_registry
from machine.app.connect import ConnectApp

# android_offline, node_id, Google_Docs; not an environment variable a self-hoster types (MATON_API_KEY=…)
SNAKE = re.compile(r'\b[A-Za-z][a-z0-9]*(?:_[A-Za-z0-9]+)+\b')
HYPHEN_ID = re.compile(r'\b[a-z0-9]+-(?:[a-z0-9]+-)*[a-z0-9]+\b')
WORDS = {'sign-in', 'one-time', 'e-mail', 're-link'}  # hyphenated words of everyday text, not IDs


def codes(service):
    setup = onboarding.setup_of(service)
    return sorted({prefix for prefix, _ in onboarding.HINTS} | set(setup.get('errors') or {}) | set(setup.get('hints') or {})
                  | {'unheard_of_code', service + ':not_set_up'})


def shown(service, error, hosted=False):
    """What the card says (connections-cards.js: error, then fix): from the view the dashboard gets."""
    session = {'source': service, 'label': onboarding.label(service), 'group': 'other', 'ui': onboarding.WebUI(wait=1),
               'hosted': hosted}
    with mock.patch('google_pair.connect', side_effect=onboarding.setup_problem(service, error, service)):  # what connect raises
        ConnectApp.connect_run(types.SimpleNamespace(config_path='/nonexistent/config.json'), session)
    view = ConnectApp.connect_view(None, session)
    return view, f'{view["error"]}. {view["fix"] or ""}'


class SetupErrorWords(unittest.TestCase):
    def test_every_connector_setup_error_reads_without_ids_or_codes(self):
        services = sorted(s for s, row in service_registry.SERVICES.items() if row.get('name'))  # google_docs: no source
        self.assertGreater(len(services), 30)
        for service in services:
            for error in codes(service):
                for hosted in (False, True):
                    with self.subTest(service=service, error=error, hosted=hosted):
                        view, text = shown(service, error, hosted)
                        self.assertEqual(view['state'], 'failed')
                        self.assertNotRegex(text, SNAKE)
                        if re.search(r'[_:]', error):  # a code, not a plain word (calendar, timeout)
                            self.assertNotIn(error, text)
                        self.assertEqual([w for w in HYPHEN_ID.findall(text) if w not in WORDS], [])
                        self.assertNotIn(service + '-', text)  # an account ID (personal-android, phone-android)

    def test_its_raw_code_stays_on_the_error_for_the_log(self):
        error = onboarding.setup_problem('android', 'android_offline', 'android')
        self.assertEqual(error.code, 'android_offline')
        with self.assertLogs('personal-assistant', 'WARNING') as logged:
            view, text = shown('android', 'android_offline')
        self.assertIn('code=android_offline', logged.output[0])
        self.assertEqual(text, 'Your phone isn’t connected. open the OpenClaw app on it. New phone? Pair it first')
        self.assertEqual(view['learn'], 'android#phone-not-connected')

    def test_a_help_page_an_error_names_is_there(self):
        from pathlib import Path
        root = Path(__file__).resolve().parents[1]
        for service, errors in onboarding.ERRORS.items():
            for error, (*_, learn) in errors.items():
                page, _, section = learn.partition('#')
                with self.subTest(service=service, error=error):
                    text = (root / 'docs/help' / f'{page}.md').read_text(encoding='utf-8')
                    self.assertIn(section, [re.sub(r'[^a-z0-9]+', '-', line[3:].lower()).strip('-')
                                            for line in text.splitlines() if line.startswith('## ')])


if __name__ == '__main__':
    unittest.main()
