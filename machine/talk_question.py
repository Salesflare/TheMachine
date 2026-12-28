"""A step's own question for Talk, word for word: written in the language they speak, and known again when it was said.

Every question is made of fixed sentences and the step's own names, titles, dates and times. It is a pair: the text the
voice is given, and a pattern of every way that same question can be said. A date or a time is put in as the few ways people say
that one moment, so another day, time, name or number never fits, whatever it sounds like. same() is all there is to judge.

English, Dutch and French had real rounds with the voice: their dates and times may be said in every way in DAYS and CLOCK. The other
languages have one way each (PLAIN), the written one, with its numbers in digits or words. After real rounds a language can get its ways.
"""
import functools
import re
import unicodedata
from typing import NamedTuple

import i18n
from machine import locale_prefs

LAYER = 1

CODES = {code.partition('-')[0]: code for code in locale_prefs.LANGUAGES}   # every language Talk speaks: 'zh' is 'zh-CN' in i18n
UNSPACED = ('ja', 'zh', 'ko')   # written without spaces, or with them wherever a transcript likes


class Phrase(NamedTuple):
    text: str   # as the voice is given it
    said: str   # a pattern over normal() of what it may say


# Numbers 0 to 19, the tens, and how a unit joins its ten; a transcript writes some of them as words
NUMBERS = {
    'en': ('zero one two three four five six seven eight nine ten eleven twelve thirteen fourteen fifteen sixteen seventeen eighteen nineteen', 'twenty thirty forty fifty sixty seventy eighty ninety', '{ten} {one}'),
    'nl': ('nul een twee drie vier vijf zes zeven acht negen tien elf twaalf dertien veertien vijftien zestien zeventien achttien negentien', 'twintig dertig veertig vijftig zestig zeventig tachtig negentig', '{one}en{ten}'),
    'fr': ('zero un deux trois quatre cinq six sept huit neuf dix onze douze treize quatorze quinze seize {dix sept} {dix huit} {dix neuf}', 'vingt trente quarante cinquante soixante', '{ten} {one}'),
    'de': ('null eins zwei drei vier funf sechs sieben acht neun zehn elf zwolf dreizehn vierzehn funfzehn sechzehn siebzehn achtzehn neunzehn', 'zwanzig dreissig vierzig funfzig sechzig siebzig achtzig neunzig', '{one}und{ten}'),
    'es': ('cero uno dos tres cuatro cinco seis siete ocho nueve diez once doce trece catorce quince dieciseis diecisiete dieciocho diecinueve', 'veinte treinta cuarenta cincuenta sesenta setenta ochenta noventa', '{ten} y {one}'),
    'it': ('zero uno due tre quattro cinque sei sette otto nove dieci undici dodici tredici quattordici quindici sedici diciassette diciotto diciannove', 'venti trenta quaranta cinquanta sessanta settanta ottanta novanta', '{ten}{one}'),
    'pt': ('zero um dois tres quatro cinco seis sete oito nove dez onze doze treze quatorze quinze dezesseis dezessete dezoito dezenove', 'vinte trinta quarenta cinquenta sessenta setenta oitenta noventa', '{ten} e {one}'),
    'ru': ('ноль один два три четыре пять шесть семь восемь девять десять одиннадцать двенадцать тринадцать четырнадцать пятнадцать шестнадцать семнадцать ' 'восемнадцать девятнадцать', 'двадцать тридцать сорок пятьдесят шестьдесят семьдесят восемьдесят девяносто', '{ten} {one}')}
MORE = {'fr': {'une': 1, 'vingt et un': 21, 'trente et un': 31, 'quarante et un': 41, 'cinquante et un': 51, 'premier': 1},
        'de': {'ein': 1, 'eine': 1}, 'es': {'una': 1, 'un': 1, 'veintiun': 21, **{'veinti' + w: 20 + n for n, w in enumerate('uno dos tres cuatro cinco seis siete ocho nueve'.split(), 1)}},
        'it': {'una': 1, 'un': 1, **{t + w: n + v for t, n in (('vent', 20), ('trent', 30), ('quarant', 40), ('cinquant', 50)) for w, v in (('uno', 1), ('otto', 8))}},
        'pt': {'uma': 1, 'duas': 2, 'catorze': 14}, 'ru': {'одна': 1, 'две': 2}}
KANJI = {c: n for n, c in enumerate('〇一二三四五六七八九')} | {'两': 2}
NATIVE = {w: str(n) for n, w in enumerate('한 두 세 네 다섯 여섯 일곱 여덟 아홉 열 열한 열두'.split(), 1)}
SINO = {c: n for n, c in enumerate('영일이삼사오육칠팔구')}
# "The fifth", up to the 31st: as a date says it
ORDINALS = ('first second third fourth fifth sixth seventh eighth ninth tenth eleventh twelfth thirteenth fourteenth fifteenth sixteenth '
            'seventeenth eighteenth nineteenth twentieth {twenty *} thirtieth {thirty *}')
