"""Version 2, "days": the Graph's build with each day of history summed up once and kept (day_kernel.py), so a build
opens and reads again only the days where something changed. The later passes, and every signal, run as today.

Kept per day (graph_day_parts), sealed like messages: what the day's rows add to people and pairs, and which rows. A
change to any history row drops its day's summary in the same transaction (triggers), wherever the change comes from: a
message deleted at its source, an account removed, a Work Fleet left. Forgetting a person drops all of them. So nothing
derived outlives a forget, and nothing is ever subtracted: a changed day is summed up again from the rows it has, by the
same code as a full build. A day also counts again when something outside it changed what its rows mean (the owner wrote
to one of its people for the first time, a copy of a mail in another mailbox, a room, a warm-up domain): its digest.

install(kernel): in place of today's functions, for this process. kernel 'python' (day_kernel.py) or 'rust' (rust/)."""
import array
import base64
import collections
import datetime as dt
import hashlib
import json
import os
import time

import graph
import graph_joins
import mail_senders
import message_seal
import onepass
from graph import DAY_CAP, FLOOR, HALF_LIFE, UNDATED, fade
from machine.graph import identities, relations, rows as row_pass, setup, sides, strength
from machine.graph.units import FIXED, PAIR_UNIT, UNIT, day_age, units
from machine.store import graph_history

VERSION = 1
TABLES = (
    'CREATE TABLE IF NOT EXISTS graph_day_edits(day TEXT PRIMARY KEY,n INTEGER NOT NULL) WITHOUT ROWID',
    'CREATE TABLE IF NOT EXISTS graph_day_parts(day TEXT PRIMARY KEY,n INTEGER NOT NULL,floor TEXT NOT NULL,owner BLOB NOT NULL,'
    'digest BLOB NOT NULL,scan BLOB NOT NULL,sums BLOB NOT NULL,events BLOB NOT NULL,published BLOB)',
    'CREATE TABLE IF NOT EXISTS graph_day_links(id INTEGER PRIMARY KEY CHECK(id=1),n INTEGER NOT NULL)',
    'CREATE INDEX IF NOT EXISTS graph_day_rows ON events(occurred_at) WHERE history=1')
CHANGED = ' OR '.join(f'old.{c} IS NOT new.{c}' for c in ('account_id', 'kind', 'occurred_at', 'title', 'metadata', 'deleted', 'history'))


def _drops(row):
    day = f'substr({row}.occurred_at,1,10)'
    return (f'INSERT INTO graph_day_edits(day,n) VALUES({day},1) ON CONFLICT(day) DO UPDATE SET n=n+1; '
            f'DELETE FROM graph_day_parts WHERE day={day}; ')


TRIGGERS = {
    'graph_day_insert': f"AFTER INSERT ON events WHEN new.history=1 BEGIN {_drops('new')}END",
    'graph_day_delete': f"AFTER DELETE ON events WHEN old.history=1 BEGIN {_drops('old')}END",
    'graph_day_update': f"AFTER UPDATE OF account_id,kind,occurred_at,title,metadata,deleted,history ON events WHEN (old.history=1 OR new.history=1) "
                        f"AND ({CHANGED}) BEGIN {_drops('old')}{_drops('new')}END",
    'graph_day_forget': 'AFTER INSERT ON forgotten_people BEGIN DELETE FROM graph_day_parts; END'}
STATS = {}
OPEN = int(os.environ.get('DAYS_OPEN', 32_000_000))  # (DAYS_OPEN=0: tests read every one again) bytes of summaries, as stored, kept open as Python objects (5 to 6 times that); the others are read again, a day at a time
KERNEL = 'python'


def ensure(db, locked):
    if db.execute("SELECT count(*) FROM sqlite_master WHERE type='trigger' AND name LIKE 'graph\\_day\\_%' ESCAPE '\\'").fetchone()[0] == len(TRIGGERS):
        return
    if not locked:
        db.execute('BEGIN IMMEDIATE')
    for sql in TABLES:
        db.execute(sql)
    for name, sql in TRIGGERS.items():
        db.execute(f'CREATE TRIGGER IF NOT EXISTS {name} {sql}')
    db.execute('INSERT OR IGNORE INTO graph_day_edits(day,n) SELECT DISTINCT substr(occurred_at,1,10),1 FROM events WHERE history=1')
    if not locked:
        db.execute('COMMIT')


def pack(sealer, value):
    data = json.dumps(value, ensure_ascii=False, separators=(',', ':')) if not isinstance(value, str) else value
    return sealer.seal(data) if sealer else data


