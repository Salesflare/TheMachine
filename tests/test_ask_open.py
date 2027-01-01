"""Ask about what is open (machine/app/ask_open.py): who they still wait for, and what they still have to do or who waits for them, from the last word of
each conversation, open promises and to-dos; and only when the first turn says so, never for a question about someone or something."""
import json
import unittest

from machine.search import ask as search_ask
import test_graph as tg
import test_search_ask as ts
import timeutil

ME = 'Sam <sam@acme.example>'


class AskOpen(unittest.TestCase):
    add, ask = tg.Graph.add, ts.SearchAsk.ask

    def setUp(self):
        ts.SearchAsk.setUp(self)
        self.add(ts.work_mail(6, ME, 'Crates', 'What would 200 crates cost?', 'crates'), ts.work_mail(9, ME, 'Logo', 'Can you send the logo?', 'logo'),
                 ts.work_mail(8, 'Theo Brandt <theo@studio.example>', 'Re: Logo', 'Here it is.', 'logo'), ts.work_mail(45, ME, 'Old one', 'Any news?', 'old'))
        with self.store.connect() as db:
            ids = {r['title']: r['id'] for r in db.execute('SELECT id,title FROM events')}
            for direction, who, what, status in (('mine', 'Nora Beck', 'send the program', 'open'), ('mine', 'Carla Nunez', 'send the invoice', 'kept'), ('theirs', 'Kofi Mensah', 'send the numbers', 'open')):
                db.execute('INSERT INTO promises(direction,who,what,check_at,event_id,account_id,status,created_at,updated_at) VALUES(?,?,?,?,?,?,?,?,?)',
                           (direction, who, what, timeutil.now(), ids['Lunch'], 'work', status, timeutil.now(), timeutil.now()))
        self.store.suggest('a', 'Renew the passport', 'It runs out.', [ids['Lunch']])
        self.store.suggest('b', 'Get the lease back', 'You sent it.', [ids['Lunch']])
        with self.store.connect() as db:
            db.execute("UPDATE suggestions SET status='prepared',outcome=? WHERE title='Get the lease back'", (json.dumps({'state': 'waiting', 'waiting_on': 'Stan Ortiz'}),))

    def asked(self, side, area=None, **plan):
        self.plan = {'question': True, 'open': side, **plan}
        self.ask('wie is er nog aan zet?', area)
        return self.prompts[-1]

    def has(self, prompt, there, gone):
        for text in there:
            self.assertIn(text, prompt)
        for text in gone:
            self.assertNotIn(text, prompt)

    def test_who_they_still_wait_for(self):
        self.has(self.asked('theirs'), ('200 crates', 'Kofi Mensah to the owner', 'Get the lease back', 'waits on someone else: Stan Ortiz'),
                 ('send the logo?', 'Here it is', 'Any news?', 'Lunch on Friday', 'Nora Beck', 'Renew the passport'))
        self.assertEqual(self.lookups, [])  # no older mail is looked for: it is all here

    def test_what_they_still_have_to_do(self):
        self.has(self.asked('mine'), ('Here it is', 'Lunch on Friday', 'the owner to Nora Beck', 'Renew the passport', 'land at noon'),
                 ('200 crates', 'Any news?', 'Kofi Mensah', 'Carla Nunez', 'Get the lease back'))

    def test_only_of_the_area_in_view(self):
        self.has(self.asked('mine', 'personal'), ('land at noon',), ('Here it is', 'Nora Beck', 'Renew the passport'))

    def test_with_nothing_open_the_answer_says_so(self):
        with self.store.connect() as db:
            db.execute('DELETE FROM promises')
            db.execute("UPDATE suggestions SET status='done'")
            db.execute("UPDATE events SET occurred_at='2020-01-01T00:00:00+00:00' WHERE title='Crates'")
        self.plan = {'question': True, 'open': 'theirs'}
        found = self.ask('wie is er nog aan zet?')
        self.assertEqual((found['answer'], found['sources'], self.prompts), ('I found nothing about it.', [], []))  # no turn for the answer

    def test_a_question_about_someone_or_something_is_looked_up_as_before(self):
        for more in ({'person': 'Kim'}, {'about': 'the workshop'}, {'person': 'self'}):
            self.assertIsNone(search_ask.parse_plan(json.dumps({'question': True, 'open': 'mine', **more}))['open'])
        self.assertIsNone(search_ask.parse_plan('{"question":true,"open":"all"}')['open'])
        self.assertEqual(search_ask.parse_plan('{"question":true,"open":"theirs"}')['open'], 'theirs')


if __name__ == '__main__':
    unittest.main()
