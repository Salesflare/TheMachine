"""The `ask` tool for connected AIs (machine/app/ask_seen.py): Search's own Ask, reading only what the connection's own tools
give it. Each test puts something in the way of the question and looks at what the model was shown, not only at the answer.
All names and messages here are made up."""
import datetime as dt
import json
import threading
from unittest.mock import patch

import timeutil
from machine import ai_access
from machine.app import ask_seen
from machine.search import ask as search_ask
from test_ai_access import Base, a

PLAN = {'question': True, 'person': '', 'called': 'name', 'said_by': 'both', 'from': None, 'to': None, 'about': 'cobalt'}


class AskForAIs(Base):
    def setUp(self):
        super().setUp()
        ask_seen._asked.clear()
        search_ask._asked.clear()
        self.plan, self.reply, self.prompts = dict(PLAN), 'It is there [1].', []
        self.app.ask_model = self.model
        self.app.mailbox_find = lambda *_: ([], {})
        self.app.mailbox_keep = lambda got: []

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
        self.app.mailbox_find = lambda *_: self.fail('the mailbox was searched')
        wrong, out = self.ask(self.bearer(messages=0), 'What about the cobalt pallets?')
        self.assertFalse(wrong, out)
        self.assertNotIn('ships on Friday', self.shown())
        self.assertIn('Forty pallets', self.shown())
        self.assertEqual([(s['type'], s['read']) for s in out['sources']], [('todo', 'get_todo')])
        self.assertIn('Messages is off', out['missing'])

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
        ask_seen._asked[:] = [ask_seen.time.monotonic()] * ask_seen.PER_HOUR
        self.assertEqual(self.ask(token), (True, ask_seen.FULL))
        self.assertIn('answer', self.app.search_ask('What was said about the cobalt order?'))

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


if __name__ == '__main__':
    import unittest
    unittest.main()
