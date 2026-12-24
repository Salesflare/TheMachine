"""The numbers on a page (machine/knowledge/page_figures.py): a connected service's own, read each time the page is shown. The real Rankshift and
Trakkr readers against their made-up services, and a real sealed store; the model is made up."""
import json
import tempfile
import unittest
from pathlib import Path

from machine.knowledge import living_pages
import machine.main as main
from machine.knowledge import note_pages
from machine.knowledge import page_figures
from machine.knowledge import page_shape
import timeutil
from connectors import rankshift, trakkr
from machine.experiments import questions
from machine import kinds, services
from pinned import pinned
from machine.sources import reading as sources
import test_connector_rankshift as service
import test_connector_trakkr as second

RANKSHIFT = dict(rankshift.SETUP['account'], boundary='work:Example')
OWN = 'rankshift/Example Tools/'
PAGE = [dict(op='rename', title='AI visibility'), dict(op='add', type='numbers', metrics=[OWN + 'visibility', OWN + 'share_of_voice', OWN + 'citation_rate']),
        dict(op='add', type='chart', metric=OWN + 'visibility', **{'with': ['Rival One']}), dict(op='add', type='table', table=OWN + 'brands'),
        dict(op='add', type='table', table=OWN + 'sources')]


class Numbers(unittest.TestCase):
    def setUp(self):
        folder = tempfile.TemporaryDirectory()
        self.addCleanup(folder.cleanup)
        self.clock = self.enterContext(pinned(service.NOW))
        app = self.app = object.__new__(main.App)
        app.config = dict(living_pages=True, ai_visibility=True, bootstrap_days=7, accounts=[dict(id='work', service='gmail', boundary='work:Example')])
        app.store = main.Store(Path(folder.name) / 'test.sqlite')
        app.store.accounts = app.config['accounts']
        app.background_pause = lambda **kw: False
        app.routine_trigger_model = self.answer
        self.reply, self.asked = dict(ops=PAGE), []

    def rankshift(self):
        fake = service.RankshiftTests()
        fake.setUp()
        self.addCleanup(fake.doCleanups)
        fake.store = self.app.store
        return fake

    def answer(self, prompt):
        self.asked.append(prompt)
        return json.dumps(self.reply)

    def connect(self, account=RANKSHIFT):
        self.app.config['accounts'].append(account)

    def act(self, op, **args):
        return self.app.living_action('living_page', dict(args, op=op), True)

    def assert_numbers(self, page):
        numbers, chart, brands, cited = page['blocks']
        self.assertEqual([(x['name'], x['value'], x['rank']) for x in numbers['tiles']],
                         [('AI visibility', 12.4, [2, 3]), ('Share of voice', 3.1, None), ('Citation rate', 6.2, None)])
        self.assertEqual((len(chart['days_shown']), chart['days_shown'][-1], [s['name'] for s in chart['series']]), (30, '2026-11-15', ['Example Tools', 'Rival One']))
        self.assertEqual((chart['change'], chart['starts'], chart['others']), ([12.4, 12.4, 30], None, ['Rival One', 'Rival Two']))
        self.assertEqual([r[:2] for r in brands['rows']], [['Rival One', '30.0%'], ['Example Tools', '12.4%'], ['Rival Two', '5.0%']])
        self.assertEqual((cited['columns'], cited['rows']), (['Site', 'Answers citing it, last 30 days'], [['example.org', '24'], ['reviews.example', '9']]))
        self.assertEqual([(s['name'], s['state']) for s in page['services']], [('Rankshift', 'ok')])

    def test_connect_sync_then_a_page_and_a_longer_period(self):
        self.connect()
        self.rankshift().sync(self.app.config)
        node = self.act('new')['id']
        self.assertEqual(self.act('read', id=node)['starts'], ['AI visibility against Rival One, last 30 days'])
        page = self.act('shape', id=node, say='How visible are we in AI answers?')['page']
        self.assert_numbers(page)
        chart = self.act('shape', id=node, ops=[dict(op='period', days=365)])['page']['blocks'][1]
        self.assertEqual((len(chart['days_shown']), chart['starts']), (365, None))
        self.assertEqual(len(self.asked), 1)  # shown again and changed by hand: no model

    def test_a_page_first_then_connected_and_synced(self):
        node = self.act('new')['id']
        self.reply = dict(cannot=dict(why='connect', what='rankshift'))
        got = self.act('shape', id=node, say='How visible are we in AI answers?')
        self.assertEqual(got['page']['wants'], dict(say='How visible are we in AI answers?', why='connect', service='rankshift', name='Rankshift'))
        self.assertEqual(self.act('list')['items'][0]['name'], 'How visible are we in AI answers?')
        self.app.living_tick('')
        self.connect()
        self.app.living_tick('')
        self.assertEqual(self.act('read', id=node)['page']['wants']['why'], 'reading')
        self.assertEqual(len(self.asked), 1)  # nothing to do yet: no model
        self.rankshift().sync(self.app.config)
        self.reply = dict(ops=PAGE)
        self.app.living_tick('')
        self.assert_numbers(self.act('read', id=node)['page'])
        self.app.living_tick('')
        self.assertEqual(len(self.asked), 2)

    def test_disconnected_the_blocks_go_and_come_back_and_a_refused_key_says_so(self):
        self.connect()
        self.rankshift().sync(self.app.config)
        node = self.act('new')['id']
        self.act('shape', id=node, ops=[*PAGE, dict(op='add', type='text', text='Mine')])
        self.app.store.failed('rankshift', sources.SourceError('rankshift_key_rejected', 401))
        [found] = self.act('read', id=node)['page']['services']
        self.assertEqual((found['state'], found['since'][:10]), ('off', '2026-11-16'))
        self.app.config['accounts'].pop()
        page = self.act('read', id=node)['page']
        self.assertEqual(([b['type'] for b in page['blocks']], page['gone']), (['text'], [dict(id='rankshift', name='Rankshift')]))
        self.connect()
        self.assertEqual(len(self.act('read', id=node)['page']['blocks']), 5)

    def test_an_old_page_shows_the_live_numbers_not_the_typed_ones(self):
        self.connect()
        self.rankshift().sync(self.app.config)
        [trend] = [r['id'] for r in self.app.store.events(['rankshift']) if r['kind'] == 'rankshift.trend']
        old = [('metrics', [['Visibility', '99%']]), ('line', [['2026-11-14', '99'], ['2026-11-15', '1']]), ('table', [['Rival One', '1%'], ['Rival Two', '2%']]),
               ('table', [['example.org', '1'], ['reviews.example', '2']]), ('text', [['Rankshift shows...']])]
        with self.app.store.connect() as db:
            number = db.execute("INSERT INTO note_pages(kind,title,area,by,data,created_at,updated_at) VALUES('living','Ours','personal','owner',?,?,?)",
                                (json.dumps(dict(request='x', services=['rankshift'])), timeutil.now(), timeutil.now())).lastrowid
            for i, (kind, rows) in enumerate(old):
                db.execute("INSERT INTO note_page_lines(note_id,key,pos,item,text,owner_text,data,by,created_at,updated_at) VALUES(?,?,?,?,?,?,?,'machine',?,?)",
                           (number, str(i), i, kind, 'T', 'T' if i == 1 else None, json.dumps(dict(key=str(i), type=kind, title='T', rows=rows, sources=[trend],
                                                                                                columns=['A', 'B'] if kind == 'table' else [])), timeutil.now(), timeutil.now()))
        node = note_pages.node_id(number)
        self.act('shape', id=node, ops=[dict(op='set', key='b2', **{'with': ['Rival One']})])
        self.assert_numbers(self.act('read', id=node)['page'])
        self.assertEqual(self.asked, [])

    def test_both_services_and_their_older_days(self):
        fake = second.TrakkrTests()
        fake.setUp()
        self.addCleanup(fake.doCleanups)
        ask, days = fake.answer, []

        def answer(path, query):
            if path == 'get-competitor-data':
                days.append(query['days'])
                query = dict(query, days='30')
            return ask(path, query)
        fake.answer = answer
        self.connect(dict(trakkr.SETUP['account'], boundary='work:Example'))
        for _ in range(2):
            trakkr.sync(self.app.store, self.app.config, second.ACCOUNT, fake.helpers)
        self.assertEqual(days, ['30', '90', '30'])  # the older days once
        with self.app.store.connect() as db:
            data, _ = living_pages.sources(self.app, db)
        [found] = data['services'].values()
        self.assertEqual(found['metrics']['trakkr/Example Tools/average_rank']['good'], 'down')
        self.assertEqual((found['name'], found['last']), ('Trakkr', '2026-11-15'))
        self.assertGreater(len(found['metrics']['trakkr/Example Tools/visibility_score']['series']['Example Tools']), 300)
        self.assertEqual(found['tables']['trakkr/Example Tools/models']['rows'](30), [['Perplexity', '51.5'], ['ChatGPT', '38']])

        # The questions it asks, kept while experiments are on: the ones that name the brand least first
        table, brand = 'trakkr/Example Tools/questions', 'Example Tools'
        self.assertNotIn(table, found['tables'])
        account = self.app.config['accounts'][-1]['id']
        with self.app.store.connect() as db:
            questions.keep(db, account, brand, [dict(id='1', text='Best tool?', rivals=['Rival One', 'Rival Two']), dict(id='2', text='Which one is cheap?'), dict(id='3', text='Not measured yet')],
                           [('1', '2026-11-14', .2, 10), ('1', '2026-11-13', .4, 10), ('1', '2026-09-01', 1, 10), ('2', '2026-11-14', 0, 10)])
            self.app.config['goal_experiments'] = True
            data, _ = living_pages.sources(self.app, db)
            rows = data['services']['trakkr/Example Tools']['tables'][table]['rows'](30)
        self.assertEqual(rows, [['Which one is cheap?', '0.0%', ''], ['Best tool?', '30.0%', 'Rival One, Rival Two']])
        self.assertIn('Which one is cheap? 0.0%', page_shape.outline(dict(title='', days=30, blocks=[]), dict(data, records={}, not_connected={})))

    def test_records_of_stripe_come_before_messages(self):
        self.connect(dict(id='billing', service='stripe', boundary='work:Example'))
        for i, (account, kind, title) in enumerate([('billing', 'stripe.event', 'Payment failed: Oak'), *[('work', 'gmail.message', f'Payment question {i}') for i in range(20)]]):
            self.app.store.commit_page(account, {}, [dict(account_id=account, source_id=str(i), kind=kind, deleted=False, reviewed=True, occurred_at=self.clock.at.isoformat(),
                                                          title=title, body='$120.00', metadata={})])
        messages, _ = living_pages.evidence(self.app, dict(find='payments', terms=['payment'], **{'from': ['stripe']}))
        self.assertEqual([m['kind'] for m in messages[:2]], ['stripe.event', 'gmail.message'])


class Lines(unittest.TestCase):
    def test_reads_what_the_services_write(self):
        found = page_figures.lines('Visibility score: 42.3 of 100\nPresence: 31.0% of AI answers mention it\nMentions: 1,120 across 5 AI models\n'
                                   'A line without numbers: here\nCompetitors: Rival, Inc 61.0, Rival Two 20.4\nMost cited sources: example.org (1,246 citations), reviews.example (9 citations)')
        self.assertEqual(found, [('Visibility score', [(None, 42.3, '')], ''), ('Presence', [(None, 31.0, '%')], ''), ('Mentions', [(None, 1120.0, '')], ''),
                                 ('Competitors', [('Rival, Inc', 61.0, ''), ('Rival Two', 20.4, '')], ''),
                                 ('Most cited sources', [('example.org', 1246.0, ''), ('reviews.example', 9.0, '')], 'citations')])

    def test_every_service_with_numbers_of_its_own_can_be_on_a_page(self):
        self.assertEqual(page_figures.SERVICES, tuple(s for s in services.SERVICES if any(r['service'] == s and r['figures'] for r in kinds.KINDS.values())))
        self.assertEqual(set(page_figures.RECORDS), {'stripe', 'salesforce'})


if __name__ == '__main__':
    unittest.main()
