"""Opening a stored message's details: today, a better Python and Rust (this folder), on made-up mails. CPU, middle of 7.

    python3 bench/growth/rows/compare.py FOLDER [rows]     rows_rs.so beside this file (cargo build --release)"""
import json
import statistics
import sys
import time
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path[:0] = [str(HERE), str(HERE.parent)]
from operations import data  # noqa: E402
import message_seal  # noqa: E402
import rows_rs  # noqa: E402

store, _ = data.open_store(sys.argv[1])
seal = store.sealer
many = int(sys.argv[2]) if len(sys.argv) > 2 else 20_000
import sqlite3  # noqa: E402
db = sqlite3.connect(f'file:{store.path}?mode=ro', uri=True)
texts = [r[0] for r in db.execute("SELECT metadata FROM events WHERE kind='gmail.message' ORDER BY id DESC LIMIT ?", (many,)) if message_seal.SEALED_KEY in r[0]]
sizes = (len(message_seal.MAGIC), message_seal.NONCE, message_seal.TAG)
enc, mac, member = seal._enc, seal._mac, message_seal.SEALED_KEY
rust = lambda t: rows_rs.open_json(t, member, enc, mac, sizes)
ways = {
    'today: opened to text, then read': lambda t: json.loads(seal._open_json(t)),
    'better Python: opened to an object': seal.open_json_object,
    'Rust to text, then read': lambda t: json.loads(rust(t)),
    'today, text only': seal._open_json,
    'Rust, text only': rust,
    'Rust, three members only': lambda t: rows_rs.open_members(t, member, enc, mac, sizes, ['from', 'to', 'cc']),
}
different = sum(seal._open_json(t) != rust(t) for t in texts) + sum(json.loads(seal._open_json(t)) != seal.open_json_object(t) for t in texts)
print(len(texts), 'mails,', sum(map(len, texts)) // len(texts), 'characters on average, different answers:', different)
took = {k: [] for k in ways}
for _ in range(7):
    for name, way in ways.items():
        began = time.thread_time()
        for t in texts:
            way(t)
        took[name].append((time.thread_time() - began) / len(texts) * 1e6)
for name, us in took.items():
    print(f'{name:36} {statistics.median(us):6.1f} us a message ({min(us):.1f} to {max(us):.1f})')
