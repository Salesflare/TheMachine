"""A street address in a signature, taken apart: plain code and one row of data per country, no model
(docs/intelligence.md, "Email signatures").

The place line comes first: a postal code in a country's shape with the city beside it. The country is the one written, else the
only one with that shape, else where the phone numbers and then the website point. Two that disagree, or a line that doesn't
fit its country, is not taken apart: its line is kept whole."""
import re

from machine.sources import detail_rules

LAYER = 0  # text and countries, plain code (a leaf)

STATES = {
    'US': 'AL AK AZ AR CA CO CT DE DC FL GA HI ID IL IN IA KS KY LA ME MD MA MI MN MS MO MT NE NV NH NJ NM NY NC ND OH OK OR PA RI SC SD TN TX UT VT VA WA WV WI WY PR',
    'CA': 'AB BC MB NB NL NS NT NU ON PE QC SK YT', 'AU': 'ACT NSW NT QLD SA TAS VIC WA',
    'BR': 'AC AL AP AM BA CE DF ES GO MA MT MS MG PA PB PR PE PI RJ RN RS RO RR SC SP SE TO'}
CITY = r"[^\W\d_][^\d,;|]{0,58}?"
UK = r'[A-Z]{1,2}\d[A-Z\d]?\s?\d[A-Z]{2}'


def _state(country):
    return '(?P<region>' + '|'.join(STATES[country].split()) + ')'


def _before(code, prefix=''):
    return rf'(?:{prefix}[-\s])?(?P<postal>{code})[,\s]\s*(?P<city>{CITY})'


# country: (its place line, whether the number stands before the street)
SHAPES = {
    'BE': (_before(r'[1-9]\d{3}', 'BE?'), False), 'NL': (_before(r'[1-9]\d{3}\s?[A-Z]{2}', 'NL'), False),
    'DE': (_before(r'\d{5}', 'DE?'), False), 'FR': (_before(r'\d{5}', 'FR?') + r'(?:\s+cedex(?:\s\d+)?)?', True),
    'ES': (_before(r'[0-5]\d{4}', 'ES?') + r'(?:\s*\((?P<region>[^()\d]+)\)|,\s*(?P<region2>[^,\d]+))?', False),
    'IT': (_before(r'\d{5}', 'IT?') + r'(?:\s*\(?(?P<region>[A-Z]{2})\)?)?', False),
    'PL': (_before(r'\d{2}-\d{3}', 'PL'), False), 'PT': (_before(r'\d{4}-\d{3}', 'PT?'), False),
    'AT': (_before(r'[1-9]\d{3}', 'AT?'), False), 'CH': (_before(r'[1-9]\d{3}', 'CH') + r'(?:\s+(?P<region>[A-Z]{2}))?', False),
    'LU': (_before(r'[1-9]\d{3}', 'LU?'), True), 'DK': (_before(r'[1-9]\d{3}', 'DK'), False), 'NO': (_before(r'\d{4}', 'NO?'), False),
    'SE': (_before(r'[1-9]\d{2}\s?\d{2}', 'SE?'), False), 'FI': (_before(r'\d{5}', 'FIN?'), False), 'CZ': (_before(r'\d{3}\s?\d{2}', 'CZ'), False),
    'GB': (rf'(?:(?P<city>{CITY})(?:,\s*(?P<region>{CITY}))?[,\s]\s*)?(?P<postal>{UK})', True),
    'IE': (rf'(?P<city>{CITY}(?:\s\d{{1,2}}W?)?)(?:,\s*(?P<region>(?:Co\.?|County)\s[^\W\d]+))?[,\s]\s*(?P<postal>[AC-FHKNPRTV-Y]\d[\dW]\s?[0-9AC-FHKNPRTV-Y]{{4}})', True),
    'US': (rf"(?P<city>{CITY}),?\s+{_state('US')}\.?,?\s+(?P<postal>\d{{5}}(?:-\d{{4}})?)", True),
    'CA': (rf"(?P<city>{CITY}),?\s+\(?{_state('CA')}\)?,?\s+(?P<postal>[A-Z]\d[A-Z]\s?\d[A-Z]\d)", True),
    'AU': (rf"(?P<city>{CITY}),?\s+{_state('AU')},?\s+(?P<postal>\d{{4}})", True),
    'IN': (rf'(?P<city>{CITY})\s*[-–,\s]\s*(?P<postal>[1-9]\d{{2}}\s?\d{{3}})(?:,\s*(?P<region>{CITY}))?', True),
    'BR': (rf"(?P<city>{CITY})\s*[-–/,]\s*{_state('BR')}(?:\s*[-–,]?\s*(?:CEP:?\s*)?(?P<postal>\d{{5}}-?\d{{3}}))?|(?:CEP:?\s*)?(?P<postal2>\d{{5}}-\d{{3}})[\s,–-]+(?P<city2>{CITY})\s*[-–/,]\s*(?P<region2>[A-Z]{{2}})", False),
}
ONLY = ('GB', 'CA', 'NL', 'PT', 'PL', 'IE', 'US', 'AU', 'BR')  # a shape no other country here has
_PLACE = {c: re.compile(shape, re.I if c in ('FR', 'IE') else 0) for c, (shape, _) in SHAPES.items()}
NAMES = {
    'BE': 'belgium belgië belgie belgique belgien', 'NL': 'netherlands|the netherlands|nederland|pays-bas|niederlande|holland', 'DE': 'germany deutschland allemagne duitsland',
    'FR': 'france frankrijk frankreich', 'ES': 'spain españa espana', 'IT': 'italy italia italië italie italien', 'PL': 'poland polska', 'PT': 'portugal', 'AT': 'austria österreich oostenrijk',
    'CH': 'switzerland schweiz suisse svizzera', 'LU': 'luxembourg luxemburg', 'DK': 'denmark danmark', 'NO': 'norway norge', 'SE': 'sweden sverige', 'FI': 'finland suomi',
    'CZ': 'czechia|czech republic|česko|česká republika', 'GB': 'united kingdom|uk|u.k.|england|scotland|wales|great britain|northern ireland', 'IE': 'ireland éire',
    'US': 'united states|united states of america|usa|u.s.a.|us', 'CA': 'canada', 'AU': 'australia', 'IN': 'india', 'BR': 'brazil brasil', 'JP': 'japan 日本', 'KR': 'korea|south korea|대한민국',
    'CN': 'china 中国', 'RU': 'russia россия'}
