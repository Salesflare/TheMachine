"""A page about what The Machine keeps itself (machine/app/page_own.py): boards and who moves through them, to-dos, goals, routines, the calendar. A real store
with a made-up board; the model is made up, and is asked once."""
import datetime as dt
import json
import tempfile
import unittest
from pathlib import Path

import machine.main as main
import timeutil
from machine.graph import boards, core as graph
from machine.knowledge import living_pages, page_fill, page_shape
from machine.owner_error import OwnerError
from pinned import pinned

STAGES = ['Asked', 'Invited', 'Testing', 'Paying']
# name: its moves, (days ago, stage)
MOVES = {'Oak Studio': [(50, 'Asked'), (40, 'Invited'), (12, 'Testing'), (3, 'Paying')], 'Fern Works': [(20, 'Asked'), (5, 'Invited')], 'Birch 365': [(45, 'Asked')],
         'Alder & Co': [(80, 'Asked'), (55, 'Invited'), (35, 'Testing')], 'Willow': [(70, 'Asked'), (41, 'Paying')], 'Moss': [(9, 'Asked'), (8, 'Invited'), (2, 'Asked')]}


class Boards(unittest.TestCase):
    def setUp(self):
        folder = tempfile.TemporaryDirectory()
        self.addCleanup(folder.cleanup)
        self.clock = self.enterContext(pinned('2026-11-15T09:00:00+00:00'))
        app = self.app = object.__new__(main.App)
        app.config = dict(living_pages=True, accounts=[dict(id='work', service='gmail', boundary='work:Example')])
        app.store = main.Store(Path(folder.name) / 'test.sqlite')
        app.store.accounts = app.config['accounts']
        app.background_pause = lambda **kw: False
        app.routine_trigger_model = self.answer
        self.reply, self.asked = None, []
        with app.store.connect() as db:
            self.board = self.made(db, 'Alpha testers', MOVES)
            self.other = self.made(db, 'Office move', {'Paint the hall': [(4, 'Asked')]})

    def made(self, db, name, moves):
        graph.save_board(db, {'name': name, 'stages': STAGES, 'about': 'Who tries it before launch'}, self.ago(90))
        for project, steps in moves.items():
            node = f"project:{graph.project_id(db, project, self.ago(steps[0][0]))}"
            for back, stage in steps:
                graph.set_stage(db, node, stage, 'owner', self.ago(back), board=name)
        return f"board/{db.execute('SELECT id FROM boards WHERE name=?', (name,)).fetchone()[0]}"

    def ago(self, days):
        return (self.clock.at - dt.timedelta(days=days)).isoformat()

    def answer(self, prompt):
        if prompt.startswith(page_fill.WORDS[:60]):  # asked on the side, at the same time
            return '{}'
        self.asked.append(prompt)
        return json.dumps(self.reply)

    def act(self, op, **args):
        return self.app.living_action('living_page', dict(args, op=op), True)

    def whole(self, board):
        return [dict(op='rename', title='Testers'), dict(op='add', type='numbers', metrics=[f'{board}/{k}' for k in ('now', 'moved', 'new', 'reached', 'still')]),
                *(dict(op='add', type='table', table=f'{board}/{k}') for k in ('stages', 'moves', 'still', 'reached'))]

    def page(self, *ops, **more):
        node = self.act('new')['id']
        return node, self.act('shape', id=node, ops=list(ops))['page']


