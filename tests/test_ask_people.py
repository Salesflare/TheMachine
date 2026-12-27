"""Ask about someone reads what they wrote wherever they wrote it (machine/app/ask_people.py): a group too, in any language, just before
an occasion or lately, with what stands around it, and never more however many messages there are. And one question asked
twice at once is made once (ask_joined.py). The questions are those of evals/ask-questions/cases-5.json, all made up, with a
stand-in for the first turn; what the answer says is the eval's."""
import datetime as dt
import importlib.util
import json
from pathlib import Path
import tempfile
import threading
import time
import unittest
from unittest import mock

import test_graph as tg
import test_search_ask as ts
from machine.app import ask_joined, ask_people, search_ask as app_ask
from machine.search import ask as search_ask, embeddings, newest

EVAL = Path(__file__).resolve().parents[1] / 'evals' / 'ask-questions'
PLAN = {'question': True, 'person': None, 'said_by': 'both', 'from': None, 'to': None, 'about': '', 'words': []}


def runner():
    spec = importlib.util.spec_from_file_location('ask_questions_eval', EVAL / 'run.py')
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


def start(cls, name):
    """The class with the app of a set's Machine (evals/ask-questions/<name>)."""
    import timeutil
    cls.run_, cls.folder = runner(), tempfile.TemporaryDirectory()
    cls.world = cls.run_.with_small_talk(json.loads((EVAL / name).read_text(encoding='utf-8')))
    cls.addClassCleanup(cls.folder.cleanup)
    cls.addClassCleanup(timeutil.pin, None)
    cls.app = cls.run_.machine(cls.world, cls.folder.name, 'en')
    newest.late(cls.app.store.connect)  # as a running service: the chats' index


