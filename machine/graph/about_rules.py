"""Which people, organizations and projects a document is about, read from its own words: no model, no network.

Naming someone is not being about them: a guest list, a daily note and an example in a price rule name people too. A
document is about a record when

- its title or its folder names it (a note's folder is where its owner filed it); a title that names more than
  MOST_ON of them is a list and names none; or
- its text keeps coming back to it: named in full once, MENTIONS times in all, in at least a third of its parts, and
  more than half of what the text says about records of its kind (three in four for a person); or
- it opens with it (in its first OPENING words), names no other record of that kind, and comes back to it; or it starts
  with it (START): people write "Ann Example wants to move" and go on with "she". A project opened with, or named twice,
  is what the document is for.

Who does the work of a project is named in its notes again and again: when the title, the folder or the opening names a
project of theirs, a text that keeps coming back to them is the project's, not theirs.

Other people a text calls by a first name the owner knows count against the one it seems to be about: that is a
meeting or a plan, not a note about a person.

Who a name is:

- a person by their full name, whole and in capitals; their first or last name alone counts only after that, and only
  when nobody else in the document has it. A longer name around it is someone or something else ("Costa-Ruiz", "Grace
  Hill Road");
- two people with one name: the one whose address or organization the document has, else nobody;
- an organization by its name, or by the first word of it when its own mail domain says it is called that;
- a one-word name is often just a word ("Front", "Website"): it counts only beside something of the record's own (its
  domain, its people, its organizations), or for an organization when the text writes it as a name throughout;
- a project by its name in the title or the folder, never beside another organization's own title ("Annual report
  2019 Oakline Logistics").

A wrong document is worse than a missing one, so whatever stays open is left out."""
import collections
import re

from machine import folding, people_names

MOST_ON = 3        # records of one kind a title may name and still be about them
MENTIONS = 3       # times a text names a record it is about
SPREAD = 1 / 3     # of its parts
OPENING = 40       # words a document opens with
START = 2          # words before a name a text starts with ("Called Ann Example"), its own title repeated aside
TEXT_CHARS = 60_000
TOKEN = re.compile(r'\w+')
HOST = re.compile(r'(?<![\w-])(?:([\w.+-]{1,64})@)?((?:[\w-]{1,63}\.){1,8}[a-z][\w-]{1,62})')  # an address or a domain, folded; bounded as names in DNS and mail are
Record = collections.namedtuple('Record', 'id kind name addresses domains org people orgs', defaults=((), (), None, (), ()))
Word = collections.namedtuple('Word', 'text capital part glued start item')  # glued: only spaces before it; start: begins a sentence; item: in a list


def key_of(record):
    """The words a record is looked for by, or () when its name can't say who it is."""
    if record.kind == 'person':
        return tuple(folding.letters(people_names.person_name(record.name))) if people_names.plain_name(record.name) else ()
    found = tuple(folding.words(record.name))
    return found if sum(map(len, found)) >= 3 else ()


def within(key, org, keys):
    """Whether a project's name (its words) has this organization's in it: whole, or its short form when it has one."""
    return any(key[i:i + len(k)] == k for k in (org, org[:1]) if k in keys for i in range(len(key)))


class Names:
    """The records a document can name, by their words. records: Record rows, without the owner's own."""

    def __init__(self, records):
        self.records = {r.id: r for r in records}
        self.keys, self.first, self.domains = collections.defaultdict(set), collections.defaultdict(set), collections.defaultdict(set)
        for r in self.records.values():
            key = key_of(r)
            if not key or r.kind == 'person' and len(key) < 2:
                continue
            self.keys[key].add(r.id)
            if r.kind == 'org' and len(key) > 1 and any(d.split('.')[0] == key[0] for d in r.domains) and len(key[0]) >= 4:
                self.keys[key[:1]].add(r.id)  # "Fernhill", for Fernhill Clinics at fernhill.example
        for r in self.records.values():
            for d in r.domains:
                self.domains[d].add(r.id)
        # "Fernhill rollout" says Fernhill Clinics too: the project's own organizations its name begins with, or has whole
        self.inside = {r.id: {o for o in r.orgs if (k := key_of(self.records[o]) if o in self.records else ()) and within(key_of(r), k, self.keys)}
                       for r in self.records.values() if r.kind == 'project'}
        self.given = {k[0]: None for k in self.keys if any(self.records[i].kind == 'person' for i in self.keys[k])}  # first names somebody has
        self.addresses = {a: r.id for r in self.records.values() for a in r.addresses}
        self.longest = max(map(len, self.keys), default=0)