def unpack(sealer, blob):
    return json.loads(sealer._open(blob) if sealer and type(blob) is bytes else blob)


class Part:
    """One day in this build: what was kept, or its rows opened again."""
    __slots__ = ('history', 'day', 'n', 'floor', 'scan', 'held', 'rows', 'again', 'digest', 'published', 'place', 'fresh')

    def __init__(self, history, day, n, floor):
        self.history, self.day, self.n, self.floor = history, day, n, floor
        self.scan = self.held = self.rows = self.digest = self.published = self.place = None
        self.again = self.fresh = False

    @property
    def sums(self):
        """The day's summary: held, the one read last, or read again."""
        h = self.history
        if self.held is not None:
            return self.held
        if h.last[0] is not self:
            h.last = (None, None)  # the one before goes first
            h.last = (self, unpack(h.sealer, h.stored(self, 'sums')))
        return h.last[1]

    def hold(self, sums, size):
        h = self.history
        if h.open + size <= OPEN:
            h.open += size
            self.held = sums
        else:
            h.last = (self, sums)


class History:
    """The history of one build, in place of its rows."""

    def __init__(self, db, horizon):
        self.db, self.sealer = db, getattr(db, 'sealer', None)
        self.raw = db.cursor()
        self.raw.row_factory = None
        start = graph_history.since(db)
        self.low = max(start, horizon) if start else None
        self.parts = []
        self.kernel = None  # rust: this build's, with what it asked of Python
        self.open, self.last = 0, (None, None)

    def __iter__(self):  # graph._build_in asks for the event ids (past): none, the rows are not among the signals' entries
        return iter(())

    def lap(self, name, at):
        STATS[name] = STATS.get(name, 0) + round((time.process_time() - at) * 1000)
        return time.process_time()

    def load(self, owner, config, tz):
        if not self.low:
            return
        kept = {r[0]: r[1:] for r in self.raw.execute('SELECT day,n,floor,owner,digest,scan,published FROM graph_day_parts')}
        first = self.low[:10]
        self.owner_mark = hashlib.blake2b(repr((VERSION, sorted(owner.emails), sorted(owner.team), sorted(owner.domains), sorted(owner.mail_primaries),
                                                sorted(owner.names - {None}), sorted(owner.slack), sorted(owner.handles), str(tz),
                                                sorted((str(a.get('id')), graph.account_side(a) or '') for a in config.get('accounts', [])))).encode(), digest_size=16).digest()
        self.owner = owner
        for day, n in self.raw.execute('SELECT day,n FROM graph_day_edits WHERE day>=? ORDER BY day', (first,)).fetchall():
            part = Part(self, day, n, self.low if day == first else '')
            row = kept.get(day)
            if row and row[0] == n and row[1] == part.floor and row[2] == self.owner_mark:
                part.digest, part.scan, part.published = row[3], unpack(self.sealer, row[4]), row[5]
            else:
                self.reopen(part)
            self.parts.append(part)

    def reopen(self, part):
        """The day's rows, opened, and what other days need to know of them."""
        found = self.raw.execute('SELECT id,account_id,kind,occurred_at,metadata FROM events INDEXED BY graph_day_rows WHERE history=1 AND deleted=0 '
                                 'AND occurred_at>=? AND occurred_at<? ORDER BY occurred_at,id', (part.floor or part.day, part.day + '~')).fetchall()
        part.rows = make_day(self.db, found, self.owner)
        if part.scan is None:
            scan = part.rows.scan(self.owner)
            titles = {r[0] for r in self.db.execute('SELECT id,title FROM events WHERE id IN (SELECT value FROM json_each(?))', (json.dumps(scan['unsub']),))
                      if mail_senders.unsubscribe_subject(r[1])} if scan['unsub'] else set()
            part.scan = {'msg': scan['msg'], 'unsub': sorted(titles),
                         'wrote': sorted({a for e, to in scan['wrote'] if e not in titles for a in to})}
        part.again = True

    def sum_up(self, ctx, signals):
        """Every day's summary for this build: kept ones whose rows still mean the same, the others made now."""
        seen = {m['message-id'] for _, _, kind, _, m in signals if kind == 'gmail.message' and m.get('message-id')}
        written = {'email:' + a for a in ctx.wrote_to}
        now = ctx.current.isoformat()
        # This build's new summaries wait here, sealed, until the publish: never held in memory all at once
        self.raw.execute('CREATE TEMP TABLE IF NOT EXISTS graph_day_new(day TEXT PRIMARY KEY,scan BLOB,sums BLOB,events BLOB)')
        self.raw.execute('DELETE FROM temp.graph_day_new')
        for part in self.parts:
            own = {i for _, i in part.scan['msg']}
            copies = [e for e, i in part.scan['msg'] if i in seen] if not seen.isdisjoint(own) else []
            seen |= own
            if not part.again:
                stored = self.stored(part, 'sums')
                sums = unpack(self.sealer, stored)
                if sums['future'] or sums['made'] > now or self.mark(sums, ctx, written, copies) != part.digest:
                    self.reopen(part)
                else:
                    part.hold(sums, len(stored))
            if part.again:
                found = part.rows.sums(ctx, {'copy': set(copies), 'unsub': set(part.scan['unsub'])})
                written_out = getattr(part.rows, 'text', None)  # rust: the summary and its events, as text already
                events = None if written_out else found.pop('events')
                part.rows = None
                found['made'] = now
                part.fresh = True
                part.digest = self.mark(found, ctx, written, copies)
                if written_out:
                    seal = self.kernel[0].seal if self.sealer else str
                    sealed = (pack(self.sealer, part.scan), *map(seal, written_out))
                else:
                    sealed = (pack(self.sealer, part.scan), pack(self.sealer, found), pack(self.sealer, events))
                self.raw.execute('INSERT INTO temp.graph_day_new(day,scan,sums,events) VALUES(?,?,?,?)', (part.day, *sealed))
                part.hold(found, len(sealed[1]))
                del found, events, written_out, sealed
        self.kernel = None  # what it kept of names and header lines goes with it

    def mark(self, sums, ctx, written, copies):
        """What decided this day's meaning from outside it, as a digest."""
        who, extra = sums['ids'], sums['extra']
        both = lambda known: sorted(known.intersection(who) | known.intersection(extra)) if known else []
        parts = [both(written), sorted(ctx.kept.intersection(sums['mailers'])), both(ctx.rooms), both(ctx.people_kept),
                 sorted(ctx.warmup.intersection(i.rsplit('@', 1)[-1] for i in (*who, *extra))) if ctx.warmup else [],
                 sorted(ctx.kept.intersection(sums['mailer_events'])), copies]
        return hashlib.blake2b(repr(parts).encode(), digest_size=16).digest()

    def entries(self, part):
        return unpack(self.sealer, self.stored(part, 'events'))

    def stored(self, part, what):
        sql = {('sums', True): 'SELECT sums FROM temp.graph_day_new WHERE day=?', ('sums', False): 'SELECT sums FROM graph_day_parts WHERE day=?',
               ('events', True): 'SELECT events FROM temp.graph_day_new WHERE day=?', ('events', False): 'SELECT events FROM graph_day_parts WHERE day=?'}
        return self.raw.execute(sql[what, part.fresh], (part.day,)).fetchone()[0]

    def number(self):
        """Every identifier's number in this build, and each day's list of them."""
        self.numbers, self.names = {}, []
        for part in self.parts:
            place = []
            for i in part.sums['ids']:
                n = self.numbers.get(i)
                if n is None:
                    n = self.numbers[i] = len(self.names)
                    self.names.append(i)
                place.append(n)
            part.place = array.array('I', place)

    def day_of(self, event_id):
        row = self.raw.execute('SELECT substr(occurred_at,1,10) FROM events WHERE id=? AND history=1 AND deleted=0', (event_id,)).fetchone()
        return next((p for p in self.parts if row and p.day == row[0]), None)

    def entry(self, event_id):
        part = self.day_of(event_id)
        return next((self.opened(part, e) for e in self.entries(part) if e[0] == event_id), None) if part else None

    def opened(self, part, e):
        """One history row as today's per_event has it, for the passes that ask for a particular one."""
        ids = part.sums['ids']
        return (e[2], graph.parse_time(e[1]), e[3], e[4], [(ids[i], None, 0, role) for i, role in e[5]])

    def materialize(self):
        STATS['materialized'] = STATS.get('materialized', 0) + 1
        for part in self.parts:
            for e in self.entries(part):
                yield e[0], self.opened(part, e)


