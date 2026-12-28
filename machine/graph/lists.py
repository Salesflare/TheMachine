"""What a Graph build reads instead of all messages (docs/graph-incremental.md): who is on each message, and their
contact added up in whole numbers, so a message that changes is taken off and put back exactly.

graph_who     a person's or name's number, a keyed mark to find it by, and its text, sealed: the only place with text, and
              nothing of someone deleted for good
graph_message a message the Graph counts: when, its conversation, its Message-ID and its phone chat as marks
graph_on      who is on it: weight in whole units, role and what else that message says of them (the bits below)
graph_days    per person and day, graph_names per person and name, graph_accounts per person and account, graph_talks
              per person and conversation, graph_pairs per two people and day: graph_on added up
graph_own     what the messages tell of the owner's own addresses (own_addresses.Evidence), added up
graph_root    who an identifier was joined into at the last build, and the person it was published as (0: nobody)
graph_due     messages the lists have as they are now and the Graph's rows not yet
graph_says    what else a message says of a person or company: a CRM's name for it, an X handle

What is still to be read, and when: machine/graph/fill.py.
read_identities (machine/graph/identities.py) says who is on a message, for these lists and the full build alike."""
import array
import collections
import datetime as dt
import functools
import hashlib
import json

from machine.graph import core as graph
from machine.graph import follow, identities
from machine.graph.projects import UNNAMED_KINDS
from machine.graph.reading import Reader
from machine.graph.units import PAIR_UNIT, units
from machine.kinds import BROWSING
from machine import own_addresses
from machine.mail_senders import list_unsubscribes
from machine.sources import phone_chats
from machine.store import graph_history

# What is read of a message, in what identities.Rules reads and what that asks (core.py, mail_senders.py, phone_chats.py): raise it when
# that changes, a person's name on a message too, and the lists are made again. Else what was read before stays as it was, and a build
# from the lists differs from one from the messages (tests/test_graph_lists.py Reading). 2: chats nobody named give no name.
VERSION = 2
EPOCH = dt.datetime(1970, 1, 1, tzinfo=dt.timezone.utc)
MICRO = dt.timedelta(microseconds=1)

# graph_on.bits; the SQL has them as numbers, so that all of it is fixed text (bits&1: COUNTS). COUNTS: this person is on the message; without it the row only says what an outcome depends on.
COUNTS, ONCE, FIRST, LIVE, COMING, DATED = 1, 2, 4, 8, 16, 32
WRITTEN, LISTED, LIST_ID, HEADLINE, CALL = 64, 128, 256, 512, 1024
SENDER, WROTE, CHECKED, HIDDEN, GATE, CRM = 2048, 4096, 8192, 16384, 32768, 65536
MAIL, MEETING, ALONE, WORK_LIKE = 1 << 17, 1 << 18, 1 << 19, 1 << 20  # the message's kind: ALONE a meeting in no series
ASKS = 1 << 21  # a phone chat's name before the words, once: a sender only when the Graph knows somebody by it
ROLES = ('owner', 'them', 'met', 'seen', 'about')  # about: a customer someone else answered, in contact but on none of the days read
TOLD = ('sent_by', 'sent', 'owner', 'names', 'called', 'received', 'calendar')  # graph_own.what
SAID = {'list': 1, 'reply_to': 2, 'company': 3}  # why a mail is a mailing (graph_on.why)

