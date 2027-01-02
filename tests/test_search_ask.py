"""Ask from search (machine/search/ask.py, machine/app/search_ask.py): a question typed into Search gets a short answer from the
owner's own messages in the area in view, with its sources; a name or keywords get nothing; no model, nothing; a failed
turn says so. It never sends or makes a to-do. All names and messages here are made up."""
import json
from pathlib import Path
import re
import threading
import time
import unittest
from unittest import mock

import test_graph as tg

graph = tg.graph
import i18n
from machine.help import chat as help_chat  # noqa: E402
import model_service  # noqa: E402
from machine.search import ask as search_ask  # noqa: E402
from machine.shared_graph import core as shared_graph  # noqa: E402
from machine import connection_state, timing  # noqa: E402
from machine.app import ask_connections, ask_memory, search_ask as app_ask  # noqa: E402
from machine.search import embeddings
import machine.actions as machine_actions
from machine.people import person_summary

NOTHING = {'answer': 'I found nothing about it.', 'sources': []}
CONFIG = {'accounts': [{'id': 'work', 'email': 'sam@acme.example', 'scope': 'work'},
                       {'id': 'chat', 'service': 'whatsapp', 'email': 'Personal WhatsApp', 'scope': 'personal'}]}


def work_mail(days_ago, sender, title, body, thread=None):
    e = tg.mail(days_ago, sender, 'sam@acme.example', title=title, thread=thread)
    e['body'] = body
    return e


def home_chat(days_ago, name, body):
    e = tg.chat(days_ago, '3255501', name)
    e['body'] = body
    return e


class Series(unittest.TestCase):
    def test_half_a_series_is_made_whole(self):
        mail = lambda n, title, who='bills@volt.example': {'id': n, 'kind': 'gmail.message', 'title': title, 'body': 'x', 'occurred_at': '2026-11-01T09:00:00+00:00', 'metadata': {'from': who}}
        bills = [mail(n, f'Energy bill {m} #{n}') for n, m in enumerate(('June', 'juli', 'August', 'September', 'October'), 1)]
        other = [mail(n, f'{w} news', 'news@paper.example') for n, w in enumerate(('Red', 'Blue', 'Green', 'Gray'), 10)]
        ids = lambda rows: [s['id'] for s in search_ask.sources(rows, limit=4)]
        self.assertEqual(ids([other[0], bills[0], bills[1], other[1], other[2], *bills[2:], other[3]]), [10, 1, 2, 11, 3, 4, 5])
        self.assertEqual(ids([other[0], bills[0], other[1], other[2], *bills[1:]]), [10, 1, 11, 12], 'one of them alone is no series')
        chats = [{**b, 'kind': 'whatsapp.message', 'title': 'Crew'} for b in bills]
        self.assertEqual(ids(chats), [1, 2, 3, 4], 'nor are the lines of a chat')


class SearchAsk(unittest.TestCase):
    add = tg.Graph.add

    def setUp(self):
        tg.Graph.setUp(self)
        self.app.config = CONFIG
        self.prompts, self.plans = [], []
        self.reply = 'Kim said the pilot moves to March [1].'
        self.plan = {'question': True, 'person': None, 'said_by': 'both', 'from': None, 'to': None, 'about': ''}
        search_ask._asked.clear()

        def model(config, text):
            if 'reply with one JSON object' in text:  # the first turn: what the question means
                self.plans.append(text)
                return json.dumps(self.plan)
            self.prompts.append(text)
            if isinstance(self.reply, Exception):
                raise self.reply
            return self.reply.pop(0) if isinstance(self.reply, list) else self.reply  # a list: one reply per answer turn
        self.app.ask_model = model
        self.lookups, self.mailbox = [], ([], {})  # the mailboxes' own search (App.mailbox_lookup): what it is asked, what it finds

        def lookup(ids, query, limit=5):
            self.lookups.append((list(ids), query, limit))
            return self.mailbox() if callable(self.mailbox) else self.mailbox
        self.app.mailbox_find = lambda ids, query, limit=5, stop=None: lookup(ids, query, limit)
        self.app.mailbox_keep = lambda found: [i for e in found for i in ([e] if isinstance(e, int) else self.store.keep_found('work', [e]))]
        self.add(work_mail(2, 'Kim Vale <kim@initech.example>', 'Pilot timing', 'The pilot moves to March, budget unchanged.'),
                 work_mail(5, 'Lee Park <lee@initech.example>', 'Lunch', 'Lunch on Friday?'),
                 home_chat(1, 'Robin Hart', 'The pilot of the plane said we land at noon.'))

    def ask(self, question, area=None):
        return self.app.action('search_ask', {'query': question, 'area': area}, owner_dashboard=True)

    def test_a_question_is_answered_from_its_messages_with_links(self):
        found = self.ask('what did kim say about the pilot?', 'work')
        self.assertEqual(found['answer'], 'Kim said the pilot moves to March.')  # the numbers become links
        self.assertEqual([s['title'] for s in found['sources']], ['Pilot timing'])
        self.assertEqual(found['sources'][0]['from'], 'Kim Vale')
        self.assertEqual(set(found['sources'][0]), {'id', 'kind', 'title', 'from', 'at'})  # no message text goes back
        prompt = self.prompts[0]
        self.assertIn('<<<The pilot moves to March, budget unchanged.>>>', prompt)  # other people's words marked as data
        self.assertIn('Question: <<<what did kim say about the pilot?>>>', prompt)
        self.assertIn('reply with exactly NONE', prompt)  # whether it's a question: the model's call, from meaning
        self.assertIn('Reply in the language of the question', prompt)

    def test_only_the_area_in_view(self):
        self.ask('what did they say about the pilot', 'work')
        self.assertNotIn('land at noon', self.prompts[-1])
        self.ask('what did they say about the pilot', 'personal')
        self.assertIn('land at noon', self.prompts[-1])
        self.assertNotIn('moves to March', self.prompts[-1])
        self.ask('what did they say about the pilot', 'all')
        self.assertIn('land at noon', self.prompts[-1])
        self.assertIn('moves to March', self.prompts[-1])
        with self.assertRaises(ValueError):
            self.ask('what about the pilot', 'fleet')

    def test_work_leaves_out_a_thread_about_the_owners_own_life(self):
        self.add(work_mail(1, 'Dr. Ash <ash@clinic.example>', 'Pilot appointment', 'Your pilot appointment is on Monday.', thread='tpriv'))
        with self.store.connect() as db:
            shared_graph.ensure(db)
            row = db.execute("SELECT id,kind,metadata FROM events WHERE title='Pilot appointment'").fetchone()
            db.execute('INSERT INTO share_threads(thread,verdict,at) VALUES(?,?,?)',
                       (shared_graph.thread_of(row['kind'], json.loads(row['metadata']), row['id']), 'personal', tg.NOW.isoformat()))
        self.ask('what is going on with the pilot', 'work')
        self.assertNotIn('appointment', self.prompts[-1])
        self.ask('what is going on with the pilot', None)
        self.assertIn('appointment', self.prompts[-1])  # All shows it, as Search does

    def test_a_services_own_numbers_answer_as_one_overview(self):
        numbers = lambda kind, n, title, body: {'account_id': 'work', 'source_id': f'{kind}{n}', 'kind': f'rankshift.{kind}', 'occurred_at': tg.at(n), 'title': title,
                                                'body': body, 'metadata': {'brand': 'Example Tools'}, 'deleted': False, 'reviewed': True}
        self.add(*[numbers('day', n, f'Example Tools AI visibility, day {n}', f'Visibility: {n}.0%') for n in range(1, 25)],
                 numbers('trend', 1, 'Example Tools AI visibility, last 30 days', 'Average visibility: 12.4%\nCompetitors, average visibility: Rival One 30.0%'),
                 work_mail(3, 'Kim Vale <kim@initech.example>', 'Our AI visibility', 'AI visibility matters for the pilot.'))
        self.reply = 'AI answers name you 12.4% of the time [1].'
        found = self.ask('how is our AI visibility?')
        prompt = self.prompts[-1]
        self.assertEqual(prompt.count('numbers from Rankshift'), 1)
        self.assertIn('Rival One 30.0%', prompt)
        self.assertIn('AI visibility matters for the pilot.', prompt)  # the days didn't push the mail out
        self.assertEqual(len(found['sources']), 1)

    def test_keywords_or_a_name_get_nothing(self):
        self.reply = 'NONE'
        self.assertEqual(self.ask('kim pilot march'), {'none': True})
        self.assertEqual(self.ask('kim'), {'none': True})  # one word: not even asked
        self.assertEqual(len(self.prompts), 1)
        self.assertEqual(self.ask('what did zephyr quoxx say'), NOTHING)  # nothing found: no turn
        self.assertEqual(len(self.prompts), 1)

    def test_no_model_shows_nothing_and_a_failed_turn_says_so(self):
        del self.app.ask_model
        with mock.patch.object(app_ask, 'has_model', return_value=False):
            self.assertEqual(self.ask('what did kim say about the pilot?'), {'off': True})
        self.app.ask_model = lambda config, text: (_ for _ in ()).throw(help_chat.Unavailable('slow'))
        self.assertEqual(self.ask('what did kim say about the pilot?'),
                         {'error': True, 'reason': 'unreachable', 'message': 'Can’t reach your model right now. Check it in Settings, Model.'})

    def test_a_failed_turn_says_what_went_wrong_and_what_to_do(self):
        # A model slower than the turn may take (a busy Gateway), on every route that times out, says so: not "try again"
        # alone, and not "can't reach" either (its sign-in is fine)
        for late in (help_chat.too_long(), model_service.late(10)):
            self.app.ask_model = lambda config, text, e=late: (_ for _ in ()).throw(e)
            with self.assertLogs('personal-assistant', 'INFO') as logs:
                out = self.ask('what did kim say about the pilot?')
            self.assertEqual(out, {'error': True, 'reason': 'late', 'message': 'Your model is slow to answer right now. Try again in a minute.'})
            self.assertIn('search ask not planned error=Unavailable reason=late', '\n'.join(logs.output))
        # A turn that never started (another `openclaw` command held the slot): busy, not "check Settings, Model"
        self.app.ask_model = lambda config, text: (_ for _ in ()).throw(help_chat.busy())
        self.assertEqual(self.ask('what did kim say about the pilot?'),
                         {'error': True, 'reason': 'busy', 'message': 'Your Machine is busy. Try again in a moment.'})
        # The CLI that gave up on the Gateway, as it says it: can't reach
        self.app.ask_model = lambda config, text: (_ for _ in ()).throw(model_service.late(model_service.CLI_GATEWAY_SECONDS + 1))
        self.assertEqual(self.ask('what did kim say about the pilot?')['reason'], 'unreachable')
        # The hour's questions all asked
        self.app.ask_model = lambda config, text: (_ for _ in ()).throw(search_ask.Unavailable('limit'))
        self.assertEqual(self.ask('what did kim say about the pilot?'),
                         {'error': True, 'reason': 'limit', 'message': 'That’s a lot of questions for one hour. Try again a bit later.'})

    def test_it_never_sends_or_makes_a_to_do_and_waits_for_nothing(self):
        with self.store.connect() as db:
            before = [db.execute(f'SELECT count(*) FROM {t}').fetchone()[0] for t in ('suggestions', 'decisions', 'action_jobs')]
        # Not background work: it never asks the background pause or spacing (the first look and a check keep theirs)
        self.app.background_pause = self.app.background_started = mock.Mock(side_effect=AssertionError('background'))
        self.reply = 'Send Kim a reply now [1]. I made a to-do for it.'
        self.ask('what did kim say about the pilot?')
        with self.store.connect() as db:
            after = [db.execute(f'SELECT count(*) FROM {t}').fetchone()[0] for t in ('suggestions', 'decisions', 'action_jobs')]
        self.assertEqual(before, after)
        self.assertIn('search_ask', machine_actions.DASHBOARD_ACTIONS)
        self.assertIn('search_ask', machine_actions.OWNER_ACTIONS)  # never from the CLI the agent runs
        with self.assertRaises(ValueError):
            self.app.action('search_ask', {'query': 'what about the pilot?'}, owner_dashboard=False)

    def test_what_they_wrote_themselves_says_to_whom(self):
        row = lambda n, **meta: {'id': n, 'kind': 'gmail.message', 'title': 'The ladder', 'occurred_at': '2026-10-01T09:00:00+00:00', 'metadata': meta, 'body': 'May I borrow it? Sam'}
        mine, theirs = row(1, **{'from': 'Sam Hale <sam@x.example>', 'to': 'Ines Faber <ines@y.example>'}), row(2, **{'from': 'Ines Faber <ines@y.example>', 'to': 'sam@x.example'})
        own = lambda meta: 'sam@x.example' in meta.get('from', '')
        text = search_ask.prompt('who asked for the ladder?', search_ask.sources([mine, theirs], mine=own))
        self.assertIn('[1] gmail from You to Ines Faber, ', text)
        self.assertIn('[2] gmail from Ines Faber, ', text)
        self.assertIn(search_ask.YOURS, text)
        self.assertNotIn(search_ask.YOURS, search_ask.prompt('who asked for the ladder?', search_ask.sources([theirs], mine=own)))
        chat = {**row(3, from_me=True, chat_name='Lena Ortiz'), 'kind': 'whatsapp.message'}
        self.assertIn('[1] whatsapp from You to Lena Ortiz, ', search_ask.prompt('who asked?', search_ask.sources([chat])))

    def test_the_prompt_and_the_answer_are_capped(self):
        rows = [{'id': i, 'kind': 'gmail.message', 'title': f'Note {i}', 'occurred_at': '2026-10-01T09:00:00+00:00',
                 'metadata': {'from': f'P{i} <p{i}@x.example>'}, 'body': 'word ' * 2000} for i in range(30)]
        found = search_ask.sources(rows)
        self.assertEqual(len(found), search_ask.SOURCES)
        self.assertTrue(all(len(s['text']) <= search_ask.SOURCE_CHARS for s in found))
        text = search_ask.prompt('what changed? ' * 100, found, 'nl')
        self.assertLessEqual(len(text), search_ask.PROMPT_CHARS + search_ask.QUESTION_CHARS + 40)
        self.assertIn('reply in Dutch', text)
        long = search_ask.parse('Yes. ' * 600 + '[2]', found)
        self.assertLessEqual(len(long['answer']), search_ask.ANSWER_CHARS + 1)
        self.assertEqual([s['id'] for s in long['sources']], [1])
        self.assertIsNone(search_ask.parse(' NONE. ', found))
        self.assertEqual(search_ask.parse('Nothing in these messages says so.', found)['sources'], [])  # none cited: no sources
        with mock.patch.object(search_ask, 'PER_HOUR', 1):
            search_ask._asked.clear()
            search_ask.ask('what changed here?', rows, lambda p: 'A [1].')
            with self.assertRaises(search_ask.Unavailable):
                search_ask.ask('what changed here?', rows, lambda p: 'A [1].')

    def test_the_lighter_model_at_a_low_thinking_level(self):
        self.app.chat_models = lambda read=True: [{'ref': 'p/light', 'levels': ['off', 'minimal', 'low', 'high']}]
        with mock.patch.object(app_ask, 'background_model', return_value=('p', 'light')):
            self.assertEqual(self.app.search_ask_model(), ('p/light', 'low'))
        self.app.chat_models = lambda read=True: None  # the model list not read yet: OpenClaw's own level
        with mock.patch.object(app_ask, 'background_model', return_value=None):
            self.assertEqual(self.app.search_ask_model()[1], None)