class Own(Boards):
    def test_every_number_is_the_boards_own(self):
        _, page = self.page(*self.whole(self.board))
        numbers, stages, moves, still, reached = page['blocks']
        self.assertEqual([(x['name'], x['value'], x['before']) for x in numbers['tiles']], [
            ('On the board now', 6, None), ('Moved to another stage', 3, 3), ('New on the board', 2, 2), ('Reached Paying', 1, 1), ('Didn’t move', 2, None)])
        words = lambda b: [[page_shape.said(c) for c in r] for r in b['rows']]
        self.assertEqual(words(stages), [['Asked', '2', '24'], ['Invited', '1', '5'], ['Testing', '1', '35'], ['Paying', '2', '22']])
        self.assertEqual(words(moves), [['Moss', 'Invited → Asked', '2026-11-13'], ['Oak Studio', 'Testing → Paying', '2026-11-12'], ['Fern Works', 'Asked → Invited', '2026-11-10'],
                                        ['Moss', 'Asked → Invited', '2026-11-07'], ['Moss', 'New → Asked', '2026-11-06'], ['Oak Studio', 'Invited → Testing', '2026-11-03'],
                                        ['Fern Works', 'New → Asked', '2026-10-26']])
        self.assertEqual(words(still), [['Birch 365', 'Asked', '45'], ['Alder & Co', 'Testing', '35']])
        self.assertEqual(words(reached), [['Oak Studio', '2026-11-12', '47']])
        with self.app.store.connect() as db:  # as the Projects tab shows it
            [there] = [b for b in boards.boards(db, timeutil.now()) if b['name'] == 'Alpha testers']
        self.assertEqual({r[0]: int(r[1]) for r in stages['rows']}, {s: sum(p['stage'] == s for p in there['projects']) for s in STAGES} )
        self.assertEqual({p['name']: str(p['days']) for p in there['projects'] if p['name'] in ('Birch 365', 'Alder & Co')}, {r[0]['text']: r[2] for r in still['rows']})
        self.assertEqual(self.asked, [])  # no model for a number

    def test_live_and_a_longer_period_than_was_kept(self):
        node, _ = self.page(*self.whole(self.board))
        with self.app.store.connect() as db:
            graph.set_stage(db, f"project:{graph.project_id(db, 'Birch 365', self.ago(0))}", 'Testing', 'owner', self.ago(0), board='Alpha testers')
        numbers = self.act('read', id=node)['page']['blocks'][0]['tiles']
        self.assertEqual((numbers[1]['value'], numbers[4]['value']), (4, 1))
        page = self.act('shape', id=node, ops=[dict(op='period', days=60)])['page']
        self.assertEqual([x['before'] for x in page['blocks'][0]['tiles']], [None] * 5)  # moves are kept since 80 days ago: no 60 before these 60
        self.assertEqual(page['services'][0]['first'], '2026-08-27')

    def test_found_by_meaning_in_any_language_with_one_question_to_the_model(self):
        for say in ('show me stats on who is moving through the tester pipeline', 'toon me wie er door de testerspijplijn beweegt', 'Wer bewegt sich durch die Tester-Pipeline?',
                    'statistiques sur le pipeline des testeurs', 'テスターのパイプラインの状況を見せて'):
            with self.subTest(say=say):
                self.asked, self.reply = [], dict(ops=self.whole(self.board))
                node = self.act('new')['id']
                got = self.act('shape', id=node, say=say)
                self.assertEqual((len(self.asked), got['cannot'], len(got['page']['blocks'])), (1, None, 5))
                self.assertEqual([s['name'] for s in got['page']['services']], ['Alpha testers'])
                data = json.loads(self.asked[0].split('\nDATA ')[-1].split('\nTODAY ')[0])
                found = data['services'][0]
                self.assertEqual((found['name'], found['about']), ('Alpha testers', 'Who tries it before launch · Asked > Invited > Testing > Paying'))
                self.assertEqual(found['metrics'][self.board + '/moved']['latest'], '3 (3 in the period before)')
                self.assertEqual(found['tables'][self.board + '/stages']['top'][0], 'Asked 2 24')

    def test_the_other_board_with_one_choice(self):
        node, page = self.page(*self.whole(self.board))
        self.assertEqual([b['name'] for b in page['boards']], ['Alpha testers', 'Office move'])
        got = self.act('shape', id=node, ops=[dict(op='source', **{'from': self.board, 'to': self.other})])
        self.assertEqual((got['done'], [s['name'] for s in got['page']['services']], got['page']['blocks'][0]['tiles'][0]['value']), ([['source', 'Office move']], ['Office move'], 1))
        self.assertEqual(self.act('undo', id=node)['page']['services'][0]['name'], 'Alpha testers')
        with self.assertRaises(OwnerError):
            self.act('shape', id=node, ops=[dict(op='source', **{'from': self.board, 'to': 'board/99'})])

    def test_the_name_goes_along_with_the_board_unless_the_owner_gave_it(self):
        swap = [dict(op='source', **{'from': self.board, 'to': self.other})]
        for rename, by_hand, after in ((dict(op='rename', title='Testers'), None, 'Office move'), (dict(op='rename', title='Testers', asked=True), None, 'Testers'),
                                       (dict(op='rename', title='Testers'), 'My people', 'My people')):
            with self.subTest(after=after, by_hand=by_hand):
                self.reply = dict(ops=[rename, *self.whole(self.board)[1:]])
                node = self.act('new')['id']
                self.act('shape', id=node, say='who is moving through the tester pipeline')
                if by_hand:
                    self.act('shape', id=node, ops=[dict(op='rename', title=by_hand)])
                self.assertEqual(self.act('shape', id=node, ops=swap)['page']['title'], after)
                self.assertEqual(self.act('undo', id=node)['page']['title'], by_hand or 'Testers')
                self.assertEqual(self.act('shape', id=node, ops=swap)['page']['title'], after)

    def test_a_removed_board_is_said_and_another_takes_its_place(self):
        node, _ = self.page(*self.whole(self.board))
        with self.app.store.connect() as db:
            db.execute('UPDATE projects SET board_id=NULL WHERE board_id=?', (self.board.split('/')[1],))
            db.execute('DELETE FROM boards WHERE id=?', (self.board.split('/')[1],))
        page = self.act('read', id=node)['page']
        self.assertEqual((page['blocks'], page['lost']), ([], self.board))
        page = self.act('shape', id=node, ops=[dict(op='source', **{'from': page['lost'], 'to': self.other})])['page']
        self.assertEqual((len(page['blocks']), page['lost'], page['services'][0]['name']), (5, '', 'Office move'))

    def test_many_boards_are_a_short_list_for_the_model_and_all_can_be_picked(self):
        with self.app.store.connect() as db:
            for n in range(14):
                self.made(db, f'Board {n}', {f'Project {n}': [(1, 'Asked')]})
        node, page = self.page(*self.whole(self.board))  # the one that changed least lately
        self.assertEqual((len(page['blocks']), len(page['boards'])), (5, 16))
        self.reply = dict(ops=[dict(op='period', days=7)])
        self.act('shape', id=node, say='last week')
        found = [s['name'] for s in json.loads(self.asked[0].split('\nDATA ')[-1].split('\nTODAY ')[0])['services']]
        self.assertIn('Alpha testers', found)
        self.assertLess(sum(n.startswith('Board ') for n in found), 13)

    def test_numbers_that_have_the_period_before_say_so(self):
        node, _ = self.page(*self.whole(self.board))
        self.reply = dict(cannot=dict(why='compare', what=self.board + '/moved'))
        self.assertEqual(self.act('shape', id=node, say='compare with the period before')['cannot'], dict(why='same', what='Latest numbers'))

    def test_a_count_is_no_chart_and_a_value_is_drawn_by_the_pipeline_box(self):
        with self.assertRaises(OwnerError):
            self.page(dict(op='add', type='chart', metric=self.board + '/moved'))
        with self.assertRaises(OwnerError):  # no project has a value
            self.page(dict(op='add', type='table', table=self.board + '/value'))
        with self.app.store.connect() as db:
            db.execute("UPDATE projects SET value=1200,close_date='2026-12-01' WHERE name='Fern Works'")
        _, page = self.page(dict(op='add', type='table', table=self.board + '/value'))
        box = page['blocks'][0]['pipeline']
        _, page = self.page(dict(op='add', type='table', table=self.board + '/worth'))
        self.assertEqual([page_shape.said(c) for c in page['blocks'][0]['rows'][0]], ['Fern Works', 'Invited', '1,200'])
        self.assertEqual(([s['name'] for s in box['stages']][:4], sum(p['value'] or 0 for p in box['projects'])), (STAGES, 1200))

    def test_to_dos_projects_and_the_rest(self):
        self.app.store.commit_page('work', {}, [dict(account_id='work', source_id='m1', kind='gmail.message', occurred_at=self.ago(1), title='Call me', body='Please call', deleted=False,
                                                     metadata={'from': 'Robin <robin@oak.example>', 'thread_id': 't1', 'labels': ['INBOX']})])
        with self.app.store.connect() as db:
            event = db.execute('SELECT id FROM events').fetchone()[0]
        for n in range(3):
            self.app.store.suggest(f'task-{n}', f'Call {n}', 'I can call.', [event])
        with self.app.store.connect() as db:
            data, _ = living_pages.sources(self.app, db)
            todos, projects = data['services']['own/todos'], data['services']['own/projects']
            self.assertEqual({k: m['count'](30) for k, m in todos['metrics'].items()}, {'own/todos/made': (3, None), 'own/todos/done': (0, None), 'own/todos/waiting': (3, None)})
            self.assertEqual(todos['tables']['own/todos/weeks']['rows'](7), [['2026-11-09', '3', '0']])
            self.assertEqual([r[0]['text'] for r in todos['tables']['own/todos/waiting']['rows'](30)], ['Call 0', 'Call 1', 'Call 2'])
            self.assertEqual(len(projects['tables']['own/projects/open']['rows'](30)), 7)
            self.assertNotIn('own/goals', data['services'])
            self.assertNotIn('own/people', data['services'])
            db.execute("INSERT INTO graph_nodes(id,kind,name,strength,last_at,signals,info) VALUES('org:oak.example','org','Oak',2,?,1,'{}'),('email:robin@oak.example','person','Robin',3,?,1,?)",
                       (self.ago(1), self.ago(1), json.dumps({'org': 'org:oak.example', 'side': 'work'})))
            db.commit()
            people = living_pages.sources(self.app, db)[0]['services']['own/people']['tables']
            self.assertEqual([page_shape.said(c) for c in people['own/people/list']['read'](30, None, {})['rows'][0]], ['Robin', 'Oak', '2026-11-14'])
            found = living_pages.sources(self.app, db)[0]['services']['own/organizations']['tables']['own/organizations/list']['read'](30, None, {})
            self.assertEqual([page_shape.said(c) for c in found['rows'][0]], ['Oak', '1', '2026-11-14'])
            only, _ = living_pages.sources(self.app, db, {self.other})
            self.assertEqual(list(only['services']), [self.other])


if __name__ == '__main__':
    unittest.main()