class Cases(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        start(cls, 'cases-5.json')

    def ask(self, case, reply='Probably [1].\nABOUT 1', words=True, vector=None):
        prompts = []
        plan = {**PLAN, **case['plan'], **({} if words else {'words': []})}

        def model(config, text):
            if 'reply with one JSON object' in text:
                return json.dumps(plan)
            prompts.append(text)
            return reply(text) if callable(reply) else reply
        self.app.ask_model = model
        search_ask._asked.clear()
        found = self.app.action('search_ask', {'query': case['q'], 'area': 'all'}, owner_dashboard=True)
        return found, prompts

    def case(self, name):
        return next(c for c in self.world['cases'] if c['id'] == name)

    def test_the_messages_that_answer_are_read(self):
        missed, sizes = [], []
        for case in self.world['cases']:
            with self.subTest(case['id']):
                found, prompts = self.ask(case)
                missed += [(case['id'], need) for need in case['needs'] if not prompts or f'<<<{need}' not in prompts[0]]
                sizes += [len(p) for p in prompts]
        self.assertEqual(missed, [])
        self.assertLessEqual(max(sizes), search_ask.PROMPT_CHARS + 200)

    def test_what_nobody_wrote_is_still_not_there(self):
        for case in self.world['cases']:
            if case['kind'] == 'nothing':
                found, _ = self.ask(case, 'I found nothing about it. [0]\nABOUT 0')
                self.assertEqual((found['answer'], found['sources']), ('I found nothing about it.', []), case['id'])

    def test_a_picture_shows_beside_its_question_and_only_theirs_are_listed(self):
        def reply(text):
            n = next(line.split(']')[0][1:] for line, after in zip(text.splitlines(), text.splitlines()[1:]) if after.startswith('<<<Dit is na'))
            return f'Probably Texel [{n}].\nABOUT {n}'
        found, (prompt,) = self.ask(self.case('sister-en'), reply)
        at = lambda words: prompt.index('<<<' + words)
        self.assertLess(at('Waar staat jullie huis'), at('Sent image'))
        self.assertIn(' beside from Leo Marsh', prompt)
        self.assertEqual([(s['from'], s['title']) for s in found['sources']], [('Eva Hale', 'Hale family')])
        self.assertEqual(found['messages'], [])  # not the old chat with the other sister

    def test_nothing_found_lists_their_newest_not_an_old_chat(self):
        found, _ = self.ask(self.case('sister-en'), 'I do not know. [0]\nABOUT 0')
        self.assertTrue(all(m['at'] > '2026-11-0' for m in found['messages']), found['messages'])
        self.assertIn('Eva Hale', {m['from'] for m in found['messages']})

    def test_meaning_finds_it_without_a_shared_word_or_an_occasion(self):
        """Only the stand-in's vectors tie the question to the message: no words of the first turn's match."""
        settings, vector = {'url': 'http://127.0.0.1:1', 'model': 'made-up', 'dims': 4}, [1.0, 0.0, 0.0, 0.0]
        case = {**self.case('house-en'), 'plan': {**self.case('house-en')['plan'], 'about': 'zzz', 'words': []}}
        _, prompts = self.ask(case)
        self.assertNotIn('Uns fehlen', prompts[0])  # hundreds of theirs since
        with self.app.store.connect() as db:
            row = db.execute("SELECT id,version FROM events WHERE body LIKE 'Uns fehlen%'").fetchone()
            embeddings.save(db, settings, [dict(row)], [vector])
        with mock.patch.dict(self.app.config, {'embeddings': settings}), mock.patch.object(embeddings, 'embed', lambda s, texts, timeout=0: [vector for _ in texts]):
            _, prompts = self.ask(case)
        self.assertIn('Uns fehlen', prompts[0])

    def test_a_slow_question_says_which_step_took_long(self):
        """The slow-request line has a time for each step, and no word of the question or of what was found."""
        from machine import timing
        timing._REQUEST_TIMING.value = spent = {'db_wait': 0.0, 'db_held': 0.0, 'db_connections': 0, 'read': True}
        try:
            self.ask(self.case('sister-en'))
        finally:
            timing.close_kept(spent)
            timing._REQUEST_TIMING.value = None
        self.assertLessEqual({'ask_labels', 'ask_plan_turn', 'ask_people', 'ask_subject', 'ask_before', 'ask_messages', 'ask_memory', 'ask_recall', 'ask_answer_turn'}, {*spent['phases']})
        self.assertTrue(all(isinstance(seconds, float) for seconds in spent['phases'].values()))

    def test_when_a_subject_came_up_is_looked_for_only_where_their_chats_are(self):
        looked = []

        def fts(db, accounts, query, limit, **more):
            if limit == ask_people.HITS and more.get('kinds') == list(ask_people.CHATS):
                looked.append({*accounts})
            return FTS(db, accounts, query, limit, **more)
        FTS, seen, real = embeddings.fts_ids, [], ask_people._before
        with mock.patch.object(ask_people, '_before', side_effect=lambda *a: (a[4] and a[5] and seen.append({account for account, _, _ in a[5]})) or real(*a)), mock.patch.object(embeddings, 'fts_ids', side_effect=fts):
            for case in self.world['cases']:
                self.ask(case)
        self.assertTrue(looked)
        self.assertEqual(looked, seen)

    def test_no_more_is_read_with_ten_times_the_messages(self):
        opened, real = [], type(self.app.store).events

        def events(store, *args, **kw):
            rows = real(store, *args, **kw)
            opened.append(len(rows))
            return rows
        with mock.patch.object(type(self.app.store), 'events', events):
            self.ask(self.case('sister-en'))
        self.assertLess(sum(opened), 700)  # 200 of them the newest anywhere, for who wrote just now


class Reading(unittest.TestCase):
    add, ask, graph = tg.Graph.add, ts.SearchAsk.ask, ts.PersonAndDays.graph
    setUp = ts.SearchAsk.setUp

    def group(self, days, sender, name, body, mine=False):
        e = tg.chat(days, '120', 'Crew', mine)
        e['body'] = body
        e['metadata'].update(chat_id='120@g.us', **({} if mine else {'sender_id': sender + '@s.whatsapp.net', 'from': name}))
        return e

    def test_what_someone_said_last_week_includes_a_group_and_no_one_elses_words(self):
        self.add(ts.home_chat(60, 'Robin Hart', 'Hello.'), self.group(7, '3255501', 'Robin Hart', 'I sold the boat.'), self.group(7, '3255502', 'Noor Lind', 'I bought it.'))
        self.graph()
        self.plan = {**PLAN, 'person': 'Robin', 'said_by': 'person', **ts.LAST_WEEK}
        self.ask('what did robin say last week')
        self.assertIn('I sold the boat.', self.prompts[-1])
        self.assertNotIn('I bought it.', self.prompts[-1])

    def test_work_never_reads_a_personal_group(self):
        self.add(ts.home_chat(60, 'Robin Hart', 'Hello.'), self.group(7, '3255501', 'Robin Hart', 'I sold the boat.'))
        self.graph()
        self.plan = {**PLAN, 'person': 'Robin', 'about': 'boat'}
        self.ask('what did robin say about the boat', 'work')
        self.assertNotIn('I sold the boat.', ''.join(self.prompts))

    def test_what_does_not_fit_is_the_least_never_the_newest(self):
        found = [{'id': n, 'kind': 'gmail.message', 'title': f'T{n}', 'from': 'Ana', 'at': f'2026-10-{n + 1:02}T10:00:00+00:00', 'text': 'x' * 690} for n in range(20)]
        scope = {'tz': dt.timezone.utc, 'today': dt.date(2026, 10, 30), 'name': 'Ana', 'said_by': 'both', 'beside': [], 'rank': {n: 19 - n for n in range(20)}}
        prompt = search_ask.prompt('what', found, 'en', scope)
        self.assertIn(': T19\n', prompt)
        self.assertNotIn(': T0\n', prompt)
        self.assertLess(prompt.index(': T18\n'), prompt.index(': T19\n'))  # still oldest first
        self.assertLessEqual(len(prompt), search_ask.PROMPT_CHARS)

    def test_a_slow_embedding_server_is_waited_for_once(self):
        self.app.config = {**ts.CONFIG, 'embeddings': {'url': 'http://127.0.0.1:1', 'model': 'made-up', 'dims': 4}}
        asked = []

        def embed(settings, texts, timeout=120):
            asked.append(texts)
            raise embeddings.EmbeddingError('busy')
        self.add(ts.work_mail(2, 'Kim Vale <kim@initech.example>', 'Pilot', 'The pilot is on.'))
        self.graph()
        self.plan = {**PLAN, 'person': 'Kim', 'about': 'pilot'}
        with mock.patch.object(embeddings, 'embed', embed), self.assertLogs('personal-assistant', 'INFO') as logs:
            self.ask('what did kim say about the pilot')
        self.assertEqual(len(asked), 1)
        self.assertIn('ask meaning error=busy', ' '.join(logs.output))
        self.assertIn('The pilot is on.', self.prompts[-1])


class Joining(unittest.TestCase):
    add = tg.Graph.add
    setUp = ts.SearchAsk.setUp

    def both(self, first, second, wait=.2):
        """Two requests, the second while the first one's answer is made: what each got."""
        go, began, real, got = threading.Event(), threading.Event(), self.app.ask_model, {}

        def slow(config, text):
            began.set()
            go.wait(10)
            return real(config, text)
        self.app.ask_model = slow
        post = lambda n, args: got.update({n: self.app.action('search_ask', args, owner_dashboard=True)})
        threads = [threading.Thread(target=post, args=(n, args)) for n, args in enumerate((first, second))]
        threads[0].start()
        began.wait(10)
        threads[1].start()
        time.sleep(wait)
        go.set()
        for t in threads:
            t.join(30)
        return got[0], got[1]

    def test_the_same_question_twice_is_made_once(self):
        q = 'what did kim say about the pilot'
        a, b = self.both({'query': q, 'area': 'all', 'staged': True, 'turn': 'abcdefgh.4'}, {'query': q + '?', 'area': 'all'})
        self.assertEqual((a['answer'], b['answer']), (a['answer'], a['answer']))
        self.assertEqual((len(self.plans), len(self.prompts)), (1, 1))

    def test_another_area_is_another_question(self):
        q = 'what did kim say about the pilot'
        self.both({'query': q, 'area': 'all'}, {'query': q, 'area': 'work'})
        self.assertEqual(len(self.plans), 2)

    def test_typed_over_since_makes_no_answer(self):
        a, b = self.both({'query': 'what did kim say', 'turn': 'abcdefgh.4'}, {'query': 'what did kim say about the pilot', 'turn': 'abcdefgh.9'})
        self.assertEqual(a, {'none': True})
        self.assertTrue(b['answer'])
        self.assertEqual((len(self.plans), len(self.prompts)), (2, 1))

    def test_one_that_another_page_waits_for_goes_on(self):
        joined, got, go = ask_joined.Joined(), [], threading.Event()

        def work(over):
            go.wait(10)
            over()
            return 'answer'
        threads = [threading.Thread(target=lambda turn=turn: got.append(joined.run('k', turn, work))) for turn in ('aaaaaa.1', None)]
        for t in threads:
            t.start()
            time.sleep(.1)
        joined.run('other', 'aaaaaa.2', lambda over: 'new')
        go.set()
        for t in threads:
            t.join(10)
        self.assertEqual(sorted(got), [('answer', False), ('answer', True)])

    def test_a_failure_reaches_both_and_is_not_kept(self):
        joined = ask_joined.Joined()
        with self.assertRaises(ValueError):
            joined.run('k', None, lambda over: (_ for _ in ()).throw(ValueError('x')))
        self.assertEqual(joined.run('k', None, lambda over: 'again'), ('again', False))
