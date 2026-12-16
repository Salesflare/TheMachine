"""Measure warm Inbox searches over 100,000 synthetic messages in a sealed store."""
import json
import statistics
import sys
import tempfile
import time
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from machine.app.inbox_search import search
from machine.main import Store

ACCOUNTS = [{'id': 'lab', 'service': 'gmail', 'boundary': 'work:lab'}]


def main():
    with tempfile.TemporaryDirectory(prefix='inbox-search-') as folder:
        store = Store(Path(folder) / 'events.sqlite', protect=True)
        def row(i):
            thread = i % 1000 if i else 'quiet'
            at = f'2026-10-{1 + i // 5000:02}T12:{(i // 60) % 60:02}:{i % 60:02}+00:00'
            name = 'Équinox Céramic' if not i else f'Fixture {thread}'
            text = 'Spectrometer readings are in the lighthouse.' if i % 5001 == 0 else 'The weekly crate list has been checked.'
            return ('lab', f'm{i}', 'gmail.message', at, 'Studio inventory', text,
                    json.dumps({'thread_id': str(thread), 'from': f'{name} <fixture{thread}@example.invalid>', 'to': 'owner@example.invalid'}), '', at)
        with store.connect() as db:
            db.executemany('INSERT INTO events(account_id,source_id,kind,occurred_at,title,body,metadata,content_hash,ingested_at) '
                           'VALUES (?,?,?,?,?,?,?,?,?)', (row(i) for i in range(100_000)))
        with store.connect() as db:
            cache = {}
            for q in ('equi cer', 'spectrometer', 'weekly', 'notfound'):
                elapsed = []
                for n in range(8):
                    start = time.perf_counter()
                    result = search(db, ACCOUNTS, ['owner@example.invalid'], (), (), q, cache=cache)
                    if n:
                        elapsed.append(1000 * (time.perf_counter() - start))
                print(f'{q}: {statistics.median(elapsed):.0f} ms median, {max(elapsed):.0f} ms max; '
                      f"{len(result['names'])} names + {len(result['messages'])} messages", flush=True)


if __name__ == '__main__':
    main()