class Events(dict):
    """per_event: the signals' entries, and history's when a pass walks them (a chat's people, machine/graph/chat_proof.py)."""

    def __init__(self, signals, history, chats):
        super().__init__(signals)
        self.history, self.chats, self.walked = history, chats, {}

    def values(self):
        yield from super().values()
        if self.chats == 'who':  # joins.py's first question: which identifiers there are
            self.chats = 'asked'
            yield None, None, None, {}, [(i, None, 0, None) for i in self.history.names]
        elif self.chats:
            yield from self.walk().values()

    def items(self):
        yield from super().items()
        if self.chats == 'asked':
            chat = ('li:', 'wa:', 'tg:', 'sig:', 'x:')
            self.chats = any(i.startswith(chat) for i in self.history.names) or any(
                t[0].startswith(chat) for v in super().values() for t in v[4])
        if self.chats is True:
            yield from self.walk().items()

    def walk(self):
        if not self.walked:
            self.walked = dict(self.history.materialize())
        return self.walked

    def __contains__(self, event_id):
        return super().__contains__(event_id) or self.history.day_of(event_id) is not None

    def __missing__(self, event_id):
        found = self.walked.get(event_id) or self.history.entry(event_id)
        if found is None:
            raise KeyError(event_id)
        return found


class People(dict):
    """event_people, direct_people: an event's nodes, history's looked up when asked for."""

    def __init__(self, history, union, direct):
        super().__init__()
        self.history, self.union, self.direct = history, union, direct

    def get(self, event_id, default=None):
        if super().__contains__(event_id):
            return self[event_id]
        found = self.history.entry(event_id)
        if found is None:
            return default
        nodes = [self.union.find(i) for i, _, _, role in found[4] if not self.direct or role != 'seen']
        return nodes if self.direct else list(dict.fromkeys(nodes))


