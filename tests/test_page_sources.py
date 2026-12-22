"""What a page is made from (living_watch.context, page_figures): the connected services' own numbers first, never the
owner's browsing, and one line on what is missing instead of a page about it. The real Rankshift and Trakkr readers and
a real sealed store; the model is made up, and so is all data."""
import json
import tempfile
import unittest
from pathlib import Path

import living_watch
import machine.main as main
import page_figures
import timeutil
from connectors import rankshift
from machine import kinds, services
from pinned import pinned
import test_connector_rankshift as service

RANKSHIFT = dict(rankshift.SETUP['account'], boundary='work:Example')
BROWSER = dict(id='browser', service='browser', transport='extension', boundary='personal:browser')
TREND = """Visibility score by day: 2026-11-13 40.0, 2026-11-14 41.5, 2026-11-15 42.3
Average visibility score: 41.3
By AI model, latest scan: ChatGPT 50.0, Claude 31.0
Competitors, visibility score: Rival, Inc 61.0, Rival Two 20.4
Most cited sources: example.org (1,246 citations), reviews.example (9 citations)"""


class Pages(unittest.TestCase):
    def setUp(self):
        folder = tempfile.TemporaryDirectory()
        self.addCleanup(folder.cleanup)
        self.clock = self.enterContext(pinned(service.NOW))
        app = self.app = object.__new__(main.App)
        app.config = dict(living_pages=True, ai_visibility=True, accounts=[dict(id='work', service='gmail', boundary='work:Example'), BROWSER])
        app.store = main.Store(Path(folder.name) / 'test.sqlite')
        app.store.accounts = app.config['accounts']
        app.background_pause = lambda **kw: False
        app.routine_trigger_model = self.answer
        self.rankshift = service.RankshiftTests()
        self.rankshift.setUp()
        self.addCleanup(self.rankshift.doCleanups)
        self.rankshift.store = app.store
        self.looked, self.asked = dict(title='AI visibility', terms=['Rankshift', 'AI visibility'], services=['rankshift']), []
        self.reply = dict(title='Example Tools AI visibility', blocks=[
            dict(key='trend', figure='f2', title='Visibility'), dict(key='now', figure='f1', title='Today'),
            dict(key='rivals', figure='f3', title='Against competitors', columns=['Brand', 'Average'])])
        # what the owner looked at just now, newer than any number and with the subject's words in it
        self.rows('browser', 'browser.visit', [(f'Rankshift AI visibility dashboard {i}', 'https://dashboard.example/') for i in range(9)])

    def rows(self, account, kind, found, **metadata):
        self.app.store.commit_page(account, {}, [dict(account_id=account, source_id=f'{kind}{title}', kind=kind, deleted=False, reviewed=True,
            occurred_at=self.clock.at.isoformat(), title=title, body=body, metadata=metadata) for title, body in found])

    def answer(self, prompt):
        if prompt.startswith(living_watch.TERMS):
            return json.dumps(self.looked)
        self.asked.append(json.loads(prompt.split(living_watch.pages.PROMPT)[1].split('\nYour last')[0]))
        return json.dumps(self.reply)

    def connect(self):
        self.app.config['accounts'].append(RANKSHIFT)

    def create(self, request='How visible are we in AI answers?'):
        return self.app.living_action('living_page', dict(op='create', request=request), True)['id']

    def page(self, node):
        return self.app.note_page(node)

    def assert_numbers(self, page):
        self.assertIsNone(page['wait'])
        now, trend, rivals = page['blocks'][:3]  # in this order, whatever the model's
        self.assertEqual((trend['type'], trend['title'], len(trend['rows'])), ('line', 'Visibility (%)', 30))
        self.assertEqual(trend['rows'][-1], ['2026-11-15', '12.4'])
        self.assertEqual((now['rows'][0], now['moved']), (['Visibility', '12.4%'], [[0, 30]] * 3))
        self.assertEqual(rivals['own'], 1)
        self.assertEqual((rivals['columns'], rivals['rows']),
                         (['Brand', 'Average'], [['Rival One', '30.0%'], ['Example Tools', '12.4%'], ['Rival Two', '5.0%']]))
        for block in page['blocks']:
            for source in block['sources']:
                self.assertTrue(page['sources'][source]['kind'].startswith('rankshift.'))

    def test_connect_sync_then_a_page(self):
        self.connect()
        self.rankshift.sync()
        self.assert_numbers(self.page(self.create()))
        self.assertEqual(self.asked[0]['messages'], [])  # no visited pages, and no copy of the numbers to retype
        self.assertNotIn('dashboard.example', json.dumps(self.asked))
        self.assertEqual({f['title'] for f in self.asked[0]['figures'].values()},
                         {'Latest', 'Visibility by day (%)', 'Competitors', 'By AI model', 'Most cited sources'})

    def test_a_page_about_numbers_shows_them_whatever_the_model_does(self):
        self.connect()
        self.rankshift.sync()
        self.reply['blocks'] = [dict(key='note', type='text', title='Note', rows=[['Something else']], sources=[self.app.store.events(['rankshift'])[0]['id']])]
        page = self.page(self.create())
        self.assertEqual([b['type'] for b in page['blocks']], ['metrics', 'line', 'table', 'table', 'table', 'text'])

    def test_a_page_first_then_connected_and_synced(self):
        node = self.create()
        page = self.page(node)
        self.assertEqual((page['name'], page['blocks'], page['wait']), ('AI visibility', [], dict(state='connect', service='rankshift', name='Rankshift')))
        self.assertNotIn('recipe', page)
        self.connect()
        self.assertEqual(self.page(node)['wait']['state'], 'reading')
        self.app.living_tick('')
        self.app.store.failed('rankshift', service.sources.SourceError('rankshift_network'))
        self.assertEqual(self.page(node)['wait']['state'], 'stuck')
        self.assertEqual(self.asked, [])  # nothing to write about yet: no model call
        self.rankshift.sync()
        self.assertEqual(self.page(node)['wait']['state'], 'reading')
        self.app.living_tick('')  # at once, not after ten quiet minutes
        self.assert_numbers(self.page(node))
        self.app.living_tick('')
        self.assertEqual(len(self.asked), 1)

    def test_messages_wait_for_the_first_read_of_the_better_source(self):
        self.rows('work', 'gmail.message', [('AI visibility report', 'It went up')])
        self.connect()
        self.assertEqual(self.page(self.create())['wait']['state'], 'reading')
        self.assertEqual(self.asked, [])

    def test_no_source_at_all(self):
        self.looked = dict(title='Garden', terms=['landscape'], services=[])
        node = self.create('Compare the landscape quotes')
        self.assertEqual(self.page(node)['wait'], dict(state='nothing', service=None, name=None))
        self.assertEqual(self.asked, [])
        # and with messages that hold no answer: the model says so, and no page about it is made
        self.rows('work', 'gmail.message', [('Landscape', 'Lovely painting')])
        self.reply = dict(missing=True)
        self.assertEqual(self.page(self.create('Compare the landscape quotes'))['wait']['state'], 'nothing')
        self.reply = dict(title='Garden', blocks=[dict(key='q', type='text', title='Quotes', rows=[['Oak: $10']], sources=[10])])
        self.app.living_tick('')
        self.clock.move(minutes=11)
        self.app.living_tick('')
        self.assertEqual(self.page(node)['blocks'][0]['rows'], [['Oak: $10']])

    def test_payments_from_stripe_come_before_messages(self):
        self.app.config['accounts'].append(dict(id='billing', service='stripe', boundary='work:Example'))
        self.rows('billing', 'stripe.event', [('Payment failed: Oak', '$120.00'), ('Payment failed: Fern', '$40.00')])
        self.clock.move(minutes=5)
        self.rows('work', 'gmail.message', [(f'Payment question {i}', 'Can we talk?') for i in range(20)])
        self.looked = dict(title='Failed payments', terms=['payment'], services=['stripe'])
        self.reply = dict(title='Failed payments', blocks=[dict(key='p', type='table', title='Failed', columns=['Customer', 'Amount'],
                                                                rows=[['Oak', '$120.00'], ['Fern', '$40.00']], sources=[10, 11])])
        page = self.page(self.create('Which payments failed?'))
        self.assertEqual([m['kind'] for m in self.asked[0]['messages'][:3]], ['stripe.event', 'stripe.event', 'gmail.message'])
        self.assertEqual({s['kind'] for s in page['sources'].values()}, {'stripe.event'})

    def old_page(self, sources):
        """A page as it was made before: no services in its recipe, a block that says it has nothing."""
        block = dict(key='context', type='text', title='Available evidence', rows=[['The dashboard was visited.']], sources=sources)
        with self.app.store.connect() as db:
            return living_watch.note_pages.save_living(db, None, dict(title='Old', blocks=[block]),
                                                       dict(request='How visible are we in AI answers?', terms=['Rankshift'], sources=sources, seen='x'), timeutil.now())

    def test_a_page_about_visited_pages_is_made_anew_once(self):
        node = self.old_page([1])
        self.connect()
        self.rankshift.sync()
        self.app.living_tick('')
        self.assert_numbers(self.page(node))
        self.app.living_tick('')
        self.assertEqual(len(self.asked), 1)
        self.assertEqual(self.asked[0]['previous'], [])

    def test_an_old_page_without_its_source_says_what_to_connect(self):
        node = self.old_page([1])
        self.app.living_tick('')
        page = self.page(node)
        self.assertEqual((page['blocks'], page['wait']['state']), ([], 'connect'))

    def test_an_old_page_from_messages_stays_as_it_was(self):
        self.rows('work', 'gmail.message', [('Quote', 'Oak: $10')])
        self.looked = dict(title='Garden', terms=['quote'], services=[])
        node = self.old_page([10])
        self.app.living_tick('')
        self.clock.move(minutes=11)
        self.app.living_tick('')
        self.assertEqual(self.asked, [])
        self.assertEqual(self.page(node)['blocks'][0]['title'], 'Available evidence')


