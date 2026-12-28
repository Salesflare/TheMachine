"""The Pages tab (machine/knowledge/living_pages.py, machine/knowledge/page_shape.py): a page the owner shapes by a sentence or by hand, its tables read from
their messages, and the pages made before. A real sealed store; the model is made up, and so is all data."""
import datetime as dt
import json
import tempfile
import time
import unittest
from pathlib import Path
from unittest.mock import patch

from machine.search import embeddings
from machine.knowledge import living_pages
import machine.main as main
from machine import actions
from machine.app import preparation
from machine.owner_error import OwnerError
from machine.knowledge import page_fill
from machine.knowledge import note_pages
from machine.knowledge import page_shape
import timeutil
from pinned import pinned

QUOTES = dict(title='Garden quotes', columns=['Firm', 'Price', 'First plan'], rows=[['Oak', '$3,200', '2027-05-08'], ['Fern', '$3,850', None]], sources=[1, 2, 99])
FIND = dict(op='add', type='table', title='Garden quotes', find='What the garden architects ask', terms=['quote'])


class Living(unittest.TestCase):
    def setUp(self):
        folder = tempfile.TemporaryDirectory()
        self.addCleanup(folder.cleanup)
        self.clock = self.enterContext(pinned('2026-11-15T09:00:00+00:00'))
        app = self.app = object.__new__(main.App)
        app.config = dict(living_pages=True, accounts=[dict(id='work', service='gmail', boundary='work:Example'),
                                                      dict(id='browser', service='browser', transport='extension', boundary='personal:browser')])
        app.store = main.Store(Path(folder.name) / 'test.sqlite')
        app.store.accounts = app.config['accounts']
        app.background_pause = lambda **kw: False
        app.routine_spawn = lambda target, key: target(key)
        app.routine_trigger_model = self.answer
        self.replies, self.asked, self.found = [], [], dict(QUOTES)
        self.looked, self.kept = [], dict(none=True)

    def mail(self, i, title='Quote from Oak', body='Our price is $3,200', kind='gmail.message', account='work', thread=None):
        self.app.store.commit_page(account, {}, [dict(account_id=account, source_id=f'{kind}{i}', kind=kind, deleted=False, reviewed=True,
            occurred_at=self.clock.at.isoformat(), title=title, body=body, metadata={'thread_id': str(thread or i)})])

    def answer(self, prompt):
        if prompt.startswith(page_shape.KEPT[:60]):  # before a page says that nothing was found
            self.looked.append(prompt)
            return json.dumps(self.kept)
        if prompt.startswith((page_fill.FILL[:60], page_fill.WORDS[:60])):  # tests/test_page_work.py has these
            return '{}'
        self.asked.append(prompt)
        if prompt.startswith(living_pages.FOUND):
            return json.dumps(self.found)
        reply = self.replies.pop(0)
        return reply if isinstance(reply, str) else json.dumps(reply)

    def act(self, op, **args):
        return self.app.living_action('living_page', dict(args, op=op), True)

    def new(self, *ops):
        node = self.act('new')['id']
        if ops:
            self.act('shape', id=node, ops=list(ops))
        return node

    def say(self, node, words, reply):
        self.replies = reply if isinstance(reply, list) else [reply]
        return self.act('shape', id=node, say=words)

    def blocks(self, node):
        return self.act('read', id=node)['page']['blocks']

    # --- by hand ---

    def test_owner_only_and_off(self):
        self.assertIn('living_page', actions.OWNER_ACTIONS if hasattr(actions, 'OWNER_ACTIONS') else actions.DASHBOARD_ACTIONS)
        with self.assertRaises(OwnerError):
            self.app.living_action('living_page', dict(op='list'), False)
        del self.app.config['living_pages']
        with self.assertRaises(OwnerError):
            self.act('list')
        self.assertEqual(preparation.pages_prompt(self.app.config), '')

    def test_own_words_moved_changed_removed_and_undone(self):
        node = self.new(dict(op='rename', title='Garden'), dict(op='add', type='text', text='Decide in January.\nKeep the hedge.'),
                        dict(op='add', type='list', title='Before choosing', items=['Confirm the budget', 'Ask for references']))
        text, items = self.blocks(node)
        self.assertEqual((text['text'], [i['text'] for i in items['items']]), ('Decide in January.\nKeep the hedge.', ['Confirm the budget', 'Ask for references']))
        self.act('shape', id=node, ops=[dict(op='move', key=items['key'], to=0)])
        ticked = [dict(items['items'][0], done=True), items['items'][1]]
        self.assertEqual(self.act('shape', id=node, ops=[dict(op='set', key=items['key'], items=ticked)])['done'], [['set', items['key']]])
        self.assertEqual(self.act('shape', id=node, ops=[dict(op='remove', key=text['key'])])['done'], [['removed', 'Text']])
        self.assertEqual([b['type'] for b in self.blocks(node)], ['list'])
        page = self.act('undo', id=node)['page']
        self.assertEqual([b['type'] for b in page['blocks']], ['list', 'text'])
        self.assertEqual([i['done'] for i in page['blocks'][0]['items']], [True, False])
        self.act('undo', id=node)
        page = self.act('undo', id=node)['page']
        self.assertEqual([b['type'] for b in page['blocks']], ['text', 'list'])

    def test_deleted_and_back_and_one_left_empty(self):
        node = self.new(dict(op='add', type='text', text='Mine'))
        self.new()
        self.assertEqual([i['id'] for i in self.act('list')['items']], [node])
        self.act('drop', id=node)
        self.assertEqual(self.act('list')['items'], [])
        with self.assertRaises(OwnerError):
            self.act('read', id=node)
        self.act('back', id=node)
        self.assertEqual(self.blocks(node)[0]['text'], 'Mine')

    def test_nothing_that_does_not_fit_is_saved(self):
        node = self.new(dict(op='add', type='text', text='Mine'))
        key = self.blocks(node)[0]['key']
        for op in (dict(op='add', type='chart', metric='rankshift/x/visibility'), dict(op='add', type='html', text='<b>'), dict(op='move', key='nope'),
                   dict(op='set', key=key, text=' '), dict(op='period', days='90'), dict(op='add', type='table', found=dict(QUOTES, title='x', at='x'))):
            with self.subTest(op=op), self.assertRaises(OwnerError):
                self.act('shape', id=node, ops=[op])
        self.assertEqual([b['text'] for b in self.blocks(node)], ['Mine'])

    def test_open_items_on_the_to_dos(self):
        node = self.new(dict(op='add', type='list', title='Before', items=[dict(text='Done already', done=True), 'Ask Birch for references']))
        key = self.blocks(node)[0]['key']
        got = self.act('todos', id=node, key=key)
        self.assertEqual(got['made'], 1)
        item = got['page']['blocks'][0]['items'][1]
        with self.app.store.connect() as db:
            self.assertEqual(db.execute('SELECT title FROM suggestions WHERE id=?', (item['todo'],)).fetchone()[0], 'Ask Birch for references')
            db.execute("UPDATE suggestions SET status='completed' WHERE id=?", (item['todo'],))
        self.assertTrue(self.blocks(node)[0]['items'][1]['done'])
        self.assertEqual(self.act('todos', id=node, key=key)['made'], 0)

    # --- by a sentence ---

    def test_a_sentence_and_a_reply_that_did_not_fit(self):
        node = self.new()
        got = self.say(node, 'a packing list', ['I think...', dict(ops=[dict(op='rename', title='Trip'), dict(op='add', type='list', title='Packing', items=['Passport'])])])
        self.assertEqual([d[0] for d in got['done']], ['renamed', 'added'])
        self.assertEqual((got['page']['title'], got['page']['undo']), ('Trip', True))
        with self.assertRaisesRegex(OwnerError, 'nothing changed'):
            self.say(node, 'hm', ['no', 'no'])
        self.assertEqual(len(self.blocks(node)), 1)

    def test_what_the_owner_did_while_the_model_thought_stays(self):
        node = self.new(dict(op='add', type='text', text='One'))

        def slow(prompt):
            if prompt.startswith(page_fill.WORDS[:60]):
                return '{}'
            self.act('shape', id=node, ops=[dict(op='add', type='text', text='Two')])
            return json.dumps(dict(ops=[dict(op='add', type='text', text='Three')]))
        self.app.routine_trigger_model = slow
        self.act('shape', id=node, say='add three')
        self.assertEqual([b['text'] for b in self.blocks(node)], ['One', 'Two', 'Three'])

    def test_a_model_that_takes_too_long_changes_nothing(self):
        node = self.new(dict(op='add', type='text', text='One'))
        limits = []

        def ask(prompt, used, timeout):
            if prompt.startswith(page_fill.WORDS[:60]):  # asked beside it on its own thread, with its own short limit
                return ''
            limits.append(timeout)
            self.now += timeout
            return ''
        self.now = time.monotonic()
        self.app.routine_trigger_ask = ask
        self.enterContext(patch.object(living_pages.time, 'monotonic', lambda: self.now))
        self.assertEqual(self.act('shape', id=node, say='add two'), dict(slow=True))
        self.assertEqual([round(x) for x in limits], [living_pages.LIMIT])
        self.assertEqual(len(self.blocks(node)), 1)

    def test_what_can_not_be_done(self):
        node = self.new(dict(op='add', type='text', text='One'))
        got = self.say(node, 'what is the best CRM?', dict(ops=[], cannot=dict(why='chat')))
        self.assertEqual((got['done'], got['cannot']['why']), ([], 'chat'))
        self.assertEqual(self.say(node, 'payments', dict(cannot=dict(why='connect', what='stripe')))['cannot'], dict(why='connect', service='stripe', name='Stripe'))
        self.assertEqual(self.say(node, 'my Salesforce deals', dict(ops=[FIND]))['page']['blocks'][-1]['service'], 'salesforce')  # named, and nothing in the messages
        self.assertEqual(self.say(node, 'x', dict(cannot=dict(why='connect', what='nothing-like-it')))['cannot'], dict(why='data'))

    def test_a_question_back_is_answered_by_the_next_sentence(self):
        node = self.new()
        back = dict(ops=[], cannot=dict(why='unclear', what='Which two?'))
        got = self.say(node, 'our numbers against two others, 90 days', [back, back])
        self.assertIn('Do not ask back', self.asked[1])
        self.assertEqual(got['cannot'], dict(why='unclear', what='Which two?'))
        self.say(node, 'Harbor and Finch', dict(ops=[dict(op='add', type='text', text='Mine')]))
        before = self.asked[-1].split('\nBEFORE ')[1]
        for words in ('our numbers against two others, 90 days', 'Which two?', 'Harbor and Finch'):
            self.assertIn(words, before)
        self.say(node, 'add a list', dict(ops=[dict(op='add', type='list', title='L', items=['x'])]))
        self.assertNotIn('\nBEFORE ', self.asked[-1])  # answered

    def test_only_what_changed_is_said_to_be_done(self):
        node = self.new(dict(op='rename', title='Garden'), dict(op='add', type='text', text='One'))
        self.assertEqual(self.say(node, 'x', dict(ops=[dict(op='rename', title='Garden'), dict(op='period', days=14)]))['done'], [['period', 14]])

        self.assertEqual(self.say(node, 'x', dict(ops=[dict(op='period', days=14)]))['cannot'], dict(why='same', what=''))

    def test_ideas_name_what_the_data_shows_without_its_numbers(self):
        data = dict(services={'s/Us': dict(id='s/Us', name='S', own='Us', tables={}, metrics={'s/Us/v': dict(name='V', unit='%', good='up', series={'Us': [['2026-11-15', 78.8]]})})},
                    records={}, not_connected={})
        page, asked = dict(title='x', days=30, blocks=[]), []

        def model(prompt):
            asked.append(prompt)
            return json.dumps(dict(ops=[dict(op='add', type='list', items=['Raise the 78.8 in 2 steps' if len(asked) == 1 else 'Raise it in 2 steps'])]))
        ops, _ = page_shape.ask(model, page, 'ideas', data)
        self.assertEqual((ops[0]['items'], len(asked)), (['Raise it in 2 steps'], 2))
        asked.clear()
        page_shape.ask(model, page, 'write: raise the 78.8', data)  # their own number stays
        self.assertEqual(len(asked), 1)

    def test_a_period_for_an_empty_page_asks_the_model_for_its_subject(self):
        node = self.new()
        period = dict(ops=[dict(op='period', days=14)])
        got = self.say(node, 'the last 2 weeks', [period, period])
        self.assertIn('leaves the page empty', self.asked[1])
        self.assertEqual((got['done'], got['cannot']['why'], got['page']['days']), ([], 'unclear', 14))
        self.assertEqual(self.say(node, 'my words', dict(ops=[dict(op='add', type='text', text='Mine')]))['page']['days'], 14)

    # --- tables from messages ---

    def test_a_table_from_messages_never_from_visited_pages(self):
        self.mail(1, body='Our price is $3,200, and the first plan by 8 May 2027')
        self.mail(2, 'Quote from Fern', 'We ask $3,850')
        self.mail(3, 'Garden quote ideas', 'https://garden.example', kind='browser.visit', account='browser')
        got = self.say(self.new(), 'compare the garden quotes', dict(ops=[dict(op='rename', title='Garden'), FIND]))
        [table] = got['page']['blocks']
        self.assertEqual((table['columns'], table['rows']), (QUOTES['columns'], [['Oak', '$3,200', '2027-05-08'], ['Fern', '$3,850', '']]))
        self.assertNotIn('garden.example', self.asked[1])
        self.found = dict(QUOTES, rows=QUOTES['rows'][:1], sources=[1])
        got = self.say(self.new(), 'compare the garden quotes', dict(ops=[FIND]))
        self.assertEqual(got['page']['blocks'][0]['read']['n'], 1)  # what its rows rest on, not the two it looked at
        self.found = dict(QUOTES, rows=[['Oak', '$3,900', '2027-06-08'], ['Fern 7', '$3,850', None]])  # numbers no message has are not shown
        got = self.say(self.new(), 'compare the garden quotes', dict(ops=[FIND]))
        self.assertEqual(got['page']['blocks'][0]['rows'], [['Oak', '', '']])
        self.assertEqual({m['title'] for m in got['page']['messages']}, {'Quote from Oak', 'Quote from Fern'})

    def test_no_messages_no_table_and_no_page_about_it(self):
        node = self.new()
        got = self.say(node, 'compare the garden quotes', dict(ops=[dict(op='rename', title='Garden'), FIND]))
        self.assertEqual((got['cannot'], got['page']['title'], got['page']['work']), (None, 'Garden', None))
        self.assertEqual([(b['missing'], b['rows']) for b in got['page']['blocks']], [('Garden quotes', [])])  # the page says what it couldn't find
        self.assertEqual(len(self.asked), 1)
        self.mail(1)
        self.found = dict(missing=True)
        got = self.act('go', id=node)  # Look again: the messages there are now, and still nothing
        self.assertEqual((len(self.asked), got['page']['blocks'][0]['missing']), (2, 'Garden quotes'))
        self.found = dict(QUOTES, sources=[1])
        self.assertEqual(len(self.act('go', id=node)['page']['blocks'][0]['rows']), 2)

    def test_a_named_app_is_read_and_two_rows_of_one_name_both_stay(self):
        self.mail(1, 'Lunch?', 'Are you in on Friday')
        self.found = dict(QUOTES, title='x', columns=['Firm', 'What'], rows=[['Oak', 'a'], ['Oak', 'b'], ['Oak', 'c']])
        got = self.say(self.new(), 'mijn mail', dict(ops=[dict(FIND, terms=[], language='Dutch', **{'from': ['gmail', 'browser']})]))
        self.assertIn('Are you in on Friday', self.asked[1])
        self.assertIn('your own words in Dutch', self.asked[1])
        [table] = got['page']['blocks']
        self.assertEqual(table['rows'], [['Oak', 'a'], ['Oak', 'b'], ['Oak', 'c']])  # what tells them apart is never shown
        self.assertEqual(len(set(table['keys'])), 3)
        self.act('shape', id=got['page']['id'], ops=[dict(op='set', key=table['key'], cell=[table['keys'][1], 'What'], value='mine')])
        self.assertEqual(self.blocks(got['page']['id'])[0]['rows'], [['Oak', 'a'], ['Oak', 'mine'], ['Oak', 'c']])

    def test_sorted_in_code_newest_first_or_soonest_first(self):
        self.mail(1, body='a 2026-11-02 $900, c 2026-11-09 10:00 $1,200, d 2026-11-14 $80')
        self.found = dict(title='Open', columns=['What', 'Date', 'Price'], sources=[1],
                          rows=[['a', '2026-11-02', '$900'], ['b', '', ''], ['c', 'Sent 2026-11-09 10:00', '$1,200'], ['d', '2026-11-14', '$80']])
        node = self.new()
        self.say(node, 'everything open', dict(ops=[dict(FIND, title='Open')]))
        key, order = self.blocks(node)[0]['key'], lambda: ''.join(r[0] for r in self.blocks(node)[0]['rows'])
        self.asked.clear()
        back = dict(ops=[], cannot=dict(why='unclear', what='Newest first or oldest first?'))
        got = self.say(node, 'sort by date', [back, dict(ops=[dict(op='set', key=key, sort='date')], cannot=back['cannot'])])
        self.assertIn('Do not ask back', self.asked[1])
        self.assertEqual((got['cannot'], order(), len(self.asked)), (None, 'dcab', 2))  # and nothing is looked up again
        for op, want in ((dict(sort='Date', order='up'), 'acdb'), (dict(sort='price'), 'cadb'), (dict(sort='What', order='down'), 'dcba')):
            self.act('shape', id=node, ops=[dict(op='set', key=key, **op)])
            self.assertEqual(order(), want)
        self.act('undo', id=node)
        self.assertEqual(order(), 'cadb')
        with self.assertRaises(OwnerError):
            self.act('shape', id=node, ops=[dict(op='set', key=key, sort='Color')])
        self.clock.move(days=-20)  # all still to come
        self.act('shape', id=node, ops=[dict(op='set', key=key, sort='date')])
        self.assertEqual(order(), 'acdb')

    def test_narrowed_in_place_when_it_was_sorted_by_a_date_it_no_longer_has(self):
        node, key = self.quotes()
        self.act('shape', id=node, ops=[dict(op='set', key=key, sort='First plan')])
        self.found = dict(title='Cheap', columns=['Firm', 'Due'], rows=[['Oak', '']], sources=[1])
        got = self.say(node, 'only the cheap one', dict(ops=[dict(op='set', key=key, find='the cheapest garden quote')]))
        self.assertEqual((got['done'], got['page']['blocks'][0]['rows']), ([['set', key]], [['Oak', '']]))

    def test_the_meetings_ahead_with_who_is_in_them(self):
        self.app.config['accounts'].append(dict(id='cal', service='calendar', boundary='work:Example'))
        start = self.clock.at
        self.app.store.commit_page('cal', {}, [dict(account_id='cal', source_id=f'e{i}', kind='calendar.event', deleted=False, reviewed=True, title=f'Call {i}', body='',
            occurred_at=(start + dt.timedelta(hours=6 * i + 1)).isoformat(), metadata={'attendees': [{'email': 'me@example.com', 'self': True}, {'displayName': f'Guest {i}', 'email': 'g@example.com'}]}) for i in range(30)])
        messages, _ = living_pages.evidence(self.app, dict(find='my meetings next week', terms=[], **{'from': ['calendar']}))
        self.assertEqual({m['title']: m['sender'] for m in messages}, {f'Call {i}': f'Guest {i}' for i in range(30)})

    def test_a_question_the_page_answers_gets_no_line_that_it_can_not(self):
        for what, request, left in (('how often I go running', 'how often do I go running', None), ('email it every Monday', 'my garden quotes and email it every Monday', 'chat')):
            got = self.say(self.new(), request, dict(ops=[dict(op='add', type='text', text='Mine')], cannot=dict(why='chat', what=what)))
            self.assertEqual((len(got['done']), (got['cannot'] or {}).get('why')), (1, left))

    def test_a_brand_they_did_not_name_is_never_said_to_be_missing(self):
        got = self.say(self.new(), 'my words', dict(ops=[dict(op='add', type='text', text='Mine')], cannot=dict(why='brand', what='The request is not followed.')))
        self.assertEqual((len(got['done']), got['cannot']), (1, None))
        data = dict(services={'s': dict(metrics={'v': dict(name='AI visibility', series={'Us': [], 'Harbor Desk': [], 'Finch CRM': []})})})
        for what, request, want in (('Acme', 'add Acme to the chart', 'Acme'), ('acme', 'add acme', 'acme'), ('Acme is not followed.', 'add Acme to the chart', 'Acme'),
                                    ('AI visibility', 'a chart of our AI visibility', ''), ('Harbor Desk and Finch CRM are not followed', 'add Harbor Desk and Finch CRM', '')):
            self.assertEqual(living_pages.not_followed(what, request, data), want)

    def test_what_is_said_after_nothing_was_found_goes_on_with_it(self):
        node = self.new()
        self.say(node, 'customers who complained', dict(ops=[FIND]))
        self.say(node, 'with name and date', dict(ops=[FIND]))
        self.assertIn('"missing": "Garden quotes"', self.asked[1])

    def test_a_table_that_finds_nothing_leaves_the_one_it_was_to_replace(self):
        node, key = self.quotes()
        self.found = dict(missing=True)
        got = self.say(node, 'only the cheap ones', dict(ops=[dict(op='remove', key=key), FIND]))
        self.assertEqual([(bool(b['rows']), b.get('missing') or '') for b in got['page']['blocks']], [(True, ''), (False, 'Garden quotes')])
        got = self.say(node, 'only the very cheap ones', dict(ops=[dict(op='set', key=key, find='the cheapest')]))
        self.assertEqual((len(got['page']['blocks'][0]['rows']), got['page']['blocks'][0]['find']), (2, True))  # what it showed stays

    def test_titles_in_sentence_case_with_names_as_they_are(self):
        self.mail(1, 'Customer Complaints', 'We met Kestrel Energy and they were unhappy')
        self.found = dict(QUOTES, columns=['Customer Name', 'First Plan', 'Seen By AI'])
        got = self.say(self.new(), 'complaints from Oak Studio', dict(language='English', ops=[
            dict(op='rename', title='Customer Complaints'), dict(FIND, title='Complaints About Kestrel Energy And Oak Studio', terms=['unhappy'])]))
        self.assertEqual((got['page']['title'], got['page']['blocks'][0]['name']), ('Customer complaints', 'Complaints about Kestrel Energy and Oak Studio'))
        self.assertEqual(got['page']['blocks'][0]['columns'], ['Customer name', 'First plan', 'Seen by AI'])
        for title, language, want in (('Invoice To-Dos', 'English', 'Invoice to-dos'), ('Offene Rechnungen Dezember', 'German', 'Offene Rechnungen Dezember'),
                                      ('Quotes in December', 'English', 'Quotes in December'), ('Meetings Next Week', '', 'Meetings next week')):
            self.assertEqual(page_shape.sentence(title, language, page_shape.name_words(())), want)

    def test_found_by_meaning_too_and_by_words_alone_when_that_is_down(self):
        self.mail(1, 'Invoice 12', 'You charged us twice')
        self.mail(2, 'Quote', 'A quote')
        self.found = dict(QUOTES, sources=[1])
        self.app.config['embeddings'] = dict(url='http://127.0.0.1:9', model='x')
        with patch.object(embeddings, 'related', return_value=[embeddings.Hit(1, .3)]) as related:
            self.say(self.new(), 'who is unhappy', dict(ops=[dict(FIND, find='unhappy customers', terms=['quote'])]))
        self.assertIn('charged us twice', self.asked[1])
        self.assertEqual((related.call_args.args[2], related.call_args.kwargs['timeout']), (['work'], 3))
        self.asked.clear()
        with patch.object(embeddings, 'related', side_effect=AssertionError):
            self.app.living_tick('')  # the clock never asks for a vector
        self.assertEqual(self.asked, [])
        with patch.object(embeddings, 'related', side_effect=AssertionError):  # a service named but not connected: Connect, nothing that is like it
            self.found, got = dict(missing=True), self.say(self.new(), 'our Stripe payments', dict(ops=[dict(FIND, find='Stripe payments', terms=['quote'])]))
            self.assertEqual(got['page']['wants']['why'], 'connect')
        self.found = dict(QUOTES, sources=[1])
        self.asked.clear()
        with patch.object(embeddings, 'related', side_effect=embeddings.EmbeddingError('timeout')):
            self.say(self.new(), 'who is unhappy', dict(ops=[dict(FIND, find='unhappy customers', terms=['quote'])]))
        self.assertNotIn('charged us twice', self.asked[1])

    def quotes(self):
        self.mail(1)
        self.mail(2, 'Quote from Fern', 'We ask $3,850')
        node = self.new()
        self.say(node, 'compare the garden quotes', dict(ops=[FIND]))
        self.asked.clear()
        return node, self.blocks(node)[0]['key']

    def test_read_again_when_opened_a_day_later_and_corrections_stay(self):
        node, key = self.quotes()
        self.act('shape', id=node, ops=[dict(op='set', key=key, cell=['Oak', 'Price'], value='$3,000')])
        self.mail(4, 'Re: Quote', 'Make that $3,500', thread=2)
        self.found = dict(QUOTES, rows=[['Oak', '$3,200', ''], ['Fern', '$3,500', '']], columns=['Company', 'Cost', 'Plan'])
        self.act('read', id=node)
        self.assertEqual(self.asked, [])  # not a day old
        self.clock.move(hours=25)
        self.app.living_tick('')
        self.assertEqual(self.asked, [])  # never for a page nobody opens
        self.act('read', id=node)
        self.act('read', id=node)
        self.assertEqual(len(self.asked), 1)
        [table] = self.blocks(node)
        self.assertEqual((table['columns'][1], table['rows']), ('Price', [['Oak', '$3,000', ''], ['Fern', '$3,500', '']]))
        self.clock.move(hours=25)
        self.act('read', id=node)  # nothing came in since
        self.assertEqual(len(self.asked), 1)

    def test_a_table_goes_with_its_messages(self):
        node, _ = self.quotes()
        with self.app.store.connect() as db:
            db.execute('UPDATE events SET deleted=1')
        self.assertEqual(self.blocks(node), [])

    # --- from a to-do's chat ---

    def test_the_chat_agent_asks_for_a_page(self):
        self.assertIn('assistant page-new', preparation.pages_prompt(self.app.config))
        self.replies = [dict(ops=[dict(op='add', type='text', text='Mine')])]
        self.app.page_request_action('page_request', dict(request='A page with my words'), False)
        [page] = self.act('list')['items']
        self.assertEqual(self.blocks(page['id'])[0]['text'], 'Mine')
        self.app.living_tick('')  # done once: the clock has nothing left to do
        self.assertEqual(len(self.blocks(page['id'])), 1)
        with self.assertRaises(ValueError):
            self.app.page_request_action('page_request', dict(request=' '), False)

    def test_one_with_nothing_to_show_says_so_and_stays(self):
        self.replies = [dict(ops=[FIND])]
        self.app.page_request_action('page_request', dict(request='The garden quotes'), False)
        [page] = self.act('list')['items']
        self.assertEqual(page['name'], 'Garden quotes')
        self.assertEqual(self.act('read', id=page['id'])['page']['blocks'][0]['missing'], 'Garden quotes')
        self.app.living_tick('')
        self.assertEqual(len(self.asked), 1)

    # --- pages made before ---

    def old(self, *blocks, recipe=None):
        """A page as it was kept before: a line per block, `owner_text` on what the owner changed."""
        with self.app.store.connect() as db:
            number = db.execute("INSERT INTO note_pages(kind,title,area,by,data,created_at,updated_at) VALUES('living','Old','personal','owner',?,?,?)",
                                (json.dumps(dict(dict(request='The garden', terms=['quote'], services=[]), **(recipe or {}))), timeutil.now(), timeutil.now())).lastrowid
            for i, (mine, block) in enumerate(blocks):
                db.execute("INSERT INTO note_page_lines(note_id,key,pos,item,text,owner_text,data,by,created_at,updated_at) VALUES(?,?,?,?,?,?,?,'machine',?,?)",
                           (number, f'k{i}', i, block['type'], block['title'], block['title'] if mine else None, json.dumps(dict(block, key=f'k{i}')), timeutil.now(), timeutil.now()))
        return note_pages.node_id(number)

    def test_an_old_page_keeps_the_owners_words_and_loses_the_models(self):
        self.mail(1)
        self.mail(2, 'Visited', 'https://x.example', kind='browser.visit', account='browser')
        node = self.old((False, dict(type='text', title='Available evidence', rows=[['The dashboard was visited.']], sources=[2])),
                        (True, dict(type='text', title='Mine', rows=[['Keep the hedge.']], sources=[1])),
                        (False, dict(type='comparison', title='Quotes', columns=['Firm', 'Price'], rows=[['Oak', '$3,200']], sources=[1])),
                        (True, dict(type='comparison', title='My table', columns=['Firm', 'Price'], rows=[['Fern', '$1']], sources=[1])),
                        (False, dict(type='table', title='Visits', columns=['Page', 'When'], rows=[['x', 'y']], sources=[2])),
                        (True, dict(type='checklist', title='Before', rows=[['Budget'], ['References']], checked=[1], sources=[1])))
        text, table, mine, items = self.blocks(node)
        self.assertEqual(text['text'], 'Mine\nKeep the hedge.')
        self.assertEqual((table['name'], table['rows']), ('Quotes', [['Oak', '$3,200']]))
        self.assertEqual(mine['rows'], [['Fern', '$1']])
        self.assertEqual([(i['text'], i['done']) for i in items['items']], [('Budget', False), ('References', True)])
        self.assertEqual(self.blocks(node)[0]['key'], text['key'])  # once


