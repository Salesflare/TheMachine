"""Everything that is kept can be used where it helps (`all_data`): Ask takes the chats with other AIs as a place to look, and never for a
connected AI, an area or with the flag off. All names, chats and messages here are made up."""
import json
import unittest

import test_graph as tg
import test_search_ask as asks

from machine import ai_access, owner_tools
from machine.app import ai_message_search, ask_connections

CHATS = (('coding-chatgpt', 'chatgpt.chat', 1, 'Garden shed', 'Owner: What base does a shed of 3 by 4 need?\n\nAI: Six concrete pads are enough.'),
         ('coding-chatgpt', 'chatgpt.chat', 2, 'Trip ideas', 'Owner: Kim wants to see Porto in May.\n\nAI: Stay near the river.'),
         ('coding-claude', 'claude_code.session', 1, 'Export bug', 'Owner: The export drops the last row.\n\nAI: The loop stops one short.'))


def chat(account, kind, days, title, body):
    return {'account_id': account, 'source_id': title, 'kind': kind, 'occurred_at': tg.at(days), 'title': title, 'body': body, 'deleted': False, 'metadata': {}}


class AiChatsInAsk(unittest.TestCase):
    add, ask, graph, about = tg.Graph.add, asks.SearchAsk.ask, asks.OwnConnections.graph, asks.OwnConnections.about

    def setUp(self):
        asks.OwnConnections.setUp(self)
        self.app.config = {**self.app.config, 'all_data': True}
        self.add(*[chat(*c) for c in CHATS])
        self.number = {c['name']: n for n, c in enumerate(ask_connections.listed(self.app, None, 'ChatGPT'), 1)}

    def pick(self, question, name, **plan):
        return self.about(question, connections=[self.number[ask_connections.AI_CHATS[name]]], **plan)

    def test_only_the_ais_with_chats_here_can_be_picked_and_only_with_all(self):
        self.about('what did I ask ChatGPT?')
        self.assertIn('their own chats with ChatGPT; ', self.plans[-1])
        self.assertIn('their coding chats (Claude Code)', self.plans[-1])
        self.assertNotIn('Codex', self.plans[-1])
        self.about('what did Kim say last week?')  # any other question: the prompt it always had
        self.assertNotIn('their own chats with', self.plans[-1])
        for area in ('work', 'personal'):
            self.about('what did I ask ChatGPT?', area)
            self.assertNotIn('their own chats with', self.plans[-1])
        self.app.config = {**self.app.config, 'all_data': False}
        self.about('what did I ask ChatGPT?')
        self.assertNotIn('their own chats with', self.plans[-1])

    def test_a_question_about_them_reads_only_those(self):
        prompt = self.pick('what did ChatGPT say about the shed?', 'coding-chatgpt', about='shed base', person='ChatGPT', said_by='person')
        self.assertIn('Six concrete pads', prompt)
        self.assertNotIn('The pilot moves', prompt)
        self.assertNotIn('The loop stops', prompt)
        self.assertNotIn('Certain, and not in the messages', prompt)

    def test_the_newest_ones_also_when_it_asks_what_the_owner_said(self):
        prompt = self.pick('what did I ask ChatGPT lately?', 'coding-chatgpt', said_by='owner')
        self.assertLess(prompt.index('Garden shed'), prompt.index('Trip ideas'))

    def test_also_when_the_plan_gives_its_number_alone_or_takes_it_for_a_person(self):
        for plan in ({'where': '', 'said_by': 'owner', 'from': tg.at(30)[:10], 'to': tg.at(0)[:10]}, {'where': 'ChatGPT', 'person': 'ChatGPT', 'about': 'shed'}):
            with self.subTest(plan=plan):
                prompt = self.pick('what did I ask ChatGPT?', 'coding-chatgpt', **plan)
                self.assertIn('Six concrete pads', prompt)
                self.assertNotIn('The pilot moves', prompt)

    def test_someone_they_told_it_about_is_the_subject(self):
        prompt = self.pick('what did I tell ChatGPT about Kim?', 'coding-chatgpt', person='Kim', said_by='owner')
        self.assertIn('Kim wants to see Porto', prompt)

    def test_in_some_days(self):
        day = tg.at(2)[:10]
        prompt = self.pick('what did I ask ChatGPT that day?', 'coding-chatgpt', **{'from': day, 'to': day})
        self.assertIn('Porto', prompt)
        self.assertNotIn('Six concrete pads', prompt)

    def test_one_that_is_not_kept_here_is_no_connection_to_add(self):
        prompt = self.about('what did I ask Codex about the login?', connections=['Codex'], about='login')
        self.assertIn('Their chats with “Codex” are not kept here', prompt)
        self.assertNotIn('They can add it on', prompt)

    def test_a_connected_ai_gets_none(self):
        self.app.sees_part = True
        self.assertNotIn('their own chats with ChatGPT', [c['name'] for c in ask_connections.listed(self.app, None, 'ChatGPT')])

    def test_the_tool_says_so_only_with_the_flag(self):
        told = lambda config: owner_tools.listed(config)[0]['description']
        self.assertIn('chats with other AIs', told({'all_data': True}))
        self.assertEqual(told({}), owner_tools.ASK['description'])


