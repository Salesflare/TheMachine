"""CPU time of each step one mail goes through, with the app's own code: python3 bench/events/steps.py [mails] [repeats].
Answer JSON -> MIME, quotes, text -> digest -> sealing -> words for the index -> the whole page commit in a sealed store."""
import hashlib
import json
from pathlib import Path
import platform
import resource
import sqlite3
import statistics
import sys
import tempfile
import time

ROOT = Path(__file__).resolve().parents[2]
sys.path[:0] = [str(ROOT), str(Path(__file__).parent)]
import assistant  # noqa: E402
import mails  # noqa: E402
import message_seal  # noqa: E402
from machine.sources import gmail  # noqa: E402
from machine.text import encoded  # noqa: E402

COUNT, REPEATS = int(sys.argv[1]) if len(sys.argv) > 1 else 1000, int(sys.argv[2]) if len(sys.argv) > 2 else 5
ACCOUNT = {'id': 'work', 'service': 'gmail', 'email': 'owner@example.com', 'boundary': 'work:Example'}


def cpu(work):
    began = time.process_time()
    out = work()
    return (time.process_time() - began) * 1000 / COUNT, out


def main():
    raw = [json.dumps(mails.mail(n)) for n in range(COUNT)]
    size = sum(map(len, raw)) / COUNT
    rows = {}
    for _ in range(REPEATS):
        def add(name, work):
            ms, out = cpu(work)
            rows.setdefault(name, []).append(ms)
            return out
        parsed = add('1 answer JSON', lambda: [json.loads(x) for x in raw])
        events = add('2 MIME, quotes, text', lambda: [gmail.message_event(ACCOUNT, m) for m in parsed])
        add('3 digest', lambda: [hashlib.sha256(encoded(e).encode()).hexdigest() for e in events])
        sealer = message_seal.Sealer(b'k' * 32)
        add('4 sealing', lambda: [(sealer.seal(e['title']), sealer.seal(e['body']), sealer.seal_json(encoded(e['metadata']))) for e in events])
        add('5 words hashed for the index', lambda: [(sealer.words(e['title']), sealer.words(e['body'])) for e in events])
        with tempfile.TemporaryDirectory(dir=Path.home() / '.cache/core-events/work') as folder:
            store = assistant.Store(Path(folder) / 'events.sqlite', protect=True)
            store.accounts = [ACCOUNT]

            def keep():
                for at in range(0, COUNT, 4):
                    store.commit_page('work', None, events[at:at + 4], record_sync=False, history=True)
            add('6 page commits of 4 (holds 3, 4, 5)', keep)
    print(platform.machine(), platform.python_version(), 'sqlite', sqlite3.sqlite_version, 'mails', COUNT, 'repeats', REPEATS, f'answer {size / 1024:.1f} KB each')
    for name, found in rows.items():
        print(f'{name:38} ms per mail median {statistics.median(found):7.3f}  min {min(found):7.3f}  max {max(found):7.3f}')
    print('peak RSS MB', resource.getrusage(resource.RUSAGE_SELF).ru_maxrss // 1024)


if __name__ == '__main__':
    main()