class Shape(unittest.TestCase):
    def test_what_the_model_gets_to_pick_with(self):
        data = dict(services={'s/Us': dict(id='s/Us', service='s', name='S', own='Us', tables={}, metrics={
            's/Us/v': dict(name='Visibility', unit='%', good='up', series={'Us': [['2026-11-14', 77.7], ['2026-11-15', 78.8]], 'Rival': [['2026-11-15', 66.6]]})})},
            reading={}, records={}, not_connected={})
        page, _ = page_shape.apply(dict(id='note:1', title='', days=30, blocks=[]), [
            dict(op='add', type='chart', metric='s/Us/v', **{'with': ['Rival', 'Nobody', 'Us']}), dict(op='add', type='numbers', metrics=['s/Us/v']),
            dict(op='add', type='table', found=dict(QUOTES, find='x', at='x'))], data)
        self.assertEqual(page['blocks'][0]['with'], ['Rival'])
        told = page_shape.outline(page, data)
        self.assertIn('{"Us": "78.8 (+1.1)", "Rival": "66.6"}', told)  # the highest first
        self.assertNotIn('3,200', told)
        chart, numbers = page_shape.view(page, data)['blocks']
        self.assertEqual([s['values'] for s in chart['series']], [[77.7, 78.8], [None, 66.6]])  # a day without a number is a gap
        self.assertEqual(numbers['tiles'][0]['change'], [77.7, 78.8, 2])
        self.assertEqual(chart['starts'], '2026-11-14')


if __name__ == '__main__':
    unittest.main()