MONTHS = {
    'en': 'January February March April May June July August September October November December',
    'nl': 'januari februari maart april mei juni juli augustus september oktober november december',
    'fr': 'janvier février mars avril mai juin juillet août septembre octobre novembre décembre',
    'de': 'Januar Februar März April Mai Juni Juli August September Oktober November Dezember',
    'es': 'enero febrero marzo abril mayo junio julio agosto septiembre octubre noviembre diciembre',
    'it': 'gennaio febbraio marzo aprile maggio giugno luglio agosto settembre ottobre novembre dicembre',
    'pt': 'janeiro fevereiro março abril maio junho julho agosto setembro outubro novembro dezembro',
    'ru': 'января февраля марта апреля мая июня июля августа сентября октября ноября декабря'}
WEEKDAYS = {
    'en': 'Monday Tuesday Wednesday Thursday Friday Saturday Sunday',
    'nl': 'maandag dinsdag woensdag donderdag vrijdag zaterdag zondag',
    'fr': 'lundi mardi mercredi jeudi vendredi samedi dimanche',
    'de': 'Montag Dienstag Mittwoch Donnerstag Freitag Samstag Sonntag',
    'es': 'lunes martes miércoles jueves viernes sábado domingo',
    'it': 'lunedì martedì mercoledì giovedì venerdì sabato domenica',
    'pt': 'segunda-feira terça-feira quarta-feira quinta-feira sexta-feira sábado domingo',
    'ru': 'понедельник вторник среда четверг пятница суббота воскресенье',
    'ja': '月曜日 火曜日 水曜日 木曜日 金曜日 土曜日 日曜日',
    'zh': '星期一 星期二 星期三 星期四 星期五 星期六 星期日',
    'ko': '월요일 화요일 수요일 목요일 금요일 토요일 일요일'}
# A day: the first way is the one written, {w} weekday, {m} month, {d} day; then the same with its year {y}
DAYS = {
    'en': ('{w}, {m} {d}|{w}, {m} the {d}|{w}, the {d} of {m}|{w}, {d} {m}|on {w}, {m} {d}|on {w}, {m} the {d}|on {w}, the {d} of {m}', '{}, {y}|{} {y}'),
    'nl': ('{w} {d} {m}|{w} de {d} {m}|op {w} {d} {m}', '{} {y}'),
    'fr': ('{w} {d} {m}|le {w} {d} {m}', '{} {y}')}
THOUSAND = {'en': '2 thousand {}|2 thousand and {}|20 {}', 'nl': 'tweeduizend {}|twee duizend {}|tweeduizend{}|20 {}', 'fr': '2 mille {}'}
# A time: the ways to say an hour, then an hour and its minutes ({h} {m}); by the clock's own halves ({n}: the hour that comes); the parts of
# a day, by the hours each is said for; from one to another. In each the first way is the one written.
CLOCK = {
    'en': (('{h}|{h} o’clock', '{h}:{m}|{h} oh {m}'), {30: 'half past {h}|half {h}', 15: 'quarter past {h}|a quarter past {h}', 45: 'quarter to {n}|a quarter to {n}'}, ('{m} past {h}', '{k} to {n}'),
           ((0, 12, '{} am|{} in the morning'), (12, 24, '{} pm'), (12, 18, '{} in the afternoon'), (17, 24, '{} in the evening'), (20, 24, '{} at night')), 'from {} to {}|{} to {}|from {} until {}|{} until {}|between {} and {}'),
    'nl': (('{h} uur|{h}:00|{h}', '{h} uur {m}|{h}:{m}|{h}:{m} uur'), {30: 'half {n}', 15: 'kwart over {h}', 45: 'kwart voor {n}', 20: '10 voor half {n}', 25: '5 voor half {n}', 35: '5 over half {n}', 40: '10 over half {n}'}, ('{m} over {h}', '{k} voor {n}'),
           ((0, 6, '{} ’s nachts'), (0, 12, '{} ’s ochtends|{} ’s morgens|{} in de ochtend'), (12, 18, '{} ’s middags|{} in de middag'), (18, 24, '{} ’s avonds|{} in de avond')), 'van {} tot {}|{} tot {}|van {} tot en met {}|tussen {} en {}'),
    'fr': (('{h} h|{h} heures|{h} heure', '{h} h {m}|{h} heures {m}|{h} heure {m}|{h}:{m}'), {30: '{h} heures et demie|{h} heure et demie', 15: '{h} heures et quart|{h} heure et quart', 45: '{n} heures moins le quart|{n} heure moins le quart'}, ('', '{n} heures moins {k}'),
           ((0, 12, '{} du matin'), (12, 18, '{} de l’après-midi'), (18, 24, '{} du soir')), 'de {} à {}|{} à {}|entre {} et {}')}
