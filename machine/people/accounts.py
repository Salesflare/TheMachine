"""A bank account number the owner's facts hold is a detail of a person, not something known about them: it stands at Contact
on their page, masked, with Copy (graph.detail, the action person_account), and a prompt only gets it masked, unless its to-do is a bill to pay.

An IBAN is found by its form and check digits. Any other number is one only when the sorting pass read its fact as an account
number (part 'account', machine/people/fact_sort.py)."""
import re

from machine.fleet.family_done import IBAN, _iban

PART = 'account'  # fact_about.part
HIDDEN = '••••'
LONG = re.compile(r'[A-Za-z]{0,4}\d[\d ./-]{3,40}\d')


def number(text, told=False):
    """(as written, plain) of the account number in a text, or None. told: the sorting pass said the fact is one."""
    text = str(text or '')
    for m in IBAN.finditer(text):
        if plain := _iban(m.group(1)):
            end, left = 0, len(plain)
            while left:
                left -= m.group(1)[end] != ' '
                end += 1
            return m.group(1)[:end], plain
    if not told:
        return None
    runs = [m.group() for m in LONG.finditer(text) if sum(c.isdigit() for c in m.group()) >= 5]
    return (longest, longest) if runs and (longest := max(runs, key=len)) else None


def shown(value):
    """A number masked: an IBAN by its country and check digits, and the last four of any."""
    plain = re.sub(r'\W', '', value)
    return (plain[:4] + ' ' if IBAN.fullmatch(plain) else '') + HIDDEN + ' ' + plain[-4:]


def masked(text, told=False):
    """A text with its account number masked, for a prompt or the page; without one as it is."""
    found = number(text, told)
    return text.replace(found[0], shown(found[1])) if found else text


def rewritten(text, old, told=False):
    """The owner's new words for a fact they saw masked: the number it stood for goes back in. None when it can't."""
    if HIDDEN not in text:
        return text
    found = number(old, told)
    text = text.replace(shown(found[1]), found[0]) if found else text
    return None if HIDDEN in text else text


def of_facts(rows, contact=True):
    """(the facts that stay under Known about them, the accounts) of a record's facts ({'id', 'text', 'part', ...}). A
    fact that says more than the number, as the sorting pass read it, stays too, with the number masked. contact: the record
    has a Contact to hold them (a person or an organization); on any other they all stay in the list, masked."""
    known, accounts = [], {}
    for f in rows:
        found = number(f['text'], f.get('part') == PART)
        if found:
            told = f.get('part') == PART
            key = re.sub(r'\W', '', found[1]).upper()
            accounts.setdefault(key, {'id': f['id'], 'masked': shown(found[1]), **{k: f[k] for k in ('source', 'event_id', 'said_on') if f.get(k)}})
            if contact and f.get('part') in (None, PART):
                continue
            f = {**f, 'text': masked(f['text'], told), **({'quote': masked(f['quote'], told)} if f.get('quote') else {})}
        known.append(f)
    return known, list(accounts.values()) if contact else []
