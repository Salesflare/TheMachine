"""Which identities a name may join in a graph build (graph._build_in; docs/intelligence.md, Same person?).

A name joins two identities only when each of them is one person's own:

- A shared address is never a join key, for the message, conversation and name rules alike: a role or team inbox
  (info@, sales@, team@: own_addresses.role_like), an automated sender (mail_senders.bulk), a mailing list (the
  address its List-Id names), or any identifier seen under two or more people's names (own_addresses.people: a Google
  Group's "Ann via Founders" and "Bo via Founders", a mailbox two colleagues answer). The people who wrote through it
  stay themselves. Such an address, or a list, goes by its address and has no person's name to ask about (several()).
- An address and one at a domain that imitates it (machine/people/lookalike.py) are never one person by any join but the owner's own
  merge: not by a name in one message or thread, the same name on another channel, a profile, a review's merge, nor
  through a third identity joined to both (graph.Union's refuse, lookalike.apart_people).
- A name alone never joins anybody, nor a name with a company, a project, a message, a meeting or a conversation in common: two
  people of one name are at one company, copied on one mail and in one chat all the time. Two identities with one full name are one
  person only when something of their own says so (Keys.proofs): the same LinkedIn profile, the other address, number or profile in
  the signature under their own mail, the other address as where their answers go (Reply-To), an answer from the other address to
  mail only the first one got, or a contact card, CRM or Slack
  profile that has the chat's own number for them. What a mail says counts once the owner wrote to that address: anybody can
  sign as somebody else. Anything less is left for "Same person?" (machine/graph/same_person.py).

Nothing is stored: it is worked out again each build, from the signals. The owner's and the agent's own merges
(graph_merges) are joined before any of this and are never undone by it. So a person an older build made of several
people comes apart by the next build, and nothing is deleted: what the owner kept on them (a note, a role, a project)
stays with the identity it was kept on, the one the person was named for. Keep private goes with every part
(private_parts, keep_private), so nobody the owner kept private is shared for having been told apart."""
from __future__ import annotations

import collections
import contextlib
import json
import re

from machine import forgotten_people, mail_senders, own_addresses
from machine.mail_senders import bulk
from machine.work_or_personal import own_life

PERSONAL_SPACES = frozenset({'wa', 'tg', 'app'})
WORK_SPACES = frozenset({'slack'})
CRM_KINDS = ('salesflare.', 'salesforce.')
ADDRESS = re.compile(r'(?:(?<![\w.+-])[\w.+-]+|[\w.+-]{1,64})@[\w-]+(?:\.[\w-]+)+')  # as chat_proof.ADDRESS
PROFILE = re.compile(r'linkedin\.com/in/[^\s<>"]+', re.I)
BY_NAME = ('leaddelta', 'linkedin')  # sources that put a contact on someone by name too: no proof of who that is
NOTHING = {'addresses': frozenset(), 'numbers': frozenset(), 'profiles': frozenset(), 'answers': frozenset(), 'given': frozenset()}
SIGNED_MAILS = 12      # recent mails read per address
SIGNATURE_LINES = 12   # of a signature
LIST_ID = re.compile(r'<([^<>\s]+)>\s*$')
email_first = lambda identifier: (not identifier.startswith('email:'), identifier.startswith('app:'), identifier)


def list_address(m):
    """A mailing list's own address, as its List-Id says it (dots for the @), else ''."""
    listed = str(m.get('list_id') or '').strip().lower()
    return (LIST_ID.search(listed).group(1) if LIST_ID.search(listed) else listed).strip('.')


