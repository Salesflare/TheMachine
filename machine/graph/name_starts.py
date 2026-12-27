"""What Ask needs of every record's name and label, without reading them all for each question: where the names of organizations
and projects begin, whose name has a word or who has an address, and which records have a label (what they are to the owner).

Each is worked out once and kept until a record's name or info changes (stamps' graph_who; a build that only moves strengths
doesn't). Small: 8 bytes for each first word, word or address (about 40 a person), and the ids of the few with a label. They only say
where to look: the rows themselves are read each time, so a name, a label or the order is never an old one."""
import array
import bisect
import hashlib
import json

from machine import folding, stamps

KEPT = stamps.Kept(4, word='graph names')
NAMES = "SELECT rowid,name FROM graph_nodes WHERE kind IN ('org','project')"
PEOPLE = "SELECT rowid,id,name,info FROM graph_nodes WHERE kind='person'"
LABELED = "SELECT id FROM graph_nodes WHERE json_extract(info,'$.role')<>''"


def words(text):
    return folding.words(str(text or '').replace('_', ' '))


def _stamp(db):
    at = stamps.stamp(db, ('graph_who',))
    return at and (*at, db.execute('PRAGMA schema_version').fetchone()[0])  # a VACUUM may give rows other numbers


def _hash(word):
    return int.from_bytes(hashlib.blake2b(word.encode(), digest_size=4).digest(), 'little')  # two words alike by chance only make one more row looked at


def _sorted(pairs):
    """Two arrays side by side: the hashes in order, and the row each is of."""
    pairs = sorted(pairs)
    return array.array('I', (h for h, _ in pairs)), array.array('I', (rowid for _, rowid in pairs))


def _rows(kept, word):
    hashes, rowids = kept
    h = _hash(word)
    return rowids[bisect.bisect_left(hashes, h):bisect.bisect_right(hashes, h)]


def _starts(db):
    return _sorted((_hash(found[0]), rowid) for rowid, name in db.execute(NAMES) if (found := words(name)))


def _people(db, words_of):
    pairs = array.array('Q')
    for r in db.execute(PEOPLE):
        ids = {str(i).lower() for i in [r['id'], *(json.loads(r['info'] or '{}').get('ids') or ())]}
        pairs.extend(_hash(w) << 32 | r['rowid'] for w in {*words_of(r['name'], r['id']), *ids})
    return _sorted((pair >> 32, pair & 0xffffffff) for pair in pairs)


def people(db, asked, ids, words_of):
    """The rowids of the people whose name has every one of these words (words_of(name, id): a name's), or who have one of these ids."""
    kept = KEPT.get('people', _stamp(db), lambda: _people(db, words_of))
    named = set.intersection(*(set(_rows(kept, word)) for word in asked)) if asked else set()
    return sorted(named.union(*(_rows(kept, i) for i in ids)))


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
