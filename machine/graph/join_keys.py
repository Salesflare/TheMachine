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
- A name alone never joins a work contact with a personal chat. An identity's side is the side of the accounts it was
  seen in (graph.account_side); for an account that was never placed, a company address, Slack and the CRM are work,
  WhatsApp and Telegram personal, and anything else says nothing. When a name is on a work identity and on a personal
  one, they are one person as before when something else agrees (Keys.agree): the work side is a colleague (an
  address at the owner's own domain), the chat's number is known for the work side (a connector's profile, the
  owner's own edit), both are on one small project (same_person.project_weight), both are at one organization, or one signal has both. When the name is
  all there is, each side joins within itself only, and the pair is left for "Same person?" (machine/graph/same_person.py likely_same) to ask.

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

from machine import forgotten_people, own_addresses
from machine.mail_senders import bulk
from machine.work_or_personal import own_life

PERSONAL_SPACES = frozenset({'wa', 'tg', 'app'})
WORK_SPACES = frozenset({'slack'})
CRM_KINDS = ('salesflare.', 'salesforce.')
LIST_ID = re.compile(r'<([^<>\s]+)>\s*$')
email_first = lambda identifier: (not identifier.startswith('email:'), identifier.startswith('app:'), identifier)
channel = lambda identifier: identifier.rsplit(':', 1)[0] if identifier.startswith('app:') else identifier.split(':', 1)[0]  # app:messenger and app:instagram are two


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
        self.named_on = collections.defaultdict(lambda: collections.defaultdict(set))  # (message or conversation) -> full name -> identifiers
        self.carried = collections.defaultdict(set)  # identifier -> the full names it was seen under
        self.seen_in = collections.defaultdict(set)  # identifier -> the sides of the accounts it was seen in
        self.lists = set()
        self.signals = collections.defaultdict(set)  # identifier -> the signals it is on
        self.threads = collections.defaultdict(set)  # identifier -> its conversations; conversation -> its signals
        self._shared, self._known, self._labels = {}, None, None
        self.unsure = set()  # full names on a work contact and a personal chat, where what they have in common decided

    def see(self, event_id, account_id, kind, m, found, key, exact):
        """One signal's identities (graph.touches) and its conversation (graph.thread_key)."""
        listed = list_address(m)
        side = 'work' if kind.startswith(CRM_KINDS) else self.side_of_account.get(account_id)
        here = collections.defaultdict(set)  # full name -> this message's identifiers under it
        for identifier, name, _, _ in found:
            self.signals[identifier].add(event_id)
            if key:
                self.threads[identifier].add((account_id, key))
                self.threads[(account_id, key)].add(event_id)
            self.seen(identifier, side)
            if listed and identifier.startswith('email:') and identifier[6:].replace('@', '.') == listed:
                self.lists.add(identifier)
            full = self.carries(identifier, name)
            if full:
                here[full].add(identifier)
                if key and exact:
                    self.named_on[('thread', account_id, key)][full].add(identifier)
        if any(len(group) > 1 for group in here.values()):  # together() joins only a name on two of them: most messages keep nothing
            self.named_on[('message', event_id)] = here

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

    def on_one_message(self, work, chat):
        """Whether any of these identities is on a message with any of those."""
        return bool(set().union(*(self.signals[i] for i in work)) & set().union(*(self.signals[i] for i in chat)))

    def on_projects(self, side, known):
        """The projects their own messages are on, one a conversation of theirs is on, or the owner put them on."""
        events = set().union(*(self.signals[i] for i in side), *(self.threads[t] for i in side for t in self.threads[i]))
        return set().union(*(known['events'].get(e, ()) for e in events), *(known['projects'].get(i, ()) for i in side))

    def on_messages(self, events):
        """(identifier, message) for everyone on these messages."""
        for identifier, found in self.signals.items():
            for event_id in found & events.keys():
                yield identifier, event_id

    def joined(self, ids):
        """The joins are made: what only they read goes, and a later read fails. ids: the signals stay, for the permanent ids."""
        self.threads = self._known = self._labels = None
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

    def together(self):
        """(a, b, 'message' or 'thread'): the same full name on two identities in one message, then in one conversation.
        Each pair once, in the order of their addresses."""
        pairs = set()
        for where, by_full in self.named_on.items():
            for group in by_full.values():
                group = sorted((i for i in group if not self.shared(i)), key=email_first)
                for other in group[1:]:  # a lookalike domain with the real one is refused by the join itself (lookalike.apart_people)
                    pairs.add((where[0] != 'message', email_first(group[0]), email_first(other)))
        for thread, (*_, one), (*_, other) in sorted(pairs):
            yield one, other, 'thread' if thread else 'message'

    def side(self, members):
        """'work' or 'personal' when everything known of these identifiers points one way, else None."""
        sides = set()
        for identifier in members:
            space, _, value = identifier.partition(':')
            sides |= self.seen_in.get(identifier) or (
                {'personal'} if space in PERSONAL_SPACES else
                {'work'} if space in WORK_SPACES or space == 'email' and value.rsplit('@', 1)[-1] not in self.freemail else set())
        return sides.pop() if len(sides) == 1 else None

    careful = None  # by_name.ByName, with the flag on

    def every_name(self):
        """The full names there are."""
        return set().union(*self.carried.values())

    def name_of(self, one, other):
        """The full name two identities have in common, else the first one's."""
        names = [self.carried.get(i) or set() for i in (one, other)]
        return min(names[0] & names[1] or names[0] or names[1] or {'?'})

    only = None  # the identifiers a build of only some people asks about (machine/graph/part.py)

    def known(self, db):
        """What the Machine knows besides names, read once: {'phones' | 'orgs' | 'projects': identifier -> set}, and
        'events': signal -> its projects."""
        if self._known is None:
            from machine.sources import enrichment
            from machine.graph.core import folded_words
            self.fold = folded_words
            out = self._known = {**{k: collections.defaultdict(set) for k in ('phones', 'orgs')}, **self.labels(db)}
            digits = lambda value: re.sub(r'\D', '', str(value or ''))[-9:]
            some = None if self.only is None else (json.dumps(sorted(self.only)),)

            def rows(everyone, these):
                return db.execute(everyone) if some is None else db.execute(these, some)
            for identifier, facts in enrichment.people_facts(db, fields={'phone'}, ids=self.only).items():  # a connector's profile (Slack, the CRM)
                out['phones'][identifier].add(digits(facts['phone'][0]))
            for r in rows("SELECT identifier,json_extract(profile,'$.phone') FROM person_profiles WHERE status='found' AND profile IS NOT NULL",
                          "SELECT identifier,json_extract(profile,'$.phone') FROM person_profiles WHERE status='found' AND profile IS NOT NULL AND identifier IN (SELECT value FROM json_each(?))"):
                out['phones'][r[0]].add(digits(r[1]))
            for r in rows('SELECT identifier,fields FROM person_edits', 'SELECT identifier,fields FROM person_edits WHERE identifier IN (SELECT value FROM json_each(?))'):  # the owner's own edit
                with contextlib.suppress(ValueError, AttributeError, TypeError):
                    edits = json.loads(r[1])
                    out['phones'][r[0]] |= {digits(v) for v in (edits.get('phones') or {}).get('added') or ()}
                    out['phones'][r[0]] -= {digits(v) for v in (edits.get('not_right') or {}).get('phone') or ()}
            for r in rows('SELECT identifier,org,org_id FROM person_orgs', 'SELECT identifier,org,org_id FROM person_orgs WHERE identifier IN (SELECT value FROM json_each(?))'):  # where they said they work
                out['orgs'][r[0]] |= {folded_words(r[1])} - {''} | ({r[2][4:]} if str(r[2] or '').startswith('org:') else set())
        return self._known

    def labels(self, db):
        """known's 'projects' and 'events', and 'weights': project_weights."""
        if self._labels is None:
            out = self._labels = {k: collections.defaultdict(set) for k in ('projects', 'events')}
            for r in db.execute('SELECT event_id,project_id FROM event_projects'):
                out['events'][r[0]].add(r[1])
            for r in db.execute('SELECT project_id,node_id FROM project_people'):  # put on a project by the owner
                out['projects'][r[1]].add(r[0])
            out['weights'] = self.project_weights(out)
        return self._labels

    def project_weights(self, known):
        """How much being on each project together says (same_person.project_weight): its identities, from its signals
        and the owner's own picks, and the company domains among them."""
        from machine.graph.same_person import project_weight
        members = collections.defaultdict(set)
        for identifier, event_id in self.on_messages(known['events']):
            for pid in known['events'][event_id]:
                members[pid].add(identifier)
        for identifier, pids in known['projects'].items():
            for pid in pids:
                members[pid].add(identifier)
        domain = lambda i: i.rsplit('@', 1)[-1] if i.startswith('email:') and '@' in i else None
        return {pid: project_weight(len(ids), len({domain(i) for i in ids} - {None} - self.freemail - self.owner.domains))
                for pid, ids in members.items()}

    def agree(self, db, work, chat):
        """Whether something besides the name says these work identities and these personal ones are one person."""
        known = self.known(db)
        address = lambda i: i[6:] if i.startswith('email:') else ''
        own = {self.fold(d.split('.')[0]) for d in self.owner.domains}
        if any(address(i).rsplit('@', 1)[-1] in self.owner.domains or known['orgs'].get(i, set()) & own for i in work):
            return True  # a colleague: the owner knows who that is
        if self.on_one_message(work, chat):
            return True
        numbers = {i[3:][-9:] for i in chat if i.startswith('wa:') and i[3:].isdigit() and len(i) > 10}  # the chat's own number
        if numbers & set().union(*(known['phones'].get(i, ()) for i in work)):
            return True

        def orgs(side):
            domains = {address(i).rsplit('@', 1)[-1] for i in side if address(i)} - self.freemail
            return domains | {self.fold(d.split('.')[0]) for d in domains} | set().union(*(known['orgs'].get(i, ()) for i in side))
        from machine.graph.same_person import PROJECT_EVIDENCE  # a catch-all project agrees with nothing
        small = any(known['weights'].get(pid, 1.0) >= PROJECT_EVIDENCE for pid in self.on_projects(work, known) & self.on_projects(chat, known))
        return bool(small or orgs(work) & orgs(chat))

    def small_together(self, db, one, other):
        """Whether these are on one small project."""
        from machine.graph.same_person import PROJECT_EVIDENCE
        known = self.labels(db)
        return any(known['weights'].get(pid, 1.0) >= PROJECT_EVIDENCE for pid in self.on_projects(one, known) & self.on_projects(other, known))

    def join_names(self, db, union, known, best, held=None):
        """The same full name on different channels is one person, unless two people carry it on one channel (two
        addresses or two chats not shown to be one), someone said they differ, or it is all a work contact and a
        personal chat have in common (agree): then it is only a question. best: identifier -> the name it mostly goes by. held: what
        speaks against it (machine/graph/by_name.py), with that flag on."""
        by_name = collections.defaultdict(set)
        for identifier in known:
            full = self.plain_name(best(identifier))
            if full and full not in self.owner.names and not self.shared(identifier):  # the owner writes from other channels too
                by_name[full].add(identifier)
        for full, group in sorted(by_name.items()):
            spaces = collections.defaultdict(set)
            for i in group:
                spaces[channel(i)].add(union.find(i))
            if len(spaces) < 2 or any(len(roots) > 1 for roots in spaces.values()):
                continue
            group = sorted(group, key=email_first)
            sides = {i: self.side(union.members[union.find(i)]) for i in group}
            ids = lambda side: set().union(*(union.members[union.find(i)] for i in group if sides[i] == side))
            both = {'work', 'personal'} <= set(sides.values())
            if both:
                self.unsure.add(full)
                both = not self.agree(db, ids('work'), ids('personal'))
            for other in group[1:]:
                if other.startswith('app:') and len({union.find(i) for i in group if not i.startswith('app:')}) > 1:
                    break  # the Graph knows two people by that name: which one the chat is with, only the owner can say
                first = next((i for i in group if sides[i] and sides[i] == sides[other]), None) if both else group[0]
                if first and first != other and not (held and held.against(full, union.members[union.find(first)], union.members[union.find(other)])):
                    union.join(first, other, 'name')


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
