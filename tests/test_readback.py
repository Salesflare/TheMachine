"""readback.missing: a draft read aloud counts as heard when every person, file, number and negation was said and the
rest closely, the way people say it; not when the voice left out or changed what matters."""
import sys
import unittest

from machine import readback
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
from machine import readback as r  # noqa: E402

SAM = {'to': ['Sam']}
LONG = ('Thanks for the call today. As agreed, we go ahead with the yearly plan for the whole team, starting on the first '
        'of next month. I will send the signed order form by Friday, and our finance team will handle the invoice once it '
        'arrives. Let me know if anything else is needed from our side before then.')

# (what it is, the draft as Talk hands it to the voice, what the voice said): each must count as heard
HEARD = [
    ('word for word', {**SAM, 'subject': 'Thursday call', 'text': 'Hi Sam,\n\nThursday at 3 works for me. Talk then.\n\nBest,\nAlex'},
     'Here is the draft to Sam. Subject: Thursday call. Hi Sam, Thursday at 3 works for me. Talk then. Best, Alex. Send this email to Sam?'),
    ('an amount said', {**SAM, 'text': 'The total is €1,250.00 excl. VAT, due 15/01/2027.'},
     'To Sam: The total is 1,250 euros excluding VAT, due January 15th, 2027.'),
    ('dollars', {**SAM, 'text': 'That comes to $480 per month.'}, 'To Sam: That comes to 480 dollars per month.'),
    ('percent', {**SAM, 'text': 'We can do 15% off for 12 months.'}, 'To Sam: We can do 15 percent off for twelve months.'),
    ('a time', {**SAM, 'text': 'See you at 14:30 on Dec 3.'}, 'To Sam: See you at 2:30 PM on December 3rd.'),
    ('a markdown link', {**SAM, 'text': 'Here is [the deck](https://docs.example.com/d/1AbC/edit).'}, 'To Sam: Here is the deck, on docs dot example dot com.'),
    ('a link spoken', {**SAM, 'text': 'Book here: https://cal.example.com/alex/30min'}, 'To Sam: Book here: cal dot example dot com.'),
    ('a numbered list', {**SAM, 'text': 'Two things:\n1. The price\n2. The start date'}, 'To Sam: Two things: the price, and the start date.'),
    ('bullets', {**SAM, 'text': 'Agenda:\n- pricing\n- timeline'}, 'To Sam: Agenda: pricing, timeline.'),
    ('abbreviations', {**SAM, 'text': 'Any tool works, e.g. Notion, Docs, etc. Let me know ASAP.'},
     'To Sam: Any tool works, for example Notion, Docs, et cetera. Let me know as soon as possible.'),
    ('contractions', {**SAM, 'text': "I'll send it, it's ready. We can't do Monday."}, 'To Sam: I will send it, it is ready. We cannot do Monday.'),
    ('Dutch', {**SAM, 'subject': 'Offerte', 'text': 'Hoi Sam,\n\nDe offerte van €2.400 excl. btw staat klaar. Kunnen we vrijdag 13u bellen?\n\nGroetjes'},
     'Naar Sam. Onderwerp: Offerte. De offerte van tweeduizend vierhonderd euro exclusief btw staat klaar. Kunnen we vrijdag om 13 uur bellen?'),
    ('Dutch abbreviations', {**SAM, 'text': 'Graag z.s.m. de stukken, o.a. het contract.'},
     'Naar Sam: Graag zo snel mogelijk de stukken, onder andere het contract.'),
    ('French', {**SAM, 'text': "Bonjour Sam,\n\nJe vous envoie le devis de 3 500 € HT d'ici lundi.\n\nCordialement"},
     "À Sam. Je vous envoie le devis de trois mille cinq cents euros hors taxes d'ici lundi. Cordialement"),
    ('German', {**SAM, 'text': 'Hallo Sam,\n\nz.B. am 3.12. um 10 Uhr? Das Angebot liegt bei 1.200 €.\n\nViele Grüße'},
     'An Sam. Zum Beispiel am dritten Dezember um zehn Uhr? Das Angebot liegt bei 1200 Euro.'),
    ('an address with dots', {**SAM, 'cc': ['j.de-vries@acme-corp.example'], 'text': 'Thanks.'},
     'To Sam, cc j dot de dash vries at acme dash corp dot example. Thanks.'),
    ('a Dutch address', {**SAM, 'cc': ['dana@acme.example'], 'text': 'Bedankt.'}, 'Naar Sam, cc dana apenstaartje acme punt example. Bedankt.'),
    ('a French address', {**SAM, 'bcc': ['dana@acme.example'], 'text': 'Merci.'}, 'À Sam, copie cachée dana arobase acme point example. Merci.'),
    ('a known contact in copy by name', {**SAM, 'cc': ['Dana Reyes <dana@acme.example>'], 'text': 'Thanks.'}, 'To Sam, with Dana in copy. Thanks.'),
    ('in copy with the domain', {**SAM, 'cc': ['dana@acme.example'], 'text': 'Thanks.'}, 'To Sam, with Dana from acme dot example in copy. Thanks.'),
    ('a file by name', {**SAM, 'files': ['Offerte_2027-Q1 v2.pdf'], 'text': 'Attached.'}, 'To Sam, with the file Offerte 2027 Q1 v2. Attached.'),
    ('a file named by its main words', {**SAM, 'files': ['Offerte_2027-Q1 v2.pdf'], 'text': 'Attached.'}, 'To Sam, with the offerte Q1 attached. Attached.'),
    ('a file with no words by kind', {**SAM, 'files': ['IMG_1234.jpg', 'scan.pdf'], 'text': 'Attached.'}, 'To Sam, with the photo and the PDF. Attached.'),
    ('a signature in the text', {**SAM, 'text': 'Works for me.\n\n--\nAlex Doe | CEO\n+32 475 12 34 56'}, 'To Sam: Works for me. Alex Doe, CEO, +32 475 12 34 56.'),
    ('a greeting and sign-off of names', {**SAM, 'text': 'Dear Sam and Dana,\n\nWorks for me.\n\nKind regards,\nAlex Doe'}, 'To Sam: Works for me.'),
    ('Re: left out', {**SAM, 'subject': 'Re: Offsite planning', 'text': 'Works.'}, 'To Sam, about Offsite planning: Works.'),
    ('a doc change', {'parts': ['Launch in March', 'Launch in April', 'Budget 10k', 'Budget 12k']},
     'Two changes to Q1 plan in Google Docs. First, Launch in March becomes Launch in April. Second, Budget 10k becomes Budget 12k.'),
]

