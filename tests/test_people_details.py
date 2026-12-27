"""What code keeps of the three lasting details a review gives (machine/people/details.py), and its rule in the batched review
behind the flag kept_details."""
import unittest

from machine.people import details
from machine.prompts import batch_review

ANN = 'email:ann@mail.example'


def message(text, day=10, sender=ANN, **more):
    return {'id': day, 'at': f'2026-11-{day}T09:00:00+00:00', 'sender': sender, 'title': 'Plans', 'text': text, 'bulk': False, **more}


def entry(label, text, quote):
    return {'label': label, 'text': text, 'quote': quote}


class Details(unittest.TestCase):
    def keep(self, given, said):
        kept, why = details.checked(given, said)
        self.assertIsNone(why)
        return kept

    def refused(self, given, said):
        kept, why = details.checked(given, said)
        self.assertIsNone(kept)
        return why

    def test_only_the_senders_own_words(self):
        may = entry('birthday', '3 May', 'my birthday is 3 May')
        self.assertEqual((self.keep(may, message('As my birthday is 3 May, later?'))['about'], self.keep(may, message('my birthday is 3 May'))['private']), (ANN, True))
        self.assertEqual(self.refused(may, message('See you then.')), 'quote')
        self.assertEqual(self.refused(may, message('Agreed.\n\nOn Mon, Nov 9, 2026 Bo Lind <bo@mail.example> wrote:\n> my birthday is 3 May')), 'quote')
        self.assertEqual(self.refused(may, message('my birthday is 3 May', bulk=True)), 'sender')
        self.assertEqual(self.refused(may, message('my birthday is 3 May', sender=None)), 'sender')
        self.assertEqual(self.refused(entry('birthday', 'next week', 'my birthday is next week'), message('my birthday is next week')), 'day')
        self.assertEqual(self.refused(entry('child', 'Robin', 'my son Robin is here'), message('my son Robin is here')), 'shape')

    def test_food_never_with_its_reason(self):
        said = message('I am a coeliac, so I eat no gluten.')
        kept = self.keep(entry('food', 'no gluten', 'I am a coeliac, so I eat no gluten'), said)
        self.assertNotIn('coeliac', str(kept))  # nor in the words it came from
        self.assertTrue(kept['private'])
        for text in ('no gluten (coeliac)', 'only halal', 'nut allergy', '小麦アレルギー'):
            self.assertEqual(self.refused(entry('food', text, 'I am a coeliac, so I eat no gluten'), said), 'reason')

    def test_a_newer_one_takes_its_place(self):
        old = self.keep(entry('work_days', 'not on Fridays', 'I am off on Fridays'), message('I am off on Fridays'))
        new = self.keep(entry('work_days', 'not on Mondays', 'I am off on Mondays'), message('I am off on Mondays', 20))
        fish, meat = (self.keep(entry('food', t, 'I eat no fish or meat'), message('I eat no fish or meat')) for t in ('no fish', 'no meat'))
        self.assertEqual([d['text'] for d in details.current([new, old, fish, meat, fish])], ['not on Mondays', 'no fish', 'no meat'])

    def test_the_rule_is_in_the_review_only_with_the_flag(self):
        plain = batch_review.instructions()
        self.assertNotIn('DETAILS', plain)
        self.assertNotIn('"details"', plain)
        self.assertLess(len(batch_review.instructions(True, (details.FIELD, details.RULE))) - len(plain), 300)


if __name__ == '__main__':
    unittest.main()
