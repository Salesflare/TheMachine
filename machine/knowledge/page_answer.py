"""The one answer somebody asks a page for (machine/knowledge/page_shape.py): a total, how many, the highest or lowest, the difference of two, the next or last, yes or no, one value, or
the gap between two. The model only says which of these it is, and of which column; the answer is worked out here from the rows on the page each time
it is shown, with what it rests on. What can't be worked out for sure (two currencies, a column without numbers) gives no answer, never a guess."""
import re
from decimal import Decimal

from i18n import t
from machine.graph import describe

HOW = ('count', 'total', 'average', 'highest', 'lowest', 'next', 'last', 'yes', 'value', 'gap', 'difference')
MOST = 4  # answers over one block, and rows one value is shown of
NAMED = 3  # that share a first place, by name
AMOUNT = re.compile(r'([^\d\s.,+-]{0,4})\s?(-?\d{1,3}(?:[.,\u00a0\u202f’\' ]\d{3})+(?:[.,]\d{1,2})?|-?\d{1,12}(?:[.,]\d{1,4})?)\s?([^\d.,]{0,16})')
DAY = re.compile(r'\d{4}-\d\d-\d\d(?:[ T]\d\d:\d\d)?')


class Unclear(ValueError):
    """No answer can be worked out: which column is meant isn't clear, or it holds nothing to go by."""


def wanted(given):
    """An operation's `answer` as a block keeps it: [{how, of}]. None when nothing in it can be used."""
    out = []
    for one in given if isinstance(given, list) else [given]:
        one = dict(how=one) if isinstance(one, str) else one
        if isinstance(one, dict) and one.get('how') in HOW and one['how'] not in [o['how'] for o in out if o['how'] != 'value']:
            out.append({k: v if k == 'how' else ' '.join(str(v).split())[:60] for k, v in one.items() if k in ('how', 'of') and v})
    return out[:MOST] or None


def text(cell):
    """A cell as words, for finding a row by a name."""
    return cell if isinstance(cell, str) else str(cell.get('text', '')) if isinstance(cell, dict) else ''


def amount(cell):
    """(number, what is written before it, after it, decimals, the sign before decimals) of a cell that is one number; None else."""
    if isinstance(cell, dict):
        return (Decimal(str(cell['money'])), 'money', '', 2, '.') if cell.get('money') is not None else None
    found = AMOUNT.fullmatch(cell.strip()) if isinstance(cell, str) and len(cell) < 60 else None
    if not found:
        return None
    bare = re.sub(r'[\u00a0\u202f’\' ]', '', found[2])
    parts = re.split(r'[.,]', bare)
    mark = re.findall(r'[.,]', bare)
    tail = len(parts) > 1 and (len(parts[-1]) != 3 or len(mark) > 1 and mark[-1] != mark[0])  # 3.200 is 3200, as people write it
    number = Decimal(''.join(parts[:-1]) + '.' + parts[-1]) if tail else Decimal(''.join(parts))
    return number, found[1], found[3].strip(), len(parts[-1]) if tail else 0, mark[-1] if tail else ''


def written(number, like):
    """A number worked out, written as the ones it comes from ([amount])."""
    first = like[0]
    if first[1] == 'money':
        return dict(money=float(number))
    decimals = max(a[3] for a in like)
    if number != round(number, decimals):
        decimals = max(decimals, 1)
    whole = f'{round(number, decimals):,.{decimals}f}'
    if ',' in [a[4] for a in like]:
        whole = whole.translate(str.maketrans('.,', ',.'))
    return ' '.join(x for x in ((first[1] if len(first[1]) != 3 else first[1] + ' ') + whole, first[2]) if x)


def column(how, of, columns, rows, whole=False):
    """The place of the column an answer is about: the one named, else the only one that fits."""
    if how in ('next', 'last'):
        fits = [i for i in range(1, len(columns)) if any(DAY.match(text(r[i])) for r in rows)]
    elif how == 'value':
        said = set(re.findall(r'\w{3,}', describe.folded(of or '')))
        found = next((i for i in range(len(columns)) if said & set(re.findall(r'\w{3,}', describe.folded(columns[i])))), None)
        if found is None and said and whole and len(columns) > 2:  # another column than they asked for is a wrong answer
            raise Unclear(f'"of" is one of these columns, as it is written here: {", ".join(columns)}. When none of them says it, leave "answer" out')
        return 1 if found is None else found  # what a table says first of a thing is what it is about
    else:
        cells = [[r[i] for r in rows if r[i] not in ('', None)] for i in range(len(columns))]
        fits = [i for i in range(1, len(columns)) if cells[i] and all(amount(c) for c in cells[i])]
    said = {w for w in re.findall(r'\w{3,}', describe.folded(of or ''))}
    named = [i for i in fits if said & set(re.findall(r'\w{3,}', describe.folded(columns[i])))]
    if len(named) == 1 or len(fits) == 1:
        return (named if len(named) == 1 else fits)[0]
    raise Unclear(f'"of" is one of these columns: {", ".join(columns[i] for i in fits)}' if fits else f'{how} needs a column with {"days" if how in ("next", "last") else "numbers"}; the columns are {", ".join(columns)}')


