"""Whether a mail really says it: the amounts, numbers, days and names the small model read, held against the mail's own
text, in any language. What isn't there is left out, never guessed."""
import datetime as dt
import functools
import json
import re
import unicodedata
from decimal import Decimal, InvalidOperation
from pathlib import Path

# What a currency looks like in a mail besides its code. A sign several countries share stands for each of them.
SIGNS = {
    '€': 'EUR', '£': 'GBP', '$': 'USD CAD AUD NZD SGD HKD MXN TWD ARS CLP COP', '¥': 'JPY CNY', '円': 'JPY', '元': 'CNY TWD', '₹': 'INR',
    '₩': 'KRW', '원': 'KRW', '₺': 'TRY', 'TL': 'TRY', '₽': 'RUB', '₪': 'ILS', '₴': 'UAH', '฿': 'THB', '₫': 'VND', '₱': 'PHP', 'R$': 'BRL',
    'zł': 'PLN', 'Kč': 'CZK', 'Ft': 'HUF', 'lei': 'RON', 'лв': 'BGN', 'kr': 'SEK NOK DKK ISK', 'Fr.': 'CHF', 'SFr': 'CHF', 'RM': 'MYR', 'Rp': 'IDR',
    'د.إ': 'AED', 'ر.س': 'SAR', 'NT$': 'TWD', 'euro': 'EUR', 'US$': 'USD', 'CA$': 'CAD', 'C$': 'CAD', 'A$': 'AUD', 'AU$': 'AUD', 'NZ$': 'NZD',
    'HK$': 'HKD', 'S$': 'SGD', 'MX$': 'MXN',
}
WORDS = {'Fr.'}  # a sign that is an ordinary word or abbreviation too: it says nothing by itself
SHARED = {sign: codes.split() for sign, codes in SIGNS.items() if ' ' in codes}  # what stands in a total's place when the mail doesn't say which
# The currency a sign stands for, by the country in the seller's own address or VAT number
COUNTRIES = {
    'USD': r'\busa\b|\bu\.s\.a\.|united states|\b[a-z]{2} \d{5}(?:-\d{4})?\b', 'CAD': r'\bcanada\b|\b[a-z]\d[a-z] \d[a-z]\d\b', 'AUD': r'\baustralia\b|\b(?:nsw|vic|qld|act|tas) \d{4}\b',
    'NZD': r'new zealand|aotearoa', 'SGD': r'\bsingapore\b', 'HKD': r'hong kong', 'MXN': r'\bm[eé]xico\b', 'TWD': r'\btaiwan\b|台灣|台湾|臺灣', 'ARS': r'\bargentina\b',
    'CLP': r'\bchile\b', 'COP': r'\bcolombia\b', 'JPY': r'\bjapan\b|日本|東京|大阪', 'CNY': r'\bchina\b|中国|中國', 'SEK': r'\bsweden\b|\bsverige\b|\bse\d{12}\b',
    'NOK': r'\bnorway\b|\bnorge\b|\bnoreg\b|\bno ?\d{9} ?mva\b', 'DKK': r'\bdenmark\b|\bdanmark\b|\bdk ?\d{8}\b', 'ISK': r'\biceland\b|\bísland\b',
}
CODES = frozenset(c for v in SIGNS.values() for c in v.split()) | {'CHF', 'ZAR', 'KWD', 'BHD', 'QAR', 'EGP', 'MAD'}
ZERO = '0.00'  # an amount that is known and nothing: never the same as one nobody could read
_IBAN = re.compile(r'(?<![A-Z0-9])[A-Z]{2}\d{2}(?: ?[A-Z0-9]{4}){2,7}(?: ?[A-Z0-9]{1,3})?(?![A-Z0-9])')
_NUMBER = re.compile(r"\d{1,3}(?:[ '’]\d{3})+(?:[.,]\d{1,2})?(?!\d)")  # groups of three with a space or an apostrophe
_PLAIN = re.compile(r'\d+(?:[.,]\d+)*')
# A reference: capitals and digits with at least three digits, or five digits and more. Never part of an amount, a day or an address
REFERENCE = re.compile(r'(?<![\w.,:/@+-])#?(?=[A-Z0-9/-]*\d{3})(?!\d{1,4}[/-]\d{1,2}[/-]\d{1,4}(?!\d))(?:[A-Z0-9][A-Z0-9/-]{5,30}|\d{5})(?![\w@]|[.,:]\d)')
_MEASURED = re.compile(r'^\s?(?:%|[^\W\d_]{1,3}[²³\d]|[a-z]{1,2}[A-Z][a-z]?(?![^\W\d_])|[A-Z]{1,2}(?![^\W\d_])|[A-Z]{2}[a-z](?![^\W\d_]))')  # behind a number, a share or a unit: %, m3, kWh, GB
THREE = re.compile(r'(?<![A-Z])(?:KWD|BHD|OMR|JOD|TND|LYD|IQD)(?![A-Z])|د\.\s?[كبتأا]|\bDT\b|\bKD\b')  # currencies with three decimals
_WORD = re.compile(r'[^\W_]+')


