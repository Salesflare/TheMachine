"""The connector's tools on the owner's own surfaces (machine/owner_tools.py): one registry for MCP, Slack, Siri and the
Android assistant. A connector tool is on every surface or excluded with why; descriptions and guidance come from the
connector; the loop answers in one turn when no tool is needed, runs several calls at once, cuts what it reads, stops
after its rounds, and never sends."""
import json
import time
import unittest
from unittest import mock

from machine import ai_access
from machine import owner_tools, turn_steps

ALL = {'ai_calendar': True, 'ai_setup': True, 'ai_apps': True, 'ai_spoken_brief': True, 'linkedin_welcome': True, 'linkedin_sequences': True,
       'accounts': [{'id': 'n', 'service': 'notion'}, {'id': 'l', 'service': 'linkedin'}]}


class App:
    """The handlers a connected AI's calls reach (App.ai_tool), as stand-ins."""
    def __init__(self, replies, results=None):
        self.config, self.replies, self.prompts, self.calls = {}, list(replies), [], []
        self.results, self.looked = results or {}, []

    def turn(self, text):
        self.prompts.append(text)
        return self.replies.pop(0)

    def for_you(self):
        return [{'id': 'a' * 16}], 0

    def ask_tool(self, question, **_more):
        self.looked.append(question)
        return {'error': 'It couldn’t be looked up just now'}

    def bot_can_start(self, connection, sid):
        return sid == 'a' * 16

    def ai_tool(self, connection, name, args):
        self.calls.append((connection, name, args, time.monotonic()))
        if name == 'get_todo':
            raise ai_access.TodoUnavailable('No such to-do here')
        time.sleep(.2)
        return self.results.get(name, {'todos': [{'id': 'a' * 16, 'title': 'Book the venue'}]}), ''


class Registry(unittest.TestCase):
    def test_every_connector_tool_is_on_every_owner_surface_or_excluded_with_why(self):
        with mock.patch('machine.ai_access.feature_flags.on', return_value=True):
            listed = {t['name'] for t in owner_tools.listed(ALL)}
        for name in ai_access.TOOLS:
            self.assertTrue(name in listed or owner_tools.EXCLUDED.get(name, '').strip(), f'{name}: run it on the owner surfaces, or say why not in EXCLUDED')
            self.assertFalse(name in listed and name in owner_tools.EXCLUDED, name)
        self.assertEqual(set(owner_tools.EXCLUDED) - set(ai_access.TOOLS), set())  # no reason left for a tool that is gone
        self.assertEqual(set(owner_tools.SURFACES), {'chat', 'voice', 'slack', 'telegram', 'siri', 'android'})  # all of them ask through owner_tools.ask, with this one list

    def test_sends_stay_behind_the_owners_confirmation(self):
        for name in ('send_draft', *ai_access.PEOPLE_TOOLS):
            self.assertIn(name, owner_tools.EXCLUDED)

    def test_descriptions_and_guidance_are_the_connectors_own(self):
        tools = owner_tools.listed({})
        mcp = {t['name']: t for t in ai_access.tool_list(learnings=True, flags=ai_access.flags_on({}))}
        self.assertIs(tools[0], owner_tools.ASK)  # the one tool of these surfaces' own
        for t in tools[1:]:
            if t['name'] == 'create_todo':
                continue  # its area as told for these surfaces (class Area)
            schema = mcp[t['name']]['inputSchema']  # a search of theirs also takes Teams and iMessage
            self.assertEqual((t['description'], t['inputSchema']), (mcp[t['name']]['description'], ai_access.own_search(schema) if t['name'] == 'search_messages' else schema))
        names = {t['name'] for t in tools}
        text = owner_tools.prompt({}, 'slack', 'What is on my list?', names, tools)
        guide = json.loads(owner_tools.GUIDE.read_text(encoding='utf-8'))['instructions']
        for paragraph in guide.split('\n\n'):  # each paragraph kept whole, or left out for naming a tool these surfaces don't run
            named = set(owner_tools.TOOL_NAME.findall(paragraph)) & set(ai_access.TOOLS)
            self.assertEqual(paragraph in text, named <= names, paragraph[:60])
        self.assertIn('For what an email or chat said, call search_messages', text)
        self.assertNotIn('send_draft', text)
        for t in tools:
            self.assertIn(f"- {t['name']}: {t['description']}", text)

    def test_the_owners_grant_sees_every_area_with_messages(self):
        self.assertEqual(owner_tools.connection('slack'), {'id': 'owner:slack', 'name': 'Slack', 'area': 'both', 'messages': True, 'owner_surface': 'slack'})
        self.assertNotIn('owner_surface', ai_access.SCHEMA + str(ai_access.COLUMNS))  # never a stored connection's: only made in this process


