"""The two kernels on the same days: every list of every day's summary compared, in order, and the time of each.

    python3 bench/graph/kernels_same.py STORE_FOLDER [REPEATS]

Give it a copy: opening a store with the app's code can write to it.
Times are CPU of this process: the Python kernel (open, scan, sums, write as JSON, seal) against the Rust one (the same, plus
reading its answer back into Python), and where the Rust one's time goes."""
import gc
import json
import statistics
import sys
import time
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import stores  # noqa: E402

folder, repeats = Path(sys.argv[1]).resolve(), int(sys.argv[2]) if len(sys.argv) > 2 else 1
harness = stores.ready(folder)
if '--no-gc' in sys.argv:
    gc.disable()
import machine.main as machine_main  # noqa: E402
import graph  # noqa: E402
import mail_senders  # noqa: E402
import day_kernel  # noqa: E402
import days  # noqa: E402
import onepass  # noqa: E402
import rust_kernel  # noqa: E402

onepass.install()
store = machine_main.Store(stores.database(folder))
with store.connect() as db:
    raw = db.cursor()
    raw.row_factory = None
    owner = graph.Owner(harness.CONFIG, db)
    by_day = {}
    for row in raw.execute('SELECT id,account_id,kind,occurred_at,metadata FROM events WHERE deleted=0 ORDER BY occurred_at,id'):
        by_day.setdefault(row[3][:10], []).append(row)
    sealer, tz = getattr(db, 'sealer', None), graph.owner_tz(harness.CONFIG)
    side = {a['id']: graph.account_side(a) for a in harness.CONFIG['accounts']}
    times = {'python': [], 'rust': []}
    for run in range(repeats):
        got = {}
        for name in ('python', 'rust'):
            if name == 'rust':
                kernel, help_ = rust_kernel.make(db, owner)
            else:
                opened = onepass.opener(db)
                for f in (mail_senders.addresses, mail_senders.bulk):
                    getattr(f, 'cache_clear', lambda: None)()
            start, parts, wrote, out = time.process_time(), [], set(), []
            for found in by_day.values():
                if name == 'rust':
                    day = rust_kernel.Day(kernel, help_, db, found, owner)
                else:
                    day = day_kernel.Day([(e, a, k, graph.parse_time(at), at, m) for e, a, k, at, text in found if (m := opened(text)) is not None])
                scan = day.scan(owner)
                wrote.update(a for _, to in scan['wrote'] for a in to)
                parts.append((day, scan))
            ctx = day_kernel.Context(owner, wrote, mail_senders.owner_kept(db), graph.resources(db), graph.not_resources(db), graph.hidden(db), lambda i: False, harness.NOW, tz, side)
            for day, scan in parts:
                sums = day.sums(ctx, {'copy': set(), 'unsub': set()})
                if getattr(day, 'text', None):
                    sealed = [kernel.seal(t) for t in day.text] if sealer else day.text
                    if run == 0:
                        sums['events'] = json.loads(day.text[1])
                else:
                    events = sums.pop('events')
                    sealed = [days.pack(sealer, sums), days.pack(sealer, events)]
                    sums['events'] = events
                if run == 0:
                    sums.pop('made', None)
                    out.append((scan, sums))
            times[name].append((time.process_time() - start) * 1000)
            got[name] = out
        if run == 0:
            bad = 0
            for (scan_p, sums_p), (scan_r, sums_r), day in zip(got['python'], got['rust'], by_day):
                a, b = json.loads(json.dumps([scan_p, sums_p])), json.loads(json.dumps([scan_r, sums_r]))
                if a != b:
                    bad += 1
                    if bad < 6:
                        for part, x, y in [('scan ' + k, a[0][k], b[0][k]) for k in a[0]] + [(k, a[1][k], b[1].get(k)) for k in a[1]]:
                            if x != y:
                                first = next(((p, q) for p, q in zip(x, y) if p != q), (len(x), len(y))) if isinstance(x, list) else (x, y)
                                print(day, part, 'python', str(first[0])[:300], 'rust', str(first[1])[:300])
            print(f"{sum(map(len, by_day.values()))} rows, {len(by_day)} days: {len(by_day) - bad} the same, {bad} differ")
    spent, asked = kernel.spent()
    print(json.dumps({'store': folder.name, 'gc': gc.isenabled(), 'python_ms': round(statistics.median(times['python'])), 'rust_ms': round(statistics.median(times['rust'])),
                      'rust_parts_ms': dict(zip(('open', 'read', 'rules_with_python_asked', 'write'), (round(s) for s in spent))),
                      'python_reads_answer_ms': round(rust_kernel.SPENT['load_ms'] / repeats), 'python_asked': asked, 'unusual_days': rust_kernel.SPENT['unusual_days']}))
