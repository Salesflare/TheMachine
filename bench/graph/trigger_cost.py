"""What days.py's triggers, tables and index cost elsewhere: python3 bench/graph/trigger_cost.py EMPTY_FOLDER [ROWS] [REPEATS]
CPU of storing ROWS history rows in pages of 200, with and without them, in turns; and the file's size after."""
import json
import shutil
import statistics
import sys
import time
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import stores  # noqa: E402

folder, count, repeats = Path(sys.argv[1]).resolve(), int(sys.argv[2]) if len(sys.argv) > 2 else 10_000, int(sys.argv[3]) if len(sys.argv) > 3 else 5
folder.mkdir(parents=True, exist_ok=True)
h = stores.ready(folder)
import days  # noqa: E402

times, sizes = {False: [], True: []}, {}
for run in range(repeats * 2):
    on = bool(run % 2)
    shutil.rmtree(folder / 'store', ignore_errors=True)
    store, rows = h.make(folder / 'store', 'h', 200, live=50)
    if on:
        with store.connect() as db:
            db.isolation_level = None
            days.ensure(db, False)
    pages = [[rows.row(rows.when(31, 395)) for _ in range(200)] for _ in range(count // 200)]
    start = time.process_time()
    for page in pages:
        store.commit_page('work', None, page, record_sync=False, history=True)
    times[on].append((time.process_time() - start) * 1000)
    with store.connect() as db:
        db.execute('PRAGMA wal_checkpoint(TRUNCATE)')
    sizes[on] = (folder / 'store' / 'events.sqlite').stat().st_size
print(json.dumps({'rows': count, 'without_ms': round(statistics.median(times[False])), 'with_ms': round(statistics.median(times[True])),
                  'without': [round(t) for t in times[False]], 'with': [round(t) for t in times[True]],
                  'file_mb': [round(sizes[k] / 1e6, 2) for k in (False, True)]}))