TABLES = (
    'CREATE TABLE IF NOT EXISTS graph_who(n INTEGER PRIMARY KEY,mark INTEGER NOT NULL UNIQUE,who)',
    'CREATE TABLE IF NOT EXISTS graph_message(event_id INTEGER PRIMARY KEY,at INTEGER NOT NULL,day INTEGER NOT NULL,pair_day INTEGER NOT NULL,'
    'bits INTEGER NOT NULL,account TEXT,talk INTEGER,exact INTEGER NOT NULL,copy INTEGER,chat INTEGER,own BLOB)',
    'CREATE INDEX IF NOT EXISTS graph_message_copy ON graph_message(copy) WHERE copy IS NOT NULL',
    'CREATE INDEX IF NOT EXISTS graph_message_chat ON graph_message(chat) WHERE chat IS NOT NULL',
    'CREATE INDEX IF NOT EXISTS graph_message_talk ON graph_message(talk)',
    'CREATE INDEX IF NOT EXISTS graph_message_at ON graph_message(at)',
    'CREATE INDEX IF NOT EXISTS graph_message_coming ON graph_message(at) WHERE bits&16',
    'CREATE INDEX IF NOT EXISTS graph_message_asks ON graph_message(event_id) WHERE bits&2097152',
    'CREATE TABLE IF NOT EXISTS graph_on(n INTEGER NOT NULL,at INTEGER NOT NULL,event_id INTEGER NOT NULL,seq INTEGER NOT NULL,units INTEGER NOT NULL,'
    'role INTEGER NOT NULL,name INTEGER,bits INTEGER NOT NULL,why INTEGER NOT NULL,PRIMARY KEY(n,at,event_id,seq)) WITHOUT ROWID',
    'CREATE INDEX IF NOT EXISTS graph_on_event ON graph_on(event_id)',
    'CREATE TABLE IF NOT EXISTS graph_days(n INTEGER NOT NULL,day INTEGER NOT NULL,units INTEGER NOT NULL,live INTEGER NOT NULL,'
    'owner INTEGER NOT NULL,them INTEGER NOT NULL,met INTEGER NOT NULL,seen INTEGER NOT NULL,live_owner INTEGER NOT NULL,live_them INTEGER NOT NULL,'
    'live_met INTEGER NOT NULL,dated INTEGER NOT NULL,signals INTEGER NOT NULL,history INTEGER NOT NULL,PRIMARY KEY(n,day)) WITHOUT ROWID',
    'CREATE TABLE IF NOT EXISTS graph_names_on(n INTEGER NOT NULL,name INTEGER NOT NULL,c INTEGER NOT NULL,PRIMARY KEY(n,name)) WITHOUT ROWID',
    'CREATE TABLE IF NOT EXISTS graph_accounts(n INTEGER NOT NULL,account TEXT NOT NULL,crm INTEGER NOT NULL,c INTEGER NOT NULL,past INTEGER NOT NULL,'
    'PRIMARY KEY(n,account,crm)) WITHOUT ROWID',
    'CREATE TABLE IF NOT EXISTS graph_talks(n INTEGER NOT NULL,talk INTEGER NOT NULL,c INTEGER NOT NULL,PRIMARY KEY(n,talk)) WITHOUT ROWID',
    'CREATE TABLE IF NOT EXISTS graph_flags(n INTEGER PRIMARY KEY,written INTEGER NOT NULL,listed INTEGER NOT NULL,list_id INTEGER NOT NULL,'
    'headline INTEGER NOT NULL,calls INTEGER NOT NULL,signals INTEGER NOT NULL,sender INTEGER NOT NULL)',
    'CREATE TABLE IF NOT EXISTS graph_says(event_id INTEGER NOT NULL,seq INTEGER NOT NULL,what TEXT NOT NULL,key INTEGER NOT NULL,value INTEGER NOT NULL,'
    'at INTEGER NOT NULL,PRIMARY KEY(event_id,seq)) WITHOUT ROWID',
    'CREATE INDEX IF NOT EXISTS graph_says_key ON graph_says(key,what,at,event_id,value)',
    'CREATE TABLE IF NOT EXISTS graph_pairs(a INTEGER NOT NULL,b INTEGER NOT NULL,day INTEGER NOT NULL,steps INTEGER NOT NULL,PRIMARY KEY(a,b,day)) WITHOUT ROWID',
    'CREATE TABLE IF NOT EXISTS graph_own(what INTEGER NOT NULL,address INTEGER NOT NULL,name INTEGER NOT NULL,c INTEGER NOT NULL,'
    'PRIMARY KEY(what,address,name)) WITHOUT ROWID',
    'CREATE INDEX IF NOT EXISTS graph_own_name ON graph_own(what,name)',
    'CREATE TABLE IF NOT EXISTS graph_root(n INTEGER PRIMARY KEY,root INTEGER NOT NULL,node INTEGER NOT NULL)',
    'CREATE TABLE IF NOT EXISTS graph_due(event_id INTEGER PRIMARY KEY)',
    'CREATE TABLE IF NOT EXISTS graph_lists(id INTEGER PRIMARY KEY CHECK(id=1),state TEXT NOT NULL)',
)
OF_MESSAGES = ('graph_message', 'graph_on', 'graph_days', 'graph_names_on', 'graph_accounts', 'graph_talks', 'graph_flags', 'graph_says', 'graph_pairs', 'graph_own', 'graph_root', 'graph_due')
DAYS = ('units', 'live', 'owner', 'them', 'met', 'seen', 'live_owner', 'live_them', 'live_met', 'dated', 'signals', 'history')
FLAGS = ('written', 'listed', 'list_id', 'headline', 'calls', 'signals', 'sender')
FIRST_MAIL = 'SELECT at,event_id FROM graph_on WHERE n=? AND bits&1 AND bits&131072 ORDER BY at LIMIT 1'


def micros(at):
    return (at - EPOCH) // MICRO


def moment(value):
    return EPOCH + value * MICRO


class Who:
    """People and names by their number, and back. Never asked for the number of someone deleted for good."""

    def __init__(self, db):
        self.db, self.sealer, self.numbers, self.texts = db, getattr(db, 'sealer', None), {}, {}
        key = self.sealer.mark_key() if self.sealer else b''
        self.mark = functools.lru_cache(maxsize=50_000)(
            lambda text: int.from_bytes(hashlib.blake2b(text.encode('utf-8', 'surrogatepass'), key=key, digest_size=8).digest(), 'big', signed=True))

    def number(self, text, make=True):
        found = self.numbers.get(text)
        if found is None:
            mark = self.mark(text)
            row = self.db.execute('SELECT n FROM graph_who WHERE mark=?', (mark,)).fetchone()
            if row is None and not make:
                return None
            found = row[0] if row else self.db.execute('INSERT INTO graph_who(mark,who) VALUES(?,?)', (mark, self.sealer.seal(text) if self.sealer else text)).lastrowid
            self.numbers[text], self.texts[found] = found, text
        return found

    def text(self, n):
        if n not in self.texts:
            self.read((n,))
        return self.texts.get(n)

    def read(self, numbers):
        """Several at once, for text."""
        plain = self.db.cursor()
        plain.row_factory = None  # opened here
        for chunk in chunks([n for n in numbers if n not in self.texts]):
            for n, who in plain.execute('SELECT n,who FROM graph_who WHERE who IS NOT NULL AND n IN (SELECT value FROM json_each(?))', (json.dumps(chunk),)):
                text = self.sealer.open(who) if self.sealer else who
                if text is not None:
                    self.texts[n], self.numbers[text] = text, n


