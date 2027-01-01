"""What the owner wrote on a person's page (person_edits), once two people are one: the edits of each identity as one."""
import re

from machine import phone_numbers
from machine.owner_error import OwnerError
from machine.sources import enrichment

PERSON_FIELDS = {'title': 120, 'location': 120, 'linkedin_url': 200, 'side': 8, 'notes': 4000}
PERSON_LISTS = {'phones': 40, 'emails': 200}


def contact_key(kind, value):
    return re.sub(r'\D', '', value) if kind == 'phones' else value.casefold()


def same_contact(kind, a, b, code=None):
    """One number or address, however it is written. code: the owner's calling code."""
    return contact_key(kind, a) == contact_key(kind, b) or kind == 'phones' and phone_numbers.same(a, b, code)


def change_list(field, given, was, known, shown, form, code):
    """({'added', 'removed'} or None, what is new) of a person's phones or emails. given: {'add': [], 'remove': []}; or the whole
    list, as a page opened before an update sends it: then only what that page listed (shown) can go. What neither names stays as
    it is. was: what is kept now; known: all the messages and sources have; form: what one looks like; code: the owner's calling code."""
    part = given if isinstance(given, dict) else {'add': given if isinstance(given, list) else str(given or '').splitlines(), 'remove': shown}
    add, take = ([t for t in (' '.join(str(v or '').split()) for v in part.get(how) or ()) if t] for how in ('add', 'remove'))
    for text in add:
        if len(text) > PERSON_LISTS[field] or not form.fullmatch(text):
            raise OwnerError(f'{text[:60]} is not a phone number' if field == 'phones' else f'{text[:60]} is not an email address')
    stays = {contact_key(field, v) for v in add} & {contact_key(field, v) for v in take}  # in both: as it was
    add, take = ([v for v in values if contact_key(field, v) not in stays] for values in (add, take))

    def one_of(value, values):
        return any(same_contact(field, value, v, code) for v in values)

    added, removed = [], []
    gone = [*(v for v in was.get('removed', ()) if not one_of(v, add) or one_of(v, take)),
            *(v for v in take if one_of(v, known) or not one_of(v, was.get('added', ())))]  # one only the owner wrote just goes
    for v in [*(k for k in known if one_of(k, gone)), *gone]:  # each once, as the messages write it
        if not one_of(v, removed):
            removed.append(v)
    for v in [*(v for v in was.get('added', ()) if not one_of(v, take)), *(v for v in add if one_of(v, take) or not one_of(v, known))]:
        if not one_of(v, added):
            added.append(v)
    if add and len(added) > 10:
        raise OwnerError(f'Up to 10 {field}')
    return {'added': added, 'removed': removed} if added or removed else None, add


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