# The one way of the others: a day, with its year, an hour, with minutes, from one to another, and the halves of the day (from hour, name; {p}), else 24 hours
PLAIN = {
    'de': ('{w}, {d}. {m}', '{} {y}', '{h} Uhr', '{h} Uhr {m}', 'von {} bis {}', ()), 'es': ('{w} {d} de {m}', '{} de {y}', '{h}:00', '{h}:{m}', 'de {} a {}', ()),
    'it': ('{w} {d} {m}', '{} {y}', '{h}:00', '{h}:{m}', 'dalle ore {} alle ore {}', ()), 'pt': ('{w}, {d} de {m}', '{} de {y}', '{h}:00', '{h}:{m}', 'das {} às {}', ()),
    'ru': ('{w}, {d} {m}', '{} {y} года', '{h}:00', '{h}:{m}', 'с {} до {}', ()),
    'ja': ('{n}月{d}日{w}', '{y}年{}', '{p}{h}時', '{p}{h}時{m}分', '{}から{}まで', ((0, '午前'), (12, '午後'))),
    'zh': ('{n}月{d}日{w}', '{y}年{}', '{p}{h}点', '{p}{h}点{m}分', '{}到{}', ((0, '凌晨'), (6, '上午'), (12, '中午'), (13, '下午'), (18, '晚上'))),
    'ko': ('{n}월 {d}일 {w}', '{y}년 {}', '{p} {h}시', '{p} {h}시 {m}분', '{}부터 {}까지', ((0, '오전'), (12, '오후')))}
TWELVE = ('en', 'nl')   # written on a 12 hour clock. Dutch: given "15 uur tot 15 uur 30", the voice said "drie tot half vier"
# A few words that mean nothing may come before the question, never after it
OPENERS = {'en': 'and|so|ok|okay|all right|alright|then', 'nl': 'en|dus|ok|oke|goed', 'de': 'und|also|ok|okay|gut', 'fr': 'et|donc|alors|ok|d’accord', 'es': 'y|entonces|vale|ok|bien',
           'it': 'e|allora|quindi|ok|va bene', 'pt': 'e|então|ok|certo', 'ru': 'и|итак|ну|хорошо|окей', 'ja': 'では|それでは|じゃあ|はい|オーケー', 'zh': '那|那么|好|好的', 'ko': '그럼|그러면|네|자'}
ASKED = {'en': 'Shall I {}?', 'nl': 'Zal ik {}?', 'de': 'Soll ich {}?', 'es': '¿{}?', 'fr': '{} ?', 'ja': '{}、よろしいですか？', 'zh': '{}，可以吗？', 'ko': '{}, 할까요?'}   # the others: a question mark
# An address's characters by name, the first as normal() has it: each one counts
SIGNS = {'@': 'at', '.': 'dot', '-': 'dash', '_': 'underscore', '+': 'plus'}
SPOKEN = {'en': {'-': 'hyphen|minus'}, 'nl': {'@': 'apenstaartje|apenstaart', '.': 'punt', '-': 'streepje|koppelteken|min', '_': 'laag streepje|liggend streepje'},
          'fr': {'@': 'arobase', '.': 'point', '-': 'tiret|trait d’union', '_': 'tiret bas'}}