def chunks(values, size=5000):
    values = list(values)
    return (values[i:i + size] for i in range(0, len(values), size))


class Lists:
    """The lists on one connection, for one build: owner and rules as that build reads them (identities.Rules)."""

    def __init__(self, db, owner, rules, config, current):
        self.db, self.owner, self.rules, self.current = db, owner, rules, current
        self.tz, self.who, self.reader = graph.owner_tz(config), Who(db), Reader(db)
        self.now = micros(current)
        self.horizon = (current - dt.timedelta(days=graph.HORIZON_DAYS)).isoformat()
        self.since = max(graph_history.since(db) or '9999', self.horizon)
        self.apps = phone_chats.apps(config)
        self.evidence, self.roots = own_addresses.Evidence(config), dict(db.execute('SELECT n,root FROM graph_root').fetchall())

    def __contains__(self, address):
        """Whether the owner wrote to an address (Rules.on's wrote_to)."""
        n = self.who.number('email:' + address, make=False)
        return n is not None and bool((self.wrote.get(n) if n in self.wrote else self._written(n)))

    def _written(self, n):
        row = self.db.execute('SELECT written FROM graph_flags WHERE n=?', (n,)).fetchone()
        self.wrote[n] = row[0] if row else 0
        return self.wrote[n]

    # From the messages

    def read(self, ids):
        """[(id, account, kind, at, metadata, live)] of these messages, those the Graph counts."""
        out = []
        for chunk in chunks(ids):
            cursor = self.db.cursor()
            cursor.row_factory = None
            for event_id, account_id, kind, at, text, history, title, body in cursor.execute(
                    "SELECT id,account_id,kind,occurred_at,metadata,history,CASE WHEN kind='android.notification' THEN title END,"  # phone_chats.KIND
                    "CASE WHEN kind='android.notification' THEN body END FROM events "
                    'WHERE id IN (SELECT value FROM json_each(?)) AND deleted=0 '
                    'AND occurred_at>=CASE WHEN history=1 THEN ? ELSE ? END', (json.dumps(chunk), self.since, self.horizon)):
                if (history or kind not in BROWSING) and (m := self.reader.opened(text)) is not None:
                    if title and not history and m.get('package_name') in self.apps:
                        m = phone_chats.read(kind, m, *self.reader.text(title, body))
                    out.append((event_id, account_id, kind, graph.parse_time(at), self.reader.small(kind, m), not history))
        return out

    def chat(self, m):
        c = m.get(phone_chats.KEY)
        return c and self.who.mark(f"chat:{c['app']}:{phone_chats.fold(c['chat'])}")

    def chats(self, batch, messages):
        """The rest of the phone chats a message in this batch is in or was in, added to both: who wrote one depends on the
        whole chat (phone_chats.settle)."""
        marks, seen = {mark for m in messages if (mark := self.chat(m[4]))}, set()
        marks |= {r[0] for c in chunks(batch) for r in self.db.execute(
            'SELECT chat FROM graph_message WHERE chat IS NOT NULL AND event_id IN (SELECT value FROM json_each(?))', (json.dumps(c),))}
        while marks - seen:  # one of them may have moved on to another chat
            more = {r[0] for c in chunks(marks - seen) for r in self.db.execute(
                'SELECT event_id FROM graph_message WHERE chat IN (SELECT value FROM json_each(?))', (json.dumps(c),))} - batch
            seen |= marks
            batch |= more
            messages += (found := self.read(more))
            marks |= {mark for m in found if (mark := self.chat(m[4]))}
        found = [(m[0], m[4][phone_chats.KEY]) for m in messages if phone_chats.KEY in m[4]]
        times = collections.Counter((c['app'], phone_chats.fold(c['chat']), phone_chats.fold(c['maybe'])) for _, c in found if c.get('maybe'))
        self.asks = {e for e, c in found if c.get('maybe') and times[c['app'], phone_chats.fold(c['chat']), phone_chats.fold(c['maybe'])] == 1}
        phone_chats.settle([c for _, c in found], lambda names: graph._known_names(self.db, names))

    def rows(self, message, copy, unsubscribes):
        """A message's own row and its graph_on rows, before numbers: [(identifier, units, role, name, bits, why)], and what
        else it says: [(what, key, value)]."""
        event_id, account_id, kind, at, m, live = message
        base = (LIVE if live else 0) | (COMING if at > self.current else DATED if kind not in graph.UNDATED else 0) \
            | (CRM if kind.startswith(graph.graph_joins.CRM_KINDS) else 0) | (MAIL if kind == 'gmail.message' else 0) \
            | (MEETING if kind == 'calendar.event' else 0) | (WORK_LIKE if kind in UNNAMED_KINDS else 0) \
            | (ALONE if kind == 'calendar.event' and not m.get('recurring_event_id') else 0) | (ASKS if event_id in self.asks else 0)
        key, exact = graph.thread_key(kind, m)
        own = (micros(at), at.astimezone(self.tz).date().toordinal(), at.date().toordinal(), base, account_id, self.who.mark(key or f'ev:{event_id}'),
               int(bool(key and exact)), self.who.mark(m['message-id']) if kind == 'gmail.message' and m.get('message-id') else None,
               self.chat(m), self.told(account_id, kind, m) if live else None)
        out, gone = [], self.rules.gone  # someone deleted for good is nowhere in the lists, not as a mark either
        if event_id not in unsubscribes:
            out += [('email:' + a, 0, 3, None, WRITTEN, 0) for a in dict.fromkeys(identities.sent_to(kind, m, self.owner) or ()) if not gone('email:' + a)]
        said = [] if copy else [s for s in self.rules.says(kind, m) if not gone(s[1])]
        if copy or event_id in unsubscribes:
            return own, out, said
        found, why, facts = self.rules.on(event_id, kind, m, self)
        sender = facts.get('sender') if not gone(facts.get('sender') or '') else None  # an incoming mail's From: what counts of it depends on whether the owner wrote to them
        if sender:
            out.append((sender, units(found[0][2]) if why else 0, 3, found[0][1] if why else None,
                        GATE | (LISTED if facts.get('listed') else 0) | (HIDDEN if why else 0), SAID.get(why, 0)))
        if why:
            found = found[1:]
        listed = graph.graph_joins.list_address(m)
        extra = (HEADLINE if facts.get('headline') else 0) | (CALL if kind == 'android.call' else 0)
        met = set()
        for i, (identifier, name, weight, role) in enumerate(found):
            bits = COUNTS | base | extra | (FIRST if i == 0 else 0) | (0 if identifier in met else ONCE)
            met.add(identifier)
            if listed and identifier.startswith('email:') and identifier[6:].replace('@', '.') == listed:
                bits |= LIST_ID
            if i == 0 and kind == 'gmail.message' and role in ('them', 'seen'):
                bits |= SENDER if live and identifier.startswith('email:') else 0
                if at <= self.current and facts.get('from') == identifier:
                    bits |= WROTE | (CHECKED if m.get(identities.verified_sender.KEY) is True else 0)
            out.append((identifier, units(weight), ROLES.index(role), str(name) if name else None, bits, 0))
            if identifier.startswith('x:') and m.get('screen_name') and not m.get('from_me'):
                said.append(('x', identifier, str(m['screen_name'])))
        return own, out, said

    def told(self, account_id, kind, m):
        told = array.array('i')
        for what, address, name in self.evidence.of(account_id, kind, m):
            if self.rules.gone('email:' + address) or name and '@' in name and self.rules.gone('email:' + name):  # 'received' has who sent it as the name
                continue
            told.extend((TOLD.index(what), self.who.number('email:' + address), self.who.number('name:' + name) if name else 0))
        return told.tobytes() or None

    # Into the lists

    def apply(self, ids):
        """These messages as they are now, in place of what the lists have of them. Returns {person's number} on any of
        them, before or after, and every message read again (one that decides how others count brings those along)."""
        self.wrote, self.said_of = {}, set()
        todo, done, people, pairs, more = set(ids), set(), set(), collections.Counter(), [0, 0]
        counted = still_counted(state(self.db))
        while todo:
            batch, todo = todo, set()
            messages = self.read(batch)
            self.chats(batch, messages)
            done |= batch
            unsubscribes = list_unsubscribes(self.db, [m[:5] for m in messages], self.owner)
            copies, again = self.copies(batch, messages)
            todo |= again - done
            new = {m[0]: self.rows(m, m[0] in copies, unsubscribes) for m in messages}
            before, count = {}, self.counts(batch) if counted else (0, 0)
            self.pairs(batch, self.root, -1, pairs)
            changed = self.replace(batch, new, before)
            self.pairs(batch, self.root, 1, pairs)
            people |= changed
            if counted:
                more = [now - was + m for now, was, m in zip(self.counts(batch), count, more)]
            for n, had in before.items():  # the owner wrote to them for the first time, or no longer: their own mail counts another way
                if bool(had) != bool(self._written_now(n)):
                    self.wrote.pop(n, None)
                    todo |= {r[0] for r in self.db.execute('SELECT event_id FROM graph_on WHERE n=? AND bits&32768', (n,))}
        self.add_pairs(pairs)
        self.db.executemany('INSERT OR IGNORE INTO graph_due(event_id) VALUES(?)', [(i,) for i in done])
        had = state(self.db)
        read = had.get('read', 0) + 1  # a build that computes meanwhile starts again (gather.Gathered.stale)
        set_state(self.db, {**had, 'read': read, **({'counted': [*(n + m for n, m in zip(counted, more)), read]} if counted else {})})
        follow.concern(self.db, people | self.said_of)
        return people, done

    def counts(self, ids):
        """[signals, history rows that count] among these messages."""
        out = [0, 0]
        for chunk in chunks(ids):
            for i, n in enumerate(self.db.execute(
                    'SELECT total(m.bits&8!=0),total(m.bits&8=0 AND EXISTS(SELECT 1 FROM graph_on o WHERE o.event_id=m.event_id AND o.bits&1)) '
                    'FROM graph_message m WHERE m.event_id IN (SELECT value FROM json_each(?))', (json.dumps(chunk),)).fetchone()):
                out[i] += int(n)
        return out

    def published(self, roots, had, pairs):
        """What the next build starts from: {number: (its person's first number, the node it is published as)} in place of
        had, and the pairs of who became somebody else's."""
        self.db.executemany('INSERT OR REPLACE INTO graph_root(n,root,node) VALUES(?,?,?)', [(n, *v) for n, v in roots.items() if had.get(n) != v])
        self.db.executemany('DELETE FROM graph_root WHERE n=?', [(n,) for n in had if n not in roots])
        self.add_pairs(pairs)
        self.db.execute('DELETE FROM graph_due')

    def root(self, n):
        return self.roots.get(n, n)

    def _written_now(self, n):
        row = self.db.execute('SELECT written FROM graph_flags WHERE n=?', (n,)).fetchone()
        return row[0] if row else 0

    def copies(self, batch, messages):
        """(messages that are a copy of one that counts already, others whose turn it is or no longer is): of one mail in
        two mailboxes the first counts, a signal before history (read_identities)."""
        mine = {m[0]: (self.who.mark(m[4]['message-id']), (not m[5], micros(m[3]), m[0])) for m in messages
                if m[2] == 'gmail.message' and m[4].get('message-id')}
        marks = {mark for mark, _ in mine.values()}
        marks |= {r[0] for c in chunks(batch) for r in self.db.execute(
            'SELECT copy FROM graph_message WHERE copy IS NOT NULL AND event_id IN (SELECT value FROM json_each(?))', (json.dumps(c),))}
        groups, first = collections.defaultdict(list), {}
        for c in chunks(marks):
            for event_id, copy, at, bits in self.db.execute(
                    'SELECT event_id,copy,at,bits FROM graph_message WHERE copy IN (SELECT value FROM json_each(?))', (json.dumps(c),)):
                rank = (not bits & LIVE, at, event_id)
                first[copy] = min(first.get(copy, rank), rank)
                if event_id not in batch:
                    groups[copy].append(rank)
        for mark, rank in mine.values():
            groups[mark].append(rank)
        copies, again = set(), set()
        for mark, ranks in groups.items():
            best = min(ranks)
            copies |= {r[2] for r in ranks if r != best}
            if first.get(mark) != best:
                again |= {r[2] for r in (best, first.get(mark, best)) if r[2] not in batch}
        return copies, again

    def replace(self, batch, new, before):
        """Take these messages' rows off, put their new ones on. Fills before with who the owner wrote to until now."""
        db, change = self.db, collections.defaultdict(collections.Counter)
        gone = []
        for c in chunks(batch):
            gone += db.execute('SELECT o.event_id,o.seq,o.n,o.units,o.role,o.name,o.bits,m.day,m.account,m.talk,o.at,o.why FROM graph_on o JOIN graph_message m '
                               'ON m.event_id=o.event_id WHERE o.event_id IN (SELECT value FROM json_each(?))', (json.dumps(c),)).fetchall()
        had, have, own = {}, {}, []
        for r in gone:
            had[(r[0], r[1])] = tuple(r)[2:]
        for event_id, (row, on, _) in new.items():
            own.append((event_id, *row))
            for seq, (identifier, unit, role, name, bits, why) in enumerate(on):
                have[(event_id, seq)] = (self.who.number(identifier), unit, role, self.who.number('name:' + name) if name else None, bits,
                                         row[1], row[4], row[5], row[0], why)
        off = {k: v for k, v in had.items() if have.get(k) != v}
        on = {k: v for k, v in have.items() if had.get(k) != v}
        for rows, sign in ((off, -1), (on, 1)):
            for row in rows.values():
                self.count(change, row, sign)
        for n in {k for k, v in change['flags'].items() if k[1] == 'written' and v}:
            before[n[0]] = self._written_now(n[0])
        db.executemany('DELETE FROM graph_on WHERE n=? AND at=? AND event_id=? AND seq=?', [(v[0], v[8], k[0], k[1]) for k, v in off.items()])
        db.executemany('INSERT INTO graph_on(n,at,event_id,seq,units,role,name,bits,why) VALUES(?,?,?,?,?,?,?,?,?)',
                       [(v[0], v[8], k[0], k[1], v[1], v[2], v[3], v[4], v[9]) for k, v in on.items()])
        told = [(r[0], -1) for c in chunks(batch) for r in db.execute(
            'SELECT own FROM graph_message WHERE own IS NOT NULL AND event_id IN (SELECT value FROM json_each(?))', (json.dumps(c),))]
        for blob, sign in (*told, *((row[-1], 1) for row in own if row[-1])):
            numbers = array.array('i')
            numbers.frombytes(blob)
            for i in range(0, len(numbers), 3):
                change['own'][tuple(numbers[i:i + 3])] += sign
        db.executemany('DELETE FROM graph_message WHERE event_id=?', [(i,) for i in batch if i not in new])
        db.executemany('INSERT OR REPLACE INTO graph_message(event_id,at,day,pair_day,bits,account,talk,exact,copy,chat,own) VALUES(?,?,?,?,?,?,?,?,?,?,?)', own)
        gone = [tuple(r) for c in chunks(batch) for r in db.execute('SELECT event_id,key FROM graph_says WHERE event_id IN (SELECT value FROM json_each(?))', (json.dumps(c),))]
        self.said_of |= {key for _, key in gone} | {self.who.number(key) for _, _, says in new.values() for _, key, _ in says}
        gone = {e for e, _ in gone}
        db.executemany('DELETE FROM graph_says WHERE event_id=?', [(i,) for i in gone])
        db.executemany('INSERT INTO graph_says(event_id,seq,what,key,value,at) VALUES(?,?,?,?,?,?)',
                       [(event_id, seq, what, self.who.number(key), self.who.number('name:' + value), row[0])
                        for event_id, (row, _, says) in new.items() for seq, (what, key, value) in enumerate(says)])
        self.add_up(change)
        return {v[0] for rows in (had, have) for v in rows.values()}

    @staticmethod
    def count(change, row, sign):
        n, unit, role, name, bits, day, account, talk, _, _ = row
        flags = change['flags']
        for bit, flag in ((WRITTEN, 'written'), (LISTED, 'listed'), (LIST_ID, 'list_id'), (HEADLINE, 'headline'), (SENDER, 'sender')):
            if bits & bit:
                flags[(n, flag)] += sign
        if not bits & COUNTS:
            return
        flags[(n, 'calls' if bits & CALL else 'signals')] += sign
        if name is not None:
            change['names'][(n, name)] += sign
        change['accounts'][(n, account or '', int(bool(bits & CRM)))] += sign
        if role != 3:
            change['talks'][(n, talk)] += sign
        if bits & COMING:
            return
        days, live = change['days'], bits & LIVE
        change['past'][(n, account or '', int(bool(bits & CRM)))] += sign
        days[(n, day, 'units')] += sign * unit
        if role != 4:
            days[(n, day, ROLES[role])] += sign
        if live:
            days[(n, day, 'live')] += sign * unit
            if role < 3:
                days[(n, day, 'live_' + ROLES[role])] += sign
        if bits & DATED:
            days[(n, day, 'dated')] += sign
        if bits & ONCE:
            days[(n, day, 'signals' if live else 'history')] += sign

    def add_up(self, change):
        """What came on and went off, added to the totals; a total nothing is left of goes."""
        db = self.db
        rows = collections.defaultdict(lambda: [0] * len(DAYS))
        for (n, day, column), by in change['days'].items():
            rows[(n, day)][DAYS.index(column)] += by
        _add(db, 'graph_days', rows)
        rows = collections.defaultdict(lambda: [0] * len(FLAGS))
        for (n, flag), by in change['flags'].items():
            rows[(n,)][FLAGS.index(flag)] += by
        _add(db, 'graph_flags', rows)
        _add(db, 'graph_names_on', {k: [v] for k, v in change['names'].items()})
        _add(db, 'graph_own', {k: [v] for k, v in change['own'].items()})
        _add(db, 'graph_talks', {k: [v] for k, v in change['talks'].items()})
        _add(db, 'graph_accounts',
             {k: [change['accounts'][k], change['past'][k]] for k in {*change['accounts'], *change['past']}})

    def added_up(self, n):
        """(the totals kept of n, the same added up now from the messages they are on), each {table: its rows}."""
        db, change = self.db, collections.defaultdict(collections.Counter)
        ids, pairs = set(), collections.Counter()
        for r in db.execute('SELECT o.n,o.units,o.role,o.name,o.bits,m.day,m.account,m.talk,o.at,o.why,o.event_id FROM graph_on o '
                            'JOIN graph_message m ON m.event_id=o.event_id WHERE o.n=?', (n,)):
            self.count(change, tuple(r)[:10], 1)
            ids.add(r[10])
        ids |= {r[0] for r in db.execute('SELECT o.event_id FROM graph_root g JOIN graph_on o ON o.n=g.n WHERE g.root=?', (n,))}
        self.pairs(ids, self.root, 1, pairs)
        days, flags = collections.defaultdict(lambda: [0] * len(DAYS)), [0] * len(FLAGS)
        for (_, day, column), c in change['days'].items():
            days[day][DAYS.index(column)] = c
        for (_, flag), c in change['flags'].items():
            flags[FLAGS.index(flag)] = c
        now = {'graph_days': {(n, day, *v) for day, v in days.items() if any(v)}, 'graph_flags': {(n, *flags)} if any(flags) else set(),
               'graph_names_on': {(*k, c) for k, c in change['names'].items()}, 'graph_talks': {(*k, c) for k, c in change['talks'].items()},
               'graph_accounts': {(*k, c, change['past'][k]) for k, c in change['accounts'].items()},
               'graph_pairs': {(*k, c) for k, c in pairs.items() if k[0] == n}}
        kept = {table: {tuple(r) for r in db.execute(OF_ONE[table], (n,))} for table in now}
        return kept, now

    def pairs(self, ids, node, sign, change):
        """Two people on one message, per day: change[(a, b, day)] += sign * steps, for these messages with everyone's
        node ({person's number: the number they go by}, or themselves)."""
        for chunk in chunks(ids):
            on = collections.defaultdict(set)
            days = {}
            for event_id, n, day in self.db.execute(
                    'SELECT o.event_id,o.n,m.pair_day FROM graph_on o JOIN graph_message m ON m.event_id=o.event_id '
                    'WHERE o.event_id IN (SELECT value FROM json_each(?)) AND o.bits&1 AND NOT o.bits&16', (json.dumps(chunk),)):
                on[event_id].add(node(n))
                days[event_id] = day
            for event_id, people in on.items():
                if 2 <= len(people) <= 8:
                    step, people = units(0.2 / (len(people) - 1), PAIR_UNIT), sorted(people)
                    for i, a in enumerate(people):
                        for b in people[i + 1:]:
                            change[(a, b, days[event_id])] += sign * step

    def add_pairs(self, change):
        _add(self.db, 'graph_pairs', {k: [v] for k, v in change.items()})


