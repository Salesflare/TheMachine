"""Three ways for Python to have rows opened and read by Rust, and what each costs besides the work itself:

    python3 bench/graph/connect.py STORE_COPY [REPEATS]

module     Python reads the rows from SQLite, a PyO3 module gets them (rust_day.Kernel.day)
pipe       Python reads the rows, a separate program gets them on stdin and answers on stdout
sqlite     the separate program reads the database itself, read-only; only the keys and the answer cross
The answer is as large as the kernel's summaries (measured with --answer, default 20% of the rows' bytes). A pipe can't ask
Python about an address on the way as the module does: calls counted by kernels_same.py come on top."""
import json
import statistics
import subprocess
import sys
import time
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import stores  # noqa: E402

folder, repeats = Path(sys.argv[1]).resolve(), int(sys.argv[2]) if len(sys.argv) > 2 else 5
harness = stores.ready(folder)
import message_seal  # noqa: E402
import graph_apart  # noqa: E402
import rust_day  # noqa: E402

PROGRAM = str(HERE / 'connect' / 'target' / 'release' / 'connect')
path = stores.database(folder)
db = graph_apart._connect(str(path), message_seal.load_key(path), True)
raw = db.cursor()
raw.row_factory = None
SQL = 'SELECT id,account_id,kind,occurred_at,metadata FROM events WHERE deleted=0 ORDER BY occurred_at,id'
keys = db.sealer._enc + db.sealer._mac
size = sum(len(r[4]) for r in raw.execute(SQL))
answer = str(size // 5)
found = {}


def note(name, **values):
    for k, v in values.items():
        found.setdefault(name, {}).setdefault(k, []).append(v * 1000)


class Nobody:
    def time(self, text):
        raise ValueError(text)


for _ in range(repeats):
    at = time.perf_counter()
    rows = raw.execute(SQL).fetchall()
    fetched = time.perf_counter()
    kernel = rust_day.Kernel((db.sealer._enc, db.sealer._mac), Nobody(), False)
    kernel.day(rows)
    done = time.perf_counter()
    (opened, read, _, _), _ = kernel.spent()
    note('module', total=done - at, python_reads_sqlite=fetched - at, work=(opened + read) / 1000, crossing=done - fetched - (opened + read) / 1000)
    del rows

    at = time.perf_counter()
    child = subprocess.Popen([PROGRAM, 'pipe', answer], stdin=subprocess.PIPE, stdout=subprocess.PIPE)
    child.stdin.write(keys)
    reading = 0.0
    cursor = raw.execute(SQL)
    while True:
        t = time.perf_counter()
        some = cursor.fetchmany(2000)
        reading += time.perf_counter() - t
        if not some:
            break
        out = bytearray()
        for _, _, kind, _, text in some:
            text = text.encode()
            out += len(text).to_bytes(4, 'little') + (b'\x01' if kind == 'gmail.message' else b'\x00') + text
        child.stdin.write(out)
    said = json.loads(child.communicate()[0].split(b'\n', 1)[0])
    total = time.perf_counter() - at
    note('pipe', total=total, python_reads_sqlite=reading, work=said['working_ms'] / 1000, crossing=total - reading - said['working_ms'] / 1000)

    at = time.perf_counter()
    child = subprocess.run([PROGRAM, 'sqlite', answer, str(path)], input=keys, capture_output=True, check=True)
    said = json.loads(child.stdout.split(b'\n', 1)[0])
    total = time.perf_counter() - at
    note('sqlite', total=total, work=said['working_ms'] / 1000, reading_and_crossing=total - said['working_ms'] / 1000)
print(json.dumps({'store': folder.name, 'rows': said['rows'], 'megabytes': round(size / 1e6, 1),
                  **{k: {n: round(statistics.median(v)) for n, v in d.items()} for k, d in found.items()}}))
