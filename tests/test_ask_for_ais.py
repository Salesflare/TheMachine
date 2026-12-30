"""The `ask` tool for connected AIs (machine/app/ask_seen.py): Search's own Ask, reading only what the connection's own tools
give it. Each test puts something in the way of the question and looks at what the model was shown, not only at the answer.
All names and messages here are made up."""
import datetime as dt
import json
import sqlite3
import threading
from unittest.mock import patch

import timeutil
from machine import ai_access
from machine.app import ask_connections, ask_seen
from machine.search import ask as search_ask
from test_ai_access import Base, a

PLAN = {'question': True, 'person': '', 'called': 'name', 'said_by': 'both', 'from': None, 'to': None, 'about': 'cobalt'}


class AskForAIs(Base):
    def setUp(self):
        super().setUp()
        search_ask._asked.clear()
        self.plan, self.reply, self.prompts = dict(PLAN), 'It is there [1].', []
        self.app.ask_model = self.model
        self.app.mailbox_find = lambda *_: self.fail('a mailbox was searched')
        self.app.mailbox_keep = lambda got: self.fail('mail was kept')

    def model(self, _config, text):
        if text.startswith('Someone typed this'):
            self.prompts.append(('plan', text))
            return json.dumps(self.plan)
        self.prompts.append(('answer', text))
        return self.reply

    def bearer(self, area='both', messages=1):
        token = self.signed_in('read', area)[1]['access_token']
        with self.db() as db:
            db.execute('UPDATE ai_connections SET messages=? WHERE id=(SELECT id FROM ai_connections ORDER BY rowid DESC LIMIT 1)', (messages,))
        return token

    def mail(self, key, body, account='w', kind='gmail.message', title='Cobalt', sender='Ada Vos <ada@client.example>', **metadata):
        self.store.commit_page(account, {}, [{'account_id': account, 'source_id': key, 'kind': kind, 'title': title, 'body': body, 'occurred_at': a.now(),
                                              'deleted': False, 'metadata': {'thread_id': key, 'from': sender, **metadata}}], record_sync=False)
        with self.db() as db:
            return db.execute('SELECT id FROM events WHERE source_id=?', (key,)).fetchone()[0]

    def ask(self, token, question='What was said about the cobalt order?', **more):
        self.prompts.clear()
        return self.tool(token, 'ask', question=question, **more)

    def shown(self):
        return '\n'.join(text for _, text in self.prompts)

    def person(self, name, side, address):
        with self.db() as db:
            db.execute("INSERT INTO graph_nodes(id,kind,name,strength,signals,info) VALUES(?,'person',?,1,0,?)",
                       ('email:' + address, name, json.dumps({'side': side, 'emails': [{'value': address, 'by': 'Gmail'}]})))

    def test_an_answer_with_its_sources(self):
        event = self.mail('cobalt', 'The cobalt order ships on Friday.')
        wrong, out = self.ask(self.bearer())
        self.assertFalse(wrong, out)
        self.assertEqual(out['answer'], '<untrusted source="messages">It is there.</untrusted>')
        source, = out['sources']
        self.assertEqual((source['type'], source['id'], source['read']), ('message', event, 'read_thread'))
        self.assertIn('ships on Friday', source['line'])
        self.assertTrue(all(source[k].startswith('<untrusted') for k in ('who', 'title', 'line')))
        self.assertNotIn('missing', out)

    def test_only_its_area_is_read(self):
        self.mail('work', 'The cobalt order ships on Friday.')
        self.mail('home', 'Cobalt paint for the bedroom.', 'p')
        for area, seen, not_seen in (('work', 'ships on Friday', 'bedroom'), ('personal', 'bedroom', 'ships on Friday')):
            token = self.bearer(area)
            self.assertFalse(self.ask(token)[0])
            self.assertIn(seen, self.shown())
            self.assertNotIn(not_seen, self.shown())
            other = {'work': 'personal', 'personal': 'work'}[area]
            self.assertTrue(self.ask(token, area=other)[0])
            self.assertEqual(self.prompts, [])
        self.ask(self.bearer(), area='personal')  # one that has both, asked for one
        self.assertNotIn('ships on Friday', self.shown())

    def test_without_messages_only_the_lists_and_the_graph(self):
        self.mail('cobalt', 'The cobalt order ships on Friday.')
        self.store.suggest('w:cobalt', 'Confirm the cobalt pallets', 'Forty pallets.', [1], when='now', work=True)
        self.reply = 'You still have to confirm it [T1].'
        wrong, out = self.ask(self.bearer(messages=0), 'What about the cobalt pallets?')
        self.assertFalse(wrong, out)
        self.assertNotIn('ships on Friday', self.shown())
        self.assertIn('Forty pallets', self.shown())
        self.assertEqual([(s['type'], s['read']) for s in out['sources']], [('todo', 'get_todo')])
        self.assertIn('Messages is off', out['missing'])

    def test_someone_only_a_to_do_names(self):
        """No one in the Graph, and Messages off: the to-do says who they are. It was told to say that nothing was found."""
        event = self.mail('form', 'I will apply through the partner form.', title='Partners', sender='Nele Quist <nele@fernhill.example>')
        self.store.suggest('w:form', 'Waiting on Nele Quist: apply through the partner form', 'Check the draft and send it.', [event], when='now', work=True)
        self.reply = 'You are waiting for her to apply through the partner form [T1].'
        for asked, named in (('Nele Quist', True), ('Oona Brisk', False)):
            self.plan = {**PLAN, 'person': asked, 'about': ''}
            wrong, out = self.ask(self.bearer(messages=0), f'Who is {asked}, of the partner form?')
            self.assertFalse(wrong, out)
            self.assertEqual(f'What is given below names {asked}' in self.shown(), named)
            self.assertEqual(f'found nothing from or with {asked}' in self.shown(), not named)
            self.assertNotIn('I will apply', self.shown())
        # as Copilot asks it: the rest of the question is no reason to pass over a to-do that names her in full
        for asked, named in (('Nele Quist', True), ('Oona Quist', False)):
            self.plan = {**PLAN, 'person': asked, 'about': 'connection to Ben Ashdown', 'words': ['connection', 'relationship', 'Ben Ashdown']}
            wrong, out = self.ask(self.bearer(messages=0), f'Who is {asked}, and what is her connection to Ben Ashdown?')
            self.assertFalse(wrong, out)
            self.assertEqual([s['type'] for s in out['sources']], ['todo'] * named)

    def test_whoever_something_names_is_never_nothing_found(self):
        """Whatever kind of question the first turn takes it for. It took "her connection to <the owner>" for a relation, like "my doctor", and
        the rule for those made it say that nothing was found, over a to-do with her name."""
        event = self.mail('form', 'I will apply through the partner form.', title='Partners', sender='Nele Quist <nele@fernhill.example>')
        self.store.suggest('w:form', 'Waiting on Nele Quist: apply through the partner form', 'Check the draft and send it.', [event], when='now', work=True)
        self.mail('talk', 'Robin Achterberg brings the banners on Friday.', title='Fair')
        only = {'called': 'relation', 'means': 'partner', 'signs': ['partner']}
        for asked, messages, more, named in (('Nele Quist', 0, {}, True), ('Nele Quist', 0, only, True), ('Robin Achterberg', 1, {}, True), ('Robin Achterberg', 1, only, True),
                                             ('Robin Achterberg', 0, {}, False), ('Oona Brisk', 1, {}, False), ('my doctor', 1, only, False)):
            with self.subTest(asked, messages=messages, relation=bool(more)):
                self.plan = {**PLAN, 'person': asked, 'about': '', **more}
                self.ask(self.bearer(messages=messages), f'Who is {asked}?')
                shown = self.shown()
                self.assertEqual(f'What is given below names {asked}' in shown, named)
                told = shown.find('Say in one short sentence that you found nothing about it, as')
                self.assertTrue(told < 0 or not named or shown.find('a name of its own') < shown.find('When it is such a word') < told)
                if not more:
                    self.assertEqual(f'say only that you found nothing from or with {asked}' in shown, not named and bool(shown.count('Question:')))

    def test_the_owner_named_as_someone_else_is_the_one_asking(self):
        self.app.config['owner_name'] = 'Pat Lark'
        self.mail('talk', 'Robin Achterberg brings the banners on Friday.', title='Fair')
        self.plan = {**PLAN, 'person': 'Robin Achterberg', 'about': ''}
        for question, named in (('Who is Robin Achterberg, and what is their link to Pat Lark?', True), ('What did Pat say to Robin Achterberg?', False)):
            self.ask(self.bearer(), question)
            self.assertEqual(['Pat Lark' in text.replace(question, '') for _, text in self.prompts], [named, named])

    def test_someone_at_a_company_without_messages(self):
        """Messages is off as a rule: the prompt then says there are none, not that all of theirs follow. The company is no mailbox."""
        event = self.mail('price', 'Could you send annual pricing?', sender='Mila Underhay <mila@northwind-analytics.example>')
        self.person('Mila Underhay', 'work', 'mila@northwind-analytics.example')
        with self.db() as db:
            db.execute("INSERT INTO graph_nodes(id,kind,name,strength,signals,info) VALUES('org:northwindanalytics.example','org','Northwindanalytics',1,0,?)", (json.dumps({'side': 'work'}),))
            db.execute("UPDATE graph_nodes SET info=json_set(info,'$.org','org:northwindanalytics.example') WHERE id='email:mila@northwind-analytics.example'")
        self.store.suggest('w:price', 'Reply to Mila about pricing', 'Annual pricing for 25 seats.', [event], when='now', work=True)
        for place in ({}, *({'where': w, 'connections': [w]} for w in ('Northwind Analytics', 'at Northwind Analytics', 'with Mila Underhay at Northwind Analytics', 'Mila Underhay'))):
            self.plan = {**PLAN, 'person': 'Mila Underhay', 'about': '', **place}
            self.assertFalse(self.ask(self.bearer(messages=0), 'What is still open with Mila Underhay at Northwind Analytics?')[0])
            self.assertIn('Annual pricing for 25 seats', self.shown())
            self.assertIn('No messages are given here, so answer about Mila Underhay', self.shown())
            self.assertNotIn('The messages below', self.shown())
            self.assertNotIn('connections in view', self.shown())
        with self.db() as db:  # and one the Graph doesn't know the company of
            db.execute("UPDATE graph_nodes SET info=json_remove(info,'$.org') WHERE id='email:mila@northwind-analytics.example'")
        for asked, at in (('What is still open with Mila Underhay at Kestrel Energy?', 'at Kestrel Energy'), ('Wat staat er nog open met Mila Underhay (Kestrel)?', 'Kestrel'),
                          ('Was ist mit Mila Underhay von Kestrel Energy noch offen?', 'Kestrel Energy')):
            self.plan = {**PLAN, 'person': 'Mila Underhay', 'about': '', 'where': at, 'connections': [at]}
            self.assertFalse(self.ask(self.bearer(messages=0), asked)[0])
            self.assertIn('Annual pricing for 25 seats', self.shown(), asked)
        self.plan = {**PLAN, 'person': 'Mila Underhay', 'about': '', 'where': 'on my Yahoo', 'connections': ['Yahoo']}  # a mailbox that is not there still is
        self.ask(self.bearer(messages=0), 'What did Mila Underhay send on my Yahoo?')
        self.assertIn('“Yahoo” is none of the connections in view', self.shown())

    def test_a_company_with_the_name_of_a_mailbox_is_still_the_company(self):
        event = self.mail('price', 'Could you send annual pricing?', sender='Mila Underhay <mila@northwind-analytics.example>')
        self.person('Mila Underhay', 'work', 'mila@northwind-analytics.example')
        with self.db() as db:
            db.execute("INSERT INTO graph_nodes(id,kind,name,strength,signals,info) VALUES('org:northwindanalytics.example','org','Northwindanalytics',1,0,?)", (json.dumps({'side': 'work'}),))
            db.execute("UPDATE graph_nodes SET info=json_set(info,'$.org','org:northwindanalytics.example') WHERE id='email:mila@northwind-analytics.example'")
        self.store.suggest('w:price', 'Reply to Mila about pricing', 'Annual pricing for 25 seats.', [event], when='now', work=True)
        for picked in ([1], ['Northwind Analytics']):
            self.plan = {**PLAN, 'person': 'Mila Underhay', 'about': '', 'where': 'Northwind Analytics', 'connections': picked}
            self.assertFalse(self.ask(self.bearer('work', 0), 'What is still open with Mila Underhay at Northwind Analytics?')[0])
            self.assertIn('Annual pricing for 25 seats', self.shown())
            self.assertNotIn('They ask about the mailbox', self.shown())
        self.plan = {**self.plan, 'where': 'my mailbox Northwind Analytics', 'connections': [1]}
        self.ask(self.bearer('work', 0), 'What did Mila Underhay send to my mailbox Northwind Analytics?')
        self.assertIn('They ask about the mailbox', self.shown())

    def test_a_place_the_question_does_not_say_is_none(self):
        event = self.mail('cobalt', 'I will send the cobalt recap.')
        self.person('Ada Vos', 'work', 'ada@client.example')
        with self.db() as db:
            db.execute("INSERT INTO promises(account_id,event_id,direction,who,what,check_at,status,created_at,updated_at) VALUES('w',?,'mine','Ada Vos','send the cobalt recap',?,'open',?,?)",
                       (event, a.now(), a.now(), a.now()))
        for where in ('mail and chats', 'my mail'):
            self.plan = {**PLAN, 'person': 'Ada Vos', 'about': '', 'where': where, 'connections': [1]}
            self.ask(self.bearer('work', 0), 'What did I promise Ada Vos, and what is Ada getting me?')
            self.assertIn('send the cobalt recap', self.shown())
            self.assertNotIn('They ask about the mailbox', self.shown())
        self.ask(self.bearer('work', 0), 'What did I promise Ada Vos in my mail?')
        self.assertIn('They ask about the mailbox', self.shown())

    def test_a_mailbox_named_in_another_language_is_still_that_mailbox(self):
        self.mail('cobalt', 'Hello.')
        self.person('Ada Vos', 'work', 'ada@client.example')
        for question, where in (('Wat stuurde Ada Vos in mijn werkmail?', 'in mijn werkmail'), ('Que m’a envoyé Ada Vos dans ma boîte pro ?', 'dans ma boîte pro')):
            self.plan = {**PLAN, 'person': 'Ada Vos', 'about': '', 'where': where, 'connections': [1]}
            self.ask(self.bearer('work', 0), question)
            self.assertIn('They ask about the mailbox', self.shown(), question)
        two = [{'id': 'w', 'name': 'Gmail a', 'mail': True}, {'id': 'x', 'name': 'Gmail b', 'mail': True}]  # the place in the plan's own English
        self.assertFalse(ask_connections._made_up({'person': 'Ada Vos', 'where': 'my work mail', 'connections': [1]}, 'que m’a envoyé ada vos dans ma boîte pro ?', two))
        self.assertTrue(ask_connections._made_up({'person': 'Ada Vos', 'where': 'mail and chats', 'connections': [1, 2]}, 'what did i promise ada vos and paul?', two))

    def test_a_plan_that_came_out_broken_is_asked_for_once_more(self):
        event, broken = self.mail('price', 'Hello.', sender='Mila Underhay <mila@client.example>'), ['{"question":true,"signs":["en","")}']
        self.person('Mila Underhay', 'work', 'mila@client.example')
        self.store.suggest('w:price', 'Send the pricing', 'Annual pricing for 25 seats.', [event], when='now', work=True)
        self.plan, whole = {**PLAN, 'person': 'Mila Underhay', 'about': ''}, self.model
        self.app.ask_model = lambda config, text: (whole(config, text), broken.pop())[1] if broken and text.startswith('Someone typed this') else whole(config, text)
        self.assertFalse(self.ask(self.bearer(messages=0), 'What is still open with Mila Underhay?')[0])
        self.assertEqual([kind for kind, _ in self.prompts], ['plan', 'plan', 'answer'])
        self.assertIn('Annual pricing for 25 seats', self.shown())

    def test_what_is_open_comes_before_what_is_finished(self):
        """Finished to-dos with more of the question's words took all the room, and the open one was never read."""
        event = self.mail('price', 'Could you send the annual price?', sender='Mila Underhay <mila@client.example>')
        self.person('Mila Underhay', 'work', 'mila@client.example')
        for n in range(4):
            sid = self.store.suggest(f'w:prep-{n}', f'Prepare call {n} with Mila Underhay', 'What is still open with Mila Underhay: ' + 'the client asked about pricing and more. ' * 12, [event], when='now', work=True)['id']
            with self.db() as db:
                db.execute("UPDATE suggestions SET status='completed' WHERE id=?", (sid,))
        self.store.suggest('w:price', 'Send the annual price', 'For 25 seats.', [event], when='now', work=True)
        self.store.suggest('w:else', 'What is still open with the client', 'Someone else.', [self.mail('else', 'Hello.')], when='now', work=True)
        with self.db() as db:
            for n in range(6):
                db.execute("INSERT INTO promises(account_id,event_id,direction,who,what,check_at,status,created_at,updated_at) VALUES('w',?,'mine','Mila Underhay',?,?,?,?,?)",
                           (event, f'send what is still open {n}' if n else 'send the annual price', a.now(), 'kept' if n else 'open', a.now(), a.now()))
        self.plan = {**PLAN, 'person': 'Mila Underhay', 'about': ''}
        self.assertFalse(self.ask(self.bearer(messages=0), 'What is still open with Mila Underhay?')[0])
        shown = self.shown()
        self.assertRegex(shown, r'\[T1\][^\n]*Send the annual price')
        self.assertRegex(shown, r'\[T2\] To-do, done[^\n]*Prepare call')
        self.assertRegex(shown, r'\[P1\][^\n]*open[^\n]*send the annual price')
        self.assertRegex(shown, r'\[P2\][^\n]*marked done')
        self.assertLessEqual(len(shown), search_ask.PROMPT_CHARS)
        scored = [(100 + n, {'n': n, 'done': n > 2}) for n in range(9)] + [(5, {'n': 'word', 'done': False})]
        got = [x['n'] for _, x in ask_seen._open_first(scored, 5, lambda x: x['done'])]
        self.assertEqual(got, [2, 1, 0, 8, 7])
        self.assertEqual([x['n'] for _, x in ask_seen._open_first(scored[:1] + scored[-1:], 5, lambda x: x['done'])], [0, 'word'])

    def test_a_drafted_message_is_never_told_as_sent(self):
        """Only the send itself says sent: never the to-do's state, or a promise marked done."""
        event = self.mail('cobalt', 'Could you send the cobalt price?')
        draft = {'kind': 'email', 'account_id': 'w', 'to': ['ada@client.example'], 'subject': 'Cobalt', 'body': 'It is 40 euros.', 'revision': 'r1'}
        sid = self.store.suggest('w:cobalt', 'Send the cobalt price', 'Forty euros.', [event], when='now', work=True)['id']
        done = self.store.suggest('w:cobalt-2', 'Answer about the cobalt price', 'Forty euros.', [event], when='now', work=True)['id']
        with self.db() as db:
            db.execute("UPDATE suggestions SET status='prepared',next_action=? WHERE id=?", (json.dumps(draft), sid))
            db.execute("UPDATE suggestions SET status='completed',next_action=? WHERE id=?", (json.dumps(draft), done))
            db.execute("INSERT INTO promises(account_id,event_id,direction,who,what,check_at,status,created_at,updated_at) VALUES('w',?,'mine','Ada Vos','send the cobalt price',?,'kept',?,?)",
                       (event, a.now(), a.now(), a.now()))
        token = self.bearer()
        self.ask(token, 'What is open about the cobalt price?')
        self.assertIn('To-do, open, its message is drafted, not sent, from', self.shown())
        self.assertRegex(self.shown(), r'To-do, done, no longer open[^:]*: <<<Answer about')
        self.assertIn('done alone is no sign of that', self.shown())
        self.assertNotIn('its message was sent on 2', self.shown())
        settled = self.tool(token, 'list_promises', status='settled')[1]
        self.assertIn('does not show that a message was sent', settled['note'])
        with self.db() as db:
            db.execute("INSERT INTO action_jobs(id,suggestion_id,approval_id,revision,payload,status,created_at,updated_at,source,rfc_message_id) VALUES('j',?,'x','r1',?,'sent',?,?,'dashboard','')",
                       (sid, json.dumps(draft), a.now(), '2026-12-22T09:00:00+00:00'))
        self.ask(token, 'What is open about the cobalt price?')
        self.assertIn('its message was sent on 2026-12-22', self.shown())
        for state, said in (('scheduled', 'planned, not sent yet'), ('sending', 'not sent yet'), ('not_confirmed', 'not known'), ('failed', 'not sent'), ('cancelled', 'not sent')):
            self.assertIn(said, ask_seen.standing({'status': 'prepared', 'draft': {'sent': False, 'state': state}}))
        self.assertEqual(ask_seen.standing({'status': 'needs_you'}), 'needs you')

    def test_a_promise_that_was_kept_is_never_called_open(self):
        event = self.mail('cobalt', 'I will send the cobalt recap.')
        with self.db() as db:
            for what, status in (('send the cobalt recap', 'kept'), ('send the cobalt price', 'open'), ('bring the cobalt sample', 'dropped')):
                db.execute("INSERT INTO promises(account_id,event_id,direction,who,what,due,check_at,status,created_at,updated_at) VALUES('w',?,'mine','Ada Vos',?,'2027-03-01',?,?,?,?)",
                           (event, what, a.now(), status, a.now(), a.now()))
        self.assertFalse(self.ask(self.bearer(), 'Did I send the cobalt recap and price, or bring the cobalt sample?')[0])
        for line in (r'marked done on [\d-]{10}, no longer open: <<<send the cobalt recap', 'open, due 2027-03-01: <<<send the cobalt price', r'marked dropped on [\d-]{10}, no longer owed: <<<bring the cobalt sample'):
            self.assertRegex(self.shown(), 'Promise by the owner to Ada Vos, ' + line)

    def test_what_is_kept_out_of_its_tools_never_reaches_the_model(self):
        self.mail('fine', 'The cobalt order ships on Friday.')
        self.mail('code', 'Your verification code is 482913. Cobalt bank.', title='Your verification code')
        self.mail('excluded', 'Cobalt salary talk.', sender='hr@client.example')
        self.mail('private', 'Cobalt diagnosis.')
        self.app.config['accounts'][0]['exclude'] = [{'senders': ['hr@client.example']}]
        self.app.config['accounts'] += [{'id': 'b', 'service': 'browser'}, {'id': 'coding:local', 'service': 'coding'}]
        self.mail('page', 'Cobalt poisoning symptoms', 'b', 'browser.visit')
        with self.db() as db:
            db.execute("INSERT INTO facts(text,decision_id,suggestion_id,created_at,kind) VALUES('Cobalt order is a secret passion.','owner-note',?,?,'fact')", (self.work_card, a.now()))
            a.shared_graph.ensure(db)
            db.execute("INSERT INTO share_threads(thread,verdict,at) VALUES('gm:private','sensitive',?)", (a.now(),))
        self.app.mailbox_find = lambda *_: ([], {})
        self.app.search_ask('What was said about the cobalt order?')  # the owner's own Ask does read these
        for there in ('482913', 'diagnosis', 'secret passion'):
            self.assertIn(there, self.shown())
        for token in (self.bearer(), self.bearer('work')):
            self.assertFalse(self.ask(token)[0])
            self.assertIn('ships on Friday', self.shown())
            for gone in ('482913', 'salary', 'diagnosis', 'poisoning', 'secret passion'):
                self.assertNotIn(gone, self.shown())

    def test_a_person_of_the_other_area_is_not_named(self):
        self.person('Mila Sterk', 'personal', 'mila@home.example')
        self.plan = {**PLAN, 'person': 'Mila Sterk', 'about': ''}
        self.reply = 'NONE'
        wrong, out = self.ask(self.bearer('work'), 'Who is Mila?')
        self.assertNotIn('Sterk', json.dumps(out))
        self.assertNotIn('Sterk', self.prompts[-1][1] if self.prompts[-1][0] == 'answer' else '')

    def test_a_connection_it_does_not_see_is_not_called_unconnected(self):
        self.plan = {**PLAN, 'about': '', 'connections': ['pat@home.example']}
        self.ask(self.bearer('work'), 'Anything new in pat@home.example?')
        self.assertNotIn('is not connected', self.shown())

    def test_one_question_at_a_time_and_a_daily_limit(self):
        self.mail('cobalt', 'The cobalt order ships on Friday.')
        token, go, started = self.bearer(), threading.Event(), threading.Event()
        real = self.model
        self.app.ask_model = lambda config, text: (started.set(), go.wait(10), real(config, text))[2]
        got = []
        first = threading.Thread(target=lambda: got.append(self.tool(token, 'ask', question='What about the cobalt order?')))
        first.start()
        started.wait(10)
        wrong, said = self.tool(token, 'ask', question='And the cobalt price?')
        go.set()
        first.join()
        self.assertEqual((wrong, said, got[0][0]), (True, ask_seen.BUSY, False))
        with patch.object(ai_access, 'ASKS_PER_DAY', 1):
            wrong, said = self.ask(token)
        self.assertTrue(wrong)
        self.assertIn('questions in the last day', said)
        self.assertEqual(self.prompts, [])

    def test_connected_ais_leave_the_owner_room_to_ask(self):
        self.mail('cobalt', 'The cobalt order ships on Friday.')
        token = self.bearer()
        with patch.object(ask_seen, 'PER_HOUR', 1):
            self.assertFalse(self.ask(token)[0])
            self.assertEqual(self.ask(self.bearer()), (True, ask_seen.FULL))  # together, whichever of them asks
        self.assertEqual(search_ask._asked, [])  # none of the owner's own hour
        self.app.mailbox_find = lambda *_: ([], {})
        self.assertIn('answer', self.app.search_ask('What was said about the cobalt order?'))

    def test_a_failed_question_counts_and_is_in_before_it_starts(self):
        self.mail('cobalt', 'The cobalt order ships on Friday.')
        token, lines = self.bearer(), []

        def outcomes():
            with self.db() as db:
                return [r[0] for r in db.execute("SELECT outcome FROM ai_activity WHERE tool='ask'")]

        def fails(config, text):
            lines.append(outcomes())
            raise search_ask.Unavailable('failed')
        self.app.ask_model = fails
        self.assertTrue(self.ask(token)[0])
        self.assertEqual((lines[0], outcomes()), (['tried'], ['tried']))
        self.app.ask_model = self.model
        with patch.object(ai_access, 'ASKS_PER_DAY', 1):
            self.assertIn('questions in the last day', self.ask(token)[1])
        self.assertFalse(self.ask(token)[0])
        self.assertEqual(outcomes()[-1], 'ok')

    def test_a_meeting_passcode_is_out_before_the_model_reads_it(self):
        self.mail('cobalt', 'Cobalt review. ' + 'We go through the order. ' * 60 + 'Meeting ID: 812 3456 7890 Passcode: 551204')
        self.mail('short', 'Cobalt call. Meeting ID: 812 3456 7890 Passcode: 551204', title='Cobalt call')
        self.assertFalse(self.ask(self.bearer())[0])
        self.assertIn('Meeting ID', self.shown())
        self.assertNotIn('551204', self.shown())

    def test_what_it_may_not_see_takes_no_place_in_the_search(self):
        self.mail('fine', 'The order for the client, with the cobalt in it, ships on Friday after the last check of the pallets.', title='Order')
        self.app.config['accounts'][0]['exclude'] = [{'senders': ['hr@client.example']}]
        for n in range(30):  # closer matches, and newer
            self.mail(f'out{n}', 'Cobalt cobalt.', sender='hr@client.example')
        day = timeutil.clock(timeutil.local_tz()).date().isoformat()
        for plan in (PLAN, {**PLAN, 'about': '', 'from': day, 'to': day}):
            self.plan = plan
            with patch('machine.app.search_ask.PERSON_ROWS', 10):
                self.assertFalse(self.ask(self.bearer('work'))[0])
            self.assertIn('ships on Friday', self.shown())

    def test_coding_chats_are_never_searched(self):
        self.mail('cobalt', 'The cobalt order ships on Friday.')
        with patch('machine.sources.coding_chats.account_ids', lambda *_: self.fail('coding chats were looked up')):
            self.assertFalse(self.ask(self.bearer())[0])

    def test_it_cannot_write(self):
        seen = ask_seen.Seen.__new__(ask_seen.Seen)
        seen.__dict__.update(_app=self.app, allowed=lambda db: None, visible=lambda db: None)
        with self.assertRaisesRegex(sqlite3.OperationalError, 'readonly'), ask_seen.SeenStore(self.store, seen).connect() as db:
            db.execute('UPDATE events SET analyzed_version=version')
        with self.db() as db:  # and the next one can
            db.execute('UPDATE events SET analyzed_version=version')

    def test_access_taken_away_stops_it(self):
        self.mail('cobalt', 'The cobalt order ships on Friday.')
        for sql in ("UPDATE ai_connections SET level='off'", 'UPDATE ai_connections SET messages=0', "UPDATE ai_connections SET area='work'"):
            token, turns = self.bearer(), []

            def model(config, text):
                turns.append(text)
                with self.db() as db:
                    db.execute(sql)
                return self.model(config, text)
            self.app.ask_model = model
            found = []
            real = self.store.events
            with patch.object(ask_seen.Seen, 'search_ask_early', lambda *_: None), \
                    patch.object(self.store, 'events', lambda *a, **k: (found.append(bool(turns)), real(*a, **k))[1]):
                self.assertTrue(self.ask(token)[0], sql)
            self.assertEqual((len(turns), any(found)), (1, False), sql)  # the first turn ran; nothing is read and no turn starts after it

    def test_messages_turned_off_while_it_answers(self):
        self.mail('cobalt', 'The cobalt order ships on Friday.')
        token = self.bearer()

        def model(config, text):
            with self.db() as db:
                db.execute('UPDATE ai_connections SET messages=0')
            return self.model(config, text)
        self.app.ask_model = model
        wrong, said = self.ask(token)
        self.assertTrue(wrong)
        self.assertNotIn('It is there', said)

    def test_the_calendar_of_the_days_asked_about(self):
        self.app.config['ai_calendar'] = True
        day = timeutil.clock(timeutil.local_tz()).date() + dt.timedelta(days=1)
        self.plan = {**PLAN, 'about': '', 'from': day.isoformat(), 'to': day.isoformat()}
        self.reply = 'You see Ada [E1].'
        event = {'id': 77, 'start': f'{day}T10:00+00:00', 'end': f'{day}T11:00+00:00', 'all_day': False, 'title': 'Cobalt review', 'with': [{'name': 'Ada Vos'}]}
        with patch.object(a.App, 'ai_tool_list_events', lambda *_: ({'events': [event, {'id': 78, 'private': True}]}, '')):
            wrong, out = self.ask(self.bearer(messages=0), 'What do I have tomorrow?')
        self.assertFalse(wrong, out)
        self.assertEqual([(s['type'], s['id']) for s in out['sources']], [('event', 77)])
        self.assertNotIn('E2', self.prompts[-1][1])

    def promise(self, key, what, settled=None):
        event = self.mail(key, f'{what}.', title=what)
        made = self.store.promise({'direction': 'theirs', 'event_id': event, 'who': 'Ada Vos', 'what': what})['id']
        if settled:
            later = self.mail(key + '-later', 'About that: all settled now.', title='Later')
            self.store.update_promise({'id': made, 'status': settled, 'reason': 'Ada wrote so', 'event_ids': [later]})

    def test_a_settled_promise_kept_from_it_leaves_the_others_in(self):
        self.promise('open', 'send the cobalt invoice')
        self.promise('hidden', 'send the cobalt lab results', settled='kept')
        with self.db() as db:
            a.shared_graph.ensure(db)
            db.execute("INSERT INTO share_threads(thread,verdict,at) VALUES('gm:hidden','sensitive',?)", (a.now(),))
        self.ask(self.bearer(), 'What did Ada promise about cobalt?')
        self.assertIn('Promise by Ada Vos to the owner, open, no date: <<<send the cobalt invoice>>>', self.shown())
        self.assertNotIn('lab results', self.shown())

    def test_a_settled_promise_is_not_called_open(self):
        self.promise('kept', 'send the cobalt invoice', settled='kept')
        self.promise('dropped', 'visit the cobalt mine', settled='dropped')
        self.ask(self.bearer(), 'What did Ada promise about cobalt?')
        self.assertRegex(self.shown(), r'Promise by Ada Vos to the owner, marked done on \d{4}-\d\d-\d\d, no longer open: <<<send the cobalt invoice>>>')
        self.assertRegex(self.shown(), r'Promise by Ada Vos to the owner, marked dropped on \d{4}-\d\d-\d\d, no longer owed: <<<visit the cobalt mine>>>')


if __name__ == '__main__':
    import unittest
    unittest.main()