def still_counted(state):
    """counted, as the lists' state has it, None when it has none or a release that keeps none read messages since: which
    one was last read is in it."""
    had = state.get('counted')
    return tuple(had[:2]) if had and had[2:] == [state.get('read')] else None


def counted(db):
    """(signals, history rows that count), over all of them."""
    return tuple(map(int, db.execute('SELECT total(bits&8!=0),total(bits&8=0 AND event_id IN (SELECT event_id FROM graph_on WHERE bits&1)) FROM graph_message').fetchone()))


def own_evidence(db, config, who):
    """own_addresses.evidence, from the lists: names only for the addresses that may be the owner's."""
    text = lambda n: who.text(n)
    plain = db.cursor()
    plain.row_factory = None  # numbers only
    rows = lambda what: plain.execute('SELECT address,name FROM graph_own WHERE what=?', (TOLD.index(what),)).fetchall()
    told = [(what, a, n) for what in ('sent_by', 'sent', 'owner', 'calendar') for a, n in rows(what)]
    who.read({x for _, *pair in told for x in pair if x})
    named = lambda found: [(what, text(a)[6:], text(n).removeprefix('name:') if n else None) for what, a, n in found
                           if text(a) and (not n or text(n))]  # not who was deleted for good, until their messages are read again
    owner = own_addresses.gathered(config, named(told))['owner_names']
    asked = {a for name in owner if (n := who.number('name:' + name, make=False))
             for (a,) in db.execute('SELECT address FROM graph_own WHERE what=? AND name=?', (TOLD.index('called'), n))}
    asked |= {a for _, a, _ in told} | {n for e in own_addresses.candidates(db, config) if (n := who.number('email:' + e, make=False))}
    told += [(what, a, n) for what in ('names', 'called', 'received') for one in asked
             for a, n in plain.execute('SELECT address,name FROM graph_own WHERE what=? AND address=?', (TOLD.index(what), one)).fetchall()]
    who.read({x for _, *pair in told for x in pair if x})
    return own_addresses.gathered(config, named(told))


