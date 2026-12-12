"""Discoveries (routine_templates.py, discoveries.py, discoveries_app.py, docs/help/routines.md "Templates"): a weekly
look outside, from what the owner works on, for what could change what they do. Plain code reads the context and
checks every query before it goes out; one small call plans, one judges; a find is a quiet to-do in its topic's area
with its pages as sources. Nothing repeats, a run stays in its budget, and finding nothing is fine. Made-up owners,
pages and people only; nothing is searched for real."""
import datetime as dt
import json
import tempfile
import unittest
from pathlib import Path
from unittest.mock import patch

import machine.main as machine_main
import discoveries  # noqa: E402
import graph  # noqa: E402
import routine_templates  # noqa: E402
import shared_graph  # noqa: E402
from machine import openclaw_cli, todo_states  # noqa: E402
from machine.store.facts import suggestion_scope  # noqa: E402
from pinned import pinned  # noqa: E402

NOW = dt.datetime(2026, 11, 9, 9, 0, tzinfo=dt.timezone.utc)
ACCOUNTS = [{'id': 'home', 'email': 'owner@mail.example', 'service': 'gmail', 'boundary': 'personal'},
            {'id': 'job', 'email': 'owner@larkspur.example', 'service': 'gmail', 'boundary': 'work:Larkspur'}]
GRANT = {'title': 'Regional fund opens grants for small software firms', 'url': 'https://fund.example/grants/2026?utm_source=x',
         'description': 'Applications for the digital innovation grant close on January 15; firms under 50 staff qualify.',
         'published': '2026-11-02'}
LISTICLE = {'title': '10 CRM trends to watch', 'url': 'https://blog.example/crm-trends', 'description': 'Our take on CRM trends.'}


def ago(days):
    return (NOW - dt.timedelta(days=days)).isoformat()


