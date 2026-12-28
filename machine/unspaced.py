"""Search in text written without spaces: Japanese, Chinese, Thai, Lao, Burmese and Khmer.

The word index takes such a sentence for one word, so a word inside it was never found. Messages in these scripts are
also indexed by pairs of neighboring signs (a run of signs 会議予算 as 会議, 議予, 予算), and a word asked is found as its
pairs in a row. The pairs are index words like any other: in the same index, hashed with the same key.

A database without such text stays as it is: no table, the same triggers, the same index. A step in upkeep
(machine/app/unspaced_step.py) looks through the messages, newest first, and the first one it finds turns the pairs on
(turn_on): from then on the index's triggers write them, and the step goes back through the older messages.
`search_pairs` in data_stamps says how far: messages from that id on are indexed with their pairs, earlier ones without, so an update or a deletion always takes
out exactly the words that went in.

Only where message protection is on (the default): the triggers of a plain database may use no function of ours, as an
earlier version, after a rollback, could not write to it anymore."""
import re
import unicodedata

LAYER = 0  # what the word index holds of such text (machine/message_seal.py)

SIGNS = '\u0e00-\u0eff\u1000-\u109f\u1780-\u17ff\u3005\u3040-\u30ff\u3400-\u9fff\uf900-\ufaff'
RUN = re.compile(f'[{SIGNS}]+')
PART = re.compile(f'[{SIGNS}]+|[^{SIGNS}]+')
WORD = re.compile(r'[^\W_]+')
HAS = RUN.search
LONG = 6  # a longer run is a sentence rather than a word: any of its pairs may match

FROM, LOOKED_FROM, LOOKED_TO = 'search_pairs', 'search_looked_from', 'search_looked_to'  # in data_stamps
READ = 'SELECT n FROM data_stamps WHERE name=?'
LAST = "SELECT max(coalesce((SELECT max(id) FROM events),0),coalesce((SELECT seq FROM sqlite_sequence WHERE name='events'),0))"


def _bare(text):
    """Without the vowel and tone marks above and below a sign: they are typed in more than one way, and aren't letters."""
    return RUN.sub(lambda run: ''.join([c for c in run[0] if unicodedata.category(c)[0] != 'M']), text)


def _parts(text):
    """Each word (folded) of these scripts, as its parts: the runs of signs, and what stands between them (Zoom会議)."""
    return [PART.findall(word) for word in WORD.findall(_bare(text)) if HAS(word)]


def _pairs(run):
    return [run[i:i + 2] for i in range(len(run) - 1)] or [run]


def index_words(text):
    """The words a folded text adds to the index."""
    return [word for parts in _parts(text) for part in parts for word in (_pairs(part) if HAS(part) else [part])]


def asked(text):
    """The words a folded word asked is found by: a list per part, its words in a row."""
    return [_pairs(part) if HAS(part) else [part] for parts in _parts(text) for part in parts]


def spread(query):
    """The query with each sentence in these scripts as its pairs, each a word of its own; a word stays whole."""
    if not HAS(query):
        return query
    return RUN.sub(lambda run: run[0] if len(run[0]) <= LONG else ' ' + ' '.join(_pairs(run[0])) + ' ', _bare(query))


# ------------------------------------------------------------------------------- the messages there already

def on(db):
    """From which id messages are indexed with their pairs, or None: none are."""
    row = db.execute("SELECT 1 FROM sqlite_master WHERE type='table' AND name='data_stamps'").fetchone() and db.execute(READ, (FROM,)).fetchone()
    return row[0] if row else None


def turn_on(db):
    """From the next message on, with pairs; the ones there now are gone through again. In the caller's transaction."""
    from machine import stamps  # noqa: PLC0415 - it loads what loads this
    stamps.drop(db, (LOOKED_FROM, LOOKED_TO))
    reached(db, db.execute(LAST).fetchone()[0] + 1)


def forget(db):
    """The index is made anew without pairs (a plain database, one just protected): its messages are looked through again."""
    from machine import stamps  # noqa: PLC0415 - it loads what loads this
    stamps.drop(db, (FROM, LOOKED_FROM, LOOKED_TO))


def reached(db, since):
    """Messages from this id on have their pairs."""
    from machine import stamps  # noqa: PLC0415 - it loads what loads this
    stamps.put(db, FROM, since)
