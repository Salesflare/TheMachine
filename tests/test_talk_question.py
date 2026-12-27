"""A step's own question in Talk: every way it can be said is known, and nothing else is (machine/talk_question.py)."""
import datetime as dt
import json
import re
import unittest
from pathlib import Path

from machine import talk_question as q

TODAY = dt.date(2026, 12, 27)
NEW, NINE = ((2027, 1, 5, 15, 0), (2027, 1, 5, 15, 30)), ((2026, 12, 30, 9, 0), (2026, 12, 30, 10, 45))


def when(lang, at):
    phrase = q.moment(lang, *(dt.datetime(*x) for x in at), False, TODAY)
    return {'text': phrase.text, 'said': phrase.said, 'lang': lang}


def as_said(lang, title):
    return {'said': q.own(lang, title).said, 'lang': lang}


def step(lang, title='Viewing Elm Street', who=('Sam', 'Kim'), at=NEW, calendar='Work'):
    first = q.sentence(lang, 'Add “{0}” to the “{1}” calendar, {2}', title, calendar, q.moment(lang, *(dt.datetime(*x) for x in at), False, TODAY))
    return q.asked(lang, q.together(lang, [first, q.sentence(lang, 'and send {0} an invitation by email', q.listed(lang, [q.own(lang, x) for x in who]))]))


class Moments(unittest.TestCase):
    def test_the_same_moment_as_people_say_it(self):
        for lang, at, said in (
                ('en', NEW, 'Tuesday, January fifth, twenty twenty-seven, from three to three-thirty p.m.'), ('en', NEW, 'Tuesday January 5th, 2027, three to half past three in the afternoon'),
                ('en', NEW, 'on Tuesday, the fifth of January 2027, from 15:00 to 15:30'), ('en', NEW, 'Tuesday, January fifth, two thousand twenty seven, from three p.m. to three thirty p.m.'),
                ('nl', NEW, 'Dinsdag vijf januari tweeduizend zevenentwintig, van vijftien uur tot vijftien uur dertig'), ('nl', NEW, "dinsdag 5 januari 2027 van drie uur tot half vier 's middags"),
                ('nl', NINE, "woensdag dertig december van negen uur tot kwart voor elf 's ochtends"),
                ('fr', NEW, 'mardi cinq janvier deux mille vingt-sept, de quinze heures à quinze heures trente'), ('fr', NEW, "mardi 5 janvier 2027 de trois heures à trois heures et demie de l'après-midi")):
            with self.subTest(said=said):
                self.assertTrue(q.same(said, when(lang, at)), when(lang, at)['text'])

    def test_another_moment_or_an_unclear_one_never_is(self):
        for lang, said in (
                ('en', 'Tuesday, January 5, 2027, from 3 to 3:30'), ('en', 'Tuesday, January 5, 2027, from 3 to 3:30 am'), ('en', 'Tuesday, January 5, 2027, from 4 to 4:30 pm'),
                ('en', 'Tuesday, January 6, 2027, from 3 to 3:30 pm'), ('en', 'Monday, January 5, 2027, from 3 to 3:30 pm'),
                ('en', 'Tuesday, January 5, 2028, from 3 to 3:30 pm'), ('en', 'Tuesday, January 5, 2027, from 3 to 3:30 pm, or later'), ('nl', 'dinsdag 5 januari 2027 van drie tot half vier'),
                ('nl', "dinsdag 5 januari 2027 van drie uur tot half drie 's middags"),
                ('fr', 'mardi 5 janvier 2027, de 3 h à 3 h 30 du matin'), ):
            with self.subTest(said=said):
                self.assertFalse(q.same(said, when(lang, NEW)))

    def test_a_language_without_real_rounds_has_one_way_to_say_a_time(self):
        for lang, written, spelled, others in (
                ('de', 'Dienstag, 5. Januar, von 15 Uhr bis 15 Uhr 30', 'Dienstag fünf Januar von fünfzehn Uhr bis fünfzehn Uhr dreißig', ('Dienstag, 5. Januar, von drei bis halb vier nachmittags', 'Dienstag, 5. Januar, von 3 Uhr bis 3 Uhr 30')),
                ('es', 'martes 5 de enero, de 15:00 a 15:30', 'martes cinco de enero, de 15:00 a quince treinta', ('martes 5 de enero, de 3 a 3 y media de la tarde', 'martes 5 de enero, de 15:00 a 16:30')),
                ('it', 'martedì 5 gennaio, dalle ore 15:00 alle ore 15:30', 'martedì cinque gennaio, dalle ore 15:00 alle ore quindici trenta', ('martedì 5 gennaio, dalle 3 alle 3 e mezza',)),
                ('pt', 'terça-feira, 5 de janeiro, das 15:00 às 15:30', 'terça-feira, cinco de janeiro, das 15:00 às quinze trinta', ('terça-feira, 5 de janeiro, das três às três e meia da tarde',)),
                ('ru', 'вторник, 5 января, с 15:00 до 15:30', 'вторник, пять января, с 15:00 до пятнадцать тридцать', ('вторник, 5 января, с трёх до половины четвёртого дня',)),
                ('ja', '1月5日火曜日、午後3時から3時30分まで', '一月五日火曜日、午後三時から三時三十分まで', ('1月5日火曜日、午後3時から3時半まで', '1月5日火曜日、3時から3時30分まで')),
                ('zh', '1月5日星期二，下午3点到3点30分', '一月五日星期二，下午三点到三点三十分', ('1月5日星期二，下午3点到3点半', '1月5日星期二，3点到3点30分')),
                ('ko', '1월 5일 화요일, 오후 3시부터 3시 30분까지', '일월 오일 화요일 오후 세 시부터 세 시 삼십분까지', ('1월 5일 화요일, 오후 3시부터 3시 반까지',))):
            asked = when(lang, NEW)
            with self.subTest(lang=lang):
                self.assertEqual(asked['text'], written)
                self.assertTrue(q.same(written, asked))
                self.assertTrue(q.same(spelled, asked), spelled)
                for other in others:
                    self.assertFalse(q.same(other, asked), other)

    def test_no_two_times_of_a_day_are_alike(self):
        """Every way to say a time clearly is one time only, in every language."""
        for lang in q.CLOCK:
            times = [dt.time(h, m) for h in range(24) for m in (0, 5, 15, 20, 30, 35, 45, 55)]
            said = {t: q.clocks(lang, t)[2] for t in times}
            for t in times:
                text, part, _, _ = q.clocks(lang, t)
                full = q.normal(part.format(text) if part else text, lang)
                self.assertEqual([x for x in times if re.fullmatch(said[x], full)], [t], (lang, full))


    def test_no_two_moments_read_alike_in_a_plain_language(self):
        start, times = dt.datetime(2027, 1, 5), [(h, m) for h in range(24) for m in (0, 1, 5, 15, 30, 45)]
        for lang in q.PLAIN:
            said = [q.normal(q.plain_clock(lang, start.replace(hour=h, minute=m)), lang) for h, m in times]
            self.assertEqual(len(set(said)), len(times), lang)
            for h in range(23):
                spans = [q.hours(lang, start.replace(hour=h), start.replace(hour=x, minute=m)) for x, m in times if (x, m) > (h, 0)]
                self.assertEqual(len({x.said for x in spans}), len(spans), (lang, h))


