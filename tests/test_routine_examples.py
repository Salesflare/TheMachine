"""The Templates section's examples of routines that run when something happens (machine/routines/examples.py): shown
only with that service connected, their words become the right trigger in every language they show in, and what the
real connectors bring in starts them."""
import json
import tempfile
import unittest
from pathlib import Path
from unittest.mock import patch

import i18n
import machine.main as machine_main
import test_github_stripe as gs
from machine import kinds
from machine.routines import core as rt, examples, triggers as tr

GITHUB = {'id': 'g', 'service': 'github', 'boundary': 'work:acme.example'}
STRIPE = {'id': 's', 'service': 'stripe', 'boundary': 'work:acme.example'}
MAIL = {'id': 'w', 'service': 'gmail', 'email': 'sam@acme.example', 'boundary': 'work:acme.example'}
READS = ('en', 'nl', 'de', 'fr', 'es', 'it', 'pt-BR')  # the languages "whenever" is read in
CATALOGS = Path(__file__).parent.parent / 'i18n'


def catalog(language):
    return json.loads((CATALOGS / f'{language}.json').read_text())


class Words(unittest.TestCase):
    def test_they_become_the_right_trigger_in_each_language(self):
        for language in READS:
            for service, example in examples.EXAMPLES.items():
                with self.subTest(language=language, service=service):
                    words = catalog(language)[example['words']]
                    got = tr.read(words)
                    self.assertEqual(got['trigger']['kinds'], sorted(kinds.of(service=service)))
                    self.assertEqual((got['trigger']['from'], got['trigger']['senders'], got['trigger']['if']), ('others', [], None))
                    self.assertTrue(got['trigger']['judge'])  # not every message there
                    self.assertGreater(len(got['instructions']), 20)
                    self.assertTrue(examples.works(service, words))

    def test_french_as_a_phone_types_it(self):
        for lead in ('Chaque fois qu’un', "Chaque fois qu'un", 'Dès qu’un', 'Lorsqu’un'):
            self.assertEqual(tr.read(lead + ' client signale un bug, prépare une réponse')['trigger']['when'], 'un client signale un bug')

    def test_words_that_are_no_trigger_do_not_work(self):
        for words in ('Every Monday, sum up my GitHub reviews', 'Whenever a Stripe payment fails',
                      'Whenever a customer complains, draft a reply', 'Whenever GitHub or Slack has news for me, sum it up'):
            self.assertFalse(examples.works('github', words), words)


class Shown(unittest.TestCase):
    def setUp(self):
        self.temp = tempfile.TemporaryDirectory()
        self.addCleanup(self.temp.cleanup)
        self.app = object.__new__(machine_main.App)
        self.app.store = machine_main.Store(Path(self.temp.name) / 'e.sqlite')
        self.app.config = {'accounts': [], 'timezone': 'Europe/Brussels', 'openclaw_state': self.temp.name + '/none.sqlite'}

    def shown(self, *accounts):
        self.app.config['accounts'] = [dict(a) for a in accounts]
        return [x['key'] for x in self.app.routines_view()['examples']]

    def test_only_with_that_service_connected(self):
        self.assertEqual(self.shown(MAIL), [])
        self.assertEqual(self.shown(MAIL, GITHUB), ['github'])
        self.assertEqual(self.shown(MAIL, STRIPE), ['stripe'])
        self.assertEqual(self.shown(GITHUB, {**GITHUB, 'id': 'g2'}, STRIPE), ['github', 'stripe'])  # one per service

    def test_not_for_a_connection_that_brings_nothing_in_or_is_a_teammates(self):
        self.assertEqual(self.shown({**GITHUB, 'signals': False}), [])
        self.assertEqual(self.shown({**STRIPE, 'shared': {'from': 'teammate'}}), [])
        self.assertEqual(self.shown({**STRIPE, 'shared': {'origin': True}}), ['stripe'])  # the owner's own, shared with a Fleet

    def test_suggestions_and_templates_are_as_without_them(self):
        self.shown(MAIL)
        before = self.app.routines_view()
        self.shown(MAIL, GITHUB, STRIPE)
        after = self.app.routines_view()
        self.assertEqual((before['suggested'], before['templates']), (after['suggested'], after['templates']))

    def test_gone_once_a_routine_runs_on_that_service(self):
        accounts = (MAIL, GITHUB, STRIPE)
        self.shown(*accounts)
        with patch.object(machine_main.App, 'routine_spawn', lambda *a: None):
            view = self.app.action('routine_try', {'words': self.app.routines_view()['examples'][0]['words']}, owner_dashboard=True)
        self.assertEqual(view['trying'][0]['trigger']['when'], 'someone asks for my review on GitHub')
        self.assertEqual([x['key'] for x in view['examples']], ['stripe'])
        view = self.app.action('routine_state', {'id': view['made'], 'to': 'stop'}, owner_dashboard=True)  # Cancel: back
        self.assertEqual([x['key'] for x in view['examples']], ['github', 'stripe'])

    def test_a_routine_on_mail_and_chats_leaves_them(self):
        self.shown(GITHUB)
        got = tr.read('Whenever a customer reports a bug, check GitHub for it')
        with self.app.store.connect() as db:
            now = self.app.routines_now()
            rt.create(db, got['instructions'], None, now.date(), None, now, self.app.routines_stamp(), trigger=got['trigger'])
        self.assertEqual(self.shown(GITHUB), ['github'])

    def test_a_language_whenever_is_not_read_in_has_no_row(self):
        for language in ('nl', 'ja', 'ko', 'ru', 'zh-CN'):
            with self.subTest(language=language), patch.object(i18n, 't', lambda text, *a, words=catalog(language): words.get(text, text)):
                rows = self.shown(GITHUB, STRIPE)
                self.assertEqual(rows, ['github', 'stripe'] if language == 'nl' else [])


class Connectors(unittest.TestCase):
    """What a normal connection brings in passes the example's plain checks; the small model judges the rest."""

    def setUp(self):
        self.temp = tempfile.TemporaryDirectory()
        self.addCleanup(self.temp.cleanup)
        self.store = gs.a.Store(Path(self.temp.name) / 'e.sqlite3')

    def passing(self, service):
        trigger = tr.read(examples.EXAMPLES[service]['words'])['trigger']
        with self.store.connect() as db:
            return [r['title'] for r in db.execute('SELECT * FROM events ORDER BY id') if tr.passes(trigger, r)]

    def test_a_review_request_on_github(self):
        note = gs.notification('2', 'review_requested', 'Add export', '2026-10-15T10:00:00Z', number=8, kind='PullRequest', comment=False)
        with patch.object(gs.H, 'now', return_value='2026-10-15T12:00:00+00:00'):
            gs.github.sync(self.store, {}, gs.GITHUB, gs.H, gs.FakeGitHub([note]))
        self.assertEqual(self.passing('github'), ['[app] Add export'])

    def test_a_failed_payment_in_stripe(self):
        failed = next(e for e in gs.STRIPE_EVENTS if e['type'] == 'invoice.payment_failed')
        event = gs.stripe.event(gs.STRIPE, failed, gs.FakeStripe([]), gs.H)
        self.store.commit_page(gs.STRIPE['id'], {'mode': 'incremental'}, [event])
        self.assertEqual(len(self.passing('stripe')), 1)
        self.assertIn('billing@acme.example', event['body'])  # who the draft goes to


if __name__ == '__main__':
    unittest.main()