# Today is Friday 2026-10-16 (tg.NOW): last week is Monday 5 to Sunday 11 October, 5 to 11 days ago.
LAST_WEEK = {'from': '2026-10-05', 'to': '2026-10-11'}


class Browsing(unittest.TestCase):
    """Browser history in Ask: at most search_ask.BROWSING pages and searches go in after the messages, with room kept
    for them, each as a page or search the owner made, never from anyone; the answer cites them like a message."""
    add, ask = tg.Graph.add, SearchAsk.ask
    BROWSER = {'id': 'browser', 'service': 'browser', 'transport': 'extension', 'boundary': 'personal:browser', 'scope': 'personal'}

    def setUp(self):
        SearchAsk.setUp(self)
        self.app.config = {'accounts': [*CONFIG['accounts'], self.BROWSER]}
        long = 'The pilot moves again. ' * 30
        self.add(*[work_mail(3, f'Kim Vale <kim{i}@initech.example>', f'Pilot note {i}', long) for i in range(12)])
        self.add(*[{'account_id': 'browser', 'source_id': f'b{i}', 'kind': 'browser.visit', 'occurred_at': tg.at(1 + i % 2),
                    'title': f'Pilot training guide {i}', 'body': f'https://www.example.com/pilot-guide-{i}',
                    'metadata': {'from_me': True, 'host': 'www.example.com'}, 'deleted': False} for i in range(6)],
                 {'account_id': 'browser', 'source_id': 's1', 'kind': 'browser.search', 'occurred_at': tg.at(9),
                  'title': 'pilot license cost', 'body': '', 'metadata': {'from_me': True}, 'deleted': False})

    def test_pages_go_in_labeled_with_room_kept_and_are_cited(self):
        self.reply = 'You read a pilot training guide [9].'
        found = self.ask('what did I read about the pilot?', 'all')
        prompt = self.prompts[-1]
        self.assertEqual(len(re.findall(r'^\[\d+\] web page they opened, ', prompt, re.M)), search_ask.BROWSING)  # room kept beside the long mails
        self.assertNotIn('browser from', prompt)
        self.assertNotIn('from You', prompt)
        self.assertIn('from their own browser, not a message', prompt)
        self.assertLessEqual(len(prompt), search_ask.PROMPT_CHARS + 400)
        cited = found['sources'][0]
        self.assertEqual((cited['kind'], cited['from']), ('browser.visit', ''))
        self.assertTrue(cited['title'].startswith('Pilot training guide'))

    def test_a_question_about_some_days_keeps_only_those_days_pages(self):
        self.plan = {'question': True, 'person': None, 'said_by': 'both', 'from': '2026-10-15', 'to': '2026-10-15', 'about': 'pilot'}
        self.reply = 'You looked at a pilot training guide [1].'
        self.ask('what did I look up about the pilot yesterday?', 'all')
        prompt = self.prompts[-1]
        self.assertTrue(re.search(r'^\[\d+\] web page they opened, ', prompt, re.M))
        self.assertNotIn('pilot license cost', prompt)  # nine days ago
        for guide in re.findall(r'Pilot training guide (\d)', prompt):
            self.assertEqual(int(guide) % 2, 0)  # the odd ones are from two days ago

    def test_a_question_about_some_days_without_matching_words_reads_those_days_pages(self):
        self.plan = {'question': True, 'person': None, 'said_by': 'both', 'from': '2026-10-15', 'to': '2026-10-15', 'about': 'research before buying'}
        self.reply = 'You looked at pilot training guides [1].'
        self.ask('what did I research before buying yesterday?', 'all')
        prompt = self.prompts[-1]
        self.assertTrue(re.search(r'^\[\d+\] web page they opened, ', prompt, re.M))
        self.assertNotIn('pilot license cost', prompt)  # nine days ago
        self.plan = {**self.plan, 'about': ''}  # only the days
        self.ask('what did I look at yesterday?', 'all')
        self.assertTrue(re.search(r'^\[\d+\] web page they opened, ', self.prompts[-1], re.M))
        self.app.config = CONFIG  # without Browser history: the days' messages, as before
        self.ask('what did I look at yesterday?', 'all')
        self.assertNotIn('web page they opened', self.prompts[-1])

    def test_messages_only_without_browser_history(self):
        self.app.config = CONFIG
        self.ask('what did I read about the pilot?', 'all')
        self.assertNotIn('web page they opened', self.prompts[-1])
        self.assertNotIn('from their own browser', self.prompts[-1])


def web(source, kind, minutes_ago, title, url='', engine=None):
    """A page or search from Browser history, minutes before tg.NOW (Friday 2026-10-16 12:00 UTC)."""
    meta = {'from_me': True, **({'engine': engine} if engine else {})}
    return {'account_id': 'browser', 'source_id': source, 'kind': kind, 'occurred_at': (tg.NOW - tg.dt.timedelta(minutes=minutes_ago)).isoformat(),
            'title': title, 'body': url, 'metadata': meta, 'deleted': False}


class WebHistory(unittest.TestCase):
    """A question about the owner's own web searches or pages ("what did I research on the search engine this week?")
    reads their searches, each with the pages opened right after it, in the days asked, never mail that only names the
    search engine; a page opened again is one; the answer gives topics."""
    add, ask = tg.Graph.add, SearchAsk.ask
    BROWSER = Browsing.BROWSER
    THIS_WEEK = {'from': '2026-10-12', 'to': '2026-10-16'}
    DAY = 24 * 60

    def setUp(self):
        SearchAsk.setUp(self)
        self.app.config = {'accounts': [*CONFIG['accounts'], self.BROWSER]}
        self.add(*[work_mail(1, f'Search Engine <news{i}@engine.example>', f'Engine Cloud news {i}', 'Engine Cloud has a new console.') for i in range(6)])
        self.add(web('s1', 'browser.search', 2 * self.DAY, 'quiet kettle', engine='Engine'),
                 web('v1', 'browser.visit', 2 * self.DAY - 2, 'Ten quiet kettles compared', 'https://reviews.example.com/kettles'),
                 web('v2', 'browser.visit', 2 * self.DAY - 4, 'Kettle buying guide', 'https://shop.example.com/guide'),
                 web('v3', 'browser.visit', 2 * self.DAY - 60, 'Unrelated later page', 'https://news.example.com/x'),  # an hour on
                 web('s2', 'browser.search', self.DAY, 'train tickets to the coast', engine='Engine'),
                 web('v4', 'browser.visit', self.DAY - 1, 'Coast line timetable', 'https://rail.example.com/coast'),
                 web('s0', 'browser.search', 9 * self.DAY, 'old search', engine='Engine'))  # last week
        self.add(*[web(f'a{d}', 'browser.visit', d * self.DAY + 30, 'Engine Cloud: you are now signed in to the CLI', 'https://cloud.engine.example/cli/done')
                   for d in (1, 2, 3)])
        self.prompts.clear()

    def asked(self, about='', what='searches', reply='You looked into quiet kettles [1] and train tickets to the coast [4].'):
        self.plan = {'question': True, 'person': None, 'said_by': 'both', **self.THIS_WEEK, 'about': about, 'web': what}
        self.reply = reply
        return self.ask('what things did I research on the search engine this week?', 'all')

    def test_searches_and_the_pages_after_them_not_mail_about_the_engine(self):
        found = self.asked()
        prompt = self.prompts[-1]
        self.assertIn('Below is what their own browser history has for it.', prompt)
        self.assertIn('the web searches they made from Mon 2026-10-12 to Fri 2026-10-16, each followed by the pages they opened right after it', prompt)
        self.assertEqual(re.findall(r'^\[\d+\] web search they made on Engine, \w{3} [\d-]{10} \d\d:\d\d: (.+)$', prompt, re.M), ['quiet kettle', 'train tickets to the coast'])
        for page in ('Ten quiet kettles compared', 'Kettle buying guide', 'Coast line timetable'):
            self.assertIn(page, prompt)
        self.assertNotIn('Unrelated later page', prompt)  # an hour after: not what followed the search
        self.assertNotIn('old search', prompt)  # last week
        self.assertNotIn('Engine Cloud news', prompt)  # mail that only names the engine
        self.assertNotIn('signed in to the CLI', prompt)  # a page with no search before it
        self.assertIn('as a few topics', prompt)
        self.assertIn('never list every page', prompt)
        self.assertEqual([s['title'] for s in found['sources']], ['quiet kettle', 'train tickets to the coast'])
        self.assertEqual(self.lookups, [])  # never their mailboxes

    def test_the_engine_kept_as_its_subject_still_reads_the_weeks_searches(self):
        self.asked(about='Engine')
        prompt = self.prompts[-1]
        self.assertIn('quiet kettle', prompt)
        self.assertIn('train tickets to the coast', prompt)
        self.assertIn('None of them is about “Engine”: say so first', prompt)
        self.assertNotIn('Engine Cloud news', prompt)

    def test_a_subject_reads_its_searches_first(self):
        self.asked(about='kettle')
        prompt = self.prompts[-1]
        self.assertIn('Those about “kettle” come first', prompt)
        self.assertNotIn('None of them', prompt)

    def test_pages_opened_again_are_one_with_each_time(self):
        self.asked(what='pages')
        prompt = self.prompts[-1]
        self.assertIn('web pages they opened from Mon 2026-10-12', prompt)
        self.assertEqual(prompt.count('signed in to the CLI'), 1)
        self.assertRegex(prompt, r'web page they opened 3 times, Tue 2026-10-13 \d\d:\d\d, Wed 2026-10-14 \d\d:\d\d, Thu 2026-10-15 \d\d:\d\d: Engine Cloud')
        self.assertNotIn('quiet kettle\n', prompt)  # searches are not pages

    def test_no_searches_in_those_days_says_so(self):
        self.THIS_WEEK = {'from': '2026-10-16', 'to': '2026-10-16'}
        found = self.asked(reply='You made no web searches today.')
        self.assertIn('Their browser history has no web searches from Fri 2026-10-16 to Fri 2026-10-16. Say that plainly', self.prompts[-1])
        self.assertEqual(found['answer'], 'You made no web searches today.')

    def test_without_browser_history_it_reads_messages_as_before(self):
        self.app.config = CONFIG
        self.plan = {'question': True, 'person': None, 'said_by': 'both', **self.THIS_WEEK, 'about': 'Engine', 'web': 'searches'}
        self.ask('what did I research on the search engine this week?', 'all')
        self.assertIn('Engine Cloud news', self.prompts[-1])
        self.assertNotIn('browser history', self.prompts[-1])
        self.assertNotIn('"web"', self.plans[-1])  # nor does the first turn ask about it

    def test_the_first_turn_asks_about_web_only_with_browser_history(self):
        self.asked()
        self.assertIn('"web": "searches" or "pages"', self.plans[-1])
        self.assertIn('never the search engine, browser or website it was on', self.plans[-1])
        day = search_ask.dt.date(2026, 10, 16)
        self.assertNotIn('web', search_ask.plan_prompt('a question', day).split('Typed:')[0].replace('website', ''))
        self.assertEqual(search_ask.parse_plan('{"web": "searches"}')['web'], 'searches')
        self.assertIsNone(search_ask.parse_plan('{"web": "mail"}')['web'])
        self.assertIsNone(search_ask.plan('what did I look up?', lambda p: '{"web": "pages"}', day)['web'])  # not in view: never

    def test_a_busy_week_is_bounded_and_spread_over_its_days(self):
        long = 'https://docs.example.com/' + 'a/' * 150
        self.add(*[web(f'many{i}', 'browser.search', i * 90 + 10, f'topic number {i}', engine='Engine') for i in range(60)],
                 *[web(f'after{i}', 'browser.visit', i * 90 + 9, f'Page after topic {i}', long + str(i)) for i in range(60)])
        self.asked()
        prompt = self.prompts[-1]
        searched = re.findall(r'^\[\d+\] web search they made on Engine, (\w{3}) ', prompt, re.M)
        self.assertLessEqual(len(searched), app_ask.WEB_SEARCHES)
        self.assertGreater(len(set(searched)), 2)  # over the week, not only its last afternoon
        self.assertLessEqual(len(prompt), search_ask.PROMPT_CHARS + 400)

    def test_collapse_keeps_messages_and_the_first_place(self):
        rows = [{'id': 1, 'kind': 'browser.visit', 'title': 'A', 'body': 'https://a.example', 'occurred_at': '1'},
                {'id': 2, 'kind': 'gmail.message', 'title': 'A', 'body': 'https://a.example', 'occurred_at': '2'},
                {'id': 3, 'kind': 'browser.visit', 'title': ' a ', 'body': 'https://a.example', 'occurred_at': '3'},
                {'id': 4, 'kind': 'browser.search', 'title': 'A', 'body': 'https://a.example', 'occurred_at': '4'}]
        got = search_ask.collapse(rows)
        self.assertEqual([(r['id'], r.get('times')) for r in got], [(1, ['1', '3']), (2, None), (4, None)])
        self.assertNotIn('times', rows[0])  # the rows given stay as they were


class QuestionsLanguage(unittest.TestCase):
    def read(self, **plan):
        return search_ask.parse_plan(json.dumps({'question': True, **plan}))

    def test_the_apps_own_lines_follow_the_question(self):
        nothing = 'I found nothing about it.'
        for lang, wanted in (('nl', 'nl'), ('NL-be', 'nl'), ('pt', 'pt-BR'), ('zh', 'zh-CN'), ('en', 'en')):
            self.assertEqual(search_ask.say(self.read(lang=lang), nothing), i18n.t(nothing, lang=wanted), lang)
        self.assertNotEqual(i18n.t(nothing, lang='nl'), nothing)

    def test_an_unclear_or_unknown_one_is_as_the_app(self):
        for plan in ({}, {'lang': None}, {'lang': 3}, {'lang': 'sv'}, {'lang': '-'}):
            self.assertEqual(search_ask.say(self.read(**plan), 'I found nothing about it.'), 'I found nothing about it.', plan)
        self.assertEqual(search_ask.say(None, 'I looked further: {}', 'Yes.'), 'I looked further: Yes.')


