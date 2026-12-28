"""What has to be found for a page (machine/knowledge/page_work.py), through our own engine with a scripted model: kept over a
restart, stopped, told more, and never a number its messages don't have. All data is made up."""
import json
import logging
import os
import sys
import threading
import time
import unittest
from pathlib import Path
from unittest.mock import patch

sys.path[:0] = [str(Path(__file__).resolve().parent.parent), str(Path(__file__).resolve().parent)]

import test_own_loop
import timeutil
from machine import actions, main
from machine.engine import kinds
from machine.engine.tools import policy
from machine.knowledge import living_pages, page_fill, page_shape, page_work
from machine.store import steering
from test_own_loop import FakeModel, calls, says

ASK = dict(ops=[dict(op='rename', title='Garden'), dict(op='add', type='table', title='Garden quotes', find='what the garden architects ask', terms=['quote'])])
TWO = dict(ops=[*ASK['ops'], dict(op='add', type='table', title='Complaints', find='customers who complained', terms=['unhappy'])])


def saves(n=1, block='b1', **args):
    return {'type': 'function_call', 'id': f'fs_{n}', 'call_id': f'save_{n}', 'name': 'page_save', 'arguments': json.dumps(dict(block=block, **args)), 'status': 'completed'}


def rows(*given, columns=('Firm', 'Price')):
    return dict(columns=list(columns), rows=[dict(cells=list(cells), **{'from': ids}) for cells, ids in given])


OAK = rows((['Oak', '$3,200'], [1]))

LOOKED = [calls('filter_messages', n, account_ids=['all'], words=words, limit=5) for n, words in ((90, 'complaint'), (91, 'refund'))]  # it says nothing was found only after that