COUNTRY = {name: code for code, names in NAMES.items() for name in names.split('|' if '|' in names else ' ')}
NUMBER = r'\d{1,5}(?:\s?(?:bis|ter|quater)\b|\s?[a-zA-Z](?![^\W\d_]))?(?:[-/–](?:\d{1,4}[a-zA-Z]?|[a-zA-Z])(?![^\W\d_]))*'
BESIDE = re.compile(r'^(?P<street>[^\W\d_][^,:]{0,100}?),?\s{1,3}(?:n[ro]?[.°º]{0,2}\s?)?(?P<number>' + NUMBER + r')(?!\s+(?:de|di)\b)(?P<rest>(?:[\s,–-].*)?)$')
FIRST = re.compile(r'^(?P<number>\d{1,5}(?:\s?(?:bis|ter|quater)\b|[a-zA-Z](?![^\W\d_]))?(?:[-/–]\d{1,4}[a-zA-Z]?)?),?\s+(?P<street>[^\W\d_][^,:]*?)(?P<rest>(?:,|\s-\s).*)?$')
JAPAN = re.compile(r'〒? ?(?P<postal>\d{3}-\d{4}) ?(?P<region>東京都|北海道|(?:京都|大阪)府|[^\s\d]{2,3}県) ?(?P<city>(?<=都)[^\s\d]{1,5}?区|[^\s\d]{1,8}?[市町村区]) ?(?P<street>[^\d]*)(?P<number>\d+(?:[-−丁目番地号の]*\d+)*号?)?(?P<rest>.*)')


def country_named(text):
    return COUNTRY.get(' '.join(str(text or '').casefold().split()).strip(' .()'))


def pieces(lines):
    """A signature's lines in the parts a bar, bullet or dash makes."""
    return [p.strip(' -–') for line in lines for p in re.split(r'[|•·;‧▪]| [–—] ', line) if p.strip(' -–')]


