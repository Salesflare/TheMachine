"""What a person notices of a build: the Graph page, a search and a Done while one runs, against the same without one.

    python3 bench/graph/during.py MADE_STORE WORK_FOLDER REPEATS VERSION...

On a copy per run: this process plays the app (its own connections and code: graph.overview and graph.page, Store.events
with a word, Store.decide on an open to-do), one of the three every 0.2 s; a build runs beside it in a process of
its own, as the graph worker starts one, after 100 new mails. "none" is the same without a build, for as long. Prints per
version the median, the 95th percentile and the slowest of each, in ms. Not in it: the web server, the browser, the network."""
import json
import shutil
import statistics
import subprocess
import sys
import time
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
made, work, repeats, versions = Path(sys.argv[1]).resolve(), Path(sys.argv[2]).resolve(), int(sys.argv[3]), sys.argv[4:]
import stores  # noqa: E402
import versions as steps  # noqa: E402


def one(folder, version):
    """Run in a process of its own (--one): prints {what: [ms]}."""
    harness = stores.ready(folder)
    import graph
    import machine.main as machine_main
    store = machine_main.Store(folder / 'events.sqlite')
    store.accounts = harness.CONFIG['accounts']
    accounts = [a['id'] for a in store.accounts]
    with store.connect() as db:
        word = max((w for r in db.execute('SELECT title FROM events WHERE deleted=0 ORDER BY id DESC LIMIT 200') for w in str(r[0]).split() if w.isalpha()), key=len)
        todos = [r[0] for r in db.execute('SELECT id FROM suggestions s WHERE NOT EXISTS (SELECT 1 FROM decisions d WHERE d.suggestion_id=s.id) ORDER BY id')]

    def page():
        with store.connect() as db:
            graph.overview(db)
            graph.page(db, 'people')

    def search():
        store.events(accounts, query=word, limit=30)

    def done():
        if todos:
            todo = todos.pop()
            store.decide(todo, 'complete', '', f'during-{todo}', 'dashboard')
    kinds, times, n = (('Graph page', page), ('search', search), ('Done', done)), {}, 0
    for _, run in kinds[:2]:  # the app has been in use: its caches are warm
        run()
    child = subprocess.Popen([sys.executable, str(HERE / 'profile_build.py'), str(folder), '--with=' + version], stdout=subprocess.PIPE) if version != 'none' else None
    end = time.monotonic() + 12
    while child.poll() is None if child else time.monotonic() < end:
        name, run = kinds[n % 3]
        n += 1
        at = time.perf_counter()
        run()
        times.setdefault(name, []).append((time.perf_counter() - at) * 1000)
        time.sleep(.2)
    print(json.dumps({'times': times, 'build_ms': json.loads(child.stdout.read())['wall_ms'] if child else 0, 'todos_left': len(todos)}))


if __name__ == '__main__':
    if sys.argv[3] == '0':  # the process one() runs in
        one(made, versions[0])
        raise SystemExit
    for version in versions:
        every, builds = {}, []
        for n in range(repeats):
            folder = work / ('during-' + version.replace(':', '-'))
            shutil.rmtree(folder, ignore_errors=True)
            shutil.copytree(made, folder)
            if version != 'none':
                steps.built(folder, version)  # the Graph there already is, as this version leaves it
            steps.python(steps.CHANGE.format(here=str(HERE), folder=str(folder), what='mail', step=900 + n))
            done = subprocess.run([sys.executable, __file__, str(folder), str(work), '0', version], capture_output=True, text=True)
            if done.returncode:
                raise SystemExit(done.stderr[-2000:])
            found = json.loads(done.stdout.strip().splitlines()[-1])
            builds.append(found['build_ms'])
            for k, v in found['times'].items():
                every.setdefault(k, []).extend(v)
            shutil.rmtree(folder, ignore_errors=True)
        print(f'{version:10} build {statistics.median(builds):6.0f} ms |', ' | '.join(
            f"{k} n={len(v)} median {statistics.median(v):.0f} p95 {sorted(v)[int(len(v) * .95)]:.0f} slowest {max(v):.0f}" for k, v in every.items()), flush=True)