class Work(test_own_loop.Base):
    def machine(self, fake, **config):
        given = self.app(fake, **config).config
        self.path = self.folder / 'events.sqlite'
        app = self.made = object.__new__(main.App)
        app.store = main.Store(self.path)
        app.config = {**given, 'living_pages': True, 'timezone': 'Europe/Brussels', 'openclaw_state': str(self.folder / 'none.sqlite'), 'database': str(self.path), 'engine': self.program,
                      'accounts': [dict(id='work', service='gmail', boundary='work:Example'), dict(id='browser', service='browser', transport='extension', boundary='personal:browser')]}
        app.store.accounts = app.config['accounts']
        app.background_pause = lambda **kw: self.held
        self.held, self.told, self.reply = None, [], ASK
        app.page_ready = self.told.append
        app.routine_spawn = lambda target, key: target(key)
        self.belong = []
        app.routine_trigger_model = lambda prompt: json.dumps(dict(more=self.belong) if prompt.startswith(page_shape.BELONG[:40]) else self.reply)
        self.addCleanup(lambda: app.own_loop() and app.own_loop().engine.close())
        self.mail(1, 'Quote from Oak', 'Our price is $3,200')
        return app

    def mail(self, i, title, body, account='work', kind='gmail.message'):
        self.made.store.commit_page(account, {}, [dict(account_id=account, source_id=f'{kind}{i}', kind=kind, deleted=False, reviewed=True, occurred_at=timeutil.now(), title=title, body=body,
                                                       metadata={'thread_id': str(i)})])

    def act(self, op, **args):
        return self.made.living_action('living_page', dict(args, op=op), True)

    def ask(self, say='compare the garden quotes', node=None):
        node = node or self.act('new')['id']
        return node, self.act('shape', id=node, say=say)['page']

    def until(self, node, ready):
        for _ in range(500):
            page_work.go(self.made)
            page = self.act('read', id=node)['page']
            if ready(page):
                return page
            time.sleep(0.02)
        self.fail(f'still {page["work"]} {page["blocks"]}')

    def ended(self, node):
        return self.until(node, lambda p: not p['work'] or p['work']['state'] == 'part')

    def test_the_page_shows_its_plan_at_once_and_fills(self):
        gate = threading.Event()

        def model(handler, body):
            gate.wait(5)
            return [saves(**OAK)]
        fake = FakeModel(model)
        self.machine(fake)
        node, page = self.ask()
        self.assertEqual((page['title'], page['blocks'][0]['name'], page['blocks'][0]['wait'], page['work']['state']), ('Garden', 'Garden quotes', True, 'running'))
        self.assertTrue(self.act('list')['items'][0]['making'])
        gate.set()
        page = self.ended(node)
        self.assertEqual((page['work'], page['blocks'][0]['rows'], page['blocks'][0]['columns']), (None, [['Oak', '$3,200']], ['Firm', 'Price']))
        self.assertEqual([m['title'] for m in page['messages']], ['Quote from Oak'])
        self.assertEqual(len(fake.asked), 1)  # what plain code found was enough, and nobody has to hear "saved"
        self.assertIn('Our price is $3,200', json.dumps(fake.asked[0]['input'], ensure_ascii=False))
        self.assertEqual({t['name'] for t in fake.asked[0]['tools']}, {'assistant_signals', 'page_save'})
        self.assertNotIn('making', self.act('list')['items'][0])

    def test_a_number_its_messages_do_not_have_is_left_out(self):
        fake = FakeModel([saves(1, **rows((['Oak', '$3,200'], [1]), (['Fern', '$4,100'], [1]), (['Elm', '$3,200'], [77])))], [saves(2, **OAK)])
        self.machine(fake)
        page = self.ended(self.ask()[0])
        self.assertEqual(page['blocks'][0]['rows'], [['Oak', '$3,200']])
        said = json.dumps(fake.asked[1]['input'], ensure_ascii=False)
        self.assertIn('4,100 isn’t in the messages', said)
        self.assertIn('from: the ids', said)

    def test_it_only_reads(self):
        """Whatever it asks for, the gate says no: nothing written, sent, opened or run."""
        tries = [calls('suggest', 1, title='x', body='x', event_ids=[]), calls('graph', 2, op='rename'), calls('prepare', 3, send_now=True),
                 *({**saves(n), 'name': name, 'arguments': '{"command":"ls","path":"/tmp/x","content":"x","url":"https://example.com","action":"open"}'}
                   for n, name in enumerate(('exec', 'write', 'browser', 'web_fetch', 'read'), 4))]
        fake = FakeModel(tries, [saves(20, **OAK)])
        self.machine(fake)
        self.ended(self.ask()[0])
        back = [i['output'] for i in fake.asked[1]['input'] if i.get('type') == 'function_call_output']
        self.assertEqual(len(back), len(tries))
        self.assertTrue(all('only reads' in b or 'There is no tool' in b for b in back), back)
        rule = policy.RULES['page']
        self.assertEqual((rule.tools, rule.looks, rule.gbrain), (frozenset(('assistant_signals', 'page_save')), False, False))
        for name in ('page_save', 'page_doing'):
            self.assertNotIn(name, {*actions.DASHBOARD_ACTIONS, *actions.OWNER_ACTIONS, *actions.AGENT_ACTIONS})
        with self.assertRaisesRegex(ValueError, 'over'):  # and no other run, chat or program can fill a page
            self.made.action('page_save', dict(block='b1', **OAK, _page_run='x'))

    def test_never_from_a_visited_page_or_one_kept_private(self):
        def model(handler, body):
            return [calls('events', 1, account_ids=['all'], query='quote'), calls('events', 2, account_ids=['all'], event_ids=[1, 2, 3])]
        fake = FakeModel(model, [saves(3, **rows((['Fern', '$9,000'], [2]))), saves(4, block='b1', **OAK)])
        app = self.machine(fake)
        self.mail(2, 'Quote private', 'We ask $9,000')
        self.mail(3, 'Quote visited', 'secret page', account='browser', kind='browser.visit')
        real = page_work.event_store.message_check
        with patch.object(page_work.event_store, 'message_check', lambda *a, **k: (lambda check: lambda row: 'private' if row['id'] == 2 else check(row))(real(*a, **k))):
            page = self.ended(self.ask()[0])
        said = json.dumps([a['input'] for a in fake.asked], ensure_ascii=False)
        self.assertNotIn('secret page', said)
        self.assertNotIn('We ask $9,000', said)
        self.assertEqual(page['blocks'][0]['rows'], [['Oak', '$3,200']])
        self.assertTrue(app.own_loop())

    def test_a_message_that_should_have_had_a_row_is_told_once_and_then_counted(self):
        both = rows((['Oak', '$3,200'], [1]), (['Elm', '$2,900'], [2]))
        for second, counted in ((saves(2, **both), 0), (says('Done.'), 1)):
            with self.subTest(counted=counted):
                fake = FakeModel([saves(1, **OAK)], [second], [says('Done.')])
                self.machine(fake)
                self.mail(2, 'Quote from Elm', 'Our price is $2,900')
                self.belong = [2]
                block = self.ended(self.ask()[0])['blocks'][0]
                self.assertEqual((len(block['rows']), block['beside']), (2 - counted, counted))
                self.assertIn('not_in_a_row', json.dumps(fake.asked[1]['input'], ensure_ascii=False))

    def test_part_of_it_missing_is_said_and_kept(self):
        self.machine(FakeModel([saves(1, **OAK, missing='the first plan'), *LOOKED, saves(2, block='b2', missing='customers who complained')]))
        self.reply = TWO
        page = self.ended(self.ask()[0])
        self.assertIsNone(page['work'])
        self.assertEqual([(len(b['rows']), b['missing']) for b in page['blocks']], [(1, ''), (0, 'Complaints')])  # what they never asked for is no news

    def test_a_row_goes_with_its_messages(self):
        fake = FakeModel([saves(1, **rows((['Oak', '$3,200'], [1]), (['Fern', '$4,100'], [2])))])
        self.machine(fake)
        self.mail(2, 'Quote from Fern', 'We ask $4,100')
        node, _ = self.ask()
        self.assertEqual(len(self.ended(node)['blocks'][0]['rows']), 2)
        with self.made.store.connect() as db:
            db.execute('UPDATE events SET deleted=1 WHERE id=2')
        self.assertEqual(self.act('read', id=node)['page']['blocks'][0]['rows'], [['Oak', '$3,200']])

    def test_stopped_keeps_what_is_filled_and_goes_on_from_there(self):
        gate = threading.Event()
        self.addCleanup(gate.set)

        def second(handler, body):
            gate.wait(5)
        fake = FakeModel([saves(1, **OAK)], second)
        self.machine(fake)
        self.reply = TWO
        node, _ = self.ask()
        self.until(node, lambda p: p['blocks'][0]['rows'])
        page = self.act('stop', id=node)['page']
        self.assertEqual((page['work']['state'], page['work']['why'], bool(page['blocks'][1]['wait'])), ('part', 'stopped', True))
        gate.set()
        self.mail(5, 'Unhappy', 'I am unhappy with invoice 12')
        fake.script[:] = [[saves(2, block='b2', **rows((['Invoice 12', 'unhappy'], [2]), columns=('What', 'Mood')))]]
        self.act('go', id=node)
        page = self.ended(node)
        self.assertEqual((page['work'], [len(b['rows']) for b in page['blocks']]), (None, [1, 1]))
        told = fake.asked[-1]['input'][0]['content']
        self.assertNotIn('"block": "b1"', json.dumps(told).replace('\\', ''))  # only what still waits

    def test_stopped_while_it_was_getting_ready_never_starts(self):
        fake = FakeModel([saves(1, **OAK)])
        app = self.machine(fake)
        begins = page_work.start

        def start(app, page):
            page_work.stop(app, page['id'])
            return begins(app, page)
        with patch.object(page_work, 'start', start):
            node, page = self.ask()
        self.assertEqual((page['work']['state'], page['work']['why'], fake.asked), ('part', 'stopped', []))
        self.act('shape', id=node, ops=[dict(op='remove', key='b1')])
        self.assertIsNone(self.act('read', id=node)['page']['work'])  # nothing waits any more
        self.assertTrue(app.own_loop())

    def test_a_wrong_option_or_a_list_of_other_words_still_finds(self):
        def model(handler, body):
            return [calls('filter_messages', 1, account_ids=['all'], words='quote', order='relevance', channel='mail'), calls('filter_messages', 2, account_ids=['all'], words=['quote', 'offerte', 'devis']),
                    calls('events', 3, account_ids=['all'], query=['price', 'quote'], semantic=True), calls('filter_messages', 4, account_ids=['all'], words='quote offerte', sent_by='others')]
        fake = FakeModel(model, [saves(5, **OAK)])
        self.machine(fake)
        self.ended(self.ask()[0])
        back = [json.loads(i['output']) for i in fake.asked[1]['input'] if i.get('type') == 'function_call_output']
        self.assertEqual(sorted(back[0]['not_used']), ['channel', 'order'])
        for answer in back[:3]:
            self.assertIn('Our price is', json.dumps(answer))
        self.assertIn('all of these words', back[3]['note'])

    def test_the_day_a_message_was_sent_needs_only_its_id(self):
        self.assertEqual(page_work.numbers_in({'cells': ['x', {'sent': 4}, {'sent': [5]}, {'count': [6]}], 'from': [1]}), {1, 4, 6})

    def test_the_first_message_has_the_conversations_and_senders_too(self):
        fake = FakeModel([saves(1, **OAK, all=False)])
        app = self.machine(fake)
        for n, (title, body, thread, who) in enumerate((('Devis', 'Notre devis: quote 1', 't1', 'Ada <ada@one.example>'), ('Re: hills', 'Either the 14th or the 21st', 't1', 'Bo <bo@two.example>'),
                                                        ('Boeking', 'Vertrek om 11:05', 't2', 'Ada <ada@one.example>'), ('Lunch', 'Nothing of the kind', 't3', 'Cy <cy@three.example>'))):
            app.store.commit_page('work', {}, [dict(account_id='work', source_id=f'n{n}', kind='gmail.message', deleted=False, reviewed=True, occurred_at=timeutil.now(), title=title, body=body,
                                                    metadata={'thread_id': thread, 'from': who})])
        page = self.ended(self.ask()[0])
        told = json.dumps(fake.asked[0]['input'], ensure_ascii=False)
        self.assertIn('Either the 14th', told)
        self.assertIn('Vertrek om 11:05', told)
        self.assertNotIn('Nothing of the kind', told)
        self.assertTrue(page['blocks'][0]['unsure'])  # and the page says there may be more
        month = timeutil.clock(timeutil.local_tz()).strftime('%Y-%m')
        self.assertEqual(page['blocks'][0]['read'], dict(n=1, first=month, last=month, other=False))  # counted by code: the one its row rests on, not the four it was given
        self.assertNotIn('given', page['blocks'][0])

    def test_what_a_table_rests_on_is_counted_never_said_by_the_model(self):
        def model(handler, body):
            return [calls('filter_messages', 1, account_ids=['all'], words='lunch', limit=1)]
        fake = FakeModel(model, [saves(5, block='b1', missing='the quotes', all=True, read=dict(n=999))])
        app = self.machine(fake)
        for n, (when, kind) in enumerate((('2025-11-03', 'gmail.message'), ('2026-02-04', 'gmail.message'))):
            app.store.commit_page('work', {}, [dict(account_id='work', source_id=f'o{n}', kind=kind, deleted=False, reviewed=True, occurred_at=when + 'T10:00:00+00:00', title='Lunch', body='Noon', metadata={'thread_id': f'o{n}'})])
        page = self.ended(self.ask()[0])
        read = page['blocks'][0]['read']
        self.assertEqual((read['n'], read['first']), (2, '2026-02'))  # the one given, and the newest lunch it looked up: also when nothing was found
        self.assertEqual(page_work.read_of([dict(occurred_at='2026-03-01T10:00:00Z', kind='gmail.message'), dict(occurred_at='2026-12-01T10:00:00Z', kind='calendar.event')]),
                         dict(n=2, first='2026-03', last='2026-12', other=True))
        self.assertIsNone(page_work.read_of([]))

    def test_from_n_messages_counts_what_the_rows_rest_on_not_what_was_looked_at(self):
        def model(handler, body):
            return [calls('filter_messages', 1, account_ids=['all'], words='quote', limit=20)]
        counts = dict(columns=['Firm', 'Quotes'], rows=[dict(cells=['Fern', dict(count=list(range(2, 9)))], **{'from': [2]})])
        self.machine(FakeModel(model, [saves(5, **counts, all=True)]))
        for i in range(2, 11):
            self.mail(i, f'Quote {i}', 'We ask $4,100')
        block = self.ended(self.ask()[0])['blocks'][0]
        self.assertEqual((block['rows'], block['read']['n']), ([['Fern', '7']], 7))  # of ten looked at; also the ones past the few kept with a row

    def test_a_list_that_had_more_says_so_whatever_the_model_does(self):
        def model(handler, body):
            return [calls('filter_messages', 1, account_ids=['all'], words='price', limit=1)]
        fake = FakeModel(model, [saves(5, **OAK, all=True)])
        app = self.machine(fake)
        self.mail(2, 'Quote from Elm', 'Our price is $2,900')
        self.assertTrue(self.ended(self.ask()[0])['blocks'][0]['unsure'])

    def test_without_our_engine_told_more_and_stopped_while_a_table_is_read(self):
        app = self.machine(FakeModel(), own_loop=False)
        more = dict(ops=[dict(op='add', type='table', title='Dates', find='the dates they gave', terms=['quote'])])
        found, seen, node = dict(columns=['Firm', 'Price'], rows=[['Oak', '$3,200']], sources=[1]), [], self.act('new')['id']

        def model(prompt):
            if prompt.startswith((page_fill.WORDS[:60], page_fill.FILL[:60])):
                return '{}'
            if 'ASKED ' not in prompt:
                return json.dumps(more if seen else ASK)
            seen.append(1)
            if len(seen) == 1:
                page = self.act('shape', id=node, say='and the dates')['page']
                self.assertEqual((page['work']['state'], len(page['blocks'])), ('running', 2))  # it waits for no other page
            if len(seen) == 2:
                self.act('stop', id=node)
            return json.dumps(found)
        app.routine_trigger_model = model
        self.act('shape', id=node, say='compare the garden quotes')
        page = self.act('read', id=node)['page']
        self.assertEqual([b['rows'] for b in page['blocks']], [found['rows']] * 2)  # what was found as they stopped it is there
        self.assertEqual((page['work'], len(seen)), (None, 2))

    def test_looked_at_again_a_day_later_and_nothing_is_lost_when_that_fails(self):
        fake = FakeModel([saves(1, **OAK)], [says('no')], [says('no')])
        self.machine(fake)
        node, _ = self.ask()
        self.ended(node)
        self.mail(2, 'Re: Quote from Oak', 'Our price is $3,500')

        def older(page):
            page['blocks'][0]['at'] = '2020-01-01T00:00:00+00:00'
        page_work.update(self.made, node, older)
        self.made._page_seen, self.told[:] = {}, []
        self.act('read', id=node)
        self.assertNotIn('making', self.act('list')['items'][0])
        page = self.ended(node)
        self.assertEqual((page['work'], page['blocks'][0]['rows'], page['blocks'][0]['wait'], self.told), (None, [['Oak', '$3,200']], None, []))
        self.assertEqual(len(fake.asked), 3)
        self.act('read', id=node)  # looked at today
        self.assertEqual(len(fake.asked), 3)

    def test_the_engine_ends_in_the_middle_and_it_goes_on(self):
        def cut(handler, body):
            self.made.own_loop().engine.proc.kill()
            time.sleep(0.2)
        self.machine(FakeModel([calls('events', 1, account_ids=['all'], query='quote')], cut, [saves(1, **OAK)]))
        page = self.ended(self.ask()[0])
        self.assertEqual((page['work'], page['blocks'][0]['rows']), (None, [['Oak', '$3,200']]))

    def test_the_app_starts_again_and_the_page_is_still_made(self):
        gate = threading.Event()
        self.addCleanup(gate.set)
        fake = FakeModel([calls('events', 1, account_ids=['all'], query='quote')], lambda handler, body: gate.wait(5) and None, [saves(1, **OAK)])
        app = self.machine(fake)
        node, _ = self.ask()
        for _ in range(200):
            if len(fake.asked) == 2:
                break
            time.sleep(0.02)
        old = app.__dict__.pop('_own_loop')  # as a new process: it knows nothing but the database
        for run in old.runs.values():
            run.stopped = True
        page = self.ended(node)
        self.assertEqual((page['work'], page['blocks'][0]['rows']), (None, [['Oak', '$3,200']]))

    def test_said_while_it_works_goes_into_that_run(self):
        reading, gate = threading.Event(), threading.Event()
        self.addCleanup(gate.set)

        def first(handler, body):
            reading.set()
            gate.wait(5)
            return [saves(1, **OAK)]
        fake = FakeModel(first, [saves(2, **OAK), *LOOKED, saves(3, block='b2', missing='customers who complained')])
        self.machine(fake)
        with patch.object(steering, 'hears', return_value=True), patch.object(steering, 'on', return_value=True):
            node, _ = self.ask()
            reading.wait(5)
            self.reply = dict(ops=[TWO['ops'][2]])
            self.ask('and who complained', node)
            self.assertEqual(self.act('shape', id=node, ops=[dict(op='period', days=90)])['page']['days'], 90)  # needs no looking up: done at once
            gate.set()
            page = self.ended(node)
        self.assertEqual(page['work'], None)
        self.assertEqual(len(self.rows('SELECT id FROM runtime_runs')), 1)
        said = json.dumps(fake.asked[1]['input'], ensure_ascii=False)
        self.assertIn('and who complained', said)
        self.assertIn('something new while you worked', said)  # its save from before it knew isn't taken
        self.assertEqual([b['missing'] for b in page['blocks']], ['', 'Complaints'])

    def test_one_that_can_not_be_told_begins_again_with_what_is_left(self):
        gate = threading.Event()
        self.addCleanup(gate.set)
        fake = FakeModel([saves(1, **OAK)], lambda handler, body: gate.wait(5) and None, [*LOOKED, saves(2, block='b2', missing='x'), saves(3, block='b3', missing='y')])
        self.machine(fake)
        self.reply = TWO
        with patch.object(steering, 'hears', return_value=False):
            node, _ = self.ask()
            self.until(node, lambda p: p['blocks'][0]['rows'])
            self.until(node, lambda p: len(fake.asked) == 2)
            self.reply = dict(ops=[dict(op='add', type='table', title='Invoices', find='open invoices', terms=['invoice'])])
            self.ask('and the open invoices', node)
            page = self.ended(node)
        self.assertEqual((page['work'], [len(b['rows']) for b in page['blocks']]), (None, [1, 0, 0]))
        self.assertEqual(len(self.rows('SELECT id FROM runtime_runs')), 2)

    def rows(self, query):
        with self.made.store.connect() as db:
            return [tuple(r) for r in db.execute(query)]

    def test_what_it_may_use_ends_it_with_what_it_has(self):
        fake = FakeModel([calls('events', 1, account_ids=['all'], query='quote')], [calls('events', 2, account_ids=['all'], query='price'), saves(1, **OAK)],
                         [calls('events', 3, account_ids=['all'], query='more')], tokens=21_000)
        self.machine(fake)
        self.reply = TWO
        page = self.ended(self.ask()[0])
        self.assertIn('You have read enough', json.dumps([a['input'] for a in fake.asked[2:]]))
        self.assertEqual((page['work']['state'], page['work']['why'], [len(b['rows']) for b in page['blocks']]), ('part', 'more', [1, 0]))
        self.assertLessEqual(len(fake.asked), 3)

    def test_near_the_plans_limit_new_work_waits_and_the_rest_goes_on(self):
        fake = FakeModel([saves(1, **OAK)])
        self.machine(fake)
        self.held = {'window': 'limit', 'until': time.time() + 900, 'limited': True}
        node, page = self.ask()
        self.assertEqual((page['work']['state'], page['work']['why'], bool(page['work']['until'])), ('waiting', 'limit', True))
        self.assertEqual(self.act('shape', id=node, ops=[dict(op='rename', title='Hedge')])['page']['title'], 'Hedge')
        self.assertEqual(fake.asked, [])
        self.held = None
        page_work.update(self.made, node, lambda p: p['work'].update(until=0))
        self.assertIsNone(self.ended(node)['work'])

    def test_one_page_at_a_time(self):
        gate = threading.Event()

        def first(handler, body):
            gate.wait(5)
            return [saves(1, **OAK)]
        self.machine(FakeModel(first, [saves(2, **OAK)]))
        one, _ = self.ask()
        two, page = self.ask()
        self.assertEqual((page['work']['state'], page['work']['why'], page['work']['behind']), ('waiting', None, True))
        self.assertNotIn('behind', self.act('read', id=one)['page']['work'])
        gate.set()
        self.assertIsNone(self.ended(one)['work'])
        self.assertIsNone(self.ended(two)['work'])

    def test_told_only_when_they_are_not_looking(self):
        self.machine(FakeModel([saves(1, **OAK)], [saves(2, **OAK)]))
        node, _ = self.ask()
        self.ended(node)
        with page_work._steps:  # the step that filled it is over, whether to tell them included
            self.assertEqual(self.told, [])
            self.made._page_seen = {}
        with patch.object(living_pages.page_work, 'opened'):
            two, _ = self.ask()
        for _ in range(300):
            page_work.go(self.made)
            self.made._page_seen = {}
            if self.told:
                break
            time.sleep(0.02)
        self.assertEqual(self.told, [two])

    def test_it_says_nothing_is_saved_and_is_told_once(self):
        fake = FakeModel([says('I am done.')], [saves(1, **OAK)])
        self.machine(fake)
        self.assertEqual(self.ended(self.ask()[0])['work'], None)
        self.assertIn('tables on the page still wait: b1', json.dumps(fake.asked[1]['input']))

    def test_here_whenever_our_engine_is_on(self):
        self.assertTrue(kinds.on({'own_loop_kinds': ['review']}, 'page'))
        self.assertEqual(kinds.KINDS['page'].tokens, page_work.TOKENS)


