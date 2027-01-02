"""Ask on the owner's own surfaces (machine/owner_tools.py's ASK, machine/app/ai_ask.py): in Slack, Telegram, with Siri and the
Android assistant a question about someone is read by Search's own Ask, once and beside the first turn; the list is short,
whole and counts as the app does; Do it starts only what do_todo may start. All names and messages here are made up."""
import concurrent.futures
import json
import threading
import time
import unittest
from unittest import mock

import test_graph as tg
import test_search_ask as ts

from machine import ai_access, jokes, locale_prefs, owner_tools, turn_steps

graph = tg.graph
PEOPLE = {'my brother': ('Brother', 'Ruben Smit <ruben@smit.example>', 'Trains', 'I take the train to Porto on Thursday evening.'),
          'my sister': ('Sister', 'Lotte Smit <lotte@smit.example>', 'Sunday', 'Can you bring dessert on Sunday? Finn can not have nuts.'),
          'my doctor': ('Doctor', 'Eva Maes <eva@praktijk.example>', 'Results', 'Your blood test is fine. Come back on April 8 at 9:15.')}


def address(sender):
    return 'email:' + sender.split('<')[1].rstrip('>')


class OwnerAsk(unittest.TestCase):
    add, graph = tg.Graph.add, ts.PersonAndDays.graph

    def setUp(self):
        ts.SearchAsk.setUp(self)
        self.add(*(ts.work_mail(3 + n, sender, title, body) for n, (_, sender, title, body) in enumerate(PEOPLE.values())))
        self.graph()
        with self.store.connect() as db:
            for label, sender, _, _ in PEOPLE.values():
                graph.set_role(db, address(sender), label, 'owner', tg.NOW.isoformat())
        self.by_name, self.turns, self.first, self.reply, self.who = '', [], '{"calls": [{"tool": "ask", "args": {"question": "x"}}]}', 'Thursday evening [1].', 'my brother'
        self.app.ask_model = self.model
        self.app.for_you = lambda: ([], 0)

    def model(self, _config, text):
        kind = 'loop' if text.startswith('You are The Machine, the owner') else 'plan' if text.startswith('Someone typed this') else 'answer'
        self.turns.append((kind, text))
        if kind == 'loop':
            return self.first
        if kind == 'plan' and self.by_name:
            return json.dumps({'question': True, 'person': self.by_name, 'called': 'name', 'said_by': 'both', 'from': None, 'to': None, 'about': ''})
        if kind == 'plan':
            return json.dumps({'question': True, 'person': self.who, 'called': 'relation', 'said_by': 'both', 'from': None, 'to': None, 'about': '',
                               'labels': [PEOPLE[self.who][0]]})
        return self.reply

    def ask(self, surface, text, **more):
        self.turns.clear()
        return owner_tools.ask(self.app, surface, text, lambda t: self.model(None, t), **more)

    def kinds(self):
        return sorted(k for k, _ in self.turns)

    def test_a_brother_a_sister_and_a_doctor_on_every_surface(self):
        for surface in owner_tools.SURFACES:
            for who, (label, sender, _, body) in PEOPLE.items():
                self.who = who
                found = self.ask(surface, f'What did {who} say last?')
                self.assertEqual(found['answer'].replace(' [1]', ''), 'Thursday evening.', (surface, who))
                self.assertEqual(self.kinds(), ['answer', 'loop', 'plan'], (surface, who))  # its answer is the answer: no turn to say it again
                read = next(t for k, t in self.turns if k == 'answer')
                self.assertIn(body, read)
                self.assertIn(f'“{who}” is {sender.split(" <")[0]}', read)

    def test_nothing_found_is_said_in_time(self):
        """A further look that hangs isn't waited for: Ask's own words say that there is nothing."""
        over, model = threading.Event(), self.model
        self.addCleanup(over.set)
        self.reply = 'I found nothing about the parking spots. [0]'

        def slow(config, text):
            if 'Round 1, you called' in text:
                over.wait(20)
            return model(config, text)
        self.app.ask_tool = lambda *_a, **_k: {'answer': 'I found nothing about the parking spots.', 'sources': [], 'missing': 'x'}
        with mock.patch.object(owner_tools, 'NOTHING_SECONDS', .1):
            found = owner_tools.ask(self.app, 'slack', 'What about the parking spots?', lambda t: slow(None, t))
        self.assertEqual(found['answer'], 'I found nothing about the parking spots.')

    def test_the_head_start_answers_where_a_list_had_nothing(self):
        """A bill is in no purchase, and Ask has it already: the next turn gets it, and it isn't looked up again."""
        replies, prompts = iter([{'calls': [{'tool': 'list_purchases', 'args': {'query': 'hosting'}}]}, {'answer': 'October, at 570.'}]), []
        turn = lambda text: (prompts.append(text), json.dumps(next(replies)))[1]  # noqa: E731
        for result, there in (({'purchases': []}, True), ({'purchases': [{'id': 'p1'}]}, False)):
            replies = iter([{'calls': [{'tool': 'list_purchases', 'args': {'query': 'hosting'}}]}, {'answer': 'October, at 570.'}])
            prompts.clear()
            with mock.patch.object(self.app, 'ai_tool', return_value=(result,)), mock.patch.object(owner_tools, 'listed', return_value=[
                    owner_tools.ASK, {'name': 'list_purchases', 'description': '', 'inputSchema': {'properties': {}}, 'annotations': {'readOnlyHint': True}}]), \
                    mock.patch.object(ai_access, 'check_args', side_effect=lambda _n, args, **_k: (args, None)), \
                    mock.patch.object(self.app, 'ask_tool', return_value={'answer': '570 in October.', 'sources': [{'type': 'message', 'id': 1}]}) as asked:
                owner_tools.ask(self.app, 'slack', 'In which month was hosting the most expensive?', turn)
            self.assertEqual(('570 in October.' in prompts[1], asked.call_count), (there, 1))

    def test_what_is_about_it_comes_along_when_nothing_answers(self):
        self.by_name, self.reply = 'Ruben Smit', 'I found nothing about what changed. [0]\nABOUT 1'
        found = self.app.ask_tool('What changed in the mail of Ruben Smit?', via=True)
        self.assertEqual((found['sources'], len(found['closest']), found['closest'][0]['read']), ([], 1, 'read_thread'))
        self.assertIn('closest', found['missing'])
        self.assertNotIn('closest', self.app.ask_tool('What changed in the mail of Ruben Smit?'), 'not for another AI')
        self.reply = 'I found nothing about what changed. [0]\nABOUT 0'
        self.assertNotIn('closest', self.app.ask_tool('What changed in the mail of Ruben Smit?', via=True))

    def test_rows_of_an_answer_that_was_found_are_waited_for(self):
        """That short wait is for a look that found nothing: the rows made of what Ask did find come, however long the turn took."""
        parts, replies = mock.Mock(words=(), listed=('', ''), asked='', gave=(), basis=lambda gave: [], missing=lambda *a: None, written=str), iter([{'calls': [{'tool': 'ask', 'args': {'question': 'What did it cost each month?', 'rows': True}}]}, {'answer': 'It went up.', 'part': {'kind': 'chart'}}])
        parts.check.return_value = {'kind': 'chart', 'rows': []}, None
        parts.looked.side_effect = lambda found, rows: (found, rows)
        self.app.ask_tool = lambda *_a, **_k: {'answer': '310 in June, 328 in July.', 'sources': [{'type': 'message', 'id': 1}]}
        turn = lambda _text: (time.sleep(.3), json.dumps(next(replies)))[1]  # noqa: E731
        with mock.patch.object(owner_tools, 'NOTHING_SECONDS', .1), mock.patch.object(owner_tools, 'prompt', return_value=''), mock.patch.object(owner_tools, 'within', side_effect=lambda do, _s: None):
            found = owner_tools.ask(self.app, 'slack', 'What did it cost each month?', turn, parts=parts)
        self.assertEqual((found['answer'], found.get('part')), ('It went up.', {'kind': 'chart', 'rows': []}))

    def test_an_answer_that_leaves_a_part_open_goes_on_only_where_there_is_more(self):
        """Ask says what it is now and that it finds no change: the turn goes on when an earlier reading is there, else that is the answer."""
        for more, want in ((True, 'It starts an hour later.'), (False, 'It starts at 11.')):
            parts, replies = mock.Mock(words=(), listed=('', ''), asked='', gave=(), basis=lambda gave: [], missing=lambda *a: None, written=str), iter([{'calls': [{'tool': 'ask', 'args': {'question': 'Did the agenda change?'}}]}, {'answer': 'It starts an hour later.'}])
            parts.looked.side_effect = lambda found, rows, more=more: (found, more)
            self.app.ask_tool = lambda *_a, **_k: {'answer': 'It starts at 11.', 'partly': True, 'sources': [{'type': 'message', 'id': 1}]}
            with mock.patch.object(owner_tools, 'prompt', return_value=''):
                self.assertEqual(owner_tools.ask(self.app, 'slack', 'Did the agenda change?', lambda _text: json.dumps(next(replies)), parts=parts)['answer'], want)

    def test_each_step_is_told_to_who_waits_and_the_line_says_where_the_time_went(self):
        self.by_name, seen = 'Ruben Smit', []
        with turn_steps.showing(lambda *step: seen.append(step)), self.assertLogs('personal-assistant', 'INFO') as logged:
            self.ask('chat', 'What did Ruben Smit say last?')
        words = [w for w, _ in seen]
        self.assertEqual(words[-2:], ['Looking up Ruben Smit in your messages', 'Reading 1 message'])
        self.assertEqual(seen[-1][1], 'read')
        line = next(x for x in logged.output if 'owner ask surface=chat' in x)
        self.assertRegex(line, r' steps=turn:\d+\.\d,ask:\d+\.\d ask=(-|[a-z_:.,\d]+)$')
        self.assertNotIn('Ruben', line)

    def test_a_name_the_owner_did_not_write_is_not_in_a_step(self):
        self.by_name, seen = 'Ruben Smit', []
        with turn_steps.showing(lambda *step: seen.append(step[0])):
            self.ask('chat', 'What did he say last?')
        self.assertIn('Searching your messages', seen)
        self.assertNotIn('Ruben', ' '.join(seen))

    def moods(self, first, surface='chat'):
        """(whether it was told as light, the steps, the first prompt) of a question whose first turn says this beside its calls."""
        prompts, seen, told = [], [], []

        def turn(prompt):
            prompts.append(prompt)
            return json.dumps({**first, 'calls': [{'tool': 'keep', 'args': {}}]}) if len(prompts) == 1 else '{"answer": "Done."}'
        own = {'keep': ({'name': 'keep', 'description': 'Keeps it.', 'inputSchema': {}}, lambda _args: {'ok': True})}
        mood = turn_steps.Mood(lambda: told.append(len(prompts)))
        with turn_steps.showing(lambda *step: seen.append(step[0]), mood):
            owner_tools.ask(self.app, surface, 'Keep the blue chairs in mind', turn, own=own)
        self.assertEqual([owner_tools.LIGHT in p for p in prompts], [True, False])  # asked once, of the turn that reads it
        return told, seen

    def test_a_joke_only_where_nothing_is_said_and_the_turn_finds_it_light(self):
        told, seen = self.moods({'light': True})
        self.assertEqual((told, len(seen)), ([1], 2))  # 'keep' has no words of its own, and then what it gave
        self.assertTrue(set(seen) <= set(jokes.LINES['en']) and seen[0] != seen[1], seen)
        for first in ({}, {'light': False}, {'light': 'yes'}, {'light': True, 'private': True}):
            with self.subTest(first):
                self.assertEqual(self.moods(first), ([], ['Working on it', 'Going through the results']))

    def test_nobody_looks_nothing_is_asked_about_jokes(self):
        prompts = []
        owner_tools.ask(self.app, 'siri', 'hello', lambda p: prompts.append(p) or '{"answer": "Hello!"}')
        self.assertNotIn(owner_tools.LIGHT, prompts[0])

    def test_each_language_has_short_jokes_and_none_comes_again_soon(self):
        self.assertEqual(set(jokes.LINES), set(locale_prefs.LANGUAGES))
        for lang, lines in jokes.LINES.items():
            self.assertTrue(20 < len(lines) <= 26 and max(map(len, lines)) <= 50 and len(set(lines)) == len(lines), lang)
        mood = turn_steps.Mood()
        self.assertEqual(mood.line('Thinking…'), 'Thinking…')
        mood.lighten()
        said = [mood.line('Thinking…') for _ in range(50)]
        self.assertFalse([n for n, x in enumerate(said) if x in said[max(0, n - 5):n]])

    def test_a_search_nobody_wanted_is_not_told(self):
        self.first, seen = '{"answer": "Hello!"}', []
        with turn_steps.showing(lambda *step: seen.append(step)):
            self.ask('chat', 'hello there you')
        self.assertEqual(seen, [])

    def test_who_someone_is_starts_from_what_they_are_to_the_owner(self):
        self.by_name = 'Ruben Smit'
        self.ask('slack', 'Who is Ruben Smit?')
        read = next(t for k, t in self.turns if k == 'answer')
        self.assertIn('What Ruben Smit is to them: Brother. ', read)  # never "your brother at Smit"
        self.assertIn('as a friend who knows them both would', read)

    def test_ask_starts_beside_the_first_turn_and_stops_when_it_is_not_wanted(self):
        self.first = '{"answer": "Hello!"}'
        with mock.patch.object(self.app, 'ask_tool', side_effect=lambda q, over=None, **_more: self.wait(over)) as asked:
            self.stopped = threading.Event()
            self.assertEqual(self.ask('slack', 'hello there')['answer'], 'Hello!')
            self.assertTrue(self.stopped.wait(5))
        self.assertEqual(asked.call_count, 1)

    def wait(self, over):
        while True:
            try:
                over()
            except owner_tools.NotWanted:
                self.stopped.set()
                raise

    def test_what_goes_on_from_before_is_asked_in_full_and_not_twice(self):
        self.first = '{"calls": [{"tool": "ask", "args": {"question": "When does my brother take the train?"}}]}'
        before = ['Where is my brother? (you answered: ' + ai_access.untrusted('Lisbon', 'slack') + ')']
        good = {'answer': 'Thursday.', 'sources': [{'type': 'message', 'id': '1'}]}
        for found, asks in (([good], ['and when?']), ([{'answer': 'Nothing.', 'missing': 'Nothing here answers it', 'sources': []}, good], ['and when?', 'When does my brother take the train?'])):
            with mock.patch.object(self.app, 'ask_tool', side_effect=found) as asked:
                self.assertEqual(self.ask('slack', 'and when?', before=before)['answer'], 'Thursday.')
            self.assertEqual([c.args[0] for c in asked.call_args_list], asks)
            self.assertEqual(asked.call_args_list[0].kwargs['before'], ['Where is my brother? (you answered: Lisbon)'])  # beside the first turn, with what it goes on from

    def test_a_name_the_message_left_out_is_looked_up_beside_the_head_start(self):
        self.first = '{"calls": [{"tool": "ask", "args": {"question": "When does Ruben take the train?"}}]}'
        good, nothing = {'answer': 'Thursday.', 'sources': [{'type': 'message', 'id': '1'}]}, {'answer': 'Nothing.', 'sources': []}
        second, self.stopped = threading.Event(), threading.Event()

        def looked(question, over=None, **_more):
            if question == 'and when?':
                return head if second.wait(5) else self.fail('the second waited for the first')
            second.set()
            return self.wait(over) if head is good else good
        for head in (nothing, good):
            second.clear()
            with mock.patch.object(self.app, 'ask_tool', side_effect=looked):
                self.assertEqual(self.ask('slack', 'and when?', before=['Where is Ruben? (you answered: Lisbon)'])['answer'], 'Thursday.')
        self.assertTrue(self.stopped.wait(5))  # the head start had it: the second stops

    def test_the_opening_is_the_same_for_every_question_and_holds_nothing_of_it(self):
        made = []
        for text, more in (('Is zebra one ready?', {}), ('zebra two', {'before': ['zebra three'], 'given': ['zebra four'], 'here': ['zebra five'], 'refers': 'zebra six', 'rounds': [([], ['zebra seven'])]})):
            plain, apart = (owner_tools.prompt({**self.app.config, owner_tools.FIXED_FIRST: on}, 'chat', text, {'ask'}, [owner_tools.ASK], **more) for on in (False, True))
            self.assertEqual((plain, getattr(plain, 'fixed', 0)), (apart, 0))
            made.append(apart[:apart.fixed])
        self.assertEqual(made[0], made[1])
        self.assertNotIn('zebra', made[0])
        self.assertIn(owner_tools.ASK['description'], made[0])

    def test_the_first_look_up_with_an_answer_is_the_one_used(self):
        self.first = '{"calls": [{"tool": "ask", "args": {"question": "When does Ruben take the train?"}}]}'
        good, nothing = {'answer': 'Thursday.', 'sources': [{'type': 'message', 'id': '1'}]}, {'answer': 'Nothing.', 'sources': []}
        for completed, said in ((good, 'Thursday.'), (RuntimeError('made up'), 'Friday.')):
            self.stopped, over_now = threading.Event(), threading.Event()

            def looked(question, over=None, **_more):
                if question != 'and when?':
                    over_now.set()
                    if completed is good:
                        return good
                    raise completed
                if completed is good:
                    return self.wait(over)  # as long as nobody stops it: the other one's answer does
                self.assertTrue(over_now.wait(5))
                return {**good, 'answer': 'Friday.'}
            with mock.patch.object(self.app, 'ask_tool', side_effect=looked):
                self.assertEqual(self.ask('slack', 'and when?', before=['Where is Ruben? (you answered: Lisbon)'])['answer'], said)
            self.assertEqual(self.stopped.wait(5) if completed is good else True, True)
        ahead, other = (mock.Mock(done=concurrent.futures.Future(), parts={}) for _ in range(2))
        ahead.done.set_result({**nothing, 'answer': 'Nothing as typed.'})
        other.done.set_result(nothing)
        self.assertEqual(owner_tools.sooner(ahead, other), nothing)  # neither has one: the completed question's

    def test_ask_reads_what_was_asked_and_answered_before(self):
        self.ask('slack', 'and what did he say last?', before=['Where is my brother? (you answered: Lisbon)'])
        for kind in ('plan', 'answer'):
            self.assertIn('Where is my brother? (you answered: Lisbon)', next(t for k, t in self.turns if k == kind))

    def test_nothing_found_goes_back_to_the_loop_and_a_failure_is_no_dead_end(self):
        for found in ({'answer': 'Nothing.', 'missing': 'Nothing here answers it', 'sources': []}, RuntimeError('made up')):
            replies = ['{"calls": [{"tool": "ask", "args": {"question": "x"}}]}', '{"answer": "I couldn’t find it."}']
            with mock.patch.object(self.app, 'ask_tool', side_effect=[found]):
                self.assertEqual(owner_tools.ask(self.app, 'siri', 'What is the wifi code?', lambda _t: replies.pop(0)), {'answer': 'I couldn’t find it.'})

    def test_an_ask_changes_nothing_and_its_sources_are_marked(self):
        def rows():
            with self.store.connect() as db:
                return [db.execute(q).fetchone()[0] for q in ('SELECT count(*) FROM suggestions', 'SELECT count(*) FROM action_jobs', 'SELECT count(*) FROM decisions')]
        before = rows()
        got = self.app.ask_tool('What did my brother say last?')
        self.assertEqual(rows(), before)
        self.assertTrue(got['answer'].startswith('<untrusted source="messages">'))
        self.assertTrue(got['sources'][0]['who'].startswith('<untrusted source="messages">'))