ADDRESS = re.compile(r'[\w.+-]+@[\w-]+(?:\.[\w-]+)+')
# A number below zero, as it is said: the sign counts
MINUS = {'nl': 'min', 'fr': 'moins', 'es': 'menos', 'it': 'meno', 'pt': 'menos', 'ru': 'минус', 'ja': 'マイナス', 'zh': '负', 'ko': '마이너스'}
UNITS = (('euro', '€|euros?|eur'), ('dollar', r'\$|dollars?|usd'), ('pound', '£|pounds?|gbp'), ('percent', '%|percent|procent|prozent|pourcent|pour ?cent|por ?ciento|per ?cento|por ?cento'))
# The only answers that do a step: a run of these with at least one of the first; `add` when it adds events, `two` for two, `all` for several
YES = {
    'en': {'yes': 'yes|yeah|yep|yup|sure|ok|okay|do it|do that|just do it|please do|go ahead|go for it', 'polite': 'please|thanks|thank you|oh|um|uh',
           'add': 'add it|add them', 'two': 'both|both of them|add both', 'all': 'all|all {n}|all of them|all {n} of them|add all'},
    'nl': {'yes': 'ja|jawel|jep|ok|oke|okee|prima|goed|zeker|graag|doe maar|doe het maar|doe dat maar|is goed|dat is goed|dat mag', 'polite': 'hoor|dank je|bedankt|eh|uh',
           'add': 'voeg maar toe|voeg het toe|voeg ze toe|zet het erin|zet ze erin', 'two': 'allebei|beide', 'all': 'alle {n}|allemaal|doe ze allemaal'},
    'fr': {'yes': 'oui|ouais|ok|d’accord|parfait|vas-y|allez-y|bien sûr|c’est bon', 'polite': 's’il te plaît|s’il vous plaît|merci|euh',
           'add': 'ajoute-le|ajoute-les|ajoutez-le|ajoutez-les', 'two': 'les deux', 'all': 'tous|toutes|tous les {n}|toutes les {n}'},
    'de': {'yes': 'ja|jawohl|klar|gern|gerne|ok|okay|gut|genau|passt|in Ordnung|einverstanden|mach das|mach es', 'polite': 'bitte|danke|äh|ähm',
           'add': 'trag es ein|trag sie ein|füg es hinzu|füg sie hinzu', 'two': 'beide', 'all': 'alle|alle {n}'},
    'es': {'yes': 'sí|vale|claro|de acuerdo|adelante|hazlo|perfecto|ok|okay|por supuesto', 'polite': 'por favor|gracias|eh',
           'add': 'añádelo|añádelos', 'two': 'ambos', 'all': 'todos|los {n}|todos los {n}'},
    'it': {'yes': 'sì|certo|va bene|d’accordo|ok|okay|perfetto|fallo|procedi|fai pure', 'polite': 'per favore|grazie|ehm',
           'add': 'aggiungilo|aggiungili', 'two': 'entrambi', 'all': 'tutti|tutti e {n}'},
    'pt': {'yes': 'sim|claro|pode|pode sim|pode fazer|ok|okay|perfeito|certo|com certeza|está bem', 'polite': 'por favor|obrigado|obrigada',
           'add': 'pode adicionar|adicione', 'two': 'ambos', 'all': 'todos|os {n}|todos os {n}'},
    'ru': {'yes': 'да|конечно|хорошо|ок|окей|давай|давайте|согласен|согласна|сделай|сделайте', 'polite': 'пожалуйста|спасибо',
           'add': 'добавь|добавьте|добавляй', 'two': 'оба|обе', 'all': 'все|все {n}'},
    'ja': {'yes': 'はい|うん|ええ|お願い|お願いします|いいですよ|いいよ|どうぞ|オーケー|ok|そうして|そうしてください', 'polite': 'ありがとう|ありがとうございます|えっと',
           'add': '追加して|追加してください', 'two': '両方', 'all': '全部|{n}件とも'},
    'ko': {'yes': '네|예|응|그래|그래요|좋아|좋아요|해 줘|해 주세요|그렇게 해 줘|그렇게 해 주세요|부탁해요|부탁합니다|오케이|ok', 'polite': '고마워요|감사합니다|음',
           'add': '추가해 줘|추가해 주세요', 'two': '둘 다', 'all': '모두|전부|{n}개 모두'},
    'zh': {'yes': '好|好的|好啊|是|是的|对|可以|行|没问题|当然|确定|ok', 'polite': '谢谢|请|嗯', 'add': '加上|加上吧|添加|添加吧', 'two': '两个都加上', 'all': '全部|{n}个都加上'}}
# The fixed sentences, in the app's languages through i18n. The step's own words go in as they stand
SENTENCES = (
    '{0} and {1}',
    '{0}, all day',
    'from {0} to {1}',
    '{0} people',
    'Add “{0}” to the “{1}” calendar, {2}',
    'Change “{0}” on the “{1}” calendar, {2}',
    'Change “{0}” to “{1}” on the “{2}” calendar, {3}',
    'Delete “{0}” from the “{1}” calendar, {2}',
    'at {0}',
    'with the note: “{0}”',
    'without a place',
    'without a note',
    'and send {0} an invitation by email',
    'and take {0} off the guest list, with a cancellation by email',
    'Post this comment on {0}',
    'Move {0} to “{1}”',
    'Assign {0} to {1}',
    'Create the issue “{0}” in {1}',
    'Create the issue “{0}” in {1}, for {2}',
    'Do these {0} together: {1}',
    'Add these {0} events to the “{1}” calendar: the first is “{2}”, {3}, the last is “{4}”, {5}',
    'Change these {0} events on the “{1}” calendar: the first is “{2}”, {3}, the last is “{4}”, {5}',
    'Delete these {0} events from the “{1}” calendar: the first is “{2}”, {3}, the last is “{4}”, {5}',
    'Add these {0} to the “{1}” calendar: {2}',
    'Add these {0} to the “{1}” calendar and send {2} an invitation to each by email: {3}',
    '“{0}”, {1}',
    'One more time: {0}',
    'Add both now',
    'Add all {0} now',
)


def _split(text):
    """The words of a table, {} around those of more than one."""
    return [a or b for a, b in re.findall(r'\{([^}]*)\}|(\S+)', text)]