class Seen(list):
    """A node's history rows as the passes ask for them: how many, and when the first was."""

    def __init__(self, count, first):
        super().__init__([(first, 0)])
        self.count = count

    def __len__(self):
        return self.count


class SeenBy(collections.defaultdict):
    def items(self):
        return ()  # event_and_unnamed_rows: history's links are published a day at a time (publish)


class Mailings(mail_senders.Hidden):
    history = None

    def settle(self):
        for part in self.history.parts if self.history else ():
            for i, n, days, latest, named in part.sums['mailings']:
                row = self.found.setdefault(i, ['', '', 0, '', 0.0])
                row[2] += n
                mine = self.days.setdefault(i, {})
                for day, w in days:
                    day = dt.date.fromisoformat(day)
                    mine[day] = mine.get(day, 0) + w
                self.latest[i] = max(self.latest.get(i, ('',)), tuple(latest))
                if named:
                    self.named[i] = max(self.named.get(i, ('',)), tuple(named))
                row[1], row[3] = self.latest[i][1], self.latest[i][0]
                row[0] = self.named[i][1] if i in self.named else row[0]
        super().settle()


def make_day(db, found, owner):
    if KERNEL == 'rust':
        import rust_kernel
        history = CURRENT['read']
        if history.kernel is None:
            history.kernel = rust_kernel.make(db, owner)
        return rust_kernel.Day(*history.kernel, db, found, owner)
    import day_kernel
    opened = onepass.opener(db)
    out = []
    for event_id, account, kind, at, text in found:
        m = opened(text)
        if m is not None:
            out.append((event_id, account, kind, graph.parse_time(at), at, m))
    return day_kernel.Day(out)


