"""events and related as an agent calls them: a strict tool call sends every optional argument, unused ones as null
(limit:null was a TypeError, logged as "action failed action=events"), one id is sent bare or as digits, and a shape
that can't be read is told back in words the agent can act on, never a TypeError. Made-up data; no live calls."""
import tempfile
import unittest
from pathlib import Path

import machine.main as machine_main
from machine.app.review import READ_IDS


def mail(source_id, title):
    return {'account_id': 'w', 'source_id': source_id, 'kind': 'gmail.message', 'occurred_at': '2026-12-10T09:00:00+00:00', 'title': title,
            'body': 'Could you send the invoice?', 'metadata': {'from': 'Mira Hart <mira@fund.example>', 'to': 'pat@acme.example',
                                                                 'thread_id': 't-' + source_id, 'labels': ['INBOX']}, 'deleted': False}


class ReadArgs(unittest.TestCase):
    def setUp(self):
        self.temp = tempfile.TemporaryDirectory(); self.addCleanup(self.temp.cleanup)
        self.store = machine_main.Store(Path(self.temp.name) / 'e.sqlite')
        self.store.commit_page('w', {}, [mail('a', 'Invoice for October'), mail('b', 'Invoice for November')])
        with self.store.connect() as db:
            self.ids = sorted(r['id'] for r in db.execute('SELECT id FROM events'))
        self.app = object.__new__(machine_main.App); self.app.store = self.store; self.app.config = {'accounts': [{'id': 'w'}]}

    def events(self, **args):
        return self.app.action('events', {'account_ids': ['w'], **args})

    def test_optional_arguments_sent_as_null_are_left_out(self):
        nulls = dict.fromkeys(('limit', 'event_ids', 'kinds', 'mailbox', 'semantic', 'words', 'full', 'metadata_offset',
                               'body_offset', 'row_offset'))
        found = self.events(query='invoice', **nulls)
        self.assertEqual(sorted(e['id'] for e in found['events']), self.ids)
        self.assertEqual(self.events(query=None, limit=None)['events'][0]['title'], 'Invoice for November')

    def test_one_id_sent_bare_or_as_digits_reads_that_message(self):
        for sent in (self.ids[0], str(self.ids[0]), [str(self.ids[0])], float(self.ids[0])):
            with self.subTest(sent=sent):
                found = self.events(event_ids=sent)
                self.assertEqual([e['id'] for e in found['events']], [self.ids[0]])
                self.assertEqual(found['unavailable_event_ids'], [])

    def test_words_beside_ids_hide_nothing(self):
        """A run asks for messages by id and says in words what it looks for: it gets those messages, whatever their words."""
        for more in ({}, {'semantic': True}):
            found = self.events(event_ids=self.ids, query='the daily update of last week', **more)
            self.assertEqual((sorted(e['id'] for e in found['events']), found['unavailable_event_ids']), (self.ids, []))
            self.assertIn('it was not used', found['query_not_applied'])  # so nobody takes them for the ones that match
        for one in ({'event_ids': self.ids}, {'query': 'invoice'}):
            self.assertNotIn('query_not_applied', self.events(**one))
        self.assertEqual(self.events(event_ids=[999], query='invoice')['unavailable_event_ids'], [999])

    def test_a_query_sent_as_a_list_of_words_searches_them(self):
        self.assertEqual([e['title'] for e in self.events(query=['invoice', 'october'])['events']], ['Invoice for October'])

    def test_an_offset_named_by_its_message_is_that_message_s(self):
        plain = self.events(event_ids=self.ids[:1], body_offset=3)
        for sent in ({str(self.ids[0]): 3}, '3'):
            self.assertEqual(self.events(event_ids=self.ids[:1], body_offset=sent), plain)

    def test_a_shape_it_cannot_read_is_told_back_in_words(self):
        for sent in ([[self.ids[0]]], {'id': self.ids[0]}, ['first'], [True]):
            with self.subTest(sent=sent), self.assertRaisesRegex(ValueError, READ_IDS.replace('[', r'\[').replace(']', r'\]')):
                self.events(event_ids=sent)
        for sent in ({'1': 5, '2': 9}, {str(self.ids[1]): 5}, 'later', [5]):
            with self.subTest(sent=sent), self.assertRaisesRegex(ValueError, 'one number, for one event id at a time'):
                self.events(event_ids=self.ids[:1], body_offset=sent)
        with self.assertRaisesRegex(ValueError, 'query is words'):
            self.events(query={'text': 'invoice'})
        with self.assertRaisesRegex(ValueError, READ_IDS.replace('[', r'\[').replace(']', r'\]')):
            self.app.action('related', {'account_ids': ['w'], 'event_ids': [[1]]})


if __name__ == '__main__':
    unittest.main()
