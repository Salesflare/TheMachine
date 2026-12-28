"""What colleagues' signatures have in common is their organization's: its address, main number and website (docs/intelligence.md,
"Email signatures"). Plain code, no database: the same detail in the signatures of two people at one domain. Two offices stay two
addresses, each with the people it was seen for. An address of a mail provider (gmail.com) makes no colleagues."""
import json

from machine import mail_senders
from machine.people_names import ROLE
from machine.site_names import registrable
from machine.sources import detail_rules, detail_sources

FIELDS = ('phone', 'address', 'website')  # what an organization has too


def a_person(sender):
    """Whether a signature under this sender's mail can be one person's: not a shared inbox's, a system's or a mailing's."""
    address = sender['email'].lower()
    return not (ROLE.match(address) or mail_senders.bulk(address) or mail_senders.relay(address)
                or mail_senders.shared_address(address, registrable(address.rpartition('@')[2]).split('.')[0]))


def kept_address(parts):
    return detail_sources.address(parts['line'], **{k: parts.get(k) for k in ('street', 'number', 'postal', 'city', 'region', 'country')})


def values(details):
    """[(field, value as kept, place)] a signature gives that can be the organization's: never a mobile number."""
    return ([('phone', v, place) for v, place in details.get('phones') or () if place != 'mobile'] + [('address', kept_address(a), 'work') for a in details.get('addresses') or ()]
            + ([('website', details['website'], None)] if details.get('website') else []))


def shared(field, value, others, code=None):
    """The people of others ([(who, field, value)]) whose signature says the same."""
    return {who for who, f, v in others if f == field and detail_rules.same(field, v, value, code)}


def apart(people, public):
    """({who: their own details}, {domain: {'phones', 'addresses': [(parts, who)], 'website'}}) of [(who, address, details)]: for the eval,
    by the same rule the app keeps them by (signature_details.py). public(domain): a mail provider's."""
    own, places, at = {}, {}, {}
    for who, address, details in people:
        at.setdefault(registrable(address.rpartition('@')[2]), []).append((who, details))
    for domain, members in at.items():
        others = [] if public(domain) else [(who, f, v) for who, d in members for f, v, _ in values(d)]
        place = {'phones': [], 'addresses': [], 'website': None}
        for who, d in members:
            mine = [(f, v) for f, v, _ in values(d) if len(shared(f, v, others)) > 1]
            own[who] = d and {**d, 'phones': [p for p in d['phones'] if ('phone', p[0]) not in mine], 'website': None if ('website', d['website']) in mine else d['website'],
                              'addresses': [a for a in d['addresses'] if ('address', kept_address(a)) not in mine]}
            for f, v in mine:
                if f == 'website':
                    place['website'] = place['website'] or v
                elif f == 'phone' and not any(detail_rules.same(f, v, p[0]) for p in place['phones']):
                    place['phones'].append((v, 'work'))
                elif f == 'address' and not any(detail_rules.same(f, v, kept_address(a)) for a, _ in place['addresses']):
                    place['addresses'].append((json.loads(v), shared(f, v, others)))
        if any(place.values()):
            places[domain] = place
    return own, places
