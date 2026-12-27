"""Whether a mail really says it: the amounts, numbers, days and names the small model read, held against the mail's own
text, in any language. What isn't there is left out, never guessed."""
import datetime as dt
import re
import unicodedata
from decimal import Decimal, InvalidOperation

# What a currency looks like in a mail besides its code. A sign several countries share stands for each of them.
SIGNS = {
    '€': 'EUR', '£': 'GBP', '$': 'USD CAD AUD NZD SGD HKD MXN TWD ARS CLP COP', '¥': 'JPY CNY', '円': 'JPY', '元': 'CNY TWD', '₹': 'INR',
    '₩': 'KRW', '원': 'KRW', '₺': 'TRY', 'TL': 'TRY', '₽': 'RUB', '₪': 'ILS', '₴': 'UAH', '฿': 'THB', '₫': 'VND', '₱': 'PHP', 'R$': 'BRL',
    'zł': 'PLN', 'Kč': 'CZK', 'Ft': 'HUF', 'lei': 'RON', 'лв': 'BGN', 'kr': 'SEK NOK DKK ISK', 'Fr.': 'CHF', 'SFr': 'CHF', 'RM': 'MYR', 'Rp': 'IDR',
    'د.إ': 'AED', 'ر.س': 'SAR', 'NT$': 'TWD', 'euro': 'EUR',
}
CODES = frozenset(c for v in SIGNS.values() for c in v.split()) | {'CHF', 'ZAR', 'KWD', 'BHD', 'QAR', 'EGP', 'MAD'}
_NUMBER = re.compile(r"\d{1,3}(?:[ '’]\d{3})+(?:[.,]\d{1,2})?(?!\d)")  # groups of three with a space or an apostrophe
_PLAIN = re.compile(r'\d+(?:[.,]\d+)*')
_WORD = re.compile(r'[^\W_]+')


def flat(text, size=None):
    return ' '.join(str(text or '').split())[:size]


def plain(text):
    """A text as compared: one kind of digit and letter, no case, one space."""
    text = unicodedata.normalize('NFKC', str(text or ''))
    if not text.isascii():
        text = ''.join(str(unicodedata.digit(c)) if c.isdigit() and not c.isascii() and unicodedata.digit(c, None) is not None else c for c in text)
        text = text.replace('\u066b', '.').replace('\u066c', ',')
    return ' '.join(text.split())


def bare(value):
    """A number as compared: letters and digits only ("INV-2026/00 12" is "INV20260012")."""
    return ''.join(c for c in plain(value).upper() if c.isalnum())


def _values(token):
    """What one number in a mail can stand for: 1.234,50 is 1234.50; 1.234 is 1234; 12,5 is 12.5."""
    token = re.sub(r"[ '’]", '', token)
    last = max(token.rfind('.'), token.rfind(','))
    out = {re.sub(r'[.,]', '', token)} if last < 0 or len(token) - last - 1 == 3 else set()
    if last >= 0:
        out.add(re.sub(r'[.,]', '', token[:last]) + '.' + token[last + 1:])
    found = set()
    for value in out:
        try:
            found.add(Decimal(value))
        except InvalidOperation:
            continue
    return found


class Text:
    """One mail's words, read once, that a field is checked against."""

    def __init__(self, *parts):
        self.text = plain('\n'.join(str(p or '') for p in parts))
        self.folded = self.text.casefold()
        self.words = ' ' + ' '.join(_WORD.findall(self.folded)) + ' '
        self.bare = bare(self.text)
        self.numbers = set()
        for token in (*_NUMBER.findall(self.text), *_PLAIN.findall(self.text)):
            self.numbers |= _values(token)
        self.days = {int(n) for n in re.findall(r'(?<!\d)\d{1,2}(?!\d)', self.text)}
        self.days |= {int(d) for _, _, d in re.findall(r'(?<!\d)(\d{4})(\d{2})(\d{2})(?!\d)', self.text)}

    def amount(self, value):
        """'1234.50' when the mail has that amount in any way of writing it, else None."""
        try:
            value = Decimal(str(value).replace(' ', ''))
        except InvalidOperation:
            return None
        if not value.is_finite() or not 0 < abs(value) < 10 ** 9 or abs(value) not in self.numbers:
            return None
        return format(abs(value).quantize(Decimal('0.01')), 'f')

    def number(self, value, least=0):
        """A plain number (a usage, a count of days) the mail has, as text."""
        try:
            value = Decimal(str(value).replace(' ', ''))
        except InvalidOperation:
            return None
        return format(value.normalize(), 'f') if value.is_finite() and least < value < 10 ** 9 and value in self.numbers else None

    def currency(self, code):
        code = str(code or '').strip().upper()
        if code not in CODES:
            return None
        if re.search(rf'(?<![A-Z]){code}(?![A-Z])', self.text):
            return code
        return code if any(code in codes.split() and self._sign(sign) for sign, codes in SIGNS.items()) else None

    def _sign(self, sign):
        if not sign[0].isalpha() or not sign.isascii():
            return sign.casefold() in self.folded
        return bool(re.search(rf'(?:(?<![^\W\d_]){re.escape(sign)}\.?\s?\d|\d\s?{re.escape(sign)}(?![^\W\d_]))', self.text, re.I))

    def reference(self, value, least=3, most=40):
        """An order, invoice, customer, tracking or serial number as the mail writes it, else None. It has a digit."""
        value = flat(value, most)
        key = bare(value)
        return value if least <= len(key) and any(c.isdigit() for c in key) and key in self.bare else None

    def name(self, value, size=120):
        """A name whose words stand in the mail in that order, else None."""
        value = flat(value, size)
        words = _WORD.findall(plain(value).casefold())
        if not words or not any(len(w) > 1 or not w.isascii() for w in words):
            return None
        return value if ' ' + ' '.join(words) + ' ' in self.words or ''.join(words) in self.words.replace(' ', '') and not value.isascii() else None

    def day(self, value, sent, before=400, after=400, soon=0):
        """A day the mail names ('2026-12-02'), else None: its day of the month stands there, and it is within `before`
        days before and `after` days after the mail. soon: a day that close to the mail also counts without its number
        ("tomorrow", "Friday")."""
        try:
            found = dt.date.fromisoformat(str(value or '')[:10])
        except ValueError:
            return None
        away = (found - sent).days
        if not -before <= away <= after:
            return None
        return found.isoformat() if found.day in self.days or 0 <= away <= soon else None


def months_on(day, months):
    """The same day so many months later, or that month's last day."""
    year, month = divmod(day.year * 12 + day.month - 1 + months, 12)
    for last in (day.day, 30, 29, 28):
        try:
            return dt.date(year, month + 1, last)
        except ValueError:
            continue
