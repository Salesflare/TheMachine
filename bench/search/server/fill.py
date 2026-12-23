"""The first fill in the background while someone searches, beside what else a Machine runs. python fill.py REPO DATA PROGRAM MODEL SECONDS LABEL
A search every 3 seconds; first without the fill, then with it."""
import json, os, shutil, sys, threading, time
from pathlib import Path
repo, data, program, model, seconds, label = sys.argv[1:]
sys.path.insert(0, repo)
from machine.main import Store
from machine.search import embeddings as e
assert e.__file__.startswith(repo)
work = Path('/root/w/fill-data')
if not work.exists(): shutil.copytree(data, work)
store = Store(work / 'events.sqlite')
S = {'program': program, 'file': model, 'model': 'g', 'dims': 256}
with store.connect() as db:
    e.ensure(db); accounts = [r[0] for r in db.execute('SELECT DISTINCT account_id FROM events')]
asks = [q['text'] for q in map(json.loads, open('/root/set/questions.jsonl')) if q['kind'] == 'ask' and q['split'] == 'dev']
def status(pid):
    return {l.split(':')[0]: int(l.split()[1]) // 1024 for l in open(f'/proc/{pid}/status') if l.startswith(('VmHWM', 'RssAnon', 'RssFile', 'VmSwap'))}
def machine():
    m = {l.split(':')[0]: int(l.split()[1]) // 1024 for l in open('/proc/meminfo')}
    v = {l.split()[0]: int(l.split()[1]) for l in open('/proc/vmstat')}
    return {'available_mb': m['MemAvailable'], 'swap_used_mb': m['SwapTotal'] - m['SwapFree'], 'majfault': v['pgmajfault'], 'swapped_in': v['pswpin']}
def searches(until, at=[0]):
    out = []
    while time.monotonic() < until:
        t = time.perf_counter(); e.related(store.connect, S, accounts, query=asks[at[0] % len(asks)], timeout=60); out.append(time.perf_counter() - t); at[0] += 1
        time.sleep(3)
    return out
q = lambda xs, p: round(1000 * sorted(xs)[int(p * (len(xs) - 1))], 1)
row = lambda xs: {'n': len(xs), 'p50': q(xs, .5), 'p95': q(xs, .95), 'max': q(xs, 1)}
e.related(store.connect, S, accounts, query=asks[0], timeout=60)
before = machine(); quiet = searches(time.monotonic() + float(seconds) / 2); mid = machine()
stop, done, low = threading.Event(), [0], [10 ** 9]
def fill():
    with e.background():
        while not stop.is_set():
            done[0] += e.embed_pending(store.connect, S, 16, history=done[0] % 2 == 0) or e.embed_pending(store.connect, S, 16) or 0
            low[0] = min(low[0], machine()['available_mb'])
t = threading.Thread(target=fill); t0 = time.monotonic(); t.start()
busy = searches(time.monotonic() + float(seconds)); took = time.monotonic() - t0
programs = {'search': status(e.SEARCHES.child.pid), 'background': status(e.BACKGROUND.child.pid)}
stop.set(); t.join(); after = machine()
print(json.dumps({'label': label, 'search_alone_ms': row(quiet), 'search_during_fill_ms': row(busy), 'filled': done[0], 'per_second': round(done[0] / took, 2),
                  'hours_per_100k': round(1e5 / (done[0] / took) / 3600, 1), 'programs_mb': programs, 'app_mb': status(os.getpid()), 'before': before, 'mid': mid, 'after': after, 'lowest_available_mb': low[0]}), flush=True)
