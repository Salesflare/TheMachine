"""Rankshift tests (connectors/rankshift.py): a fake semantic layer answers in the shape Rankshift's analytics API
answers (made-up brands and numbers); no live calls. It sends only GET meta and POST load to api.rankshift.ai, never a
write, treats the token as opaque, asks for a new one on 401, stores a day per own brand and a 30-day trend as
reviewed reference, rereads only the last days on a later run, and is offered only with the ai_visibility flag on."""
import io
import json
from pathlib import Path
import tempfile
import types
import unittest
import urllib.error
from unittest.mock import Mock, patch

from connectors import rankshift
from machine import feature_flags
from machine.experiments import questions
from test_connectors import Response
import machine.main as machine_main
import machine.sources.connectors as machine_sources_connectors
import onboarding
from machine.sources import reading as sources

NOW = '2026-11-16T12:00:00+00:00'
ACCOUNT = dict(rankshift.SETUP['account'])
TERMS = [{'tracked_terms.id': 1, 'tracked_terms.term': 'Example Tools', 'tracked_terms.brand_relationship': 'own'},
         {'tracked_terms.id': 2, 'tracked_terms.term': 'Rival One', 'tracked_terms.brand_relationship': 'competitor'},
         {'tracked_terms.id': 3, 'tracked_terms.term': 'Rival Two', 'tracked_terms.brand_relationship': 'competitor'}]
MODELS = [{'large_language_models.id': 7, 'large_language_models.name': 'ChatGPT'},
          {'large_language_models.id': 8, 'large_language_models.name': 'Perplexity'}]
META = {'cubes': [{'name': cube, 'measures': [{'name': f'{cube}.{m}'} for m in measures],
                   'dimensions': [{'name': f'{cube}.tracked_term_id'}, {'name': f'{cube}.llm_id'}, {'name': f'{cube}.day'}]}
                  for cube, measures in rankshift.FACTS.values()]}


def days(first, last):
    return rankshift.dates(first, last)