class PersonAndDays(unittest.TestCase):
    """A question about someone and some days ("what did Andrea say last week?") reads that person's messages from those
    days, found through the Graph, never any text with the name in it or messages from another time."""
    add, ask = tg.Graph.add, SearchAsk.ask

    def setUp(self):
        SearchAsk.setUp(self)
        self.add(work_mail(7, 'Andrea Vale <andrea@initech.example>', 'Rollout', 'The rollout slips to Thursday.'),
                 work_mail(20, 'Andrea Vale <andrea@initech.example>', 'Invoices', 'Old note about invoices.'),
                 work_mail(6, 'Andreas Berg <andreas@globex.example>', 'Pilot', 'Andreas here about the pilot.'),
                 work_mail(6, 'Kim Vale <kim@initech.example>', 'Hello', 'Andrea said hi to everyone.'))
        self.graph()

    def graph(self):
        with self.store.connect() as db:
            db.isolation_level = None
            graph.build(db, CONFIG, tg.NOW.isoformat())

    def person(self, address):
        with self.store.connect() as db:
            return db.execute("SELECT id FROM graph_nodes WHERE kind='person' AND id=?", ('email:' + address,)).fetchone()[0]

    def test_only_their_messages_from_those_days(self):
        self.plan = {'question': True, 'person': 'Andrea', 'said_by': 'person', **LAST_WEEK, 'about': ''}
        self.reply = 'On Fri 9 Oct Andrea said the rollout slips to Thursday [1].'
        found = self.ask('what did Andrea say last week?')
        prompt = self.prompts[-1]
        self.assertIn('The rollout slips to Thursday.', prompt)
        self.assertNotIn('Old note about invoices', prompt)  # her message from another week
        self.assertNotIn('Andreas here', prompt)  # Andreas is another name
        self.assertNotIn('Andrea said hi', prompt)  # someone else's message with her name in it
        self.assertIn('Andrea Vale', prompt)
        self.assertIn('2026-10-05 to', prompt)
        self.assertEqual([s['title'] for s in found['sources']], ['Rollout'])
        self.assertEqual(found['messages'], [])  # nothing else it read

    def test_only_what_is_about_the_question_is_listed(self):
        self.plan = {**self.plan, 'about': 'pilot'}
        self.add(work_mail(3, 'Ada Flint <ada@initech.example>', 'Pilot budget', 'The pilot budget is 40,000.'))
        titles = lambda found, key: [m['title'] for m in found[key]]
        numbered = lambda title: next(re.search(r'\[(\d+)\]', line)[1] for line in self.prompts[-1].splitlines() if line.endswith(': ' + title))
        self.ask('what is up with the pilot?')
        timing, budget = numbered('Pilot timing'), numbered('Pilot budget')
        self.reply = f'The pilot moves to March [{timing}].\nABOUT {timing}, {budget}'
        found = self.ask('what is up with the pilot?')
        self.assertEqual((found['answer'], titles(found, 'sources'), titles(found, 'messages')), ('The pilot moves to March.', ['Pilot timing'], ['Pilot budget']))
        self.assertNotIn('about', found)
        self.reply = 'I found nothing about it. [0]\nABOUT 0'  # nothing is about it: nothing is listed, a plane's pilot least of all
        found = self.ask('what is up with the pilot?')
        self.assertEqual((found['answer'], found['sources'], found['messages']), ('I found nothing about it.', [], []))
        self.reply = 'The pilot moves to March [1].'  # it didn't say: the page's own search stays
        self.assertNotIn('messages', self.ask('what is up with the pilot?'))

    def test_the_last_line_is_never_part_of_the_answer(self):
        found = [{'id': n, 'kind': 'gmail.message', 'title': '', 'from': '', 'at': ''} for n in (11, 12, 13)]
        for reply, about in (('Yes [2].\nABOUT 2, 3', [12, 13]), ('Yes [2].\n**ABOUT: [1] [9]**', [12, 11]), ('Yes [2]. [0]\n\nABOUT 0', [12]), ('Yes [2].\nABOUT', [12]),
                             ('Yes [2]. ABOUT 1', [12, 11]), ('Yes [2].\nABOUT 3, S1', [12, 13])):
            got = search_ask.parse(reply, found)
            self.assertEqual((got['answer'], got['about']), ('Yes.', about), reply)
        self.assertNotIn('about', search_ask.parse('It is about 3 days [1].', found))
        self.assertIsNone(search_ask.parse('NONE\nABOUT 0', found))

    def test_the_days_are_the_owners_own(self):
        tz = tg.dt.timezone(tg.dt.timedelta(hours=2))
        start, until = search_ask.bounds(tg.dt.date(2026, 10, 5), tg.dt.date(2026, 10, 11), tz)
        self.assertEqual((start, until), ('2026-10-04T22:00:00+00:00', '2026-10-11T22:00:00+00:00'))  # midnight to midnight there
        self.assertEqual(search_ask.last_week(tg.dt.date(2026, 11, 8)), (tg.dt.date(2026, 10, 26), tg.dt.date(2026, 11, 1)))
        self.assertEqual(search_ask.last_week(tg.dt.date(2026, 11, 9)), (tg.dt.date(2026, 11, 2), tg.dt.date(2026, 11, 8)))
        got = search_ask.parse_plan('Sure: {"question": true, "person": "Andrea", "said_by": "person", "from": "2026-10-11", "to": "2026-10-05", "about": ""}')
        self.assertEqual((got['person'], got['start'], got['end']), ('Andrea', tg.dt.date(2026, 10, 5), tg.dt.date(2026, 10, 11)))
        self.assertIsNone(search_ask.parse_plan('no idea'))
        self.assertFalse(search_ask.parse_plan('{"question": false}')['question'])

    def test_a_time_without_a_person_marks_what_is_not_of_those_days(self):
        self.add(work_mail(1, 'Lee Park <lee@initech.example>', 'Pilot again', 'The pilot is on track.'))
        self.plan = {'question': True, 'person': None, 'said_by': 'both', 'from': '2026-10-12', 'to': '2026-10-16', 'about': 'pilot'}
        self.ask('what changed about the pilot this week?')
        self.assertIn('The pilot is on track.', self.prompts[-1])
        self.assertRegex(self.prompts[-1], r'another time from [^\n]*\n<<<Andreas here about the pilot')  # 6 days ago: last week, and said so
        self.assertIn('moves to March', self.prompts[-1])  # Kim's, 2 days ago: this week too
        self.app.config = {**self.app.config, 'search_time': False}
        self.ask('what changed about the pilot this week?')
        self.assertNotIn('Andreas here about the pilot', self.prompts[-1])

    def test_nothing_in_those_days_says_so_and_gives_their_latest(self):
        self.plan = {'question': True, 'person': 'Andrea', 'said_by': 'person', 'from': '2026-10-12', 'to': '2026-10-16', 'about': ''}
        self.reply = 'Andrea Vale sent nothing this week. Her latest, on Fri 9 Oct, said the rollout slips to Thursday [1].'
        found = self.ask('what did Andrea say this week?')
        prompt = self.prompts[-1]
        self.assertIn('There are no messages from Andrea Vale', prompt)
        self.assertIn('Say that plainly first', prompt)
        self.assertIn('The rollout slips to Thursday.', prompt)  # her latest, with its date
        self.assertIn('Fri 2026-10-09', prompt)
        self.assertNotIn('Old note about invoices', prompt)
        self.assertEqual([s['title'] for s in found['sources']], ['Rollout'])

    def test_several_with_the_name_are_named(self):
        self.add(work_mail(8, 'Andrea Moss <andrea@moss.example>', 'Venue', 'The venue is booked.'))
        self.graph()
        self.plan = {'question': True, 'person': 'Andrea', 'said_by': 'person', **LAST_WEEK, 'about': ''}
        self.ask('what did Andrea say last week?')
        prompt = self.prompts[-1]
        self.assertIn('Other people with that name: ', prompt)
        self.assertIn('Andrea Moss', prompt)
        self.assertIn('Andrea Vale', prompt)
        self.assertNotIn('Andreas Berg', prompt)

    def test_a_suggested_question_comes_with_its_person_and_days(self):
        self.add(work_mail(2, 'Noor Lind <noor@initech.example>', 'Lunch again', 'Lunch next week?'))
        self.graph()
        andrea, noor = self.person('andrea@initech.example'), self.person('noor@initech.example')
        got = self.app.action('search_ask_examples', {'people': [noor, andrea, 'email:nobody@x.example']}, owner_dashboard=True)
        self.assertEqual([(p['name'], p['from'], p['to']) for p in got['people']], [('Andrea Vale', *LAST_WEEK.values())])  # Noor wrote this week only
        found = self.app.action('search_ask', {'query': 'what did Andrea say last week?', 'plan': {'person': andrea, **LAST_WEEK}}, owner_dashboard=True)
        self.assertEqual(self.plans, [])  # no first turn: it knows who and when
        self.assertIn('The rollout slips to Thursday.', self.prompts[-1])
        self.assertTrue(found['answer'])
        self.assertIn('search_ask_examples', machine_actions.DASHBOARD_ACTIONS)
        self.assertIn('search_ask_examples', machine_actions.OWNER_ACTIONS)

    def test_a_question_nothing_answers_says_so_whatever_the_plan(self):
        days = {'from': '2026-10-05', 'to': '2026-10-11'}
        for plan in ({'person': 'Quoxx', 'said_by': 'person', **days, 'about': 'zeppelin'},  # a name nobody has
                     {'person': 'Quoxx', 'called': 'relation', 'means': 'company', **days, 'about': 'zeppelin'},  # the same, taken for what someone is to them
                     {'about': 'zeppelin', 'words': ['quoxx']}, {'about': 'zeppelin', **days}, None):  # None: a plan it can't read
            for reply in ('', '  ', 'ABOUT 0'):  # an answer turn that says nothing, when there is one
                for staged in (False, True):
                    with self.subTest(plan=plan, reply=reply, staged=staged):
                        self.plan, self.reply = plan and {'question': True, **plan}, reply
                        search_ask._asked.clear()
                        found = self.app.action('search_ask', {'query': 'which quoxx zeppelin discount?', 'area': 'all', 'staged': staged}, owner_dashboard=True)
                        if found.get('more'):
                            found = self.app.action('search_ask', {'more': found['more']}, owner_dashboard=True)
                        self.assertEqual(found, NOTHING)
        self.plan = {'question': True, 'about': 'pilot'}
        for reply in ('', '[1]', '** [1]\nABOUT 1'):  # messages were read, and no words came back
            self.reply = reply
            self.assertEqual(self.ask('when does the pilot move?', 'work'), NOTHING, reply)
        self.reply = 'NONE\nABOUT 0'  # no question after all: the results stay as they are
        self.assertEqual(self.ask('kim pilot move', 'work'), {'none': True})

    def test_not_a_question_takes_one_small_turn(self):
        self.plan = {'question': False, 'person': 'Andrea', 'said_by': 'both', 'from': None, 'to': None, 'about': ''}
        self.assertEqual(self.ask('andrea vale invoices'), {'none': True})
        self.assertEqual((len(self.plans), self.prompts), (1, []))


def notes(days_ago, title, body, account='work', people=()):
    n = next(tg.counter)
    return {'account_id': account, 'source_id': f'n{n}', 'kind': 'meeting.notes', 'occurred_at': tg.at(days_ago), 'title': title, 'body': body,
            'deleted': False, 'metadata': {'attendees': list(people)}}


