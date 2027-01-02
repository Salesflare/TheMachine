"""Dates, weekdays and times of day as people write them in a message, in any of The Machine's languages. By code, no model, no table.
What can't be told for sure is left out."""
from __future__ import annotations

import datetime as dt
import re

LAYER = 0  # words in, dates out
FAR = 100               # days: a date without a year further off than this may be another year's

# en nl fr de es it pt ru; Chinese, Japanese and Korean write 12月10日 and 12월 10일
_MONTHS = ('january jan januari janvier januar enero ene gennaio gen janeiro января', 'february feb februari février fevrier fév februar febrero febbraio fevereiro fev февраля',
           'march mar maart mrt mars märz marzo março marco марта', 'april apr avril avr abril abr aprile апреля', 'may mei mai mayo maggio mag maio мая',
           'june jun juni juin junio giugno giu junho июня', 'july jul juli juillet juil julio luglio lug julho июля',
           'august aug augustus août aout agosto ago августа', 'september sep sept septembre septiembre settembre set setembro сентября',
           'october oct oktober okt octobre octubre ottobre ott outubro out октября', 'november nov novembre noviembre novembro ноября',
           'december dec dezember dez décembre decembre déc diciembre dic dicembre dezembro декабря')
_DAYS = ('monday mon maandag lundi montag lunes lunedì lunedi segunda-feira segunda понедельник', 'tuesday tue tues dinsdag mardi dienstag martes martedì martedi terça-feira terça вторник',
         'wednesday wed woensdag mercredi mittwoch miércoles miercoles mercoledì mercoledi quarta-feira quarta среда среду',
         'thursday thu thurs donderdag jeudi donnerstag jueves giovedì giovedi quinta-feira quinta четверг', 'friday fri vrijdag vendredi freitag viernes venerdì venerdi sexta-feira sexta пятница пятницу',
         'saturday sat zaterdag samedi samstag sábado sabado sabato суббота субботу', 'sunday sun zondag dimanche sonntag domingo domenica воскресенье')
MONTHS = {w: n for n, names in enumerate(_MONTHS, 1) for w in names.split()}
# A month by itself, as what an amount is of: "May", "okt. 2026", "2026年5月". The short names of locale_prefs.NAMES, and Russian as it stands alone
_ALONE = {**MONTHS, **{w: n for n, names in enumerate(('янв январь', 'февр фев февраль', 'мар март', 'апр апрель', 'май', 'июн июнь', 'июл июль', 'авг август', 'сент сен сентябрь', 'окт октябрь',
                                                       'нояб ноя ноябрь', 'дек декабрь'), 1) for w in names.split()}, 'janv': 1, 'févr': 2, 'mai': 5, 'juil': 7}
DAYS = {w: n for n, names in enumerate(_DAYS) for w in names.split()}
CJK_DAYS = {**{c: n for n, c in enumerate('月火水木金土日')}, **{c: n for n, c in enumerate('一二三四五六')}, **{c: n for n, c in enumerate('월화수목금토일')}}
_M = '|'.join(sorted(map(re.escape, MONTHS), key=len, reverse=True))
_D = '|'.join(sorted(map(re.escape, DAYS), key=len, reverse=True))
_DATE = rf'(?:(?P<d1>\d{{1,2}})(?:st|nd|rd|th|er|e|º|\.)?\s+(?:of\s+|de\s+)?(?P<m1>{_M})\b\.?|(?P<m2>{_M})\b\.?\s+(?P<d2>\d{{1,2}})(?:st|nd|rd|th)?\b)(?:,?\s+(?:de\s+)?(?P<y>20\d\d)\b)?'
DATE = re.compile(rf'(?<![\w-])(?:(?P<w>{_D})\b\.?,?\s+(?:the\s+|de[nr]\s+|le\s+|el\s+|il\s+)?)?{_DATE}(?:,?\s*\((?P<w2>{_D})\))?', re.I)
CJK = re.compile(r'(?:(?P<y>20\d\d)\s*[年년]\s*)?(?P<m>\d{1,2})\s*[月월]\s*(?P<d>\d{1,2})\s*[日号일](?:\s*[(（]?\s*(?:周|星期|礼拜)?(?P<w>[月火水木金土日一二三四五六월화수목금토일])(?:曜日?|요일)?\s*[)）]|\s*(?:周|星期|礼拜)(?P<w2>[一二三四五六日]))?')
ISO = re.compile(r'\b(20\d\d)-(\d\d)-(\d\d)\b')
TIME = re.compile(r'(?<![\d:.,/-])(?<!half )(?<!halb )(?P<h>[01]?\d|2[0-3])(?:(?::|[hu]|\s[hu]\s|\.(?=[0-5]\d\s*(?:uur|uhr)\b))(?P<m>[0-5]\d)(?!\d)|(?=\s*[ap]\.?m\b)|(?=\s?(?:h|uur|uhr)\b)|(?=u\b))(?:\s*(?P<half>[ap])\.?m\b)?', re.I)


