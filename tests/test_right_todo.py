"""An ask goes on the to-do of who asked it (Store.suggest, machine/store/whose_matter.py): a review that puts it on
someone else's open to-do is asked first, as that would rewrite it and lose one of the two. Made-up names, no live calls."""
import json
import tempfile
import unittest
from pathlib import Path

import machine.main as main

OTHER = 'about someone else'


class RightTodo(unittest.TestCase):
    def setUp(self):
        folder = tempfile.TemporaryDirectory()
        self.addCleanup(folder.cleanup)
        self.store = main.Store(Path(folder.name) / 'events.sqlite')
        self.store.config = {'accounts': [{'id': 'work', 'service': 'gmail', 'email': 'robin@valejoinery.example'}]}  # the owner's own address is no shared person
        self.ida = self.mail('a', 'Ida Holm <ida@holmbakery.example>', 'Can you send me the price of the oven?')
        self.card = self.suggest('holm:price', [self.ida], title='Send Ida the price of the oven')['id']

    def mail(self, key, sender, body, thread=None):
        self.store.commit_page('work', {}, [{'account_id': 'work', 'source_id': key, 'kind': 'gmail.message', 'occurred_at': main.now(), 'title': 'A question', 'body': body,
                                             'metadata': {'from': sender, 'to': 'robin@valejoinery.example', 'thread_id': thread or key}, 'deleted': False}])
        with self.store.connect() as db:
            return db.execute('SELECT max(id) FROM events').fetchone()[0]

    def suggest(self, key, ids, title='Send Tom the price of the oven', **more):
        return self.store.suggest(key, title, 'They ask for it before Friday.', ids, **{'match': True, **more})

    def cards(self):
        with self.store.connect() as db:
            return {r['id']: (r['title'], json.loads(r['event_ids'])) for r in db.execute('SELECT * FROM suggestions')}

    def test_another_customers_ask_does_not_take_a_to_dos_place(self):
        tom = self.mail('b', 'Tom Reed <tom@reedmills.example>', 'Can you send me the price of the oven?')
        for key, more in (('reed:price', {'card_id': self.card}), ('holm:price', {})):  # by the card's id, or by its key
            with self.subTest(key=key), self.assertRaisesRegex(ValueError, OTHER):
                self.suggest(key, [tom], **more)
        self.assertEqual(self.cards(), {self.card: ('Send Ida the price of the oven', [self.ida])})
        new = self.suggest('reed:price', [tom], separate=True)['id']
        self.assertEqual(self.cards()[new][1], [tom])
        self.assertEqual(len(self.cards()), 2)

    def test_the_reviews_second_word_counts(self):
        tom = self.mail('b', 'Tom Reed <tom@reedmills.example>', 'The oven is settled between us.')
        self.assertTrue(self.suggest('holm:price', [tom], card_id=self.card, same_matter=True)['updated'])

    def test_who_asked_it_or_their_colleague_updates_it_at_once(self):
        for n, (sender, thread) in enumerate((('Ida Holm <ida@holmbakery.example>', None), ('Per Lund <per@holmbakery.example>', None), ('Ann Oak <ann@oak.example>', 'a'))):
            with self.subTest(sender=sender):
                again = self.mail(f'c{n}', sender, 'And the price of the second oven, please.', thread)
                self.assertTrue(self.suggest('holm:price', [again], title=f'Send Ida two prices ({n})', card_id=self.card)['updated'])

    def test_other_callers_are_not_asked(self):
        tom = self.mail('b', 'Tom Reed <tom@reedmills.example>', 'Can you send me the price of the oven?')
        self.assertTrue(self.suggest('holm:price', [tom], match=False)['duplicate'])


if __name__ == '__main__':
    unittest.main()
