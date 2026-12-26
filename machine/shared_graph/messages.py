"""Which threads are only automated mail, and which have someone kept private on them (private.py: Kept._read), of every
message of a Fleet's accounts: opening them all took most of the time What's shared and each half hour's publish took.

Kept in memory, never on disk: per stretch of STRETCH message ids a digest of those messages as stored, a hash of each
mail thread among them (with whether it is only automated mail there), and the few threads with someone private. At each
question every message's stored text is compared, and only a stretch where anything is different is opened: a message in,
out, edited, moved to another account, or now linked to someone private. A digest is always of the very text that was
read, so an answer can't be older than its messages. Everything else the answer depends on (who is private, the accounts,
whose side is the owner's, the rules' own code) is in the key: with any of it different, every message is opened.

At most MOST_KEPT bytes are kept, whatever the size of the mailbox (a million messages or so): for a larger one nothing
is, and every message is opened at each question, as it was for all.

The publish's own process (apart.py) gets what is kept and hands back what it found."""
import array
import bisect
import hashlib
import json
import threading
from pathlib import Path

from machine import message_seal

STRETCH, PARTS = 32, 8
MOST_KEPT = 4_000_000  # bytes, for all Work Fleets together
_KEPT, _LOCK = {}, threading.Lock()  # {accounts: _Read}


def _digest(*values):
    return hashlib.blake2b(repr(values).encode('utf-8', 'surrogatepass'), digest_size=16).digest()


# The code that decides, as this process loaded it: an update puts new files under a running app, whose next publish
# process is then the new version. What the old rules found is nothing to go by there. Every file a question runs through
# (tests/test_shared_graph_messages.py follows one).
ROOT = Path(__file__).resolve().parents[2]
RULE_FILES = ('machine/shared_graph/messages.py', 'machine/shared_graph/private.py', 'machine/shared_graph/core.py', 'machine/shared_graph/kept.py',
              'machine/graph/core.py', 'machine/graph_lookups.py', 'machine/slack_names.py', 'machine/mail_senders.py', 'machine/kinds.py',
              'machine/forgotten_people.py', 'machine/people_names.py', 'machine/timing.py', 'machine/message_seal.py')
RULES = _digest(*((ROOT / name).read_bytes() for name in RULE_FILES))


def thread_mark(thread):
    """A thread as 63 bits, with the lowest one free for whether somebody wrote in it."""
    return int.from_bytes(hashlib.blake2b(thread.encode('utf-8', 'surrogatepass'), digest_size=8).digest(), 'big') & ~1


def _stored(rows):
    """A digest of [(id, kind, metadata as stored, linked)]."""
    said = hashlib.blake2b(digest_size=16)
    for event, kind, metadata, linked in rows:
        text = (metadata or '').encode('utf-8', 'surrogatepass') if type(metadata) is not bytes else metadata
        said.update(b'%d %s %d %d %d ' % (event, kind.encode(), linked, metadata is None, len(text)))
        said.update(text)
    return said.digest()


class Threads:
    """A set of threads, by their marks: asked, never listed."""

    def __init__(self, marks):
        self.marks = marks

    def __contains__(self, thread):
        mark = thread_mark(thread)
        at = bisect.bisect_left(self.marks, mark)
        return at < len(self.marks) and self.marks[at] == mark

    def __and__(self, threads):
        return {t for t in threads if t in self}

    __rand__ = __and__


class _Read:
    """What one pass over the messages found, by stretch in the order of the ids: its number, its digest, where its
    marks end in marks (thread_mark, plus 1 when somebody wrote in it), and private {number: (by address, by an item's
    people, by link)}. over: there was too much to keep, so only the answer is: the threads somebody wrote in, and the
    other ones."""

    def __init__(self, key, over=False):
        self.key, self.numbers, self.digests, self.ends = key, array.array('Q'), bytearray(), array.array('I')
        self.marks, self.private, self.units_kept = array.array('Q'), {}, 0
        self.over, self.wrote, self.others = over, set(), set()

    def size(self):
        return 8 * len(self.marks) + 28 * len(self.numbers) + 150 * self.units_kept

    def add(self, number, digest, marks, private):
        if private:
            self.private[number] = private
            self.units_kept += sum(map(len, private))
        if self.over:
            self._answer(marks)
            return
        self.numbers.append(number)
        self.digests += digest
        self.marks.extend(marks)
        self.ends.append(len(self.marks))
        if self.size() > MOST_KEPT:
            self.over, marks = True, self.marks
            self.numbers, self.digests, self.ends, self.marks = array.array('Q'), bytearray(), array.array('I'), array.array('Q')
            self._answer(marks)

    def _answer(self, marks):
        for mark in marks:
            if mark & 1:
                self.wrote.add(mark - 1)
                self.others.discard(mark - 1)
            elif mark not in self.wrote:
                self.others.add(mark)

    def stretch(self, at):
        return self.marks[self.ends[at - 1] if at else 0:self.ends[at]]

    def automated(self):
        """The marks of the threads nobody wrote in, in order."""
        if self.over:
            return array.array('Q', sorted(self.others))
        found = array.array('Q')
        for part in range(PARTS):  # an eighth of the threads at a time: all of them as Python sets took some 15 MB more
            these = {m for m in self.marks if (m >> 1) % PARTS == part}
            found.extend(m for m in these if not m & 1 and m + 1 not in these)
        return array.array('Q', sorted(found))

    def units(self):
        """New sets each time: a scope may change its own."""
        return tuple(set().union(*(p[i] for p in self.private.values())) for i in range(3))

    def kept(self):
        """This, to go by at the next question: of one that is too large, only that it is."""
        return _Read(self.key, True) if self.over else self

    def plain(self):
        """As plain values, for the pipe to another process (machine/apart.py)."""
        return {'key': self.key, 'over': self.over, 'digests': bytes(self.digests), 'private': self.private, 'units': self.units_kept,
                **{name: getattr(self, name).tobytes() for name in ('numbers', 'ends', 'marks')}}

    @classmethod
    def of(cls, plain):
        read = cls(plain['key'], plain['over'])
        read.digests, read.private, read.units_kept = bytearray(plain['digests']), plain['private'], plain['units']
        for name in ('numbers', 'ends', 'marks'):
            getattr(read, name).frombytes(plain[name])
        return read


