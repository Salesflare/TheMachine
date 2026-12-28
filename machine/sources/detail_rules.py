"""Which of what the sources say about someone counts (docs/intelligence.md, "Which one counts"): plain code, no model.
The order: the owner's word, their own words, a record about them, a look-up; within one of these the value that changed last
at its source, not the one read last; else the company of the address they write from, what more kinds of source say, and
what was first heard later. Still equal is undecided, which their page shows as it is. The order things were read in on one
day never matters. tests/detail_cases.txt has the cases."""
import json
import re
import unicodedata

from machine import phone_numbers

LAYER = 0  # comparing values (a leaf)
OWNER = 3
BOTH = frozenset({'phone', 'email', 'address', 'website', 'linkedin_url', 'x', 'picture'})  # two different ones are both right
SHOWN_UNDECIDED = frozenset({'birthday', 'title', 'company', 'location'})
# After "Not right" only something newer comes up: an older value was replaced elsewhere already, so it isn't today's
FADES = frozenset({'title', 'company', 'location'})
# Copies of one another agree by themselves: they count once
FAMILY = {'leaddelta': 'linkedin', 'linkedin_catch_up': 'linkedin', 'linkedin_mail': 'linkedin', 'google_calendar': 'google'}
LEGAL = frozenset('inc incorporated corp corporation co company ltd limited llc llp plc gmbh ag kg ug ohg mbh bv nv bvba vof cv sprl srl srls sa sas sasu sarl '
                  'spa snc sl slu lda ltda eireli ab as oy aps pty pte kk ооо зао оао ао ип'.split())
LEGAL_ASIAN = re.compile('株式会社|有限会社|合同会社|股份有限公司|有限责任公司|有限公司|주식회사|유한회사')
AND = frozenset({'and', 'en', 'und', 'et', 'y', 'e', 'и'})
BOX = re.compile(r'\b(p\.? ?o\.? ?box|postbus|postfach|boite postale|bp|apartado|casella postale)\b')


def plain(text):
    """The text without accents or capitals."""
    text = unicodedata.normalize('NFKD', str(text or '').casefold())
    return unicodedata.normalize('NFKC', ''.join(c for c in text if not unicodedata.combining(c) or '\u3099' <= c <= '\u309a'))


def words(text):
    return re.findall(r'\w+', plain(text))


def company_key(value):
    text = plain(value).strip()
    if re.fullmatch(r'[a-z0-9-]+(\.[a-z0-9-]+)*\.[a-z]{2,}', text):
        text = text.split('.')[0]  # its site's name
    text = re.sub(r'\b(\w)\.(?=\w\b)', r'\1', LEGAL_ASIAN.sub(' ', text))  # B.V. is BV
    found = words(text)
    kept = [w for i, w in enumerate(found) if w not in AND or i in (0, len(found) - 1)]
    while len(kept) > 1 and kept[-1] in LEGAL:
        kept.pop()
    while len(kept) > 1 and kept[0] in LEGAL:
        kept.pop(0)
    return ' '.join(kept)


def _link(value):
    text = re.sub(r'^https?://(www\.)?', '', plain(value).strip()).split('?')[0].rstrip('/')
    return re.sub(r'^[a-z]{2,3}\.(?=linkedin\.com/)', '', text)


def _key(field, value, code):
    if field == 'phone':
        return phone_numbers.phone(value, code) or ''.join(filter(str.isdigit, value))
    if field == 'birthday':
        return value[-5:]
    if field == 'company':
        return company_key(value)
    if field in ('website', 'linkedin_url'):
        return _link(value)
    if field == 'email':
        return unicodedata.normalize('NFC', value.strip().casefold())
    if field == 'x':
        return value.casefold().lstrip('@')
    return value if field in ('picture', 'timezone') else ' '.join(words(value))


def _parts(place):
    return [p for p in (' '.join(words(part)) for part in str(place).split(',')) if p]


def _address(value):
    """(postal code, country, number, the street's words, all its words) of an address as kept, JSON or a line."""
    try:
        found = json.loads(value)
    except ValueError:
        found = {'line': value}
    line = str(found.get('line') or '')
    postal, country = str(found.get('postal') or ''), str(found.get('country') or '').upper()
    street = str(found.get('street') or line).replace(postal, ' ') if postal else str(found.get('street') or line)
    pieces = [plain(p).strip() for p in street.split(',') if p.strip()]
    at = next((i for i, p in enumerate(pieces) if re.search(r'\d', p)), None)
    number, near = '', []
    if at is not None:
        number = re.sub(r'\s', '', re.search(r'\d+(?:[-/]\d+)*(?:\s?[a-z]\b)?', pieces[at]).group())
        near = [w for w in words(pieces[at]) if not w[0].isdigit()] or [w for p in pieces[at + 1:at + 2] for w in words(p)]
        number += 'box' if BOX.search(pieces[at]) else ''
    postal = re.sub(r'[\s-]', '', plain(postal))
    return postal[:5] if country == 'US' else postal, country, number, near, words(line)


def _same_address(a, b):
    a, b = _address(a), _address(b)
    if a[4] == b[4]:
        return True
    if not a[0] or a[0] != b[0] or a[2] != b[2] or a[1] and b[1] and a[1] != b[1]:
        return False
    return not a[3] or not b[3] or any(x == y or len(x) > 3 and len(y) > 3 and x[:4] == y[:4] for x in a[3] for y in b[3])