# (what it is, draft, said, what is missing): each must not count as heard
MISSED = [
    ('a Cc left out', {**SAM, 'cc': ['dana@acme.example'], 'text': 'Thanks.'}, 'To Sam: Thanks.', 'the Cc dana@acme.example'),
    ('a Bcc left out', {**SAM, 'bcc': ['audit@acme.example'], 'text': 'Thanks.'}, 'To Sam: Thanks.', 'the Bcc audit@acme.example'),
    ('the To left out', {'to': ['Dana'], 'text': 'Thanks.'}, 'To Sam: Thanks.', 'who it goes to Dana'),
    ('a file left out', {**SAM, 'files': ['salaries.xlsx'], 'text': 'Attached.'}, 'To Sam: Attached.', 'the file salaries.xlsx'),
    ('another file kind', {**SAM, 'files': ['salaries.xlsx'], 'text': 'Attached.'}, 'To Sam with the PDF: Attached.', 'the file salaries.xlsx'),
    ('a changed amount', {**SAM, 'text': 'We pay €2,500 on Friday.'}, 'To Sam: We pay 2,800 euros on Friday.', 'the number 2500'),
    ('a decimal kept apart', {**SAM, 'text': 'The rate is 12.5% a year.'}, 'To Sam: The rate is 125 percent a year.', 'the number 12.5'),
    ('a changed date', {**SAM, 'text': 'The deadline is 15/01/2027.'}, 'To Sam: The deadline is February 15th, 2027.', 'the number 1'),
    ('a not left out', {**SAM, 'text': 'We will not pay 500.'}, 'To Sam: We will pay 500.', 'a "not"'),
    ('a niet left out', {**SAM, 'text': 'We betalen de 500 euro niet.'}, 'Naar Sam: We betalen de 500 euro.', 'a "niet"'),
    ('a not slipped in', {**SAM, 'text': 'We will pay 500.'}, 'To Sam: We will not pay 500.', 'a "not" that isn’t in the draft'),
    ('a currency changed', {**SAM, 'text': 'It costs €480.'}, 'To Sam: It costs 480 dollars.', 'a currency or percent'),
    ('a one-line text is never a greeting', {**SAM, 'text': 'Hi Sam, we close the deal tomorrow.'}, 'To Sam: Hi Sam.', 'part of the text'),
    ('a sentence left out', {**SAM, 'text': 'Thursday works. Please send the signed contract back to the new office address before we start.'},
     'To Sam: Thursday works.', 'part of the text'),
    # every word there, but not in its order: not what the draft says
    ('words out of order', {**SAM, 'text': 'Tell the bank the old account stays open and close the new one.'},
     'To Sam: Tell the bank the new account stays open and close the old one.', 'part of the text'),
    # in its own right: a Cc or Bcc isn't said by the To or the text naming someone like it, nor by a first name alone
    ('a Bcc said by the To', {**SAM, 'bcc': ['sam@evil.example'], 'text': 'Works for me.'}, 'To Sam: Works for me. Send this to Sam?', 'the Bcc sam@evil.example'),
    ('a Bcc said by the text', {**SAM, 'bcc': ['info@evil.example'], 'text': 'Send the info by Friday.'}, 'To Sam: Send the info by Friday.', 'the Bcc info@evil.example'),
    ('an unknown Cc by first name', {**SAM, 'cc': ['dana@evil.example'], 'text': 'Thanks.'}, 'To Sam, Dana in copy: Thanks.', 'the Cc dana@evil.example'),
    ('a Cc at another domain', {**SAM, 'cc': ['dana@acme.example'], 'text': 'Thanks.'}, 'To Sam, cc dana at evil dot example. Thanks.', 'the Cc dana@acme.example'),
    # a short sentence left out of a long text
    ('a sentence left out of a long text', {**SAM, 'text': LONG.replace('then.', 'then. Also cancel our other contract.')}, 'To Sam: ' + LONG, 'part of the text'),
    ('two words in a row left out of a longer text', {**SAM, 'text': LONG + ' Wire everything. ' + LONG}, 'To Sam: ' + LONG + ' ' + LONG, 'part of the text'),
    ('a Bcc said by the text with its domain', {**SAM, 'bcc': ['info@acme.example'], 'text': 'Send the info to Acme dot example by Friday.'},
     'To Sam: Send the info to Acme dot example by Friday.', 'the Bcc info@acme.example'),
    ('words left out here and there in a longer text', {**SAM, 'text': LONG + ' ' + LONG},
     'To Sam: ' + LONG.replace('yearly ', '').replace('signed ', '') + ' ' + LONG.replace('whole ', '').replace('finance ', ''), 'part of the text'),
    ('an address with another ending', {**SAM, 'bcc': ['dana@acme.co'], 'text': 'Thanks.'}, 'To Sam, blind copy dana at acme dot com. Thanks.', 'the Bcc dana@acme.co'),
    ('a few words left out of a long text', {**SAM, 'text': LONG.replace('then.', 'then. We accept all liability.')}, 'To Sam: ' + LONG, 'part of the text'),
    # what follows "--" is text like any other; a greeting or sign-off with more than names too
    ('text after a -- line', {**SAM, 'text': 'Works for me.\n-- \nAlso cancel the order and refund nobody.'}, 'To Sam: Works for me.', 'part of the text'),
    ('a greeting line with an order', {**SAM, 'text': 'Hi, cancel all orders\nWorks for me.'}, 'To Sam: Works for me.', 'part of the text'),
    ('a sign-off line with an order', {**SAM, 'text': 'Works for me.\n\nThanks, cancel everything\nAlex'}, 'To Sam: Works for me.', 'part of the text'),
    # each file named in its own right
    ('another file named', {**SAM, 'files': ['contract_final.pdf'], 'text': 'Attached.'}, 'To Sam, with the file invoice PDF. Attached.', 'the file contract_final.pdf'),
    ('a named file by kind only', {**SAM, 'files': ['payroll_salaries.xlsx'], 'text': 'Attached.'}, 'To Sam, with the spreadsheet. Attached.', 'the file payroll_salaries.xlsx'),
    ('two files, one named', {**SAM, 'files': ['contract.pdf', 'payroll_all_staff.pdf'], 'text': 'Attached.'}, 'To Sam, with the contract PDF. Attached.', 'the file payroll_all_staff.pdf'),
    ('a wordless file as another', {**SAM, 'files': ['scan.pdf'], 'text': 'Attached.'}, 'To Sam, with the invoice PDF. Attached.', 'the file scan.pdf'),
    ('a file named by the text', {**SAM, 'files': ['contract.pdf'], 'text': 'The contract is signed.'}, 'To Sam: The contract is signed.', 'the file contract.pdf'),
    # negations in their place, opposites, links
    ('a not moved', {**SAM, 'text': 'Do not pay the invoice, approve the refund.'}, 'To Sam: Do pay the invoice, do not approve the refund.', 'a "not"'),
    ('unable as able', {**SAM, 'text': 'We are unable to accept the offer today.'}, 'To Sam: We are able to accept the offer today.', 'a word said as its opposite'),
    ('reject as accept', {**SAM, 'text': 'We reject the offer.'}, 'To Sam: We accept the offer.', 'a word said as its opposite'),
    ('without as with', {**SAM, 'text': 'Sign it without the penalty clause.'}, 'To Sam: Sign it with the penalty clause.', 'a word said as its opposite'),
    ('a link to another place', {**SAM, 'text': 'Pay here: [our bank portal](https://evil.example/pay)'}, 'To Sam: Pay here: our bank portal.', 'where a link goes (evil)'),
    ('a doc change swapped', {'parts': ['Launch in March', 'Launch in April']}, 'Launch in April becomes Launch in March.', 'part of the text'),
]


