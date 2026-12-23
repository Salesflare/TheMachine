"""The owner's notes next to a review's messages (machine/app/review_notes.py, flag review_notes): only lines about who wrote
or the same matter, within a fixed budget, and nothing at all when nothing matches."""
import datetime as dt
import json
import tempfile
import unittest
from pathlib import Path

import machine.main as main
from machine.app import review_notes
from machine.prompts import batch_review as batch_prompts
from machine.search import recall_index

ME = 'me@mine.example'
NOTES = '''# Suppliers
- Corrib Waste: yearly invoice in November, our bookkeeper pays it since April.
- Printer lease ends summer 2028.
- Window cleaner: cash, first Monday of the month.

# People
- Sam Lindqvist: agreed 38.50 per box in spring, valid until April.
- Sam from the tennis club owes me a racket.
'''


class ReviewNotes(unittest.TestCase):
    def setUp(self):
        temp = tempfile.TemporaryDirectory()
        self.addCleanup(temp.cleanup)
        self.folder = Path(temp.name)
        (self.folder / 'memory').mkdir()
        (self.folder / 'memory' / 'things.md').write_text(NOTES)
        (self.folder / 'USER.md').write_text('Lindqvist is a customer.')
        self.store = main.Store(self.folder / 'events.sqlite')
        self.config = {'openclaw_workspace': str(self.folder), 'openclaw_config': str(self.folder / 'openclaw.json')}
        while recall_index.step(self.store.connect, self.folder, False):
            pass

    def block(self, *mails, config=None):
        when = (dt.datetime.now(dt.timezone.utc) - dt.timedelta(hours=2)).isoformat()
        self.store.commit_page('work', {}, [{'account_id': 'work', 'source_id': f'm{n}', 'kind': 'gmail.message', 'occurred_at': when, 'title': title, 'body': body,
                                             'deleted': False, 'metadata': {'from': sender, 'to': ME, 'labels': labels, 'thread_id': f't{n}'}}
                                            for n, (sender, title, body, labels) in enumerate(mails)])
        with self.store.connect() as db:
            self.ids = {s: i for i, s in db.execute('SELECT id,source_id FROM events')}
            return review_notes.block(db, config or self.config, sorted(self.ids.values()))

    def test_a_line_that_names_who_wrote_is_given_with_where_it_stands(self):
        found = self.block(('Declan <declan@corrib-waste.example>', 'Annual fee', 'Invoice attached, payment as arranged.', []))
        self.assertEqual(found['rule'], review_notes.RULE)
        self.assertEqual(found['lines'], [{'event_id': self.ids['m0'], 'note': 'memory/things.md:2',
                                           'text': '- Corrib Waste: yearly invoice in November, our bookkeeper pays it since April.'}])

    def test_nothing_is_added_when_nothing_matches_well(self):
        self.assertIsNone(self.block(('Ann Peters <ann@lakeside.example>', 'Lunch', 'Are you free on Monday?', []),
                                     ('Sam Okoro <sam@riverbank.example>', 'Hello', 'Shall we call?', [])))  # another Sam, about nothing in the notes

    def test_never_for_the_owner_s_own_mail(self):
        self.assertIsNone(self.block((f'Me <{ME}>', 'Boxes', 'Dear Sam Lindqvist, 38.50 per box it is.', ['SENT'])))

    def test_the_whole_block_stays_within_its_budget(self):
        (self.folder / 'memory' / 'long.md').write_text('\n'.join(f'- Family{n}name: {"a long story " * 60}' for n in range(40)))
        while recall_index.step(self.store.connect, self.folder, False):
            pass
        found = self.block(*[(f'Kim Family{n}name <kim{n}@home{n}.example>', 'Hello', 'A question.', []) for n in range(40)])
        self.assertGreater(len(found['lines']), 3)
        self.assertLessEqual(len(json.dumps(found['lines'])), review_notes.BLOCK + 400)
        self.assertTrue(all(len(x['text']) <= review_notes.LINE + 1 for x in found['lines']))

    def test_nothing_where_a_run_may_not_search_the_notes(self):
        (self.folder / 'openclaw.json').write_text(json.dumps({'agents': {'defaults': {'memorySearch': {'enabled': False}}}}))
        self.assertIsNone(self.block(('Declan <declan@corrib-waste.example>', 'Annual fee', 'Invoice attached.', [])))

    def test_a_batched_review_gets_them_too(self):
        notes = {'rule': 'r', 'lines': [{'event_id': 1, 'note': 'memory/things.md:2', 'text': 'Made-up line'}]}
        self.assertIn('Made-up line', batch_prompts.batch_prompt(['work'], [], {}, {'owner_notes': notes}))
        self.assertNotIn('owner_notes', batch_prompts.batch_prompt(['work'], [], {}, {}))


if __name__ == '__main__':
    unittest.main()
