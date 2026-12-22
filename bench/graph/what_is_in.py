"""Counts of a made-up store: rows per kind (signal or history), people per channel. python3 bench/graph/what_is_in.py DB"""
import collections
import sqlite3
import sys

db = sqlite3.connect(f'file:{sys.argv[1]}?mode=ro', uri=True)
print({(k, 'history' if h else 'signal'): n for k, h, n in db.execute('SELECT kind,history,count(*) FROM events WHERE deleted=0 GROUP BY 1,2')})
print(dict(collections.Counter(r[0].split(':')[0] for r in db.execute("SELECT id FROM graph_nodes WHERE kind='person'"))),
      dict(collections.Counter(r[0].split(':')[0] for r in db.execute('SELECT identifier FROM graph_identifiers'))))
print('history links', dict(collections.Counter(r[0] for r in db.execute('SELECT e.kind FROM graph_history_events h JOIN events e ON e.id=h.event_id'))))