def record(kind, days, title, body, account='work', **meta):
    return {**chat(account, kind, days, title, body), 'metadata': meta}


class BesideTheMessages(unittest.TestCase):
    """What the search also finds keeps a place after the messages: a task, a deal, a comment, a meeting (no flag)."""
    add, ask, graph, about = tg.Graph.add, asks.SearchAsk.ask, asks.OwnConnections.graph, asks.OwnConnections.about

    def setUp(self):
        asks.OwnConnections.setUp(self)
        self.add(record('todoist.task', 2, 'Order the boiler part', 'Order the boiler part before Friday.'),
                 record('calendar.event', -3, 'Boiler check', 'Boiler check by Hale Heating at 10:00'),
                 record('calendar.event', 4, 'Boiler check', 'Boiler check by Hale Heating at 10:00', recurring_event_id='x'),
                 record('salesforce.opportunity', 5, 'Boiler deal Birch', 'Stage: Proposal, boiler replacement ' + 'x' * 400),
                 record('linear.issue', 5, 'Boiler page is slow', 'The boiler page takes 8 seconds.'),
                 record('android.notification', 1, 'Boiler app', 'Boiler pressure is low'))

    def test_they_come_after_the_messages_a_few_and_short(self):
        self.add(*[asks.work_mail(d, 'Dana Roe <dana@birch.example>', f'Boiler {d}', f'Boiler mail number {d}.') for d in range(1, 9)])
        prompt = self.about('what about the boiler?', about='boiler', where='')
        kept = [x for x in ('Todoist task, ', '] calendar, ', 'CRM deal, ', 'Linear issue, ') if x in prompt]
        self.assertEqual(len(kept), 3, prompt)
        self.assertEqual(sum(f'Boiler mail number {d}.' in prompt for d in range(1, 9)), 8)  # none gives way
        self.assertLess(prompt.rindex('Boiler mail number'), min(prompt.index(x) for x in kept))
        self.assertNotIn('Boiler pressure', prompt)
        self.assertNotIn('x' * 300, prompt)
        self.assertLessEqual(prompt.count('calendar, '), 1)  # one that comes back is one

    def test_they_alone_answer_too(self):
        self.assertIn('Order the boiler part before Friday', self.about('when must I order the boiler part?', about='boiler part', where=''))

    def test_also_beside_someone_s_messages_when_about_the_subject(self):
        self.add(asks.work_mail(2, 'Dana Roe <dana@birch.example>', 'Lunch', 'Lunch on Monday?'))
        self.graph()
        prompt = self.about('when must the boiler part for Dana be ordered?', person='Dana', about='boiler part', where='')
        self.assertIn('Order the boiler part before Friday', prompt)
        self.assertIn('Stage: Proposal', self.about('what does Boiler Deal want?', person='Boiler Deal', about='signing', where=''))  # a company nobody knows
        self.assertNotIn('Order the boiler part', self.about('what did Dana say about the picnic?', person='Dana', about='picnic', where=''))

    def test_only_of_the_area_in_view(self):
        self.assertNotIn('Order the boiler part', self.about('when must I order the boiler part?', 'personal', about='boiler part', where=''))

    def test_a_connected_ai_gets_none(self):
        from machine.app import ask_seen
        self.assertEqual(ask_seen.Seen.search_ask_records, frozenset())


