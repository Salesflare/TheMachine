"""The indexed signature_pairs (onepass.py) against today's on made-up people: python3 bench/graph/pairs_same.py [ROUNDS]
Short, missing and one-letter names, names that begin with another, other scripts, numbers in signatures and in quotes."""
import random
import sqlite3
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import stores  # noqa: E402

stores.ready('/tmp')
import graph  # noqa: E402
import onepass  # noqa: E402

FIRST = ['Al', 'Alex', 'Alexander', 'A', 'An', 'Ann', 'Anna', 'Bo', 'B.', 'Zoë', 'Zo', 'Иван', 'Ив', 'さくら', 'さく', 'Jean-Luc', 'Jean', 'Mc', '', '李', '李明']
LAST = ['Lee', 'L', 'Moss', 'Петров', '', 'van Dam', 'O’Neil', 'Ó']
total = 0
for seed in range(int(sys.argv[1]) if len(sys.argv) > 1 else 3000):
    rnd = random.Random(seed)
    db = sqlite3.connect(':memory:')
    db.execute('CREATE TABLE events(id INTEGER PRIMARY KEY,body TEXT)')
    names, senders = {}, {}
    for n in range(rnd.randint(1, 8)):
        names[f'wa:324712345{n:02d}'] = f'{rnd.choice(FIRST)} {rnd.choice(LAST)}'.strip() or None
    for n in range(rnd.randint(1, 8)):
        who, mails = f'email:p{n}@co{n}.example', []
        names[who] = f'{rnd.choice(FIRST)} {rnd.choice(LAST)}'.strip() or None
        for _ in range(rnd.randint(1, 15)):
            number = f'+32 471 2 34 50{rnd.randrange(8)}'
            body = rnd.choice(('Hi\n\nCall me ' + number, 'Hi\n> ' + number, 'no number', None))
            mails.append((rnd.randrange(9), db.execute('INSERT INTO events(body) VALUES(?)', (body,)).lastrowid))
        senders[who] = mails
    known = set(names)
    want, have = (f(db, senders, names.get, known) for f in (graph.signature_pairs, onepass.signature_pairs))
    total += len(want)
    assert sorted(want) == sorted(have) and [w[0] for w in want] == [h[0] for h in have], (seed, want, have)
print('the same, pairs found:', total)