def read_identities(db, signals, history, owner, current, config, past, opened):
    import day_kernel
    at, tz = time.process_time(), graph.owner_tz(config)
    history.load(owner, config, tz)
    at = history.lap('rows_ms', at)
    kept = mail_senders.owner_kept(db)
    rooms, people_kept = graph.resources(db), graph.not_resources(db)
    rooms |= {i for i in {r[0] for r in db.execute('SELECT node_id,name FROM graph_names') if str(r[0]).startswith('email:') and graph.room_like('', r[1])}
              if i not in people_kept}
    gone = graph.forgotten(db)
    folded = set(graph.self_records(db, owner))
    if folded:
        gone = (lambda forgot: lambda identifier: identifier in folded or forgot(identifier))(gone)
    if not db.execute('SELECT 1 FROM forgotten_people LIMIT 1').fetchone() and not folded:
        gone = lambda identifier: False
    unsubscribes = mail_senders.list_unsubscribes(db, signals, owner)
    wrote_to = {a for part in history.parts for a in part.scan['wrote']}
    from_history = tuple(wrote_to)
    for event_id, _, kind, _, m in signals:
        to = identities.sent_to(kind, m, owner)
        if to and event_id not in unsubscribes:
            wrote_to.update(to)
    side_of_account = {a.get('id'): graph.account_side(a) for a in config.get('accounts', []) if isinstance(a, dict) and a.get('id')}
    ctx = day_kernel.Context(owner, wrote_to, kept, rooms, people_kept, graph.hidden(db), gone, current, tz, side_of_account)
    history.sum_up(ctx, signals)
    history.number()
    at = history.lap('sums_ms', at)
    # The signals, as today: one row that is nobody's tells it whom history says the owner wrote to
    Mailings.history = history
    told = [(-1, '', '', current, {}, False, from_history)]
    (kept, mailings, listed, warmup, gone, per_event, names, x_names, crm_names, paying_names, said_orgs, appears, owner_events, headlines, keys,
     senders, wrote, call_only) = TODAY['read_identities'](db, signals, told, owner, current, config, {-1}, opened)
    at = history.lap('signals_ms', at)
    called = set(call_only)
    named_threads = keys.named_on
    seen_on_signals = {t[0] for v in per_event.values() for t in v[4]} - called
    history_called, history_elsewhere = set(), set()
    for part in history.parts:
        s, ids = part.sums, part.sums['ids']
        listed.update(s['listed'])
        headlines.update(s['headlines'])
        history_called.update(ids[i] for i in s['called'])
        if history_called or called:
            history_elsewhere.update(ids[i] for i in s['elsewhere'])
        for i, counts in s['names']:
            mine = names[ids[i]]
            for name, n in counts:
                mine[name] += n
        for domain, counts in s['orgs']:
            for org, n in counts:
                said_orgs[domain][org] += n
        x_names.update(s['x_names'])
        crm_names.update(s['crm'])
        for domain, name in s['paying']:
            paying_names.setdefault(domain, name)
        for i, what in s['appears']:
            appears[i].add(what)
        for i, t, checked in s['wrote']:
            when = day_kernel.EPOCH + t * day_kernel.MICRO
            last = wrote.setdefault(ids[i], [when, None])
            last[0] = max(last[0], when)
            if checked is not None:
                checked = day_kernel.EPOCH + checked * day_kernel.MICRO
                last[1] = max(last[1] or checked, checked)
        for i, found in s['sides']:
            keys.seen_in[ids[i]].update(found)
        keys.lists.update(ids[i] for i in s['lists'])
        for i, found in s['carried']:
            keys.carried[ids[i]].update(found)
    # The same name on two identities (Keys.together): only names two carry can join, so only their threads are kept
    carriers = collections.Counter(full for found in keys.carried.values() for full in found)
    several = {full for full, n in carriers.items() if n > 1}
    if several:
        for part in history.parts:
            ids = part.sums['ids']
            for event_id, groups in part.sums['groups']:
                named_threads[('message', event_id)] = {full: {ids[i] for i in g} for full, g in groups}
            for account, key, found in part.sums['threads']:
                if found:
                    entry = named_threads[('thread', account, key)]
                    for full, i in found:
                        if full in several:
                            entry[full].add(ids[i])
    lazy_signals(keys, history)
    call_only = (called | history_called) - seen_on_signals - history_elsewhere
    history.lap('merge_ms', at)
    return (kept, mailings, listed, warmup, gone, Events(per_event, history, 'who'), names, x_names, crm_names, paying_names, said_orgs, appears,
            owner_events, headlines, keys, senders, wrote, call_only)


def lazy_signals(keys, history):
    """Keys.signals and Keys.threads are read only when a name is on a work identity and on a chat, or something is on a
    project (Keys.known): history's are added then."""
    known = keys.known

    def with_history(db):
        if keys._known is None:
            for event_id, (kind, _, account, m, found) in history.materialize():
                key, _ = graph.thread_key(kind, m)
                for i, _, _, _ in found:
                    keys.signals[i].add(event_id)
                    if key:
                        keys.threads[i].add((account, key))
                        keys.threads[(account, key)].add(event_id)
        return known(db)
    keys.known = with_history