class Figures(unittest.TestCase):
    def test_reads_what_the_services_write(self):
        row = dict(id=5, account_id='trakkr', kind='trakkr.trend', occurred_at='2026-11-15', body=TREND, metadata={'brand': 'Us', 'from': '2026-10-17'})
        day = dict(row, id=4, kind='trakkr.day', metadata={'brand': 'Us'},
                   body='Visibility score: 42.3 of 100\nPresence: 31.0% of AI answers mention it\nMentions: 1,120 across 5 AI models\nA line without numbers: here')
        now, trend, rivals, cited, models = page_figures.read([row, day]).values()
        self.assertEqual(now['rows'], [['Visibility score', '42.3'], ['Presence', '31.0%'], ['Mentions', '1,120']])
        self.assertEqual(now['sources'], [4])
        self.assertEqual((trend['title'], trend['rows'][0]), ('Visibility score by day', ['2026-11-13', '40.0']))
        self.assertEqual(models['rows'][0], ['ChatGPT', '50.0'])
        self.assertEqual(rivals['rows'], [['Rival, Inc', '61.0'], ['Us', '41.3'], ['Rival Two', '20.4']])
        self.assertEqual((cited['columns'], cited['rows'][0]), (['Name', 'Citations'], ['example.org', '1,246']))

    def test_how_the_numbers_moved(self):
        def day(n, body):
            return dict(id=n, account_id='rankshift', kind='rankshift.day', occurred_at=f'2026-11-{n:02}T00:00:00+00:00', body=body, metadata={'brand': 'Us'})
        trend = dict(day(15, 'Visibility by day: 2026-10-17 23.9%, 2026-11-15 12.4%\nAverage visibility: 16.5%'), id=99, kind='rankshift.trend', metadata={'brand': 'Us', 'from': '2026-10-17'})
        new = day(15, 'Visibility: 12.4%\nShare of voice: 3.1%\nCitation rate: 6.2%\nMentions: 40')
        old = [day(9, 'Share of voice: 2.7%\nCitation rate: 6.2%'), day(14, 'Mentions: 90')]
        now = page_figures.read([trend, new], [new, *old])['f1']
        # its series first, else its oldest day; a single day back says nothing
        self.assertEqual(now['moved'], [[-12, 30], [0.4, 7], [0, 7], None])

    def test_every_service_with_numbers_can_be_offered(self):
        self.assertEqual(page_figures.SERVICES, tuple(s for s in services.SERVICES if any(r['service'] == s and r['figures'] for r in kinds.KINDS.values())))
        self.assertNotIn('rankshift', living_watch.offered({}))
        self.assertEqual(living_watch.offered(dict(ai_visibility=True))['rankshift'], 'Read AI visibility')


if __name__ == '__main__':
    unittest.main()