class RankshiftTests(unittest.TestCase):
    def setUp(self):
        self.temp = tempfile.TemporaryDirectory()
        self.addCleanup(self.temp.cleanup)
        self.store = machine_main.Store(Path(self.temp.name) / 'events.sqlite')
        self.credential = Mock(return_value='rs_test_token_123')
        self.now = NOW
        self.helpers = types.SimpleNamespace(SourceError=sources.SourceError, Skips=machine_sources_connectors.CONNECTOR_HELPERS.Skips,
                                             now=lambda: self.now, credential=self.credential)
        self.terms = list(TERMS)
        self.meta = META
        self.errors = []    # HTTP statuses to answer in turn before the real answers
        self.waits = 0      # "Continue wait" answers before the real one
        self.queries = []
        self.sleep = patch.object(rankshift.time, 'sleep').start()
        patch('urllib.request.OpenerDirector.open', side_effect=self.respond).start()
        self.addCleanup(patch.stopall)

    def respond(self, request, timeout):
        self.assertEqual(timeout, 60)
        self.assertEqual(request.get_header('Authorization'), 'Bearer ' + self.credential.return_value)
        if self.errors:
            raise urllib.error.HTTPError(request.full_url, self.errors.pop(0), 'error', {}, io.BytesIO(b'{}'))
        if request.full_url == 'https://api.rankshift.ai/bi/v1/meta':
            self.assertEqual(request.get_method(), 'GET')
            return Response(json.dumps(self.meta).encode())
        self.assertEqual(request.full_url, 'https://api.rankshift.ai/bi/v1/load')
        self.assertEqual(request.get_method(), 'POST')
        query = json.loads(request.data)['query']
        self.queries.append(query)
        if self.waits:
            self.waits -= 1
            return Response(b'{"error": "Continue wait"}')
        return Response(json.dumps({'data': self.answer(query)}).encode())

    def answer(self, query):
        dims = query.get('dimensions') or []
        if dims and dims[0].startswith('tracked_terms.'):
            return self.terms
        if dims and dims[0].startswith('large_language_models.'):
            return MODELS
        if dims == ['team_source_page_stats.domain_name']:
            return [{'team_source_page_stats.domain_name': 'example.org', 'team_source_page_stats.articles_with_source': 24},
                    {'team_source_page_stats.domain_name': 'reviews.example', 'team_source_page_stats.articles_with_source': '9'}]
        if dims == ['prompts.id', 'prompts.text']:
            return [{'prompts.id': 5, 'prompts.text': 'Best tool?'}, {'prompts.id': 6, 'prompts.text': 'Cheapest tool?'}]
        if dims and dims[0] == 'answers_day.prompt_id':
            first, last = query['timeDimensions'][0]['dateRange']
            return [{'answers_day.prompt_id': q, 'answers_day.tracked_term_id': int(t), 'answers_day.date.day': d + 'T00:00:00.000',
                     'answers_day.answer_count': 4, 'answers_day.mention_count': 1 if t == '1' else 3 if t == '2' and q == 5 else 0}
                    for q in (5, 6) for t in query['filters'][0]['values'] for d in days(first, last) if d >= '2026-10-01']
        [time] = query['timeDimensions']
        cube = time['dimension'].rsplit('.', 1)[0]
        first, last = time['dateRange']
        wanted = (query.get('filters') or [{}])[0].get('values')
        rows = []
        for day in days(first, last):
            for term in (1, 2, 3):
                if wanted and str(term) not in wanted:
                    continue
                for model in ((7, 8) if len(dims) == 2 else (None,)):
                    row = {f'{cube}.day.day': day + 'T00:00:00.000', f'{cube}.day': day + 'T00:00:00.000', dims[0]: term}
                    if model:
                        row[dims[1]] = model
                    share = {1: 0.124, 2: 0.3, 3: 0.05}[term] + (0.02 if model == 8 else 0)
                    row.update({f'{cube}.mention_percentage': share, f'{cube}.total_articles': 1104,
                                f'{cube}.articles_where_term_found': round(1104 * share), f'{cube}.share_of_voice': share / 4,
                                f'{cube}.citation_rate': share / 2})
                    rows.append(row)
        return rows

    def sync(self, config=None):
        return rankshift.sync(self.store, config or {}, ACCOUNT, self.helpers)

    def rows(self, kind):
        with self.store.connect() as db:
            return [dict(r) for r in db.execute('SELECT * FROM events WHERE kind=? ORDER BY occurred_at', (kind,))]

    def test_first_run_stores_a_day_per_own_brand_and_a_trend_as_reviewed_reference(self):
        found = self.sync()
        day_rows, [trend] = self.rows('rankshift.day'), self.rows('rankshift.trend')
        self.assertEqual(len(day_rows), 30)  # 30 days back, through yesterday
        self.assertEqual(found['events'], 31)
        last = day_rows[-1]
        self.assertEqual(last['title'], 'Example Tools AI visibility, 2026-11-15')
        self.assertEqual(last['occurred_at'][:10], '2026-11-15')
        self.assertEqual(last['body'].splitlines(), [
            'Visibility: 12.4% (mentioned in 137 of 1,104 AI answers)', 'Share of voice: 3.1%', 'Citation rate: 6.2%',
            'By AI model: Perplexity 14.4%, ChatGPT 12.4%', 'Competitors: Rival One 30.0%, Rival Two 5.0%'])
        self.assertEqual(json.loads(last['metadata'])['source_url'], 'https://dashboard.rankshift.ai/')
        self.assertEqual(trend['title'], 'Example Tools AI visibility, last 30 days')
        self.assertIn('Average visibility: 12.4%', trend['body'])
        self.assertIn('Most cited sources: example.org (24 answers), reviews.example (9 answers)', trend['body'])
        self.assertIn('Competitors, average visibility: Rival One 30.0%, Rival Two 5.0%', trend['body'])
        self.assertNotIn('Rival', ' '.join(r['title'] for r in day_rows))  # a day per own brand only
        state = self.store.checkpoint(ACCOUNT['id'])
        self.assertEqual((state['account_name'], state['through']), ('Example Tools', '2026-11-15'))
        with self.store.connect() as db:
            self.assertEqual(db.execute("SELECT COUNT(*) FROM events WHERE account_id=? AND analyzed_version<version",
                                        (ACCOUNT['id'],)).fetchone()[0], 0)  # reviewed: never a to-do

    def test_by_model_reads_only_the_own_brand_and_the_new_days(self):
        self.sync()
        [per_model] = [q for q in self.queries if q.get('filters')]
        self.assertEqual(per_model['filters'], [{'member': 'fact_visibility_day.tracked_term_id', 'operator': 'equals', 'values': ['1']}])
        self.assertEqual(per_model['limit'], rankshift.ROWS)

    def test_questions_only_where_the_project_has_the_fields(self):
        with self.store.connect() as db:
            self.sync({'goal_experiments': True})
            self.assertFalse(questions.has(db))  # nothing guessed
            self.assertFalse([q for q in self.queries if 'prompts.id' in (q.get('dimensions') or [])])
            fact = ('tracked_term_id', 'prompt_id', 'date')
            self.meta = {'cubes': [*META['cubes'], {'name': 'prompts', 'dimensions': [{'name': 'prompts.id'}, {'name': 'prompts.text'}]},
                                   {'name': 'answers_day', 'dimensions': [{'name': 'answers_day.' + n} for n in fact],
                                    'measures': [{'name': 'answers_day.answer_count'}, {'name': 'answers_day.mention_count'}]}]}
            self.sync()
            self.assertFalse(questions.has(db))  # nor without experiments
            self.sync({'goal_experiments': True})
            first, second = questions.of(db, ACCOUNT['id'], 'Example Tools')
            self.assertEqual((first['id'], first['text'], first['rivals'], second['rivals']), ('5', 'Best tool?', ['Rival One'], []))
            found = questions.readings(db, ACCOUNT['id'], 'Example Tools')
            rivals = questions.compared(db, ACCOUNT['id'], 'Example Tools')
        self.assertEqual({d for _, d, _ in found}, set(days('2026-10-01', '2026-11-15')))
        self.assertEqual({s for _, _, s in found}, {.25})
        self.assertEqual({n: {(q, s) for q, _, s in r} for n, r in rivals.items()}, {'Rival One': {('5', .75), ('6', 0)}})  # one never named isn't kept

    def test_the_brands_own_site_only_where_the_project_lists_it(self):
        self.sync({'goal_experiments': True})
        self.assertEqual(self.store.checkpoint(ACCOUNT['id'])['sites'], {})
        self.meta = {'cubes': [*META['cubes'], {'name': 'tracked_terms', 'dimensions': [{'name': 'tracked_terms.term'}, {'name': 'tracked_terms.domain'}]}]}
        self.terms = [{**t, 'tracked_terms.domain': f'site{t["tracked_terms.id"]}.example'} for t in TERMS]
        self.sync({'goal_experiments': True})
        self.assertEqual(self.store.checkpoint(ACCOUNT['id'])['sites'], {'Example Tools': 'site1.example'})

    def test_a_later_run_rereads_only_the_last_days(self):
        self.sync()
        self.queries.clear()
        self.now = '2026-11-17T12:00:00+00:00'
        self.sync()
        [per_model] = [q for q in self.queries if q.get('filters')]
        self.assertEqual(per_model['timeDimensions'][0]['dateRange'], ['2026-11-14', '2026-11-16'])
        self.assertEqual(len(self.rows('rankshift.day')), 31)
        self.assertEqual(len(self.rows('rankshift.trend')), 1)  # rewritten, never a second

    def test_a_busy_query_is_asked_again(self):
        self.waits = 2
        self.sync()
        self.assertEqual(self.sleep.call_count, 2)
        self.waits = rankshift.WAIT_TRIES
        with self.assertRaises(sources.SourceError) as caught:
            self.sync()
        self.assertEqual(caught.exception.category, 'rankshift_busy')

    def test_a_refused_token_asks_for_a_new_one(self):
        self.errors = [401]
        with self.assertRaises(sources.SourceError) as caught:
            rankshift.check({}, ACCOUNT, self.helpers)
        self.assertEqual(caught.exception.category, 'rankshift_key_rejected')
        self.assertIn('rankshift_key_rejected', rankshift.SETUP['errors'])

    def test_a_project_without_its_own_brand_says_what_to_do(self):
        self.terms = [t for t in TERMS if t['tracked_terms.brand_relationship'] != 'own']
        for run in (lambda: rankshift.check({}, ACCOUNT, self.helpers), self.sync):
            with self.assertRaises(sources.SourceError) as caught:
                run()
            self.assertEqual(caught.exception.category, 'rankshift_no_brand')
        self.assertEqual(self.rows('rankshift.day'), [])

    def test_the_token_is_opaque_but_never_blank_or_spaced(self):
        for bad in ('', 'short', 'two words here'):
            self.credential.return_value = bad
            with self.assertRaises(sources.SourceError) as caught:
                rankshift.check({}, ACCOUNT, self.helpers)
            self.assertEqual(caught.exception.category, 'rankshift_credential_unavailable')
        self.credential.return_value = 'rs.Any-Shape_of/token=='
        self.assertIsNone(rankshift.check({}, ACCOUNT, self.helpers))

    def test_only_meta_and_load(self):
        source = rankshift.Source({}, ACCOUNT, self.helpers)
        with self.assertRaises(sources.SourceError):
            source.call('../projects', {})


class FlagTests(unittest.TestCase):
    def test_offered_only_with_ai_visibility_on(self):
        self.assertNotIn('rankshift', [s['service'] for s in onboarding.catalog({})])
        self.assertIn('rankshift', [s['service'] for s in onboarding.catalog({'ai_visibility': True})])
        self.assertTrue(feature_flags.service_on({}, 'gmail'))
        self.assertFalse(feature_flags.service_on({'ai_visibility': False}, 'rankshift'))

    def test_connecting_is_refused_with_it_off(self):
        with tempfile.TemporaryDirectory() as temp:
            path = Path(temp) / 'config.json'
            path.write_text('{"accounts": []}')
            with self.assertRaises(onboarding.SetupError) as caught:
                onboarding.connect(path, 'rankshift', ui=None, restart=False)
            self.assertIn('isn’t available', str(caught.exception))


if __name__ == '__main__':
    unittest.main()
