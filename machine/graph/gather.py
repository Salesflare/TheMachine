"""What the passes of a Graph build work on, from the lists (machine/graph/lists.py) instead of from every message: the
same names, keys and contact as read_identities and weigh_contact give, for everyone or for some people only."""
import collections
import datetime as dt
import hashlib
import json
import math
import types

from machine.graph import chat_proof, core as graph, join_keys, lists, setup
from machine.graph.identities import Rules, count_name
from machine.graph.lists import ALONE, CHECKED, COMING, COUNTS, FIRST, HEADLINE, HIDDEN, LIVE, MAIL, MEETING, ONCE, SENDER, WORK_LIKE, WROTE
from machine.graph.strength import PAIR_UNIT
from machine.graph.units import FIXED, UNIT, day_age, fade_day, faded_days, units
from machine import mail_senders

ORDINAL = dt.date.fromordinal


class Some:
    """Rows of a list for everyone, or for these people's numbers only."""

    def __init__(self, db, only):
        self.db, self.only = db, only

    def rows(self, columns, table, where='1', order=''):
        """Each row as a tuple. columns, table, where and order are this module's own words, never a message's."""
        cursor = self.db.cursor()
        cursor.row_factory = None
        if self.only is None:
            yield from cursor.execute(f'SELECT {columns} FROM {table} t WHERE {where} {order}')
            return
        for chunk in lists.chunks(sorted(self.only)):
            yield from cursor.execute(f'SELECT {columns} FROM json_each(?) w CROSS JOIN {table} t ON t.n=w.value WHERE {where} {order}', (json.dumps(chunk),))


class Keys(join_keys.Keys):
    """The join keys, with what a pair has in common looked up in the lists when a join asks for it."""

    def __init__(self, found, config, owner):
        super().__init__(config, owner, graph.plain_name, graph.account_side, graph.FREEMAIL)
        self.found, self.signals = found, Earliest(found)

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
        events = known['events']
        return set().union(*(events[e] for e in self.found.labelled_with(side, events)), *(known['projects'].get(i, ()) for i in side))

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
        row = n is not None and self.found.db.execute(f'SELECT min(event_id) FROM graph_on WHERE n=? AND bits&{COUNTS}', (n,)).fetchone()
        return row and row[0] is not None and (row[0],) or None