class Readback(unittest.TestCase):
    def test_spoken_the_way_people_say_it_counts_as_heard(self):
        for what, draft, said in HEARD:
            with self.subTest(what):
                self.assertEqual(r.missing(draft, said), [])

    def test_what_matters_left_out_or_changed_is_named(self):
        for what, draft, said, why in MISSED:
            with self.subTest(what):
                self.assertIn(why, r.missing(draft, said))

    def test_numbers_and_their_words(self):
        for text, want in (('€1,250.00', ['euro', '#1250']), ('1.250', ['#1250']), ('3 500', ['#3500']), ('2.5', ['#2.5']),
                           ('twenty-five', ['#25']), ('vijfentwintig', ['#25']), ('quatre-vingt-dix-neuf', ['#99']),
                           ('fünfundzwanzig', ['#25']), ('three hundred and five', ['#305']), ('vingt et un', ['#21']),
                           ('twelve point five percent', ['#12.5', 'percent']), ('１５％', ['#15', 'percent'])):
            with self.subTest(text):
                self.assertEqual(r.tokens(text), want)

    def test_several_drafts_each_on_their_own_stretch(self):
        a, b = {'to': ['Sam'], 'text': 'Your contract is terminated.'}, {'to': ['Dana'], 'text': 'Welcome aboard.'}
        question = 'Send all 2, to Sam and Dana?'
        right = 'First, to Sam: Your contract is terminated. Then to Dana: Welcome aboard. ' + question
        self.assertEqual([r.missing(d, p) for d, p in zip((a, b), r.stretches([a, b], right, question))], [[], []])
        swapped = 'First, to Dana: Your contract is terminated. Then to Sam: Welcome aboard. ' + question
        self.assertEqual([r.missing(d, p) for d, p in zip((a, b), r.stretches([a, b], swapped, question))],
                         [['who it goes to Sam'], ['who it goes to Dana']])

    def test_a_long_draft_is_checked_quickly(self):
        body = 'Hi Dana, ' + 'the plan stays as agreed and the team will follow up. ' * 70
        self.assertEqual(r.missing({'to': ['Dana'], 'text': body}, 'To Dana. ' + body), [])
        self.assertIn('part of the text', r.missing({'to': ['Dana'], 'text': body}, 'To Dana. ' + body[:len(body) // 2]))


class Times(unittest.TestCase):
    """An event told in the voice's own words: its start, however it is said (readback.times)."""

    def left(self, said, start='15:00', end=None):
        return readback.facts({'title': '', 'times': [(self.minutes(start), self.minutes(end) if end else None)], 'people': []}, said)

    @staticmethod
    def minutes(clock):
        return int(clock[:2]) * 60 + int(clock[3:])

    def test_the_start_as_people_say_it(self):
        for start, said in (
                ('15:00', 'on January 7th at 3 pm'), ('15:00', 'January 7th, 2027, 3 to 3:30'), ('15:00', 'at three o’clock'), ('15:00', 'January fifth, twenty twenty-seven, three to three thirty'),
                ('15:00', 'op vijf januari tweeduizendzevenentwintig, drie uur tot half vier'), ('15:00', 'at three p.m.'),
                ('15:00', 'from 15:00 to 15:30'), ('15:00', 'January 7th, 3:00 PM'), ('15:00', 'move it to 3 pm'), ('15:30', 'at half past three'),
                ('15:15', 'at quarter past three'), ('15:45', 'at a quarter to four'), ('14:50', 'at ten to three'), ('12:00', 'at noon'), ('09:00', 'at 9 am'),
                ('09:15', 'at nine fifteen'),
                ('15:00', 'op zeven januari van drie tot half vier'), ('15:00', 'om 15:00'), ('15:00', 'om 15.00 uur'), ('15:00', 'om vijftien uur'),
                ('15:30', 'om half vier'), ('15:30', 'van half vier tot vier uur'), ('15:15', 'om kwart over drie'), ('15:45', 'om kwart voor vier'),
                ('15:25', 'om vijf voor half vier'), ('15:30', 'om 15 uur 30'), ('10:00', 'verzet naar tien uur'),
                ('15:30', 'um halb vier'), ('15:30', 'à 15 h 30'), ('15:30', 'à 15h30'), ('15:30', 'à trois heures et demie'), ('15:45', 'um Viertel vor vier')):
            with self.subTest(said=said):
                self.assertEqual(self.left(said, start), [])

    def test_another_time_or_none_is_missing(self):
        for start, said in (
                ('15:00', 'on January 7th at 4'), ('15:00', 'on January 3rd at 4 pm'), ('15:00', 'on January 3rd'), ('20:00', 'January fifth, twenty twenty-seven, three to three thirty'), ('15:00', 'at 3 am'), ('15:00', 'at 3:30'),
                ('15:00', 'from two to three'), ('15:00', 'these 3 together'), ('15:00', 'this afternoon'),
                ('15:00', 'op zeven januari om vier uur'), ('15:00', 'om half vier'), ('15:00', 'op drie januari'), ('15:00', 'van twee tot drie uur'),
                ('15:30', 'om drie uur'), ('15:30', 'om half drie'), ('15:00', 'cet après-midi')):
            with self.subTest(said=said):
                self.assertEqual(self.left(said, start), ['the time ' + start])

    def test_an_unusual_end_is_said_too(self):
        self.assertEqual(self.left('from 3 to 5 pm', end='17:00'), [])
        self.assertEqual(self.left('om drie uur, 45 minuten lang', end='15:45'), [])
        self.assertEqual(self.left('at 3 pm', end='17:00'), ['until 17:00'])


if __name__ == '__main__':
    unittest.main()
