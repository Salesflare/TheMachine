"""What Ask needs of every record's name and label, without reading them all for each question: where the names of organizations
and projects begin, and which records have a label (what they are to the owner).

Both are worked out once and kept until a record's name or info changes (stamps' graph_who; a build that only moves strengths
doesn't). Small: 16 bytes per organization, and the ids of the few with a label. They only say where to look: the
rows themselves are read each time, so a name, a label or the order is never an old one."""
import array
import bisect
import hashlib
import json

from machine import folding, stamps

KEPT = stamps.Kept(4, word='graph names')
NAMES = "SELECT rowid,name FROM graph_nodes WHERE kind IN ('org','project')"
LABELED = "SELECT id FROM graph_nodes WHERE json_extract(info,'$.role')<>''"


def words(text):
    return folding.words(str(text or '').replace('_', ' '))


def _stamp(db):
    at = stamps.stamp(db, ('graph_who',))
    return at and (*at, db.execute('PRAGMA schema_version').fetchone()[0])  # a VACUUM may give rows other numbers


def _hash(word):
    return int.from_bytes(hashlib.blake2b(word.encode(), digest_size=8).digest(), 'little', signed=True)


def _starts(db):
    pairs = sorted((_hash(found[0]), rowid) for rowid, name in db.execute(NAMES) if (found := words(name)))
    return array.array('q', (h for h, _ in pairs)), array.array('q', (rowid for _, rowid in pairs))


def beginning(db, asked):
    """The organizations and projects whose name begins with one of these words (rows: id, kind, name), strongest first."""
    hashes, rowids = KEPT.get('names', _stamp(db), lambda: _starts(db))
    found = [rowid for word in set(asked) for h in (_hash(word),) for rowid in rowids[bisect.bisect_left(hashes, h):bisect.bisect_right(hashes, h)]]
    return db.execute("SELECT id,kind,name FROM graph_nodes WHERE rowid IN (SELECT value FROM json_each(?)) AND kind IN ('org','project') ORDER BY strength DESC,rowid",
                      (json.dumps(found),)).fetchall() if found else []


def labeled(db, kinds):
    """The records with a label (rows: id, kind, name, role), strongest first."""
    ids = KEPT.get('labels', _stamp(db), lambda: [r[0] for r in db.execute(LABELED)])
    return db.execute("SELECT id,kind,name,json_extract(info,'$.role') role FROM graph_nodes WHERE id IN (SELECT value FROM json_each(?)) "
                      "AND kind IN (SELECT value FROM json_each(?)) AND json_extract(info,'$.role')<>'' ORDER BY strength DESC,rowid", (json.dumps(ids), json.dumps(list(kinds)))).fetchall()