OF_ONE = {  # a person's totals
    'graph_days': 'SELECT * FROM graph_days WHERE n=?', 'graph_flags': 'SELECT * FROM graph_flags WHERE n=?',
    'graph_names_on': 'SELECT * FROM graph_names_on WHERE n=?', 'graph_talks': 'SELECT * FROM graph_talks WHERE n=?',
    'graph_accounts': 'SELECT * FROM graph_accounts WHERE n=?', 'graph_pairs': 'SELECT * FROM graph_pairs WHERE a=?'}
ADD = {  # (what comes on or goes off a total, a total nothing is left of)
    'graph_days': ('INSERT INTO graph_days(n,day,units,live,owner,them,met,seen,live_owner,live_them,live_met,dated,signals,history) '
                   'VALUES(?,?,?,?,?,?,?,?,?,?,?,?,?,?) ON CONFLICT(n,day) DO UPDATE SET units=units+excluded.units,live=live+excluded.live,'
                   'owner=owner+excluded.owner,them=them+excluded.them,met=met+excluded.met,seen=seen+excluded.seen,'
                   'live_owner=live_owner+excluded.live_owner,live_them=live_them+excluded.live_them,live_met=live_met+excluded.live_met,'
                   'dated=dated+excluded.dated,signals=signals+excluded.signals,history=history+excluded.history',
                   'DELETE FROM graph_days WHERE n=? AND day=? AND units=0 AND live=0 AND owner=0 AND them=0 AND met=0 AND seen=0 '
                   'AND live_owner=0 AND live_them=0 AND live_met=0 AND dated=0 AND signals=0 AND history=0'),
    'graph_flags': ('INSERT INTO graph_flags(n,written,listed,list_id,headline,calls,signals,sender) VALUES(?,?,?,?,?,?,?,?) ON CONFLICT(n) DO UPDATE SET '
                    'written=written+excluded.written,listed=listed+excluded.listed,list_id=list_id+excluded.list_id,headline=headline+excluded.headline,'
                    'calls=calls+excluded.calls,signals=signals+excluded.signals,sender=sender+excluded.sender',
                    'DELETE FROM graph_flags WHERE n=? AND written=0 AND listed=0 AND list_id=0 AND headline=0 AND calls=0 AND signals=0 AND sender=0'),
    'graph_names_on': ('INSERT INTO graph_names_on(n,name,c) VALUES(?,?,?) ON CONFLICT(n,name) DO UPDATE SET c=c+excluded.c',
                       'DELETE FROM graph_names_on WHERE n=? AND name=? AND c=0'),
    'graph_own': ('INSERT INTO graph_own(what,address,name,c) VALUES(?,?,?,?) ON CONFLICT(what,address,name) DO UPDATE SET c=c+excluded.c',
                  'DELETE FROM graph_own WHERE what=? AND address=? AND name=? AND c=0'),
    'graph_talks': ('INSERT INTO graph_talks(n,talk,c) VALUES(?,?,?) ON CONFLICT(n,talk) DO UPDATE SET c=c+excluded.c',
                    'DELETE FROM graph_talks WHERE n=? AND talk=? AND c=0'),
    'graph_accounts': ('INSERT INTO graph_accounts(n,account,crm,c,past) VALUES(?,?,?,?,?) ON CONFLICT(n,account,crm) DO UPDATE SET c=c+excluded.c,past=past+excluded.past',
                       'DELETE FROM graph_accounts WHERE n=? AND account=? AND crm=? AND c=0 AND past=0'),
    'graph_pairs': ('INSERT INTO graph_pairs(a,b,day,steps) VALUES(?,?,?,?) ON CONFLICT(a,b,day) DO UPDATE SET steps=steps+excluded.steps',
                    'DELETE FROM graph_pairs WHERE a=? AND b=? AND day=? AND steps=0'),
}


