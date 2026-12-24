"""How a connection is doing (machine/connection_state.py), against tests/fixtures/connection_states.json: the one
table the dashboard's connectorHealth is held to as well (test_connection_state.mjs)."""
import datetime as dt
import json
import unittest
from pathlib import Path
from unittest.mock import patch

from machine import connection_state
from machine.app import ask_connections

TABLE = json.loads((Path(__file__).parent / 'fixtures' / 'connection_states.json').read_text(encoding='utf-8'))


def english(text, *args):
    for arg in args:
        text = text.replace('{}', str(arg), 1)
    return text


class ConnectionState(unittest.TestCase):
    def setUp(self):
        clock = patch.object(connection_state, 'now', lambda: TABLE['now'])
        clock.start()
        self.addCleanup(clock.stop)

    def of(self, row):
        return connection_state.of(row['view'], row['account'], english, dt.timezone.utc)

    def test_every_row_of_the_table(self):
        for row in TABLE['rows']:
            with self.subTest(row['name']):
                state = self.of(row)
                self.assertEqual((state['code'], state['words'], state['since']), (row['code'], row['words'], row['since']))

    def test_every_code_is_in_the_table(self):
        self.assertEqual({row['code'] for row in TABLE['rows']}, set(connection_state.CODES))
        self.assertLessEqual(set(connection_state.STOPS), {row['view'].get('error') for row in TABLE['rows']})

    def test_what_is_missing_is_said_for_every_state_that_leaves_something_out(self):
        for row in TABLE['rows']:
            if row['code'] in ('behind', 'needs_owner', 'signed_out', 'away'):
                with self.subTest(row['name']):
                    self.assertTrue(self.of(row)['meaning'])

    def test_no_error_code_or_id_is_said(self):
        for row in TABLE['rows']:
            said = json.dumps(self.of(row), ensure_ascii=False)
            if row['view'].get('error'):
                self.assertNotIn(row['view']['error'], said)

    def test_search_says_the_same_words(self):
        for row in TABLE['rows']:
            state = self.of(row)
            self.assertEqual(ask_connections.health(row['view'], row['account'], english, dt.timezone.utc), (state['words'], state['meaning']))

    def test_progress_is_counts_only(self):
        progress = connection_state.progress
        self.assertEqual(progress({}), {})
        self.assertEqual(progress({'first_import': {'step': 'recent', 'done': 3, 'total': 20, 'quiet': 4}}), {'done': 3, 'total': 20})
        self.assertEqual(progress({'history': 240}), {'messages': 240})
        self.assertEqual(progress({'backfill': {'back_to': '2026-03', 'done': False, 'kept': 900}}), {'back_to': '2026-03', 'kept': 900})
        self.assertEqual(progress({'backfill': {'back_to': '2026-03', 'done': True, 'kept': 900}}), {})


if __name__ == '__main__':
    unittest.main()
