"""What Ask needs of every record's name and label, without reading them all for each question: where the names of organizations
and projects begin, whose name has a word or who has an address, and which records have a label (what they are to the owner).

Each is worked out once and kept until a record's name or info changes (stamps' graph_who; a build that only moves strengths
doesn't). Small: 8 bytes for each first word, word or address (about 40 a person), and the ids of the few with a label. They only say
where to look: the rows themselves are read each time, so a name, a label or the order is never an old one."""
import array
import bisect
import json
import re
import zlib

from machine import folding, spelled, stamps

KEPT = stamps.Kept(4, word='graph names')
NAMES = "SELECT rowid,name FROM graph_nodes WHERE kind IN ('org','project')"
PEOPLE = "SELECT rowid,id,name,info FROM graph_nodes WHERE kind='person'"
NAMED = "SELECT id,name FROM graph_nodes WHERE kind='person' ORDER BY strength DESC,rowid"
SYMBOLS, PARTS, WHOLE = re.compile(r'[$+<=>^`|~]'), re.compile('[a-z]+'), re.compile(r'\w+')
LABELED = "SELECT id FROM graph_nodes WHERE json_extract(info,'$.role')<>''"


def words(text):
    return folding.words(str(text or '').replace('_', ' '))


def _stamp(db):
    at = stamps.stamp(db, ('graph_who',))
    return at and (*at, db.execute('PRAGMA schema_version').fetchone()[0])  # a VACUUM may give rows other numbers


def _hash(word):
    return zlib.crc32(word.encode())  # two words alike by chance only make one more row looked at


def _sorted(pairs):
    """Two arrays side by side: the hashes in order, and the row each is of. pairs: both in one number."""
    pairs = sorted(pairs)
    return array.array('I', [p >> 32 for p in pairs]), array.array('I', [p & 0xffffffff for p in pairs])


def _rows(kept, word):
    hashes, rowids = kept
    h = _hash(word)
    return rowids[bisect.bisect_left(hashes, h):bisect.bisect_right(hashes, h)]


def _starts(db):
    return _sorted(_hash(found[0]) << 32 | rowid for rowid, name in db.execute(NAMES) if (found := words(name)))


def _people(db, words_of):
    pairs = array.array('Q')
    for rowid, node, name, info in map(tuple, db.execute(PEOPLE)):
        found = {node.lower(), *(str(i).lower() for i in (json.loads(info or '{}').get('ids') or ()))}
        plain = str(name or '').lower()
        if plain.isascii() and not SYMBOLS.search(plain):  # most: each part of it that could be a word, more than are; whoever is found is checked
            found.update(PARTS.findall(plain), WHOLE.findall(plain), PARTS.findall(node[6:].partition('@')[0].lower()) if node.startswith('email:') else ())
        else:
            found |= words_of(name, node)
        pairs.extend([_hash(w) << 32 | rowid for w in found])
    return _sorted(pairs)


def people(db, asked, ids, words_of):
    """The rowids of the people whose name may have every one of these words (words_of(name, id): the set of a name's), or who may have
    one of these ids: all who do, and hardly anyone else."""
    kept = KEPT.get('people', _stamp(db), lambda: _people(db, words_of))
    named = set.intersection(*(set(_rows(kept, word)) for word in asked)) if asked else set()
    return sorted(named.union(*(_rows(kept, i) for i in ids)))


def spelled_otherwise(db, name):
    """The ids of the people whose name is this one in another script, order or spelling (machine/spelled.py), strongest first."""
    name = str(name or '').strip()
    return spelled.among(name, map(tuple, db.execute(NAMED))) if 2 < len(name) < 80 and '@' not in name or not name.isascii() else []


def beginning(db, asked):
    """The organizations and projects whose name begins with one of these words (rows: id, kind, name), strongest first."""
    kept = KEPT.get('names', _stamp(db), lambda: _starts(db))
    found = [rowid for word in set(asked) for rowid in _rows(kept, word)]
    return db.execute("SELECT id,kind,name FROM graph_nodes WHERE rowid IN (SELECT value FROM json_each(?)) AND kind IN ('org','project') ORDER BY strength DESC,rowid",
                      (json.dumps(found),)).fetchall() if found else []


def labeled(db, kinds):
    """The records with a label (rows: id, kind, name, role), strongest first."""
    ids = KEPT.get('labels', _stamp(db), lambda: [r[0] for r in db.execute(LABELED)])
    return db.execute("SELECT id,kind,name,json_extract(info,'$.role') role FROM graph_nodes WHERE id IN (SELECT value FROM json_each(?)) "
                      "AND kind IN (SELECT value FROM json_each(?)) AND json_extract(info,'$.role')<>'' ORDER BY strength DESC,rowid", (json.dumps(ids), json.dumps(list(kinds)))).fetchall()
