"""Versions side by side on one of stream M's stores (bench/core/data.py), their Graphs compared.

    python3 bench/graph/versions.py MADE_STORE WORK_FOLDER REPEATS VERSION...

Per version, on a copy of its own: a cold build, then builds after 100 new mails and after a merge of two people (a build
after nothing changed is no case: the graph worker skips it, GRAPH_KEEP_SECONDS), REPEATS times over (medians). After each step its Graph must equal today's on the same rows."""
import json
import os
import shutil
import statistics
import subprocess
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))


def built(folder, version):
    done = subprocess.run([sys.executable, str(HERE / 'profile_build.py'), str(folder), '--with=' + version], capture_output=True, text=True)
    if done.returncode:
        raise SystemExit(f'{version}: ' + done.stderr[-3000:])
    return json.loads(done.stdout.strip().splitlines()[-1])


CHANGE = '''
import sys
sys.path.insert(0, {here!r})
from pathlib import Path
import stores
h = stores.ready({folder!r})
import datetime as dt, json, random, sqlite3
import machine.main as machine_main
store = machine_main.Store(Path({folder!r}) / 'events.sqlite')
what, step = {what!r}, {step}
rnd = random.Random(step)
if what == 'mail':
    with store.connect() as db:
        rows = [(r['account_id'], json.loads(r['metadata'])) for r in db.execute("SELECT account_id,metadata FROM events WHERE kind='gmail.message' AND deleted=0 ORDER BY id DESC LIMIT 3000")]
    batch = [dict(account_id=a, source_id=f'new-{{step}}-{{i}}', kind='gmail.message', occurred_at=(h.NOW - dt.timedelta(minutes=rnd.randrange(900))).isoformat(), title='New', body='Hello',
                  deleted=False, metadata=dict(m, **{{'message-id': f'<new-{{step}}-{{i}}@x>'}})) for i, (a, m) in enumerate(rnd.sample(rows, 100))]
    for account in dict.fromkeys(b['account_id'] for b in batch):
        store.commit_page(account, dict(), [b for b in batch if b['account_id'] == account], record_sync=False)
elif what == 'merge':
    import graph
    with store.connect() as db:
        top = [r[0] for r in db.execute("SELECT id FROM graph_nodes WHERE kind='person' ORDER BY strength DESC, id LIMIT 40")]
        graph.merge(db, *rnd.sample(top, 2), True, h.NOW.isoformat(), source='owner')
'''
OUTPUTS = '''
import sys
sys.path.insert(0, {here!r})
import json, stores
h = stores.ready({folder!r})
import graph_equality
from pathlib import Path
import machine.main as machine_main
print(json.dumps(graph_equality.outputs(machine_main.Store(Path({folder!r}) / 'events.sqlite'))))
'''


def python(code):
    done = subprocess.run([sys.executable, '-c', code], capture_output=True, text=True, cwd=HERE.parent.parent)
    if done.returncode:
        raise SystemExit(done.stderr[-3000:])
    return done.stdout


def main():
    made, work, repeats, versions = Path(sys.argv[1]).resolve(), Path(sys.argv[2]).resolve(), int(sys.argv[3]), sys.argv[4:]
    times = {}
    for run in range(repeats):
        wanted = {}
        for version in versions:
            folder = work / version.replace(':', '-')
            shutil.rmtree(folder, ignore_errors=True)
            shutil.copytree(made, folder)
            for step, what in enumerate(('cold', 'mail', 'merge')):
                meant = os.environ.get('GRAPH_VECTORS') == '1' and __import__('vectors')
                if what in ('mail', 'merge'):
                    python(CHANGE.format(here=str(HERE), folder=str(folder), what=what, step=run * 10 + step))
                if meant:
                    meant.fill(folder / 'events.sqlite')
                found = built(folder, version)
                times.setdefault((what, version), []).append(found)
                if run == 0:
                    out = json.loads(python(OUTPUTS.format(here=str(HERE), folder=str(folder)).strip()))
                    want = wanted.setdefault(what, out)
                    differs = {t: (len(set(out[t]) - set(want[t])), len(set(want[t]) - set(out[t]))) for t in want if out.get(t) != want[t]}
                    print(f'{what} {version}:', 'equal' if not differs else f'DIFFERS {differs}', flush=True)
            shutil.rmtree(folder, ignore_errors=True)
    for (what, version), found in times.items():
        cpu = [f['cpu_ms'] for f in found]
        passes = {k: round(statistics.median(f['pass_cpu_ms'][k] for f in found)) for k in found[0]['pass_cpu_ms']}
        print(f"{what:8} {version:12} cpu {statistics.median(cpu):7.0f} ({min(cpu)}-{max(cpu)}) wall {statistics.median(f['wall_ms'] for f in found):7.0f} peak "
              f"{statistics.median(f['peak_mb'] for f in found):4.0f} MB |", ' '.join(f'{k}={v}' for k, v in sorted(passes.items(), key=lambda p: -p[1])[:6]), '|', found[-1]['days'])


if __name__ == '__main__':
    main()