@functools.lru_cache(maxsize=None)
def _spelled(lang):
    """{a number's words: the number}, and the most words one has."""
    out = dict(MORE.get(lang, {}))
    if lang not in NUMBERS:
        return out, 1
    ones, tens, join = NUMBERS[lang]
    ones, tens = _split(ones), tens.split()
    out.update({w: n for n, w in enumerate(ones)})
    for n, ten in enumerate(tens, 2):
        out[ten] = n * 10
        for unit in range(1, 10):
            out[join.format(ten=ten, one='ein' if lang == 'de' and unit == 1 else ones[unit])] = n * 10 + unit
    if lang == 'fr':   # soixante-dix, quatre-vingt-dix-sept
        for low, ten in ((60, 'soixante'), (80, 'quatre vingt')):
            out.update({ten + ' ' + w: low + n for n, w in enumerate(ones) if n and (n > 9 or low == 80)})
        out.update({'soixante et onze': 71, 'soixante et un': 61, 'quatre vingts': 80})
    if lang == 'en':
        words = _split(ORDINALS)
        day = {**{n: w for n, w in enumerate((w for w in words if '*' not in w), 1) if n < 21}, 30: 'thirtieth'}
        day.update({20 + n: 'twenty ' + day[n] for n in range(1, 10)} | {31: 'thirty first'})
        out.update({w: n for n, w in day.items()})
    return out, max(w.count(' ') + 1 for w in out)


def _numbers(words, lang):
    known, most = _spelled(lang)
    out, n = [], 0
    while n < len(words):
        size = next((k for k in range(min(most, len(words) - n), 0, -1) if ' '.join(words[n:n + k]) in known), 0)
        out.append(str(known[' '.join(words[n:n + size])]) if size else words[n])
        n += size or 1
    return out


def _tens(match):
    """十五 as 15, 二十 as 20."""
    word = match[0]
    ten, _, one = word.partition('十')
    if '十' not in word:
        return ''.join(str(KANJI[c]) for c in word)
    return str((KANJI.get(ten, 1) if len(ten) < 2 else 0) * 10 + (KANJI[one] if one in KANJI else 0)) if len(ten) < 2 and len(one) < 2 else word


def _sino(match):
    ten, has, one = match[1].partition('십')
    if len(ten) > 1 or len(one) > 1:
        return match[0]
    return str((SINO.get(ten, 1) * 10 if has else SINO[ten]) + (SINO[one] if one else 0)) + match[2]


def _named(address):
    """An address with each of its signs by name and its digits one by one: "sam plus 0 9 at example dot com"."""
    return ' '.join(SIGNS.get(x, x) for x in re.findall(r'\d|[@.+_-]|[^\d@.+_-]+', address))


def _folded(text):
    text = unicodedata.normalize('NFKC', str(text or '').replace('，', '， ')).lower().replace('’', "'").replace('‘', "'").replace('ß', 'ss').replace('ё', 'е')
    return unicodedata.normalize('NFC', re.sub(r'(?<=[a-z])[\u0300-\u036f]+', '', unicodedata.normalize('NFD', text)))


def normal(text, lang):
    """A text as it is compared: small letters, no punctuation, every number as digits however it was written or said. An address keeps every character."""
    text = re.sub(r'(@[\w.-]+) \.(?=[a-z]{2})', r'\1.', _folded(text))   # "sam@acme .com", as a transcript once had it
    parts, at = [], 0
    for m in ADDRESS.finditer(text):
        parts += [_words(text[at:m.start()], lang), _named(m[0])]
        at = m.end()
    text = ' '.join(x for x in (*parts, _words(text[at:], lang)) if x)
    return re.sub(r'(?<=\d) (?=\d)', '#', text).replace(' ', '') if lang in UNSPACED else text


