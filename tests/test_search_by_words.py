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

    def offers(self, n=20, body='The offer for the chairs is ready.'):
        """n mails that match alike, each in a conversation of its own."""
        mails = [self.mail(f'o{i}', f'Offer {i}', f'{body} Company {i}.', i) for i in range(n)]
        for i, m in enumerate(mails):
            m['metadata']['thread_id'] = f't{i}'
        self.store.commit_page('work', {}, mails)

    def ids(self, lines):
        return [int(x.split(',')[0]) for x in lines]

    def test_what_matches_beyond_the_ones_shown_is_named(self):
        """The thirteenth held the new price; the run was told 12 matched, and worked from the old one."""
        self.offers()
        found = self.ask('offer chairs price unknownword')
        shown = [e['id'] for e in found['events']]
        self.assertEqual((len(shown), found['total'], len(found['also_match'])), (12, 20, 8))
        listed = self.ids(found['also_match'])
        self.assertFalse(set(listed) & set(shown))
        self.assertEqual(listed, sorted(listed, reverse=True))  # the newest first
        self.assertRegex(found['also_match'][0], r'^\d+, \w{3} \d{4}-\d\d-\d\d \d\d:\d\d, Ward.*, "Offer \d+"$')
        self.assertIn('event_ids', found['also_match_note'])
        self.assertEqual({e['id'] for e in self.app.action('events', {'account_ids': ['work'], 'event_ids': listed})['events']}, set(listed))  # each can be opened
        # An older reply in the conversation of one that is shown goes before the newer others
        reply = min(set(listed))
        with self.store.connect() as db:
            thread = json.loads(db.execute('SELECT metadata FROM events WHERE id=?', (shown[0],)).fetchone()[0])['thread_id']
            db.execute("UPDATE events SET metadata=json_set(metadata,'$.thread_id',?) WHERE id=?", (thread, reply))
        self.assertEqual(self.ids(self.ask('offer chairs price unknownword')['also_match'])[0], reply)

    def test_nothing_is_named_when_all_is_shown(self):
        self.offers(5)
        found = self.ask('offer chairs price unknownword')
        self.assertEqual((len(found['events']), found['total']), (5, 5))
        self.assertNotIn('also_match', found)
        self.assertNotIn('also_match_note', found)

    def test_with_every_word_too(self):
        self.offers()
        found = self.ask('offer chairs', limit=4)
        self.assertEqual((len(found['events']), found['total'], len(found['also_match'])), (4, 20, 16))
        self.assertNotIn('also_match', self.ask('offer chairs', limit=4, row_offset=1))

    def test_a_message_read_already_takes_no_place(self):
        self.offers()
        run = {'_prep_run': 'run-1'}
        first = self.ask('offer chairs price unknownword', **run)
        again = self.ask('offer chairs price unknownword', **run)
        shown = {e['id'] for e in first['events']}
        self.assertEqual(set(again['already_read']), shown)
        self.assertEqual({e['id'] for e in again['events']}, set(self.ids(first['also_match'])))
        self.assertEqual(again['total'], 8)  # what is left to read; the others are under already_read
        self.assertNotIn('also_match', again)

    def test_what_a_reader_may_not_see_is_neither_named_nor_counted(self):
        self.offers()
        ask = lambda **more: self.ask('offer chairs price unknownword', **more)
        plain = ask()
        extra = [self.mail(f'x{i}', f'Secret {i}', 'The offer for the chairs is ready.', 40 + i, 'home') for i in range(6)]
        self.store.commit_page('home', {}, extra)
        gone = [{**self.mail(f'g{i}', f'Secret {i}', 'The offer for the chairs is ready.', 50 + i), 'deleted': True} for i in range(3)]
        notes = [self.mail(f'n{i}', f'Secret {i}', 'The offer for the chairs is ready.', 60 + i, kind='obsidian.note') for i in range(3)]
        hidden = self.mail('hid', 'Secret', 'The offer for the chairs is ready.', 70)
        self.store.commit_page('work', {}, [*gone, *notes, hidden])
        with self.store.connect() as db:
            db.execute('INSERT INTO browser_hidden(account_id,event_id,version) SELECT account_id,id,version FROM events WHERE source_id=?', ('hid',))
        found = ask(_prep_run='run-1')  # a to-do's run reads no notes here
        self.assertEqual(found['total'], plain['total'])
        self.assertEqual(len(found['events']) + len(found['also_match']), 20)
        self.assertNotIn('Secret', json.dumps(found))

    def opening(self):
        """Ten answers with the subject searched, and later mails that lack a word of it."""
        mails = [self.mail(f'g{i}', 'The opening on January 15', f'We come with {i + 1}.', i) for i in range(10)]
        mails += [self.mail('early', 'The opening: a first idea', 'Shall we do one?', -3), self.mail('fix', 'The opening: one more', 'We will be 4, not 3.', 12),
                  self.mail('reply', 'Re: numbers', 'Make that five after all.', 13), self.mail('other', 'Lunch', 'The opening hours of the canteen.', 14)]
        for i, m in enumerate(mails):
            m['metadata']['thread_id'] = 't2' if m['source_id'] == 'reply' else f't{i}'
        self.store.commit_page('work', {}, mails)
        with self.store.connect() as db:
            return {r['source_id']: r['id'] for r in db.execute('SELECT id,source_id FROM events')}

    def test_a_correction_without_every_word_is_named_too(self):
        """Ten mails had the exact subject, and the correction of one was not mentioned at all."""
        ids = self.opening()
        found = self.ask('"The opening on January 15"')
        self.assertEqual((len(found['events']), found['total']), (10, 10))
        self.assertNotIn('also_match', found)
        self.assertEqual(self.ids(found['some_words']), [ids['reply'], ids['fix']])  # the same thread first; none from before, none by its text
        self.assertIn('some of these words', found['some_words_note'])
        run = {'_prep_run': 'run-1'}
        self.app.action('events', {'account_ids': ['work'], 'event_ids': [ids[f'g{i}'] for i in range(8)], **run})
        found = self.ask('"The opening on January 15"', **run)
        self.assertEqual((len(found['events']), found['total'], len(found['already_read'])), (2, 2, 8))
        self.assertIn(ids['fix'], self.ids(found['some_words']))
        self.app.action('events', {'account_ids': ['work'], 'event_ids': [ids['fix'], ids['reply']], **run})
        self.assertNotIn('some_words', self.ask('"The opening on January 15"', **run))  # read already

    def test_the_weaker_ones_keep_to_what_the_reader_may_see(self):
        self.opening()
        secret = [self.mail('s1', 'The opening: secret', 'x', 20, 'home'), self.mail('s3', 'The opening: secret', 'x', 22, kind='obsidian.note')]
        self.store.commit_page('home', {}, secret[:1])
        self.store.commit_page('work', {}, [secret[1], {**self.mail('s2', 'The opening: secret', 'x', 21), 'deleted': True}])
        found = self.ask('"The opening on January 15"', _prep_run='run-1')
        self.assertEqual(len(found['some_words']), 2)
        self.assertNotIn('secret', json.dumps(found))

    def test_the_weaker_ones_are_few(self):
        self.opening()
        self.store.commit_page('work', {}, [self.mail(f'w{i}', f'The opening: point {i}', 'x', 30 + i) for i in range(40)])
        self.assertEqual(len(self.ask('"The opening on January 15"')['some_words']), 8)

    def test_a_plain_search_says_when_more_match(self):
        self.offers()
        plain = lambda **more: self.app.action('events', {'account_ids': ['work'], 'query': 'offer chairs', **more})
        self.assertEqual((len(plain(limit=4)['events']), plain(limit=4)['total']), (4, 4))
        self.assertIn('more_match', plain(limit=4))
        self.assertNotIn('more_match', plain(limit=20))
        self.assertNotIn('more_match', plain())

    def test_a_plain_search_names_the_weaker_ones_too(self):
        """Without semantic it found the ten with the exact subject and said nothing of the correction."""
        ids = self.opening()
        self.store.commit_page('home', {}, [self.mail('s1', 'The opening: secret', 'x', 20, 'home')])
        plain = lambda **more: self.app.action('events', {'account_ids': ['work'], 'query': 'The opening on January 15', **more})
        found = plain(limit=30)
        self.assertEqual((len(found['events']), self.ids(found['some_words'])), (10, [ids['reply'], ids['fix']]))
        self.assertNotIn('secret', json.dumps(found))
        for less in (plain(limit=5), plain(limit=30, row_offset=5), plain(query='nothing like it'), plain(query=''), plain(query='', event_ids=[ids['g1']])):
            self.assertNotIn('some_words', less)
        self.assertIsInstance(plain(full=True), list)  # the dashboard's and the command line's
        run = {'_prep_run': 'run-1'}
        self.app.action('events', {'account_ids': ['work'], 'event_ids': [ids['fix'], ids['reply']], **run})
        self.assertNotIn('some_words', plain(**run))  # read already

    def test_long_messages_stay_within_the_page(self):
        self.offers(40, 'The offer for the chairs is ready. ' + 'Nothing else to say about it here. ' * 200)
        found = self.ask('offer chairs price unknownword')
        self.assertEqual((len(found['events']), len(found['also_match']), found['total']), (12, 28, 40))
        self.assertLess(len(json.dumps(found, ensure_ascii=False, separators=(',', ':'))), 24_001)
        self.assertLess(len(json.dumps(found['also_match'])), 4_001)


if __name__ == '__main__':
    unittest.main()