_BESIDE = '|'.join(re.escape(x) for x in sorted((*SIGNS, *CODES), key=len, reverse=True))
_SPELLED = {x.casefold(): x for x in (*CODES, *SIGNS)}
WORDS_PLAIN = {x.casefold().rstrip('.') for x in WORDS}
_CURRENCY, _SENTENCE = re.compile(_BESIDE, re.I), tuple('.!?…。！？।؟')
_BEFORE = re.compile(rf'(?<![^\W\d_])(?:{_BESIDE})\.?\W{{0,4}}$', re.I)
_AFTER = re.compile(rf'^\W{{0,4}}(?:{_BESIDE})s?(?![^\W\d_])|^\s?[円元원]', re.I)


@functools.lru_cache(maxsize=1)
def _paid_in():
    return json.loads((Path(__file__).parent / 'country_currencies.json').read_text(encoding='utf-8'))


def meant(sign, own):
    """The currencies a shared sign can be by the seller's country: for a dollar only the US one or the owner's own (`own`), a krona or yen is what that country pays with."""
    return {own, 'USD'} & set(SHARED[sign]) if sign == '$' else set(SHARED[sign])


def paid_in(country):
    """The currency a country pays with (CLDR, scripts/currency_names.py), or None. A VAT number has its own letters for two."""
    country = str(country or '').upper()
    return _paid_in().get({'EL': 'GR', 'XI': 'GB'}.get(country, country))


@functools.lru_cache(maxsize=1)
def _names():
    """({a currency's name or own sign: its code}, what stands right before an amount, right after it). Names from CLDR in the
    app's languages and those of the countries that pay with it (scripts/currency_names.py); one that several currencies
    share ("dirham", "krone") isn't there, nor is a sign that several do."""
    held = json.loads((Path(__file__).parent / 'currency_names.json').read_text(encoding='utf-8'))
    of = {name: code for code, names in held.items() for name in names}
    of |= {plain(sign).casefold().rstrip('.'): codes for sign, codes in SIGNS.items() if sign not in SHARED} | {code.casefold(): code for code in {*held, *CODES}}
    each = '|'.join(re.escape(x) for x in sorted(of, key=len, reverse=True))
    return of, re.compile(rf'(?<![^\W\d_])({each})[\s.:]{{0,2}}$'), re.compile(rf'^[\s.]{{0,2}}({each})(?![^\W\d_])')


def tells(line):
    """Whether a line has an amount beside a currency or a reference in it."""
    line = plain(line)
    return bool(REFERENCE.search(line)) or any(_BEFORE.search(line[:m.start()]) or _AFTER.search(line[m.end():]) for m in _PLAIN.finditer(line))


def largest(line):
    """The largest amount with cents on a line that names a currency, else 0."""
    line = plain(line)
    return max((float(max(_values(m.group()))) for m in (*_NUMBER.finditer(line), *_PLAIN.finditer(line)) if re.search(r'[.,]\d{2}$', m.group())), default=0)


def flat(text, size=None):
    return ' '.join(str(text or '').split())[:size]


def plain(text):
    """A text as compared: one kind of digit and letter, no case, one space."""
    text = unicodedata.normalize('NFKC', str(text or ''))
    if not text.isascii():
        text = ''.join(str(unicodedata.digit(c)) if c.isdigit() and not c.isascii() and unicodedata.digit(c, None) is not None else c for c in text)
        text = text.replace('\u066b', '.').replace('\u066c', ',')
    return ' '.join(text.split())


