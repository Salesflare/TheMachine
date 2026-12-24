"""The values a message gives (machine/said_values.py): compared by what they are, not how they are written."""
import datetime as dt
import unittest

from machine.said_values import lacks

DAY = dt.date(2026, 11, 18)


class SaidValues(unittest.TestCase):
    def same(self, message, todo):
        with self.subTest(message=message, todo=todo):
            self.assertEqual(lacks(message, [todo], DAY), [])

    def new(self, message, todo, *values):
        with self.subTest(message=message, todo=todo):
            self.assertEqual(lacks(message, [todo], DAY), sorted(values))

    def test_one_value_written_in_two_ways(self):
        for message, todo in (('See you at 3 pm', 'Meet at 15:00'), ('Om 15.00 uur dan', 'Meet at 3 pm'), ('Rendez-vous à 15h30', 'Meet at 3:30 p.m.'), ('Um 15 Uhr', 'At 3 pm'),
                              ('下午3点见', 'At 15:00, 3 people'), ('Das macht 1.200 €', 'Pay €1,200'), ('Il totale è € 1.200,00', 'Pay 1,200 EUR'), ('EUR1200 please', 'Pay € 1 200'),
                              ("CHF 1'840.–", 'Pay CHF 1840'), ('$36k then', 'Insured for $36,000'), ('Vor dem 25. November', 'By November 25'), ('avant le 25/11', 'By 25 November'),
                              ('до 25 ноября', 'By 2026-11-25'), ('11月25日まで', 'By November 25'), ('przed 25 listopada', 'By November 25'), ('٢٥ كرسي', '25 chairs'), ('２５席', '25 seats'),
                              ('Twee of 2', 'Bring two chairs'), ('le 1er décembre', 'December 1')):
            self.same(message, todo)

    def test_what_the_to_do_lacks(self):
        self.new('Dan wordt het 1.610 euro in plaats van 1.480. Vóór 29 november ja', 'Offerte van 1.480 euro', '1610', '29/11')
        self.new('Now at 4 pm', 'Meet at 15:00', '16:00')
        self.new('Now at 16:30', 'Meet at 16:00', '16:30')
        self.new('Lieber am 25. Dezember', 'Am 25. November', '25/12')
        self.new('grafik na 25 listopada', 'Grafik od 24 grudnia do 6 stycznia', '25')
        self.new('Somos 38, no 34', 'Menú para 34 personas', '38')
        self.new('It is $1,250.50 now', 'Pay $1,250', '1250.5')

    def test_what_is_no_value(self):
        for message in ('Any news?', 'Call me on +32 470 12 34 56 or 0470/12.34.56', 'https://example.com/a/4821?x=77', 'mail bob77@example.com', 'Account ES12 0000B, box B12, order GL5073',
                        '1. First\n2. Second', 'Back in 2027', 'You may march on', 'Regards\n-- \nSam, 14 Main Street', 'half 3', 'Reference 90817263', 'It is the second time, one of two'):
            self.new(message, 'Send the form')


if __name__ == '__main__':
    unittest.main()