class Gathered:
    """One build's reader of the lists: core._build_in asks it what it asks of the messages otherwise."""

    def __init__(self, db, only=None):
        self.db, self.only, self._on, self._labelled = db, only, {}, None
        self.nodes, self.some_rows = None, False
        self.read, self.past = db.execute(f'SELECT total(bits&{LIVE}!=0),total(bits&{LIVE}=0 AND event_id IN (SELECT event_id FROM graph_on WHERE bits&{COUNTS})) '
                                          'FROM graph_message').fetchone()
        self.read, self.past = int(self.read), int(self.past)

    def evidence(self, db, config):
        return lists.own_evidence(db, config, lists.Who(db))

    def identities(self, db, owner, config, current):
        """read_identities' answer."""
        self.rules = Rules(db, owner)
        self.it = it = lists.Lists(db, owner, self.rules, config, current)
        self.who, self.current, self.tz, self.owner = it.who, current, it.tz, owner
        self.some, self.cap = Some(db, self.only), units(graph.DAY_CAP)
        self._identities(config)
        return (self.rules.kept, self.mailings, self.listed, self.rules.warmup, self.rules.gone, None, self.names, self.x_names, self.crm_names,
                self.paying_names, self.said_orgs, self.appears, None, self.headlines, self.keys, self.senders, self.wrote, self.call_only)

    def id(self, n):
        return self.who.text(n)

    def _identities(self, config):
        some, id_ = self.some, self.id
        flags = {r[0]: r[1:] for r in some.rows('t.n,t.written,t.listed,t.list_id,t.headline,t.calls,t.signals,t.sender', 'graph_flags t'.split()[0])}
        self.numbers = {n for n, f in flags.items() if f[4] or f[5]}  # on some message that counts
        names = list(some.rows('t.n,t.name,t.c', 'graph_names_on'))
        self.who.read({*flags, *(r[1] for r in names)})
        self.known = {id_(n) for n in self.numbers} - {None}
        self.listed = {id_(n) for n, f in flags.items() if f[1]}
        self.headlines = {id_(n) for n, f in flags.items() if f[3]}
        self.call_only = {id_(n) for n, f in flags.items() if f[4] and not f[5]}
        self.senders = {id_(n): n for n, f in flags.items() if f[6]}
        self.names, self.said_orgs = collections.defaultdict(collections.Counter), collections.defaultdict(collections.Counter)
        self.keys = keys = Keys(self, config, self.owner)
        keys.lists |= {id_(n) for n, f in flags.items() if f[2]}
        self.named = collections.defaultdict(lambda: collections.defaultdict(set))  # person's number -> full name -> its names' numbers
        for n, name, c in names:
            identifier, text = id_(n), id_(name).removeprefix('name:')
            count_name(self.names, self.said_orgs, identifier, text, c)
            full = keys.carries(identifier, text)
            if full:
                self.named[n][full].add(name)
        for n, account, crm in some.rows('t.n,t.account,t.crm', 'graph_accounts'):
            keys.seen(id_(n), 'work' if crm else keys.side_of_account.get(account or None))
        self._says()
        self.wrote = {}
        for n, last, checked in some.rows(f'DISTINCT t.n,(SELECT max(o.at) FROM graph_on o WHERE o.n=t.n AND o.bits&{WROTE}),'
                                          f'(SELECT max(o.at) FROM graph_on o WHERE o.n=t.n AND o.bits&{CHECKED})', 'graph_flags', 't.sender+t.written+t.signals>0'):
            if last is not None:
                self.wrote[id_(n)] = [lists.moment(last), None if checked is None else lists.moment(checked)]
        self._mailings()

    def _says(self):
        """The latest name a CRM or Stripe has for a domain, an X handle, and where someone shows up."""
        self.appears, latest = collections.defaultdict(set), {'crm': {}, 'paying': {}, 'x': {}}
        rows = self.db.execute('SELECT what,key,value,at,event_id FROM graph_says').fetchall()
        self.who.read({n for r in rows for n in (r[1], r[2])})
        for what, key, value, at, event_id in rows:
            key, value = self.id(key), self.id(value).removeprefix('name:')
            if what == 'appears':
                self.appears[key].add(value)
            else:
                latest[what][key] = max(latest[what].get(key, ((), '')), ((at, event_id), value))
        self.crm_names, self.paying_names, self.x_names = ({k: v for k, (_, v) in latest[w].items()} for w in ('crm', 'paying', 'x'))

    def _mailings(self):
        today = fade_day(self.current, self.tz)
        self.mailings = mail_senders.Hidden(graph.FLOOR, lambda at: at.astimezone(self.tz).date(), lambda n: n,
                                            lambda days: faded_days(days, today, graph.HALF_LIFE['person'], math.inf))
        why_of = {v: k for k, v in lists.SAID.items()}
        rows = list(self.some.rows('t.n,t.at,t.units,t.name,t.why', 'graph_on', f't.bits&{HIDDEN}', 'ORDER BY t.n,t.at'))
        self.who.read({r[0] for r in rows} | {r[3] for r in rows if r[3]})
        for n, at, unit, name, why in rows:
            self.mailings.add([(self.id(n), self.id(name).removeprefix('name:') if name else None, unit, None)], why_of[why], lists.moment(at))
        self.mailings.settle()

    # What the joins ask

    def number(self, identifier):
        return self.who.number(identifier, make=False)

    def events_of(self, identifiers):
        return {r[0] for i in identifiers if (n := self.number(i)) is not None
                for r in self.db.execute(f'SELECT event_id FROM graph_on WHERE n=? AND bits&{COUNTS}', (n,))}

    def labelled_with(self, identifiers, labelled):
        """The messages with a project that are theirs, or in a conversation of theirs."""
        if self._labelled is None:  # once for everyone: {person's number: those messages}
            self._labelled, talks = collections.defaultdict(set), collections.defaultdict(set)
            for e, talk, account in self._message('m.event_id,m.talk,m.account', labelled):
                talks[talk, account].add(e)
            for (talk, account), events in talks.items():
                for (n,) in self.db.execute('SELECT DISTINCT o.n FROM graph_message m JOIN graph_on o ON o.event_id=m.event_id WHERE m.talk=? AND m.account IS ? '
                                            f'AND o.bits&{COUNTS}', (talk, account)):
                    self._labelled[n] |= events
        return set().union(*(self._labelled.get(self.number(i), ()) for i in identifiers))

    def named_together(self, full, group, thread):
        """The identities of group that carry this full name in one message (or, thread, one exact conversation)."""
        where = collections.defaultdict(set)
        column = "m.account||' '||m.talk" if thread else 'o.event_id'
        for identifier in group:
            n = self.number(identifier)
            names = json.dumps(sorted(self.named[n][full]))
            for (key,) in self.db.execute(f'SELECT DISTINCT {column} FROM graph_on o JOIN graph_message m ON m.event_id=o.event_id WHERE o.n=? AND o.bits&{COUNTS} '
                                          'AND o.name IN (SELECT value FROM json_each(?))' + (' AND m.exact' if thread else ''), (n, names)):
                where[key].add(identifier)
        return {frozenset(v) for v in where.values() if len(v) > 1}

    def mails(self, identifier, limit):
        """The latest signals an address wrote (signature_pairs)."""
        return [r[0] for r in self.db.execute(f'SELECT event_id FROM graph_on WHERE n=? AND bits&{SENDER} ORDER BY at DESC,event_id DESC LIMIT ?',
                                              (self.senders[identifier], limit))]

    def chats(self):
        """chat_proof.Read.chats."""
        chats, latest = collections.defaultdict(list), {}
        for n in sorted(self.numbers):
            identifier = self.id(n)
            if identifier.split(':', 1)[0] in chat_proof.SPACES:
                for at, event_id, role, bits in self.db.execute(f'SELECT at,event_id,role,bits FROM graph_on WHERE n=? AND bits&{FIRST} AND role IN (0,1)', (n,)):
                    chats[identifier].append((lists.moment(at), event_id, role == 0))
                    if bits & HEADLINE:
                        latest[identifier] = event_id  # rows come by time
        found = self._metadata(latest.values())
        return chats, {c: found[e]['headline'] for c, e in latest.items() if found.get(e, {}).get('headline')}

    def made(self, wanted, own_domains):
        """chat_proof.Read.made."""
        mail, meetings = {}, []
        for i in sorted(wanted):
            n = self.number(i)
            row = self.db.execute(f'SELECT at FROM graph_on WHERE n=? AND bits&{COUNTS} AND bits&{MAIL} ORDER BY at LIMIT 1', (n,)).fetchone()
            if row:
                mail[i] = lists.moment(row[0])
            for (event_id,) in self.db.execute(f'SELECT DISTINCT event_id FROM graph_on WHERE n=? AND bits&{COUNTS} AND bits&{ALONE} AND role=2', (n,)):
                if [x for x, role in self.on(event_id) if role == 2 and x.rsplit('@', 1)[-1] not in own_domains] == [i]:
                    meetings.append((i, event_id))
        found = self._metadata(e for _, e in meetings)
        return mail, [(i, e, found[e].get('created'), found[e].get('updated')) for i, e in meetings if e in found]

    def met_before(self, identifier, before):
        return self.db.execute(f'SELECT 1 FROM graph_on WHERE n=? AND at<? AND role=2 AND bits&{COUNTS} LIMIT 1',
                               (self.number(identifier), lists.micros(before))).fetchone() is not None

    def between(self, start, end):
        rows = self.db.execute(f'SELECT DISTINCT o.n FROM graph_message m JOIN graph_on o ON o.event_id=m.event_id WHERE m.at BETWEEN ? AND ? '
                               f'AND o.bits&{COUNTS} AND o.role!=3', (lists.micros(start), lists.micros(end))).fetchall()
        self.who.read({r[0] for r in rows})
        return [self.id(r[0]) for r in rows]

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
        out = {}
        for chunk in lists.chunks(sorted(events)):
            out.update((e, graph.parse_time(at)) for e, at in self.db.execute(
                f'SELECT m.event_id,e.occurred_at FROM json_each(?) w JOIN graph_message m ON m.event_id=w.value AND (m.bits&{LIVE} OR ?) JOIN events e ON e.id=m.event_id',
                (json.dumps(chunk), not live)))
        return out

    def _message(self, columns, events, where='1'):
        for chunk in lists.chunks(sorted(events)):
            yield from self.db.execute(f'SELECT {columns} FROM json_each(?) w JOIN graph_message m ON m.event_id=w.value WHERE {where}', (json.dumps(chunk),))

    def accounts(self, events):
        self.fetch(events)
        return {e: account for e, account in self._message('m.event_id,m.account', events) if self._on.get(e)}

    def talks(self, labelled):
        out = []
        for talk, account in {(r[0], r[1]) for r in self._message('m.talk,m.account', labelled, f'm.bits&{LIVE}')}:
            out.append([(lists.moment(at), e, bool(exact)) for at, e, exact in self.db.execute(
                f'SELECT at,event_id,exact FROM graph_message WHERE talk=? AND account IS ? AND bits&{LIVE}', (talk, account))])
        return out

    def signals_only(self, events):
        self.fetch(events)
        return [r[0] for r in self._message('m.event_id', events, f'm.bits&{LIVE}') if self._on.get(r[0])]

    def with_any(self, people, until):
        out = set()
        for n, node in self.node_of.items():
            if node in people:
                out |= {r[0] for r in self.db.execute(f'SELECT event_id FROM graph_on WHERE n=? AND bits&{COUNTS} AND bits&{LIVE} AND NOT bits&{MEETING} AND at<=?',
                                                      (n, lists.micros(until)))}
        self.fetch(out)
        return sorted(out)

    def recent(self, kinds, since, until):
        rows = self.db.execute(f'SELECT event_id,talk,account,exact,bits,at FROM graph_message WHERE at BETWEEN ? AND ? AND bits&{LIVE} AND bits&{WORK_LIKE}',
                               (lists.micros(since), lists.micros(until))).fetchall()
        self.fetch({r[0] for r in rows})
        return [(e, (account, talk) if exact else None, bool(bits & MEETING), lists.moment(at), any(role in (0, 2) for _, role in self._on[e]))
                for e, talk, account, exact, bits, at in rows if self._on[e]]

    def in_talks(self, sides):
        """(person, conversation) for who was in contact in these conversations."""
        marks = {self.who.mark(thread): thread for thread in sides}
        for n, talk in self.some.rows('t.n,t.talk', 'graph_talks'):
            if talk in marks and n in self.node_of:
                yield self.node_of[n], marks[talk]

    def together(self, node):
        out = set()
        for i in self.union.members[node]:
            n = self.number(i)
            if n is not None:
                out |= {r[0] for r in self.db.execute(
                    f'SELECT DISTINCT p.n FROM graph_on o JOIN graph_on p ON p.event_id=o.event_id AND p.bits&{COUNTS} WHERE o.n=? AND o.bits&{COUNTS} AND o.bits&{LIVE}', (n,))}
        self.who.read(out)
        return {self.union.find(self.id(n)) for n in out} - {node}

    def fetch(self, events):
        """These messages' people, read at once."""
        want = [e for e in events if e not in self._on]
        for chunk in lists.chunks(want):
            for e in chunk:
                self._on[e] = []
            for e, n, role in self.db.execute(f'SELECT event_id,n,role FROM graph_on WHERE event_id IN (SELECT value FROM json_each(?)) AND bits&{COUNTS} '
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
        self.union, find = union, union.find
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
        dates = {}

        def step(n, day):
            f = faded.get(day)
            if f is None:
                f = faded[day] = graph.fade(1.0, day_age(today, dates[day]), graph.HALF_LIFE['person'])
            return round(min(self.cap, n) / UNIT * f * FIXED)
        for n, day, unit, live, o, t, m, s, lo, lt, lm, dated, sig, hist in self.some.rows(
                't.n,' + ','.join('t.' + c for c in ('day', *lists.DAYS)), 'graph_days'):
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
        for (node, day), (unit, live) in weights.items():
            total[node] += step(unit, day)
            live_total[node] += step(live, day)
        for sums, store in ((total, out.strength), (live_total, out.live)):
            for node in sorted(sums):
                store[node] = sums[node] / FIXED
        for n, account in self.some.rows('t.n,t.account', 'graph_accounts', 't.past>0'):
            if n in node_of:
                out.accounts[node_of[n]].add(account or None)
        coming = self.db.execute(f'SELECT o.n,o.at,o.event_id,o.role,o.bits FROM graph_message m JOIN graph_on o ON o.event_id=m.event_id '
                                 f'WHERE m.bits&{COMING} AND o.bits&{COUNTS}').fetchall()
        for n, at, event_id, role, bits in coming:
            node = node_of.get(n)
            if node is None:
                continue
            if bits & ONCE:
                (signals if bits & LIVE else history)[node] += 1
            if role == 2 and (node not in out.next_meeting or (at, event_id) < out.next_meeting[node]):
                out.next_meeting[node] = (at, event_id)
        when = self.times({event_id for _, event_id in out.next_meeting.values()}, live=False)
        out.next_meeting = {node: when[event_id] for node, (_, event_id) in out.next_meeting.items()}
        for node in several & set(node_of.values()):  # two of their identities on one message: it counts once
            both = self._distinct(union.members[node])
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
        moved_events = {r[0] for chunk in lists.chunks(moved) for r in self.db.execute(
            f'SELECT event_id FROM graph_on WHERE n IN (SELECT value FROM json_each(?)) AND bits&{COUNTS}', (json.dumps(chunk),))}
        change = collections.Counter()
        self.it.pairs(moved_events, self.it.root, -1, change)
        self.it.pairs(moved_events, lambda n: self.root.get(n, n), 1, change)
        self.pairs_moved = dict(change)
        fades, last, total, cap = {}, {}, collections.defaultdict(int), PAIR_UNIT // 2

        def rows():
            cursor = self.db.cursor()
            cursor.row_factory = None
            for a, b, day, steps in cursor.execute('SELECT a,b,day,steps FROM graph_pairs'):
                yield a, b, day, steps + change.pop((a, b, day), 0)
            yield from ((*k, v) for k, v in change.items())  # what is left: pairs no row has yet
        for a, b, day, steps in rows():
            one, other = node_of.get(a), node_of.get(b)
            if steps and one in kept and other in kept:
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
        self.nodes = {n: who.number(node, make=False) or 0 if node in kept else 0 for n, node in self.node_of.items()}
        had = {n: (root, node) for n, root, node in self.db.execute('SELECT n,root,node FROM graph_root')}
        self.roots = {n: (self.root[n], self.nodes[n]) for n in self.node_of if self.root[n] != n or self.nodes[n]}
        self.had = had
        self.some_rows = lists.state(self.db).get('published') == published_mark(self.db)
        self.db.execute('CREATE TEMP TABLE changed_events(event_id INTEGER PRIMARY KEY)')
        if not self.some_rows:
            self.db.execute('INSERT INTO temp.changed_events SELECT event_id FROM graph_message')
            return
        self.db.execute('INSERT INTO temp.changed_events SELECT event_id FROM graph_due')
        for chunk in lists.chunks([n for n in {*self.node_of, *had} if had.get(n, (n, 0))[1] != self.nodes.get(n, 0)]):
            self.db.execute(f'INSERT OR IGNORE INTO temp.changed_events SELECT event_id FROM graph_on WHERE n IN (SELECT value FROM json_each(?)) AND bits&{COUNTS}',
                            (json.dumps(chunk),))

    def published(self, db):
        """In the publish: what the next build starts from."""
        db.executemany('INSERT OR REPLACE INTO graph_root(n,root,node) VALUES(?,?,?)', [(n, *v) for n, v in self.roots.items() if self.had.get(n) != v])
        db.executemany('DELETE FROM graph_root WHERE n=?', [(n,) for n in self.had if n not in self.roots])
        self.it.add_pairs(self.pairs_moved)
        db.execute('DELETE FROM graph_due')
        lists.set_state(db, {**lists.state(db), 'published': published_mark(db)})

    def _rows(self, kept, live):
        """Everyone kept with the changed messages, two of their identities on one message once."""
        if self.nodes is None:
            self._changed(kept)
        last, on = None, {}
        for event_id, n, role, at in self.db.execute(
                f'SELECT o.event_id,o.n,o.role,e.occurred_at FROM temp.changed_events c CROSS JOIN graph_on o ON o.event_id=c.event_id JOIN events e ON e.id=o.event_id '
                f'WHERE o.bits&{COUNTS} AND (o.bits&{LIVE}!=0)=? ORDER BY c.event_id', (int(live),)):
            if event_id != last:
                yield from ((node, last, when, 0, direct) for node, direct in on.items())
                last, on, when = event_id, {}, graph.parse_time(at).isoformat()
            node = self.node_of[n]
            if node in kept:
                on[node] = max(on.get(node, 0), int(role != 3))
        yield from ((node, last, when, 0, direct) for node, direct in on.items())

    def _distinct(self, group):
        ns = json.dumps(sorted(n for n in (self.number(i) for i in group) if n is not None))
        row = self.db.execute(f'SELECT count(DISTINCT CASE WHEN bits&{LIVE} THEN event_id END),count(DISTINCT CASE WHEN NOT bits&{LIVE} THEN event_id END) '
                              f'FROM graph_on WHERE n IN (SELECT value FROM json_each(?)) AND bits&{COUNTS}', (ns,)).fetchone()
        return row[0], row[1]

    def first_seen(self, nodes):
        """{person: when they first showed up} (lookalike.first_seen)."""
        out = {}
        for node in nodes:
            for i in self.union.members.get(node, (node,)):
                n = self.number(i)
                row = n is not None and self.db.execute(f'SELECT at FROM graph_on WHERE n=? AND bits&{COUNTS} ORDER BY at LIMIT 1', (n,)).fetchone()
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


def owner_of(db, config, found):
    """The owner as a build knows them (machine/graph/setup.py prepare), without writing. found: own_addresses.evidence."""
    owner = graph.Owner(config, db)
    setup.learn_sent(owner, found['sent_by'])
    for identifier in graph.self_records(db, owner):
        owner.phones.update(graph.self_record_numbers(db.execute('SELECT fields FROM person_edits WHERE identifier=?', (identifier,))))
    return owner


def made_with(db, owner, rules, it):
    """What besides the messages decides the lists' rows, as one digest: who the owner is, who never counts (deleted for
    good, rooms, warm-up traffic), whom the owner's word keeps, the apps whose chats come from the phone, and the
    owner's accounts (own_addresses.Evidence). Another one: the lists are made again."""
    gone = [list(r) for r in db.execute('SELECT * FROM forgotten_people').fetchall()] if graph._table(db, 'forgotten_people') else []
    said = [sorted((k, sorted(map(str, v)) if isinstance(v, (set, frozenset)) else str(v)) for k, v in vars(owner).items() if isinstance(v, (set, frozenset, str, tuple))),
            sorted(map(str, rules.kept)), sorted(rules.warmup), sorted(rules.rooms), sorted(rules.people_kept), sorted(map(str, gone)), sorted(graph.self_records(db, owner)), sorted(it.apps),
            sorted((str(i), str(a.get('email')), str(a.get('service'))) for i, a in it.evidence.accounts.items()), sorted(map(str, it.evidence.mine))]
    return hashlib.blake2b(json.dumps(said).encode(), digest_size=16).hexdigest()


def catch_up(db, config, now):
    """The lists as the messages are now: what changed since, or everything when they can't be trusted. Returns (how many
    messages were read, whether that was all of them). In the caller's transaction."""
    lists.ensure(db)
    current, read, everything = graph.parse_time(now), 0, False
    for _ in range(4):  # the messages say whose addresses are the owner's, and that decides how messages count
        owner = owner_of(db, config, lists.own_evidence(db, config, lists.Who(db)))
        rules, state = Rules(db, owner), lists.state(db)
        it = lists.Lists(db, owner, rules, config, current)
        wanted = made_with(db, owner, rules, it)
        if state.get('with') != wanted:
            if state:
                lists.empty(db)
                it = lists.Lists(db, owner, rules, config, current)
            ids, everything = [r[0] for r in db.execute('SELECT id FROM events')], True
        else:
            ids = {r[0] for r in db.execute('SELECT event_id FROM graph_touched')}
            ids |= {r[0] for r in db.execute(f'SELECT event_id FROM graph_message WHERE bits&{COMING} AND at<=?', (it.now,))}  # a meeting that began
            if not read:
                ids |= {r[0] for r in db.execute(f'SELECT event_id FROM graph_message WHERE bits&{lists.ASKS}')}  # who the Graph knows may be others now
            ids |= {r[0] for r in db.execute(f'SELECT event_id FROM graph_message WHERE at<CASE WHEN bits&{LIVE} THEN ? ELSE ? END',
                                             (lists.micros(graph.parse_time(it.horizon)), _micros(it.since)))}  # too old now
            if it.since != state['since']:  # history reaches further back (or less far)
                ids |= {r[0] for r in db.execute('SELECT id FROM events WHERE history=1 AND occurred_at>=? AND occurred_at<?',
                                                 (min(it.since, state['since']), max(it.since, state['since'])))}
        if ids:
            it.apply(ids)
            db.execute('DELETE FROM graph_touched')
            read += len(ids)
        lists.set_state(db, {**({} if everything else state), 'with': wanted, 'since': it.since})
        if not ids:
            return read, everything
    raise RuntimeError('who the owner is changes with every reading')


def _micros(text):
    return lists.micros(graph.parse_time(text)) if text[:4] != '9999' else 1 << 62
