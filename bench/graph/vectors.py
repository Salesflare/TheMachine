"""Made-up vectors for a store's messages, as with search by meaning on (GRAPH_VECTORS=1 turns the setting on for every
script here): python3 bench/graph/vectors.py STORE_FOLDER. 256 numbers each, around one of 40 subjects (GRAPH_SUBJECTS: 4 in a small store), so that two messages
of one subject are about as alike as the build's limits (0.72 and 0.75) ask: some just over, some just under."""
import array
import math
import os
import random
import sqlite3
import sys

SETTINGS = {'enabled': True, 'url': 'http://embed.invalid', 'model': 'made-up', 'dims': 256}


def vector(event_id):
    rnd = random.Random(event_id)
    centre, spread = random.Random(-1 - rnd.randrange(int(os.environ.get('GRAPH_SUBJECTS', 40)))), rnd.uniform(.4, .8)
    out = [centre.gauss(0, 1) + spread * rnd.gauss(0, 1) for _ in range(256)]
    size = math.sqrt(sum(v * v for v in out))
    return array.array('f', [v / size for v in out]).tobytes()


def fill(path):
    db = sqlite3.connect(path)
    db.execute('CREATE TABLE IF NOT EXISTS event_vectors(event_id INTEGER PRIMARY KEY REFERENCES events(id) ON DELETE CASCADE,'
               'version INTEGER NOT NULL,model TEXT NOT NULL,dims INTEGER NOT NULL,vector BLOB NOT NULL)')
    missing = db.execute('SELECT e.id,e.version FROM events e LEFT JOIN event_vectors v ON v.event_id=e.id WHERE v.version IS NOT e.version').fetchall()
    db.executemany('INSERT OR REPLACE INTO event_vectors(event_id,version,model,dims,vector) VALUES(?,?,?,?,?)',
                   ((i, version, SETTINGS['model'], SETTINGS['dims'], vector(i)) for i, version in missing))
    if os.environ.get('GRAPH_GAPS') == '1':  # as while search is catching up: some have none, an old one, or one of another model
        db.execute('DELETE FROM event_vectors WHERE event_id%7=0')
        db.execute('UPDATE event_vectors SET version=version-1 WHERE event_id%11=0')
        db.execute("UPDATE event_vectors SET model='older' WHERE event_id%13=0")
    db.commit()
    db.close()
    return len(missing)


if __name__ == '__main__':
    print('vectors made:', fill(sys.argv[1] + '/events.sqlite'))