def weigh_contact(per_event, union, current, tz, past):
    """strength.weigh_contact, with history added a day at a time: a day's contact is capped and faded once every row of it
    is in, so no (person, day) table of the whole year is ever held."""
    history, date = per_event.history, {}
    signals = {e: dict.__getitem__(per_event, e) for e in dict.keys(per_event)}
    (roles, live_roles, pair_day, node_events, event_people, direct_people, next_meeting, accounts, _, last_day, age, _, live, signal_events) = \
        TODAY['weigh_contact'](signals, union, current, tz, set())

    def day_of(text):
        d = date.get(text)
        if d is None:
            d = date[text] = dt.date.fromisoformat(text)
        return d
    # who each identifier is, by number
    node_name = [union.find(i) for i in history.names]
    grouped = {i for root, members in union.members.items() if len(members) > 1 for i in members}
    joined = {n for n, i in enumerate(history.names) if i in grouped}
    pending = collections.defaultdict(lambda: collections.defaultdict(int))  # owner's day -> node -> units
    for event_id, (kind, at, _, _, found) in signals.items():
        if at <= current:
            day = at.astimezone(tz).date()
            for identifier, _, weight, _ in found:
                pending[day][union.find(identifier)] += units(weight)
    total, cap = collections.defaultdict(int), units(DAY_CAP)

    def finish(before):
        for day in [d for d in pending if before is None or d < before]:
            f = fade(1.0, age(day), HALF_LIFE['person'])
            for node, n in pending.pop(day).items():
                total[node] += round(min(cap, n) / UNIT * f * FIXED)
    count, first = collections.defaultdict(int), {}
    history.apart = {}  # day -> its rows, where two identities of one person are on one of them
    for part in history.parts:
        s, place = part.sums, part.place
        finish(day_of(part.day) - dt.timedelta(days=2))
        for i, by_day in s['days']:
            node = node_name[place[i]]
            for day, n in by_day:
                pending[day_of(day)][node] += n
        for i, by_role in s['roles']:
            mine = roles[node_name[place[i]]]
            for role, days in by_role:
                mine[role].update(map(day_of, days))
        for i, day in s['last']:
            node, day = node_name[place[i]], day_of(day)
            if node not in last_day or day > last_day[node]:
                last_day[node] = day
        for i, found in s['accounts']:
            accounts[node_name[place[i]]].update(found)
        for i, when in s['coming']:
            node, at = node_name[place[i]], graph.parse_time(when)
            if node not in next_meeting or at < next_meeting[node]:
                next_meeting[node] = at
        here = joined.intersection(place) if joined else ()
        if here:
            nodes = [node_name[n] for n in place]
            together = any(nodes[a] == nodes[b] for a, b, _ in s['pairs']) or any(len({nodes[i] for i in g}) < len(g) for g in s['big'])
            if together:
                history.apart[part.day] = counts = collections.Counter(node for e in history.entries(part) for node in {nodes[i] for i, _ in e[5]})
                for node, n in counts.items():
                    count[node] += n
        if part.day not in history.apart:
            for i, n in s['counts']:
                count[node_name[place[i]]] += n
        for i, when in s['first']:
            node = node_name[place[i]]
            if node not in first:
                first[node] = when
    finish(None)
    out = collections.defaultdict(float)
    for node in sorted(total):
        out[node] = total[node] / FIXED
    seen = SeenBy(list)
    for node, n in count.items():
        seen[node] = Seen(n, graph.parse_time(first[node]))
    everyone, direct = People(history, union, False), People(history, union, True)
    everyone.update(event_people)
    direct.update(direct_people)
    history.node_name, history.signal_pairs = node_name, pair_day
    CURRENT['history'] = history
    return (roles, live_roles, pair_day, node_events, everyone, direct, next_meeting, accounts, seen, last_day, age, out, live, signal_events)


def relation_links(pair_day, age, related, union, kept, links, nodes):
    """relations.relation_links, history's pairs added a day at a time: only each pair's running total is held."""
    history = CURRENT['history']
    number = {}
    for n, node in enumerate(history.node_name):
        number.setdefault(node, n)
    names = list(history.node_name)
    by_date = collections.defaultdict(dict)
    for (a, b, day), n in history.signal_pairs.items():
        for node in (a, b):
            if node not in number:
                number[node] = len(names)
                names.append(node)
        x, y = number[a], number[b]
        by_date[day][(x << 32 | y) if x < y else (y << 32 | x)] = n
    place_node = [number[node] for node in history.node_name]
    inside = [node in kept for node in names]  # a pair with someone nobody keeps is never a link: not added up
    parts = {dt.date.fromisoformat(p.day): p for p in history.parts}
    totals, dates, cap = {}, sorted({*by_date, *parts}), PAIR_UNIT // 2
    get = totals.get
    for index, day in enumerate(dates):
        f, part = fade(1.0, age(day), HALF_LIFE['pair']), parts.get(day)
        sums, step = by_date.get(day, {}), {}
        if part:
            place = [place_node[n] for n in part.place]
            if part.day in history.apart:
                pairs = apart_pairs(history, part, place)
            else:
                pairs = part.sums['pairs']
            for a, b, n in pairs:
                a, b = place[a], place[b]
                if inside[a] and inside[b]:
                    key = a << 32 | b if a < b else b << 32 | a
                    sums[key] = sums.get(key, 0) + n
        for key, n in sums.items():
            x = step.get(n)
            if x is None:
                x = step[n] = round(min(cap, n) / PAIR_UNIT * f * FIXED)
            old = get(key)
            totals[key] = x << 12 | index if old is None else (old >> 12) + x << 12 | index
    pairs, last = {}, {}
    wanted = set()  # pairs the owner or a review gave a relation: their total is shown however small
    for r in related:
        a, b = number.get(union.find(r['a'])), number.get(union.find(r['b']))
        if a is not None and b is not None:
            wanted.add(a << 32 | b if a < b else b << 32 | a)
    low = int(FLOOR * FIXED * 0.999)
    for key, v in totals.items():
        if v >> 12 >= low or key in wanted:
            pair = tuple(sorted((names[key >> 32], names[key & 0xffffffff])))
            pairs[pair], last[pair] = v >> 12, dates[v & 4095]
    del totals
    # The rest is today's function, on totals instead of days
    TODAY['relation_links'](Summed(pairs, last), age, related, union, kept, links, nodes)


