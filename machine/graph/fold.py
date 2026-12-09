"""History in one Graph build, read once and held as numbers (docs/graph-incremental.md, step 1b).

The build reads its history rows (machine/store/graph_history.py, opened as this process keeps them) once, in their
order, and parses each one once: machine/graph/identities.py turns it into numeric rows in this build's temporary
tables, and no pass holds a history row in Python after that. Each pass then takes its history from SQL, grouped there, in the order today's code met it:

- fold_events: one row per history row read (seq: its place in the stream), with its time as numbers (at_us, the
  instant; off, its stored offset; lday, the owner's day; sday, the day at its own offset) and what identities decides
  on later (the sender, whether a mailing rule may leave it out, a message-id and thread digest).
- fold_touches: its candidate identities (graph.touches, filtered as the build filters them), as if the owner wrote to
  the sender; identities' replay settles that once every sent mail is known (wrote_to).
- fold_sent: who the owner wrote to in it. fold_facts: what it says about someone (a CRM contact, a Stripe name, a
  headline, an X screen name).
- fold_found: the identities the build counts, after the replay: what strength, sides, chat proof and the history
  links read. fold_node: each of those identifiers' node, after the joins, numbered in the nodes' sort order.

Text never goes in: identifiers, names and other words are numbered through this object's own maps (a few thousand),
message-ids and thread keys are keyed digests with a key made for this build. All of it goes with the build: the
tables with setup.end, the maps with this object. Nothing is kept for a next build."""
import datetime as dt
import functools
import hashlib
import os

EPOCH = dt.datetime(1970, 1, 1, tzinfo=dt.timezone.utc)
US = dt.timedelta(microseconds=1)
SCHEMA = (
    'CREATE TEMP TABLE fold_events(seq INTEGER PRIMARY KEY,event_id INTEGER NOT NULL,account INTEGER,kind INTEGER,at_us INTEGER,'
    'off INTEGER,lday INTEGER,sday INTEGER,undated INTEGER,msgid BLOB,thread BLOB,exact INTEGER,sender INTEGER,verified INTEGER,'
    'gated INTEGER,mass INTEGER,listed INTEGER,unsub INTEGER,list INTEGER,recurring INTEGER,created INTEGER,created_off INTEGER,'
    'updated INTEGER,updated_off INTEGER,'
    'headline INTEGER,deferred INTEGER,dup INTEGER NOT NULL DEFAULT 0,skip INTEGER NOT NULL DEFAULT 0)',
    'CREATE TEMP TABLE fold_touches(seq INTEGER NOT NULL,pos INTEGER NOT NULL,ident INTEGER,name INTEGER,weight REAL,role INTEGER,'
    'sender INTEGER,PRIMARY KEY(seq,pos)) WITHOUT ROWID',
    'CREATE TEMP TABLE fold_sent(seq INTEGER NOT NULL,address INTEGER NOT NULL)',
    'CREATE TEMP TABLE fold_facts(seq INTEGER NOT NULL,pos INTEGER NOT NULL,field INTEGER,key INTEGER,value INTEGER,PRIMARY KEY(seq,pos)) WITHOUT ROWID',
    'CREATE TEMP TABLE fold_found(seq INTEGER NOT NULL,pos INTEGER NOT NULL,ident INTEGER,name INTEGER,weight REAL,role INTEGER,'
    'PRIMARY KEY(seq,pos)) WITHOUT ROWID',
    'CREATE TEMP TABLE fold_node(ident INTEGER PRIMARY KEY,node INTEGER NOT NULL)',
    'CREATE TEMP TABLE fold_signal_ids(digest BLOB PRIMARY KEY)',
    'CREATE TEMP TABLE fold_needed(event_id INTEGER PRIMARY KEY)',
    'CREATE TEMP TABLE fold_calls(digest BLOB PRIMARY KEY)',
)
BATCH = 10000  # history rows a flush writes to the temporary tables at once


def instant(at):
    """(at_us, off): a time as two integers, from which at() gives back the same datetime, offset and all."""
    return (at - EPOCH) // US, at.utcoffset() // US


@functools.lru_cache(maxsize=64)
def _zone(off):
    return dt.timezone(dt.timedelta(microseconds=off)) if off else dt.timezone.utc