def _add(db, table, rows):
    """rows: {key: [what to add to each column]}."""
    rows = {k: v for k, v in rows.items() if any(v)}
    if not rows:
        return
    add, nothing_left = ADD[table]
    db.executemany(add, [(*k, *v) for k, v in rows.items()])
    db.executemany(nothing_left, [k for k, v in rows.items() if min(v) < 0])


def ensure(db):
    """The tables, and the triggers that say which messages changed (once events exists)."""
    for sql in TABLES:
        db.execute(sql)


def state(db):
    row = db.execute('SELECT state FROM graph_lists WHERE id=1').fetchone() if graph._table(db, 'graph_lists') else None
    return json.loads(row[0]) if row else {}


def set_state(db, value):
    db.execute('INSERT OR REPLACE INTO graph_lists(id,state) VALUES(1,?)', (json.dumps(value, sort_keys=True),))


def forget_state(db):
    """As lists that were never filled, for who asks; their rows are still there."""
    db.execute('DELETE FROM graph_lists')


def empty(db):
    """Nothing of any message left: they are made again from the messages."""
    if graph._table(db, 'graph_lists'):  # the last one ensure makes
        for sql in ('DELETE FROM graph_message', 'DELETE FROM graph_on', 'DELETE FROM graph_days', 'DELETE FROM graph_names_on', 'DELETE FROM graph_accounts',
                    'DELETE FROM graph_talks', 'DELETE FROM graph_flags', 'DELETE FROM graph_says', 'DELETE FROM graph_pairs', 'DELETE FROM graph_own',
                    'DELETE FROM graph_root', 'DELETE FROM graph_due', 'DELETE FROM graph_who', 'DELETE FROM graph_lists'):
            db.execute(sql)