class Summed:
    """Pair totals in the shape relation_links walks (pair and day, units): each is one entry that comes out as its total."""

    def __init__(self, pairs, last):
        self.pairs, self.last = pairs, last

    def items(self):
        for (a, b), total in self.pairs.items():
            yield (a, b, self.last[(a, b)]), Total(total)


class Total(int):
    def __truediv__(self, other):  # n / PAIR_UNIT * f * FIXED, rounded: the total as it is
        return self

    def __mul__(self, other):
        return self


def apart_pairs(history, part, place):
    """A day's pairs where two identities of one person are on one message: they count as one there."""
    out, back = collections.defaultdict(int), {}
    for i, node in enumerate(place):
        back.setdefault(node, i)
    now = CURRENT['now']
    for e in history.entries(part):
        nodes = sorted({place[i] for i, _ in e[5]})
        if 2 <= len(nodes) <= 8 and graph.parse_time(e[1]) <= now:
            step = units(0.2 / (len(nodes) - 1), PAIR_UNIT)
            for x, a in enumerate(nodes):
                for b in nodes[x + 1:]:
                    out[(back[a], back[b])] += step
    return [(a, b, n) for (a, b), n in out.items()]


def read_sides(config, db, spread, per_event, projects, direct_people):
    """sides.read_sides on the signals, and on the history rows it has a word for: a thread the sharing review judged, or
    one the owner put on a project."""
    history = per_event.history
    entries = {e: dict.__getitem__(per_event, e) for e in dict.keys(per_event)}
    judged = set()
    if db.execute("SELECT 1 FROM sqlite_master WHERE type='table' AND name='share_threads'").fetchone():
        judged = {r[0] for r in db.execute('SELECT thread FROM share_threads')}
    for event_id in {e for e in spread if e not in entries} | {int(t[3:]) for t in judged if t.startswith('ev:') and t[3:].isdigit()} - set(entries):
        if (found := history.entry(event_id)) is not None:
            entries[event_id] = found
    for part in history.parts if judged else ():
        if any(key in judged for _, key, _ in part.sums['threads']):
            entries.update((e[0], history.opened(part, e)) for e in history.entries(part) if graph.thread_key(e[2], e[4])[0] in judged)
    return TODAY['read_sides'](config, db, spread, entries, projects, direct_people)


def event_and_unnamed_rows(db, nodes, links, kept, *rest):
    found = TODAY['event_and_unnamed_rows'](db, nodes, links, kept, *rest)
    CURRENT['history'].kept = found[2]
    return found


def links_written(db):
    """How often graph_history_events was written, by anyone (machine/stamps.py's own counter)."""
    row = db.execute("SELECT n FROM data_stamps WHERE name='graph_history_events'").fetchone()
    return row[0] if row else -1