def _words(text, lang):
    text = re.sub(r'(?<![\w.,])(?:[-–—](?=\d)|−\s*(?=\d))', ' %s ' % MINUS.get(lang, 'minus'), text)
    text = re.sub(r'(?<=\w)@(?=\w)', ' at ', re.sub(r'(?<=[a-z0-9])\.(?=[a-z]{2})', ' dot ', text))
    text = re.sub(r'\b([ap])\.? ?m\b\.?', r'\1m', text) if lang == 'en' else text
    text = re.sub(r'(?<=\d)[ \u00a0\u202f.,\'](?=\d{3}(?!\d))', '', text)   # 1,250
    text = re.sub(r'\b(\d{1,2})(?:[:.]| ?h ?)00\b', r'\1:00' if lang in PLAIN else r'\1', text) if lang != 'fr' else re.sub(r'\b(\d{1,2})[:.]00\b|\b(\d{1,2}) ?h ?00\b', r'\1\2 h', text)
    text = re.sub(r'(?<=\d)(?:st|nd|rd|th|er|ere|eme)\b' if lang != 'nl' else r'(?<=\d)(?:ste|de|e)\b', '', text)
    text = re.sub(r'\b(\d{1,2})\.(?=\d\d\b)', r'\1 ', text)   # 15.30
    text = re.sub(r'(?<=\d)[.,](?=\d)', ' point ', text)
    text = re.sub(r'(?<=\d)(?=[^\W\d_])|(?<=[^\W\d_])(?=\d)', ' ', text)
    if lang not in PLAIN:
        for unit, signs in UNITS:
            text = re.sub(r'(?:(?<![\w])(?:%s)|(?:%s)(?![\w]))' % (signs, signs), ' %s ' % unit, text)
            text = re.sub(r'\b%s\s+(\d+(?: point \d+)?)\b' % unit, r'\1 %s' % unit, text)   # €50 is fifty euros
    text = re.sub(r'[%$€£¥₩₽₹]', lambda m: ' %s ' % unicodedata.name(m[0]).lower(), text)   # a sign left out or said as another one is another amount
    if lang == 'ko':
        text = re.sub('(%s) ?(?=시)' % '|'.join(sorted(NATIVE, key=len, reverse=True)), lambda m: NATIVE[m[1]], text)
        text = re.sub('([%s십]{1,3}) ?(분|월|일(?!요))' % ''.join(SINO), _sino, text)
    elif lang in ('ja', 'zh'):
        text = re.sub('[%s十]+(?=[時时點点分月日号年个個件])' % ''.join(KANJI), _tens, text)
    words = _numbers(re.findall(r'\d+|[^\W\d_]+', text), lang)
    return ' '.join(str(int(w)) if w.isdigit() and len(w) < 3 else w for w in words)   # 09:05


def _one(options):
    """A pattern for any one of these, given as patterns."""
    options = list(dict.fromkeys(x for x in options if x))
    return '(?:%s)' % '|'.join(sorted(options, key=len, reverse=True)) if options else ''


def _joined(parts, lang):
    # without spaces, two numbers next to each other are still two: normal() has # between them
    return (r'(?:(?<=\d)#(?=\d)|(?<!\d)|(?!\d))' if lang in UNSPACED else ' ').join(x for x in parts if x)


def _ways(texts, lang):
    return _one(re.escape(normal(x, lang)) for x in texts)


def _fill(template, lang, values):
    """The sentence with these phrases in its {} or {0}, as a Phrase."""
    text, said, count = '', [], 0
    for n, part in enumerate(re.split(r'\{(\d*)\}', template)):
        if n % 2:
            value = values[int(part) if part else count]
            count += 1
            text, said = text + value.text, [*said, value.said]
        else:
            text, said = text + part, [*said, re.escape(normal(part, lang))]
    return Phrase(text, _joined(said, lang))


def sentence(lang, text, *values):
    """One of SENTENCES in this language, with these phrases or words in it."""
    return _fill(text if lang == 'en' else i18n.catalog(CODES[lang]).get(text, text), lang, [v if isinstance(v, Phrase) else own(lang, v) for v in values])


def _address(text, lang):
    """Every way to say an address: each sign by one of its names, a number digit by digit or whole."""
    parts = []
    for part in re.findall(r'\d+|[@.+_-]|[^\d@.+_-]+', _folded(text)):
        if part in SIGNS:
            parts.append(_ways([SIGNS[part], *SPOKEN.get(lang, {}).get(part, '').split('|')], lang))
        else:
            parts.append(_one([' '.join(part), *([part] if part == str(int(part)) else [])]) if part.isdigit() else re.escape(part))
    return _joined(parts, lang)


def own(lang, text):
    """A name, a title or an address of the step itself, as it stands."""
    text = ' '.join(str(text).split())
    if found := re.fullmatch(r'([A-Z]{2,7})-(\d+)', text):   # ENG-42, also spelled out
        return Phrase(text, _ways([text, ' '.join(found[1]) + ' ' + found[2]], lang))
    said, at = [], 0
    for m in ADDRESS.finditer(text):
        said += [_ways([text[at:m.start()]], lang), _address(m[0], lang)]
        at = m.end()
    return Phrase(text, _joined([*said, _ways([text[at:]], lang)], lang))


def listed(lang, phrases):
    """Sam, Kim and Lee."""
    if len(phrases) < 2:
        return phrases[0]
    return sentence(lang, '{0} and {1}', together(lang, phrases[:-1], '、' if lang in ('ja', 'zh') else ', '), phrases[-1])


