"""Trakkr tests (connectors/trakkr.py): a fake API answers in the shapes of Trakkr's OpenAPI (made-up brands and
numbers); no live calls. It sends only GETs of its four endpoints to api.trakkr.ai, treats the key as opaque, asks for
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
from test_connectors import Response
import machine.main as machine_main
import machine.sources.connectors as machine_sources_connectors
import onboarding
import sources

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

    def test_only_its_four_endpoints(self):
        with self.assertRaises(sources.SourceError):
            trakkr.Source({}, ACCOUNT, self.helpers).get('delete-brand')


class FlagTests(unittest.TestCase):
    def test_offered_only_with_ai_visibility_on(self):
        self.assertNotIn('trakkr', [s['service'] for s in onboarding.catalog({})])
        self.assertIn('trakkr', [s['service'] for s in onboarding.catalog({'ai_visibility': True})])
        self.assertFalse(feature_flags.service_on({}, 'trakkr'))


if __name__ == '__main__':
    unittest.main()