EMPTY_SOME = (  # the same, so many rows at a time
    'DELETE FROM graph_message WHERE event_id IN (SELECT event_id FROM graph_message LIMIT ?)',
    'DELETE FROM graph_on WHERE (n,at,event_id,seq) IN (SELECT n,at,event_id,seq FROM graph_on LIMIT ?)',
    'DELETE FROM graph_days WHERE (n,day) IN (SELECT n,day FROM graph_days LIMIT ?)',
    'DELETE FROM graph_names_on WHERE (n,name) IN (SELECT n,name FROM graph_names_on LIMIT ?)',
    'DELETE FROM graph_accounts WHERE (n,account,crm) IN (SELECT n,account,crm FROM graph_accounts LIMIT ?)',
    'DELETE FROM graph_talks WHERE (n,talk) IN (SELECT n,talk FROM graph_talks LIMIT ?)',
    'DELETE FROM graph_flags WHERE n IN (SELECT n FROM graph_flags LIMIT ?)',
    'DELETE FROM graph_says WHERE (event_id,seq) IN (SELECT event_id,seq FROM graph_says LIMIT ?)',
    'DELETE FROM graph_pairs WHERE (a,b,day) IN (SELECT a,b,day FROM graph_pairs LIMIT ?)',
    'DELETE FROM graph_own WHERE (what,address,name) IN (SELECT what,address,name FROM graph_own LIMIT ?)',
    'DELETE FROM graph_root WHERE n IN (SELECT n FROM graph_root LIMIT ?)',
    'DELETE FROM graph_due WHERE event_id IN (SELECT event_id FROM graph_due LIMIT ?)',
    'DELETE FROM graph_who WHERE n IN (SELECT n FROM graph_who LIMIT ?)',
)


def empty_some(db, rows):
    """So many rows out. True when none are left."""
    for sql in EMPTY_SOME:
        rows -= db.execute(sql, (rows,)).rowcount
        if rows <= 0:
            return False
    return True


def unrooted(db, nodes):
    """These people of the Graph are somebody else from now on, whoever that is: the next build finds all their messages changed."""
    db.executemany('UPDATE graph_root SET node=-1 WHERE node=?', [(n,) for n in nodes])
