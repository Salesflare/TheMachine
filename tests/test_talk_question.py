"""A step's question in Talk: its facts are known in every way they can be said, and nothing else is (machine/talk_question.py)."""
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


def same(voice, phrase):
    """Whether these words are this fact, and nothing more."""
    return bool(re.fullmatch(phrase['said'], q.normal(voice, phrase['lang'])))


def step(lang, title='Viewing Elm Street', who=('Sam', 'Kim'), at=NEW):
    day, hours = q.parts(lang, *(dt.datetime(*x) for x in at), False, TODAY)
    first = q.sentence(lang, 'Add “{0}”, {1}', title, q.together(lang, [day, hours]))
    asked = q.asked(lang, q.together(lang, [first, q.sentence(lang, 'and invite {0}', q.listed(lang, [q.own(lang, x) for x in who]))]))
    return {**asked, 'facts': [q.fact('what', q.own(lang, title)), q.fact(('when', 0), day), q.fact(('when', 1), hours), *(q.fact(x, q.own(lang, x), True) for x in who)]}


class Moments(unittest.TestCase):
    def test_the_same_moment_as_people_say_it(self):
        for lang, at, said in (
                ('en', NEW, 'Tuesday, January fifth, twenty twenty-seven, from three to three-thirty p.m.'), ('en', NEW, 'Tuesday January 5th, 2027, three to half past three in the afternoon'),
                ('en', NEW, 'on Tuesday, the fifth of January 2027, from 15:00 to 15:30'), ('en', NEW, 'Tuesday, January fifth, two thousand twenty seven, from three p.m. to three thirty p.m.'),
                ('nl', NEW, 'Dinsdag vijf januari tweeduizend zevenentwintig, van vijftien uur tot vijftien uur dertig'), ('nl', NEW, "dinsdag 5 januari 2027 van drie uur tot half vier 's middags"),
                ('nl', NINE, "woensdag dertig december van negen uur tot kwart voor elf 's ochtends"),
                ('fr', NEW, 'mardi cinq janvier deux mille vingt-sept, de quinze heures à quinze heures trente'), ('fr', NEW, "mardi 5 janvier 2027 de trois heures à trois heures et demie de l'après-midi")):
            with self.subTest(said=said):
                self.assertTrue(same(said, when(lang, at)), when(lang, at)['text'])

    def test_another_moment_or_an_unclear_one_never_is(self):
        for lang, said in (
                ('en', 'Tuesday, January 5, 2027, from 3 to 3:30 am'), ('en', 'Tuesday, January 5, 2027, from 4 to 4:30 pm'),
                ('en', 'Tuesday, January 6, 2027, from 3 to 3:30 pm'), ('en', 'Monday, January 5, 2027, from 3 to 3:30 pm'),
                ('en', 'Tuesday, January 5, 2028, from 3 to 3:30 pm'), ('en', 'Tuesday, January 5, 2027, from 3 to 3:30 pm, or later'),
                ('nl', "dinsdag 5 januari 2027 van drie uur tot half drie 's middags"),
                ('fr', 'mardi 5 janvier 2027, de 3 h à 3 h 30 du matin'), ):
            with self.subTest(said=said):
                self.assertFalse(same(said, when(lang, NEW)))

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
                self.assertTrue(same(written, asked))
                self.assertTrue(same(spelled, asked), spelled)
                for other in others:
                    self.assertFalse(same(other, asked), other)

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

    def test_each_fact_is_known_in_its_question_and_no_other(self):
        for lang in q.CODES:
            asked = step(lang)
            self.assertTrue(all(q.told(f, asked['text'], lang) for f in asked['facts']), asked['text'])
            for other, missing in ((step(lang, who=('Tim', 'Kim')), ['Sam']), (step(lang, who=('Sam',)), ['Kim']), (step(lang, title='Viewing Oak Lane'), ['what']), (step(lang, at=NINE), [('when', 0), ('when', 1)])):
                self.assertEqual([f['key'] for f in asked['facts'] if not q.told(f, other['text'], lang)], missing, other['text'])

    def test_its_start_is_known_wherever_it_breaks_off(self):
        for lang in q.CODES:
            asked = step(lang)
            words = list(asked['text']) if lang in q.UNSPACED else re.findall(r'\S+\s*', asked['text'])
            for n in range(6 if lang in q.UNSPACED else 4, len(words) + 1):
                self.assertTrue(q.begun(''.join(words[:n]), asked), (lang, ''.join(words[:n])))
            for other in (step(lang, who=('Tim', 'Kim')), step(lang, title='Viewing Oak Lane'), step(lang, at=NINE)):
                self.assertFalse(q.begun(other['text'], asked), other['text'])
            self.assertFalse(q.begun(asked['text'] + ' Kim', asked), lang)
            self.assertFalse(q.begun('', asked))
        for said in ('Shall I add Viewing Elm Street, Tuesday January fifth, from three to half past three', 'Shall I add viewing Elm Street on Tuesday, January 5, from 3 to 3:30 p.m., and invite Sam and Kim?'):
            self.assertTrue(q.begun(said, step('en')), said)

    def test_near_days_have_their_own_word(self):
        for lang, (today, tomorrow) in q.NEAR.items():
            self.assertEqual([q.day(lang, TODAY + dt.timedelta(n), TODAY).text for n in (0, 1)], [today, tomorrow])
            self.assertFalse(q.told(q.fact('d', q.day(lang, TODAY, TODAY)), tomorrow, lang))
        soon, later = q.day('en', dt.date(2026, 12, 29), TODAY), q.day('en', dt.date(2027, 1, 5), TODAY)
        self.assertTrue(q.told(q.fact('d', soon), 'on Tuesday then', 'en'))
        self.assertFalse(q.told(q.fact('d', later), 'on Tuesday then', 'en'))   # which one?

    def test_a_time_by_day_needs_no_half_of_it(self):
        at = lambda a, b: q.hours('en', dt.datetime(2027, 1, 5, a), dt.datetime(2027, 1, 5, b))  # noqa: E731
        self.assertEqual([at(11, 13).text, at(15, 16).text, at(20, 22).text, at(6, 7).text], ['from 11 to 1', 'from 3 to 4', 'from 8 to 10 pm', 'from 6 to 7 am'])
        self.assertTrue(q.told(q.fact('h', at(11, 13)), 'from eleven until one', 'en'))
        for a, b, said in ((6, 7, 'from 6 to 7'), (11, 13, 'from 11 to 2'), (15, 16, 'from 3 to 4 am'), (11, 13, 'from 11 to 1:30'), (11, 13, 'from quarter past 11 to 1')):
            self.assertFalse(q.told(q.fact(('when', 1), at(a, b)), said, 'en'), said)

    def test_several_steps_with_or_without_the_last_and(self):
        for lang in q.CODES:
            asked = q.asked(lang, q.steps(lang, [q.own(lang, x) for x in ('Elm Street', 'Oak Lane', 'Mill Road')]))
            self.assertTrue(same(asked['text'], asked), asked['text'])
            swapped = q.asked(lang, q.steps(lang, [q.own(lang, x) for x in ('Oak Lane', 'Elm Street', 'Mill Road')]))
            self.assertFalse(same(swapped['text'], asked))
        nl = q.asked('nl', q.steps('nl', [q.own('nl', x) for x in ('Een', 'Twee')]))
        self.assertTrue(same('Zal ik een; twee?', nl))

    def test_the_year_is_said_when_it_could_be_another(self):
        near, far = (q.asked('en', q.day('en', x, TODAY)) for x in (dt.date(2027, 1, 5), dt.date(2028, 1, 5)))
        self.assertEqual((near['text'], far['text']), ('Shall I tuesday, January 5?', 'Shall I wednesday, January 5, 2028?'))
        self.assertTrue(same('Shall I Tuesday, January 5, 2027?', near))
        self.assertFalse(same('Shall I Wednesday, January 5?', far))

    def test_names_that_sound_alike_are_not_the_same(self):
        for name, heard in (('Marina', 'Martina'), ('Jansen', 'Janssen'), ('Kim', 'Tim'), ('Sergei', 'Sergej')):
            self.assertFalse(q.told(q.fact('x', q.own('en', heard), True), step('en', who=(name,))['text'], 'en'), name)

    def test_a_guest_in_the_title_is_not_named_as_one(self):
        asked = step('en', title='Dinner with Sam')
        self.assertEqual([f['key'] for f in q.heard('Shall I add Dinner with Sam, Tuesday January 5, from 3 to 3:30, and invite Kim?', asked)], ['what', ('when', 0), ('when', 1), 'Kim'])
        soon = q.fact(('when', 0), q.day('en', dt.date(2026, 12, 29), TODAY))
        self.assertEqual([q.told(soon, x, 'en') for x in ('Tuesday from 3 to 4', 'Tuesday, January 12', 'next Tuesday')], [True, False, False])
        self.assertTrue(q.told(soon, 'The call goes to Tuesday, from 3 to 4', 'en'))

    def test_numbers_amounts_and_addresses(self):
        for lang, title, said in (('en', 'Dinner, €50 each', 'Dinner fifty euros each'), ('en', 'Budget 1,250', 'budget 1250'), ('nl', 'Etentje € 25', 'etentje vijfentwintig euro'),
                                  ('en', 'Growth 15%', 'growth fifteen percent'), ('en', 'ENG-42', 'E N G forty-two')):
            asked = as_said(lang, title)
            self.assertTrue(same(said, asked), said)
        self.assertFalse(same('Dinner fifteen euros each', as_said('en', 'Dinner, €50 each')))
        self.assertFalse(same('Dinner fifty dollars each', as_said('en', 'Dinner, €50 each')))
        for lang in q.CODES:
            for title in ('Samples at -5 °C', 'Samples at −5 °C'):
                self.assertTrue(same(title, as_said(lang, title)), (lang, title))
                self.assertFalse(same('Samples at 5 °C', as_said(lang, title)), (lang, title))
            self.assertTrue(same('Samples 5-7', as_said(lang, 'Samples 5-7')), lang)
        for lang in q.CODES:   # the sign counts; without real rounds an amount has one way too
            for heard in ('Dinner 50', 'Dinner $50', 'Dinner £50', 'Dinner €15'):
                self.assertFalse(same(heard, as_said(lang, 'Dinner €50')), (lang, heard))
            self.assertTrue(same('Dinner €50', as_said(lang, 'Dinner €50')))
            self.assertEqual(same('Dinner 50 euro', as_said(lang, 'Dinner €50')), lang not in q.PLAIN)
            self.assertFalse(same('Dinner 50', as_said(lang, 'Dinner ¥50')))
        mail = as_said('nl', 'sam@example.co.uk')
        self.assertTrue(same('sam apenstaartje example punt co punt uk', mail))
        self.assertTrue(same('sam at example punt co punt uk', mail))
        self.assertTrue(same('sam@example .co.uk', mail))
        self.assertTrue(same('sam apenstaart example punt co punt uk', mail))
        self.assertFalse(same('sam@example .co.nl', mail))
        self.assertFalse(same('kim apenstaartje example punt co punt uk', mail))

    def test_every_character_of_an_address_counts(self):
        mail = as_said('en', 'sam+sales.b-c_09@example.com')
        for said in ('sam+sales.b-c_09@example.com', 'Sam plus sales dot b dash c underscore zero nine at example dot com', 'sam plus sales.b-c_09@example.com'):
            self.assertTrue(same(said, mail), said)
        for other in ('sam-sales.b-c_09@example.com', 'samsales.b-c_09@example.com', 'sam sales.b-c_09@example.com', 'sam+sales b-c_09@example.com', 'sam+sales.bc_09@example.com',
                      'sam+sales.b-c09@example.com', 'sam+sales.b-c_9@example.com', 'sam+sales.b_c_09@example.com', 'sam+sales.b-c_09@example.co'):
            self.assertFalse(same(other, mail), other)
        for one, other in (('r1st@example.com', 'r1@example.com'), ('eur@example.com', 'euro@example.com'), ('j.smith@example.com', 'jsmith@example.com'), ('j.smith@example.com', 'j-smith@example.com')):
            for lang in q.CODES:
                self.assertTrue(same(one, as_said(lang, one)), (lang, one))
                self.assertFalse(same(other, as_said(lang, one)), (lang, one))
                self.assertFalse(same(one, as_said(lang, other)), (lang, one))
        self.assertTrue(same('sam streepje sales apenstaartje example punt com', as_said('nl', 'sam-sales@example.com')))
        self.assertTrue(same('sam tiret sales arobase example point com', as_said('fr', 'sam-sales@example.com')))

    def test_a_number_at_the_end_of_a_title_stays_its_own(self):
        for lang in ('ja', 'zh', 'ko'):
            one, other = (q.asked(lang, q.together(lang, [q.own(lang, title), q.day(lang, day, TODAY)])) for title, day in (('Room 1', dt.date(2027, 1, 5)), ('Room', dt.date(2027, 11, 5))))
            self.assertTrue(same(one['text'], one), one['text'])
            self.assertFalse(same(other['text'], one), other['text'])


if __name__ == '__main__':
    unittest.main()