def publish(db, history_rows):
    """graph_history.publish for the days whose links changed: their rows, or who one of their identifiers is."""
    history = CURRENT['history']
    at, sealer, kept = time.process_time(), history.sealer, history.kept
    shown = [node if node in kept else '' for node in history.node_name] if history.parts else []
    db.execute('CREATE TEMP TABLE IF NOT EXISTS staged_history_events(node_id TEXT NOT NULL,event_id INTEGER NOT NULL,'
               'at TEXT NOT NULL,direct INTEGER NOT NULL,PRIMARY KEY(node_id,event_id))')
    db.execute('DELETE FROM temp.staged_history_events')
    same, write = [], []
    # Somebody else wrote the links since (a build by the other code, a person removed): nothing published counts as there
    ours = db.execute('SELECT 1 FROM graph_day_links WHERE id=1 AND n=?', (links_written(db),)).fetchone()
    for part in history.parts:
        nodes = [shown[n] for n in part.place]
        mark = hashlib.blake2b('\n'.join(nodes).encode(), digest_size=16).digest()
        if ours and mark == part.published and not part.fresh:
            same.append(part.day)
            continue
        write.append((part, mark))
        rows = {}
        for e in history.entries(part):
            for i, role in e[5]:
                if nodes[i]:
                    key = (nodes[i], e[0])
                    rows[key] = (e[1], int(role != 'seen') | (rows[key][1] if key in rows else 0))
        db.executemany('INSERT OR IGNORE INTO temp.staged_history_events(node_id,event_id,at,direct) VALUES(?,?,?,?)',
                       ((*key, *v) for key, v in rows.items()))
    db.execute('DELETE FROM graph_history_events WHERE substr(at,1,10) NOT IN (SELECT value FROM json_each(?)) AND NOT EXISTS '
               '(SELECT 1 FROM temp.staged_history_events s WHERE s.node_id=graph_history_events.node_id AND s.event_id=graph_history_events.event_id)', (json.dumps(same),))
    db.execute('INSERT OR REPLACE INTO graph_history_events(node_id,event_id,at,direct) SELECT node_id,event_id,at,direct '
               'FROM temp.staged_history_events s WHERE NOT EXISTS (SELECT 1 FROM graph_history_events g WHERE g.node_id=s.node_id '
               'AND g.event_id=s.event_id AND g.at IS s.at AND g.direct IS s.direct)')
    db.execute('DROP TABLE temp.staged_history_events')
    # What the next build starts from, for the days nothing changed meanwhile: a row deleted since took its day with it
    current = dict(db.execute('SELECT day,n FROM graph_day_edits').fetchall())
    for part, mark in write:
        if current.get(part.day) != part.n:
            continue
        if part.fresh:
            db.execute('INSERT OR REPLACE INTO graph_day_parts(day,n,floor,owner,digest,scan,sums,events,published) '
                       'SELECT day,?,?,?,?,scan,sums,events,? FROM temp.graph_day_new WHERE day=?',
                       (part.n, part.floor, history.owner_mark, part.digest, mark, part.day))
        else:
            db.execute('UPDATE graph_day_parts SET published=? WHERE day=? AND n=?', (mark, part.day, part.n))
    if history.parts:
        db.execute('DELETE FROM graph_day_parts WHERE day<?', (history.parts[0].day,))
    db.execute('INSERT OR REPLACE INTO graph_day_links(id,n) VALUES(1,?)', (links_written(db),))
    if history.parts:
        db.execute('DROP TABLE IF EXISTS temp.graph_day_new')
    history.lap('publish_ms', at)
    STATS.update(open_mb=round(history.open / 1e6), days=len(history.parts), again=sum(p.fresh for p in history.parts), linked=len(write))


TODAY, CURRENT = {}, {}


def install(kernel='python'):
    global KERNEL
    KERNEL = kernel
    onepass.install()
    for owner, name, new in ((identities, 'read_identities', read_identities), (strength, 'weigh_contact', weigh_contact),
                             (relations, 'relation_links', relation_links), (sides, 'read_sides', read_sides),
                             (row_pass, 'event_and_unnamed_rows', event_and_unnamed_rows)):
        TODAY[name] = getattr(owner, name)
        setattr(owner, name, new)
    before = setup.before_signals

    def before_signals(db, locked):
        ensure(db, locked)
        return before(db, locked)
    setup.before_signals = before_signals

    def rows(db, horizon):
        CURRENT['history'] = CURRENT['read'] = History(db, horizon)
        return []

    def history_rows(found, owner, opened):
        list(found)  # rows() above: makes this build's History
        return CURRENT['read']
    graph_history.rows, identities.history_rows, graph_history.publish = rows, history_rows, publish
    mail_senders.Hidden = Mailings
    build_in = graph._build_in

    def _build_in(db, config, now, *args, **kwargs):
        CURRENT['now'] = graph.parse_time(now)
        STATS.clear()
        return build_in(db, config, now, *args, **kwargs)
    graph._build_in = _build_in