class AskMemory(unittest.TestCase):
    """What Ask reads besides messages (machine/app/ask_memory.py): promises, facts, a summary and meeting notes that
    match the question, each cited as what it is, fitted to the prompt, logged, and only of the area in view."""
    add, build, setUp, ask = tg.Graph.add, tg.Graph.build, SearchAsk.setUp, SearchAsk.ask
    KIM = 'email:kim@initech.example'

    def event(self, title):
        with self.store.connect() as db:
            return db.execute('SELECT id FROM events WHERE title=?', (title,)).fetchone()[0]

    def log(self):
        with self.store.connect() as db:
            return [tuple(r) for r in db.execute("SELECT kind,row_id,how,chars,score FROM memory_use WHERE purpose='ask' ORDER BY id")]

    def memory(self, prompt=None):
        """The part of the prompt that is not messages: '' when nothing matched."""
        prompt = self.prompts[-1] if prompt is None else prompt
        return prompt.split(ask_memory.INTRO, 1)[1].rsplit('\nQuestion: <<<', 1)[0] if ask_memory.INTRO in prompt else ''

    def fact(self, text, **more):
        """A fact from a note the owner wrote on a to-do."""
        if not getattr(self, 'noted', None):
            self.noted = self.store.suggest('other', 'Pay the vendor', 'Body', [self.event('Lunch')])['id']
            self.store.decide(self.noted, 'reject', 'we stopped using them', 'owner-note', 'dashboard')
        return self.store.remember_fact(text, 'owner-note', **more, quote='we stopped using them')

    def about_kim(self, **more):
        self.plan = {'question': True, 'person': 'Kim Vale', 'said_by': 'both', 'from': None, 'to': None, 'about': '', **more}

    def test_a_text_is_made_a_vector_once_for_a_whole_question(self):
        """The embedding server answers one request at a time: a text asked again waits behind the others."""
        self.app.config = {**CONFIG, 'embeddings': {'url': 'http://embed.invalid', 'model': 'm', 'dims': 2}}
        self.plan = {'question': True, 'about': 'pilot', 'words': ['move', 'March']}
        with mock.patch.object(embeddings, 'embed', side_effect=lambda settings, texts, timeout=120: [[1.0, 0.0] for _ in texts]) as embed, \
                mock.patch.object(embeddings, 'related', wraps=embeddings.related) as related:
            self.ask('when does the pilot start this time?', 'work')
        asked = [t for call in embed.call_args_list for t in call.args[1]]
        searched = [call.args[4] for call in related.call_args_list]
        self.assertEqual(sorted(searched), sorted(['pilot', 'when does the pilot start this time?', 'pilot move March']))
        self.assertLessEqual({embeddings.query_text(q) for q in searched}, {*asked})
        self.assertEqual(len(asked), len(set(asked)), asked)

    def test_the_question_is_searched_while_the_first_turn_reads_it(self):
        """One after the other, each would wait for the one that comes later, and the search would fail."""
        turn, here, model = threading.Event(), self.app.search_ask_rows, self.app.ask_model
        searched, beside = threading.Event(), threading.Barrier(2, timeout=20)
        question, asked = 'when does the pilot start this time?', []

        def reads(config, text):
            if 'reply with one JSON object' in text:
                self.assertTrue(searched.wait(20), 'the search waited for the first turn')
                turn.set()
            return model(config, text)

        def rows(words, *args, **more):
            asked.append(words)
            if words == question:
                self.assertFalse(turn.is_set())
                searched.set()
            else:
                beside.wait()  # the subject, and the subject with its words: side by side
            return here(words, *args, **more)
        self.plan = {'question': True, 'about': 'pilot', 'words': ['move', 'March']}
        self.app.ask_model = reads
        with mock.patch.object(self.app, 'search_ask_rows', rows):
            found = self.ask(question, 'work')
        self.assertEqual(found['answer'], 'Kim said the pilot moves to March.')
        self.assertEqual(sorted(asked), sorted([question, 'pilot', 'pilot move March']))  # each once
        self.assertEqual((len(self.plans), len(self.prompts)), (1, 1))

    def test_a_question_whose_vector_did_not_come_is_searched_again(self):
        """As before it was searched ahead: its own vector failed once, and the search for the answer asks anew."""
        self.app.config = {**CONFIG, 'embeddings': {'url': 'http://embed.invalid', 'model': 'm', 'dims': 2}}
        question, asked = 'when does the pilot start this time?', []

        def embed(settings, texts, timeout=120):
            asked.extend(texts)
            if asked.count(embeddings.query_text(question)) == 1:
                raise embeddings.EmbeddingError('busy')
            return [[1.0, 0.0] for _ in texts]
        for about in ('', 'pilot'):
            with self.subTest(about=about), mock.patch.object(embeddings, 'embed', embed):
                asked.clear()
                self.app.store.__dict__.pop('asked_vectors', None)
                self.plan = {'question': True, 'about': about}
                self.assertEqual(self.ask(question, 'work')['answer'], 'Kim said the pilot moves to March.')
                self.assertEqual(asked.count(embeddings.query_text(question)), 2)

    def test_the_answer_reads_the_same_whichever_way_it_was_searched(self):
        self.add(*(work_mail(9 + n, 'Lee Park <lee@initech.example>', f'Budget {n}', 'The pilot budget in March.') for n in range(12)))
        for plan in ({'about': 'pilot', 'words': ['budget']}, {'about': 'pilot'}, {'about': ''}):
            with self.subTest(plan=plan):
                self.prompts.clear()
                self.plan = {'question': True, **plan}
                self.ask('when does the pilot budget start?', 'work')
                found = self.app.search_ask_found
                with mock.patch.object(self.app, 'search_ask_found', lambda *a: found(*a[:5])):  # nothing searched ahead
                    self.ask('when does the pilot budget start?', 'work')
                self.assertEqual(self.prompts[0], self.prompts[1])

    def test_nothing_matches_and_the_prompt_is_the_one_it_was(self):
        self.fact('The owner flies on Tuesdays.')  # no embeddings here: no fact by meaning
        self.store.promise({'direction': 'theirs', 'event_id': self.event('Lunch'), 'who': 'Lee Park', 'what': 'book the table'})
        found = self.ask('what did kim say about the pilot?', 'work')
        self.assertNotIn('memory', found)
        self.assertEqual(self.memory(), '')
        with mock.patch.object(app_ask.ask_memory, 'read', return_value=('', {})):
            self.ask('what did kim say about the pilot?', 'work')
        self.assertEqual(self.prompts[0], self.prompts[1])  # the same text as without the blocks
        self.assertEqual({'signal'}, {r[0] for r in self.log()})
        self.assertEqual(self.ask('what did zephyr quoxx say'), NOTHING)  # nothing found at all: still no turn
        self.assertEqual(len(self.prompts), 2)

    def test_a_promise_in_a_found_message_is_cited_as_a_promise(self):
        made = self.store.promise({'direction': 'theirs', 'event_id': self.event('Pilot timing'), 'who': 'Kim Vale', 'what': 'send the new pilot plan',
                                   'due': '2026-10-20'})
        self.reply = 'Kim promised the new pilot plan by October 20 [P1], after moving the pilot to March [1].'
        found = self.ask('what did kim say about the pilot?', 'work')
        self.assertEqual(found['answer'], 'Kim promised the new pilot plan by October 20, after moving the pilot to March.')
        self.assertEqual([s['title'] for s in found['sources']], ['Pilot timing'])  # the message stays a message
        self.assertEqual([(m['type'], m['id'], m['title'], m['from'], m['state']) for m in found['memory']],
                         [('promise', made['id'], 'send the new pilot plan', 'Kim Vale', 'open')])
        self.assertIn('[P1] Promise by Kim Vale to the owner, open, due 2026-10-20, said 2026-10-14: <<<send the new pilot plan>>>', self.memory())
        self.assertLess(self.prompts[-1].index('[1] gmail from Kim Vale'), self.prompts[-1].index(ask_memory.INTRO))
        row = next(r for r in self.log() if r[0] == 'promise')
        self.assertEqual(row[:3], ('promise', str(made['id']), 'search'))
        self.assertEqual(row[3], len(self.memory().strip()))  # the characters of its line, never its text
        self.reply = 'It is in [P4] and [F1].'  # a tag its prompt never had is no source
        self.assertNotIn('memory', self.ask('what did kim say about the pilot?', 'work'))

    def todo(self, title, body, account='work', status='pending', message=None, **more):
        with self.store.connect() as db:
            sid = f'todo-{title}'
            db.execute('INSERT INTO suggestions(id,dedupe_key,title,body,event_ids,account_ids,status,area,due,created_at) VALUES(?,?,?,?,?,?,?,?,?,?)',
                       (sid, sid, title, body, json.dumps([self.event(message)] if message else []), json.dumps([account]), status, more.get('area'), more.get('due'), tg.at(1)))
        return sid

    def test_an_open_to_do_that_holds_the_answer_is_read(self):
        made = self.todo('Reschedule your dentist appointment', 'They offer Thursday at 9 or Friday at 2.', due='2026-10-20')
        self.todo('Renew the parking permit', 'It ends this month.')
        self.reply = 'It has to move: Thursday at 9 or Friday at 2 [T1].'
        found = self.ask('When is my dentist appointment?')
        self.assertEqual(found['answer'], 'It has to move: Thursday at 9 or Friday at 2.')
        self.assertEqual([(m['type'], m['id'], m['title']) for m in found['memory']], [('todo', made, 'Reschedule your dentist appointment')])
        self.assertIn('due 2026-10-20', self.memory())
        self.assertNotIn('parking', self.memory())
        self.assertEqual([r[:3] for r in self.log() if r[0] == 'history'], [('history', made, 'match')])
        self.assertEqual(len(self.prompts), 1)  # no turn of the model more

    def test_a_to_do_is_found_by_the_subject_in_another_language(self):
        self.todo('Reschedule your dentist appointment', 'They offer Thursday at 9.')
        self.plan = {'question': True, 'about': 'tandarts', 'words': ['dentist']}
        self.ask('wanneer moet ik naar de tandarts?')
        self.assertIn('They offer Thursday at 9', self.memory())

    def test_only_open_to_dos_of_the_area_in_view(self):
        self.todo('Dentist one', 'On the personal account.', 'chat')
        self.todo('Dentist two', 'Placed in Personal, from work mail.', area='personal')
        self.todo('Dentist three', 'Finished already.', status='completed')
        self.todo('Dentist four', 'From a thread about their own life.', message='Pilot timing')
        self.todo('Dentist five', 'For work.')
        with self.store.connect() as db:
            shared_graph.ensure(db)
            row = db.execute("SELECT id,kind,metadata FROM events WHERE title='Pilot timing'").fetchone()
            db.execute("INSERT INTO share_threads(thread,verdict,at) VALUES(?,'personal',?)",
                       (shared_graph.thread_of(row['kind'], json.loads(row['metadata']), row['id']), tg.at(0)))
        self.ask('when is the dentist?', 'work')
        self.assertEqual(re.findall(r'Dentist \w+', self.memory()), ['Dentist five'])
        self.ask('when is the dentist?', 'personal')
        self.assertEqual({*re.findall(r'Dentist \w+', self.memory())}, {'Dentist one', 'Dentist two'})

    def test_a_promise_the_review_placed_in_personal_stays_out_of_a_work_question(self):
        """A promise's area is the review's word on it, else its mailbox's (row_sides.promise_side): one placed in
        Personal on a work message is not in a Work question's memory."""
        made = self.store.promise({'direction': 'theirs', 'event_id': self.event('Pilot timing'), 'who': 'Kim Vale', 'what': 'send the new pilot plan',
                                   'due': '2026-10-20'})
        self.reply = 'Kim moved the pilot to March [1].'
        self.ask('what did kim say about the pilot?', 'work')
        self.assertIn('send the new pilot plan', self.memory())
        with self.store.connect() as db:
            db.execute("UPDATE promises SET area='personal' WHERE id=?", (made['id'],))
        self.ask('what did kim say about the pilot?', 'work')
        self.assertNotIn('send the new pilot plan', self.memory())

    def test_a_question_about_a_person_gets_their_promises_and_summary(self):
        self.add(work_mail(40, 'Kim Vale <kim@initech.example>', 'Old contract', 'I will send the signed contract.'),
                 work_mail(50, 'Kim Vale <kim@initech.example>', 'Older still', 'I will send the logo.'),
                 work_mail(1, 'Sam <sam@acme.example>', 'Re: Pilot timing', 'I will confirm the March dates.', thread='tsent'))
        self.build()
        open_one = self.store.promise({'direction': 'theirs', 'event_id': self.event('Old contract'), 'who': 'Kim Vale', 'what': 'send the signed contract'})
        gone = self.store.promise({'direction': 'theirs', 'event_id': self.event('Older still'), 'who': 'Kim Vale', 'what': 'send the logo'})
        self.store.promise({'id': gone['id'], 'status': 'kept', 'reason': 'The logo came in', 'event_ids': [self.event('Old contract')]})
        self.store.promise({'direction': 'theirs', 'event_id': self.event('Lunch'), 'who': 'Lee Park', 'what': 'book the table'})  # someone else's
        with self.store.connect() as db:
            person_summary.save(db, self.KIM, [{'kind': 'now', 'text': 'Moving the pilot to March with the budget unchanged.',
                                                 'sources': [f"E{self.event('Pilot timing')}"]}], tg.NOW.isoformat(), {'work': 'work', 'chat': 'personal'})
        self.about_kim()
        self.reply = 'Kim still owes the signed contract [P1] and is moving the pilot to March [S1].'
        found = self.ask('what is open with kim vale?', 'work')
        text = self.memory()
        self.assertIn('<<<send the signed contract>>>', text)
        self.assertIn(', done, no longer open, said', text)  # closed in the last 30 days: still told, as kept
        self.assertNotIn('book the table', text)
        self.assertIn('Summary of Kim Vale', text)
        self.assertIn('<<<Moving the pilot to March with the budget unchanged.>>>', text)
        self.assertEqual([(m['type'], m['id']) for m in found['memory']], [('promise', open_one['id']), ('person', self.KIM)])
        self.assertEqual(found['memory'][1]['title'], 'Kim Vale')
        log = self.log()
        self.assertEqual({('promise', str(open_one['id']), 'about'), ('promise', str(gone['id']), 'about'), ('record', self.KIM, 'about')},
                         {r[:3] for r in log if r[0] != 'signal'})
        with self.store.connect() as db:  # closed longer ago than CLOSED_DAYS: no longer brought up
            db.execute('UPDATE promises SET updated_at=? WHERE id=?', (tg.at(ask_memory.CLOSED_DAYS + 1), gone['id']))
        self.ask('what is open with kim vale?', 'work')
        self.assertNotIn('send the logo', self.memory())
        self.about_kim(**{'from': '2026-10-01', 'to': '2026-10-16'})  # a question about some days: the ones said in them
        self.ask('what did kim vale promise this month?', 'work')
        self.assertNotIn('send the signed contract', self.memory())

    def test_facts_on_a_named_organization_and_by_meaning(self):
        self.build()
        tied = self.fact('Initech renews for eight seats in January.', about=['org:initech.example'])
        self.fact('The owner flies on Tuesdays.')
        self.fact('Kim Vale takes calls after ten.', about=[self.KIM])  # on one of its people: read too, after its own
        self.reply = 'Initech renews for eight seats in January [F1].'
        found = self.ask('how many seats does initech renew for?', 'work')
        self.assertEqual([(m['type'], m['id'], m['title']) for m in found['memory']], [('fact', tied['id'], 'Initech renews for eight seats in January.')])
        self.assertEqual(found['sources'], [])
        self.assertIn('[F1] Learned 2026-10-16: <<<Initech renews for eight seats in January.>>>', self.memory())
        self.assertIn('[F2] Learned 2026-10-16: <<<Kim Vale takes calls after ten.>>>', self.memory())
        self.assertNotIn('Tuesdays', self.memory())
        self.assertIn(('fact', str(tied['id']), 'about'), [r[:3] for r in self.log()])
        with self.store.connect() as db:
            self.assertEqual(2, db.execute('SELECT count(*) FROM facts WHERE used_at IS NOT NULL').fetchone()[0])  # read for a question: used
        # By meaning: the question's vector against each fact's, one local embedding request, no model turn
        self.app.config = {**CONFIG, 'embeddings': {'url': 'http://embed.invalid', 'model': 'm', 'dims': 2}}
        close = self.fact('Flights are booked through the travel desk.')
        vector = lambda t: [1.0, 0.0] if 'travel desk' in t or 'book a flight' in t else [0.3, 0.954] if 'Tuesdays' in t else [0.0, 1.0]
        with mock.patch.object(embeddings, 'embed', side_effect=lambda settings, texts, timeout=120: [vector(t) for t in texts]) as embed, \
                mock.patch.object(embeddings, 'related', side_effect=embeddings.EmbeddingError('down')):
            self.ask('how do i book a flight here?', 'work')
            asked = [t for call in embed.call_args_list for t in call.args[1]]
            self.assertEqual(len(asked), len(set(asked)))  # nothing twice: the question ahead, with the first turn, then the facts that have no vector yet
            self.assertEqual(embed.call_count, 2)
            self.ask('how do i book a flight here?', 'work')
            self.assertEqual(embed.call_count, 2)  # now they have
        self.assertIn('travel desk', self.memory())
        self.assertNotIn('Initech renews', self.memory())  # far from the question, and it names no Initech
        self.assertNotIn('Tuesdays', self.memory())  # 0.3: under FACT_FLOOR... a fact has to be about the question
        row = [r for r in self.log() if r[0] == 'fact'][-1]
        self.assertEqual((row[1], row[2], row[4]), (str(close['id']), 'closeness', 1.0))

    def test_a_project_and_an_organization_named_in_the_question(self):
        pilot = self.event('Pilot timing')
        with self.store.connect() as db:
            graph.save_board(db, {'name': 'Rollouts', 'stages': ['Planned', 'Agreed', 'Live']}, tg.NOW.isoformat())
            node = graph.set_stage(db, 'Northwind rollout', 'Agreed', 'review', tg.NOW.isoformat(), board='Rollouts', reason='Kim agreed to March',
                                   event_id=pilot, next_step='Send the rollout plan')['node_id']
            graph.label(db, [pilot], 'Northwind rollout', 'review', tg.NOW.isoformat())
        self.build()
        with self.store.connect() as db:
            graph.set_role(db, 'org:initech.example', 'customer', 'owner', tg.NOW.isoformat())
        self.reply = 'It is agreed, and the next step is to send the rollout plan [S1].'
        found = self.ask('where does the northwind rollout stand?', 'work')
        self.assertEqual([(m['type'], m['id'], m['title']) for m in found['memory']], [('project', node, 'Northwind rollout')])
        self.assertIn('[S1] Project Northwind rollout: <<<stage Agreed (Kim agreed to March); next step: Send the rollout plan; ', self.memory())
        self.assertIn(('record', node, 'match'), [r[:3] for r in self.log()])
        self.ask('what is new at northwind and initech?', 'work')  # a name's first word, when no other record has it
        self.assertIn('Project Northwind rollout', self.memory())
        self.assertIn('Organization Initech: <<<customer>>>', self.memory())
        asked = len(self.prompts)
        found = self.ask('what is new at northwind and initech?', 'personal')  # known only from Work: not a record of this area
        # nothing of it in Personal: no message has its words (its question words don't count) and no record goes in
        self.assertEqual((found, len(self.prompts)), (NOTHING, asked))
        asked = len(self.prompts)
        self.ask('what did they say about the rollout plan?', 'work')  # a word of the name is not the name
        self.assertNotIn('Project Northwind', self.memory() if len(self.prompts) > asked else '')  # no message has its words: no turn at all

    def test_meeting_notes_the_search_found(self):
        self.add(notes(3, 'Pilot kickoff', 'Agreed in the room: the pilot starts with twelve seats and Kim owns the rollout plan.'),
                 notes(4, 'Pilot at home', 'The pilot light of the boiler is fixed on Saturday.', account='chat'))
        self.reply = 'The pilot starts with twelve seats [M1].'
        found = self.ask('how many seats does the pilot start with?', 'work')
        self.assertEqual([(m['type'], m['id'], m['title'], m['kind']) for m in found['memory']],
                         [('meeting', self.event('Pilot kickoff'), 'Pilot kickoff', 'meeting.notes')])
        self.assertIn('[M1] Meeting notes, 2026-10-13: Pilot kickoff\n<<<Agreed in the room: the pilot starts with twelve seats', self.memory())
        self.assertNotIn('boiler', self.prompts[-1])  # the other area's notes
        self.assertNotIn('Pilot kickoff', self.prompts[-1].split(ask_memory.INTRO)[0])  # notes are no message
        self.assertIn(('signal', str(self.event('Pilot kickoff')), 'search'), [r[:3] for r in self.log()])
        self.ask('how many seats does the pilot start with?', 'personal')
        self.assertIn('boiler', self.memory())
        self.assertNotIn('twelve seats', self.prompts[-1])

    def test_a_documents_part_that_answers_is_cited_as_a_document_with_where_it_is(self):
        from machine.sources import doc_pages
        text = ('General notes about the account and its people. ' * 500) + '\n\n# Seats\n\nThe pilot starts with twelve seats in March.'
        self.add(doc_pages.page({'id': 'work'}, 'google', 'f1', 'Initech pilot plan', tg.at(3), text, 'https://docs.google.com/d/f1', True),
                 doc_pages.page({'id': 'chat'}, 'google', 'f2', 'Boiler', tg.at(3), 'The pilot light of the boiler has twelve settings.', '', True))
        self.reply = 'It starts with twelve seats [D1], as Kim said [1].'
        found = self.ask('how many seats does the pilot start with?', 'work')
        self.assertEqual(found['answer'], 'It starts with twelve seats, as Kim said.')
        self.assertEqual([(m['type'], m['title'], m['from']) for m in found['memory']], [('document', 'Initech pilot plan', 'Seats')])
        self.assertIn('[D1] Document, ', self.memory())
        self.assertIn('\n<<<Initech pilot plan · Seats: The pilot starts with twelve seats in March.>>>', self.memory())  # all of it data
        self.assertNotIn('boiler', self.prompts[-1])  # the other area's document
        self.assertLessEqual(len(self.memory()), ask_memory.MEMORY_CHARS)

    def test_the_other_areas_memory_never_goes_in(self):
        self.build()
        robin = self.event('Robin Hart')
        self.store.promise({'direction': 'theirs', 'event_id': robin, 'who': 'Robin Hart', 'what': 'bring the pilot photos'})
        self.store.remember_fact('Kim Vale is training for a marathon.', 'ai:1', about=[self.KIM], source='ai:Notes', side='personal')
        self.add(work_mail(1, 'Dr. Ash <ash@clinic.example>', 'Pilot appointment', 'Your pilot appointment is on Monday.', thread='tpriv'))
        with self.store.connect() as db:
            shared_graph.ensure(db)
            row = db.execute("SELECT id,kind,metadata FROM events WHERE title='Pilot appointment'").fetchone()
            db.execute('INSERT INTO share_threads(thread,verdict,at) VALUES(?,?,?)',
                       (shared_graph.thread_of(row['kind'], json.loads(row['metadata']), row['id']), 'personal', tg.NOW.isoformat()))
            person_summary.save(db, self.KIM, [{'kind': 'who', 'text': 'Plays in the same tennis club.', 'sources': [f'E{robin}']},
                                                 {'kind': 'now', 'text': 'Moving the pilot to March.', 'sources': [f"E{self.event('Pilot timing')}"]}],
                                  tg.NOW.isoformat(), {'work': 'work', 'chat': 'personal'})
        self.store.promise({'direction': 'theirs', 'event_id': row['id'], 'who': 'Dr. Ash', 'what': 'send the pilot results'})
        self.about_kim(about='pilot')
        self.ask('what about kim vale and the pilot?', 'work')
        for private in ('pilot photos', 'marathon', 'tennis club', 'pilot results'):
            self.assertNotIn(private, self.prompts[-1])
        self.assertIn('Moving the pilot to March.', self.memory())
        self.ask('what about kim vale and the pilot?', None)  # All: the owner's own view of everything
        self.assertIn('marathon', self.memory())
        self.assertIn('tennis club', self.memory())
        self.plan = {'question': True, 'person': None, 'said_by': 'both', 'from': None, 'to': None, 'about': ''}
        self.ask('what is going on with the pilot', 'personal')
        self.assertIn('pilot photos', self.memory())
        self.assertNotIn('Moving the pilot', self.prompts[-1])
        self.ask('what is going on with the pilot', 'work')
        self.assertNotIn('pilot results', self.prompts[-1])  # with Work, never a thread about the owner's own life

    def test_a_promise_goes_with_the_best_messages_only(self):
        self.add(*(work_mail(3 + n, 'Lee Park <lee@initech.example>', f'Pilot part {n}', 'pilot notes') for n in range(6)))
        self.build()
        made = [self.store.promise({'direction': 'theirs', 'event_id': self.event(f'Pilot part {n}'), 'who': 'Lee Park', 'what': f'send pilot part {n}'})['id'] for n in range(6)]
        self.ask('where are the pilot notes?', 'work')
        told = [int(r[1]) for r in self.log() if r[0] == 'promise']
        self.assertTrue(0 < len(told) <= ask_memory.PROMISE_HITS, told)  # not one for each of the messages found
        self.assertTrue(set(told) <= set(made))

    def test_it_fits_the_prompt_and_its_own_share(self):
        self.add(*(work_mail(3 + n, 'Kim Vale <kim@initech.example>', f'Pilot part {n}', 'pilot ' + 'word ' * 400) for n in range(8)))
        self.build()
        for n in range(8):
            self.store.promise({'direction': 'theirs', 'event_id': self.event(f'Pilot part {n}'), 'who': 'Kim Vale', 'what': f'send pilot part {n} ' + 'x' * 60})
            self.fact(f'Initech pilot fact {n}: ' + 'y' * 200, about=['org:initech.example'])
        self.add(notes(1, 'Pilot review', 'pilot ' + 'notes ' * 600), notes(2, 'Pilot retro', 'pilot ' + 'retro ' * 600))
        self.ask('what is the state of the initech pilot?', 'work')
        prompt, text = self.prompts[-1], self.memory()
        self.assertLessEqual(len(prompt), search_ask.PROMPT_CHARS)
        self.assertLessEqual(len(ask_memory.INTRO) + len(text), ask_memory.MEMORY_CHARS)
        self.assertEqual(text.count('[P'), ask_memory.PROMISES)
        self.assertTrue(text.rstrip().endswith('>>>'))  # whole lines only: none cut in the middle
        self.assertIn('[1] gmail from Kim Vale', prompt)  # the messages are still there
        logged = sum(r[3] for r in self.log() if r[0] != 'signal' or r[2] != 'search') + len(ask_memory.INTRO)
        self.assertLessEqual(logged, ask_memory.MEMORY_CHARS)
        with mock.patch.object(app_ask.ask_memory, 'MEMORY_CHARS', 400):  # no room for a block: it stays out whole, and unlogged
            before = len(self.log())
            self.ask('what is the state of the initech pilot?', 'work')
        self.assertLessEqual(len(ask_memory.INTRO) + len(self.memory()), 400)
        self.assertEqual({'signal'}, {r[0] for r in self.log()[before:] if r[2] == 'search'} | {'signal'})