class Questions(unittest.TestCase):
    def test_every_language_has_every_sentence(self):
        folder = Path(q.__file__).parent.parent / 'i18n'
        for lang, code in q.CODES.items():
            self.assertTrue(lang in q.PLAIN or lang in q.CLOCK, lang)
            catalog = json.loads((folder / (code + '.json')).read_text(encoding='utf-8'))
            for text in q.SENTENCES:
                self.assertEqual(sorted(re.findall(r'\{\d\}', text)), sorted(re.findall(r'\{\d\}', catalog[text])), (lang, text))

    def test_its_own_question_with_an_opener_and_nothing_else(self):
        for lang in q.CODES:
            asked = step(lang)
            opener = q.OPENERS[lang].split('|')[0]
            self.assertTrue(q.same(asked['text'], asked), asked['text'])
            self.assertTrue(q.same(opener + ', ' + asked['text'], asked), asked['text'])
            for other in (step(lang, who=('Tim', 'Kim')), step(lang, who=('Sam',)), step(lang, title='Viewing Oak Lane'), step(lang, at=NINE), step(lang, calendar='Home')):
                self.assertFalse(q.same(other['text'], asked), other['text'])
            for after in ('Or not', 'Kim', 'ok'):
                self.assertFalse(q.same(asked['text'] + ' ' + after, asked), after)

    def test_several_steps_with_or_without_the_last_and(self):
        for lang in q.CODES:
            asked = q.asked(lang, q.steps(lang, [q.own(lang, x) for x in ('Elm Street', 'Oak Lane', 'Mill Road')]))
            self.assertTrue(q.same(asked['text'], asked), asked['text'])
            swapped = q.asked(lang, q.steps(lang, [q.own(lang, x) for x in ('Oak Lane', 'Elm Street', 'Mill Road')]))
            self.assertFalse(q.same(swapped['text'], asked))
        nl = q.asked('nl', q.steps('nl', [q.own('nl', x) for x in ('Een', 'Twee')]))
        self.assertTrue(q.same('Zal ik een; twee?', nl))

    def test_the_year_is_said_when_it_could_be_another(self):
        near, far = (q.asked('en', q.day('en', x, TODAY)) for x in (dt.date(2027, 1, 5), dt.date(2028, 1, 5)))
        self.assertEqual((near['text'], far['text']), ('Shall I tuesday, January 5?', 'Shall I wednesday, January 5, 2028?'))
        self.assertTrue(q.same('Shall I Tuesday, January 5, 2027?', near))
        self.assertFalse(q.same('Shall I Wednesday, January 5?', far))

    def test_one_more_time_may_be_said_or_not(self):
        for lang in q.CODES:
            plain = q.asked(lang, q.sentence(lang, 'Add all {0} now', 3))
            asked = q.again(plain)
            self.assertTrue(q.same(asked['text'], asked), asked['text'])
            self.assertTrue(q.same(plain['text'], asked), plain['text'])

    def test_names_that_sound_alike_are_not_the_same(self):
        for name, heard in (('Marina', 'Martina'), ('Jansen', 'Janssen'), ('Kim', 'Tim'), ('Sergei', 'Sergej')):
            self.assertFalse(q.same(step('en', who=(name,))['text'], step('en', who=(heard,))), name)

    def test_numbers_amounts_and_addresses(self):
        for lang, title, said in (('en', 'Dinner, €50 each', 'Dinner fifty euros each'), ('en', 'Budget 1,250', 'budget 1250'), ('nl', 'Etentje € 25', 'etentje vijfentwintig euro'),
                                  ('en', 'Growth 15%', 'growth fifteen percent'), ('en', 'ENG-42', 'E N G forty-two')):
            asked = as_said(lang, title)
            self.assertTrue(q.same(said, asked), said)
        self.assertFalse(q.same('Dinner fifteen euros each', as_said('en', 'Dinner, €50 each')))
        self.assertFalse(q.same('Dinner fifty dollars each', as_said('en', 'Dinner, €50 each')))
        for lang in q.CODES:
            for title in ('Samples at -5 °C', 'Samples at −5 °C'):
                self.assertTrue(q.same(title, as_said(lang, title)), (lang, title))
                self.assertFalse(q.same('Samples at 5 °C', as_said(lang, title)), (lang, title))
            self.assertTrue(q.same('Samples 5-7', as_said(lang, 'Samples 5-7')), lang)
        for lang in q.CODES:   # the sign counts; without real rounds an amount has one way too
            for heard in ('Dinner 50', 'Dinner $50', 'Dinner £50', 'Dinner €15'):
                self.assertFalse(q.same(heard, as_said(lang, 'Dinner €50')), (lang, heard))
            self.assertTrue(q.same('Dinner €50', as_said(lang, 'Dinner €50')))
            self.assertEqual(q.same('Dinner 50 euro', as_said(lang, 'Dinner €50')), lang not in q.PLAIN)
            self.assertFalse(q.same('Dinner 50', as_said(lang, 'Dinner ¥50')))
        mail = as_said('nl', 'sam@example.co.uk')
        self.assertTrue(q.same('sam apenstaartje example punt co punt uk', mail))
        self.assertTrue(q.same('sam at example punt co punt uk', mail))
        self.assertTrue(q.same('sam@example .co.uk', mail))
        self.assertTrue(q.same('sam apenstaart example punt co punt uk', mail))
        self.assertFalse(q.same('sam@example .co.nl', mail))
        self.assertFalse(q.same('kim apenstaartje example punt co punt uk', mail))

    def test_every_character_of_an_address_counts(self):
        mail = as_said('en', 'sam+sales.b-c_09@example.com')
        for said in ('sam+sales.b-c_09@example.com', 'Sam plus sales dot b dash c underscore zero nine at example dot com', 'sam plus sales.b-c_09@example.com'):
            self.assertTrue(q.same(said, mail), said)
        for other in ('sam-sales.b-c_09@example.com', 'samsales.b-c_09@example.com', 'sam sales.b-c_09@example.com', 'sam+sales b-c_09@example.com', 'sam+sales.bc_09@example.com',
                      'sam+sales.b-c09@example.com', 'sam+sales.b-c_9@example.com', 'sam+sales.b_c_09@example.com', 'sam+sales.b-c_09@example.co'):
            self.assertFalse(q.same(other, mail), other)
        for one, other in (('r1st@example.com', 'r1@example.com'), ('eur@example.com', 'euro@example.com'), ('j.smith@example.com', 'jsmith@example.com'), ('j.smith@example.com', 'j-smith@example.com')):
            for lang in q.CODES:
                self.assertTrue(q.same(one, as_said(lang, one)), (lang, one))
                self.assertFalse(q.same(other, as_said(lang, one)), (lang, one))
                self.assertFalse(q.same(one, as_said(lang, other)), (lang, one))
        self.assertTrue(q.same('sam streepje sales apenstaartje example punt com', as_said('nl', 'sam-sales@example.com')))
        self.assertTrue(q.same('sam tiret sales arobase example point com', as_said('fr', 'sam-sales@example.com')))

    def test_a_number_at_the_end_of_a_title_stays_its_own(self):
        for lang in ('ja', 'zh', 'ko'):
            one, other = (q.asked(lang, q.together(lang, [q.own(lang, title), q.day(lang, day, TODAY)])) for title, day in (('Room 1', dt.date(2027, 1, 5)), ('Room', dt.date(2027, 11, 5))))
            self.assertTrue(q.same(one['text'], one), one['text'])
            self.assertFalse(q.same(other['text'], one), other['text'])

    def test_only_a_plain_yes_counts(self):
        every = list(q.CODES)
        for said in ('Yes.', 'Yes, please.', 'Yeah, go ahead.', 'Okay, do it.', 'Um, yes.', 'Ja.', 'Ja, doe maar.', 'Ja hoor, prima.', 'Oui.', 'Oui, vas-y.', 'D’accord.', 'Oui, s’il te plaît.', 'Yes. Yes.',
                     'Ja, bitte.', 'Sí, adelante.', 'Sì, grazie.', 'Sim, pode.', 'Да, пожалуйста.', 'はい、お願いします。', '네, 해 주세요.', '好的，可以。'):
            self.assertTrue(q.plain_yes(said, every), said)
        for said in ('Yes, and do that', 'Ja, maar.', 'Oui, mais.', 'Yes, but not Kim.', 'Yes, just', 'Yes, tomorrow.', 'Yes, send it to Kim.', 'Please.', 'Thanks.', 'Um.', 'Ja, en dan?', 'Yes, all of them.', 'Yes, add it.', '',
                     'Ja, aber.', 'Sí, pero mañana.', 'Sì, ma.', 'Sim, mas não.', 'Да, но позже.', 'はい、でも。', 'はい、明日。', '네, 그런데.', '好，但是。', '不可以。', '好不好？'):
            self.assertFalse(q.plain_yes(said, every), said)
        self.assertFalse(q.plain_yes('Sí.', ['nl']))
        self.assertTrue(q.plain_yes('Yes, add it.', ['en'], adds=True))
        for lang in q.CODES:
            for word in q.YES[lang]['yes'].split('|'):
                self.assertTrue(q.plain_yes(word, [lang]), (lang, word))
            for word in q.YES[lang]['polite'].split('|'):
                self.assertFalse(q.plain_yes(word, [lang]), (lang, word))
            every = q.YES[lang]['all'].split('|')
            self.assertFalse(q.plain_yes(q.YES[lang]['yes'].split('|')[0] + '?', [lang]), lang)
            for word in q.YES[lang]['two'].split('|'):
                self.assertEqual([q.plain_yes(word, [lang], n) for n in (1, 2, 3)], [False, True, False], (lang, word))
            for word in every:
                self.assertTrue(q.plain_yes(word.format(n=3), [lang], 3), (lang, word))
                self.assertFalse(q.plain_yes(word.format(n=3), [lang], 1), (lang, word))
        for said, count in (('Yes, all of them.', 3), ('Yes, all three.', 3), ('Ja, allebei.', 2), ('Oui, les deux.', 2)):
            self.assertTrue(q.plain_yes(said, ['nl', 'fr'], count), said)
        self.assertFalse(q.plain_yes('Yes, all four.', ['en'], 3))


if __name__ == '__main__':
    unittest.main()
