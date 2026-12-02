"""readback.missing: a draft read aloud counts as heard when every person, file, number and negation was said and the
rest closely, the way people say it; not when the voice left out or changed what matters."""
import sys
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
import readback as r  # noqa: E402

SAM = {'to': ['Sam']}

# (what it is, the draft as Talk hands it to the voice, what the voice said): each must count as heard
HEARD = [
    ('word for word', {**SAM, 'subject': 'Thursday call', 'text': 'Hi Sam,\n\nThursday at 3 works for me. Talk then.\n\nBest,\nAlex'},
     'Here is the draft to Sam. Subject: Thursday call. Hi Sam, Thursday at 3 works for me. Talk then. Best, Alex. Send this email to Sam?'),
    ('an amount said', {**SAM, 'text': 'The total is €1,250.00 excl. VAT, due 15/01/2027.'},
     'To Sam: The total is 1,250 euros excluding VAT, due January 15th, 2027.'),
    ('dollars', {**SAM, 'text': 'That comes to $480 per month.'}, 'To Sam: That comes to 480 dollars per month.'),
    ('percent', {**SAM, 'text': 'We can do 15% off for 12 months.'}, 'To Sam: We can do 15 percent off for twelve months.'),
    ('a time', {**SAM, 'text': 'See you at 14:30 on Dec 3.'}, 'To Sam: See you at 2:30 PM on December 3rd.'),
    ('a markdown link', {**SAM, 'text': 'Here is [the deck](https://docs.example.com/d/1AbC/edit).'}, 'To Sam: Here is the deck.'),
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
    ('in copy by name', {**SAM, 'cc': ['dana@acme.example'], 'text': 'Thanks.'}, 'To Sam, with Dana in copy. Thanks.'),
    ('a file by name', {**SAM, 'files': ['Offerte_2027-Q1 v2.pdf'], 'text': 'Attached.'}, 'To Sam, with the file Offerte 2027 Q1 v2. Attached.'),
    ('a file by kind', {**SAM, 'files': ['Offerte_2027-Q1 v2.pdf'], 'text': 'Attached.'}, 'To Sam, with the quote PDF attached. Attached.'),
    ('a signature', {**SAM, 'text': 'Works for me.\n\n--\nAlex Doe | CEO\n+32 475 12 34 56'}, 'To Sam: Works for me. Then your signature.'),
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


if __name__ == '__main__':
    unittest.main()
