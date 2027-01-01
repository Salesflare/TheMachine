"""Everything that is kept can be used where it helps (`all_data`): Ask takes the chats with other AIs as a place to look, and never for a
connected AI, an area or with the flag off. All names, chats and messages here are made up."""
import unittest

import test_graph as tg
import test_search_ask as asks

from machine import owner_tools
from machine.app import ask_connections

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
        self.number = {c['name']: n for n, c in enumerate(ask_connections.listed(self.app, None), 1)}

    def pick(self, question, name, **plan):
        return self.about(question, connections=[self.number[ask_connections.AI_CHATS[name]]], **plan)

    def test_only_the_ais_with_chats_here_can_be_picked_and_only_with_all(self):
        self.about('what did I ask ChatGPT?')
        self.assertIn('their own chats with ChatGPT; ', self.plans[-1])
        self.assertIn('their coding chats (Claude Code)', self.plans[-1])
        self.assertNotIn('Codex', self.plans[-1])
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
        self.assertNotIn('their own chats with ChatGPT', [c['name'] for c in ask_connections.listed(self.app, None)])

    def test_the_tool_says_so_only_with_the_flag(self):
        told = lambda config: owner_tools.listed(config)[0]['description']
        self.assertIn('chats with other AIs', told({'all_data': True}))
        self.assertEqual(told({}), owner_tools.ASK['description'])


if __name__ == '__main__':
    unittest.main()
