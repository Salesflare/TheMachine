"""`closeness_ranking`: a search orders what it found by closeness plus how many of the words asked it has, rare ones counting
more (embeddings.joined). Off unless set, and without search by meaning nothing changes. Made-up messages."""
import math
import tempfile
import unittest
from pathlib import Path

from machine.main import Store
from machine.search import embeddings

OFF = {'url': 'http://127.0.0.1:9', 'model': 'made-up', 'dims': 4}
ON = {**OFF, 'closeness_ranking': True}
# (question, the message that answers it: the name asked, in other words; one that only shares the question's common word)
LANGUAGES = {
    'en': ('When does Brightwater move the meeting?', 'Brightwater would rather see us on Thursday', 'The meeting notes are ready'),
    'nl': ('Wanneer verzet Zilverberg de vergadering?', 'ZILVERBERG ziet ons liever donderdag', 'De notulen van de vergadering staan klaar'),
    'fr': ('Quand Hélios déplace la réunion ?', 'Helios préfère nous voir jeudi', 'Le compte rendu de la réunion est prêt'),
    'de': ('Wann verschiebt Müllerhof die Besprechung?', 'Mullerhof möchte uns lieber am Donnerstag sehen', 'Das Protokoll der Besprechung liegt bereit'),
    'es': ('¿Cuándo mueve Peñalver la reunión?', 'Penalver prefiere vernos el jueves', 'El acta de la reunión está lista'),
    'pt': ('Quando a Conceição adia a reunião?', 'A Conceicao prefere falar connosco na quinta', 'A ata da reunião está pronta'),
    'it': ('Quando sposta Forlì la riunione?', 'Forli preferisce vederci giovedì', 'Il verbale della riunione è pronto'),
    'ja': ('桜井 会議 いつ', '桜井 さんは木曜日がよいそうです', '会議 の議事録ができました'),
}


def at(closeness):
    """A vector this close to the question's, (1, 0, 0, 0)."""
    return [closeness, math.sqrt(1 - closeness ** 2), 0.0, 0.0]


class ClosenessRanking(unittest.TestCase):
    def search(self, question, messages, settings, **more):
        """The places in `messages` ((text, closeness)) in the order found."""
        with tempfile.TemporaryDirectory() as folder:
            store = Store(Path(folder) / 'events.sqlite')
            store.commit_page('work', {}, [{'account_id': 'work', 'source_id': str(n), 'kind': 'gmail.message', 'occurred_at': '2026-12-01T09:00:00+00:00', 'title': '',
                                            'body': text, 'metadata': {}, 'deleted': False} for n, (text, _) in enumerate(messages)])
            with store.connect() as db:
                rows = {int(r['source_id']): dict(r) for r in db.execute('SELECT id,version,source_id FROM events')}
                embeddings.ensure(db)
                embeddings.save(db, settings, [rows[n] for n in range(len(messages))], [at(c) for _, c in messages])
            place = {r['id']: n for n, r in rows.items()}
            return [place[h[0]] for h in embeddings.related(store.connect, settings, ['work'], query=question, query_vector=at(1.0), limit=10, **more)]

    def test_the_answer_goes_before_a_message_with_only_a_common_word_in_every_language(self):
        for language, (question, answer, common) in LANGUAGES.items():
            with self.subTest(language=language):
                messages = [(common, 0.56), (answer, 0.55)] + [(common + ' ' + str(n), 0.1) for n in range(12)]
                self.assertEqual(self.search(question, messages, ON)[0], 1)

    def test_a_close_answer_in_another_language_is_not_buried_under_common_words(self):
        # by places in the two lists, what is in both goes first, however far: here a dozen weak matches on one word
        messages = [('Brightwater ziet ons liever donderdag', 0.62)] + [(f'The meeting notes are ready {n}', 0.41) for n in range(12)]
        question = 'When is the meeting moved?'
        self.assertEqual(self.search(question, messages, ON)[0], 0)
        self.assertNotEqual(self.search(question, messages, OFF)[0], 0)

    def test_only_true_turns_it_on(self):
        messages = [('Brightwater ziet ons liever donderdag', 0.62)] + [(f'The meeting notes are ready {n}', 0.41) for n in range(12)]
        before = self.search('When is the meeting moved?', messages, OFF)
        for value in (False, None, 'yes', 1):
            self.assertEqual(self.search('When is the meeting moved?', messages, {**OFF, 'closeness_ranking': value}), before)

    def test_a_word_match_that_is_not_close_stays_found_below_the_close_ones(self):
        found = self.search('Brightwater invoice', [('Brightwater invoice 12', 0.5), ('Brightwater says hello', 0.05), ('Something alike', 0.45)], ON)
        self.assertEqual((found[0], sorted(found)), (0, [0, 1, 2]))

    def test_without_search_by_meaning_the_setting_does_nothing(self):
        self.assertIsNone(embeddings.settings({'embeddings': {**ON, 'enabled': False}}))
        self.assertIsNone(embeddings.settings({'embeddings': {'closeness_ranking': True}}))

    def test_words_as_the_keyword_index_has_them(self):
        self.assertEqual(embeddings.plain_words('Hélios, MÜLLERHOF a 2026'), {'helios', 'mullerhof', '2026'})
        self.assertEqual(embeddings.plain_words('会議録'), {'会議', '議録'})

    def test_a_very_long_message_is_read_up_to_a_limit(self):
        self.assertEqual(self.search('Brightwater', [('x ' * embeddings.WORDS_READ + 'Brightwater', 0.5), ('Brightwater', 0.5)], ON), [1, 0])


if __name__ == '__main__':
    unittest.main()
