"""What the last published build leaves for the next start, so a restart doesn't build the same graph again: a build
takes ten seconds to a minute on a big mailbox, and each start ran one half a minute in. With its record (graph_state.kept) the graph worker
waits out the rest of the half hour, as it would have without the restart. New messages wait for the timed rebuild
either way; whatever asks for a build at once still gets it, because then there is no record, or it doesn't match:

- an edit: the record goes as its build starts (clear) and comes only with a build that no newer edit waits for; the
  count of the owner's edits (graph_edits) is compared too,
- a setting or a Fleet (graph_actions._inputs), or a history import still going on (the worker saves none then),
- an update: a digest of every file of ours the build's process had loaded, so new Graph code builds at once. A build
  inside the server itself saves none: its files may be newer on disk than what it runs."""
import hashlib
import json
import sys
from datetime import datetime
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]


def ensure(db):
    if 'kept' not in {r[1] for r in db.execute('PRAGMA table_info(graph_state)')}:
        db.execute('ALTER TABLE graph_state ADD COLUMN kept TEXT')


def digest(names):
    """One digest of these files (relative to the install) and Python's version; None when one can't be read."""
    found = hashlib.blake2b(sys.version.encode(), digest_size=16)
    try:
        for name in names:
            data = (ROOT / name).read_bytes()
            found.update(f'\0{name}\0{len(data)}\0'.encode() + data)
    except OSError:
        return None
    return found.hexdigest()


def code(since):
    """{'files', 'digest'} of our own modules this process has loaded; None when one of them was put on disk after `since`
    (epoch seconds, this process's start): an update going on, so the files may not be what it ran."""
    names = set()
    for module in list(sys.modules.values()):
        path = getattr(module, '__file__', None)
        if path and Path(path).is_relative_to(ROOT):
            names.add(str(Path(path).relative_to(ROOT)))
    try:
        if any((ROOT / n).stat().st_ctime >= since for n in names):
            return None
    except OSError:
        return None
    names = sorted(names)
    made = digest(names)
    return {'files': names, 'digest': made} if made else None


def clear(db):
    """A build starts: until it is published, a start builds."""
    db.execute('UPDATE graph_state SET kept=NULL WHERE kept IS NOT NULL')


def save(db, built_at, inputs, mark, code):
    """The published build of built_at (graph_state) can be waited on after a restart."""
    if inputs and mark and code:
        db.execute('UPDATE graph_state SET kept=? WHERE id=1 AND built_at=?',
                   (json.dumps({'inputs': inputs.hex(), 'edits': mark.get('graph_edits'), 'code': code}), built_at))


def left(db, inputs, now, every):
    """Seconds until the timed rebuild after the last published one, 0 to build now. inputs: a function, asked last."""
    from machine.graph import core as graph
    row = db.execute('SELECT built_at,kept FROM graph_state WHERE id=1').fetchone()
    if not row or not row[1] or not db.execute("SELECT 1 FROM graph_nodes WHERE kind='org' LIMIT 1").fetchone():  # none yet: the first import
        return 0
    age = (datetime.fromisoformat(now) - datetime.fromisoformat(row[0])).total_seconds()
    kept = json.loads(row[1])
    if not 0 <= age < every or kept['edits'] != graph._edits(db) or digest(kept['code']['files']) != kept['code']['digest'] \
            or inputs().hex() != kept['inputs']:
        return 0
    return every - age