class Area(unittest.TestCase):
    def test_a_new_to_do_takes_an_area_only_when_they_name_one(self):
        tool = next(t for t in owner_tools.listed(ALL) if t['name'] == 'create_todo')
        self.assertIn('Only when they name', tool['inputSchema']['properties']['area']['description'])
        self.assertNotIn('Only when they name', str(ai_access.TOOLS['create_todo']))  # connected AIs hear what they did


class Loop(unittest.TestCase):
    def test_a_message_that_needs_no_tool_costs_one_turn(self):
        app = App(['{"answer": "Hi! What can I look up?", "is": "question", "private": false}'])
        found = owner_tools.ask(app, 'slack', 'how are you', app.turn, first=('"is"', ['is: what it is']))
        self.assertEqual(found, {'answer': 'Hi! What can I look up?', 'is': 'question', 'private': False})
        self.assertEqual((len(app.prompts), app.calls), (1, []))
        self.assertIn('Your first reply also has these keys: "is".', app.prompts[0])
        work = App(['{"is": "work", "private": false}'])
        self.assertEqual(owner_tools.ask(work, 'slack', 'Draft a reply to Kim', work.turn, first=('"is"', [])), {'first': {'is': 'work', 'private': False}})

    def test_calls_in_one_round_run_together_and_their_results_come_back(self):
        app = App(['{"calls": [{"tool": "list_todos", "args": {}}, {"tool": "list_events", "args": {"days": 1}}, {"tool": "get_todo", "args": {"id": "x"}},'
                   ' {"tool": "send_draft", "args": {"id": "x"}}]}',
                   '{"answer": "1. <untrusted source=\\"messages\\">Book the venue</untrusted>"}'])
        with mock.patch('machine.ai_access.feature_flags.on', return_value=True):
            found = owner_tools.ask(app, 'siri', "what's on my to-do list", app.turn)
        self.assertEqual(found, {'answer': '1. Book the venue'})  # read without the marks
        # Calls in one round start together, so they reach the app in any order; never a send
        self.assertEqual(sorted(c[1] for c in app.calls), ['get_todo', 'list_events', 'list_todos'])
        starts = [c[3] for c in app.calls]
        self.assertLess(max(starts) - min(starts), .15)
        self.assertEqual({c[0]['area'] for c in app.calls}, {'both'})
        second = app.prompts[1]
        self.assertIn('1. list_todos: {"for_you":1,"todos":[{"id":"aaaaaaaaaaaaaaaa","title":"Book the venue"}]', second)
        self.assertIn('3. get_todo: {"error":"No such to-do here"}', second)
        self.assertIn('4. send_draft: {"error":"No tool send_draft here"}', second)
        # ...and their results come back in the order they were asked for
        order = [second.index(f'{n}. {tool}:') for n, tool in enumerate(('list_todos', 'list_events', 'get_todo', 'send_draft'), 1)]
        self.assertEqual(order, sorted(order))
        self.assertIn('a few short spoken sentences', app.prompts[0])

    def test_the_step_is_the_first_call_that_still_runs_then_what_came_of_them(self):
        app = App(['{"calls": [{"tool": "get_todo", "args": {"id": "' + 'b' * 16 + '"}}, {"tool": "list_events", "args": {}}, {"tool": "search_graph", "args": {"query": "Mila"}}]}', '{"answer": "Two."}'],
                  {'list_events': {'events': [{'title': 'A'}, {'title': 'B'}]}, 'search_graph': {'people': []}})
        seen = []
        with turn_steps.showing(lambda *step: seen.append(step)):
            owner_tools.ask(app, 'chat', 'When do I see mila?', app.turn)
        self.assertIn(('Reading your calendar', 'read'), seen)  # to-do gone at once: the calendar still runs
        self.assertEqual(seen[-1], ('Going through what I found: 2 events', 'compare'))
        seen.clear()
        with turn_steps.showing(lambda *step: seen.append(step)):
            turn_steps.tool('search_graph', {'query': 'Mila'}, 'When do I see mila?')
            turn_steps.tool('search_graph', {'query': 'Theo'}, 'When do I see mila?')
            turn_steps.tool('search_graph', ['odd'], 'When do I see mila?')
        self.assertEqual([w for w, _ in seen], ['Looking up Mila', *['Looking up people and projects'] * 2])

    def test_what_it_reads_is_cut_to_fit(self):
        big = {'todos': [{'id': str(n), 'title': 'x' * 200} for n in range(90)], 'total': 90}
        text = owner_tools.fit(big)
        self.assertLessEqual(len(text), owner_tools.CALL_CHARS)
        data = json.loads(text)
        self.assertEqual((data['total'], data['todos'][0]['id']), (90, '0'))
        self.assertEqual(len(data['todos']) + data['not_shown']['todos'], 90)
        marked = owner_tools.fit({'text': ai_access.untrusted('y' * 20000, 'email')})
        self.assertLessEqual(len(marked), owner_tools.CALL_CHARS)
        self.assertNotIn('yyy', marked)  # never cut mid-text, with its mark open
        self.assertIn('ask for less', json.loads(marked)['error'])

    def test_do_it_goes_to_the_surface_only_for_a_to_do_that_may_start(self):
        start = lambda sid: '{"calls": [{"tool": "do_todo", "args": {"id": "' + sid + '"}}]}'
        app = App([start('a' * 16)])
        self.assertEqual(owner_tools.ask(app, 'slack', 'do it', app.turn, hand=True), {'work_on': 'a' * 16})
        self.assertEqual(app.calls, [])
        app = App([start('b' * 16), '{"answer": "It is done already."}'])  # the tool itself says why not
        with mock.patch('machine.ai_access.feature_flags.on', return_value=True):
            self.assertEqual(owner_tools.ask(app, 'slack', 'do it', app.turn, hand=True), {'answer': 'It is done already.'})
        self.assertEqual([c[1] for c in app.calls], ['do_todo'])

    def test_only_marking_done_goes_without_a_second_yes(self):
        text = owner_tools.prompt({}, 'slack', 'Mark it done', set(), [])
        self.assertIn('any other confirmation a tool asks for stays', text)

    def test_a_long_answer_ends_after_a_whole_paragraph_and_says_there_is_more(self):
        parts = [f'{n}. ' + 'word ' * 90 + 'end.' for n in range(12)]
        got = owner_tools.clean('\n\n'.join(parts))
        self.assertLessEqual(len(got), owner_tools.ANSWER_CHARS)
        *kept, last = got.split('\n\n')
        self.assertEqual((kept, last), (parts[:len(kept)], 'There is more. Ask me for the part you need.'))
        self.assertGreater(len(kept), 4)
        self.assertEqual(owner_tools.clean('Short.'), 'Short.')
        one = owner_tools.whole('This is a sentence. ' * 300, 500, ' [rest]')
        self.assertTrue(one.endswith('a sentence. [rest]') and len(one) <= 500)
        self.assertGreater(len(owner_tools.whole('Here it is:\n\n' + 'This is a sentence. ' * 300, 500, ' [rest]')), 400)  # not the first line alone
        self.assertLessEqual(len(owner_tools.whole('x' * 900, 500, ' [rest]')), 500)
        self.assertEqual(owner_tools.whole('Short.', 500, ' [rest]', always=True), 'Short. [rest]')

    def test_it_stops_after_its_rounds_and_the_last_one_must_answer(self):
        calls = '{"calls": [{"tool": "list_todos", "args": {}}]}'
        app = App([calls] * owner_tools.ROUNDS)
        with self.assertLogs('personal-assistant', 'INFO') as logged:
            self.assertEqual(owner_tools.ask(app, 'slack', 'loop forever', app.turn), {'error': True, 'message': None})
        self.assertEqual(len(app.prompts), owner_tools.ROUNDS)
        self.assertIn('No more tool calls', app.prompts[-1])
        self.assertEqual(len(app.calls), owner_tools.ROUNDS - 1)  # what the last round still asks for is never run
        self.assertRegex(logged.output[-1], r'owner ask surface=slack outcome=no_answer rounds=\d calls=\d tools=[a-z_,]+ model_ms=\d+ tool_ms=\d+ total_ms=\d+ steps=[a-z_:.,\d]+ ask=-')
        self.assertNotIn('loop forever', ' '.join(logged.output))  # ids and numbers only, never words

    def test_a_small_models_answer_still_says_which_to_do_it_is_about(self):
        a, b = 'a' * 16, 'b' * 16
        look = json.dumps({'calls': [{'tool': 'get_todo', 'args': {'id': a}}]})
        for reply, answer, about in ((f'It is ready.","about":["{a}"]}}', 'It is ready.', [a]), (f'It is ready.  \nabout: {a}', 'It is ready.', [a]), ('It is ready."}', 'It is ready.', [a]),
                                     ('It is about time.', 'It is about time.', [a]), (json.dumps({'answer': f'See [it](https://machine.example/#card={b}).'}), f'See [it](https://machine.example/#card={b}).', [b]),
                                     (json.dumps({'answer': 'Nothing.', 'about': []}), 'Nothing.', None)):
            with self.subTest(reply=reply):
                app = App([look, reply])
                found = owner_tools.ask(app, 'chat', 'is it ready?', app.turn, about=True)
                self.assertEqual((found['answer'], found.get('about') or None), (answer, about))
                self.assertTrue(app.prompts[-1].endswith(owner_tools.NOW))

    def test_a_plain_reply_is_the_answer_and_a_failed_turn_says_why(self):
        app = App(['Paris.'])
        self.assertEqual(owner_tools.ask(app, 'slack', 'capital of France?', app.turn), {'answer': 'Paris.'})
        app = App([{'message': 'No AI is connected'}])
        self.assertEqual(owner_tools.ask(app, 'slack', 'capital of France?', app.turn), {'error': True, 'message': 'No AI is connected'})


if __name__ == '__main__':
    unittest.main()