class Keys:
    """One build's join keys. owner: graph.Owner (its names are never a person's); plain_name, account_side and
    freemail come from machine/graph/core.py, which imports this module."""
    def __init__(self, config, owner, plain_name, account_side, freemail):
        self.owner, self.plain_name, self.freemail = owner, plain_name, freemail
        self.side_of_account = {a.get('id'): account_side(a) for a in config.get('accounts', []) if isinstance(a, dict) and a.get('id')}
        self.carried = collections.defaultdict(set)  # identifier -> the full names it was seen under
        self.seen_in = collections.defaultdict(set)  # identifier -> the sides of the accounts it was seen in
        self.lists = set()
        self.signals = collections.defaultdict(set)  # identifier -> the signals it is on
        self._shared = {}

    def see(self, event_id, account_id, kind, m, found, key, exact):
        """One signal's identities (graph.touches) and its conversation (graph.thread_key)."""
        listed = list_address(m)
        side = 'work' if kind.startswith(CRM_KINDS) else self.side_of_account.get(account_id)
        for identifier, name, _, _ in found:
            self.signals[identifier].add(event_id)
            self.seen(identifier, side)
            if listed and identifier.startswith('email:') and identifier[6:].replace('@', '.') == listed:
                self.lists.add(identifier)
            self.carries(identifier, name)

    def carries(self, identifier, name):
        """An identifier seen under a name: the full name it is, when it is one and not the owner's."""
        full = self.plain_name(name) if name and '@' not in str(name) else None
        if full and full not in self.owner.names:
            self.carried[identifier].add(full)
            return full
        return None

    def seen(self, identifier, side):
        """An identifier seen in an account of this side."""
        if side:
            self.seen_in[identifier].add(side)

    def joined(self, ids):
        """The joins are made: what only they read goes, and a later read fails. ids: the signals stay, for the permanent ids."""
        if not ids:
            self.signals = None

    def people(self, identifier):
        return own_addresses.people(self.carried.get(identifier, ()))

    def several(self, identifier):
        """A mailing list, or an address read under two or more people's names: it goes by its address, and there is
        no person's name on it to ask about."""
        return identifier in self.lists or identifier.startswith('email:') and self.people(identifier) >= 2

    def shared(self, identifier):
        """More than one person writes through it, or may: never a join key."""
        if identifier not in self._shared:
            address = identifier[6:] if identifier.startswith('email:') else ''
            self._shared[identifier] = bool(address and (own_addresses.role_like(address) or bulk(address))) or identifier in self.lists or self.people(identifier) >= 2
        return self._shared[identifier]

    def side(self, members):
        """'work' or 'personal' when everything known of these identifiers points one way, else None."""
        sides = set()
        for identifier in members:
            space, _, value = identifier.partition(':')
            sides |= self.seen_in.get(identifier) or (
                {'personal'} if space in PERSONAL_SPACES else
                {'work'} if space in WORK_SPACES or space == 'email' and value.rsplit('@', 1)[-1] not in self.freemail else set())
        return sides.pop() if len(sides) == 1 else None

    given = frozenset()  # pairs of one name, one of whom gave the other address in a mail: asked, when nothing says more
    only = None  # the identifiers a build of only some people asks about (machine/graph/part.py)

    def namesakes(self, known, best):
        """{full name: its identities}, of the names two or more go by or carry; never one through a shared address."""
        by_name = collections.defaultdict(set)
        for identifier in known:
            for full in {*self.carried.get(identifier, ()), self.plain_name(best(identifier))}:
                if full and full not in self.owner.names and not self.shared(identifier):
                    by_name[full].add(identifier)
        return {full: ids for full, ids in by_name.items() if len(ids) > 1}

    @staticmethod
    def said_of(db, ids):
        """({identity: LinkedIn profiles}, {identity: numbers}) that a contact card, the CRM or a signature has for these."""
        from machine.graph.core import linkedin_key
        from machine.sources import enrichment
        profiles, phones = collections.defaultdict(set), collections.defaultdict(set)
        for identifier, facts in enrichment.people_facts(db, fields={'phone', 'linkedin_url'}, ids=ids).items() if ids else ():
            for field, out, key in (('phone', phones, digits), ('linkedin_url', profiles, linkedin_key)):
                if field in facts and (identifier.startswith('li:') or facts[field][2] not in BY_NAME) and (value := key(facts[field][0])):
                    out[identifier].add(value)
        return profiles, phones

    def proofs(self, db, read, known, best):
        """[(a, b, why)]: two identities of one full name that something of their own says are one person. read: chat_proof.Read,
        or the lists (machine/graph/gather.py)."""
        groups = self.namesakes(known, best)
        ids = set().union(*groups.values()) if groups else set()
        looked_up, (profiles, phones) = lookups(db, ids), self.said_of(db, ids)
        self._edits(db, ids, phones)
        said = self._signatures(db, read, {i: full for full, group in groups.items() for i in group if i.startswith('email:')})
        # Anybody can sign as somebody else: only the word of an address the owner wrote to counts
        said = {i: s if any(s.values()) and read.answered(i) else NOTHING for i, s in said.items()}
        said = collections.defaultdict(lambda: NOTHING, said)
        out, self.given = [], set()
        for _, group in sorted(groups.items()):
            group = sorted(group, key=email_first)
            chats = {i[3:][-9:]: i for i in group if i.startswith('wa:') and i[3:].isdigit() and len(i) > 10}  # the chat's own number
            at = collections.defaultdict(list)
            for i in group:
                for url in profiles[i] | said[i]['profiles'] | {looked_up.get(i)} - {None}:
                    at[url].append(i)
                for address in said[i]['addresses']:
                    if address in group and address != i:
                        out.append((address, i, 'own_mail'))
                self.given |= {tuple(sorted((address, i))) for address in said[i]['given'] if address in group and address != i}
                for address in said[i]['answers']:
                    if address in group and address != i:
                        out.append((address, i, 'reply_to'))
            out += [(*pair, 'answered') for pair in self._went_on(read, [i for i in group if i in read.senders and i.startswith('email:')])]
            for url, theirs in sorted(at.items()):
                for other in theirs[1:]:
                    # a lookup goes by a name and a company too: at one company it can find one of them for both
                    if not all(url not in profiles[i] | said[i]['profiles'] for i in (theirs[0], other)) or domain(theirs[0]) != domain(other):
                        out.append((theirs[0], other, 'profile'))
            for number, chat in sorted(chats.items()):
                has = [i for i in group if i != chat and number in phones[i] | said[i]['numbers']]
                for i in has:
                    out.append((i, chat, 'signature' if number in said[i]['numbers'] else 'card'))
        return out

    @staticmethod
    def _went_on(read, group):
        """[(a, b)], addresses of one name: b answered mail that only a got, so whoever has a has b. Not at one website: there a
        father, a son or a namesake takes over a colleague's mail."""
        talks = {i: read.mailed_in(i) for i in group}
        for n, one in enumerate(group):
            for other in (o for o in group[n + 1:] if domain(o) != domain(one)):
                for talk in sorted(talks[one] & talks[other]):
                    on, wrote = set(), []
                    for sender, there in read.mails_of(talk):
                        if sender in (one, other):
                            if wrote and sender not in wrote and sender not in on and read.answered(wrote[0]):
                                yield wrote[0], sender
                            wrote.append(sender)
                        on |= there

    def _edits(self, db, ids, phones):
        """The numbers the owner put on someone, or said are not theirs."""
        for r in db.execute('SELECT identifier,fields FROM person_edits WHERE identifier IN (SELECT value FROM json_each(?))', (json.dumps(sorted(ids)),)):
            with contextlib.suppress(ValueError, AttributeError, TypeError):
                edits = json.loads(r[1])
                phones[r[0]] |= {digits(v) for v in (edits.get('phones') or {}).get('added') or ()}
                phones[r[0]] -= {digits(v) for v in (edits.get('not_right') or {}).get('phone') or ()}

    def _signatures(self, db, read, wanted):
        """{address: what the latest mails it wrote say under their own name: 'addresses', 'numbers', 'profiles'; and 'answers', where
        their answers go, and 'given', every address in what they wrote}, for {address: the full name}."""
        from machine.graph.core import PHONE, linkedin_key, own_text
        out = collections.defaultdict(lambda: {k: set() for k in ('addresses', 'numbers', 'profiles', 'answers', 'given')})
        mails = {i: read.mails(i, SIGNED_MAILS) for i in sorted(wanted) if i in read.senders}
        ids, found = sorted({e for events in mails.values() for e in events}), {}
        for start in range(0, len(ids), 500):
            found.update({r[0]: (r[1], r[2]) for r in db.execute('SELECT id,body,metadata FROM events WHERE id IN (SELECT value FROM json_each(?))',
                                                                 (json.dumps(ids[start:start + 500]),))})
        for identifier, events in mails.items():
            mine = out[identifier]
            for body, metadata in (found[e] for e in events if e in found):
                own = own_text(body)
                text = signature(own, wanted[identifier])
                mine['given'] |= written(own)
                mine['addresses'] |= written(text)
                mine['numbers'] |= {digits(p) for p in PHONE.findall(text)} - {''}
                mine['profiles'] |= {key for u in PROFILE.findall(text) if (key := linkedin_key(u))}
                with contextlib.suppress(ValueError, AttributeError, TypeError):
                    mine['answers'] |= {'email:' + a.lower() for name, a in mail_senders.addresses(json.loads(metadata).get('reply-to')) if a}
        return out