class AsItWas(unittest.TestCase):
    """A question about days that are over, or how something was before a change, also reads what was learned and no
    longer holds (ended or replaced: machine/app/retained_facts.py), marked as such, and the current facts marked
    current; never one the owner removed, nor one of the other area. A question about now reads as before."""
    add, build, setUp, ask, memory, log, fact, event = tg.Graph.add, tg.Graph.build, SearchAsk.setUp, SearchAsk.ask, AskMemory.memory, AskMemory.log, AskMemory.fact, AskMemory.event
    ORG = 'org:initech.example'

    def history(self):
        self.build()
        old = self.fact('Initech pays 40 euros per seat.', about=[self.ORG])
        self.store.remember_fact('Initech pays 46 euros per seat since the renewal.', 'owner-note', replaces=[old['id']], quote='we stopped using them')
        ended = self.fact('Kim Vale runs procurement at Initech.', about=[AskMemory.KIM])
        with self.store.connect() as db:  # past its end day, as retire_expired finds it
            db.execute('UPDATE facts SET valid_until=? WHERE id=?', (tg.at(30)[:10], ended['id']))
        self.store.retire_expired()
        self.store.forget_fact(self.fact('Initech pays a 500 euros onboarding fee.', about=[self.ORG])['id'])
        self.fact('Kim Vale is CFO at Initech.', about=[AskMemory.KIM])

    def asked(self, question, area='work', **plan):
        self.plan = {'question': True, 'person': None, 'said_by': 'both', 'from': None, 'to': None, 'about': 'Initech price', **plan}
        self.reply = 'Initech paid 40 euros a seat then [F1].'
        return self.ask(question, area)

    def test_days_that_are_over_read_what_no_longer_holds(self):
        self.history()
        found = self.asked('what did initech pay per seat in june?', **{'from': '2026-06-01', 'to': '2026-06-30'})
        memory = self.memory()
        self.assertIn(ask_memory.PAST_HEAD, memory)
        replaced = re.search(r'\[F(\d)\] No longer current: <<<Initech pays 40 euros per seat\.>>> Learned 2026-10-16, replaced 2026-10-16 by '
                             r'<<<Initech pays 46 euros per seat since the renewal>>>\.', memory)
        self.assertTrue(replaced, memory)  # its days are when it was learned and replaced, said as such: never when it held
        self.assertIn(f'No longer current: <<<Kim Vale runs procurement at Initech.>>> Learned 2026-10-16, ended {tg.at(30)[:10]}.', memory)
        self.assertIn('Current, learned 2026-10-16: <<<Kim Vale is CFO at Initech.>>>', memory)
        self.assertNotIn('onboarding fee', memory)  # the owner removed it: it never comes back
        self.reply = f'Initech paid 40 euros a seat then [F{replaced[1]}].'
        found = self.ask('what did initech pay per seat in june?', 'work')
        self.assertEqual([m['title'] for m in found['memory']], ['Initech pays 40 euros per seat.'])  # cited as what it is

    def test_how_it_was_before_a_change_without_days(self):
        self.history()
        self.plan = {'question': True, 'person': None, 'said_by': 'both', 'from': None, 'to': None, 'about': 'Initech price'}
        self.reply = ['I found nothing about the price before the renewal. [0]', 'Initech paid 40 euros a seat [F1].']
        found = self.ask('what did we pay initech before the renewal?', 'work')  # no days: nothing kept answered it, so a second look
        self.assertNotIn(ask_memory.PAST, self.memory(self.prompts[0]))
        self.assertIn('<<<Initech pays 40 euros per seat.>>>', self.memory())
        self.assertEqual(found['answer'], 'Initech paid 40 euros a seat.')
        self.assertEqual(len(self.prompts), 2)

    def test_a_question_about_now_reads_as_before(self):
        self.history()
        self.asked('what does initech pay per seat?')
        memory = self.memory()
        self.assertNotIn(ask_memory.PAST, memory)
        self.assertNotIn('40 euros', memory)
        self.assertIn('[F1] Learned 2026-10-16: <<<', memory)
        self.asked('what did initech pay this month?', **{'from': '2026-10-01', 'to': '2026-10-16'})  # days not over yet: now
        self.assertNotIn(ask_memory.PAST, self.memory())

    def changes(self):
        """A price changed three times, each learned on its own day: only the last one is current."""
        self.build()
        said = [('Initech pays 30 euros per seat.', '2026-01-10'), ('Initech pays 35 euros per seat from March.', '2026-03-05'),
                ('Initech pays 40 euros per seat after the May review.', '2026-05-20'), ('Initech pays 46 euros per seat since the renewal.', '2026-08-01')]
        ids = []
        for text, _ in said:
            ids.append(self.fact(text, about=[self.ORG], **({'replaces': ids[-1:]} if ids else {}))['id'])
        with self.store.connect() as db:  # learned on those days, and each replaced the day the next was learned
            for n, (fact, (_, day)) in enumerate(zip(ids, said)):
                db.execute('UPDATE facts SET created_at=?,removed_at=? WHERE id=?',
                           (day + 'T09:00:00+00:00', said[n + 1][1] + 'T09:00:00+00:00' if n + 1 < len(said) else None, fact))

    def past(self, month, start, end):
        self.asked(f'what did initech pay per seat in {month}?', **{'from': start, 'to': end})
        return [(learned, left, by, text) for text, learned, left, by in
                re.findall(r'No longer current: <<<([^>]+)>>> Learned (\S+), replaced (\S+) by <<<([^>]+)>>>', self.memory())]

    def test_of_several_changes_those_of_the_days_asked_about(self):
        self.changes()
        self.assertEqual([p[3] for p in self.past('february', '2026-02-01', '2026-02-28')],
                         ['Initech pays 30 euros per seat.', 'Initech pays 35 euros per seat from March.'])  # the one known then, then the nearest
        self.assertEqual([p[3] for p in self.past('march', '2026-03-01', '2026-03-31')],
                         ['Initech pays 35 euros per seat from March.', 'Initech pays 30 euros per seat.'])  # a change inside it: both, as known
        june = self.past('june', '2026-06-01', '2026-06-30')
        self.assertEqual([p[3] for p in june], ['Initech pays 40 euros per seat after the May review.', 'Initech pays 35 euros per seat from March.'])
        # each names what took its place then, with The Machine's own days, so the changes read in order
        self.assertEqual(june[0], ('2026-05-20', '2026-08-01', 'Initech pays 46 euros per seat since the renewal', 'Initech pays 40 euros per seat after the May review.'))
        self.assertEqual(june[1], ('2026-03-05', '2026-05-20', 'Initech pays 40 euros per seat after the May review', 'Initech pays 35 euros per seat from March.'))
        self.assertIn('Current, learned 2026-08-01: <<<Initech pays 46 euros per seat since the renewal.>>>', self.memory())

    def test_of_several_changes_without_days_the_latest_first(self):
        self.changes()
        self.plan = {'question': True, 'person': None, 'said_by': 'both', 'from': None, 'to': None, 'about': 'Initech price'}
        self.reply = ['I found nothing about the price before the renewal. [0]', 'Initech paid 40 euros a seat [F1].']
        self.ask('what did we pay initech before the renewal?', 'work')
        self.assertEqual(re.findall(r'No longer current: <<<([^>]+)>>>', self.memory()),  # as before: most lately replaced
                         ['Initech pays 40 euros per seat after the May review.', 'Initech pays 35 euros per seat from March.'])

    def test_never_one_of_the_other_area(self):
        with self.store.connect() as db:
            db.isolation_level = None
            graph.build(db, CONFIG, tg.NOW.isoformat())
            robin = db.execute("SELECT id FROM graph_nodes WHERE kind='person' AND name='Robin Hart'").fetchone()[0]
        self.fact('The owner flies with Robin Hart to Lisbon.')  # a current one, so the area check runs on a list
        gone = self.fact('Robin Hart flies the plane on Sundays.', about=[robin])
        with self.store.connect() as db:
            db.execute('UPDATE facts SET valid_until=? WHERE id=?', (tg.at(30)[:10], gone['id']))
        self.store.retire_expired()
        june = {'from': '2026-06-01', 'to': '2026-06-30', 'about': 'Robin Hart plane'}
        self.asked('what did robin hart say about flying the plane in june?', 'work', **june)
        self.assertNotIn('flies the plane on Sundays', ''.join(self.prompts))  # only known from a personal chat
        self.asked('what did robin hart say about flying the plane in june?', None, **june)
        self.assertIn('flies the plane on Sundays', self.memory())