class Numbers(unittest.TestCase):
    def test_every_number_from_its_message(self):
        row = dict(id=1, title='Offer', body='Price € 3.200,50 for 12 trees, 1,250 plants, 4.5k in total, 1 200 bulbs; plan on 8 May', metadata={'amount': 777, 'thread_id': 45, 'updated_at': 46}, occurred_at='2026-11-14T09:30:00+00:00')
        there = {1: row, 2: dict(row, id=2, body='Nothing')}
        for cell in ('€3,200.50', '12 trees', '1.250', '$4,500', '1200', '2027-05-08', '777', 'Oak', ''):
            self.assertEqual(page_work.checked({'cells': ['x', cell], 'from': [1]}, 2, there)[0][1], cell)
        for cell in ('13 trees', '3,300', '2027-05-19', '45', '46', '20%', '5', '11', '30 trees', '14', '2026-05-09', '2029-05-08', '2026-11-14', '10:30'):  # its own minutes and month are no number in it
            with self.assertRaises(ValueError, msg=cell):
                page_work.checked({'cells': ['x', cell], 'from': [1]}, 2, there)
        for body, right, wrong in (('le 3 décembre à 14h30', ('2026-12-03', '3 Dec', 'Dec 3, 14:30'), ('2026-12-04', '3 Nov', '15:30')), ('op 03/12', ('2026-12-03',), ('2026-12-05',)),
                                   ('woensdag om 10 uur', ('2026-11-18', '2026-11-25'), ('2026-11-19', '2026-12-09')), ('12月10日', ('2026-12-10',), ('2026-12-11',)),
                                   ('our market plan, in decent shape', ('2026',), ('3', '12')), ('due 8 May 2028', ('2028-05-08',), ('2027-05-08',))):
            for cells, wants in ((right, True), (wrong, False)):
                for cell in cells:
                    self.assertEqual(not page_work.not_said(cell, [dict(row, body=body, metadata={})]), wants, (body, cell))
        self.assertEqual(page_work.checked({'cells': ['x', {'sent': 1}], 'from': [2]}, 2, there), (['x', '2026-11-14'], [2, 1]))  # asked for as such, never as a due date
        self.assertEqual(page_work.not_said('2026-11-14 10:30', [dict(row, kind='calendar.event')]), [])  # a meeting's own day is its day
        self.assertEqual(page_work.checked({'cells': ['x', {'count': [1, 2, 2, 9]}], 'from': [1]}, 2, there), (['x', '2'], [1, 2]))  # counted here, of those that are there
        for bad in ({'cells': ['x'], 'from': [1]}, {'cells': ['', 'y'], 'from': [1]}, {'cells': ['x', 'y'], 'from': [9]}, {'cells': ['x', {'count': []}], 'from': [1]}, {'cells': ['x', {'sent': 9}], 'from': [1]}, {'cells': ['x', {'sent': [1]}], 'from': [1]}, 'x'):
            with self.assertRaises(ValueError):
                page_work.checked(bad, 2, there)


if os.environ.get('LOUD'):
    logging.basicConfig(level=logging.INFO)
if __name__ == '__main__':
    unittest.main()