def _near(month, day, today, year=None):
    """The date meant, or None where that can't be told."""
    try:
        if year:
            return dt.date(int(year), month, day)
        near = min((dt.date(y, month, day) for y in (today.year - 1, today.year, today.year + 1)), key=lambda d: abs((d - today).days))
    except ValueError:
        return None
    return near if abs((near - today).days) <= FAR else None


def month_alone(text):
    """(the year or None, the month) of a text that is only a month's name, in any of the languages, or None."""
    text = ' '.join(text.casefold().split())
    if m := re.fullmatch(r'(?:(20\d\d)\s?[年년]\s?)?(\d{1,2})\s?[月월]', text):
        return (m[1] and int(m[1]), int(m[2])) if 1 <= int(m[2]) <= 12 else None
    m = re.fullmatch(r"([^\W\d_]+)\.?(?:,?\s(?:de\s)?(20\d\d)(?:\sг\.?)?|\s?['’](\d\d))?", text)
    return (int(m[2] or f'20{m[3]}') if m[2] or m[3] else None, _ALONE[m[1]]) if m and m[1] in _ALONE else None


def dates(text, today):
    """[(where it stands, the date, the weekday said with it or None, the words)]"""
    out, near = [], _near
    past = (today - dt.timedelta(days=FAR)).year  # last year still counts while its end is near: "invoice 2026-114, due January 20"
    if any(not past <= int(y) <= today.year + 1 for y in re.findall(r'\b(?:19|20)\d\d\b', text)):  # it speaks of other years
        near = lambda month, day, on, year=None: _near(month, day, on, year) if year else None  # noqa: E731
    for m in DATE.finditer(text):
        word = (m['m1'] or m['m2']).lower()
        said = m['w'] or m['w2']
        on = near(MONTHS[word], int(m['d1'] or m['d2']), today, m['y'])
        if on and not (word in ('may', 'mar', 'set', 'out', 'ago', 'mag', 'gen') and not (m['m1'] or m['m2'])[0].isupper() and m['m2']):
            out.append((m.start(), on, DAYS[said.lower()] if said else None, m[0].strip()))
    for m in CJK.finditer(text):
        said = m['w'] or m['w2']
        on = near(int(m['m']), int(m['d']), today, m['y']) if 1 <= int(m['m']) <= 12 else None
        if on:
            out.append((m.start(), on, CJK_DAYS[said] if said else None, m[0].strip()))
    for m in ISO.finditer(text):
        try:
            out.append((m.start(), dt.date(int(m[1]), int(m[2]), int(m[3])), None, m[0]))
        except ValueError:
            pass
    return sorted(out, key=lambda x: x[0])


def clocks(text):
    """[(the time of day, its words)] in a text; one that may be something else ("6 h" can be how long) is left out."""
    out = []
    for m in TIME.finditer(text):
        hour = int(m['h'])
        if m['half']:
            hour = hour % 12 + (12 if m['half'].lower() == 'p' else 0)
        elif not m['m'] and hour < 7:
            continue
        out.append((dt.time(hour, int(m['m'] or 0)), m[0].strip()))
    return out