class MailboxSearch(unittest.TestCase):
    """Nothing kept here answers the question, or only part of it: the owner's own mailboxes of the area in view are
    searched live once (App.mailbox_find), and what they find answers it, with exact links. Mail it already read is
    not read again, old mail found is no news, a mailbox that can't be searched is said, and a question answered here
    never waits on a search."""
    add, setUp, ask = tg.Graph.add, SearchAsk.setUp, SearchAsk.ask
    OLD = work_mail(400, 'Vandelay Legal <legal@vandelay.example>', 'Supply terms', 'Either side may end the supply agreement with 60 days notice.')

    def asked(self, question='what notice did we agree with vandelay?', area='work', reply=('I found nothing about it. [0]', 'Either side may end it with 60 days notice [1].'), **plan):
        self.plan = {'question': True, 'person': None, 'said_by': 'both', 'from': None, 'to': None, 'about': 'termination notice', **plan}
        self.reply = list(reply)
        return self.ask(question, area)

    def kept(self):
        return [self.OLD], {}

    def test_nothing_here_answers_it_so_the_mailbox_is_searched(self):
        self.mailbox = self.kept()
        with self.store.connect() as db:
            todos = db.execute('SELECT count(*) FROM suggestions').fetchone()[0]
        found = self.asked(reply=['Either side may end it with 60 days notice [1].'], **{'from': '2025-09-01', 'to': '2025-09-30'})  # nothing here: one turn
        self.assertEqual(self.lookups, [(['work'], 'termination notice after:2025/09/01 before:2025/10/01', app_ask.MAILBOX_FOUND)])
        self.assertEqual(found['answer'], 'Either side may end it with 60 days notice.')
        self.assertEqual([s['title'] for s in found['sources']], ['Supply terms'])  # the exact mail, as a link
        self.assertNotIn('short', found)
        self.assertEqual(len(self.prompts), 1)
        self.assertIn('<<<Either side may end the supply agreement with 60 days notice.>>>', self.prompts[-1])
        with self.store.connect() as db:  # old mail is context, never news: no review, no to-do, no promise
            self.assertEqual(1, db.execute("SELECT analyzed_version=version FROM events WHERE title='Supply terms'").fetchone()[0])
            self.assertEqual(todos, db.execute('SELECT count(*) FROM suggestions').fetchone()[0])
            self.assertEqual(0, db.execute('SELECT count(*) FROM promises').fetchone()[0])

    def test_who_it_is_about_must_be_in_it(self):
        self.asked(person='Vandelay Legal', about='termination notice period')
        self.assertEqual(self.lookups[0][1], '"Vandelay Legal" {termination notice period}')

    def test_answered_here_it_never_searches(self):
        slow = threading.Event()  # searched beside the answer, and never waited for when that needs nothing more
        self.addCleanup(slow.set)
        self.mailbox = lambda: slow.wait(20) and ([], {}) or ([], {})
        began = time.monotonic()
        found = self.asked('what did kim say about the pilot?', reply=['Kim said the pilot moves to March [1].'], about='pilot')
        self.assertLess(time.monotonic() - began, 10)
        slow.set()
        self.assertEqual(len(self.prompts), 1)
        self.mailbox = self.kept()  # found, but not needed: nothing of it is kept
        self.asked('what did kim say about the pilot?', reply=['Kim said the pilot moves to March [1].'], about='pilot')
        with self.store.connect() as db:
            self.assertEqual(0, db.execute("SELECT count(*) FROM events WHERE title='Supply terms'").fetchone()[0])
        self.mailbox = ([], {})
        self.assertEqual([s['title'] for s in found['sources']], ['Pilot timing'])
        self.asked('what did kim say about the pilot and its price?', reply=['Kim said the pilot moves to March [1]. [0]', 'Same [1].'], about='pilot')
        self.assertEqual(len(self.prompts), 3)  # one for each question: only part of it was here, and the mailbox had nothing, so no second turn

    def test_the_page_gets_it_in_two_parts(self):
        def staged(question, more=None, **plan):
            self.plan = {'question': True, 'person': None, 'said_by': 'both', 'from': None, 'to': None, 'about': 'termination notice', **plan}
            return self.app.action('search_ask', {'query': question, 'area': 'work', **({'more': more} if more else {'staged': True})}, owner_dashboard=True)
        question = 'what notice did we agree with vandelay?'
        self.mailbox, self.reply = self.kept(), ['Either side may end it with 60 days notice [1].']
        first = staged(question)
        self.assertEqual(set(first), {'looking', 'more'})  # never "nothing found" while the mailboxes are searched
        rest = staged(question, first['more'])
        self.assertEqual((rest['answer'], [s['title'] for s in rest['sources']]), ('Either side may end it with 60 days notice.', ['Supply terms']))
        self.assertEqual(staged(question, first['more']), {'same': True})  # given once
        # part of it is here: that shows at once, and only an answer that rests on more takes its place
        self.mailbox, self.reply = ([], {}), ['Kim said the pilot moves to March [1]. [0]']
        first = staged('what did kim say about the pilot and its price?', about='pilot')
        self.assertEqual(first['answer'], 'Kim said the pilot moves to March.')
        self.assertEqual(staged('', first['more']), {'same': True})
        # all of it is here: nothing to ask on for
        self.reply = ['Kim said the pilot moves to March [1].']
        self.assertNotIn('more', staged('what did kim say about the pilot?', about='pilot'))
        # nothing anywhere: said once the mailboxes were searched, with the ones that could not be
        self.mailbox, self.reply = ([], {'work': 'auth'}), []
        first = staged('what did zyx qwv say?', about='nothing matches these words')
        self.assertTrue(first['looking'])
        self.assertTrue(staged(question, first['more'])['answer'].endswith('could not be searched just now.'))

    def test_a_mailbox_search_ends_when_nobody_waits_for_it(self):
        stops, hold = [], threading.Event()
        self.addCleanup(hold.set)

        def find(ids, query, limit=5, stop=None):
            stops.append(stop)
            hold.wait(20)
            return [], {}
        self.app.mailbox_find = find
        with mock.patch.object(app_ask, 'MAILBOX_SECONDS', 0.3):  # its time is over
            found = self.asked(about='nothing matches these words', reply=[])
        self.assertTrue(found['answer'].endswith('could not be searched just now.'))
        self.assertTrue(stops[0].is_set())
        self.plan = {**self.plan, 'about': 'nothing matches these words'}
        staged = lambda: self.app.action('search_ask', {'query': 'what notice did we agree with vandelay?', 'area': 'work', 'staged': True}, owner_dashboard=True)
        with mock.patch.object(app_ask, 'WAITING', 1):  # its page never asked on, and another came
            staged()
            self.assertFalse(stops[1].is_set())
            staged()
        self.assertTrue(stops[1].is_set())
        self.assertFalse(stops[2].is_set())
        with mock.patch.object(app_ask.time, 'monotonic', return_value=stops[2].until + 1):  # its page closed, and nothing came after it
            self.assertTrue(stops[2].is_set())

    def test_every_mailbox_s_best_match_is_read(self):
        self.app.config = BOXES
        mail = lambda account, n, title: {**work_mail(300 + n, 'Shop <shop@shop.example>', title, f'{title}: text.'), 'account_id': account}
        found = {'work': [mail('work', n, f'Offer {n}') for n in range(search_ask.SOURCES)], 'birch': [mail('birch', 50, 'Boiler warranty')]}
        self.app.mailbox_find = lambda ids, query, limit=5, stop=None: ([(ids[0], found[ids[0]])], {})
        self.app.mailbox_keep = lambda got: [i for account, events in got for i in self.store.keep_found(account, events)]
        self.asked(about='nothing matches these words', reply=['The warranty is there [2].'])
        self.assertIn('Boiler warranty: text.', self.prompts[-1])  # not pushed out by the first mailbox's many

    def test_never_when_older_mail_cannot_help(self):
        self.asked('how do I add a mailbox here?', app=True)
        self.assertEqual(self.lookups, [])
        self.assertTrue(search_ask.parse_plan('{"question": true}')['older'])  # left out: searched
        self.assertFalse(search_ask.parse_plan('{"question": true, "app": true}')['older'])

    def test_the_mailboxes_are_searched_side_by_side(self):
        self.app.config = BOXES
        both = threading.Barrier(2, timeout=20)  # passes only when the two run at the same time
        self.mailbox = lambda: both.wait() is not None and ([], {})
        self.assertEqual(self.asked(about='nothing matches these words'), NOTHING)  # one after the other, both would have failed

    def test_the_mailbox_search_runs_beside_the_search_here(self):
        asked, here = threading.Event(), self.app.search_ask_rows
        self.mailbox = lambda: asked.set() or ([], {})

        def rows(*args, **more):
            if args[0] == 'termination notice':
                self.assertTrue(asked.wait(20), 'the mailbox was not asked before the search here was over')
            return here(*args, **more)
        with mock.patch.object(self.app, 'search_ask_rows', rows):
            self.asked()
        self.assertEqual(len(self.lookups), 1)  # the same words once the scope was known: it went on

    def test_a_mailbox_search_with_other_words_than_the_scope_s_starts_anew(self):
        stops, scoped = [], self.app.search_ask_scoped
        self.app.mailbox_find = lambda ids, query, limit=5, stop=None: stops.append((query, stop)) or ([], {})
        with mock.patch.object(self.app, 'search_ask_scoped', lambda *a, **k: (scoped(*a, **k)[0] or [], {'name': 'Vandelay Legal'})):
            self.asked()
        self.assertEqual([q for q, _ in stops], ['termination notice', '"Vandelay Legal" {termination notice}'])
        self.assertTrue(stops[0][1].is_set())

    def test_a_search_here_that_fails_ends_the_mailbox_s(self):
        stops = []
        self.app.mailbox_find = lambda ids, query, limit=5, stop=None: stops.append(stop) or ([], {})
        with mock.patch.object(self.app, 'search_ask_found', side_effect=ValueError('no')):
            self.assertEqual(self.asked(), {'error': True})
        self.assertEqual([s.is_set() for s in stops], [True])

    def test_not_a_question_or_just_now_or_own_connection_never_searches(self):
        self.plan = {'question': True}
        self.plan, self.reply = {**self.plan, 'question': False}, []
        self.ask('vandelay notice', 'work')  # not a question
        self.asked(ago=30)
        self.app.config = BOXES
        self.asked('what notice did we agree with vandelay in my work mail?', where='my work mail', connections=[1])
        self.assertEqual(self.lookups, [])

    def test_only_the_owners_own_searchable_mailboxes_of_the_area(self):
        self.app.config = BOXES
        self.asked(area='work')
        self.asked(area=None)
        self.asked(area='personal')  # an IMAP mailbox can't be searched with its own search yet: none
        self.assertEqual(sorted(ids for ids, _, _ in self.lookups), [['birch'], ['birch'], ['work'], ['work']])  # never one shared from a Fleet

    def test_mail_it_already_read_is_not_read_again(self):
        with self.store.connect() as db:
            pilot = db.execute("SELECT id FROM events WHERE title='Pilot timing'").fetchone()[0]
        self.mailbox = ([pilot], {})
        self.asked('what did kim say about the pilot budget?', about='pilot')
        self.assertEqual(len(self.lookups), 1)
        self.assertEqual(len(self.prompts), 1)  # nothing new: no second turn

    def test_a_mailbox_that_could_not_be_searched_is_said(self):
        self.mailbox = ([], {'work': 'auth'})
        found = self.asked()
        self.assertEqual(found['answer'], 'I found nothing about it. Older mail in Gmail sam@acme.example could not be searched just now.')
        self.plan['about'] = 'nothing matches these words'
        self.reply = []
        found = self.ask('what did zyx qwv say?', 'work')  # nothing here at all: no answer turn, the search said all the same
        self.assertEqual(found['answer'], 'I found nothing about it. Older mail in Gmail sam@acme.example could not be searched just now.')
        self.assertEqual(found['sources'], [])

    def test_a_slow_mailbox_is_one_that_could_not_be_searched(self):
        self.mailbox = lambda: time.sleep(0.5) or ([], {})
        with mock.patch.object(app_ask, 'MAILBOX_SECONDS', 0.05):
            found = self.asked()
        self.assertTrue(found['answer'].endswith('could not be searched just now.'), found)

    def test_a_mailbox_that_breaks_never_costs_the_answer(self):
        self.mailbox = lambda: {}['transport']
        found = self.asked()
        self.assertTrue(found['answer'].startswith('I found nothing about it.'), found)


