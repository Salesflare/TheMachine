"""The numbers, amounts, dates and times a message gives, as values: "3 pm" is "15:00", "€ 1.200" is "1,200 EUR", "25 november" is
"11/25". By code, in every language that writes digits; no model. machine/store/review_second_look.py asks with it whether a to-do
lacks something its newest message says. Better one missed than one too many: what can't be told apart counts as known."""
import re

from machine import readback, said_dates

LAYER = 1  # on readback's and said_dates' readers
SKIP = re.compile(r'(?:https?://|www\.)\S+|(?<!\S)[^\s@]{1,200}@\S+')
SIGNATURE = re.compile(r'\n-- ?\n.*', re.S)
CODE = re.compile(r'\b(?=\w{0,60}[^\W\d_])(?=\w{0,60}[a-z_]\w{0,60}\d)\w+', re.I)  # B12, ES12, GL5073, 4a02eb: a name, not a value
MONEY = re.compile(r'\b(?:eur|usd|gbp|chf|cad|aud|nzd|sek|nok|dkk|pln|czk|huf|ron|jpy|cny|inr|brl|mxn|cop|try|zar|us|rs|kr|zł|fr|r)(?=\d)', re.I)
PHONE = re.compile(r'(?<![\w.,])(?:\+|00|0(?=\d))\d*(?:[ ()/.-]{1,2}\d+)+|\d{7,}')
THOUSANDS = re.compile(r'(?<!\d)(\d{1,9}(?:[.,]\d{1,9})?)\s?k\b', re.I)
UNIT = re.compile(r'(?<=\d)(?=[^\W\d_])')
CLOCK = re.compile(r'(?<![\d.,])(\d{1,2})\s?(?:h|u|uhr|uur|uhr|часов|時|时|시)(?:\s?([0-5]\d))?(?![^\W\d_])|(?<![\d:])(\d{1,2}):([0-5]\d)(?!\d)(?!\s*[ap]\.?\s?m\b)|(?<![\d.,])(\d{1,2})\.([0-5]\d)(?=\s*(?:h|uur|uhr)\b)', re.I)
HALF = re.compile(r'\b(?:half|halb|halv)\s+\d{1,2}\b', re.I)  # half 3 is 2:30 or 3:30
VALUE = re.compile(r'#(\d+(?:\.\d+)?)')


def _times(text):
    """(the text without its 24-hour or unmarked times, those times as (hour, minute))."""
    found = []

    def take(m):
        hour, minute = int(m[1] or m[3] or m[5]), int(m[2] or m[4] or m[6] or 0)
        if hour > 24:
            return m[0]
        found.append((hour, minute))
        return ' '
    return CLOCK.sub(take, text), found


def _digits(text):
    text = readback.ORDINAL.sub('', text)
    text = THOUSANDS.sub(lambda m: ' %d ' % round(float(m[1].replace(',', '.')) * 1000), text)
    text = readback.DATE.sub(readback._date, text)
    return set(VALUE.findall(readback.NUMBER.sub(readback._number, UNIT.sub(' ', text))))


def _clean(text, day):
    """(plain text, the dates it names as (month, day))"""
    text = SKIP.sub(' ', SIGNATURE.sub('', str(text or '')))
    days = {(on.month, on.day) for _, on, _, _ in said_dates.dates(text, day)}
    text = said_dates.ISO.sub(lambda m: f' {int(m[3])} {int(m[2])} ', text)
    return readback._plain(MONEY.sub(' ', readback.LIST_MARK.sub(' ', text))), days


def known(text, day):
    """Everything a text can be said to give, number words, months and both readings of a time included."""
    plain, days = _clean(text, day)
    plain = readback.TWELVE.sub(readback._twelve, plain)
    rest, times = _times(plain)
    found = _digits(plain) | _digits(rest) | {t[1:] for t in readback.tokens(str(text or '')) if t.startswith('#')}
    found |= {str(n) for on in days for n in on}
    for hour, minute in times:
        found |= {str(hour), str(minute)}
    return found


def given(text, day):
    """[(value as shown, its parts: each must be known)] a message gives in digits, in no order."""
    plain, days = _clean(CODE.sub(' ', MONEY.sub(' ', str(text or ''))), day)
    marked = []
    plain = readback.TWELVE.sub(lambda m: marked.append((int(m[1]) % 12 + (12 if m[3] == 'p' else 0), int(m[2] or 0))) or ' ', HALF.sub(' ', PHONE.sub(_phone, plain)))
    plain, times = _times(plain)
    out = {f'{hour}:{minute:02}': [{str(hour)}, {str(minute)}] for hour, minute in marked}
    out.update({f'{hour}:{minute:02}': [{str(hour), str((hour + 12) % 24)}, {str(minute)}] for hour, minute in times})
    out.update({f'{day}/{month}': [{str(day)}, {str(month)}] for month, day in days})
    of_days = {str(n) for on in days for n in on}
    out.update({n: [{n}] for n in _digits(plain) if n not in of_days and not re.fullmatch(r'0|(?:19|20)\d\d', n)})
    return out


def _phone(m):
    digits = re.sub(r'\D', '', m[0])
    return ' ' if len(digits) >= 9 or m[0].isdigit() else m[0]


def lacks(text, others, day):
    """What this message gives that none of the other texts do, as shown to a review; [] when nothing."""
    have = set().union(*(known(t, day) for t in others)) | {'0'}
    return sorted(shown for shown, parts in given(text, day).items() if not all(part & have for part in parts))
