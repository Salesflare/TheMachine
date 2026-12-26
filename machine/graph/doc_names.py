"""Which kept documents a change of names in the Graph can touch (machine/graph/doc_about.py), so only those are read
again. What about_rules.judge says of a document rests on the names only through words that are in it:

- a record's whole name, or an organization's short one: every record of that name, with all judge looks at of it;
- a first word of a name: whether it is somebody's first name, and that a name begins with it;
- an address or a domain: whose it is.

doc_about_names keeps one row for each of these: its words (as numbers, no text), a digest of what hangs on them, and the
change that last touched it (at: 1, 2, 3 …; a name that went keeps its row, with no digest). A document read at change n
keeps its answer as long as no row changed after n has all its words in it."""
import collections
import hashlib
import re
import zlib

from machine import folding
from machine.graph import about_rules

SCHEMA = (
    'CREATE TABLE IF NOT EXISTS doc_about_names(words TEXT PRIMARY KEY,look TEXT NOT NULL,at INTEGER NOT NULL) WITHOUT ROWID',
    'CREATE INDEX IF NOT EXISTS doc_about_names_at ON doc_about_names(at)')
WRITE = 2000  # rows in one write
SINCE = 'SELECT words,at FROM doc_about_names WHERE at>?'
WORD = re.compile(r'\w+')


def _numbers(words):
    return [zlib.crc32(w.encode()) for w in words]


def looks(names, stands):
    """{the words, as they are kept: a digest of what hangs on them} for about_rules.Names and the ids each record stands for."""
    held, keys = collections.defaultdict(list), {i: about_rules.key_of(r) for i, r in names.records.items()}

    def put(tag, words, look):
        held[' '.join((tag, *map(str, _numbers(words))))].append(repr(look))
    for word in {k[0] for k in names.keys}:
        put('first', (word,), word in names.given)
    for key, ids in names.keys.items():
        for i in ids:
            r = names.records[i]
            put('name', key, (i, r.kind, keys[i], r.org, r.people, [keys[p][:1] if p in keys else None for p in r.people], r.orgs,
                              sorted(names.inside.get(i, ())), stands[i]))
    for domain, ids in names.domains.items():
        put('host', WORD.findall(folding.fold(domain)), (domain, sorted(ids)))
    for address, i in names.addresses.items():
        put('host', WORD.findall(folding.fold(address)), (address, i))
    return {words: hashlib.sha256('\n'.join(sorted(found)).encode()).hexdigest()[:16] for words, found in held.items()}


def changed(db, found):
    """(the number of the last change, the rows to keep for it) of these looks (emptied here): this change when something did."""
    last = db.execute('SELECT coalesce(max(at),0) FROM doc_about_names').fetchone()[0]
    rows = [(words, new, last + 1) for words, look in db.execute('SELECT words,look FROM doc_about_names') if (new := found.pop(words, '')) != look]
    rows += [(words, look, last + 1) for words, look in found.items()]
    return last + bool(rows), rows


def keep(connect, rows):
    """Write what changed."""
    # Cut short between two writes: the next step finds the rest changed, and no document was read at this change yet
    for n in range(0, len(rows), WRITE):
        with connect() as db:
            db.execute('BEGIN IMMEDIATE')
            db.executemany('INSERT OR REPLACE INTO doc_about_names(words,look,at) VALUES(?,?,?)', rows[n:n + WRITE])


def tidy(db, prefix):
    """Forget the names that went once every document was read since. Never the last change: the next one counts on from it."""
    db.execute("DELETE FROM doc_about_names WHERE look='' AND at<(SELECT max(at) FROM doc_about_names) AND at<=(SELECT min(CAST(substr(names_hash,?) AS INTEGER)) "
               "FROM doc_about_state WHERE read_at>'' AND substr(names_hash,1,?)=?)", (len(prefix) + 1, len(prefix), prefix))


class Changes:
    """What changed after change `since`, to hold documents against; rows: the change not written yet (changed)."""

    def __init__(self, db, since, rows=()):
        self.found = collections.defaultdict(list)
        fresh = {words: at for words, _, at in rows}
        for words, at in {**dict(db.execute(SINCE, (since,)).fetchall()), **fresh}.items():
            numbers = [int(n) for n in words.split()[1:]]
            self.found[numbers[0] if numbers else None].append((at, numbers))

    def touch(self, since, title, text, folder):
        """Whether one of them can change what a document read at change `since` is about."""
        if not self.found:
            return False
        cut = f"{title}\n{str(text or '')[:about_rules.TEXT_CHARS]}"
        words = set(WORD.findall(folding.fold(f'{cut}\n{folder}')))  # the folded text's: judge finds addresses in it
        if not (cut.isascii() and folder.isascii()):  # names it reads in each word folded by itself: an accent written apart ends one
            words.update(WORD.findall(folding.fold(' '.join(WORD.findall(f'{cut}\n{folder}')))))
        there = set(_numbers(words))
        near = [self.found[None]] if None in self.found else []
        near += [self.found[n] for n in there & self.found.keys()]
        return any(at > since and there.issuperset(numbers) for rows in near for at, numbers in rows)