BOXES = {'owner_emails': ['sam.old@post.example'], 'accounts': [
    {'id': 'work', 'service': 'gmail', 'email': 'sam@acme.example', 'scope': 'work', 'boundary': 'work:x'},
    {'id': 'birch', 'service': 'gmail', 'email': 'sam@birch.example', 'scope': 'work', 'boundary': 'work:x'},
    {'id': 'home', 'service': 'imap', 'email': 'sam@home.example', 'scope': 'personal', 'boundary': 'personal:x'},
    {'id': 'chat', 'service': 'whatsapp', 'email': 'Personal WhatsApp', 'scope': 'personal', 'boundary': 'personal:x'},
    {'id': 'cal', 'service': 'calendar', 'email': 'sam@days.example', 'scope': 'personal', 'boundary': 'personal:x'},
    {'id': 'theirs', 'service': 'gmail', 'email': 'team@acme.example', 'scope': 'work', 'boundary': 'work:x', 'shared': True}]}


class OwnConnections(unittest.TestCase):
    """A question about one of the owner's own mailboxes or chat accounts (machine/app/ask_connections.py)."""

    add, ask = tg.Graph.add, SearchAsk.ask

    def setUp(self):
        SearchAsk.setUp(self)
        self.app.config = BOXES
        self.app.store.accounts = BOXES['accounts']
        self.add(*[{**work_mail(d, sender, title, body), 'account_id': account} for account, d, sender, title, body in (
            ('birch', 3, 'Dana Roe <dana@birch.example>', 'Board pack', 'The board pack needs your numbers.'),
            ('birch', 4, 'Kim Vale <kim@initech.example>', 'Workshop', 'The workshop can be on December 3.'),
            ('home', 1, 'City Library <info@library.example>', 'Book ready', 'Your book is ready to pick up.'),
            ('home', 6, 'Volt <bill@volt.example>', 'Invoice', 'Your energy invoice is ready.'))])
        self.graph()

    def graph(self):
        with self.store.connect() as db:
            db.isolation_level = None
            graph.build(db, self.app.config, tg.at(0))

    def about(self, question, area=None, **plan):
        self.plan = {'question': True, 'person': None, 'said_by': 'both', 'from': None, 'to': None, 'about': '', 'where': question, 'connections': [], **plan}
        before = len(self.prompts)
        self.ask(question, area)
        return self.prompts[-1] if len(self.prompts) > before else ''

    def test_the_first_turn_picks_from_the_connections_in_view(self):
        self.about("what's new in my birch mail?")
        self.assertIn('Mailboxes: 1 Gmail sam@acme.example (work); 2 Gmail sam@birch.example (work); 3 ', self.plans[-1])
        self.assertIn('Chat accounts: 4 ', self.plans[-1])
        self.assertNotIn('team@acme.example', self.plans[-1])  # shared with them, not theirs
        self.assertNotIn('days.example', self.plans[-1])  # a calendar brings in no messages
        self.about("what's new in my birch mail?", 'work')
        self.assertNotIn('home.example', self.plans[-1])  # only the area in view

    def test_what_the_first_turn_leaves_out_reads_as_empty(self):
        """It is asked to leave out what is null, false or empty, as its reply is most of the wait: a short reply means the same as a full one."""
        day = search_ask.dt.date(2026, 10, 16)
        self.assertIn('leave out other keys that are null, false or empty', search_ask.plan_prompt('a question', day))
        empty = {'person': None, 'said_by': 'both', 'from': None, 'to': None, 'ago': None, 'about': '', 'words': [], 'app': False, 'where': None, 'connections': [], 'day': None,
                 'web': None, 'called': 'name', 'means': None, 'labels': {}, 'closest': False, 'signs': []}
        for said in ({}, {'person': 'Kim Vale', 'said_by': 'person', 'about': 'pilot', 'words': ['launch']}, {'where': 'my work mail', 'connections': [1], 'ago': 8}, {'app': True},
                     {'person': 'my sister', 'called': 'relation', 'means': 'sister', 'labels': {'Zus': 'sister'}, 'closest': True}, {'from': '2026-10-05', 'to': '2026-10-11'}, {'day': '2025-12-25'}):
            for question in (True, False):
                short = {'question': question, **said}
                with self.subTest(short):
                    self.assertEqual(search_ask.parse_plan(json.dumps(short, separators=(',', ':')), day), search_ask.parse_plan(json.dumps({**empty, **short}), day))

    def test_the_first_turn_stays_small(self):
        many = [{'name': 'Gmail ' + 'x' * 54, 'side': 'personal', 'mail': True}] * ask_connections.LISTED
        day = search_ask.dt.date(2026, 10, 16)
        small, large = len(search_ask.plan_prompt('a question', day)), len(search_ask.plan_prompt('a question', day, 'en', many))
        self.assertLess(len(search_ask.plan_prompt('a question', day, feasts=True, spoken=['Dutch', 'English', 'German'])), 3610)  # says which side it asks about when it asks what is still open: without it "who am I still waiting for" found nothing; says when it asks what was said aloud, and of which hours; says which of two feasts: without it last year's plans were the answer
        self.assertLess(small, 3440)  # with what is still open, how someone is called, and the words that show who someone nobody is known as may be
        self.assertLess(large - small, ask_connections.LISTED * (ask_connections.NAME_CHARS + 20))

    def test_its_newest_messages_only_newest_first(self):
        prompt = self.about('what is new in my birch mail?', connections=[2])
        self.assertIn('The board pack needs your numbers.', prompt)
        self.assertLess(prompt.index('The board pack'), prompt.index('The workshop can be'))
        for other in ('Your book is ready', 'The pilot moves', 'The pilot of the plane'):
            self.assertNotIn(other, prompt)
        self.assertIn('never say you checked', prompt)

    def test_an_own_address_is_never_a_person(self):
        for person in ('sam@home.example', 'Sam <SAM@home.example>'):
            prompt = self.about('you should check the mailbox from sam@home.example', person=person)
            self.assertIn('Your book is ready', prompt)
            self.assertNotIn('The pilot moves', prompt)
            self.assertNotIn('Nothing in their mail and chats', prompt)

    def test_a_pick_not_on_the_list_is_refused(self):
        for picks in ([9], [0], [-1], ['99'], [True], [None], [{'id': 'home'}], ['home'], ['sam@home.example']):  # none of them typed
            self.assertIn('The pilot moves', self.about('what about the pilot', connections=picks, about='pilot'))
            self.assertNotIn('They ask about the mailbox', self.prompts[-1])
        self.assertIn('The pilot moves', self.about('what about the pilot', connections='home', about='pilot'))

    def test_the_area_in_view_limits_it(self):
        prompt = self.about('what is new in sam@home.example?', 'work', person='sam@home.example')
        self.assertIn('sam@home.example is connected, and is Personal; only Work is in view here', prompt)
        self.assertNotIn('Your book is ready', prompt)
        self.assertIn('Your book is ready', self.about('what is new in sam@home.example?', 'personal', person='sam@home.example'))

    def test_work_never_reads_a_personal_thread(self):
        with mock.patch.object(self.app, 'search_ask_keep', lambda rows, area: [r for r in rows if area != 'work' or r['title'] != 'Board pack']):
            prompt = self.about('what is new in my birch mail?', 'work', connections=[2])
        self.assertNotIn('The board pack', prompt)
        self.assertIn('The workshop can be', prompt)

    def test_with_a_subject_a_person_or_days(self):
        prompt = self.about('is there an invoice in my home mail?', connections=[3], about='invoice')
        self.assertIn('Your energy invoice is ready.', prompt)
        self.assertNotIn('Your book is ready', prompt)
        prompt = self.about('does my home mail say anything on skiing?', connections=[3], about='skiing')
        self.assertIn('If they look for a subject (“skiing”)', prompt)
        prompt = self.about('what did Kim write to my birch mailbox?', connections=[2], person='Kim', said_by='person')
        self.assertIn('The workshop can be', prompt)
        self.assertNotIn('The pilot moves', prompt)
        prompt = self.about('what did Kim write to my home mailbox?', connections=[3], person='Kim', said_by='person')
        self.assertIn('Nothing from Kim Vale is in there', prompt)
        self.assertNotIn('<<<The ', prompt)
        prompt = self.about('what came in on sam@home.example on Thursday?', connections=[3], **{'from': '2026-10-15', 'to': '2026-10-15'})
        self.assertIn('Your book is ready', prompt)
        self.assertNotIn('energy invoice', prompt)

    def test_what_is_new_or_how_it_is_doing_is_no_subject(self):
        """The first turn may call "any news" or how it is doing a subject, which no message there says."""
        for question, about in (('any news in my home mail?', 'news'), ('is my home mail up to date?', 'sync status')):
            prompt = self.about(question, connections=[3], about=about)
            self.assertIn('If they ask what is new or came in: tell the newest', prompt)
            self.assertIn('tell what is certain below', prompt)
            self.assertIn('Your book is ready', prompt)
        self.assertNotIn('If they look for a subject', self.about('is there an invoice in my home mail?', connections=[3], about='invoice'))

    def test_a_connection_the_messages_are_about_is_no_place(self):
        """The first turn says which it is (where), and without it no pick counts."""
        prompt = self.about('who is moving the pilot off sam@home.example?', where=None, connections=[3], about='pilot')
        self.assertIn('The pilot moves', prompt)
        self.assertNotIn('They ask about the mailbox', prompt)
        self.assertEqual(search_ask.parse_plan('{"where": null, "connections": [1, "Gmail"]}')['connections'], [])
        self.assertEqual(search_ask.parse_plan('{"where": "my Gmail", "connections": [1]}')['connections'], [1])
        self.assertEqual(search_ask.parse_plan('{"where": "the mailbox sam@nowhere.example", "connections": []}')['connections'], ['sam@nowhere.example'])

    def test_a_subject_nothing_there_matches_is_looked_for_in_the_rest_of_the_area(self):
        prompt = self.about('what does my birch mail say about the pilot?', connections=[2], about='pilot')
        self.assertRegex(prompt, r'gmail \(elsewhere: Gmail sam@acme\.example\) from [^\n]+\n<<<[^\n]*[Pp]ilot')
        self.assertIn('say that you found nothing about it there, then, if one marked elsewhere is about it', prompt)
        self.assertLess(prompt.index('The board pack needs'), prompt.index('(elsewhere: '))  # what is there first
        prompt = self.about('what did Kim write to my birch mail about the pilot?', connections=[2], person='Kim', said_by='person', about='pilot')
        self.assertIn('(elsewhere: Gmail sam@acme.example) from Kim Vale', prompt)
        prompt = self.about('what did Kim write to my home mail about the pilot?', connections=[3], person='Kim', said_by='person', about='pilot')
        self.assertIn('Nothing from Kim Vale is in there', prompt)
        self.assertIn('(elsewhere: Gmail sam@acme.example) from Kim Vale', prompt)
        # found there: nothing from elsewhere; no subject either
        self.assertNotIn('elsewhere', self.about('what does my birch mail say about the workshop?', connections=[2], about='workshop'))
        self.assertNotIn('elsewhere', self.about('what is new in my birch mail?', connections=[2]))

    def test_the_rest_of_the_area_never_leaves_it(self):
        self.assertIn('(elsewhere: ', self.about('what does my birch mail say about the book?', connections=[2], about='book'))
        prompt = self.about('what does my birch mail say about the book?', 'work', connections=[2], about='book')
        self.assertNotIn('Your book is ready', prompt)
        self.assertNotIn('elsewhere', prompt)
        with mock.patch.object(self.app, 'search_ask_keep', lambda rows, area: [r for r in rows if area != 'work' or r['account_id'] != 'work']):  # a personal thread
            self.assertNotIn('elsewhere', self.about('what does my birch mail say about the pilot?', 'work', connections=[2], about='pilot'))

    def test_a_place_that_can_not_be_read_is_not_looked_for_elsewhere(self):
        for question, plan in (('the pilot on sam@nowhere.example?', {'connections': ['sam@nowhere.example']}),  # not connected
                               ('the pilot on sam@birch.example and sam@nowhere.example?', {'connections': [2, 'sam@nowhere.example']}),
                               ('the pilot on sam@days.example?', {'connections': ['sam@days.example']})):  # a calendar only
            self.assertNotIn('(elsewhere: ', self.about(question, about='pilot', **plan))
        self.assertNotIn('(elsewhere: ', self.about('the pilot on sam@home.example?', 'work', connections=['sam@home.example'], about='pilot'))  # Personal
        with self.store.connect() as db:
            db.execute("UPDATE checkpoints SET error='imap_auth_failed',failures=40,last_success=? WHERE account_id='home'", (tg.at(4),))
            db.commit()
        prompt = self.about('what does my home mail say about the pilot?', connections=[3], about='pilot')
        self.assertIn('anything newer is not known', prompt)
        self.assertNotIn('(elsewhere: ', prompt)

    def test_not_connected(self):
        for address, plan in (('sam.old@post.example', {'person': 'sam.old@post.example'}), ('sam@nowhere.example', {'connections': ['sam@nowhere.example']})):
            prompt = self.about(f'check the mailbox {address}', **plan)
            self.assertIn(f'“{address}” is not connected', prompt)
            self.assertIn('the page “Connections”', prompt)
            self.assertNotIn('<<<The ', prompt)
        self.assertIn('is connected as Google Calendar only', self.about('is sam@days.example connected?', connections=['sam@days.example']))
        # someone else's address is the person it is about, and one shared with them is not missing
        self.assertIn('from Kim Vale', self.about('mail from kim@initech.example?', connections=['kim@initech.example'], said_by='person').replace('from or with', 'from'))
        self.assertNotIn('not connected', self.about('the pilot on team@acme.example', connections=['team@acme.example'], about='pilot'))

    def test_how_it_is_doing(self):
        with self.store.connect() as db:
            db.execute("UPDATE checkpoints SET error='imap_auth_failed',failures=40,last_success=? WHERE account_id='home'", (tg.at(4),))
            db.commit()
        prompt = self.about('anything new in sam@home.example?', person='sam@home.example')
        self.assertIn('“Needs your help”, last read ', prompt)
        self.assertIn('anything newer is not known', prompt)
        self.assertNotIn('imap_auth_failed', prompt)

    def test_the_words_are_those_of_connections(self):
        root = Path(__file__).resolve().parent.parent
        shared = (root / 'dashboard' / 'connections-shared.js').read_text(encoding='utf-8')
        health = shared[shared.index('function connectorHealth'):shared.index('function connectorTone')]
        here = (root / 'machine' / 'connection_state.py').read_text(encoding='utf-8')
        words = {a or b for a, b in re.findall(r"text:'([^']+)'|\bt\('([^']+)'", health)}
        self.assertGreater(len(words), 11)
        self.assertEqual([w for w in words if f"'{w.strip()}'" not in here and f'"{w.strip()}"' not in here], [])
        self.assertIn(re.search(r'/\(auth.*?\)/', health)[0].strip('/'), here)
        stops = (root / 'dashboard' / 'todos-cards.js').read_text(encoding='utf-8')
        stops = dict(re.findall(r"(\w+):'([^']+)'", re.search(r'TELEGRAM_STOP=\{(.*?)\}', stops)[1]))
        self.assertEqual({k: word(lambda text: text) for k, word in connection_state.STOPS.items()}, stops)
        from machine.sources import reading as sources
        # the stops the error reports count once; still choosing which sites to follow is never in them
        self.assertEqual(set(connection_state.STOPS) - {'search_console_site_required'}, set(sources.OWNER_STOPS))
        self.assertIn('search_console_site_required', sources.SIGNIN_ENDED)

    def test_an_unknown_person_is_said_simply(self):
        prompt = self.about('what did Zephyr Quill say about the pilot?', person='Zephyr Quill', about='pilot')
        self.assertIn('say only that you found nothing from or with Zephyr Quill', prompt)
        self.assertNotIn('these messages', prompt)

    def test_a_sender_who_is_not_in_the_graph_by_the_name_on_the_message(self):
        self.add(home_chat(1, 'Zoë Quill', 'The sauna is booked, and the pilot too.'), home_chat(2, 'Zoeline Quill', 'Any news on the sauna?'))  # after the Graph was built
        for asked in ('Zoe', 'ZOË QUILL'):
            prompt = self.about(f'what did {asked} say about the sauna?', person=asked, about='sauna')
            self.assertIn(f'The messages below from Zoë Quill are from someone with the name they ask about ({asked})', prompt)
            self.assertNotIn('found nothing from or with', prompt)
            self.assertLess(prompt.index('The sauna is booked'), prompt.index('Any news on the sauna'))
        self.assertIn('[1] whatsapp from Zoë Quill', prompt)  # first, though the other is older
        # part of a word is no name of theirs, and neither is an address
        for other in ('Zoel', 'zoe@quill.example'):
            self.assertIn(f'found nothing from or with {other}', self.about('the sauna?', person=other, about='sauna'))
        self.assertIn('What is given below names Sauna', self.about('the sauna?', person='Sauna', about='sauna'))  # only in the text: what those say
        # "with the name" never counts what the owner wrote
        with mock.patch.object(self.app, 'search_ask_owner', lambda db: lambda meta: True):
            prompt = self.about('the sauna, said Zoe', person='Zoe', about='sauna')
            self.assertNotIn('are from someone with the name they ask about', prompt)
            self.assertIn('whatsapp from You', prompt)
            self.assertNotIn('found nothing from or with Zoe', prompt)  # it is in a chat with that name on it

    def test_a_sender_who_is_not_in_the_graph_in_a_named_place(self):
        self.add({**work_mail(1, 'Zoë Quill <zoe@quill.example>', 'Hall', 'The hall is free on Friday.'), 'account_id': 'birch'},
                 home_chat(1, 'Zoë Quill', 'The sauna is booked.'))
        prompt = self.about('what did Zoe send to my birch mail?', connections=[2], person='Zoe', said_by='person')
        self.assertIn('The hall is free', prompt)
        self.assertNotIn('The board pack', prompt)  # only theirs, when the search finds none of it
        self.assertNotIn('sauna is booked', prompt)  # and only there
        self.assertNotIn('found nothing from or with', prompt)
        prompt = self.about('what did Zoe write to my home mail about the sauna?', connections=[3], person='Zoe', about='sauna')
        self.assertRegex(prompt, r'whatsapp \(elsewhere: [^)]+\) from Zoë Quill')
        self.assertIn('found nothing about it there, then, if one marked elsewhere', prompt)
        for area, question, person in (('work', 'what did Zoe write to my birch mail about the sauna?', 'Zoe'), (None, 'what did Yara write to my home mail about the sauna?', 'Yara')):
            prompt = self.about(question, area, connections=[2 if area else 3], person=person, about='sauna')  # never out of the area, and only theirs
            self.assertNotIn('sauna is booked', prompt)
        self.assertIn('found nothing from or with Yara', prompt)
        with self.store.connect() as db:
            db.execute("UPDATE checkpoints SET error='imap_auth_failed',failures=40,last_success=? WHERE account_id='home'", (tg.at(4),))
            db.commit()
        self.assertNotIn('sauna is booked', self.about('what did Zoe write to my home mail about the sauna?', connections=[3], person='Zoe', about='sauna'))


