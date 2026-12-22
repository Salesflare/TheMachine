"""A search by meaning on a Machine without it (no embeddings): the plain search wants every word in one message, so a
question found nothing. It now brings the messages with most of the words, each shown where they are."""
import datetime as dt
import json
import random
import tempfile
import unittest
from pathlib import Path

import machine.main as machine_main
from machine.search import embeddings

FACTS = {3: 'We agreed that the counter top becomes 38 mm thick instead of 30 mm.', 7: 'Lien counted the window seats again: there are seven, not six; the odd one is 1.94 m wide.',
         11: 'The inspector wants the handrail on the mezzanine at 1.10 m; that change is at our cost.', 15: 'Correction on the counter: the thicker top adds 365 euros, not 420.'}
SHOWS = ('38 mm', 'seven, not six', '1.10 m', '365 euros')
# As models asked for these four facts, in one search each
SEARCHES = ('Ward Claes thicker counter top adds number window seats width odd one handrail height mezzanine who pays counter top thickness logs invoice',
            'Ward site logs thicker counter top adds number window seats width odd one mezzanine handrail height who pays change counter top thickness',
            'countertop worktop counter top thickness thicker adds price window seats number odd seat width handrail mezzanine height cost payer',
            'Ward four questions thicker counter top adds how many window seats width odd one handrail mezzanine height who pays change thickness counter top final invoice',
            'Claesbuild Ward counter top window seats mezzanine handrail site logs invoice',
            'countertop counter top thicker adds price amount € window seat count odd width handrail height mezzanine who pays change thickness mm')


def day(n):
    """A long log: work that names the same things every day, and on some days one fact in the middle."""
    say = random.Random(n)
    lines = [f'The {say.choice(("wall", "paint", "floor"))} team finished the {say.choice(("wiring", "lining", "sockets"))}. {say.randint(10, 60)} panels are up. '
             f'Tomorrow we go on with the {say.choice(("counter", "window seats", "stairs"))}, weather permitting.' for _ in range(50)]
    return ' '.join([*lines[:25], FACTS.get(n, ''), *lines[25:]])


class SearchByWords(unittest.TestCase):
    def setUp(self):
        folder = tempfile.TemporaryDirectory()
        self.addCleanup(folder.cleanup)
        self.store = machine_main.Store(Path(folder.name) / 'events.sqlite')
        self.store.commit_page('work', {}, [self.mail(str(n), f'Site log {n}', day(n), n) for n in range(20)])
        self.app = object.__new__(machine_main.App)
        self.app.store, self.app.config = self.store, {'accounts': [{'id': 'work'}, {'id': 'home'}]}

    @staticmethod
    def mail(source_id, title, body, n=0, account='work', kind='gmail.message'):
        at = dt.datetime(2026, 11, 1, 16, tzinfo=dt.timezone.utc) + dt.timedelta(days=n)
        return {'account_id': account, 'source_id': source_id, 'kind': kind, 'occurred_at': at.isoformat(), 'title': title, 'body': body, 'metadata': {'from': 'Ward <ward@build.example>'}, 'deleted': False}

    def ask(self, query, accounts=('work',), **more):
        return self.app.action('events', {'account_ids': list(accounts), 'query': query, 'semantic': True, **more})

    def test_a_question_finds_what_it_asks(self):
        for query in SEARCHES:
            with self.subTest(query):
                self.assertEqual(self.store.events(['work'], query), [])  # no message has every word: what a run was told before
                found = self.ask(query)
                text = json.dumps(found, ensure_ascii=False)
                self.assertGreaterEqual(sum(fact in text for fact in SHOWS), 3)
                self.assertLessEqual(len(found['events']), 12)
                self.assertLess(len(text), 24_500)

    def test_a_precise_search_is_as_it_was(self):
        """Every word in one message: that one, and nothing around it."""
        self.store.commit_page('work', {}, [self.mail('exact', 'Hall', 'The handrail of the mezzanine is painted green.', 30)])
        plain = self.app.action('events', {'account_ids': ['work'], 'query': 'handrail mezzanine green'})
        found = self.ask('handrail mezzanine green')
        self.assertEqual([e['source_id'] for e in found['events']], ['exact'])
        self.assertEqual(found['events'], plain['events'])

    def test_only_what_the_reader_could_see(self):
        """Another account, a deleted message, removed browsing and another kind stay out, and no id of theirs is named."""
        self.store.commit_page('home', {}, [self.mail('h1', 'Handrail', 'My own handrail and window seats at home', 40, 'home')])
        gone = {**self.mail('gone', 'Handrail', 'Handrail window seats secret', 41), 'deleted': True}
        self.store.commit_page('work', {}, [gone, self.mail('hid', 'Handrail', 'Handrail window seats hidden', 42), self.mail('chat', 'Handrail', 'Handrail window seats in chat', 43, kind='slack.message')])
        with self.store.connect() as db:
            hidden = db.execute("SELECT id,version FROM events WHERE source_id='hid'").fetchone()
            db.execute('INSERT INTO browser_hidden(account_id,event_id,version) VALUES(?,?,?)', ('work', *hidden))
        found = self.ask('handrail window seats mezzanine height unknownword', kinds=['gmail.message'])
        self.assertTrue(found['events'])
        self.assertFalse({'h1', 'gone', 'hid', 'chat'} & {e['source_id'] for e in found['events']})
        self.assertNotIn('unavailable_event_ids', found)
        with self.assertRaises(ValueError):
            self.ask('handrail', ['elsewhere'])

    def test_nothing_there(self):
        self.assertEqual(self.ask('zebra giraffe')['events'], [])

    def test_where_the_words_are(self):
        rows = [{'id': n, 'title': f'Site log {n}', 'body': day(n)} for n in range(20)]
        first, at = embeddings.word_passages(rows, 'inspector handrail mezzanine')[0]
        self.assertEqual(first, 11)
        self.assertIn('1.10 m', day(11)[at:at + 1200])
        self.assertEqual(embeddings.word_passages([{'id': 1, 'title': '', 'body': 'short handrail'}], 'handrail'), [(1, 0)])

    def test_a_sentence_that_returns_in_every_mail_does_not_hide_the_one_that_answers(self):
        """Quoted history, a signature or a fixed line holds the words asked in every mail; the answer holds them once, and
        stands near the start of the part shown."""
        fixed = 'Tomorrow we go on with the window seats, weather permitting. '
        filler = lambda n: ''.join(f'Crew {n} carried {i} boards up. ' for i in range(40))
        fact = 'Lien counted the window seats again: there are seven. '
        rows = [{'id': n, 'title': 'Site log', 'body': (fixed + filler(n)) * 3 + (fact if n == 4 else '') + (filler(n) + fixed) * 3} for n in range(8)]
        order = embeddings.word_passages(rows, 'how many window seats')
        self.assertEqual(order[0][0], 4)
        shown = rows[4]['body'][order[0][1]:]
        self.assertLess(shown.index(fact), 400)


if __name__ == '__main__':
    unittest.main()