def words_of(text):
    """The words of a text with what tells a name: its capital, its part (paragraph) and what is right before it."""
    out, part, end = [], 0, 0
    text = str(text or '')
    for m in TOKEN.finditer(text):
        between = text[end:m.start()]
        if '\n\n' in between or '\n-' in between or '\n*' in between or '\n#' in between:
            part += 1
        raw = m[0]
        if '\n' in between or not out:
            item = bool(re.search(r'(?:^|\n)[^\S\n]*[-*+•]\s', between + ' '))
        out.append(Word(folding.fold(raw), raw[:1].isupper() or not raw[:1].islower() and raw[:1].isalpha(), part,
                        bool(out) and between.strip(' ') in ('', '-') and '\n' not in between, not out or bool(re.search(r'[.!?:\n]', between)), item))
        end = m.end()
    return out


def hits(names, words):
    """[(record ids, first word's place, how many words)]: the names in the words, the longest first, none twice."""
    out, at = [], 0
    while at < len(words):
        for size in range(min(names.longest, len(words) - at), 0, -1):
            span = words[at:at + size]
            ids = names.keys.get(tuple(w.text for w in span))
            if ids and any(not w.glued for w in span[1:]):
                ids = None
            if ids:
                multi = {i for i in ids if names.records[i].kind == 'project' and size > 1}  # "the fernhill rollout"
                kept = ids if span[0].capital and span[-1].capital else multi
                if kept:
                    out.append((frozenset(kept), at, size))
                    at += size
                    break
        else:
            at += 1
    return out


def longer(names, words, at, size):
    """Whether a person's name found there goes on into something longer ("Grace Hill Road", "Costa-Ruiz")."""
    after = words[at + size] if at + size < len(words) else None
    return bool(after and after.glued and after.capital and not any((after.text,) == k[:1] for k in names.keys))


