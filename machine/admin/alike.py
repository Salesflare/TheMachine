"""Whether two papers or lines name the same company, the same payer or the same thing (rows.py, payers.py), by what they say
themselves, in any language: no list of words. A sender's site alone never makes two suppliers one: a portal, an accountant or a
payment service sends the invoices of many."""
import functools
import re
from statistics import median

from machine.admin import papers
from machine.admin.checks import plain

ODD = 20        # so many times what a line usually costs is no payment of it without a question
_UNIT = re.compile(r'(\d)\s+([^\W\d_])(?![^\W_])')  # "100 M" is "100M"
_DOMAIN = re.compile(r'(?<![\w@.-])((?:[^\W_](?:[\w-]*[^\W_])?\.)+[^\W\d_]{2,})(?![\w-]|\.\w)')


def _words(name):
    return [w for w in (papers.supplier_key(w) for w in papers.shown_name(name or '').split()) if w]


@functools.lru_cache(maxsize=4096)
def same_name(a, b):
    """The same company's name, or that name with more behind it ("Nimbus", "Nimbus Ireland Ltd")."""
    a, b = sorted((_words(a), _words(b)), key=len)
    return bool(a) and (b[:len(a)] == a or ''.join(a) == ''.join(b))


@functools.lru_cache(maxsize=4096)
def part_of(name, supplier):
    """Whether a name is the supplier's own or a part of it ("Vael" of "Ziekenfonds Vael Noord"): it names no thing they sell."""
    return same_name(name, supplier) or bool(_words(name)) and set(_words(name)) <= set(_words(supplier))


@functools.lru_cache(maxsize=4096)
def own_site(site, supplier):
    """Whether a site can be this supplier's own, going by its name."""
    label, name = papers.supplier_key((site or '').partition('.')[0]), papers.supplier_key(supplier or '')
    return len(label) > 2 and bool(name) and (label in name or len(name) > 2 and name in label)


def one_of(names, others):
    """Whether none of these says another name than those: nothing known on one side goes against nothing."""
    return not names or not others or any(same_name(a, b) for a in names for b in others)


def domains(one):
    """The domain names a line is about ("Renewal orchard-lane.example"), without the supplier's own name."""
    texts = [one.get('plan'), one.get('product'), *(i.get('name') for i in one.get('items', ()))]
    found = {d.casefold() for t in texts for d in _DOMAIN.findall(plain(t))}
    theirs = _words(one.get('supplier'))
    return {d for d in found if not own_site(d, one.get('supplier')) and d.partition('.')[0] not in theirs} | ({one['domain']} if one.get('domain') else set())


def _thing(one):
    text = _UNIT.sub(r'\1\2', plain(one.get('plan') or one.get('product')).casefold())
    known = set(plain(one.get('supplier')).casefold().split())
    return [w for w in re.findall(r'[^\W_]+(?:[.,]\d+)?', text) if w not in known]


def same_thing(a, b):
    """Whether two names of a plan can be one plan written two ways: the same first word and the same numbers ("Pro 100 M events per
    month", "Pro 100M - Monthly"), or one says no more than the other. Two domain names never are."""
    one, other = domains(a), domains(b)
    if one and other and not one & other:
        return False
    one, other = _thing(a), _thing(b)
    if set(one) <= set(other) or set(other) <= set(one):
        return True
    numbers = [{w for w in x if any(c.isdigit() for c in w)} for x in (one, other)]
    return one[0] == other[0] and numbers[0] == numbers[1]


def odd(total, others):
    """Whether an amount is far more than the others of its line."""
    return len(others) > 1 and total > ODD * median(others)
