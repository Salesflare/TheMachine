"""What speaks against one name being one person (feature flag careful_names, off by default; docs/intelligence.md, Same person?).

A build joins two identities of one full name on one message, in one conversation or on two channels (machine/graph/join_keys.py).
With the flag on, it first asks here:

- Two people (NO): both addresses write in one conversation, and stand on one mail there, at one company or at two. Somebody who copies their other address in,
  or is written to at both, doesn't answer themself. Or a different birthday or LinkedIn profile on record, or, when the name is
  not a rare one here, a different country.
- Can't tell (ASK, so it stays a question): a name that is common among the owner's own contacts and nothing else that agrees; or a
  rare one, and another country; or both write in one conversation, but one address is a private one, or both are the same before the @:
  people go on from their other address, and a company gets another website.
- Else they are one person: a rare name, or a common one and one thing more on both sides (_agree), like the company their LinkedIn
  headline names and the other writes from, or a phone number. A different employer or city alone says little: people change jobs, and
  companies are called otherwise than their website.

How common a name is, is counted in this Machine's own names, never read off a list: how many go by that first name, how many by that
last name, and so how many others of both are to be expected.

Who was one person already comes apart only on NO. Such a join is read from the Graph as the last build left it (before)."""
import collections
import json
import re

from machine.birth_dates import birthday_value
from machine.graph import chat_proof
from machine.people import linkedin_connections
from machine.sources import enrichment

FLAG = 'careful_names'
BY_NAME = ('leaddelta', 'linkedin')  # sources that find people by name too: what they have is no word on who that is
WHY = frozenset({'message', 'thread', 'name', 'profile', 'leaddelta', 'spelling'})  # joins that go by a name, whatever else they need
NO, ASK = 'no', 'ask'
TURNED = '~'  # before a full name: how common it is in either order (Kim Minjun, Minjun Kim)
COMMON = 0.25   # others of one name to be expected among the owner's contacts: never on the name alone
FIELDS = frozenset({'birthday', 'linkedin_url', 'location', 'company', 'phone'})


