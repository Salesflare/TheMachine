"""What the owner wrote on a person's page (person_edits), once two people are one: the edits of each identity as one."""
import re

from machine import phone_numbers
from machine.sources import enrichment

PERSON_FIELDS = {'title': 120, 'location': 120, 'linkedin_url': 200, 'side': 8, 'notes': 4000}
PERSON_LISTS = {'phones': 40, 'emails': 200}


def contact_key(kind, value):
    return re.sub(r'\D', '', value) if kind == 'phones' else value.casefold()


def same_contact(kind, a, b, code=None):
    """One number or address, however it is written. code: the owner's calling code."""
    return contact_key(kind, a) == contact_key(kind, b) or kind == 'phones' and phone_numbers.same(a, b, code)


def join_edits(rows):
    """One person's edits from those of each of their identities, oldest first: a later save wins, every "Not right" holds.
    Their numbers, addresses and notes go together: two people joined keep what the owner wrote about either."""
    rows = list(rows)
    out = {k: v for kept in rows for k, v in kept.items()}
    for field in PERSON_LISTS:
        said = {}  # number or address -> (as written, added or removed): the last word on each
        for kept in rows:
            for how in ('removed', 'added'):
                said.update({contact_key(field, v): (v, how) for v in (kept.get(field) or {}).get(how, ())})
        if said:
            out[field] = {how: [v for v, was in said.values() if was == how] for how in ('added', 'removed')}
    if notes := list(dict.fromkeys(kept['notes'] for kept in rows if kept.get('notes'))):
        out['notes'] = '\n\n'.join(notes)[:PERSON_FIELDS['notes']]
    wrong = enrichment.joined_wrong(kept.get('not_right') for kept in rows)
    return {**out, 'not_right': wrong} if wrong else out
