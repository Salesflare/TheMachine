"""What speaks against one name being one person (feature flag careful_names, off by default; docs/intelligence.md, Same person?).

A build joins two identities of one full name on one message, in one conversation or on two channels (machine/graph/join_keys.py).
With the flag on, it first asks here:

- Two people (NO): both addresses write in one conversation, and stand on one mail there, at one company or at two. Or a different
  birthday or LinkedIn profile on record, or, when the name is not a rare one here, a different country.
- Can't tell (ASK, so it stays a question): a name that is common among the owner's own contacts; or, when it is not a rare one there,
  another employer or city on each side; a rare one, and another country; or both write in one conversation, but one address is a
  private one, or both are the same before the @: people go on from their other address, and a company gets another website.
- Else they are one person. A different employer or city alone says little of a rare name: people change jobs, and companies are
  called otherwise than their website.

How common a name is, is counted in this Machine's own names, never read off a list: how many go by that first name, how many by that
last name, and so how many others of both are to be expected.

Who was one person already comes apart only on NO. Such a join is read from the Graph as the last build left it (before)."""
import collections
import json
import re

from machine.birth_dates import birthday_value
from machine.graph import chat_proof
from machine.people import linkedin_connections
from machine.people_names import folded_words
from machine.sources import enrichment

FLAG = 'careful_names'
BY_NAME = ('leaddelta', 'linkedin')  # sources that find people by name too: what they have is no word on who that is
WHY = frozenset({'message', 'thread', 'name', 'profile', 'leaddelta'})  # joins that go by a name, whatever else they need
NO, ASK = 'no', 'ask'
COMMON = 0.25   # others of one name to be expected among the owner's contacts: never on the name alone
RARE = 0.02     # ... and so few that an employer or a city on each side can't outweigh the name
FIELDS = frozenset({'birthday', 'linkedin_url', 'location', 'company'})


class ByName:
    """One build's answers. read: chat_proof.Read, or the lists (machine/graph/gather.py)."""

    def __init__(self, db, read, keys):
        self.db, self.read, self.keys = db, read, keys
        self.said, self._first = {}, None
        self.two = {}  # {pair that is two people: what says so}: not asked about either
        self.common = {}  # {full name: whether it is common}, that a join or a question went by: the next build looks whether that changed

    def others(self, full):
        """How many others of this name are to be expected among the owner's contacts."""
        if self._first is None:
            names = {tuple(full.split()) for full in self.keys.every_name()}
            self._first, self._last = collections.Counter(n[0] for n in names), collections.Counter(n[-1] for n in names)
            self._all = max(len(names), 1)
        words = full.split()
        return max(self._first[words[0]] - 1, 0) * max(self._last[words[-1]] - 1, 0) / self._all

    def size(self, full):
        """2: common here, 0: rare here, 1: in between."""
        found = self.others(full)
        return 2 if found >= COMMON else 1 if found >= RARE else 0

    def against(self, full, one, other):
        """NO, ASK or None: these two sets of identities, of one full name."""
        self.common[full] = self.size(full)
        return self._told(full, one, other)

    def joining(self, union, full, one, other):
        """against, for everyone each of these is by now: two people never become one through a third address of either."""
        sides = [union.members[union.find(i)] for i in (one, other)]
        return self.against(full, *sides) if sides[0] is not sides[1] else None

    def keep(self, union, one, other, why):
        """These two are one person already by their name: they stay so, unless something says they are two."""
        full, (one_side, other_side) = self.keys.name_of(one, other), (union.members[union.find(i)] for i in (one, other))
        if one_side is not other_side and self._told(full, one_side, other_side) != NO and union.join(one, other, why):
            self.common[full] = self.size(full)

    def _told(self, full, one, other):
        found, why = self._against(full, one, other)
        if found == NO:
            self.two.update({frozenset((a, b)): why for a in one for b in other})
        return found

    def _against(self, full, one, other):
        here, there = ([self._says(i) for i in sorted(ids)] for ids in (one, other))
        every = lambda side, what: set().union(*(s[what] for s in side))
        differ = lambda what: bool((a := every(here, what)) and (b := every(there, what)) and not a & b)
        for what in ('born', 'profile'):
            if differ(what):
                return NO, what
        mails = lambda ids: [i for i in ids if i.startswith('email:')]
        talks = [self._may_be_ones(a, b) for a in mails(one) for b in mails(other) if self.read.talk_together(a, b)]
        if not all(talks):
            return NO, 'talk'
        size = self.size(full)
        if differ('country'):  # people move, and an address book is not kept up: not enough against a rare name
            return (NO if size else ASK), 'country'
        if size == 2 or talks:
            return ASK, 'talk' if talks else 'common'
        return (ASK, 'work or city') if size and (self._elsewhere(here, there) or self._elsewhere(there, here) or differ('city')) else (None, None)

    def _may_be_ones(self, a, b):
        """Whether these two addresses can well be one person's: a private one and one at work, or the same name at two websites."""
        (name, site), (other, there) = (i[6:].rsplit('@', 1) for i in (a, b))
        return (site in self.keys.freemail) != (there in self.keys.freemail) or name == other and site not in self.keys.freemail

    def _says(self, i):
        if i not in self.said:
            facts = enrichment.people_facts(self.db, fields=FIELDS, ids=[i]).get(i, {})
            value = lambda field: str(facts[field][0] or '') if field in facts and (i.startswith('li:') or facts[field][2] not in BY_NAME) else ''
            from machine.graph.core import linkedin_key
            site = i.rsplit('@', 1)[-1] if i.startswith('email:') and '@' in i else ''
            url = linkedin_key(value('linkedin_url'))
            headline = self.read.headline_of(i) if i.startswith('li:') else None
            works = {value('company'), linkedin_connections.job(headline)[1] if headline else None}
            works |= {r[0] for r in self.db.execute('SELECT org FROM person_orgs WHERE identifier=?', (i,))}
            self.said[i] = {'born': {birthday_value(value('birthday'))} - {None}, 'profile': {url} - {None} if url and not url.startswith('aco') else set(),
                            'country': {enrichment.place_country(value('location'))} - {None}, 'city': {enrichment.place_name(value('location').split(',')[0])} - {''},
                            'site': {site} - self.keys.freemail - {''}, 'works': {w for w in works if w}}
        return self.said[i]

    def _elsewhere(self, texts, sites):
        """Whether one side says where they work, and the other writes from another company's website."""
        said, at = set().union(*(s['works'] for s in texts)), set().union(*(s['site'] for s in sites))
        said = {text for text in said if re.search('[a-z]', folded_words(text))}  # one in another script is no other name than its website's
        return bool(said and at) and not any(chat_proof.names_company(text, site) for text in said for site in at)


def before(db, only=None):
    """[(a, b, why)] of the people the last build made one by their name. only: these identifiers' (machine/graph/part.py)."""
    rows = (db.execute("SELECT json_extract(info,'$.joined') FROM graph_nodes WHERE kind='person'") if only is None else
            db.execute("SELECT json_extract(info,'$.joined') FROM graph_nodes WHERE kind='person' AND id IN (SELECT value FROM json_each(?))", (json.dumps(sorted(only)),)))
    return sorted((j['a'], j['b'], j['by']) for (joined,) in rows if joined for j in json.loads(joined) if j.get('by') in WHY)