def sums_meet(a, b):
    """Whether two sets of (currency, amount) share one: "$24.00" is also what another mail writes as USD 24.00 or CAD 24.00, and an amount
    without any currency ('') that of a mail that says it."""
    if any(not c and t in {y for _, y in other} for one, other in ((a, b), (b, a)) for c, t in one):
        return True

    def wide(sums):
        return {(code, total) for currency, total in sums for code in (currency, *SHARED.get(currency, ()))}
    return bool(wide(a) & wide(b))


def unlisted(name):
    """The sender's own name in the one a mailing list gives its mail ("'Nimbus' via info readers"), in any language: a quoted name with more behind it."""
    text = str(name or '').strip()
    ends = [at for at in (text.find(mark + ' ', 3) for mark in '\'"\u2019\u201d') if at > 0] if text[:1] in tuple('\'"\u2018\u201c') else ()
    return text[1:min(ends)].strip() if ends and len(text[min(ends) + 1:].split()) > 1 else name


_BROKEN = re.compile(r'(?<![^\W_])([^\W\d_]) ([^\W\d_]{2,})')


def mended(name, seen=''):
    """A name without the break a PDF puts behind a wide first letter ("W orkspace"): when `seen`, words between spaces, has it whole, or the
    letter is one that is set apart like that."""
    def whole(m):
        one, rest = m.groups()
        return one + rest if one.isupper() and rest.islower() and (one in 'VWY' or f' {(one + rest).casefold()} ' in seen) else m.group()
    return _BROKEN.sub(whole, name) if name else name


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
        self.lines = [plain(line) for p in parts for line in str(p or '').splitlines()]
        self.folded = self.text.casefold()
        self.words = ' ' + ' '.join(_WORD.findall(self.folded)) + ' '
        self.bare = bare(self.text)
        self.numbers = set()
        for token in (*_NUMBER.findall(self.text), *_PLAIN.findall(self.text)):
            self.numbers |= _values(token)
        self.days = {int(n) for n in re.findall(r'(?<!\d)\d{1,2}(?!\d)', self.text)}
        self.days |= {int(d) for _, _, d in re.findall(r'(?<!\d)(\d{4})(\d{2})(\d{2})(?!\d)', self.text)}

    def _said(self, value, money=False):
        """The model's number. "3.420" is 3420 or 3.42 by the decimal sign this mail's other amounts have; with none to go by an
        amount is 3420 (money has no three decimals but in a few currencies: those stay without one), a number is None."""
        value = re.sub(r'^(\d+),(\d{1,2})$', r'\1.\2', str(value).replace(' ', ''))
        m = re.fullmatch(r'([1-9]\d{0,2})([.,])(\d{3})', value)
        if not m:
            return Decimal(value)
        signs = {sign for sign, _ in re.findall(r'(?<![\d.,])\d+(?:[.,]\d{3})*([.,])(\d{2})(?![\d.,]*\d)', ' '.join(self._money_like()))}
        if THREE.search(self.text) if money else len(signs) != 1:
            raise InvalidOperation
        return Decimal(m[1] + ('.' if signs == {m[2]} and not money else '') + m[3])

    def has_money(self):
        """Whether an amount stands beside a currency, however a language writes either."""
        return next(self._money_like(), None) is not None

    def _money_like(self):
        for m in _PLAIN.finditer(self.text):
            if _BEFORE.search(self.text[max(0, m.start() - 12):m.start()]) or _AFTER.search(self.text[m.end():m.end() + 12]):
                yield m.group()

    def amounts(self):
        """How many numbers look like an amount, for why.py: beside a currency, and with cents."""
        return {'with_currency': len(list(self._money_like())), 'with_cents': sum(bool(re.search(r'[.,]\d{2}$', m.group())) for m in _PLAIN.finditer(self.text))}

    def amount(self, value, zero=False):
        """'1234.50' when the mail has that amount in any way of writing it, else None. zero: nothing at all counts too."""
        try:
            value = self._said(value, True)
        except InvalidOperation:  # copied as the mail writes it: 1.120,00
            found = _values(str(value).strip()) if re.fullmatch(r"\d[\d.,'’ ]*", str(value).strip()) else ()
            if len(found) != 1:
                return None
            value = found.pop()
        if not value.is_finite() or not (0 < abs(value) < 10 ** 9 or zero and not value) or abs(value) not in self.numbers:
            return None
        return format(abs(value).quantize(Decimal('0.01')), 'f')

    def comes_to_nothing(self):
        """Whether every amount with cents beside a currency is zero: "nothing left to pay" under a bill of 49.00 isn't a bill of nothing."""
        return not any(re.search(r'[.,]\d{2}$', token) and max(_values(token)) for token in self._money_like())

    def lone(self, value, refs=(), rows=False):
        """money(), in a mail that names no currency anywhere."""
        return None if self.has_money() else self.money(value, refs, True, rows)

    def ibans(self):
        """The countries of the bank accounts it names, by numbers that check out."""
        out = set()
        for m in _IBAN.finditer(self.text):
            groups = m.group().split(' ')
            for n in range(len(groups), 0, -1):  # a word in capitals may stand right behind it
                one = ''.join(groups[:n])
                if 15 <= len(one) <= 34 and int(''.join(str(int(c, 36)) for c in one[4:] + one[:4])) % 97 == 1:
                    out.add(one[:2])
                    break
        return out

    def sellers(self, seller, buyers=()):
        """Whether an address or VAT number stands in the mail, and not right behind the name of who it is billed to."""
        words = ' ' + ' '.join(_WORD.findall(plain(seller).casefold())) + ' '
        at = self.words.find(words) if len(words) > 6 else -1
        near = self.words[max(0, at - 120):at + len(words)] if at >= 0 else ''
        return bool(near) and not any(b and ' ' + ' '.join(_WORD.findall(plain(b).casefold())) + ' ' in near for b in buyers)

    def money(self, value, refs=(), zero=False, rows=False):
        """amount(), only where the mail writes it as money: beside a currency, or as the one amount with cents on its line.
        Never a number that is one of the mail's own references (refs). rows: also in a row with others, for a utility's bill that names the currency
        once, above them or at the end, but no share or what was used ("312,40 kWh"). In a shop's row they are what each thing costs."""
        value = self.amount(value, zero and self.comes_to_nothing())
        if value is None:
            return None
        refs = {bare(r) for r in refs if r}
        for line in self.lines:
            found = [m for pattern in (_NUMBER, _PLAIN) for m in pattern.finditer(line)]
            cents = {m.group() for m in _PLAIN.finditer(line) if re.search(r'[.,]\d{2}$', m.group())}
            for m in found:
                if Decimal(value) not in _values(m.group()) or bare(m.group()) in refs:
                    continue
                if _BEFORE.search(line[:m.start()]) or _AFTER.search(line[m.end():]) or re.search(r'[.,]\d{2}$', m.group()) and (len(cents) == 1 or rows and not _MEASURED.search(line[m.end():])):
                    return value
        return None

    def unnamed(self, value):
        """Whether an amount only stands among others with not a word of what they are: right under each other or in one row, below a whole sentence.
        Below anything else, that may be what they are called."""
        run, before, found = set(), '', False
        for line in (*filter(None, self.lines), 'end'):
            here = {v for m in _PLAIN.finditer(line) for v in _values(m.group())}
            if here and not re.search(r'[^\W\d_]', _CURRENCY.sub('', line)):
                run |= here
                continue
            if Decimal(value) in run:
                if len(run) < 2 or before[-1:] not in _SENTENCE:
                    return False
                found = True
            if Decimal(value) in here:
                return False
            run, before = set(), line
        return found

    def number(self, value, least=0):
        """A plain number (a usage, a count of days) the mail has, as text."""
        try:
            value = self._said(value)
        except InvalidOperation:
            return None
        return format(value.normalize(), 'f') if value.is_finite() and least < value < 10 ** 9 and value in self.numbers else None

    def currency(self, code, seller='', buyers=(), land=None, own=''):
        """The code of the mail's amounts, going by the mail alone: the code itself in it, a sign only one currency has,
        or for a sign several share ("$", "kr") a code beside another amount or the country in the seller's own address or
        VAT number (`seller`, as the mail writes it). Nothing of those: the sign as written, never a guess. None without
        either. own: the currency of the owner's own country: only there does the seller's country say which dollar it is, as a company
        that writes "$" to a customer abroad nearly always means another. buyers: names an address must not belong to. land: the currency of the country that address is in, as papers._land found it."""
        code = str(code or '').strip()
        if code.upper() in CODES and re.search(rf'(?<![A-Z]){code.upper()}(?![A-Z])', self.text):
            return code.upper()
        sure = {codes for sign, codes in SIGNS.items() if sign not in SHARED and self._sign(sign)}
        if code.upper() in sure:
            return code.upper()
        shared = [sign for sign in SHARED if self._sign(sign)]
        named = [sign for sign in shared if code.casefold().rstrip('.') == sign.casefold() or code.upper() in SHARED[sign]]
        if not named and (code.upper() in CODES or len(sure) + len(shared) != 1):
            return None
        if not named and sure:
            return sure.pop()
        sign = (named or shared)[0]
        beside = {c for c in SHARED[sign] if re.search(rf'(?<![A-Z]){c}\s?\W?\s?\d|\d\s?{c}(?![A-Z])', self.text)}
        if len(beside) == 1:
            return beside.pop()
        seller, of = plain(seller).casefold(), meant(sign, own)
        if self.sellers(seller, buyers):
            there = {c for c in SHARED[sign] if re.search(COUNTRIES[c], seller)}
            if len(there) == 1:
                return next(iter(there & of), sign)
        return land if land in of else sign

    def beside(self, value):
        """What stands right beside this amount: codes, and signs that several currencies share as they are. "Fr." is also Friday and a
        title, so it is only itself."""
        of, before, after = _names()
        out, value = set(), Decimal(value)
        for line in self.lines:
            for m in (m for pattern in (_NUMBER, _PLAIN) for m in pattern.finditer(line)):
                if value not in _values(m.group()):
                    continue
                for near in (_BEFORE.search(line[:m.start()]), _AFTER.search(line[m.end():])):
                    if near and (sign := _CURRENCY.search(near.group())):
                        sign = _SPELLED[sign.group().casefold()]
                        out.add(sign if sign in SHARED or sign in WORDS else SIGNS.get(sign, sign))
                out |= {of[x[1]] for x in (before.search(line[:m.start()].casefold()), after.search(line[m.end():].casefold())) if x and x[1].rstrip('.') not in WORDS_PLAIN}
        return out

    def vouched(self, value, code, own=''):
        """The currency of an amount read as `code`: that one when it is the owner's own (`own`), or the mail has it beside this very amount or as the one
        currency it names anywhere; else the sign beside it as written, or '' when nothing says it. A foreign one is never taken from less."""
        if not code or code == own or code in SHARED:
            return code
        near = self.beside(value)
        codes = {c for c in CODES if re.search(rf'(?<![A-Z]){c}(?![A-Z])', self.text)}
        if code in near or any(code in meant(s, own) for s in near if s in SHARED) or code in codes and (near & {s for s in SHARED if code in SHARED[s]} or not near - WORDS and codes == {code}):
            return code
        if near - WORDS:
            return next(iter(near)) if len(near) == 1 else ''
        signs = {SIGNS[s] for s in SIGNS if not s[0].isalpha() and s not in SHARED and s in self.text}
        return code if signs == {code} and not codes - {code} else ''

    def named(self, value, code, refs=()):
        """(the amount, its currency) when the mail has it with the currency's name or own sign right beside it ("1.590
        baht"), the same one wherever it does, and `code` (the model's word for it) isn't another currency's; else None."""
        value = self.amount(value)
        if value is None:
            return None
        of, before, after = _names()
        refs, code, beside = {bare(r) for r in refs if r}, plain(code).casefold().rstrip('.'), set()
        for line in (line.casefold() for line in self.lines):
            for m in (m for pattern in (_NUMBER, _PLAIN) for m in pattern.finditer(line)):
                if Decimal(value) not in _values(m.group()) or bare(m.group()) in refs:
                    continue
                first = before.search(line[:m.start()])
                if first and re.search(r'\d[\s.]{0,2}$', line[:first.start()]):
                    first = None  # it belongs to the amount before it
                beside |= {of[x[1]] for x in (first, after.search(line[m.end():])) if x}
        if len(beside) != 1 or of.get(code, next(iter(beside))) not in beside or code.upper() in SHARED:
            return None
        return value, beside.pop()

    def _sign(self, sign):
        if sign == '$':  # not the end of "US$" or "R$"
            return bool(re.search(r'(?<![A-Za-z])\$', self.text))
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