class ByName:
    """One build's answers. read: chat_proof.Read, or the lists (machine/graph/gather.py)."""

    def __init__(self, db, read, keys):
        self.db, self.read, self.keys = db, read, keys
        self.said, self._first = {}, None
        self.two = {}  # {pair that is two people: what says so}: not asked about either
        self.spelled = set()  # identities whose name somebody else has in another spelling (machine/graph/spellings.py)
        self.common = {}  # {full name: whether it is common}, that a join or a question went by: the next build looks whether that changed

    def others(self, full):
        """How many others of this name are to be expected among the owner's contacts. TURNED before it: in either order."""
        if self._first is None:
            names = {tuple(full.split()) for full in self.keys.every_name()}
            self._first, self._last = collections.Counter(n[0] for n in names), collections.Counter(n[-1] for n in names)
            self._all = max(len(names), 1)
        words = full.removeprefix(TURNED).split()
        if full.startswith(TURNED):
            has = lambda word: max(self._first[word] + self._last[word] - 1, 0)
            return has(words[0]) * has(words[-1]) / self._all
        return max(self._first[words[0]] - 1, 0) * max(self._last[words[-1]] - 1, 0) / self._all

    def size(self, full):
        """Whether the name is common here."""
        return self.others(full) >= COMMON

    def against(self, full, one, other, met=False):
        """NO, ASK or None: these two sets of identities, of one full name. met: they stand on one mail or in one conversation."""
        self.common[full] = self.size(full)
        return self._told(full, one, other, met)

    def joining(self, union, full, one, other, met=False):
        """against, for everyone each of these is by now: two people never become one through a third address of either."""
        sides = [union.members[union.find(i)] for i in (one, other)]
        return self.against(full, *sides, met) if sides[0] is not sides[1] else None

    def keep(self, union, one, other, why):
        """These two are one person already by their name: they stay so, unless something says they are two."""
        full, (one_side, other_side) = self.keys.name_of(one, other), (union.members[union.find(i)] for i in (one, other))
        if why == 'spelling':
            if one_side is not other_side and self.sign(one_side, other_side) != NO:
                union.join(one, other, why)
        elif one_side is not other_side and self._told(full, one_side, other_side) != NO and union.join(one, other, why):
            self.common[full] = self.size(full)

    def _told(self, full, one, other, met=False):
        return self._noted(one, other, *self._against(full, one, other, met))

    def _noted(self, one, other, found, why):
        if found == NO:
            self.two.update({frozenset((a, b)): why for a in one for b in other})
        return found

    def sign(self, one, other, only=True):
        """The same for two whose names are only alike (machine/graph/spellings.py): NO, ASK, or None when one thing more agrees. only:
        nobody else has either's name; else, and when the name is common here, a company or a mail in common may be the other's, and only
        what is one person's own counts."""
        names = {TURNED + full for i in (*one, *other) for full in self.keys.carried.get(i) or ()}
        self.common.update({full: self.size(full) for full in names})
        here, there = self._sides(one, other)
        if why := self._two(here, there, one, other):
            return self._noted(one, other, NO, why)
        if self._differ(here, there, 'country') or self._talks(one, other):
            return ASK
        sites = [set().union(*(s['site'] for s in side)) for side in (here, there)]
        if not only or any(self.common[full] for full in names) or sites[0] & sites[1]:  # both at one company: two colleagues, or one
            return None if self._own(here, there) else ASK
        agrees = self._agree(here, there, one, other, whole=True) or self._apart_sites(one, other) and self.keys.on_one_message(one, other)
        return None if agrees else ASK

    def _sides(self, one, other):
        return ([self._says(i) for i in sorted(ids)] for ids in (one, other))

    @staticmethod
    def _differ(here, there, what):
        a, b = (set().union(*(s[what] for s in side)) for side in (here, there))
        return bool(a and b and not a & b)

    def _two(self, here, there, one, other):
        """What says these are two people whatever they are called, or None."""
        for what in ('born', 'profile'):
            if self._differ(here, there, what):
                return what
        return None if all(self._may_be_ones(a, b) for a, b in self._talks(one, other)) else 'talk'

    def _talks(self, one, other):
        """The addresses of these two that both write in one conversation, and stand on one mail there."""
        mails = lambda ids: [i for i in ids if i.startswith('email:')]
        return [(a, b) for a in mails(one) for b in mails(other) if self.read.talk_together(a, b)]

    def _against(self, full, one, other, met):
        here, there = self._sides(one, other)
        if why := self._two(here, there, one, other):
            return NO, why
        common = self.size(full)
        if self._differ(here, there, 'country'):  # people move, and an address book is not kept up: not enough against a rare name
            return (NO if common else ASK), 'country'
        if self._talks(one, other):
            return ASK, 'talk'
        return (ASK, 'common') if common and not (met and self._apart_sites(one, other) or self._agree(here, there, one, other)) else (None, None)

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
                            'country': {enrichment.place_country(value('location'))} - {None},
                            'site': {site} - self.keys.freemail - {''}, 'works': {w for w in works if w}, 'headline': {headline} - {None, ''},
                            'phones': {n[-9:] for n in (re.sub(r'\D', '', v) for v in (value('phone'), i[3:] if i.startswith('wa:') else '')) if len(n) >= 9}}
        return self.said[i]

    @staticmethod
    def _apart_sites(one, other):
        """Two addresses on one mail that never answer one another (talk) are mostly one person's, at work and at home, or before and after
        another job. At one website they may as well be two colleagues of one name."""
        sites = [{i.rsplit('@', 1)[-1] for i in ids if i.startswith('email:')} for ids in (one, other)]
        return all(sites) and not sites[0] & sites[1]

    @staticmethod
    def _company(here, there, whole=False):
        """Whether one side's company is the one the other writes from, None when that isn't known of both. whole: by all of its name,
        not how it begins (River Works at riverlabs.example)."""
        every = lambda side, what: set().union(*(s[what] for s in side))
        known = None
        for texts, sites in ((here, there), (there, here)):
            at, said, headlines = every(sites, 'site'), every(texts, 'works'), every(texts, 'headline')
            names, inside = (chat_proof.is_company, chat_proof.is_company) if whole else (chat_proof.names_company, chat_proof.company_in)
            if any(names(text, site) for text in said for site in at) or any(inside(text, site) for text in headlines for site in at):
                return True
            known = False if at and (said or headlines) else known
        return known

    def company(self, one, other):
        """The same of two identities, in words, to count (machine/graph/parted.py)."""
        return {True: 'the same', False: 'another', None: 'not known'}[self._company([self._says(one)], [self._says(other)])]

    @staticmethod
    def _own(here, there):
        """Whether both have one birthday, LinkedIn profile or phone number."""
        every = lambda side, what: set().union(*(s[what] for s in side))
        return any(every(here, what) & every(there, what) for what in ('born', 'profile', 'phones'))

    def _agree(self, here, there, one, other, whole=False):
        """Whether one thing besides the name is the same on both sides: a birthday, profile or phone number, the company one says and
        the other writes from, a small project, or who it is to the owner (join_keys.Keys.agree). Not a city: too many live there."""
        if self._own(here, there) or self._company(here, there, whole):
            return True
        return self.keys.small_together(self.db, one, other)


def before(db, only=None):
    """[(a, b, why)] of the people the last build made one by their name. only: these identifiers' (machine/graph/part.py)."""
    rows = (db.execute("SELECT json_extract(info,'$.joined') FROM graph_nodes WHERE kind='person'") if only is None else
            db.execute("SELECT json_extract(info,'$.joined') FROM graph_nodes WHERE kind='person' AND id IN (SELECT value FROM json_each(?))", (json.dumps(sorted(only)),)))
    return sorted((j['a'], j['b'], j['by']) for (joined,) in rows if joined for j in json.loads(joined) if j.get('by') in WHY)