class Discoveries(unittest.TestCase):
    def setUp(self):
        self.pin = pinned(NOW); self.pin.__enter__(); self.addCleanup(self.pin.__exit__, None, None, None)
        self.temp = tempfile.TemporaryDirectory(); self.addCleanup(self.temp.cleanup)
        self.store = machine_main.Store(Path(self.temp.name) / 'e.sqlite')
        self.app = object.__new__(machine_main.App); self.app.store = self.store
        self.app.config = {'accounts': [dict(x) for x in ACCOUNTS], 'timezone': 'Europe/Brussels', 'openclaw_state': self.temp.name + '/none.sqlite'}
        self.store.accounts = self.app.config['accounts']
        for name, value in (('background_pause', lambda s, **k: None), ('background_spaced', lambda s: True),
                            ('background_started', lambda s: None), ('preparation_gateway', lambda s, request: {}),
                            ('routine_spawn', lambda s, target, run_id: target(run_id))):
            p = patch.object(machine_main.App, name, value); p.start(); self.addCleanup(p.stop)
        self.prompts, self.queries = [], []
        self.plan = {'topics': [{'topic': 'software grants', 'from': ['C1'], 'area': 'work', 'why': 'funding',
                                 'queries': ['small software firm innovation grant']}]}
        self.judge = {'finds': [{'topic': 1, 'title': 'Apply for the regional innovation grant', 'why': 'It closes January 15 and fits the company size.',
                                 'sources': ['R1'], 'worth': 3}]}
        self.results = [GRANT, LISTICLE]
        self.app.discover_model = self.model
        self.app.discover_web_search = self.search
        with self.store.connect() as db:
            graph.ensure(db)

    def model(self, prompt):
        self.prompts.append(prompt)
        answer = self.plan if 'You pick what to look up' in prompt else self.judge
        return json.dumps(answer(prompt) if callable(answer) else answer)

    def search(self, query):
        self.queries.append(query)
        if isinstance(self.results, Exception):
            raise self.results
        return [dict(r) for r in self.results]

    # --- made-up context ---

    def project(self, name='Larkspur CRM rollout'):
        with self.store.connect() as db:
            db.execute('INSERT INTO projects(name,created_at,board_id) VALUES(?,?,1)', (name, ago(30)))

    def fact(self, text, about=None, source=None):
        with self.store.connect() as db:
            fid = db.execute('INSERT INTO facts(text,decision_id,created_at,source) VALUES(?,?,?,?)', (text, 'owner', ago(5), source)).lastrowid
            if about:
                db.execute('INSERT INTO fact_about(fact_id,node_id,by,created_at) VALUES(?,?,?,?)', (fid, about, 'owner', ago(5)))

    def todo(self, title, account='home', days=5, status='pending', key=None):
        with self.store.connect() as db:
            db.execute('INSERT INTO suggestions(id,dedupe_key,title,body,event_ids,account_ids,status,created_at) VALUES(?,?,?,?,?,?,?,?)',
                       (key or title, key or 'x:' + title, title, '', '[]', json.dumps([account]), status, ago(days)))

    def person(self, name):
        with self.store.connect() as db:
            db.execute('INSERT INTO graph_nodes(id,kind,name,strength,last_at,signals,gap_days,info) VALUES(?,?,?,?,?,?,?,?)',
                       ('p:' + name, 'person', name, 1.0, ago(1)[:10], 3, 10, '{}'))

    # --- running it ---

    def add(self):
        out = self.app.action('routine_template', {'key': 'discover'}, owner_dashboard=True)
        self.step()
        return out

    def step(self):
        for _ in range(3):  # the week's own run may be due too: one starts per step
            self.app.routines_step()
            with self.store.connect() as db:
                if not db.execute("SELECT 1 FROM routine_runs WHERE state='running'").fetchone():
                    break

    def again(self, days=7):
        """The next week's run: the clock moves on and Run now presses it."""
        with self.store.connect() as db:
            rid = routine_templates.live(db, 'discover')['id']
        self.pin.__exit__(None, None, None)
        self.pin = pinned(NOW + dt.timedelta(days=days)); self.pin.__enter__()
        self.prompts, self.queries = [], []
        self.app.action('routine_run_now', {'id': rid}, owner_dashboard=True)
        self.step()

    def todos(self):
        with self.store.connect() as db:
            return [dict(r) for r in db.execute("SELECT * FROM suggestions WHERE dedupe_key LIKE 'discover:%' ORDER BY created_at,title")]

    def last_run(self):
        with self.store.connect() as db:
            return dict(db.execute('SELECT * FROM routine_runs ORDER BY started_at DESC,rowid DESC LIMIT 1').fetchone())

    def plans(self):
        return [p for p in self.prompts if 'You pick what to look up' in p]

    def judges(self):
        return [p for p in self.prompts if 'You check what a web search found' in p]

    # --- the template ---

    def test_it_is_a_weekly_template_that_adds_with_one_tap(self):
        self.assertEqual(routine_templates.rule('discover'), 'weekly')
        for text in [routine_templates.TEMPLATES['discover'][k] for k in ('name', 'what', 'words')]:
            self.assertNotIn('—', text)
        out = self.add()
        self.assertEqual([t['added'] for t in out['templates'] if t['key'] == 'discover'], [True])

    def test_nothing_to_go_on_is_nothing_new_without_a_model(self):
        self.add()
        self.assertEqual(self.prompts, [])
        self.assertEqual(self.queries, [])
        self.assertEqual(self.last_run()['state'], 'nothing')

    # --- a find ---

    def test_a_find_is_one_quiet_work_todo_with_its_sources_and_why(self):
        self.project()
        self.add()
        self.assertEqual(self.queries, ['small software firm innovation grant'])
        [todo] = self.todos()
        self.assertEqual(todo['title'], 'Apply for the regional innovation grant')
        self.assertIn('It closes January 15', todo['body'])
        self.assertIn('Looked up for: software grants', todo['body'])
        self.assertEqual(suggestion_scope(todo['account_ids'], ACCOUNTS, todo['area']), 'work')
        with self.store.connect() as db:
            [event] = db.execute('SELECT kind,metadata FROM events WHERE id IN (SELECT value FROM json_each(?))', (todo['event_ids'],)).fetchall()
        self.assertEqual(event['kind'], 'routine.discover')
        self.assertEqual(json.loads(event['metadata'])['source_url'], 'https://fund.example/grants/2026')  # tracking marks dropped
        self.assertEqual(self.last_run()['state'], 'ready')
        self.assertIn('Larkspur CRM rollout', self.plans()[0])

    def test_maybe_worth_it_or_a_page_from_another_topic_is_no_todo(self):
        self.project()
        self.judge = {'finds': [{'topic': 1, 'title': 'Read about CRM trends', 'why': 'Interesting overview of the market.', 'sources': ['R2'], 'worth': 2},
                                {'topic': 1, 'title': 'Apply for the regional innovation grant', 'why': 'It closes soon.', 'sources': ['R9'], 'worth': 3}]}
        self.add()
        self.assertEqual(self.todos(), [])
        self.assertEqual(self.last_run()['state'], 'nothing')

    def test_nothing_worth_looking_up_ends_after_the_plan(self):
        self.project()
        self.plan = {'topics': []}
        self.add()
        self.assertEqual((len(self.plans()), self.judges(), self.queries), (1, [], []))
        self.assertEqual(self.last_run()['state'], 'nothing')

    def test_an_unreadable_plan_fails_the_run_and_searches_nothing(self):
        self.project()
        self.plan = lambda prompt: 'not json'  # noqa: E731
        self.app.discover_model = lambda prompt: 'Sorry, no.'
        self.add()
        self.assertEqual(self.queries, [])
        self.assertEqual((self.last_run()['state'], self.last_run()['error']), ('failed', 'no_result'))

    # --- no repeats ---

    def test_pages_read_once_and_a_find_never_twice(self):
        self.project()
        self.add()
        self.again(days=3)
        self.assertEqual(self.queries, [], 'the topic was looked up within RECHECK_DAYS')
        self.again(days=14)
        self.assertEqual(len(self.queries), 1)
        self.assertEqual(self.judges(), [], 'every page was read in the first run')
        self.results = [{**GRANT, 'url': 'https://news.example/grant-reminder'}]  # a new page about the same find
        self.again(days=21)
        self.assertEqual(len(self.judges()), 1)
        self.assertIn('Apply for the regional innovation grant', self.judges()[0], 'the judge sees what was found before')
        self.assertEqual(len(self.todos()), 1, 'a title like an earlier find is never a second to-do')

    # --- budget ---

    def test_searches_stop_at_the_runs_cap(self):
        self.project()
        self.plan = {'topics': [{'topic': f'topic {w}', 'from': ['C1'], 'area': 'work', 'why': 'x', 'queries': [f'{w} one', f'{w} two']}
                                for w in ('alpha', 'bravo', 'charlie')]}
        self.add()
        self.assertEqual(len(self.queries), discoveries.SEARCHES)

    def test_pages_are_cut_to_the_runs_token_budget_and_with_no_room_it_stops(self):
        self.project()
        self.results = [{'title': f'Page {n}', 'url': f'https://site{n}.example/p', 'description': 'word ' * 60} for n in range(5)]
        plan_tokens = []
        with patch.object(discoveries, 'RUN_TOKENS', 2150):
            self.add()
            plan_tokens.append(discoveries.tokens(self.plans()[0]))
            [judge] = self.judges()
            self.assertLessEqual(discoveries.tokens(judge) + plan_tokens[0] + 2 * discoveries.REPLY_TOKENS, 2150)
            self.assertIn('R1 ·', judge)
            self.assertNotIn('R5 ·', judge)
        with patch.object(discoveries, 'RUN_TOKENS', 1700):
            self.again(days=14)
            self.results = [{'title': f'Other {n}', 'url': f'https://other{n}.example/p', 'description': 'word ' * 60} for n in range(5)]
            self.again(days=28)
        self.assertEqual(self.judges(), [])
        with self.store.connect() as db:
            stopped = db.execute("SELECT state FROM routine_runs WHERE why LIKE '%budget%'").fetchall()
        self.assertEqual({r['state'] for r in stopped}, {'nothing'})  # pages cut for the budget were not read: they count as new later

    def test_a_busy_search_stops_searching_cleanly(self):
        self.project()
        self.results = openclaw_cli.SlotBusy('search', 1)
        self.add()
        self.assertEqual(len(self.queries), 1)
        self.assertEqual((self.todos(), self.last_run()['state']), ([], 'nothing'))
        with self.store.connect() as db:
            self.assertEqual(db.execute('SELECT count(*) FROM discover_topics').fetchone()[0], 0, 'not searched: looked up again next run')

    # --- Work and Personal ---

    def test_a_personal_topic_is_a_personal_todo_and_mixed_topics_are_dropped(self):
        self.project()
        self.todo('Find a running club near the new flat')
        self.plan = {'topics': [{'topic': 'running clubs', 'from': ['C2'], 'area': 'work', 'why': 'x', 'queries': ['running club city center']},
                                {'topic': 'grants and clubs', 'from': ['C1', 'C2'], 'area': 'work', 'why': 'x', 'queries': ['mixed query here']}]}
        self.judge = {'finds': [{'topic': 1, 'title': 'Join the Tuesday city running club', 'why': 'It meets near the new flat and takes new members.',
                                 'sources': ['R1'], 'worth': 3}]}
        self.add()
        self.assertEqual(self.queries, ['running club city center'])
        [todo] = self.todos()
        self.assertEqual(suggestion_scope(todo['account_ids'], ACCOUNTS, todo['area']), 'personal')
        self.assertEqual(json.loads(todo['account_ids']), ['home'])

    def test_a_work_find_without_a_work_account_is_no_todo(self):
        self.app.config['accounts'] = self.store.accounts = [dict(ACCOUNTS[0])]
        self.project()
        self.add()
        self.assertEqual((self.todos(), self.prompts, self.last_run()['state']), ([], [], 'nothing'), 'nothing to go on in Personal: no model')
        self.fact('Plays padel twice a week')
        self.again()
        self.assertEqual(self.todos(), [], 'a Work topic the model still picks has no account to go on')
        self.assertEqual(self.last_run()['state'], 'nothing')

    # --- what it reads and what goes out ---

    def test_teammates_shared_data_and_facts_about_people_never_reach_the_prompt(self):
        self.project()
        with self.store.connect() as db:
            shared_graph.ensure(db)
            db.execute('INSERT INTO team_records(fleet,member,rid,kind,body,at) VALUES(?,?,?,?,?,?)',
                       ('f1', 'm1', 'r1', 'project', json.dumps({'name': 'Teammate secret deal'}), ago(1)))
        self.todo('Teammate pipeline line', key='fleet-brief:abc')
        self.person('Dana Whitfield')
        self.fact('Dana Whitfield is moving to Lisbon', about='p:Dana Whitfield')
        self.fact('Prefers vendors with EU hosting', source='ai:Some AI')
        self.fact('Plays padel twice a week')
        self.add()
        prompt = self.plans()[0]
        for private in ('Teammate secret deal', 'Teammate pipeline line', 'Lisbon', 'EU hosting'):
            self.assertNotIn(private, prompt)
        self.assertIn('Plays padel twice a week', prompt)

    def test_queries_with_names_addresses_numbers_or_todo_words_never_go_out(self):
        self.project()
        self.person('Dana Whitfield')
        self.todo('Reply about the warehouse lease renewal terms', account='job')
        with self.store.connect() as db:
            names = discoveries.person_names(db)
        for bad in ('Dana Whitfield new job', 'Whitfield company news', 'grants for dana@larkspur.example', 'https://fund.example grants',
                    'call +32 470 12 34 56', 'invoice 4419822 status', 'one two three four five six seven eight nine'):
            self.assertEqual(discoveries.clean_query(bad, names), '', bad)
        self.assertEqual(discoveries.clean_query('small software firm innovation grant', names), 'small software firm innovation grant')
        self.plan = {'topics': [{'topic': 'leases', 'from': ['C2'], 'area': 'work', 'why': 'x',
                                 'queries': ['warehouse lease renewal terms', 'commercial lease rules 2027']},
                                {'topic': 'people', 'from': ['C1'], 'area': 'work', 'why': 'x', 'queries': ['Dana Whitfield lease']}]}
        self.add()
        self.assertEqual(self.queries, ['commercial lease rules 2027'])

    # --- feedback ---

    def test_not_needed_twice_mutes_a_topic_and_its_reasons_reach_the_plan(self):
        self.project()
        self.add()
        [first] = self.todos()
        with self.store.connect() as db:
            db.execute('UPDATE suggestions SET status=? WHERE id=?', (todo_states.REJECTED, first['id']))
            db.execute("INSERT INTO decisions(id,suggestion_id,choice,feedback,source,created_at) VALUES('d1',?,'reject','we never take subsidies','dashboard',?)",
                       (first['id'], ago(0)))
            discoveries.found(db, 'gone', 1, 'Apply for the national export grant', ago(0))
            db.execute("INSERT INTO suggestions(id,dedupe_key,title,body,event_ids,account_ids,status,created_at) VALUES('gone','discover:gone','t','','[]','[]',?,?)",
                       (todo_states.REJECTED, ago(0)))
        self.results = [{**GRANT, 'url': 'https://fund.example/other'}]
        self.again(days=14)
        self.assertIn('we never take subsidies', self.plans()[0])
        self.assertIn('never again', self.plans()[0])
        self.assertEqual(self.queries, [], 'a muted topic is never looked up again')

    def test_a_test_run_shows_its_finds_and_keeps_nothing(self):
        self.project()
        self.add()
        with self.store.connect() as db:
            rid = routine_templates.live(db, 'discover')['id']
            db.execute('DELETE FROM discover_topics')
            db.execute('DELETE FROM discover_seen')
            db.execute('DELETE FROM discover_finds')
        self.judge['finds'][0]['title'] = 'Enter the regional startup award'
        self.app.action('routine_try', {'id': rid, 'words': routine_templates.TEMPLATES['discover']['words']}, owner_dashboard=True)
        self.app.routines_step()
        run = self.last_run()
        self.assertTrue(run['period'].startswith('test:'))
        self.assertIn('Enter the regional startup award', run['result'])
        self.assertEqual([t['title'] for t in self.todos()], ['Apply for the regional innovation grant'])
        with self.store.connect() as db:
            self.assertEqual([db.execute(f'SELECT count(*) FROM {t}').fetchone()[0] for t in ('discover_topics', 'discover_seen', 'discover_finds')], [0, 0, 0])


if __name__ == '__main__':
    unittest.main()
