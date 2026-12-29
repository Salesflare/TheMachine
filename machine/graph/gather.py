"""What the passes of a Graph build work on, from the lists (machine/graph/lists.py) instead of from every message: the
same names, keys and contact as read_identities and weigh_contact give."""
import collections
import datetime as dt
import json
import math
import types

from machine import feature_flags
from machine.graph import by_name, chat_proof, core as graph, fill, follow, join_keys, lists, part as parts, setup
from machine.graph.identities import Rules, count_name
from machine.graph.lists import HEADLINE, LIVE, MEETING, ONCE  # the other bits are in the SQL, as numbers
from machine.graph.same_person import PROJECT_EVIDENCE
from machine.graph.strength import PAIR_UNIT
from machine.graph.units import FIXED, UNIT, day_age, fade_day, faded_days, units
from machine import mail_senders

ORDINAL = dt.date.fromordinal


NAMED_ON_A_MESSAGE = ('SELECT DISTINCT event_id FROM graph_on WHERE n=? AND bits&1 AND name IN (SELECT value FROM json_each(?))')
NAMED_IN_A_TALK = ("SELECT DISTINCT m.account||' '||m.talk FROM graph_on o JOIN graph_message m ON m.event_id=o.event_id WHERE o.n=? AND o.bits&1 "
                   'AND o.name IN (SELECT value FROM json_each(?)) AND m.exact')
ON_THESE_MESSAGES = ('SELECT DISTINCT o.event_id FROM json_each(?) w CROSS JOIN graph_on o ON o.event_id=w.value WHERE o.n=? AND o.bits&1 '
                     'AND o.name IN (SELECT value FROM json_each(?))')
IN_THESE_TALKS = ("SELECT DISTINCT m.account||' '||m.talk FROM json_each(?) w CROSS JOIN graph_message m ON m.talk=w.value CROSS JOIN graph_on o ON o.event_id=m.event_id "
                  'WHERE o.n=? AND o.bits&1 AND o.name IN (SELECT value FROM json_each(?)) AND m.exact')

MEETINGS = ('SELECT o.event_id,p.n FROM graph_on o CROSS JOIN graph_on p ON p.event_id=o.event_id WHERE o.n=? AND o.bits&1 '
            'AND o.bits&524288 AND o.role=2 AND p.bits&1 AND p.role=2')
MEETINGS_OF_THESE = ('SELECT o.event_id,p.n FROM json_each(?) w CROSS JOIN graph_on o ON o.event_id=w.value CROSS JOIN graph_on p ON p.event_id=o.event_id '
                     'WHERE o.n=? AND o.bits&1 AND o.bits&524288 AND o.role=2 AND p.bits&1 AND p.role=2')


class Keys(join_keys.Keys):
    """The join keys, with what a pair has in common looked up in the lists when a join asks for it."""

    def __init__(self, found, config, owner):
        super().__init__(config, owner, graph.plain_name, graph.account_side, graph.FREEMAIL)
        self.found, self.signals = found, Earliest(found)

    def every_name(self):
        names = [r[0] for r in self.found.plain('SELECT DISTINCT name FROM graph_names_on')]
        self.found.who.read(set(names))
        texts = (self.found.id(n).removeprefix('name:') for n in names)
        return {full for text in texts if '@' not in text and (full := self.plain_name(text)) and full not in self.owner.names}

    def joined(self, ids):
        labels = self._labels
        super().joined(ids)
        self._labels = labels  # small_of, for the next build

    def small_of(self, ids):
        """{identifier: the projects it is on that are small enough for agree}."""
        known = self.labels(self.found.db)
        small = lambda i: sorted(p for p in self.on_projects((i,), known) if known['weights'].get(p, 1.0) >= PROJECT_EVIDENCE)
        return {i: found for i in ids if (found := small(i))}

    def together(self):
        """The same full name on two identities in one message, then in one conversation (join_keys.Keys.together)."""
        by_name = collections.defaultdict(list)
        for identifier, names in self.carried.items():
            if not self.shared(identifier):
                for full in names:
                    by_name[full].append(identifier)
        pairs = set()
        for full, group in by_name.items():
            if len(group) < 2:
                continue
            for thread in (False, True):
                for at_once in self.found.named_together(full, group, thread):
                    first, *others = sorted(at_once, key=join_keys.email_first)
                    pairs |= {(thread, join_keys.email_first(first), join_keys.email_first(o)) for o in others}
        for thread, (*_, one), (*_, other) in sorted(pairs):
            yield one, other, 'thread' if thread else 'message'

    def on_one_message(self, work, chat):
        return bool(self.found.events_of(work) & self.found.events_of(chat))

    def on_projects(self, side, known):
        """The projects their own messages are on, or a conversation of theirs is on."""
        return set().union(self.found.projects_of(side, known['events']), *(known['projects'].get(i, ()) for i in side))

    def on_messages(self, events):
        for e in events:
            for identifier, _ in self.found.on(e):
                yield identifier, e


class Earliest:
    """Keys.signals, for the permanent ids (machine/store/entities.py): of an identifier's messages, the first."""

    def __init__(self, found):
        self.found = found

    def get(self, identifier):
        n = self.found.number(identifier)
        row = n is not None and self.found.db.execute('SELECT min(event_id) FROM graph_on WHERE n=? AND bits&1', (n,)).fetchone()
        return row and row[0] is not None and (row[0],) or None


