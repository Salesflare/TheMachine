"""What differs between two databases, by table: python3 bench/graph/store_differs.py A B (both only read; made-up data only).
Counts of rows only in A and only in B, never what is in them."""
import collections
import sqlite3
import sys

a, b = (sqlite3.connect(f'file:{p}?mode=ro', uri=True) for p in sys.argv[1:3])
schema = [dict(d.execute("SELECT type||' '||name,sql FROM sqlite_master WHERE name NOT LIKE 'sqlite_%'")) for d in (a, b)]
print('only in A:', sorted(set(schema[0]) - set(schema[1])), 'only in B:', sorted(set(schema[1]) - set(schema[0])),
      'other SQL:', [k for k in schema[0] if k in schema[1] and schema[0][k] != schema[1][k]])
for name in sorted(k[6:] for k in set(schema[0]) & set(schema[1]) if k.startswith('table ')):
    try:
        rows = [collections.Counter(d.execute(f'SELECT * FROM "{name}"')) for d in (a, b)]
    except sqlite3.OperationalError:
        continue  # a virtual table's module this program lacks
    if rows[0] != rows[1]:
        print(name, 'rows', sum(rows[0].values()), sum(rows[1].values()), 'only in A', sum((rows[0] - rows[1]).values()), 'only in B', sum((rows[1] - rows[0]).values()))
