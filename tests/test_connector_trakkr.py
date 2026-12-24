"""Trakkr tests (connectors/trakkr.py): a fake API answers in the shapes of Trakkr's OpenAPI (made-up brands and
numbers); no live calls. It sends only GETs of its endpoints to api.trakkr.ai, treats the key as opaque, asks for
a new one on 401, says the Scale plan on 402, stores a day per brand and a 30-day trend as reviewed reference, rereads
only the last days on a later run, and is offered only with the ai_visibility flag on."""
import datetime as dt
import io
import json
from pathlib import Path
import tempfile
import types
import unittest
import urllib.error
import urllib.parse
from unittest.mock import Mock, patch

from connectors import trakkr
from machine import feature_flags
from machine.experiments import questions
from test_connectors import Response
import machine.main as machine_main
import machine.sources.connectors as machine_sources_connectors
import onboarding
from machine.sources import reading as sources

NOW = '2026-11-16T12:00:00+00:00'
ACCOUNT = dict(trakkr.SETUP['account'])
BRAND = '11111111-1111-1111-1111-111111111111'


def days(first, last):
    out, day = [], dt.date.fromisoformat(first)
    while day.isoformat() <= last:
        out.append(day.isoformat())
        day += dt.timedelta(days=1)
    return out


class TrakkrTests(unittest.TestCase):
    def setUp(self):
        self.temp = tempfile.TemporaryDirectory()
        self.addCleanup(self.temp.cleanup)
        self.store = machine_main.Store(Path(self.temp.name) / 'events.sqlite')
        self.credential = Mock(return_value='sk_live_test_key')
        self.now = NOW
        self.helpers = types.SimpleNamespace(SourceError=sources.SourceError, Skips=machine_sources_connectors.CONNECTOR_HELPERS.Skips,
                                             now=lambda: self.now, credential=self.credential)
        self.brands = [{'id': BRAND, 'name': 'Example Tools', 'active': True, 'role': 'owner'},
                       {'id': '2', 'name': 'Paused Brand', 'active': False}]
        self.errors = []
        self.asked = []
        self.scanned_today = self.ignores_prompt = False
        patch('urllib.request.OpenerDirector.open', side_effect=self.respond).start()
        self.addCleanup(patch.stopall)

    def respond(self, request, timeout):
        self.assertEqual(timeout, 60)
        self.assertEqual(request.get_method(), 'GET')
        self.assertEqual(request.get_header('Authorization'), 'Bearer ' + self.credential.return_value)
        url = urllib.parse.urlsplit(request.full_url)
        self.assertEqual((url.scheme, url.netloc), ('https', 'api.trakkr.ai'))
        path, query = url.path.strip('/'), dict(urllib.parse.parse_qsl(url.query))
        self.assertIn(path, trakkr.PATHS)
        self.asked.append((path, query))
        if self.errors:
            status = self.errors.pop(0)
            raise urllib.error.HTTPError(request.full_url, status, 'error', {'Retry-After': '90'}, io.BytesIO(b'{}'))
        return Response(json.dumps(self.answer(path, query)).encode())

    def answer(self, path, query):
        if path == 'get-brands':
            return {'brands': self.brands}
        self.assertEqual(query['brand_id'], BRAND)
        if path == 'get-prompts':
            return {'prompts': [{'id': f'q{n}', 'text': f'Best tool  for {n}?', 'focus_area': 'Tools' if n < 3 else None, 'active': True} for n in (1, 2, 3)]}
        if path == 'get-scores' and query['view'] == 'by_prompt':
            return {'date': self.now[:10] if self.scanned_today else '2026-11-15T04:00:00Z', 'prompts': [
                {'prompt_id': f'q{n}', 'prompt_text': 'x', 'visibility': 1, 'presence': n * 25} for n in (1, 2, 3)]}
        if path == 'get-citations' and query['view'] == 'list':
            return {'citations': [{'id': '1', 'url': 'https://rival.example/best', 'domain': 'rival.example', 'prompts': ['Best tool for 1?', 'Best tool for 2?'],
                                   'mentions_brand': False, 'competitors': ['Rival One']},
                                  {'id': '2', 'url': 'javascript:alert(1)', 'domain': 'x', 'prompts': ['Best tool for 1?'], 'competitors': ['Nobody']}]}
        if path == 'get-scores' and query.get('prompt_id') and not self.ignores_prompt:
            return {'time_series': [{'date': d, 'visibility': 1, 'presence': 50} for d in days('2026-10-01', '2026-11-16')]}
        if path == 'get-scores' and query['view'] == 'time_series':
            last =dt.date(2026, 11, 16) if self.now.startswith('2026-11-16') else dt.date(2026, 11, 17)
            first = last - dt.timedelta(days=int(query['days']))
            return {'time_series': [{'date': d, 'visibility': 42.3, 'presence': 61, 'average_rank': 2.4, 'mentions': 18, 'models_mentioned': 4}
                                    for d in days(first.isoformat(), last.isoformat())]}
        if path == 'get-scores':
            return {'models': [{'model': 'ChatGPT', 'visibility': 38.0, 'presence': 55}, {'model': 'Perplexity', 'visibility': 51.5, 'presence': 70}]}
        if path == 'get-competitor-data':
            self.assertEqual((query['view'], query['days']), ('over_time', '30'))
            return {'brands': [{'name': 'Example Tools', 'is_you': True, 'visibility': 42.3, 'data_points': []},
                               {'name': 'Rival One', 'is_you': False, 'visibility': 55.0,
                                'data_points': [{'date': '2026-11-15', 'visibility': 56.0}]}]}
        self.assertEqual(path, 'get-citations')
        return {'sources': [{'domain': 'example.org', 'total_citations': 24}, {'domain': 'reviews.example', 'total_citations': 9}]}

    def sync(self):
        return trakkr.sync(self.store, {}, ACCOUNT, self.helpers)

    def rows(self, kind):
        with self.store.connect() as db:
            return [dict(r) for r in db.execute('SELECT * FROM events WHERE kind=? ORDER BY occurred_at', (kind,))]

    def test_first_run_stores_a_day_per_active_brand_and_a_trend_as_reviewed_reference(self):
        found = self.sync()
        day_rows, [trend] = self.rows('trakkr.day'), self.rows('trakkr.trend')
        self.assertEqual(len(day_rows), 30)
        self.assertEqual(found['events'], 31)
        last = day_rows[-1]
        self.assertEqual(last['title'], 'Example Tools AI visibility, 2026-11-15')
        self.assertEqual(last['body'].splitlines(), [
            'Visibility score: 42.3 of 100', 'Presence: 61.0% of AI answers mention it', 'Average rank when mentioned: 2.4',
            'Mentions: 18 across 4 AI models', 'Competitors: Rival One 56.0'])
        self.assertEqual(trend['title'], 'Example Tools AI visibility, last 30 days')
        self.assertIn('By AI model, latest scan: Perplexity 51.5, ChatGPT 38.0', trend['body'])
        self.assertIn('Competitors, visibility score: Rival One 55.0', trend['body'])
        self.assertIn('Most cited sources: example.org (24 citations), reviews.example (9 citations)', trend['body'])
        self.assertNotIn('Paused', ' '.join(r['title'] for r in day_rows))
        self.assertEqual(self.store.checkpoint(ACCOUNT['id'])['account_name'], 'Example Tools')
        with self.store.connect() as db:
            self.assertEqual(db.execute('SELECT COUNT(*) FROM events WHERE analyzed_version<version').fetchone()[0], 0)

    def test_a_later_run_rereads_only_the_last_days(self):
        self.sync()
        self.asked.clear()
        self.now = '2026-11-17T12:00:00+00:00'
        self.sync()
        self.assertEqual(len(self.rows('trakkr.day')), 31)
        self.assertEqual(len(self.rows('trakkr.trend')), 1)

    def questions(self):
        with self.store.connect() as db:
            return questions.of(db, ACCOUNT['id'], 'Example Tools') if questions.has(db) else None

    def readings(self):
        with self.store.connect() as db:
            return questions.readings(db, ACCOUNT['id'], 'Example Tools')

    def test_no_question_is_read_or_kept_without_experiments(self):
        self.sync()
        self.assertIsNone(self.questions())
        self.assertFalse([1 for path, query in self.asked if path == 'get-prompts' or 'prompt_id' in query])

    def test_questions_with_their_history_rivals_and_pages_for_experiments(self):
        trakkr.sync(self.store, {'goal_experiments': True}, ACCOUNT, self.helpers)
        first, second, third = self.questions()
        self.assertEqual((first['text'], first['topic'], first['rivals']), ('Best tool for 1?', 'Tools', ['Rival One']))
        self.assertEqual(first['pages'], [{'url': 'https://rival.example/best', 'domain': 'rival.example', 'names_us': False}])  # links only over the web
        self.assertEqual((third['topic'], third['rivals'], third['pages']), (None, [], []))
        found = self.readings()
        self.assertEqual({d for _, d, _ in found}, set(days('2026-10-01', '2026-11-15')))  # finished days, also before the connection
        self.assertEqual({s for _, _, s in found}, {.5})
        asked = [q for _, q in self.asked if 'prompt_id' in q]
        self.assertEqual((len(asked), asked[0]['days']), (3, '180'))
        self.asked.clear()
        self.now = '2026-11-17T12:00:00+00:00'
        self.scanned_today = True
        trakkr.sync(self.store, {'goal_experiments': True}, ACCOUNT, self.helpers)
        self.assertFalse([q for _, q in self.asked if 'prompt_id' in q])  # the history is read once
        self.assertEqual(len(self.readings()), len(found))  # an unfinished day waits

    def test_the_brands_own_site_is_kept_for_experiments(self):
        self.brands = [{**self.brands[0], 'website': 'https://tools.example/'}, *self.brands[1:]]
        self.sync()
        self.assertNotIn('sites', self.store.checkpoint(ACCOUNT['id']))
        trakkr.sync(self.store, {'goal_experiments': True}, ACCOUNT, self.helpers)
        with self.store.connect() as db:
            self.assertEqual(questions.site(db, {'accounts': [ACCOUNT]}, ACCOUNT['id'], 'Example Tools'), ('tools.example', set()))

    def test_a_question_filter_that_does_nothing_keeps_nothing(self):
        self.ignores_prompt = True  # every question would answer with the whole brand's numbers
        trakkr.sync(self.store, {'goal_experiments': True}, ACCOUNT, self.helpers)
        self.assertEqual({d for _, d, _ in self.readings()}, {'2026-11-15'})  # only the scan per question

    def test_a_failure_there_never_stops_the_sync(self):
        real = self.answer
        self.answer = lambda path, query: [] if path == 'get-prompts' else real(path, query)
        self.assertEqual(trakkr.sync(self.store, {'goal_experiments': True}, ACCOUNT, self.helpers)['events'], 31)

    def test_a_refused_key_and_a_plan_without_the_api(self):
        for status, category in ((401, 'trakkr_key_rejected'), (402, 'trakkr_http')):
            self.errors = [status]
            with self.assertRaises(sources.SourceError) as caught:
                trakkr.check({}, ACCOUNT, self.helpers)
            self.assertEqual(caught.exception.category, category)
        self.assertIn('trakkr_http:HTTP_402', trakkr.SETUP['errors'])

    def test_a_rate_limit_waits_as_trakkr_says(self):
        self.errors = [429]
        with self.assertRaises(sources.SourceError) as caught:
            self.sync()
        self.assertEqual((caught.exception.status, caught.exception.retry_after), (429, 90))

    def test_no_active_brand_says_what_to_do(self):
        self.brands = [b for b in self.brands if not b['active']]
        for run in (lambda: trakkr.check({}, ACCOUNT, self.helpers), self.sync):
            with self.assertRaises(sources.SourceError) as caught:
                run()
            self.assertEqual(caught.exception.category, 'trakkr_no_brand')

    def test_the_key_is_opaque_but_never_blank_or_spaced(self):
        for bad in ('', 'short', 'two words here'):
            self.credential.return_value = bad
            with self.assertRaises(sources.SourceError) as caught:
                trakkr.check({}, ACCOUNT, self.helpers)
            self.assertEqual(caught.exception.category, 'trakkr_credential_unavailable')

    def test_only_its_endpoints(self):
        with self.assertRaises(sources.SourceError):
            trakkr.Source({}, ACCOUNT, self.helpers).get('delete-brand')


class FlagTests(unittest.TestCase):
    def test_offered_only_with_ai_visibility_on(self):
        self.assertNotIn('trakkr', [s['service'] for s in onboarding.catalog({})])
        self.assertIn('trakkr', [s['service'] for s in onboarding.catalog({'ai_visibility': True})])
        self.assertFalse(feature_flags.service_on({}, 'trakkr'))


if __name__ == '__main__':
    unittest.main()