def handed(accounts):
    """What is kept for these accounts, for another process (keep), or None."""
    with _LOCK:
        read = _KEPT.get(frozenset(accounts))
    return read.plain() if read else None


def keep(accounts, plain):
    if plain:
        _keep(accounts, _Read.of(plain))


def _keep(accounts, read):
    with _LOCK:
        _KEPT.pop(frozenset(accounts), None)
        while _KEPT and (len(_KEPT) > 7 or read.size() + sum(r.size() for r in _KEPT.values()) > MOST_KEPT):
            del _KEPT[next(iter(_KEPT))]  # the one asked for longest ago
        _KEPT[frozenset(accounts)] = read


def _key(scope):
    """Everything the answer depends on besides the messages and their links, from the scope that asks."""
    gone = scope.private_ids.gone
    return _digest(RULES, sorted(scope.accounts), sorted(scope.mine), sorted(scope.internal), sorted(scope.private_ids), gone and gone.mark, scope._members())


def read(scope):
    """(the threads that are only automated mail, the units with someone private on them) of the scope's accounts, now."""
    key, accounts, linked = _key(scope), frozenset(scope.accounts), scope.private_events
    with _LOCK:
        before = _KEPT.get(accounts)
    if before is not None and before.key != key:
        before = None
    now, opening = _Read(key, before is not None and before.over), _Opening(scope)
    before, at = None if now.over else before, 0
    changed = before is None
    cursor = scope._db.cursor()
    opened, cursor.row_factory = cursor.row_factory, None  # as stored: nothing is opened to see what changed

    def finish(number, rows):
        nonlocal at, changed
        digest = None if now.over else _stored(rows)
        if before is not None and not now.over:
            while at < len(before.numbers) and before.numbers[at] < number:
                at, changed = at + 1, True  # its messages are gone
            if at < len(before.numbers) and before.numbers[at] == number:
                if before.digests[at * 16:at * 16 + 16] == digest:
                    now.add(number, digest, before.stretch(at), before.private.get(number))
                    at += 1
                    return
                at += 1
        changed = True
        now.add(number, digest, *opening.stretch(rows, lambda row: opened(cursor, row) if opened else row))
    number, rows = None, []
    for event, kind, metadata in cursor.execute('SELECT id,kind,metadata FROM events WHERE deleted=0 AND +account_id IN (SELECT value FROM json_each(?)) ORDER BY id',
                                                (json.dumps(sorted(accounts)),)):
        if event // STRETCH != number:
            if rows:
                finish(number, rows)
            number, rows = event // STRETCH, []
        rows.append((event, kind, metadata, event in linked))
    if rows:
        finish(number, rows)
    if changed or at < len(before.numbers):
        _keep(accounts, now.kept())
    else:
        now = before
    return Threads(now.automated()), now.units()


class _Opening:
    """Opens the messages of a stretch that decide something. All mail: it says both whether somebody wrote in the thread
    and who is on it (cc is sealed). Of the rest, only what someone kept private can be on: a chat by its sender and
    recipients, which are stored readable, a Slack message one of them wrote or that is linked to them, and every other one
    (a meeting's guests are sealed)."""

    def __init__(self, scope):
        from machine.shared_graph import private  # noqa: PLC0415 - it asks this module
        self.rules, self.scope, self.memo = private, scope, {}
        self.anyone, self.domains = scope._anyone_private(), scope._domains()
        self.members = set(json.loads(scope._members()))
        self.sealer = getattr(scope._db, 'sealer', None)

    def _readable(self, kind, metadata):
        """Whether someone private can be on this chat or Slack message, by what is stored readable."""
        if type(metadata) is not str:
            return True  # not as it is stored today: opened
        if kind == 'slack.message':
            return any(u in metadata for u in self.members) and json.loads(metadata).get('user_id') in self.members
        if not (self.scope._maybe(metadata, self.domains) or self.scope.private_ids.gone is not None and self.scope._gone_on(metadata)):
            return False  # their domain isn't even in it: not parsed for the many they are not on
        plain = json.loads(metadata)
        return any(self.scope._field_private(plain.get(f), self.memo) for f in ('from', 'to'))

    def stretch(self, rows, opened):
        """(the marks of its mail threads, its private units or None) of [(id, kind, metadata as stored, linked)]."""
        scope, rules = self.scope, self.rules
        marks, private = set(), (set(), set(), set())
        for event, kind, metadata, linked in rows:
            mail, chat = kind in rules.MAIL, kind == 'slack.message' or kind in rules.CHATS
            if not mail and not (self.anyone and (linked or not chat or self._readable(kind, metadata))):
                continue
            if type(metadata) is not str:
                metadata = opened((event, kind, metadata))[2] or '{}'
            read, texts = message_seal.opened_member(metadata, self.sealer)
            maybe = self.anyone and (linked or chat or any(
                scope._maybe(t, self.domains) or scope.private_ids.gone is not None and scope._gone_on(t) for t in texts))
            if mail:
                marks.add(thread_mark(rules.thread_of(kind, read, event)) | bool(scope.owner_side(read) or not rules.automated_message(read)))
            if maybe:
                scope._mark({'id': event, 'kind': kind}, read, private, self.memo)
        return sorted(marks), private if any(private) else None
