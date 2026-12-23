"""One search step over 2,000 messages (read, open, match every word, the first lines of the matches), four ways, alone and beside
busy threads, with the service's own turn length. Wall time, middle of 9.

    python3 bench/growth/rows/one_call.py FOLDER [messages]     rows_rs.so beside this file (cargo build --release)"""
import json
import multiprocessing
import sqlite3
import statistics
import sys
import threading
import time
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path[:0] = [str(HERE), str(HERE.parent)]
from operations import data  # noqa: E402
import message_seal  # noqa: E402
import rows_rs  # noqa: E402

store, _ = data.open_store(sys.argv[1])
seal, many = store.sealer, int(sys.argv[2]) if len(sys.argv) > 2 else 2_000
SQL = 'SELECT id,title,body,metadata FROM events WHERE id IN (SELECT value FROM json_each(?)) ORDER BY id DESC'


def today(db, ids, words):  # as the app reads: rows that open themselves, one at a time, details to text and then read
    out = []
    for row in db.execute(SQL, (json.dumps(ids),)):
        text = f"{row['title']}\n{row['body']}".lower()
        if all(w in text for w in words):
            out.append([row['id'], row['title'], row['body'][:300], json.loads(row['metadata']).get('from')])
    return out


def better(raw, ids, words):  # all rows at once and unopened, details only of the matches, opened straight to an object
    out = []
    for i, title, body, meta in raw.execute(SQL, (json.dumps(ids),)).fetchall():
        title, body = (seal._open(v) if type(v) is bytes else v or '' for v in (title, body))
        text = f'{title}\n{body}'.lower()
        if all(w in text for w in words):
            out.append([i, title, body[:300], seal.open_json_object(meta).get('from')])
    return out


def rust(ids, words):
    sizes = (len(message_seal.MAGIC), message_seal.NONCE, message_seal.TAG)
    return json.loads(rows_rs.matching(str(store.path), ids, words, message_seal.SEALED_KEY, seal._enc, seal._mac, sizes, message_seal.MAGIC))


def helper(pipe):
    raw = sqlite3.connect(f'file:{store.path}?mode=ro', uri=True)
    while True:
        pipe.send_bytes(json.dumps(better(raw, *json.loads(pipe.recv_bytes()))).encode())


def main():
    here, there = multiprocessing.get_context('fork').Pipe()
    multiprocessing.get_context('fork').Process(target=helper, args=(there,), daemon=True).start()
    raw = sqlite3.connect(f'file:{store.path}?mode=ro', uri=True, check_same_thread=False)
    sys.setswitchinterval(0.001)

    def asked(ids, words):
        here.send_bytes(json.dumps([ids, words]).encode())
        return json.loads(here.recv_bytes())
    with store.connect() as db:
        ids = [r[0] for r in db.execute("SELECT id FROM events WHERE kind='gmail.message' AND history=0 ORDER BY id DESC LIMIT ?", (many,))]
        first = today(db, ids, [])
        words = [max((w for w in f'{first[5][2]}'.lower().split() if w.isalpha()), key=len)]
        ways = {'today': lambda: today(db, ids, words), 'better Python': lambda: better(raw, ids, words),
                'better Python, own process': lambda: asked(ids, words), 'Rust, one call': lambda: rust(ids, words)}
        answers = {k: json.dumps(way()) for k, way in ways.items()}
        print(len(ids), 'messages,', len(json.loads(answers['today'])), 'match; same answers:', len(set(answers.values())) == 1, flush=True)
        for busy in (0, 1, 2, 4):
            stop = threading.Event()

            def burn():
                x = 0
                while not stop.is_set():
                    for _ in range(2000):
                        x = (x * 31 + 7) % 1000003
            threads = [threading.Thread(target=burn, daemon=True) for _ in range(busy)]
            [t.start() for t in threads]
            took = {k: [] for k in ways}
            for _ in range(9):
                for name, way in ways.items():
                    began = time.perf_counter()
                    way()
                    took[name].append((time.perf_counter() - began) * 1000)
            stop.set()
            [t.join() for t in threads]
            print(f'busy threads {busy}: ' + ', '.join(f'{k} {statistics.median(v):.0f} ms ({min(v):.0f} to {max(v):.0f})' for k, v in took.items()), flush=True)


main()