def _place(text, near):
    """(country, its match) of a place line, by the country written after it, the shape, then near. None when two could be."""
    head, _, last = text.rpartition(',')
    named = country_named(last) or (last.strip() if last.strip() in SHAPES and re.search(r'\d', head) else None)
    if named:
        text = head.strip()
    elif not head and (m := re.fullmatch(r'(\S.{0,120}) \(?([^\W\d]{2,20})\)?', text)) and country_named(m[2]):
        named, text = country_named(m[2]), m[1]
    found = {c: m for c, shape in _PLACE.items() if (m := shape.fullmatch(text))}
    if named:
        return (named, found[named]) if named in found else None
    only = [c for c in ONLY if c in found]
    prefix = re.match(r'([A-Z]{1,3})[-\s]\d', text)
    if prefix and (own := [c for c in found if prefix[1] in (c, c[:1], c + 'N')]):
        only = [c for c in own if c == prefix[1]] or [c for c in own if c in near] or own
    left = only or [c for c in near if c in found]
    return (left[0], found[left[0]]) if left and (len(only) == 1 or not only or left[0] in near) else None


def _parts(match):
    got = {k: v for k, v in match.groupdict().items() if v}
    for k in ('postal', 'city', 'region'):
        if got.get(k + '2'):
            got.setdefault(k, got.pop(k + '2'))
    if got.get('city'):
        got['city'] = re.split(r'\s-\s', got['city'])[-1]  # the district before it
    return {k: got[k].strip(' ,-') for k in ('postal', 'city', 'region') if got.get(k)}


def _street(line, first):
    """{'street', 'number'} of what stands before a place, or None. The number on the side its country puts it goes before one on the
    other side ("1420 Alder St, Suite 200"); a unit stands before the street where the number comes first, else after it."""
    line = re.split(r':\s+|\s>\s', line)[-1]  # "Office 2: " is no street
    heads = [rest.strip(' ,') for _, rest in _heads(line)]
    for shape, order in ((FIRST, heads[::-1]), (BESIDE, heads)) if first else ((BESIDE, heads), (FIRST, heads[::-1])):
        for text in order:
            m = shape.match(text)
            if m and not re.search(r'\d{5,}', m['street']) and not re.fullmatch(r'n[ro]?[.°º]*', m['street'], re.I) and not detail_rules.BOX.search(m['street'].lower()):
                return {'street': re.split(r'\s-\s', m['street'])[-1].strip(' ,'), 'number': m['number'].strip()}
    return None


def japanese(text):
    m = JAPAN.search(text)
    if not m:
        return None
    parts = {k: v.strip() for k, v in m.groupdict().items() if v and v.strip() and k != 'rest'}
    return {'line': text.strip(), 'country': 'JP', **parts}


def _heads(line):
    """(what stands before, the rest) at every comma or dash of a line, the longest rest first."""
    return [('', line)] + [(line[:m.start()], line[m.end():]) for m in re.finditer(r', ?|: | [->] ', line)]


def find(lines, near=()):
    """[{'line', 'street', 'number', 'postal', 'city', 'region', 'country'}] of every address these lines clearly have.
    near: the countries the phone numbers and the website point to, the strongest first."""
    out, last = [], -1
    lines = pieces(lines)
    for at, line in enumerate(lines):
        if '〒' in line or JAPAN.search(line):
            found = japanese(line if re.sub(r'[〒\d\s-]', '', line) else ' '.join(lines[at:at + 2]))
            if found:
                out.append(found)
                last = at
            continue
        for head, rest in _heads(line):
            got, tail = _place(rest, near), at
            if not head and at + 1 < len(lines) and (named := country_named(lines[at + 1])):
                got, tail = got if got and got[0] == named else _place(rest + ', ' + lines[at + 1], near), at + 1
            if got:
                break
        else:
            continue
        country, match = got
        first, begin, parts = SHAPES[country][1], at, _parts(match)
        if not head and not parts.get('city') and at - 1 > last and not re.search(r'\d', lines[at - 1]):
            begin, parts['city'] = at - 1, lines[at - 1]  # the city on a line of its own
        street = _street(head, first) if head else None
        while not street and begin - 1 > last and at - begin < 3 and not any(_place(x, near) for _, x in _heads(lines[begin - 1])):
            begin -= 1
            street = _street(lines[begin], first)
        if not street:
            continue  # a place alone, or one this can't read
        if country == 'BR' and not parts.get('postal') and tail + 1 < len(lines) and (code := re.fullmatch(r'(?:CEP:?\s*)?(\d{5}-?\d{3})', lines[tail + 1])):
            parts['postal'], tail = code[1], tail + 1
        out.append({'line': ', '.join(lines[begin:tail + 1]), **street, **parts, 'country': country})
        last = tail
    return out