def lookups(db, ids):
    """{identity: the LinkedIn profile a lookup found for it}."""
    from machine.graph.core import linkedin_key
    return {i: key for i, url in db.execute("SELECT identifier,json_extract(profile,'$.linkedin_url') FROM person_profiles WHERE status='found' AND profile IS NOT NULL "
                                            'AND identifier IN (SELECT value FROM json_each(?))', (json.dumps(sorted(ids)),)) if (key := linkedin_key(url))}


def written(text):
    """The addresses in a text."""
    return {'email:' + a.lower().strip('.-') for a in ADDRESS.findall(text)} if '@' in text else set()


def digits(value):
    """A number as two records compare it, '' for one too short to be a phone's."""
    found = re.sub(r'\D', '', str(value or ''))
    return found[-9:] if len(found) >= 9 else ''


def domain(identifier):
    return identifier.rsplit('@', 1)[-1] if identifier.startswith('email:') else identifier


def signature(text, full):
    """What stands under a mail's own name: from the last line that begins with it (or with a title: "Dr. Ann Lee"), else ''. Only there an address or a number is
    surely the writer's: above it people give somebody else's ("you want the other Ann Lee, ann.lee@...")."""
    from machine.graph.core import folded_words
    lines = [re.sub(r'^(?:\w{1,6}\.\s{1,3}){1,3}', '', line.strip()) for line in text.splitlines() if line.strip()]
    name = folded_words(full)
    at = next((n for n in range(len(lines) - 1, -1, -1) if folded_words(lines[n][:120]).startswith(name)), None)
    return '' if at is None or not name else '\n'.join(lines[at:at + SIGNATURE_LINES])