def judge(names, title, text, folder=''):
    """{record id: 'title', 'folder' or 'text'}: the records a document is about."""
    head, body = words_of(title), words_of(str(text or '')[:TEXT_CHARS])
    place = words_of(str(folder or '').replace('/', '\n\n'))
    written = HOST.findall(folding.fold(f'{title}\n{text}'[:TEXT_CHARS]))
    seen_addresses = {names.addresses.get(f'{local}@{host}') for local, host in written if local} - {None}
    seen_domains = set().union(*(names.domains[h] for _, host in written for h in (host, host.removeprefix('www.')) if h in names.domains))
    found = {'title': hits(names, head), 'folder': hits(names, place), 'text': hits(names, body)}
    sources = {'title': head, 'folder': place, 'text': body}
    capitals = {(w.text,) for w in head + body if w.capital}
    # a one-word organization ("Front") is no proof of anything by itself
    named = {i for rows in found.values() for ids, _, size in rows if len(ids) == 1 for i in ids
             if size > 1 or len(key_of(names.records[i])) > 1}

    def backed(i):
        """Something of the record's own is in the document besides its name."""
        r = names.records[i]
        if len({key_of(names.records[p])[:1] for p in r.people if p in names.records} & capitals) > 1:
            return True  # two of a project's people, by their first names
        return bool(i in seen_addresses or i in seen_domains or r.org and (r.org in named or r.org in seen_domains)
                    or any(p in named or p in seen_addresses for p in r.people) or any(o in named or o in seen_domains for o in r.orgs))

    def one(ids, where, at, size):
        """The record a name found there is, or None."""
        kinds = {names.records[i].kind for i in ids}
        ids = {i for i in ids if names.records[i].kind == 'person'} if 'person' in kinds else ids
        if len(ids) > 1:
            ids = {i for i in ids if backed(i)}
        if len(ids) != 1:
            return None
        i = next(iter(ids))
        r = names.records[i]
        if r.kind == 'person':
            if longer(names, sources[where], at, size) and not full_elsewhere(i, where):
                return None
        elif size == 1 and where != 'folder' and not backed(i):
            word = sources[where][at].text
            if r.kind == 'project':
                return None
            plain = sum(w.text == word and not w.capital for w in head + body)
            inside = sum(w.text == word and w.capital and not w.start for w in body)
            if plain or inside < 1 or sum(w.text == word for w in body) < 2:
                return None
        return i

    def full_elsewhere(i, where):
        return any(i in ids and not longer(names, sources[w], at, size) for w, rows in found.items() if w != where for ids, at, size in rows)

    out = {}
    for where in ('title', 'folder'):
        on = collections.defaultdict(list)
        for ids, at, size in found[where]:
            i = one(ids, where, at, size)
            if i:
                on[names.records[i].kind].append(i)
        orgs = set(on['org'])
        for kind, ids in on.items():
            for i in dict.fromkeys(ids):
                r = names.records[i]
                if len(set(ids)) > MOST_ON or kind == 'project' and orgs - set(r.orgs):
                    continue
                out.setdefault(i, where)
                for o in names.inside.get(i, ()):
                    out.setdefault(o, where)

    # ---- the text: what it keeps coming back to
    parts = len({w.part for w in body}) or 1
    counts, spread = collections.Counter(), collections.defaultdict(set)
    taken = set()
    for ids, at, size in found['text']:
        i = one(ids, 'text', at, size)
        taken.update(range(at, at + size))
        if i:
            counts[i] += 1
            spread[i].add(body[at].part)
    people = [i for i in counts if names.records[i].kind == 'person']
    short = collections.defaultdict(set)
    for i in people:
        for w in key_of(names.records[i]):
            short[w].add(i)
    for n, w in enumerate(body):
        if n not in taken and w.capital and len(short.get(w.text, ())) == 1:
            i = next(iter(short[w.text]))
            counts[i] += 1
            spread[i].add(w.part)
    total = collections.Counter()
    for i, n in counts.items():
        total[names.records[i].kind] += n
    others = sum(1 for n, w in enumerate(body) if n not in taken and w.capital and w.text in names.given and w.text not in short)
    total['person'] += others
    said = {one(ids, 'text', at, size) or ids for ids, at, size in found['text']}  # a name two people share is one more person
    alone = collections.Counter(names.records[i if isinstance(i, str) else min(i)].kind for i in said)
    alone['person'] += bool(others)
    title_again = len(head) if [w.text for w in body[:len(head)]] == [w.text for w in head] else 0
    opens = {i: at - title_again for ids, at, size in reversed(found['text']) if at < OPENING and (i := one(ids, 'text', at, size))}
    first_part = body[title_again].part if title_again < len(body) else 0
    told = bool(out)  # the title or folder says what it is about: how it opens says no more
    for i, n in counts.items():
        kind = names.records[i].kind
        only = alone[kind] == 1
        if (n >= MENTIONS and len(spread[i]) >= max(2, parts * SPREAD) and n > (total[kind] - n) * (3 if kind == 'person' else 1)
                or i in opens and only and not told and (
                    opens[i] <= START and body[opens[i] + title_again].part == first_part or kind == 'project'
                    or n > 1 and not body[opens[i] + title_again].item)
                or kind == 'project' and n > 1 and only):
            out.setdefault(i, 'text')
            for o in names.inside.get(i, ()):
                out.setdefault(o, 'text')
    work = {p for i, why in out.items() if names.records[i].kind == 'project' and (why != 'text' or i in opens) for p in names.records[i].people}
    return {i: why for i, why in out.items() if why != 'text' or names.records[i].kind != 'person' or i not in work}