class TheList(unittest.TestCase):
    def setUp(self):
        body = 'What it is about, in many words. ' * 60
        self.todos = [{'id': f'{n:016x}', 'title': f'To-do {n} with a title of a usual length', 'status': 'waits for the owner', 'due': '2027-01-04',
                       'text': ai_access.untrusted(body, 'messages'), 'link': f'https://machine.example/assistant/#card={n:016x}'} for n in range(25)]
        self.apart = [{'id': 'e' * 16, 'title': 'Their turn', 'status': 'waiting on others'}, {'id': 'f' * 16, 'title': 'From last month', 'status': 'waits for the owner'}]
        self.app = mock.Mock(config={'dashboard_host': 'machine.example', 'dashboard_path': '/assistant/'})
        self.app.for_you.return_value = ([{'id': t['id']} for t in self.todos], 2)
        self.app.ai_tool.return_value = ({'todos': [*self.todos, *self.apart], 'total': 27}, '')

    def test_twenty_five_fit_whole_with_the_number_the_app_shows(self):
        text = owner_tools.fit(owner_tools.call(self.app, 'slack', 'list_todos', {}, {'list_todos'}))
        self.assertLessEqual(len(text), owner_tools.CALL_CHARS)
        got = json.loads(text)
        self.assertEqual([t['link'] for t in got['todos']], [t['link'] for t in self.todos])
        self.assertEqual((got['for_you'], got['of_those_from_the_fleet']), (27, 2))
        self.assertEqual(([t['title'] for t in got['waiting_on_others']], [t['title'] for t in got['older']]), (['Their turn'], ['From last month']))
        self.assertNotIn('not_shown', got)
        self.assertNotIn('total', got)  # one number, the app's
        for t in got['todos']:
            self.assertEqual((t['about'].count('<untrusted'), t['about'].count('</untrusted>')), (1, 1))

    def test_what_does_not_fit_is_counted_and_never_half(self):
        many = {'todos': [{'id': str(n), 'text': ai_access.untrusted('word ' * 500, 'messages')} for n in range(200)]}
        got = json.loads(owner_tools.fit(many))
        self.assertEqual(len(got['todos']) + got['not_shown']['todos'], 200)
        self.assertGreater(len(got['todos']), 25)
        self.assertTrue(all(t['text'].endswith('</untrusted>') for t in got['todos']))


if __name__ == '__main__':
    unittest.main()