class JustCameIn(unittest.TestCase):
    """What came in since the Graph was last built, unreviewed and without embeddings (report s_5d1e83a07c2f4b91)."""
    add, graph, about = tg.Graph.add, OwnConnections.graph, OwnConnections.about

    def ask(self, question, area=None, **args):
        return self.app.action('search_ask', {'query': question, 'area': area, **args}, owner_dashboard=True)

    def setUp(self):
        OwnConnections.setUp(self)
        self.add(work_mail(2, 'Anna Berg <anna@berg.example>', 'Roadmap', 'The roadmap review is on Thursday.'),
                 work_mail(3, 'Anna Berg <anna@berg.example>', 'Hiring', 'Two people are shortlisted.'),
                 work_mail(4, 'Michał Wójcik <michal@wojcik.example>', 'Crates', 'The crates leave on Monday.'),
                 work_mail(4, 'Анна Петренко <petrenko@kvitka.example>', 'Bulbs', 'The bulbs ship soon.'))
        self.graph()
        self.add(self.new(8, 'Anna Olszko-Dębińska <a.olszko@debinska.example>', 'Contract', 'I need your countersignature before Wednesday.'))

    def new(self, minutes, sender, title, body, account='birch'):
        e = {**work_mail(0, sender, title, body), 'account_id': account}
        e['occurred_at'] = (tg.NOW - tg.dt.timedelta(minutes=minutes)).isoformat()
        return e

    def test_a_new_sender_by_name_however_it_is_typed(self):
        for name in ('Anna Olszko-Dębińska', 'olszko debinska', 'Debinska', 'a.olszko@debinska.example'):
            prompt = self.about(f'what does {name} want?', where=None, person=name)
            self.assertIn('need your countersignature', prompt, name)
            self.assertNotIn('found nothing from or with', prompt)

    def test_someone_else_with_the_name_who_wrote_just_now(self):
        prompt = self.about("check Anna's mail", where=None, person='Anna', said_by='person')
        for text in ('need your countersignature', 'The roadmap review', 'More than one person has the name', 'first what Anna Olszko-Dębińska wrote'):
            self.assertIn(text, prompt)
        self.assertNotIn('not in doubt', prompt)
        # by full name, with a suggested question's person, for what the owner wrote or of other days: only the one asked
        self.assertNotIn('countersignature', self.about('mail from Anna Berg', where=None, person='Anna Berg'))
        self.assertNotIn('countersignature', self.about('what did I tell Anna?', where=None, person='Anna', said_by='owner'))
        self.assertNotIn('countersignature', self.about('what did Anna write on Tuesday?', where=None, person='Anna', **{'from': '2026-10-13', 'to': '2026-10-14'}))
        self.assertNotIn('countersignature', self.about('anything from Anna in my work mail?', person='Anna', connections=[1]))  # only there
        self.assertNotIn('countersignature', self.about("check Anna's mail", 'personal', where=None, person='Anna'))

    def test_one_the_graph_knows(self):
        self.add(self.new(3, 'A. Berg <anna@berg.example>', 'Train', 'The train is late.'), self.new(2, 'Anna Berg <who@else.example>', 'Odd', 'Another address.'))
        prompt = self.about('what did Anna Berg just write?', where=None, person='Anna Berg', ago=30)
        self.assertIn('The train is late.', prompt)
        self.assertIn('first what Anna Berg (who@else.example) wrote', prompt)  # an address the Graph does not have for them is never theirs
        self.assertNotIn('The roadmap review', prompt)

    def test_names_in_any_alphabet(self):
        self.assertIn('The crates leave', self.about('what did Michal Wojcik say?', where=None, person='Michal Wojcik'))
        self.assertIn('are all of the ones from or with Анна Петренко', self.about('що писала Анна Петренко?', where=None, person='Анна Петренко'))
        self.assertEqual(app_ask.name_words('Łukasz Ørsted-Weiß'), {'lukasz', 'orsted', 'weiss'})

    def test_minutes_ago(self):
        self.add(self.new(55, 'Dana Roe <dana@birch.example>', 'Email', 'An email about the email.'), self.new(2, 'Kim Vale <kim@initech.example>', 'Home', 'Elsewhere.', 'home'))
        prompt = self.about('an email came in 8 minutes ago on my birch mailbox', connections=[2], ago=8, about='email')  # whatever words it has
        self.assertIn('need your countersignature', prompt)
        self.assertIn('(8 minutes ago)', prompt)
        self.assertRegex(prompt, r'Today is Friday 2026-10-16, now \d\d:\d\d')
        for other in ('about the email', 'Elsewhere', 'The board pack'):
            self.assertNotIn(other, prompt)
        self.assertIn('Elsewhere.', self.about('what just came in?', where=None, ago=30))  # anywhere in view
        prompt = self.about('anything in my birch mail the last minute?', connections=[2], ago=1)
        self.assertRegex(prompt, 'nothing since .* is known. Say that first')
        self.assertIn('need your countersignature', prompt)

    def test_the_moment_is_checked(self):
        read = lambda ago: search_ask.parse_plan(json.dumps({'question': True, 'ago': ago, 'from': '2026-10-16', 'to': '2026-10-16'}))
        self.assertEqual((read(8)['ago'], read(8)['start']), (8, None))
        self.assertEqual(read(10 ** 5)['ago'], search_ask.AGO)
        for bad in (None, True, -3, 0, 'soon', float('inf')):
            self.assertEqual(read(bad)['ago'], 0)
            self.assertTrue(read(bad)['start'])

    def test_the_question_before(self):
        self.plan = {'question': True, 'person': 'Anna Olszko', 'said_by': 'person', 'about': ''}
        self.ask('Olszko', before=["check Anna's mail", 5, ' '])
        self.assertIn("Before, oldest first: <<<check Anna's mail>>>.", self.plans[-1])
        self.assertIn("What they asked before it: <<<check Anna's mail>>>", self.prompts[-1])
        self.assertIn('need your countersignature', self.prompts[-1])
        plans = len(self.plans)
        self.assertEqual(self.ask('Olszko'), {'none': True})  # one word alone still only searches
        self.assertEqual(len(self.plans), plans)
        self.ask('what did Anna say?')
        self.assertNotIn('Before, oldest first', self.plans[-1])
        self.assertEqual(search_ask.earlier(['a b', 'c', 'd', '<<<e>>>']), ('c', 'd', '<<<e>>>'))
        self.assertIn('<<<e>>>.', search_ask.plan_prompt('x', search_ask.dt.date(2026, 10, 16), before=('<<<e>>>',)))

    def test_a_read_that_did_not_get_to_the_end_is_never_called_whole(self):
        for state in ({'mode': 'incremental', 'page_token': 'x'}, {'mode': 'bootstrap'}, {'mode': 'incremental', 'waiting': {'m1': {'tries': 2}}}, {'coverage_complete': False}):
            self.store.commit_page('birch', state, [])
            prompt = self.about('is my birch mail up to date?', connections=[2])
            self.assertIn('did not get to the end', prompt, state)
            self.assertNotIn('in full', prompt)
        self.store.commit_page('birch', {'mode': 'incremental', 'history_id': '5'}, [])
        self.assertNotIn('did not get to the end', self.about('is my birch mail up to date?', connections=[2]))


class SideSearches(unittest.TestCase):
    def test_the_line_of_a_slow_question_says_what_a_side_search_was(self):
        """Its parts were lost with its thread: the line only said how long the question waited."""
        def search():
            with timing.phase('words'):
                time.sleep(0.07)
            timing.spent('vectors', 0.01)
            return 7
        running = app_ask.SearchAskApp.search_ask_beside(None, search)
        self.assertEqual(running.result(), 7)
        timing._REQUEST_TIMING.value = request = {'db_wait': 0.0}
        try:
            timing.besides('typed', running.parts)
        finally:
            timing._REQUEST_TIMING.value = None
        self.assertEqual(set(request['phases']), {'typed.words', 'typed.all'})  # its CPU and what took no time stay out
        self.assertGreaterEqual(request['phases']['typed.all'], request['phases']['typed.words'])

    def test_a_side_search_that_fails_still_fails_for_who_waits(self):
        with self.assertRaises(ZeroDivisionError):
            app_ask.SearchAskApp.search_ask_beside(None, lambda: 1 / 0).result()


if __name__ == '__main__':
    unittest.main()
