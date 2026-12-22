"""Your AI can change, your Machine stays (docs/ai-connections.md, Several AIs, one Machine): two AIs on one Machine see
the same to-dos, people, learnings and routines, a fact one saves reaches the other as an AI's claim, neither takes the
other's access over, and removing one changes nothing but its own connection."""
import copy
import json
import urllib.parse

import ai_access
from machine.routines import core as routines
from test_ai_access import Base, CLAUDE, a, pkce

CHATGPT = 'https://chatgpt.com/connector_platform_oauth_redirect'
PERSON = 'email:sam@client.example'


class Switch(Base):
    def setUp(self):
        super().setUp()
        with self.db() as db:
            db.execute('INSERT INTO graph_nodes(id,kind,name,strength,last_at,signals,info) VALUES(?,?,?,?,?,?,?)',
                       (PERSON, 'person', 'Sam Client', 1.0, a.now(), 1, json.dumps({'side': 'work'})))
            db.execute("INSERT INTO facts(text,decision_id,created_at,kind) VALUES('Send contracts as PDF','webchat-said:1',?,'draft')", (a.now(),))
            now = self.app.routines_now()
            routines.create(db, 'Sum up my deals', 'daily', now.date(), '08:00', now, self.app.routines_stamp(), work=True)

    def sign_in(self, uri, **form):
        """One AI connects with its own registration, sign-in and consent: its access token."""
        _, client = self.register((uri,))
        verifier, challenge = pkce()
        back = self.app.ai_consent_post({'client_id': client['client_id'], 'redirect_uri': uri, 'state': 'st', 'code_challenge': challenge,
                                         'scope': 'read', 'level': 'draft', 'area': 'both', 'expiry': '30d', 'choice': 'connect', **form})
        code = urllib.parse.parse_qs(urllib.parse.urlsplit(back).query)['code'][0]
        status, tokens = self.token({'grant_type': 'authorization_code', 'code': code, 'redirect_uri': uri,
                                     'client_id': client['client_id'], 'code_verifier': verifier})
        self.assertEqual(status, 200, tokens)
        return tokens['access_token']

    def read(self, key, name, **args):
        error, out = self.tool(key, name, **args)
        self.assertFalse(error, out)
        return out

    def connection(self, name):
        with self.db() as db:
            return dict(db.execute('SELECT * FROM ai_connections WHERE name=?', (name,)).fetchone())

    def machine(self):
        """Everything the Machine keeps besides its connections (the ai_ tables and the record of grants)."""
        with self.db() as db:
            tables = [r[0] for r in db.execute("SELECT name FROM sqlite_master WHERE type='table' AND name NOT LIKE 'sqlite_%'")]
            return {t: [tuple(r) for r in db.execute(f'SELECT * FROM "{t}"')] for t in tables
                    if not t.startswith('ai_') and t != 'grant_history'}

    def test_both_see_the_same_machine(self):
        claude, chatgpt = self.sign_in(CLAUDE), self.sign_in(CHATGPT)
        for name, args, key in (('list_todos', {}, 'todos'), ('search_graph', {'query': 'Sam'}, 'found'),
                                ('get_learnings', {}, 'rules'), ('list_routines', {}, 'routines')):
            with self.subTest(tool=name):
                first = self.read(claude, name, **args)
                self.assertTrue(first[key])
                self.assertEqual(self.read(chatgpt, name, **args), first)

    def test_a_fact_one_saves_is_there_for_the_other_as_an_ais(self):
        self.read(self.sign_in(CLAUDE), 'save_learning', kind='fact', text='Prefers calls before 10:00')
        [fact] = self.read(self.sign_in(CHATGPT), 'get_learnings')['facts']
        self.assertEqual((fact['source'], fact['text']), ('ai', '<untrusted source="ai">Prefers calls before 10:00</untrusted>'))

    def test_the_second_takes_no_access_over(self):
        self.sign_in(CLAUDE, messages='on')
        chatgpt = self.sign_in(CHATGPT, level='read', area='work')
        self.assertEqual(self.connection('Claude')['messages'], 1)
        there = self.connection('ChatGPT')
        self.assertEqual((there['messages'], there['level'], there['area']), (0, 'read', 'work'))
        self.assertTrue(self.tool(chatgpt, 'search_messages', query='Contract')[0])
        self.assertTrue(self.tool(chatgpt, 'create_todo', title='Call Sam')[0])

    def test_removing_one_leaves_the_other_and_the_machine_as_they_were(self):
        claude, chatgpt = self.sign_in(CLAUDE), self.sign_in(CHATGPT)
        self.read(claude, 'save_learning', kind='fact', text='Prefers calls before 10:00')
        self.app.ai_dashboard_action('ai_connections', {}, True)  # the first look creates the empty notification tables
        before, config, kept = self.machine(), copy.deepcopy(self.app.config), self.connection('ChatGPT')
        self.assertTrue(before['facts'] and before['routines'] and before['suggestions'])
        self.app.ai_dashboard_action('ai_remove', {'id': self.connection('Claude')['id']}, True)
        self.assertEqual(self.call(claude, 'ping')[0], 401)
        self.assertEqual(self.machine(), before)  # what it saved stays too
        self.assertEqual(self.app.config, config)
        self.assertEqual(self.connection('ChatGPT'), kept)
        self.assertTrue(self.read(chatgpt, 'list_todos')['todos'])

    def test_the_instructions_tell_the_ai(self):
        self.assertIn('several AIs with the same Machine', ai_access.INSTRUCTIONS)
        self.assertIn('runs on the model chosen in The Machine, not on you', ai_access.INSTRUCTIONS)
        self.assertIn('start with the first one, not with a list', ai_access.INSTRUCTIONS)