def _private_rows(db):
    """{who is kept private (a node's id): the identifiers kept with the choice}, or None without a Shared Graph."""
    if not db.execute("SELECT 1 FROM sqlite_master WHERE type='table' AND name='share_private'").fetchone():
        return None
    from machine.shared_graph import private as shared_graph_private  # it imports graph, which imports this module
    return shared_graph_private.stored(db)


def private_parts(db, union, nodes):
    """Before a build's publish: the people this build makes of someone kept private (machine/shared_graph/core.py, share_private)
    who don't carry that yet. A person split in two, or merged under another identity's id, stays private in every part;
    so does one the Graph had let go of (no message for long) who is back, under whichever of their identifiers."""
    rows = _private_rows(db)
    if not rows:
        return set()
    from machine.shared_graph import private as shared_graph_private
    by_side = shared_graph_private.by_side(db)
    people = {n: ids | {n} for n, ids in rows.items() if not n.startswith(('org:', 'project:')) and n not in by_side}
    on = shared_graph_private.on_now(db, set().union(*people.values()))  # as the Graph was before this build
    parts = set()
    for node, ids in people.items():
        if on.get(node, node) != node:
            continue  # somebody's other identifier by now: private with them, or switched off with them
        if node in on:
            row = db.execute('SELECT info FROM graph_nodes WHERE id=?', (node,)).fetchone()
            with contextlib.suppress(ValueError, AttributeError, TypeError):
                ids |= set(json.loads(row[0] or '{}').get('identifiers') or ())
        parts |= {union.find(i) for i in ids if i in union.parent and on.get(i, node) == node}
    return (parts & set(nodes)) - set(rows)