class DaysAndPages(unittest.TestCase):
    """What was on and booked in the days asked about, and a page whose title doesn't say what it was about (all_data)."""
    add, ask, graph, about = tg.Graph.add, asks.SearchAsk.ask, asks.OwnConnections.graph, asks.OwnConnections.about

    def setUp(self):
        asks.OwnConnections.setUp(self)
        self.app.config = {**self.app.config, 'all_data': True, 'accounts': [*self.app.config['accounts'], {'id': 'browser', 'service': 'browser', 'scope': 'personal'}]}
        self.day = tg.at(5)[:10]
        self.add(record('calendar.event', 5, 'Kitchen plans', '', status='confirmed', attendees=[{'displayName': 'Mara Lind', 'email': 'mara@lind.example'}], location='Studio Lind'),
                 record('calendar.event', 5, 'Called off', '', status='cancelled'), record('calendar.event', 9, 'Dentist elsewhere', ''),
                 record('gmail.message', 20, 'Your stay', 'Booked', account='home'))
        with self.store.connect() as db:
            event = db.execute("SELECT id FROM events WHERE title='Your stay'").fetchone()[0]
            db.execute('INSERT INTO trip_bookings(event_id,account_id,occurred_at,rows) VALUES(?,?,?,?)', (event, 'home', tg.at(20), json.dumps([
                {'type': 'hotel', 'name': 'Hotel Alfama Garden', 'start': tg.at(6)[:10], 'end': tg.at(3)[:10], 'code': 'K7PQ2M'}])))

    def test_the_days_asked_about(self):
        prompt = self.about('where was I that day?', **{'from': self.day, 'to': self.day}, where='')
        self.assertIn('E: their bookings and calendar', prompt)
        for said in ('Hotel Alfama Garden', 'Kitchen plans, with Mara Lind, at Studio Lind'):
            self.assertIn(said, prompt)
        for kept in ('K7PQ2M', 'Called off', 'Dentist elsewhere'):
            self.assertNotIn(kept, prompt)
        self.assertNotIn('Hotel Alfama', self.about('where was I that day?', 'work', **{'from': self.day, 'to': self.day}, where=''))
        self.app.config = {**self.app.config, 'all_data': False}
        self.assertNotIn('E: their bookings', self.about('where was I that day?', **{'from': self.day, 'to': self.day}, where=''))

    def test_a_page_opened_from_a_search_for_it(self):
        self.add(record('browser.search', 3, 'quiet heat pump', '', 'browser', engine='Google'),
                 {**record('browser.visit', 3, 'Nordan X200 review', 'https://tests.example/x200', 'browser'), 'occurred_at': tg.at(3 - 2 / 1440)},
                 record('browser.visit', 2, 'Cinema times', 'https://cinema.example', 'browser'))
        rows, nomatch = self.app.search_ask_web('pages', 'heat pump', ['browser'])
        self.assertEqual([r['title'] for r in rows][:2], ['quiet heat pump', 'Nordan X200 review'])
        self.assertIn('opened from their search for “quiet heat pump”', self.about('which page did I open about heat pumps?', about='heat pump', web='pages', where=''))
        self.assertFalse(nomatch)
        self.app.config = {**self.app.config, 'all_data': False}
        self.assertTrue(self.app.search_ask_web('pages', 'heat pump', ['browser'])[1])


class TeamsAndIMessage(unittest.TestCase):
    """The owner's own chats search and read Teams and iMessage too; a connected AI gets what it always had."""

    def setUp(self):
        tg.Graph.setUp(self)
        self.app.config = {'accounts': [{'id': 'teams', 'service': 'teams', 'email': 'sam@acme.example', 'scope': 'work'},
                                        {'id': 'phone', 'service': 'imessage', 'email': 'Personal iMessage', 'scope': 'personal'}]}
        said = lambda account, kind, n, body, chat: {**record(kind, n, 'Site visit', body, account, chat_id=chat, chat_kind='oneOnOne', **{'from': 'Kim Vale', 'from_email': 'kim@initech.example', 'to': ['sam@acme.example']}),
                                                     'source_id': f'{kind}{n}'}
        tg.Graph.add(self, said('teams', 'teams.message', 2, 'The crane comes on Thursday.', 't1'), said('teams', 'teams.message', 1, 'Bring a helmet.', 't1'),
                     said('teams', 'teams.message', 3, 'Another chat.', 't2'), said('phone', 'imessage.message', 1, 'The crane was loud.', 'i1'))

    def call(self, name, **args):
        return owner_tools.call(self.app, 'chat', name, args, {name})

    def test_search_and_read(self):
        found = self.call('search_messages', query='crane')['messages']
        self.assertEqual({m['channel'] for m in found}, {'teams', 'imessage'})
        only = self.call('search_messages', query='crane', channel='teams')['messages']
        self.assertEqual([m['channel'] for m in only], ['teams'])
        read = self.call('read_thread', id=only[0]['id'])['messages']
        self.assertEqual(len(read), 2)  # that chat, not the other
        by = {'from': 'kim@initech.example'}
        self.assertEqual(len(self.call('search_messages', **by, channel='teams')['messages']), 3)

    def test_a_connected_ai_does_not(self):
        other = {'id': 'c1', 'area': 'both', 'messages': True}
        self.assertNotIn('teams.message', ai_message_search.readable(other))
        self.assertEqual(ai_access.check_args('search_messages', {'channel': 'teams'})[0], None)
        self.assertEqual(self.app.ai_messages(other)[0], [])


if __name__ == '__main__':
    unittest.main()