def steps(lang, phrases):
    """Several steps after each other, with "and" before the last, as the voice says it anyway."""
    if lang in UNSPACED:
        return together(lang, phrases, '; ')
    link = sentence(lang, '{0} and {1}', Phrase('', ''), Phrase('', ''))
    first, last = together(lang, phrases[:-1], '; '), phrases[-1]
    return Phrase('%s; %s %s' % (first.text, link.text.strip(), last.text), '%s (?:%s )?%s' % (first.said, link.said, last.said))


def together(lang, phrases, mark=', '):
    mark = {', ': '、' if lang == 'ja' else '，', '; ': '；'}.get(mark, mark) if lang in ('ja', 'zh') else mark
    return Phrase(mark.join(p.text for p in phrases), _joined([p.said for p in phrases], lang))


def exactly(lang, text):
    return Phrase(text, _ways([text], lang))


def day(lang, date, today):
    """A date with its weekday. Its year is said too, unless it is this year or within ten months: a weekday, a day and a month are one day then."""
    names = {'w': WEEKDAYS[lang].split()[date.weekday()], 'm': MONTHS[lang].split()[date.month - 1] if lang in MONTHS else '', 'n': date.month, 'd': date.day}
    if lang in PLAIN:
        text = PLAIN[lang][0].format(**names)
        return exactly(lang, text if date.year == today.year or 0 <= (date - today).days < 300 else PLAIN[lang][1].replace('{}', text).replace('{y}', str(date.year)))
    ways, with_year = (x.split('|') for x in DAYS[lang])
    if lang == 'fr' and date.day == 1:
        names['d'] = '1er'
    said = [way.format(**names) for way in ways]
    if date.year != today.year:
        plain = said if 0 <= (date - today).days < 300 else []
        short = date.year % 100
        years = [str(date.year), *(x.format(short) for x in THOUSAND.get(lang, '').split('|') if x and date.year // 100 == 20)]
        glued = [w for w, n in _spelled(lang)[0].items() if n == short] if lang == 'nl' else []
        years += [x.format(w) for x in THOUSAND.get(lang, '').split('|') if '{}' in x and not re.search(r'\d| \{', x) for w in glued]
        said = [*plain, *(x.replace('{}', d).replace('{y}', y) for d in said for y in years for x in with_year)]
    return Phrase(said[0], _ways(said, lang))


def plain_clock(lang, at, after=None):
    """A time in the one way it is written. after: the time it comes after, whose half of the day isn't said twice."""
    *_, whole, parted, _, parts = PLAIN[lang]
    part = lambda x: next((name for low, name in reversed(parts) if low <= x.hour), '')  # noqa: E731
    hour = at.hour if not parts else at.hour % 12 or (0 if lang == 'ja' else 12)
    return (parted if at.minute else whole).format(h=hour, m='%02d' % at.minute, p='' if after and part(at) == part(after) else part(at)).strip()


def clocks(lang, at):
    """(as it is written, without its half of the day: '' when that is clear), and the patterns that make clear which half it is and those that don't."""
    (whole, parted), special, near, parts, _ = CLOCK[lang]
    hour, minute, k = at.hour, at.minute, 60 - at.minute
    mm = '%02d' % minute
    twelve, coming = hour % 12 or 12, (hour + 1) % 12 or 12
    ways = lambda text, h, n: [x.format(h=h, m=mm, n=n, k=k) for x in text.split('|') if x]  # noqa: E731
    base = parted if minute else whole
    loose = ways(base, twelve, coming) + ways(special.get(minute, ''), twelve, coming)
    if minute in (5, 10, 20, 25):
        loose += ways(near[0], twelve, coming)
    if k in (5, 10, 20, 25):
        loose += ways(near[1], twelve, coming)
    clear = ways(base, hour, hour + 1) if hour > 12 or not hour else []
    mine = [p for low, high, text in parts if low <= hour < high for p in text.split('|')]
    clear += [p.format(x) for p in mine for x in dict.fromkeys([*loose, *ways(base, hour, hour + 1)])]
    if not minute and hour in (0, 12):
        clear += [{'en': ('midnight', 'noon'), 'fr': ('minuit', 'midi'), 'nl': ('middernacht', '')}[lang][hour // 12]]
    if lang in TWELVE or 1 <= hour <= 12:
        spoken = [*ways(special.get(minute, ''), twelve, coming), *loose][0] if lang == 'nl' else loose[0]   # half 4
        return spoken, mine[0], _ways(clear, lang), _ways(loose, lang)
    return clear[0], '', _ways(clear, lang), _ways(loose, lang)


def hours(lang, start, end):
    """From one time to another on the same day: "3 to 3:30" with one "pm" when both are in the same half of it."""
    if lang in PLAIN:
        return exactly(lang, PLAIN[lang][4].format(plain_clock(lang, start), plain_clock(lang, end, start)))
    a, part, sure, loose = clocks(lang, start)
    b, part_b, sure_b, loose_b = clocks(lang, end)
    same = (start.hour < 12) == (end.hour < 12)
    first, last = part.format(a) if part and part != part_b else a, part_b.format(b) if part_b else b
    ways = CLOCK[lang][4].split('|')
    pairs = [(sure, sure_b), *([(sure, loose_b), (loose, sure_b)] if same else [])]
    return Phrase(ways[0].format(first, last), _one(_fill(way, lang, [Phrase('', x), Phrase('', y)]).said for way in ways for x, y in pairs))


def moment(lang, start, end, all_day, today):
    """When an event is, as people say it."""
    if all_day:
        return sentence(lang, '{0}, all day', day(lang, start, today)) if start == end else sentence(lang, 'from {0} to {1}', day(lang, start, today), day(lang, end, today))
    if start.date() == end.date():
        return together(lang, [day(lang, start.date(), today), hours(lang, start, end)])
    ends = []
    for at in (start, end):
        if lang in PLAIN:
            ends.append(together(lang, [day(lang, at.date(), today), exactly(lang, plain_clock(lang, at))]))
            continue
        text, part, sure, _ = clocks(lang, at)
        ends.append(together(lang, [day(lang, at.date(), today), Phrase(part.format(text) if part else text, sure)]))
    return sentence(lang, 'from {0} to {1}', *ends)


def asked(lang, phrase):
    """The whole question: {'text', 'said', 'lang'}."""
    if lang == 'en':
        phrase = Phrase(phrase.text[:1].lower() + phrase.text[1:], phrase.said)
    whole = _fill(ASKED.get(lang, '{}?'), lang, [phrase])
    return {'text': whole.text[:1].upper() + whole.text[1:], 'said': whole.said, 'lang': lang}


def again(question):
    """The same question after an answer that didn't count: a word in front takes back an "I'm on it" the voice may have said."""
    lang = question['lang']
    front, gap = sentence(lang, 'One more time: {0}', Phrase('', '')), '' if lang in UNSPACED else ' '
    text = re.sub(r'\w', lambda m: m[0].lower(), question['text'], count=1)
    return {**question, 'text': front.text.rstrip() + ('' if lang in ('ja', 'zh') else ' ') + text, 'said': '(?:%s%s)?%s' % (front.said, gap, question['said'])}


def same(voice, question):
    """Whether what the voice said is this question and nothing else, but for a word or two in front that mean nothing."""
    lang = question['lang']
    lead = '(?:(?:%s)%s){0,2}' % ('|'.join(re.escape(normal(x, lang)) for x in OPENERS[lang].split('|')), '' if lang in UNSPACED else ' ')
    return bool(re.fullmatch(lead + question['said'], normal(voice, lang)))


def plain_yes(answer, languages, count=1, adds=False):
    """Whether an answer is a plain yes and nothing more, in one of these languages or English. count: how many steps it is for."""
    if re.search('[?？]', answer):   # "Yes?" asks something
        return False
    for lang in dict.fromkeys([*languages, 'en']):
        ways = lambda *kinds: [re.escape(normal(x.format(n=count), lang)) for k in kinds for x in YES[lang][k].split('|')]  # noqa: B023,E731
        gap = '' if lang in UNSPACED else ' '
        yes = ways('yes', *(['add'] if adds else []), *(['two'] if count == 2 else []), *(['all'] if count > 1 else []))
        any_of = lambda words: '(?:%s)%s' % ('|'.join(words), gap)  # noqa: B023,E731
        if re.fullmatch('(?:%s)*%s(?:%s)*' % (any_of(yes + ways('polite')), any_of(yes), any_of(yes + ways('polite'))), normal(answer, lang) + gap):
            return True
    return False


def long_day_text(moment):
    """'Tuesday, January 12' or 'Tuesday 12 January', in words so that a wrong day is easy to see; 'dinsdag 12 januari', '1月12日火曜日'."""
    lang = locale_prefs.language().partition('-')[0]
    weekday = WEEKDAYS.get(lang, WEEKDAYS['en']).split()[moment.weekday()]
    if lang in ('zh', 'ja', 'ko'):
        return f'{moment.month}월 {moment.day}일 {weekday}' if lang == 'ko' else f'{moment.month}月{moment.day}日{weekday}'
    month = MONTHS.get(lang, MONTHS['en']).split()[moment.month - 1]
    if lang == 'en' and (locale_prefs.region(locale_prefs._current['locale']) or locale_prefs.DEFAULT_REGION) in locale_prefs.MONTH_FIRST:
        return f'{weekday}, {month} {moment.day}'
    return {'de': f'{weekday}, {moment.day}. {month}', 'es': f'{weekday} {moment.day} de {month}', 'pt': f'{weekday}, {moment.day} de {month}',
            'ru': f'{weekday}, {moment.day} {month}'}.get(lang, f'{weekday} {moment.day} {month}')
