"""Someone asked about by what they are to the owner, when nobody has that label ("my plumber"): who it may be from the messages, never as
sure, and the likely people to pick from (machine/search/ask.py, machine/app/search_ask.py search_ask_maybe)."""
import json
import re
import unittest

from machine.search import ask as search_ask
import test_graph as tg
from machine.graph import core as graph
from test_search_ask import PersonAndDays, SearchAsk, home_chat, work_mail


class AskWho(unittest.TestCase):
    add, graph, ask = tg.Graph.add, PersonAndDays.graph, SearchAsk.ask

    def setUp(self):
        SearchAsk.setUp(self)
        self.add(work_mail(3, 'Otto Finn <otto@finnpipes.example>', 'Leak', 'I fix the leaking pipe on Thursday at 8. Finn Plumbing'),
                 work_mail(4, 'Shop News <news@shop.example>', 'Plumbing week', 'Every plumber loves these offers. Unsubscribe here.'),
                 home_chat(2, 'Tilda Moor', 'My plumber comes tomorrow, finally!'))
        self.graph()
        self.plan = {**self.plan, 'person': 'my plumber', 'called': 'relation', 'about': 'coming', 'signs': ['plumber', 'plumbing']}

    def numbers(self):
        """{name: its number} of the people the turn may pick from."""
        line = next(x for x in self.prompts[-1].splitlines() if x.startswith('Who “my plumber” is'))
        return {name: ord(x) - 64 for x, name in re.findall(r'([A-J]) = ([^(;,.]+?)(?= \(|;|,|\.)', line)}

    def test_who_it_may_be_is_asked_with_the_likely_people(self):
        self.reply = 'I do not know yet who that is. [0]\nWHO A | Who is your plumber? | plumber\nABOUT 0'
        found = self.ask('when does my plumber come?')
        self.assertIn('Otto Finn', self.numbers())
        first = next(n for n, i in self.numbers().items() if i == 1)
        self.assertEqual(found['who']['ask'], 'Who is your plumber?')
        self.assertEqual([(p['name'], p['role']) for p in found['who']['people']], [(first, 'plumber')])
        self.assertNotIn('WHO', found['answer'])
        self.assertNotIn('Nothing in their mail', self.prompts[-1])  # never told that nothing is from or with them

    def test_what_tells_it_without_knowing_who_that_is(self):
        """ "When is my dentist appointment": a to-do says when, and nobody has to know who the dentist is."""
        self.reply = 'The plumber comes on Thursday at 8 [T1].\nWHO 0'
        with self.store.connect() as db:
            db.execute("INSERT INTO suggestions(id,dedupe_key,title,body,event_ids,account_ids,status,created_at) VALUES('t','t','Clear the sink for the plumber','Thursday at 8.','[]','[\"work\"]','pending',?)",
                       (tg.NOW.isoformat(),))
        found = self.ask('when does my plumber come?')
        self.assertEqual((found['answer'], [m['id'] for m in found['memory']]), ('The plumber comes on Thursday at 8.', ['t']))
        self.assertIn('need not be known when a to-do of theirs (T)', self.prompts[-1])
        self.assertNotIn('who', found)
        self.plan = {**self.plan, 'person': 'my hairdresser', 'about': 'Thursday sink', 'signs': ['hairdresser', 'haircut']}
        self.ask('when do I see my hairdresser on Thursday?')
        self.assertNotIn('Clear the sink', self.prompts[-1])  # the same day, someone else

    def test_picked_once_it_is_known(self):
        self.reply = 'I do not know yet who that is. [0]\nWHO A, B, C | Who is your plumber? | plumber'
        found = self.ask('when does my plumber come?')
        otto = next(p for p in found['who']['people'] if p['name'] == 'Otto Finn')
        self.app.action('graph_role', {'node_id': otto['id'], 'role': otto['role']}, owner_dashboard=True)
        self.plan = {**self.plan, 'labels': {'plumber': 'plumber'}, 'means': 'plumber', 'signs': []}
        self.reply = 'Otto comes on Thursday at 8 [1].'
        found = self.ask('when does my plumber come?')
        self.assertIn('The list: plumber.', self.plans[-1])
        self.assertNotIn('who', found)
        self.assertEqual([s['title'] for s in found['sources']], ['Leak'])

    def test_a_label_someone_has_stays(self):
        with self.store.connect() as db:
            node = db.execute("SELECT id FROM graph_nodes WHERE name='Otto Finn'").fetchone()[0]
            graph.set_role(db, node, 'Friend', 'owner', tg.NOW.isoformat())
        self.reply = 'I do not know yet who that is. [0]\nWHO A, B, C | Who is your plumber? | plumber'
        who = self.ask('when does my plumber come?')['who']
        roles = {p['name']: p['role'] for p in who['people']}
        self.assertEqual(who['as'], 'plumber')  # what a pick adds, the same words on every row
        self.assertEqual(roles['Otto Finn'], 'Friend, plumber')
        self.assertIn('set as Friend to them', self.prompts[-1])

    def test_only_people_and_messages_of_the_area_in_view(self):
        self.reply = 'I do not know yet who that is. [0]\nWHO A | Who is your plumber? | plumber'
        self.ask('when does my plumber come?', 'personal')
        self.assertNotIn('Otto Finn', self.prompts[-1])
        self.assertNotIn('Finn Plumbing', self.prompts[-1])
        self.ask('when does my plumber come?', 'work')
        self.assertIn('Otto Finn', self.prompts[-1])
        self.assertNotIn('Tilda Moor', self.prompts[-1])

    def test_nobody_likely_is_no_one_to_pick(self):
        self.reply = 'I do not know yet who that is. [0]\nWHO 0 | Who is your plumber? | plumber'
        self.assertNotIn('who', self.ask('when does my plumber come?'))
        self.reply = 'I do not know yet who that is. [0]\nWHO J | Who is your plumber? | plumber'  # no such number
        self.assertNotIn('who', self.ask('when does my plumber come?'))

    def test_what_was_read_only_to_weigh_someone_is_no_result(self):
        self.plan = {**self.plan, 'about': 'tulips'}  # nothing here has it
        self.reply = 'I do not know yet who that is. [0]\nWHO 0 | Who is your plumber? | plumber\nABOUT 1, 2'
        self.assertEqual(self.ask('what did my plumber say about the tulips?').get('messages'), [])
        self.reply = 'I do not know yet who that is. [0]\nWHO A | Who is your plumber? | plumber\nABOUT 1, 2'
        self.assertTrue(self.ask('what did my plumber say about the tulips?').get('messages'))

    def test_the_one_the_answer_names_is_the_one_to_pick(self):
        self.reply = 'Probably Otto Finn: he comes on Thursday at 8 [1].\nWHO A, B, C | Who is your plumber? | plumber'
        self.assertEqual([p['name'] for p in self.ask('when does my plumber come?')['who']['people']], ['Otto Finn'])

    def test_a_name_is_never_asked_about(self):
        self.plan = {**self.plan, 'person': 'Otto Finn', 'called': 'name'}
        self.reply = 'Otto comes on Thursday at 8 [1].'
        self.ask('when does Otto Finn come?')
        self.assertNotIn('It may be one of these people', self.prompts[-1])

    def test_the_turn_s_line(self):
        for line, who in (('WHO B, A | Who is it? | Doctor', ([2, 1], 'Who is it?', 'Doctor')), ('**WHO:** A', ([1], '', '')), ('WHO 0 | Wie is je arts?', ([], 'Wie is je arts?', ''))):
            for reply in (f'Probably Ann.\n{line}\nABOUT 0', f'Probably Ann.\nABOUT 0\n{line}', f'Probably Ann. {line}\nABOUT 1, S1'):
                got = search_ask.parse(reply, [])
                self.assertEqual((got['answer'], (got['who']['may'], got['who']['ask'], got['who']['role'])), ('Probably Ann.', who), reply)
        self.assertEqual(search_ask.parse('She works at the WHO [1].', [{k: '' for k in ('id', 'kind', 'title', 'from', 'at')}])['answer'], 'She works at the WHO.')
        self.assertEqual(json.dumps(search_ask.parse_plan('{"question": true, "signs": ["a", "a", 3, "b c"]}')['signs']), '["a", "b c"]')


if __name__ == '__main__':
    unittest.main()