def at(at_us, off, _from=dt.datetime.fromtimestamp):
    return _from(at_us // 1_000_000, _zone(off)).replace(microsecond=at_us % 1_000_000)  # whole seconds: exact


def stamp(value, parse):
    """A calendar time (created, updated) as (at_us, off): (None, None) for none, (None, 1) for one that does not read
    as a time, which stamped() gives back as text that does not either."""
    if not value:
        return None, None
    try:
        return instant(parse(value))
    except (TypeError, ValueError):
        return None, 1


def stamped(at_us, off):
    return None if off is None else '?' if at_us is None else at(at_us, off).isoformat()


class Fold:
    """One build's history tables, and the maps that number its words."""

    def __init__(self, db):
        self.db = db
        self.key = os.urandom(16)
        self.ids, self.words = {None: 0}, [None]
        self.nodes = []  # node number -> node id, in sort order (number)
        self.read = self.reopened = 0
        for sql in SCHEMA:
            db.execute(sql)

    def number(self, word):
        """A word's number in this build (identifiers, names, kinds, accounts, roles); 0 is None."""
        found = self.ids.get(word)
        if found is None:
            found = self.ids[word] = len(self.words)
            self.words.append(word)
        return found

    def digest(self, text):
        return hashlib.blake2b(str(text).encode(), key=self.key, digest_size=16).digest() if text else None

    def thread(self, key_exact):
        """graph.thread_key's (key, exact) with the key as a digest: what Keys joins conversations by."""
        key, exact = key_exact
        return self.digest(key), exact

    # Writing, while the stream reads (identities.fold_history)

    def refilled(self, seq, folded):
        """A deferred row folded in full (identities.refold): its touches, and the columns that read them."""
        event, found, _, _ = folded
        self.db.execute('UPDATE temp.fold_events SET mass=?,list=?,deferred=0 WHERE seq=?', (event[13], event[16], seq))
        self.db.executemany('INSERT INTO temp.fold_touches VALUES(?,?,?,?,?,?,?)', ((seq, pos, *t) for pos, t in enumerate(found)))

    def answered(self, wrote_to):
        """(seq, event id) of gated mail held back (deferred 1) whose sender the owner wrote to after all: refold folds
        them in full. A copy held back (deferred 2) is always a dup (settle)."""
        w = self.words
        return [(seq, event_id) for seq, event_id, sender in self.walk(
            'SELECT seq,event_id,sender FROM temp.fold_events WHERE deferred=1 AND dup=0 AND skip=0 ORDER BY seq')
            if w[sender][6:] in wrote_to]

    def batch(self):
        return {'events': [], 'touches': [], 'sent': [], 'facts': []}

    def flush(self, rows, final=False):
        if final or len(rows['events']) >= BATCH:
            db = self.db
            db.executemany(f"INSERT INTO temp.fold_events VALUES({','.join('?' * 26)},0,0)", rows['events'])
            db.executemany('INSERT INTO temp.fold_touches VALUES(?,?,?,?,?,?,?)', rows['touches'])
            db.executemany('INSERT INTO temp.fold_sent VALUES(?,?)', rows['sent'])
            db.executemany('INSERT INTO temp.fold_facts VALUES(?,?,?,?,?)', rows['facts'])
            for value in rows.values():
                value.clear()

    def signal_ids(self, message_ids):
        self.db.executemany('INSERT OR IGNORE INTO temp.fold_signal_ids VALUES(?)', ((self.digest(i),) for i in message_ids))

    def settle(self, unsubscribes):
        """After the stream: a message-id met before (a signal's, or an earlier history row's) marks a copy (dup), which
        counts for nothing; an unsubscribe the owner's mail app sent (skip) counts for its facts only."""
        db = self.db
        db.execute('CREATE INDEX temp.fold_events_id ON fold_events(event_id)')  # after the stream: one sort, not a tree kept up
        db.execute('UPDATE temp.fold_events SET dup=1 WHERE seq IN (SELECT seq FROM (SELECT seq,msgid,ROW_NUMBER() OVER '
                   '(PARTITION BY msgid ORDER BY seq) n FROM temp.fold_events WHERE msgid IS NOT NULL) WHERE n>1 '
                   'OR msgid IN (SELECT digest FROM temp.fold_signal_ids))')
        db.executemany('UPDATE temp.fold_events SET skip=1 WHERE event_id=?', ((e,) for e in unsubscribes))

    def unsubscribe_like(self):
        return [r[0] for r in self.walk('SELECT event_id FROM temp.fold_events WHERE unsub=1 ORDER BY seq')]

    def sent(self, unsubscribes):
        """The addresses the owner wrote to in history (identities' wrote_to), unsubscribes left out."""
        skip = set(unsubscribes)
        return {self.words[r[1]] for r in self.walk('SELECT e.event_id,s.address FROM temp.fold_sent s JOIN temp.fold_events e ON e.seq=s.seq')
                if r[0] not in skip}

    def listed(self):
        return {self.words[r[0]] for r in self.walk('SELECT DISTINCT listed FROM temp.fold_events WHERE listed AND dup=0 AND skip=0')}

    def facts(self):
        """(field, key, value) of the rows that count, in the order they were read."""
        w = self.words
        for field, key, value in self.walk('SELECT f.field,f.key,f.value FROM temp.fold_facts f JOIN temp.fold_events e ON e.seq=f.seq '
                                                 'WHERE e.dup=0 ORDER BY f.seq,f.pos'):
            yield w[field], w[key], w[value]

    def candidates(self):
        """The rows that count with their candidate identities, in the order they were read: (event row, [touch rows])."""
        cursor = self.walk(
            'SELECT e.seq,e.event_id,e.account,e.kind,e.at_us,e.off,e.thread,e.exact,e.sender,e.verified,e.gated,e.mass,e.list,'
            't.ident,t.name,t.weight,t.role,t.sender FROM temp.fold_events e JOIN temp.fold_touches t ON t.seq=e.seq '
            'WHERE e.dup=0 AND e.skip=0 ORDER BY e.seq,t.pos')
        event, touches = None, []
        for r in cursor:
            if event is not None and r[0] != event[0]:
                yield event, touches
                touches = []
            event = r[:13]
            touches.append(r[13:])
        if event is not None:
            yield event, touches

    def found(self, rows, last=False):
        self.db.executemany('INSERT INTO temp.fold_found VALUES(?,?,?,?,?,?)', rows)
        if last:
            self.db.execute('CREATE INDEX temp.fold_found_ident ON fold_found(ident)')

    def identifiers(self):
        return {self.words[r[0]] for r in self.walk('SELECT DISTINCT ident FROM temp.fold_found')}

    # After the joins: each identifier's node

    def place(self, union):
        """fold_node: the node of every identifier history counts, numbered in the nodes' sort order (graph.Union)."""
        idents = [r[0] for r in self.walk('SELECT DISTINCT ident FROM temp.fold_found')]
        of = {i: union.find(self.words[i]) for i in idents}
        self.nodes = sorted(set(of.values()))
        number = {n: i for i, n in enumerate(self.nodes)}
        self.db.executemany('INSERT INTO temp.fold_node(ident,node) VALUES(?,?)', ((i, number[n]) for i, n in of.items()))

    def direct(self, event_id):
        """The nodes on a history row that counts, in a role but seen (strength's direct_people), or None."""
        rows = self.walk('SELECT n.node,f.role FROM temp.fold_events e JOIN temp.fold_found f ON f.seq=e.seq JOIN temp.fold_node n ON n.ident=f.ident '
                               'WHERE e.event_id=? ORDER BY e.seq,f.pos', (event_id,)).fetchall()
        seen = self.ids.get('seen', -1)
        return [self.nodes[n] for n, role in rows if role != seen] if rows else None

    def _needed(self, events):
        self.db.execute('DELETE FROM temp.fold_needed')
        self.db.executemany('INSERT OR IGNORE INTO temp.fold_needed VALUES(?)', ((e,) for e in events))

    def labeled(self, events):
        """{event id: (account, [direct nodes])} of the history rows that count among these events: read_sides' rows
        labeled to a project."""
        self._needed(events)
        seen, out = self.ids.get('seen', -1), {}
        for event_id, account, node, role in self.walk(
                'SELECT e.event_id,e.account,n.node,f.role FROM temp.fold_events e JOIN temp.fold_found f ON f.seq=e.seq JOIN temp.fold_node n '
                'ON n.ident=f.ident WHERE e.event_id IN (SELECT event_id FROM temp.fold_needed) ORDER BY e.seq,f.pos'):
            direct = out.setdefault(event_id, (self.words[account], []))[1]
            if role != seen:
                direct.append(self.nodes[node])
        return out

    def threads(self, digests, events):
        """(thread digest or None, event id, direct node) of history rows that count on one of these threads (digests)
        or, with no thread key, one of these events: what read_sides reads of the sharing review's calls."""
        db = self.db
        db.executemany('INSERT OR IGNORE INTO temp.fold_calls VALUES(?)', ((d,) for d in digests))
        self._needed(events)
        seen = self.ids.get('seen', -1)
        rows = self.walk(
            'SELECT e.thread,e.event_id,n.node FROM temp.fold_events e JOIN temp.fold_found f ON f.seq=e.seq JOIN temp.fold_node n ON n.ident=f.ident '
            'WHERE f.role!=? AND (e.thread IN (SELECT digest FROM temp.fold_calls) OR e.thread IS NULL AND e.event_id IN '
            '(SELECT event_id FROM temp.fold_needed)) ORDER BY e.seq,f.pos', (seen,))
        return [(t, e, self.nodes[n]) for t, e, n in rows]

    def history_rows(self, kept):
        """(node, event id, at, direct) of every history row that counts, for each node in kept (graph_history.publish)."""
        seen, stamps = self.ids.get('seen', -1), {}  # a row's time as text, once for all its nodes
        for node, event_id, at_us, off, direct in self.walk(
                'SELECT n.node,e.event_id,e.at_us,e.off,MAX(f.role!=?) FROM temp.fold_found f JOIN temp.fold_events e ON e.seq=f.seq '
                'JOIN temp.fold_node n ON n.ident=f.ident GROUP BY n.node,f.seq ORDER BY n.node,f.seq', (seen,)):
            if self.nodes[node] in kept:
                stamp = stamps.get((at_us, off))
                if stamp is None:
                    stamp = stamps[at_us, off] = at(at_us, off).isoformat()
                yield self.nodes[node], event_id, stamp, direct

    def walk(self, sql, args=()):
        """A query over the build's tables, its rows as plain tuples: numbers, never anything for the store's row
        factory to open (message_seal.attach)."""
        cursor = self.db.cursor()
        cursor.row_factory = None
        return cursor.execute(sql, args)

    # What chat proof reads of history (machine/graph/chat_proof.py, through Events): each its own query, of the
    # rows it needs only

    def _grouped(self, sql, args, width):
        """(the row's first `width` columns, seq first; its found identities) of a query whose rows end in a found
        identity's ident, name, weight and role, in seq order."""
        w, head, found = self.words, None, []
        for r in self.walk(sql, args):
            if head is not None and r[0] != head[0]:
                yield head, found
                found = []
            head = r[:width]
            found.append((w[r[width]], w[r[width + 1]], r[width + 2], w[r[width + 3]]))
        if head is not None:
            yield head, found

    def chats(self, spaces):
        """(event id, at, headline, identifier, role) of the rows whose first identity is a chat's (spaces), the owner's
        or theirs, in the order read."""
        w = self.words
        for event_id, at_us, off, headline, ident, role in self.walk(
                'SELECT e.event_id,e.at_us,e.off,e.headline,f.ident,f.role FROM temp.fold_found f JOIN temp.fold_events e ON e.seq=f.seq '
                'WHERE f.pos=0 AND f.role IN (?,?) ORDER BY f.seq', (self.ids.get('owner', -1), self.ids.get('them', -1))):
            if w[ident].split(':', 1)[0] in spaces:
                yield event_id, at(at_us, off), w[headline], w[ident], w[role]

    def first_mail(self, identifiers):
        """{identifier: when the first mail it is on was}, of these."""
        numbers = [self.ids[i] for i in identifiers if i in self.ids]
        out = {}
        for begin in range(0, len(numbers), 500):
            chunk = numbers[begin:begin + 500]
            for ident, at_us, off in self.walk(
                    'SELECT f.ident,MIN(e.at_us),e.off FROM temp.fold_found f JOIN temp.fold_events e ON e.seq=f.seq WHERE e.kind=? AND '
                    f"f.ident IN ({','.join('?' * len(chunk))}) GROUP BY f.ident", (self.ids.get('gmail.message', -1), *chunk)):
                out[self.words[ident]] = at(at_us, off)
        return out

    def meetings(self):
        """(event id, m: its created and updated, found) of the calendar rows in no series, in the order read."""
        for (_, event_id, *stamps), found in self._grouped(
                'SELECT e.seq,e.event_id,e.created,e.created_off,e.updated,e.updated_off,f.ident,f.name,f.weight,f.role FROM temp.fold_events e '
                'JOIN temp.fold_found f ON f.seq=e.seq WHERE e.kind=? AND e.recurring=0 ORDER BY e.seq,f.pos', (self.ids.get('calendar.event', -1),), 6):
            m = {k: v for k, v in (('created', stamped(*stamps[:2])), ('updated', stamped(*stamps[2:]))) if v}
            yield event_id, m, found

    def met_before(self, identifier, before):
        """Whether the owner met them on a row before then."""
        return identifier in self.ids and self.walk(
            'SELECT 1 FROM temp.fold_found f JOIN temp.fold_events e ON e.seq=f.seq WHERE f.ident=? AND f.role=? AND e.at_us<? LIMIT 1',
            (self.ids[identifier], self.ids.get('met', -1), instant(before)[0])).fetchone() is not None

    def around(self, start, end):
        """The found identities of each row from start to end, both included."""
        for _, found in self._grouped('SELECT e.seq,f.ident,f.name,f.weight,f.role FROM temp.fold_events e JOIN temp.fold_found f ON f.seq=e.seq '
                                      'WHERE e.at_us BETWEEN ? AND ? ORDER BY e.seq,f.pos', (instant(start)[0], instant(end)[0]), 1):
            yield found


class Direct:
    """strength's direct_people: {event id: [nodes on it in a role but seen]} for the signals, a history row's
    looked up in the fold when asked (a card's evidence can be one)."""

    def __init__(self, signals, fold):
        self.signals, self.fold = signals, fold

    def get(self, event_id, default=None):
        if event_id in self.signals:
            return self.signals[event_id]
        found = self.fold.direct(event_id)
        return default if found is None else found


class Events:
    """A build's events as joins and chat proof read them: its signals ({event id: (kind, at, account, m, found)}),
    then the history rows that count (Fold), each question asked of both."""

    def __init__(self, signals, fold):
        self.signals, self.fold = signals, fold

    def identifiers(self):
        known = {identifier for (_, _, _, _, found) in self.signals.values() for identifier, _, _, _ in found}
        return known | self.fold.identifiers()

    def chats(self, spaces):
        for event_id, (_, at_, _, m, found) in self.signals.items():
            identifier, _, _, role = found[0]
            if role in ('owner', 'them') and identifier.split(':', 1)[0] in spaces:
                yield event_id, at_, m.get('headline'), identifier, role
        yield from self.fold.chats(spaces)

    def first_mail(self, identifiers):
        mail = {}
        for kind, at_, _, _, found in self.signals.values():
            if kind == 'gmail.message':
                for i, *_ in found:
                    if i in identifiers and (i not in mail or at_ < mail[i]):
                        mail[i] = at_
        for i, at_ in self.fold.first_mail(identifiers).items():
            if i not in mail or at_ < mail[i]:
                mail[i] = at_
        return mail

    def meetings(self):
        for event_id, (kind, _, _, m, found) in self.signals.items():
            if kind == 'calendar.event' and not m.get('recurring_event_id'):
                yield event_id, m, found
        yield from self.fold.meetings()

    def met_before(self, identifier, before):
        return any(at_ < before and any(i == identifier and role == 'met' for i, _, _, role in found)
                   for _, at_, _, _, found in self.signals.values()) or self.fold.met_before(identifier, before)

    def around(self, start, end):
        for _, at_, _, _, found in self.signals.values():
            if start <= at_ <= end:
                yield found
        yield from self.fold.around(start, end)
