"""Who is one person: identities joined on strong evidence only (merges, the directory, one message or
conversation, a LinkedIn profile, a number in a signature, a LeadDelta contact's addresses, the same full name, what a
chat shows), and people the owner added by hand."""

import collections
import json

from machine.people import leaddelta as leaddelta_people
from machine.people import lookalike
from machine.graph.core import Union, linkedin_key, most_seen, person_name, plain_name, signature_pairs
from machine.graph import by_name, chat_proof


def domain(identifier):
    return identifier.rsplit('@', 1)[-1] if identifier.startswith('email:') else identifier


def join_identities(db, read, gone, names, keys, senders, booking_links=(), known=None, part=None, careful=False):
    """read: what the messages say (chat_proof.Read); senders and read.mails: core.signature_pairs. known: the
    identifiers on any message, all of read's by default. part: only these people (machine/graph/part.py). careful: what speaks
    against one person is looked at first (machine/graph/by_name.py)."""
    mine = lambda identifier: part is None or identifier in part.fresh
    merges = db.execute("SELECT a,b,same,source FROM graph_merges WHERE a NOT LIKE 'project:%' ORDER BY created_at,a,b").fetchall()
    # Not the same, and an undone merge; and never an address with one at a domain imitating it, by any join but the
    # owner's own merge (machine/people/lookalike.py): the imitation would read as the real contact
    apart = {frozenset((r['a'], r['b'])) for r in merges if not r['same']}
    union = Union(apart, refuse=lookalike.apart_people) if part is None else part.joined(apart, lookalike.apart_people)
    known = set(read.known if known is None else known)
    for identifier in sorted(known):
        union.find(identifier)
    for r in merges:
        if r['same'] and not gone(r['a']) and not gone(r['b']):
            union.join(r['a'], r['b'], r['source'] if r['source'] in ('owner', 'same_profile', 'same_address') else 'agent')
    for r in db.execute('SELECT identifier,name,email FROM identity_names ORDER BY identifier') if part is None else part.directory():
        if gone(r['identifier']) or (r['email'] and gone('email:' + r['email'].lower())):
            continue
        if r['name']:
            names[r['identifier']][person_name(r['name'])] += 3
        if r['email'] and r['identifier'] in known:
            union.join('email:' + r['email'].lower(), r['identifier'], 'directory')

    # People the owner added by hand (an address, or none yet): in the graph from the start, as known identities.
    manual = db.execute('SELECT identifier,kind,name FROM manual_nodes').fetchall()
    manual_people = [r['identifier'] for r in manual if r['kind'] == 'person' and mine(r['identifier']) and not gone(r['identifier'])]
    for r in manual:
        if r['kind'] == 'person' and mine(r['identifier']) and not gone(r['identifier']):
            known.add(r['identifier'])
            union.find(r['identifier'])
            names[r['identifier']][person_name(r['name']) or r['name']] += 5

    def best(identifier):
        return next(iter(most_seen(names[identifier])), None)
    # Strong evidence, never a name alone: the same full name on two identities in one message (someone writing from
    # work with their own address in CC) or one conversation (never through a shared address: machine/graph/join_keys.py), ...
    held = keys.careful = (keys.careful or by_name.ByName(db, read, keys)) if careful else None
    unsure, shown = {}, Union()  # shown: who still has what makes two of one name one, whatever speaks against it
    for one, other, where in keys.together():
        shown.join(one, other, where)
        speaks = held and held.joining(union, keys.name_of(one, other), one, other, met=True)
        if not speaks:
            union.join(one, other, where)
        elif speaks == by_name.ASK:  # two addresses on one message, of a name that is common here: nothing else asks about those
            unsure[one, other] = 'Same name'
    union.apart |= held.two.keys() if held else set()  # nor through a profile, or the number a father and a son both write under their mail
    keys.named_on = None  # together() is its only reader: the name groups go before the passes after this one, and a later read fails
    # ... the same LinkedIn profile, found for both by a lookup, and their WhatsApp number in mail they wrote themselves.
    by_profile = collections.defaultdict(set)
    for r in () if part is not None else db.execute("SELECT identifier,profile FROM person_profiles WHERE status='found' AND profile IS NOT NULL"):
        try:
            url = linkedin_key(json.loads(r['profile']).get('linkedin_url')) if r['identifier'] in known else None
        except (ValueError, AttributeError):
            url = None
        if url:
            by_profile[url].add(r['identifier'])
    for identifier, url in read.urls(known).items() if part is not None else ():
        by_profile[url].add(identifier)
    for url, group in sorted(by_profile.items()):
        group = sorted(group, key=lambda i: (not i.startswith('email:'), i))
        for other in group[1:]:
            shown.join(group[0], other, 'profile')
            if held is None or domain(group[0]) != domain(other):  # it was looked up by name and company: two of one name there get one profile
                union.join(group[0], other, 'profile')
    for address, number in signature_pairs(db, senders, read.mails, best, known):
        union.join(address, number, 'signature')
    # ... and the addresses of a LeadDelta connection on the one person its matcher put it on (machine/people/leaddelta.py: never
    # an unmatched or no longer listed one, a shared inbox's address or one another person has), only through that
    # person: never a shared address here or the owner's own, never one that wrote under another name. Its addresses
    # that never wrote join them too, so their first email is theirs.
    for name, node, ids in leaddelta_people.join_groups(db):
        full = plain_name(name)
        ids = [i for i in ids if not gone(i) and not keys.shared(i) and i[6:] not in keys.owner.emails
               and (i not in known or best(i) is None or plain_name(best(i)) == full)]
        for other in ids if node in known and full else ():
            shown.join(node, other, 'leaddelta')
            if held is None or not held.joining(union, full, node, other):
                union.join(node, other, 'leaddelta')
    # The same full name on different channels is one person, unless two people carry it on one channel, someone said
    # they differ, or it is a work contact and a personal chat with nothing but the name in common: then it is a question.
    # Who was one already stays so, unless something says they are two or what showed it is gone (the mail was deleted); a new one also
    # needs that nothing leaves it open.
    keys.join_names(db, union, known, best, held)
    for one, other, why in by_name.before(db, part and part.fresh) if held else ():
        if one in known and other in known and (plain_name(best(one)) in {plain_name(best(other))} - {None, ''} if why == 'name' else shown.find(one) == shown.find(other)):
            held.keep(union, one, other, why)
    # An address their own chat shows is theirs: they wrote it there, or booked with it from the link the owner sent there.
    sure, asked = chat_proof.find(db, read, union, keys, best, booking_links, part)
    for chat, address, why in sure:
        union.join(address, chat, why)
    union.apart |= held.two.keys() if held else set()
    asked = {**{pair: why for pair, why in unsure.items() if union.find(pair[0]) != union.find(pair[1])}, **asked}
    joined = collections.defaultdict(list)
    for a, b, why in union.edges:
        joined[union.find(a)].append((a, b, why))
    return (union, manual, manual_people, joined, asked)