def private_otherwise(db):
    """Before a build's publish: {person: (their identifiers, why)} of who is private toward the team without Keep private of their
    own: part of the owner's own life (work_or_personal.own_life: 'side'), or at an organization kept private (its id). Read from
    their record, so who this build lets go of is written down (shared_graph/private.py store)."""
    rows = _private_rows(db)
    if rows is None:
        return {}
    out = {}
    for r in db.execute("SELECT id,info FROM graph_nodes WHERE kind='person' AND (json_extract(info,'$.side')='personal' "
                        "OR json_extract(info,'$.org') IN (SELECT value FROM json_each(?)))", (json.dumps(sorted(n for n in rows if n.startswith('org:'))),)):
        info = json.loads(r[1])
        if r[0] not in rows and (own_life(info) or info.get('org') in rows):
            out[r[0]] = {str(i) for i in info.get('identifiers') or ()} | {r[0]}, 'side' if own_life(info) else info['org']
    return out


def keep_private(db, parts, others=None, owner=None):
    """After the publish: the owner's Keep private, on each part (private_parts), and with every choice the identifiers
    they go by now, so it holds once the Graph lets go of them. others: private_otherwise, of whom those who left are kept
    too. owner: graph.Owner, whose own addresses are never anybody's to keep private."""
    if parts:
        from machine.shared_graph import core as shared_graph  # it imports graph, which imports this module
        for node in sorted(parts):
            with contextlib.suppress(ValueError):
                shared_graph.keep_private(db, node)
    if others or _private_rows(db):
        from machine.shared_graph import private as shared_graph_private
        shared_graph_private.store(db, others, owner.has if owner else None)


def private_joined(db, stays, goes):
    """Two records were made one (graph.fold_write): Keep private on the one that went is on the one that stays."""
    rows = _private_rows(db)
    if rows and goes in rows and stays not in rows:
        from machine.shared_graph import core as shared_graph
        shared_graph.keep_private(db, stays)


def private_known_as(db, ids):
    """These identifiers of someone about to be deleted, with those only their Keep private still has (an address the
    Graph let go of), unless somebody else has one now."""
    rows, ids = _private_rows(db) or {}, set(ids)
    more = set().union(*(rows[n] for n in ids & set(rows))) - ids
    if more:
        from machine.shared_graph import private as shared_graph_private
        more -= set(shared_graph_private.on_now(db, more))
    return ids | more


def private_gone(db, ids, info, now):
    """Someone is about to be deleted permanently: when they are kept private (by hand, by their organization, or as
    part of the owner's own life), the addresses they had are remembered as such, hashed. The choice itself goes with
    every other row that names them (deletion_reach.py)."""
    rows, ids = _private_rows(db), set(ids)
    if rows is None:
        return
    theirs = ids & set(rows)  # somebody else's choice that lists one of these only loses it (deletion_reach.py)
    if theirs or info.get('org') in rows or own_life(info):
        every = ids.union(*(rows[node] | {node} for node in theirs))
        forgotten_people.remember_private(db, {i[6:].lower() for i in every if i.startswith('email:')}, now)


def private_again(db, identifier):
    """Someone deleted while kept private, added back by the owner: private until they say otherwise."""
    from machine.shared_graph import core as shared_graph
    shared_graph.ensure(db)
    shared_graph.write_private(db, new={identifier: ()})