def one(want, columns, rows, whole, today):
    """[{name, value, rests}] for one answer. whole: the rows are all there are (what The Machine keeps), so that none is a no."""
    how, of = want['how'], want.get('of')
    if how == 'count':
        return [dict(name=t('How many'), value=str(len(rows)), rests='')]
    if how == 'yes':
        if not whole:
            raise Unclear('yes or no only goes with a table of services')
        return [dict(name='', value=t('Yes') if rows else t('No'), rests='')]
    if not rows:
        raise Unclear('there are no rows')
    at = column(how, of, columns, rows, whole)
    if how == 'value':
        there = [r for r in rows if r[at] not in ('', None)]
        if len(there) > 1 and len({text(r[0]) for r in rows}) == 1 and all(DAY.match(text(r[at])) for r in there):  # one thing that comes back: the next time, or the last one
            ahead = [r for r in there if text(r[at])[:10] >= today]
            there = [min(ahead, key=lambda r: text(r[at])) if ahead else max(there, key=lambda r: text(r[at]))]
            return [dict(name=t('Next') if ahead else t('Last'), value=there[0][at], rests=there[0][0])]
        if not there or len(rows) > MOST:
            raise Unclear('value is for a few rows: name them in "where"')
        return [dict(name=columns[at], value=r[at], rests=r[0] if at else '') for r in there]
    if how in ('next', 'last'):
        days = sorted((DAY.match(text(r[at]))[0], n) for n, r in enumerate(rows) if DAY.match(text(r[at])) and (text(r[at])[:10] >= today) == (how == 'next'))
        if not days:
            raise Unclear('no day fits')
        day, n = days[0] if how == 'next' else days[-1]
        return [dict(name=t('Next') if how == 'next' else t('Last'), value=day, rests=rows[n][0])]
    found = [(amount(r[at]), r) for r in rows]
    known = [(a, r) for a, r in found if a]
    if len({(a[1] + a[2]).replace(' ', '').casefold() for a, _ in known}) > 1:  # €24 and 24 € are the same
        raise Unclear('the amounts are not all of the same kind')
    like, numbers = [a for a, _ in known], [a[0] for a, _ in known]
    off = len(found) - len(known)
    if how == 'difference':  # of two, never of more: which ones would be a guess
        if len(known) != 2 or off:
            raise Unclear('difference needs two rows that each have a number')
        (one_, a), (two, b) = sorted(known, key=lambda k: -k[0][0])
        return [dict(name=t('Difference'), value=written(one_[0] - two[0], like), rests=t('{} against {}', text(a[0]), text(b[0])))]
    if how in ('total', 'average'):
        value = sum(numbers) / (len(numbers) if how == 'average' else 1)
        rests = ' · '.join(x for x in (t('{} added up', len(numbers)) if how == 'total' else t('Of {}', len(numbers)), t('{} not known', off) if off else '') if x)
        return [dict(name=t('Total') if how == 'total' else t('Average'), value=written(value, like), rests=rests)]
    best = max(numbers) if how == 'highest' else min(numbers)
    named = [r for a, r in known if a[0] == best]
    return [dict(name=t('Highest') if how == 'highest' else t('Lowest'), value=named[0][at], rests=named[0][0] if len(named) == 1 else '', shared=[r[0] for r in named[:NAMED]] if len(named) > 1 else None,
                 more=max(0, len(named) - NAMED))]


def worked_out(wants, columns, rows, whole, today):
    """Every answer of a block, for its card. Unclear when one can't be given."""
    return [a for want in wants for a in one(want, columns, rows, whole, today)]


def drawn(wants, lines, unit):
    """The answers of a chart. lines: [(brand, {day: number})], the owner's own first."""
    (name, own), others = lines[0], lines[1:]
    out = []
    for how in (w['how'] for w in wants):
        if how == 'gap':
            out += between(own, others, unit, None)
        elif not own:
            raise Unclear('there are no numbers')
        elif how in ('value', 'last'):
            out += [dict(name=k, value=f'{v[max(v)]:g}{unit}', rests=max(v)) for k, v in lines if v]
        elif how in ('highest', 'lowest'):
            best = (max if how == 'highest' else min)(own.values())
            out.append(dict(name=t('Highest') if how == 'highest' else t('Lowest'), value=f'{best:g}{unit}', rests=max(d for d in own if own[d] == best)))
        elif how == 'average':
            out.append(dict(name=t('Average'), value=f'{round(sum(own.values()) / len(own), 1):g}{unit}', rests=t('Of {}', len(own))))
        else:
            raise Unclear(f'{how} is not something a chart says')
    return out


def between(own, others, unit, day):
    """How far the owner's brand is from the first other one, on the last day both have."""
    for name, series in others:
        last = max((d for d in own if d in series), default=None)
        if last:
            apart = round(own[last] - series[last], 1)
            points = t('{} points', f'{abs(apart):g}') if unit == '%' else f'{abs(apart):g}{unit}'
            return [dict(name=t('Behind {}', name) if apart < 0 else t('Ahead of {}', name) if apart else t('Level with {}', name), value=points, rests=t('{} against {}', f'{own[last]:g}{unit}', f'{series[last]:g}{unit}'))]
    raise Unclear('gap needs one other brand in "with"')
