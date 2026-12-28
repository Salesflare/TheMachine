"""The numbers on a page (machine/knowledge/page_figures.py): a connected service's own, read each time the page is shown. The real Rankshift and
Trakkr readers against their made-up services, and a real sealed store; the model is made up."""
import datetime as dt
import json
import tempfile
import unittest
from pathlib import Path

from machine.knowledge import living_pages
import machine.main as main
from machine.knowledge import note_pages
from machine.knowledge import page_figures
from machine.knowledge import page_fill
from machine.knowledge import page_shape
import timeutil
from connectors import rankshift, search_console, trakkr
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
        app.config = dict(living_pages=True, bootstrap_days=7, accounts=[dict(id='work', service='gmail', boundary='work:Example')])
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
        if prompt.startswith(page_fill.WORDS[:60]):  # asked on the side, at the same time
            return '{}'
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
        self.assertEqual(brands['columns'], ['Brand', 'AI visibility, average of the period', 'Against the period before'])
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

    def test_what_is_said_when_nothing_changes(self):
        self.connect()
        self.connect(dict(trakkr.SETUP['account'], boundary='work:Example'))
        self.rankshift().sync(self.app.config)
        fake = second.TrakkrTests()
        fake.setUp()
        self.addCleanup(fake.doCleanups)
        ask = fake.answer
        fake.answer = lambda path, query: ask(path, dict(query, days='30') if path == 'get-competitor-data' else query)
        trakkr.sync(self.app.store, self.app.config, second.ACCOUNT, fake.helpers)
        other, node = 'trakkr/Example Tools/', self.act('new')['id']
        self.act('shape', id=node, ops=[*PAGE, dict(op='add', type='table', table=OWN + 'models')])
        table = dict(why='compare', has=['Brands in AI answers', 'By AI model'])
        cannot = lambda kind, what='': dict(cannot=dict(why=kind, what=what))
        for request, reply, said in [
                # the page has it already: only then is that said, with the name of what shows it
                ('compare the AI models with the period before', cannot('same', 'b5'), dict(why='same', what='By AI model')),
                ('Vergelijk de merken met de vorige periode', cannot('compare', OWN + 'brands'), dict(why='same', what='Brands in AI answers')),
                ('last 30 days', dict(ops=[dict(op='period', days=30)]), dict(why='same', what='')),
                ('compare the chart with Rival One', dict(ops=[dict(op='set', key='b2', **{'with': ['Rival One']})]), dict(why='same', what='AI visibility')),
                # a page has no way to
                ('make it a pie chart', cannot('page', 'pie chart'), dict(why='page', what='pie chart')),
                ('Mach die Linie rot', cannot('page', 'Linie rot'), dict(why='page', what='Linie rot')),
                ('prévois les trois prochains mois', cannot('page', 'a forecast'), dict(why='page', what='')),  # not the owner's words: left out
                ('show it per hour', cannot('page', 'per hour'), dict(why='page', what='per hour')),
                ('このページをPDFで共有して', cannot('page', 'PDFで共有'), dict(why='page', what='PDFで共有')),
                ('compare the chart with the 30 days before', cannot('compare', OWN + 'visibility'), table),
                ('and Trakkr per AI model against last month', cannot('compare', other + 'models'), dict(why='compare', name='Trakkr', what='By AI model')),
                # what is missing, by name
                ('how many people visited our site', cannot('data', 'people visited our site'), dict(why='data', what='people visited our site')),
                ('nos ventes par pays', cannot('data', 'ventes par pays.'), dict(why='data', what='ventes par pays')),
                ('compare with Acme', cannot('brand', 'Acme'), dict(why='brand', what='Acme', name='Rankshift', has='Rival One, Rival Two')),
                # the model is wrong or silent: nothing is claimed
                ('add the colors', cannot('same', 'b9'), dict(why='unsaid')),
                ('hm', [dict(ops=[]), dict(ops=[])], dict(why='unsaid')),
                ('add Zebra to the chart', dict(ops=[dict(op='set', key='b2', **{'with': ['Rival One', 'Zebra']})]), dict(why='unsaid'))]:
            with self.subTest(request=request):
                replies = reply if isinstance(reply, list) else [reply]
                self.app.routine_trigger_model = lambda prompt, left=iter(replies): '{}' if prompt.startswith(page_fill.WORDS[:60]) else json.dumps(next(left))
                got = self.act('shape', id=node, say=request)
                self.assertEqual((got['done'], got['cannot']), ([], said))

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

    def test_a_name_with_numbers_commas_and_brackets_of_its_own(self):
        names = ['Oak 365', '365 Oak', 'Rule 1, Inc', 'Oak 2.0', 'Oak (UK)', 'Oak - 24', 'Top 10, 20 Ltd', 'Fern 100%', '4.5']
        values = [.9 - i / 20 for i in range(len(names))]
        for percent in (rankshift.percent, lambda v: trakkr.score(100 * v), lambda v: trakkr.share(100 * v)):
            for label in ('Competitors', 'By AI model'):
                [(_, found, _)] = page_figures.lines(f'{label}: ' + ', '.join(f'{n} {percent(v)}' for n, v in zip(names, values)))
                self.assertEqual([(n, round(v, 1)) for n, v, _ in found], [(n, round(100 * v, 1)) for n, v in zip(names, values)])
        for one in names:  # also when it is the only one
            self.assertEqual(page_figures.lines(f'Competitors: {one} 45.0%'), [('Competitors', [(one, 45.0, '%')], '')])
        self.assertEqual(page_figures.lines('Most cited sources: oak365.example (1,246 answers), a 24, b (x).example (9 answers)')[0][1],
                         [('oak365.example', 1246.0, ''), ('a 24, b (x).example', 9.0, '')])
        searches = search_console.best([('crm 2026', 12, 340, 3.1), ('top 10, best 5', 1200, 34000, 1), ('oak (uk) 24', 1, 2, 9.5)])
        self.assertEqual(page_figures.lines('Top searches: ' + searches)[0][1], [('crm 2026', 12.0, ''), ('top 10, best 5', 1200.0, ''), ('oak (uk) 24', 1.0, '')])

    def test_a_share_above_the_whole_is_left_out(self):
        self.assertEqual(page_figures.lines('Visibility: 365.0% (mentioned in 14 of 4 AI answers)\nVisibility score: 142.3 of 100\nMentions: 1,120 across 5 AI models\nCompetitors: Oak 365.0%, Fern 9.0%'),
                         [('Mentions', [(None, 1120.0, '')], ''), ('Competitors', [('Fern', 9.0, '%')], '')])

    def days(self, *rows):
        """What there is of one brand: rows of (days ago, body)."""
        made = [dict(occurred_at=(dt.date(2026, 11, 15) - dt.timedelta(days=ago)).isoformat() + 'T00:00:00+00:00', body=body, metadata={}) for ago, body in sorted(rows, reverse=True)]
        found = page_figures.brand_source('rankshift', {}, 'Lumen', made, False)
        return dict(services={'rankshift/Lumen': dict(found, state='ok', updated=None, since=None)}, records={}, reading={}, not_connected={}, same=set())

    def test_brands_and_models_against_the_period_before(self):
        data = self.days(*[(ago, f'Visibility: {20 if ago < 30 else 10}.0%\nBy AI model: GPT 5 {30 if ago < 30 else 40}.0%, Claude 8.0%' + (', Newcomer 2.0%' if ago < 5 else '')
                                 + f'\nCompetitors: Oak 365 {45 if ago % 2 else 47}.0%') for ago in range(60)])
        page = dict(id='note:1', title='', days=30, blocks=[dict(key='b1', type='table', table='rankshift/Lumen/models'), dict(key='b2', type='table', table='rankshift/Lumen/brands'),
                                                            dict(key='b3', type='chart', metric='rankshift/Lumen/visibility', **{'with': ['Oak'], 'as': 'line'})])
        models, brands, chart = page_shape.view(page, data)['blocks']
        self.assertEqual(models['columns'], ['AI model', 'AI visibility, average of the period', 'Against the period before'])
        self.assertEqual(models['rows'], [['GPT 5', '30.0%', [40.0, 30.0, 30, '%', 'up']], ['Claude', '8.0%', [8.0, 8.0, 30, '%', 'up']], ['Newcomer', '2.0%', 'Too few days to compare']])
        self.assertEqual(brands['rows'], [['Oak 365', '46.0%', [46.0, 46.0, 30, '%', '']], ['Lumen', '20.0%', [10.0, 20.0, 30, '%', 'up']]])
        self.assertEqual((chart['with'], [s['name'] for s in chart['series']]), (['Oak 365'], ['Lumen', 'Oak 365']))  # kept when the name was cut off
        self.assertTrue(page_shape.view(page, data)['timed'])
        week = page_shape.view(dict(page, days=45), data)['blocks'][0]['rows']
        self.assertEqual([r[2] for r in week], ['Too few days to compare'] * 3)  # 60 days hold no 45 before 45
        self.assertIn('GPT 5 30.0% (-10.0)', page_shape.outline(dict(page, blocks=[]), data))

    def test_every_service_with_numbers_of_its_own_can_be_on_a_page(self):
        self.assertEqual(page_figures.SERVICES, tuple(s for s in services.SERVICES if any(r['service'] == s and r['figures'] for r in kinds.KINDS.values())))
        self.assertEqual(set(page_figures.RECORDS), {'stripe', 'salesforce'})


if __name__ == '__main__':
    unittest.main()
