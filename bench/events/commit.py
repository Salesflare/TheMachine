"""Where a page commit's time goes in a filled, sealed store: python3 bench/events/commit.py <folder> <rows> [pages].
Fills <folder>/events.sqlite with made-up history once (kept for the next run), then commits pages of 4 as history and of 20 as
a live sync, and prints wall and CPU per page, the hottest functions and each SQL statement's share."""
import collections
import cProfile
import datetime as dt
import pstats
from pathlib import Path
import sqlite3
import statistics
import sys
import time

ROOT = Path(__file__).resolve().parents[2]
sys.path[:0] = [str(ROOT), str(Path(__file__).parent)]
import assistant  # noqa: E402
import mails  # noqa: E402
from machine import timing  # noqa: E402
from machine.sources import gmail  # noqa: E402

FOLDER, ROWS = Path(sys.argv[1]), int(sys.argv[2])
PAGES = int(sys.argv[3]) if len(sys.argv) > 3 else 40
ACCOUNT = {'id': 'work', 'service': 'gmail', 'email': 'owner@example.com', 'boundary': 'work:Example'}


def events(start, count, seed=1):
    return [e for n in range(start, start + count) if (e := gmail.message_event(ACCOUNT, mails.mail(n, seed)))]


def fill(store):
    with store.connect() as db:
        have = db.execute('SELECT count(*) FROM events').fetchone()[0]
    began, pool = time.time(), events(0, 1000)
    while have < ROWS:
        page = [{**e, 'source_id': f'fill-{have + k}', 'metadata': {**e['metadata'], 'thread_id': f'f{(have + k) // 3}'},
                 'occurred_at': (mails.START - dt.timedelta(minutes=17 * (have + k))).isoformat()} for k, e in enumerate(pool)]
        store.commit_page('work', None, page, record_sync=False, history=True)
        have += len(page)
    print(f'{have} rows, {store.path.stat().st_size / 1e6:.0f} MB, filled in {time.time() - began:.0f} s')


class Timed(timing.StoreConnection):
    spent = collections.Counter()
    calls = collections.Counter()

    def execute(self, sql, parameters=(), /):
        began = time.perf_counter()
        try:
            return super().execute(sql, parameters)
        finally:
            key = ' '.join(sql.split())[:110]
            Timed.spent[key] += time.perf_counter() - began
            Timed.calls[key] += 1

    def commit(self):
        began = time.perf_counter()
        try:
            return super().commit()
        finally:
            Timed.spent['COMMIT'] += time.perf_counter() - began
            Timed.calls['COMMIT'] += 1

    def __exit__(self, *error):
        began = time.perf_counter()
        try:
            return super().__exit__(*error)
        finally:
            Timed.spent['COMMIT (block end)'] += time.perf_counter() - began
            Timed.calls['COMMIT (block end)'] += 1


def main():
    FOLDER.mkdir(parents=True, exist_ok=True)
    store = assistant.Store(FOLDER / 'events.sqlite', protect=True)
    store.accounts = [ACCOUNT]
    store.config = {'accounts': [ACCOUNT]}
    fill(store)
    from machine.store import core
    core.StoreConnection = Timed
    run = int(time.time())
    for name, size, history in (('history, 4 a page', 4, True), ('live sync, 20 a page', 20, False)):
        pages = [[{**e, 'source_id': f'{run}-{size}-{p}-{k}'} for k, e in enumerate(events(p * size, size, 2 + size))] for p in range(PAGES)]
        Timed.spent.clear(), Timed.calls.clear()
        walls, cpus, profile = [], [], cProfile.Profile()
        for number, page in enumerate(pages):
            wall, cpu = time.perf_counter(), time.process_time()
            if number >= PAGES // 2:
                profile.enable()
            store.commit_page('work', None if history else {'mode': 'incremental', 'n': number}, page, record_sync=not history, history=history)
            profile.disable()
            if number < PAGES // 2:
                walls.append(time.perf_counter() - wall), cpus.append(time.process_time() - cpu)
        print(f'\n== {name}: wall p50 {statistics.median(walls) * 1000:.1f} ms, max {max(walls) * 1000:.1f}; CPU p50 {statistics.median(cpus) * 1000:.1f} ms')
        for key, spent in Timed.spent.most_common(12):
            print(f'  {spent * 1000 / PAGES:8.2f} ms a page  {Timed.calls[key] / PAGES:6.1f} calls  {key}')
        pstats.Stats(profile).sort_stats('tottime').print_stats(14)


if __name__ == '__main__':
    main()