class Gathered:
    """One build's reader of the lists: core._build_in asks it what it asks of the messages otherwise."""

    def __init__(self, db, every=False, earlier=False):
        self.earlier = earlier  # lists an earlier version filled will do: only for counting (parted.dry_run), never for a build
        self.every = every  # everyone's rows, not only those of what changed since the last build from the lists (unless it is a part's)
        self.db, self._on, self._labelled, self._written = db, {}, None, {}
        self._due, self._days, self._made, self.booked = None, {}, {}, {}  # booked: chat -> the first name of a pair a meeting speaks for (chat_proof)
        self.nodes, self.some_rows = None, False
        self.read_at = None
        self.read = self.past = None

    def count(self):
        """How many signals there are, in the build's snapshot (past: how many history rows count)."""
        self.read, self.past = lists.still_counted(lists.state(self.db)) or lists.counted(self.db)
        return self.read

    def evidence(self, db, config):
        return lists.own_evidence(db, config, lists.Who(db))

    def identities(self, db, owner, config, current, kin=None, before=None, wider=None):
        """read_identities' answer. before, wider: of only the people a change concerns, when it can be told (part.of)."""
        self.rules = Rules(db, owner)
        self.it = it = lists.Lists(db, owner, self.rules, config, current)
        self.who, self.current, self.tz, self.owner = it.who, current, it.tz, owner
        self.read_at = lists.state(db).get('read')
        if not self.earlier and lists.state(db).get('with') != fill.made_with(db, it):
            raise graph.Outdated()  # an address of the owner's was found just now (setup.prepare): their messages count another way
        self.cap = units(graph.DAY_CAP)
        self.names, self.raw, self.config = None, {}, config
        self.noted = follow.noted(db)
        self.keys = Keys(self, config, owner)
        self.met_before_this, self.met_already = lambda address, mailed: (), lambda address: None  # part.Part's, once there is one
        if feature_flags.on(config, by_name.FLAG):
            self.keys.careful = by_name.ByName(db, self, self.keys)
        self.part = parts.of(self, config, kin, before, wider)
        self._identities(config)
        return (self.rules.kept, self.mailings, self.listed, self.rules.warmup, self.rules.gone, None, self.names, self.x_names, self.crm_names,
                self.paying_names, self.said_orgs, self.appears, None, self.headlines, self.keys, self.senders, self.wrote, self.call_only)

    def id(self, n):
        return self.who.text(n)

    def plain(self, sql, values=()):
        """Rows as tuples: numbers, or what is opened here."""
        cursor = self.db.cursor()
        cursor.row_factory = None
        return cursor.execute(sql, values)

    def rows(self, every, some, *more):
        """The rows of everyone, or of the part's people only (some reads their numbers from json_each(?))."""
        if self.part is None:
            yield from self.plain(every)
            return
        cursor = self.db.cursor()
        cursor.row_factory = None
        for chunk in lists.chunks(more[0] if more else self.mine):
            yield from cursor.execute(some, (json.dumps(chunk),))

    def _identities(self, config):
        id_ = self.id
        self.mine = None if self.part is None else sorted(n for i in self.part.fresh if (n := self.number(i)) is not None)
        flags = {r[0]: r[1:] for r in self.rows('SELECT n,written,listed,list_id,headline,calls,signals,sender FROM graph_flags',
                                                'SELECT n,written,listed,list_id,headline,calls,signals,sender FROM graph_flags WHERE n IN (SELECT value FROM json_each(?))')}
        self.numbers = {n for n, f in flags.items() if f[4] or f[5]}  # on some message that counts
        names = list(self.rows('SELECT n,name,c FROM graph_names_on', 'SELECT n,name,c FROM graph_names_on WHERE n IN (SELECT value FROM json_each(?))'))
        self.who.read({*flags, *(r[1] for r in names)})
        self.known = {id_(n) for n in self.numbers} - {None}
        self.listed = {id_(n) for n, f in flags.items() if f[1]}
        self.headlines = {id_(n) for n, f in flags.items() if f[3]}
        self.call_only = {id_(n) for n, f in flags.items() if f[4] and not f[5]}
        self.senders = {id_(n): n for n, f in flags.items() if f[6]}
        self.names, self.said_orgs, self.said_by = (collections.defaultdict(collections.Counter) for _ in range(3))
        keys = self.keys
        keys.only = None if self.part is None else self.part.fresh
        keys.lists |= {id_(n) for n, f in flags.items() if f[2]}
        self.named = collections.defaultdict(lambda: collections.defaultdict(set))  # person's number -> full name -> its names' numbers
        for n, name, c in names:
            identifier, text = id_(n), id_(name).removeprefix('name:')
            count_name(self.names, self.said_orgs, identifier, text, c)
            if identifier.startswith('email:') and identifier.rsplit('@', 1)[1] in self.said_orgs and '@' not in text and (
                    org := graph.org_from_name(text, identifier.rsplit('@', 1)[1])):
                self.said_by[identifier][org] += c
            full = keys.carries(identifier, text)
            if full:
                self.named[n][full].add(name)
        for n, account, crm in self.rows('SELECT n,account,crm FROM graph_accounts', 'SELECT n,account,crm FROM graph_accounts WHERE n IN (SELECT value FROM json_each(?))'):
            keys.seen(id_(n), 'work' if crm else keys.side_of_account.get(account or None))
        self._says()
        self.wrote = {}
        for n, last, checked in self.rows('SELECT t.n,(SELECT max(o.at) FROM graph_on o WHERE o.n=t.n AND o.bits&4096),'
                                          '(SELECT max(o.at) FROM graph_on o WHERE o.n=t.n AND o.bits&8192) FROM graph_flags t WHERE t.sender+t.written+t.signals>0',
                                          'SELECT t.n,(SELECT max(o.at) FROM graph_on o WHERE o.n=t.n AND o.bits&4096),'
                                          '(SELECT max(o.at) FROM graph_on o WHERE o.n=t.n AND o.bits&8192) FROM graph_flags t '
                                          'WHERE t.sender+t.written+t.signals>0 AND t.n IN (SELECT value FROM json_each(?))'):
            if last is not None:
                self.wrote[id_(n)] = [lists.moment(last), None if checked is None else lists.moment(checked)]
        self._mailings()

    def _says(self):
        """The latest name a CRM or Stripe has for a domain, an X handle, and where someone shows up."""
        self.appears, latest = collections.defaultdict(set), {'crm': {}, 'paying': {}, 'x': {}}
        rows = list(self.rows('SELECT what,key,value,at,event_id FROM graph_says', 'SELECT what,key,value,at,event_id FROM graph_says WHERE key IN (SELECT value FROM json_each(?))'))
        self.who.read({n for r in rows for n in (r[1], r[2])})
        for what, key, value, at, event_id in rows:
            key, value = self.id(key), self.id(value).removeprefix('name:')
            if what == 'appears':
                self.appears[key].add(value)
            else:
                latest[what][key] = max(latest[what].get(key, ((), '')), ((at, event_id), value))
        self.crm_names, self.paying_names, self.x_names = ({k: v for k, (_, v) in latest[w].items()} for w in ('crm', 'paying', 'x'))
        if self.part is not None:
            self.crm_names, self.paying_names, self.x_names = (parts.Answers(lambda key, what=what: self._latest(what, key)) for what in ('crm', 'paying', 'x'))
            mine, self.said_orgs = self.said_orgs, parts.Answers(self._said)
            self.said_mine = mine

    def _latest(self, what, key):
        n = self.number(key)
        rows = [] if n is None else self.db.execute('SELECT at,event_id,value FROM graph_says WHERE key=? AND what=?', (n, what)).fetchall()
        return max(((r[0], r[1]), self.id(r[2]).removeprefix('name:')) for r in rows)[1] if rows else None

    def _said(self, domain):
        """The names a domain's senders give their company, those outside the part as last kept."""
        out = collections.Counter(self.said_mine.get(domain))
        for row in self.part.others(self.part.stored.find('q', domain)).values():
            out.update(row['said'][domain])
        return out or None

    def paying(self, identifiers):
        """Domains that pay the owner: all, or of these people."""
        return set(self.paying_names) if self.part is None else {d for i in identifiers if '@' in i and (d := i.rsplit('@', 1)[1]) in self.paying_names}

    def said_of(self, ids):
        """{domain: {company: how often}} that these identifiers' names say."""
        out = collections.defaultdict(collections.Counter)
        for i in ids:
            if i in self.said_by:
                out[i.rsplit('@', 1)[1]].update(self.said_by[i])
        return out

    def names_of(self, ids):
        """{identifier: (the name it goes by, every full name it goes by or carries)}, with what the directory and the owner
        say, as the joins have it; asked before those too (part.Part.reach)."""
        ids = set(ids)
        if self.names is None:
            self._raw(ids - self.raw.keys())
        out = {}
        for i in ids:
            names = (self.raw if self.names is None else self.names).get(i)
            carried = self.carried_raw[i] if self.names is None else self.keys.carried.get(i, ())
            if names or carried:
                best = next(iter(graph.most_seen(names or {})), None)
                out[i] = (best, {*carried, *([graph.plain_name(best)] if best else ())} - {None})
        return out

    def _raw(self, ids):
        if not self.raw:
            self.carried_raw = collections.defaultdict(set)
        names, nothing = collections.defaultdict(collections.Counter), collections.defaultdict(collections.Counter)
        number_of = {n: i for i in ids if (n := self.number(i)) is not None}
        rows = []
        cursor = self.db.cursor()
        cursor.row_factory = None
        for chunk in lists.chunks(number_of):
            rows += cursor.execute('SELECT n,name,c FROM graph_names_on WHERE n IN (SELECT value FROM json_each(?))', (json.dumps(chunk),)).fetchall()
        self.who.read({r[1] for r in rows})
        for n, name, c in rows:
            text = self.id(name).removeprefix('name:')
            count_name(names, nothing, number_of[n], text, c)
            if '@' not in text and (full := graph.plain_name(text)):
                self.carried_raw[number_of[n]].add(full)
        for chunk in lists.chunks(ids):
            for i, name, email in cursor.execute('SELECT identifier,name,email FROM identity_names WHERE identifier IN (SELECT value FROM json_each(?))', (json.dumps(chunk),)):
                if name and not (email and self.rules.gone('email:' + email.lower())):
                    names[i][graph.person_name(name)] += 3
            for i, name in cursor.execute("SELECT identifier,name FROM manual_nodes WHERE kind='person' AND identifier IN (SELECT value FROM json_each(?))", (json.dumps(chunk),)):
                names[i][graph.person_name(name) or name] += 5
        self.raw.update({i: names.get(i) or {} for i in ids})

    def urls(self, ids):
        """{identifier: the LinkedIn profile a lookup found for it}."""
        out = {}
        for chunk in lists.chunks(ids):
            for i, url in self.db.execute("SELECT identifier,json_extract(profile,'$.linkedin_url') FROM person_profiles WHERE status='found' AND profile IS NOT NULL "
                                          'AND identifier IN (SELECT value FROM json_each(?))', (json.dumps(chunk),)):
                if key := graph.linkedin_key(url):
                    out[i] = key
        return out

    def _mailings(self):
        today = fade_day(self.current, self.tz)
        self.mailings = mail_senders.Hidden(graph.FLOOR, lambda at: at.astimezone(self.tz).date(), lambda n: n,
                                            lambda days: faded_days(days, today, graph.HALF_LIFE['person'], math.inf))
        why_of = {v: k for k, v in lists.SAID.items()}
        rows = list(self.rows('SELECT n,at,units,name,why FROM graph_on WHERE bits&16384 ORDER BY n,at',
                              'SELECT n,at,units,name,why FROM graph_on WHERE n IN (SELECT value FROM json_each(?)) AND bits&16384 ORDER BY n,at'))
        self.who.read({r[0] for r in rows} | {r[3] for r in rows if r[3]})
        for n, at, unit, name, why in rows:
            self.mailings.add([(self.id(n), self.id(name).removeprefix('name:') if name else None, unit, None)], why_of[why], lists.moment(at))
        self.mailings.settle()

    # What the joins ask

    def number(self, identifier):
        return self.who.number(identifier, make=False)

    def events_of(self, identifiers):
        return {r[0] for i in identifiers if (n := self.number(i)) is not None
                for r in self.db.execute('SELECT event_id FROM graph_on WHERE n=? AND bits&1', (n,))}

    def projects_of(self, identifiers, events):
        """The projects of the messages that are theirs, or in a conversation of theirs. events: {message: its projects}."""
        if self._labelled is None:  # once for everyone: {person's number: those projects}
            self._labelled, talks = collections.defaultdict(set), collections.defaultdict(set)
            # one with nobody on it (moved to Spam) says nothing of its conversation
            for e, talk, account in self._of('SELECT m.event_id,m.talk,m.account FROM json_each(?) w JOIN graph_message m ON m.event_id=w.value '
                                             'WHERE EXISTS(SELECT 1 FROM graph_on o WHERE o.event_id=m.event_id AND o.bits&1)', events):
                talks[talk, account] |= set(events[e])
            for (talk, account), projects in talks.items():
                for (n,) in self.plain('SELECT DISTINCT o.n FROM graph_message m JOIN graph_on o ON o.event_id=m.event_id WHERE m.talk=? AND m.account IS ? '
                                       'AND o.bits&1', (talk, account)):
                    self._labelled[n] |= projects
        return set().union(*(self._labelled.get(self.number(i), ()) for i in identifiers))

    def named_together(self, full, group, thread):
        """The identities of group that carry this full name in one message (or, thread, one exact conversation)."""
        where, asked = collections.defaultdict(set), []
        for i in group:
            n, names = self.number(i), json.dumps(sorted(self.named[self.number(i)][full]))
            asked.append((self.plain('SELECT total(c) FROM graph_names_on WHERE n=? AND name IN (SELECT value FROM json_each(?))', (n, names)).fetchone()[0], i, n, names))
        *few, (most, last, n, names) = sorted(asked)
        for _, identifier, *of in few:
            for (key,) in self.plain(NAMED_IN_A_TALK if thread else NAMED_ON_A_MESSAGE, of):
                where[key].add(identifier)
        if None in where or 4 * len(where) > most:
            found = self.plain(NAMED_IN_A_TALK if thread else NAMED_ON_A_MESSAGE, (n, names))
        elif thread:  # whoever is on most messages is only looked for where the others are
            found = self.plain(IN_THESE_TALKS, (json.dumps(sorted({int(key.rsplit(' ', 1)[1]) for key in where})), n, names))
        else:
            found = self.plain(ON_THESE_MESSAGES, (json.dumps(sorted(where)), n, names))
        for (key,) in found:
            where[key].add(last)
        return {frozenset(v) for v in where.values() if len(v) > 1}

    def mails(self, identifier, limit):
        """The latest signals an address wrote (signature_pairs)."""
        return [r[0] for r in self.db.execute('SELECT event_id FROM graph_on WHERE n=? AND bits&2048 ORDER BY at DESC,event_id DESC LIMIT ?',
                                              (self.number(identifier), limit))]

    def chats(self):
        """chat_proof.Read.chats."""
        chats, latest = collections.defaultdict(list), {}
        for n in sorted(self.numbers):
            identifier = self.id(n)
            if identifier.split(':', 1)[0] in chat_proof.SPACES:
                for at, event_id, role, bits in self.plain('SELECT at,event_id,role,bits FROM graph_on WHERE n=? AND bits&4 AND role IN (0,1)', (n,)):
                    chats[identifier].append((lists.moment(at), event_id, role == 0))
                    if bits & HEADLINE:
                        latest[identifier] = event_id  # rows come by time
        found = self._metadata(latest.values())
        return chats, {c: found[e]['headline'] for c, e in latest.items() if found.get(e, {}).get('headline')}

    def written_in(self, chat):
        """The addresses written in a person's own chat, by either; never one of someone deleted for good."""
        if chat not in self._written:
            events = [r[0] for r in self.db.execute('SELECT event_id FROM graph_on WHERE n=? AND bits&4 AND role IN (0,1)', (self.number(chat),))]
            found = {a for chunk in lists.chunks(events) for (body,) in self.db.execute('SELECT body FROM events WHERE id IN (SELECT value FROM json_each(?))', (json.dumps(chunk),))
                     for a in chat_proof.written(str(body or ''))}
            self._written[chat] = {i for a in found if not self.rules.gone(i := 'email:' + a)}
        return self._written[chat]

    def days_in(self, chat):
        """The days with a message in a person's own chat, and the week after each: when a meeting may have been booked from it."""
        if chat not in self._days:
            on = [r[0] for r in self.db.execute('SELECT DISTINCT at/86400000000 FROM graph_on WHERE n=? AND bits&4 AND role IN (0,1)', (self.number(chat),))]
            self._days[chat] = {d + later for d in on for later in range(chat_proof.SURE.days + 1)}
        return self._days[chat]

    def made(self, wanted, own_domains):
        """chat_proof.Read.made."""
        self._meetings_of(wanted, own_domains)
        return [(i, event_id, lists.moment(at)) for i in sorted(wanted) for event_id, at in self._made[i][1]]

    def _meetings_of(self, wanted, own_domains):
        """Into _made, {address: [their first mail, [[event, when it was made]]]}, in lists.micros; what did not change as last kept."""
        own = {}  # person's number -> whether at a domain of the owner's
        for chunk in lists.chunks(sorted(set(wanted) - self._made.keys())):
            meetings = []
            for i in chunk:
                n, guests, before = self.number(i), collections.defaultdict(set), self.met_already(i)
                if before is None:
                    found = self.plain(MEETINGS, (n,))
                else:  # as the last build kept them, with those among the messages that changed since
                    found = self.plain(MEETINGS_OF_THESE, (json.dumps(before[1]), n))
                for event_id, guest in found:
                    guests[event_id].add(guest)
                self._made[i] = [None, []] if before is None else before[0]
                if guests:
                    self.who.read(new := set().union(*guests.values()) - own.keys())
                    own.update({g: self.id(g).rsplit('@', 1)[-1] in own_domains for g in new})
                    row = self.plain(lists.FIRST_MAIL, (n,)).fetchone()
                    self._made[i][0] = row and row[0]
                    alone = [e for e in sorted(guests) if [g for g in guests[e] if not own[g]] == [n]]
                    kept = dict(self.met_before_this(i, self._made[i][0]))
                    self._made[i][1] += [[e, kept[e]] for e in alone if e in kept]
                    meetings += [(i, e) for e in alone if e not in kept]
            for some in lists.chunks(meetings):
                found = self._metadata(e for _, e in some)
                for i, e in some:
                    if e in found and (at := chat_proof.when_made(found[e].get('created'), found[e].get('updated'), self._made[i][0] and lists.moment(self._made[i][0]))):
                        self._made[i][1].append([e, lists.micros(at)])
            for i in chunk:
                self._made[i][1].sort()

    def met(self, addresses):
        """{address: _made} of those with such meetings."""
        self._meetings_of(addresses, self.owner.domains)
        return {i: self._made[i] for i in addresses if self._made[i][1]}

    def due(self, events):
        """Which of these messages came or changed since the last build."""
        if self._due is None:
            self._due = {r[0] for r in self.plain('SELECT event_id FROM graph_due')}
        return self._due & set(events)

    def met_before(self, identifier, before):
        return self.db.execute('SELECT 1 FROM graph_on WHERE n=? AND at<? AND role=2 AND bits&1 LIMIT 1',
                               (self.number(identifier), lists.micros(before))).fetchone() is not None

    def talk_together(self, one, other):
        """chat_proof.Read.talk_together: the first on a mail (COUNTS, FIRST and MAIL) that isn't the owner's wrote it, also on imported mail (SENDER is on live mail only)."""
        a, b = self.number(one), self.number(other)
        return self.plain('SELECT 1 FROM (SELECT DISTINCT m.account,m.talk FROM graph_on o JOIN graph_message m ON m.event_id=o.event_id WHERE o.n=? AND o.bits&1 AND o.bits&4 AND o.bits&131072 AND o.role IN (1,3) AND m.exact '
                          'INTERSECT SELECT m.account,m.talk FROM graph_on o JOIN graph_message m ON m.event_id=o.event_id WHERE o.n=? AND o.bits&1 AND o.bits&4 AND o.bits&131072 AND o.role IN (1,3) AND m.exact) t '
                          'CROSS JOIN graph_message m ON m.talk=t.talk AND m.account IS t.account CROSS JOIN graph_on x ON x.event_id=m.event_id AND x.n=? AND x.bits&1 '
                          'CROSS JOIN graph_on y ON y.event_id=m.event_id AND y.n=? AND y.bits&1 LIMIT 1', (a, b, a, b)).fetchone() is not None

    def headline_of(self, chat):
        row = self.plain('SELECT event_id FROM graph_on WHERE n=? AND bits&4 AND bits&512 AND role IN (0,1) ORDER BY at DESC,event_id DESC LIMIT 1', (self.number(chat),)).fetchone()
        return row and self._metadata([row[0]]).get(row[0], {}).get('headline')

    def between(self, start, end):
        rows = self.db.execute('SELECT DISTINCT o.n FROM graph_message m JOIN graph_on o ON o.event_id=m.event_id WHERE m.at BETWEEN ? AND ? '
                               'AND o.bits&1 AND o.role!=3', (lists.micros(start), lists.micros(end))).fetchall()
        self.who.read({r[0] for r in rows})
        return [self.id(r[0]) for r in rows]

    def seen_between(self, identifiers, start, end):
        """Whether each of these was, by themselves, on a message then (between, of a few)."""
        return [i for i in identifiers if (n := self.number(i)) is not None and self.plain(
            'SELECT 1 FROM graph_on WHERE n=? AND at BETWEEN ? AND ? AND bits&1 AND role!=3 LIMIT 1', (n, lists.micros(start), lists.micros(end))).fetchone()]

    def _metadata(self, events):
        out = {}
        for chunk in lists.chunks(sorted(set(events))):
            cursor = self.db.cursor()
            cursor.row_factory = None
            for event_id, text in cursor.execute('SELECT id,metadata FROM events WHERE id IN (SELECT value FROM json_each(?))', (json.dumps(chunk),)):
                out[event_id] = self.it.reader.opened(text) or {}
        return out

    # Who is on a message (machine/graph/messages.py asks the same of the messages themselves)

    def _nodes(self, event_id, seen=True):
        if event_id not in self._on:
            self.fetch((event_id,))
        return tuple(dict.fromkeys(self.union.find(self.id(n)) for n, role in self._on[event_id] if seen or role != 3))

    def people(self, event_id):
        return self._nodes(event_id)

    def direct(self, event_id):
        return self._nodes(event_id, seen=False)

    def times(self, events, live=True):
        """{signal (or any message): when}, as the message itself has it."""
        self.fetch(events)  # who is on them is asked next, one by one
        out = {}
        for chunk in lists.chunks(sorted(events)):
            out.update((e, graph.parse_time(at)) for e, at in self.db.execute(
                'SELECT m.event_id,e.occurred_at FROM json_each(?) w JOIN graph_message m ON m.event_id=w.value AND (m.bits&8 OR ?) JOIN events e ON e.id=m.event_id',
                (json.dumps(chunk), not live)))
        return out

    def _of(self, sql, events):
        """The rows of these messages; sql reads their ids from json_each(?)."""
        for chunk in lists.chunks(sorted(events)):
            yield from self.db.execute(sql, (json.dumps(chunk),))

    def accounts(self, events):
        self.fetch(events)
        return {e: account for e, account in self._of('SELECT m.event_id,m.account FROM json_each(?) w JOIN graph_message m ON m.event_id=w.value', events) if self._on.get(e)}

    def talks(self, labelled):
        out = []
        for talk, account in {(r[0], r[1]) for r in self._of('SELECT m.talk,m.account FROM json_each(?) w JOIN graph_message m ON m.event_id=w.value WHERE m.bits&8', labelled)}:
            out.append([(lists.moment(at), e, bool(exact)) for at, e, exact in self.plain(
                'SELECT at,event_id,exact FROM graph_message WHERE talk=? AND account IS ? AND bits&8', (talk, account))])
        return out

    def signals_only(self, events):
        self.fetch(events)
        return [r[0] for r in self._of('SELECT m.event_id FROM json_each(?) w JOIN graph_message m ON m.event_id=w.value WHERE m.bits&8', events) if self._on.get(r[0])]

    def with_any(self, people, until):
        out = set()
        members = self.node_of.items() if self.part is None else ((n, p) for p in people for i in (self.union.find(p), *self.union.members[self.union.find(p)])
                                                                 if (n := self.number(i)) is not None)
        for n, node in members:
            if node in people:
                out |= {r[0] for r in self.plain('SELECT event_id FROM graph_on WHERE n=? AND bits&1 AND bits&8 AND NOT bits&262144 AND at<=?',
                                                      (n, lists.micros(until)))}
        self.fetch(out)
        return sorted(out)

    def recent(self, kinds, since, until):
        rows = self.db.execute('SELECT event_id,talk,account,exact,bits,at FROM graph_message WHERE at BETWEEN ? AND ? AND bits&8 AND bits&1048576',
                               (lists.micros(since), lists.micros(until))).fetchall()
        self.fetch({r[0] for r in rows})
        return [(e, (account, talk) if exact else None, bool(bits & MEETING), lists.moment(at), any(role in (0, 2) for _, role in self._on[e]))
                for e, talk, account, exact, bits, at in rows if self._on[e]]

    def in_talks(self, sides):
        """(person, conversation) for who was in contact in these conversations."""
        marks = {self.who.mark(thread): thread for thread in sides}
        for n, talk in self.rows('SELECT n,talk FROM graph_talks', 'SELECT n,talk FROM graph_talks WHERE n IN (SELECT value FROM json_each(?))'):
            if talk in marks and n in self.node_of:
                yield self.node_of[n], marks[talk]

    def together(self, node):
        out = set()
        for i in self.union.members[node]:
            n = self.number(i)
            if n is not None:
                out |= {r[0] for r in self.plain(
                    'SELECT DISTINCT p.n FROM graph_on o JOIN graph_on p ON p.event_id=o.event_id AND p.bits&1 WHERE o.n=? AND o.bits&1 AND o.bits&8', (n,))}
        self.who.read(out)
        return {self.union.find(self.id(n)) for n in out} - {node}

    def fetch(self, events):
        """These messages' people, read at once."""
        want = [e for e in events if e not in self._on]
        for chunk in lists.chunks(want):
            for e in chunk:
                self._on[e] = []
            for e, n, role in self.plain('SELECT event_id,n,role FROM graph_on WHERE event_id IN (SELECT value FROM json_each(?)) AND bits&1 '
                                              'ORDER BY event_id,seq', (json.dumps(chunk),)):
                self._on[e].append((n, role))
        self.who.read({n for e in want for n, _ in self._on[e]})

    def on(self, event_id):
        if event_id not in self._on:
            self.fetch((event_id,))
        return [(self.id(n), role) for n, role in self._on[event_id]]

    # Their contact

    def contact(self, union):
        """weigh_contact's answer (machine/graph/strength.py) for the joined people."""
        self.union, find, self.node_of_others = union, union.find, {}
        today = fade_day(self.current, self.tz)
        node_of = {n: find(self.id(n)) for n in self.numbers}
        self.node_of, faded = node_of, {}
        sets = lambda: collections.defaultdict(lambda: collections.defaultdict(set))
        out = types.SimpleNamespace(roles=sets(), live_roles=sets(), next_meeting={}, last_day={}, accounts=collections.defaultdict(set),
                                    strength=collections.defaultdict(float), live=collections.defaultdict(float))
        self.age = lambda day: day_age(today, day)
        several = {node for node, group in union.members.items() if len(group) > 1}
        weights = collections.defaultdict(lambda: [0, 0])  # (person, day) of people joined from several: capped together
        total, live_total = collections.defaultdict(int), collections.defaultdict(int)
        signals, history = collections.Counter(), collections.Counter()
        own, dates = collections.defaultdict(lambda: [0, 0]), {}

        def step(n, day):
            f = faded.get(day)
            if f is None:
                f = faded[day] = graph.fade(1.0, day_age(today, dates[day]), graph.HALF_LIFE['person'])
            return round(min(self.cap, n) / UNIT * f * FIXED)
        for n, day, unit, live, o, t, m, s, lo, lt, lm, dated, sig, hist in self.rows(
                'SELECT n,day,units,live,owner,them,met,seen,live_owner,live_them,live_met,dated,signals,history FROM graph_days',
                'SELECT n,day,units,live,owner,them,met,seen,live_owner,live_them,live_met,dated,signals,history FROM graph_days WHERE n IN (SELECT value FROM json_each(?))'):
            node = node_of.get(n)
            if node is None:
                continue
            date = dates.get(day) or dates.setdefault(day, ORDINAL(day))
            for count, role in ((o, 'owner'), (t, 'them'), (m, 'met'), (s, 'seen')):
                if count:
                    out.roles[node][role].add(date)
            for count, role in ((lo, 'owner'), (lt, 'them'), (lm, 'met')):
                if count:
                    out.live_roles[node][role].add(date)
            if dated and (node not in out.last_day or out.last_day[node] < date):
                out.last_day[node] = date
            if node in several:
                had = weights[(node, day)]
                had[0] += unit
                had[1] += live
            else:
                total[node] += step(unit, day)
                if live or sig:
                    live_total[node] += step(live, day)
            signals[node] += sig
            history[node] += hist
            if node in several:
                had = own[n]
                had[0] += sig
                had[1] += hist
        for (node, day), (unit, live) in weights.items():
            total[node] += step(unit, day)
            live_total[node] += step(live, day)
        for sums, store in ((total, out.strength), (live_total, out.live)):
            for node in sorted(sums):
                store[node] = sums[node] / FIXED
        for n, account in self.rows('SELECT n,account FROM graph_accounts WHERE past>0', 'SELECT n,account FROM graph_accounts WHERE n IN (SELECT value FROM json_each(?)) AND past>0'):
            if n in node_of:
                out.accounts[node_of[n]].add(account or None)
        coming = self.db.execute('SELECT o.n,o.at,o.event_id,o.role,o.bits FROM graph_message m CROSS JOIN graph_on o ON o.event_id=m.event_id '
                                 'WHERE m.bits&16 AND o.bits&1').fetchall()
        for n, at, event_id, role, bits in coming:
            node = node_of.get(n)
            if node is None:
                continue
            if bits & ONCE:
                (signals if bits & LIVE else history)[node] += 1
                own[n][0 if bits & LIVE else 1] += 1
            if role == 2 and (node not in out.next_meeting or (at, event_id) < out.next_meeting[node]):
                out.next_meeting[node] = (at, event_id)
        when = self.times({event_id for _, event_id in out.next_meeting.values()}, live=False)
        out.next_meeting = {node: when[event_id] for node, (_, event_id) in out.next_meeting.items()}
        for node in several & set(node_of.values()):  # two of their identities on one message: it counts once
            both = self._distinct(union.members[node], own)
            signals[node], history[node] = both
        return (out.roles, out.live_roles, self, Counted(signals), None, None, out.next_meeting, out.accounts, Counted(history),
                out.last_day, self.age, out.strength, out.live, None)

    def totals(self, age, half_life, kept):
        """strength.PairDays.totals, from the pairs as the last build joined people, with what changed since."""
        group, node_of = collections.defaultdict(list), self.node_of
        for n, node in node_of.items():
            group[node].append(n)
        self.root = {n: ns[0] for ns in (sorted(v) for v in group.values()) for n in ns}
        moved = [n for n, root in self.root.items() if self.it.root(n) != root]
        moved_events = {r[0] for chunk in lists.chunks(moved) for r in self.plain(
            'SELECT event_id FROM graph_on WHERE n IN (SELECT value FROM json_each(?)) AND bits&1', (json.dumps(chunk),))}
        change = collections.Counter()
        self.it.pairs(moved_events, self.it.root, -1, change)
        self.it.pairs(moved_events, lambda n: self.root.get(n) or (n if self.part is None else self.it.root(n)), 1, change)
        self.pairs_moved = dict(change)
        fades, last, total, cap = {}, {}, collections.defaultdict(int), PAIR_UNIT // 2

        mine = None if self.part is None else {root for n in self.mine for root in (self.it.root(n), self.root.get(n, n))}
        if mine is not None:  # two on one message joined or told apart: it says more or less of the others on it too (lists.pairs)
            others = {n for (a, b, _), steps in change.items() if steps and a not in mine and b not in mine for n in (a, b)}
            if others:
                self.who.read(others)
                raise parts.Wider({self.id(n) for n in others})

        def kept_pairs():
            yield from self.rows('SELECT a,b,day,steps FROM graph_pairs', 'SELECT a,b,day,steps FROM graph_pairs WHERE a IN (SELECT value FROM json_each(?))', mine)
            if mine is not None:  # a pair of two of them came with its first one
                yield from (r for r in self.rows('', 'SELECT a,b,day,steps FROM graph_pairs WHERE b IN (SELECT value FROM json_each(?))', mine) if r[0] not in mine)

        def rows():
            if not change:
                yield from kept_pairs()
                return
            for a, b, day, steps in kept_pairs():
                yield a, b, day, steps + change.pop((a, b, day), 0)
            yield from ((*k, v) for k, v in change.items())  # what is left: pairs no row has yet
        node_of, place = self.node_for if self.part is not None else node_of.get, {}

        def kept_node(n):  # each person's once, however many pairs they are in
            place[n] = node if (node := node_of(n)) in kept else None
            return place[n]
        for a, b, day, steps in rows():
            one, other = place[a] if a in place else kept_node(a), place[b] if b in place else kept_node(b)
            if steps and one is not None and other is not None:
                pair = (one, other) if one < other else (other, one)
                f = fades.get(day)
                if f is None:
                    f = fades[day] = graph.fade(1.0, age(ORDINAL(day)), half_life)
                total[pair] += round(min(cap, steps) / PAIR_UNIT * f * FIXED)
                last[pair] = max(last.get(pair, 0), day)
        for pair, found in total.items():
            yield (*pair, found, last[pair])

    def event_rows(self, kept):
        return self._rows(kept, True)

    def history_rows(self, kept):
        return ((node, e, at, direct) for node, e, at, _, direct in self._rows(kept, False))

    def _changed(self, kept):
        """Into temp.changed_events: the messages whose rows may differ from what the last build published, those read again
        since and those of anyone who is now somebody else's, another's or nobody. Every message without such a build."""
        who = self.who
        # 0: nobody in the Graph; below 0: somebody no message has (added by hand), who has no number
        self.nodes = {n: who.number(node, make=False) or -abs(who.mark(node)) if node in kept else 0 for n, node in self.node_of.items()}
        had = {n: (root, node) for n, root, node in self.rows('SELECT n,root,node FROM graph_root', 'SELECT n,root,node FROM graph_root WHERE n IN (SELECT value FROM json_each(?))')}
        self.roots = {n: (self.root[n], self.nodes[n]) for n in self.node_of if self.root[n] != n or self.nodes[n]}
        self.had = had
        self.some_rows = self.part is not None or not self.every and lists.state(self.db).get('published') == published_mark(self.db)
        self.db.execute('CREATE TEMP TABLE changed_events(event_id INTEGER PRIMARY KEY)')
        if not self.some_rows:
            self.db.execute('INSERT INTO temp.changed_events SELECT event_id FROM graph_message')
            return
        self.db.execute('INSERT INTO temp.changed_events SELECT event_id FROM graph_due')
        for chunk in lists.chunks([n for n in {*self.node_of, *had} if had.get(n, (n, 0))[1] != self.nodes.get(n, 0)]):
            self.db.execute('INSERT OR IGNORE INTO temp.changed_events SELECT event_id FROM graph_on WHERE n IN (SELECT value FROM json_each(?)) AND bits&1',
                            (json.dumps(chunk),))

    def stale(self, db):
        """Whether another writer read messages into the lists since this build's snapshot: a publish would take them for its own."""
        return lists.state(db).get('read') != self.read_at

    def published(self, db):
        """In the publish: what the next build starts from."""
        self.it.published(self.roots, self.had, self.pairs_moved)
        lists.set_state(db, {**(had := lists.state(db)), 'published': published_mark(db), **({'counted': [self.read, self.past, had.get('read')]} if follow.following(db) else {})})

    def _rows(self, kept, live):
        """Everyone kept with the changed messages, two of their identities on one message once."""
        if self.nodes is None:
            self._changed(kept)
        last, on = None, {}
        for event_id, n, role, at in self.db.execute(
                'SELECT o.event_id,o.n,o.role,e.occurred_at FROM temp.changed_events c CROSS JOIN graph_on o ON o.event_id=c.event_id JOIN events e ON e.id=o.event_id '
                'WHERE o.bits&1 AND (o.bits&8!=0)=? ORDER BY c.event_id', (int(live),)):
            if event_id != last:
                yield from ((node, last, when, 0, direct) for node, direct in on.items())
                last, on, when = event_id, {}, graph.parse_time(at).isoformat()
            node = self.node_for(n)
            if node in kept:
                on[node] = max(on.get(node, 0), int(role != 3))
        yield from ((node, last, when, 0, direct) for node, direct in on.items())

    def node_for(self, n):
        """The person of a number, outside the part too."""
        node = self.node_of.get(n)
        if node is None:
            text = self.id(n)
            node = self.node_of_others.setdefault(n, self.union.find(text) if text else None)
        return node

    def _distinct(self, group, totals):
        """(signals, history) of a person's identities, one on two of them once. totals: {number: its own}."""
        *few, most = sorted((n for n in (self.number(i) for i in group) if n is not None), key=lambda n: (sum(totals.get(n, (0, 0))), n)) or [None]
        found, out = {}, list(totals.get(most, (0, 0)))
        for chunk in lists.chunks(few):
            found.update(self.plain('SELECT event_id,bits&8 FROM graph_on WHERE n IN (SELECT value FROM json_each(?)) AND bits&1', (json.dumps(chunk),)))
        for chunk in lists.chunks(found):  # theirs that are on the one with most messages too are counted there
            for (event_id,) in self.plain('SELECT DISTINCT o.event_id FROM json_each(?) w CROSS JOIN graph_on o ON o.event_id=w.value WHERE o.n=? AND o.bits&1', (json.dumps(chunk), most)):
                del found[event_id]
        for live in found.values():
            out[0 if live else 1] += 1
        return tuple(out)

    def first_seen(self, nodes):
        """{person: when they first showed up} (lookalike.first_seen)."""
        out = {}
        for node in nodes:
            for i in self.union.members.get(node, (node,)):
                n = self.number(i)
                row = n is not None and self.db.execute('SELECT at FROM graph_on WHERE n=? AND bits&1 ORDER BY at LIMIT 1', (n,)).fetchone()
                if row and (node not in out or row[0] < out[node]):
                    out[node] = row[0]
        return {node: lists.moment(at) for node, at in out.items()}


class Counted(dict):
    """{person: how many messages}, where a pass asks the length of their list (len(node_events[node])) or whether there is one."""
    class Many:
        __slots__ = ('n',)

        def __init__(self, n):
            self.n = n

        def __len__(self):
            return self.n

    def __init__(self, counts):
        super().__init__({k: self.Many(n) for k, n in counts.items() if n})

    def __missing__(self, key):
        return self.Many(0)


def published_mark(db):
    """The counters of the tables a build from the lists leaves alone where nothing changed: others, and somebody else wrote there."""
    found = setup.counters(db) or {}
    return [found.get(t) for t in ('graph_nodes', 'graph_events', 'graph_history_events')]