def same(field, a, b, code=None):
    """The same detail, however it is written. code: the owner's calling code, for a number without its own."""
    if a == b:
        return True
    if not a or not b:
        return False
    if field == 'address':
        return _same_address(a, b)
    if field == 'location':
        a, b = _parts(a), _parts(b)
        return bool(a and b) and (set(a) <= set(b) or set(b) <= set(a))
    return _key(field, a, code) == _key(field, b, code)


def not_right(field, value, wrong, code=None):
    """Whether the owner said "Not right" to this value (wrong: what they said it to). Another city in the same country isn't."""
    return any(same(field, value, w, code) and (field != 'location' or _parts(value)[:1] == _parts(w)[:1]) for w in wrong)


def groups(field, rows, code=None):
    """The rows that say the same, together."""
    out = []
    order = (lambda r: (-len(_parts(r['value'])), -r['rank'], r['value'], r['source'])) if field == 'location' else (lambda r: (-r['rank'], r['source'], r['value']))
    for row in sorted(rows, key=order):
        group = next((g for g in out if same(field, g[0]['value'], row['value'], code)), None)
        if group is None:
            out.append([row])
        else:
            group.append(row)
    return out


def changed_on(row):
    """The day its source changed it to this; '' where this is all the source ever said, or it only followed another's. A
    source can say itself that it is new (how: moved, machine/people/job_news.py)."""
    changed = str(row.get('changed_at') or '')[:10]
    return changed if changed > str(row['first_at'])[:10] or changed and (row['rank'] >= OWNER or row.get('how') == 'moved') else ''


def said_on(row):
    """The day its source last said something else, as far as is known."""
    return str(row.get('changed_at') or row['first_at'])[:10]


def _first(group):
    return min((str(r['first_at'])[:10] for r in group if r.get('changed_at')), default='')


def _best(field, group):
    """The row whose value is shown for a group: the owner's as it is; the fullest place; else the highest rank's."""
    top = max(r['rank'] for r in group)
    if field == 'location' and top < OWNER:
        return min(group, key=lambda r: (-len(_parts(r['value'])), -r['rank'], r['source'], r['value']))
    if field == 'birthday':
        for rank in sorted({r['rank'] for r in group}, reverse=True):
            years = {}
            for r in group:
                if r['rank'] == rank and r['value'][:1] not in ('-', ''):
                    years.setdefault(r['value'], set()).add(FAMILY.get(r['source'], r['source']))
            most = max(map(len, years.values()), default=0)
            found = [v for v, by in years.items() if len(by) == most]
            if len(found) == 1:
                return min((r for r in group if r['value'] == found[0]), key=lambda r: (-r['rank'], r['source']))
            if found:  # two years: the day alone
                row = min((r for r in group if r['rank'] == rank), key=lambda r: r['source'])
                return {**row, 'value': '-' + row['value'][-6:]}
    return min((r for r in group if r['rank'] == top), key=lambda r: (not r.get('changed_at'), r['source'], r['value']))


def judge(field, rows, code=None, wrong=(), domains=()):
    """{'kind', 'row', 'rule', 'groups'} of what the sources say of one detail. kind: none, same, both, history (a source
    changed it), one, undecided. row: the one that counts, also when undecided (always the same one then). rule: why.
    groups: the rows that say the same together, the one that counts first. wrong: what the owner said "Not right" to, with
    the day it was said ({value: day}): of a title, company or place, nothing older counts either. domains: of the
    addresses they write from."""
    if field in FADES and isinstance(wrong, dict) and wrong:
        rows = [r for r in rows if r['rank'] >= OWNER or r['rank'] and said_on(r) >= max(wrong.values())]  # a look-up doesn't say how old it is
    found = groups(field, [r for r in rows if r['value'] == '' or not not_right(field, r['value'], wrong, code)], code)
    if not found:
        return {'kind': 'none', 'row': None, 'rule': 'none', 'groups': []}
    top = max(r['rank'] for g in found for r in g)
    left = [g for g in found if any(r['rank'] == top for r in g)]
    kind, rule = 'one', 'owner' if top >= OWNER else 'rank'

    def narrow(score, why, how='one'):
        nonlocal left, kind, rule
        if len(left) > 1 and (most := max(map(score, left))):
            best = [g for g in left if score(g) == most]
            if len(best) < len(left):
                left, kind, rule = best, how, why

    narrow(lambda g: max((str(r['changed_at']) for r in g if r['how'] == 'picked' and r['rank'] == top), default=''), 'picked')
    if field != 'birthday' or top >= OWNER:  # a birthday doesn't change: a source that corrects it says no more than another
        narrow(lambda g: max(changed_on(r) for r in g if r['rank'] == top), 'changed', 'history')
    if field == 'company':
        labels = {company_key(d) for d in domains}
        narrow(lambda g: any(company_key(r['value']).replace(' ', '') in labels for r in g), 'domain')
    narrow(lambda g: len({FAMILY.get(r['source'], r['source']) for r in g}), 'sources')
    if field != 'birthday':
        narrow(_first, 'newest')
    if len(left) > 1 and rule != 'owner':
        kind, rule = 'undecided', 'undecided'
    first = min(left, key=lambda g: (_best(field, g)['source'], _best(field, g)['value']))
    if len(found) == 1:
        kind, rule = 'same', 'owner' if top >= OWNER else 'only'
    elif field in BOTH:
        kind = 'both'
    return {'kind': kind, 'row': _best(field, first), 'rule': rule, 'groups': [first, *(g for g in left if g is not first), *(g for g in found if not any(g is x for x in left))]}
