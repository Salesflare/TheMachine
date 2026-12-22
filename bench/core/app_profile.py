"""Where the app's time and memory go, on a store made by data.py. Each part is a process of its own; prints one JSON line.

    python3 bench/core/app_profile.py start FOLDER       start-up by step: seconds and memory after each
    python3 bench/core/app_profile.py steps FOLDER [N]   every background step N times (3): seconds, CPU, memory, bytes read
    python3 bench/core/app_profile.py kinds FOLDER       the same steps once under cProfile: SQL, sealing, JSON, regex, other Python
    python3 bench/core/app_profile.py requests FOLDER quiet|busy|steps|builds [N]   p50/p95/p99 of the main pages (N
                                                         each, 60), alone or beside the background steps, Graph builds or both (busy)
    python3 bench/core/app_profile.py graph FOLDER [N]   Graph builds in a child, N times (3): cold, again, after 100 new mails

Work on a copy of the store: steps and requests write. Linux only (/proc). No model, no network, no OpenClaw."""
import contextlib
import cProfile
import json
import logging
import os
import pstats
import re
import resource
import statistics
import sys
import threading
import time
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path[:0] = [str(HERE), str(HERE.parents[1]), str(HERE.parents[1] / 'tests')]
import data  # noqa: E402

BEGAN = time.monotonic()
HEADERS = {'Host': 'machine.example:8443', 'Tailscale-User-Login': data.OWNER}
# Steps that need a program, a browser, a network or a person's press, or that run once in a Machine's life
SKIPPED = re.compile('undo|signin|browser|bring_in|notes_people|history_notes|passage|history_embed|_handled|memory_rebuild|update_watch|error_reports|'
                     'openclaw_records|missed_work|preparation_run|routine_recipe|routines_sort|gbrain|voice')


def memory(what='VmRSS'):
    return round(int(re.search(what + r':\s+(\d+)', Path('/proc/self/status').read_text())[1]) / 1024, 1)


def fresh_peak():
    Path('/proc/self/clear_refs').write_text('5')


def read_bytes():
    return {k: int(v) for k, v in (line.split(': ') for line in Path('/proc/self/io').read_text().splitlines())}


def spread(values):
    values = sorted(values)
    at = lambda share: round(values[min(len(values) - 1, int(len(values) * share))] * 1000, 1)
    return {'n': len(values), 'p50': at(.5), 'p95': at(.95), 'p99': at(.99), 'most': round(values[-1] * 1000, 1)}


def say(**found):
    print(json.dumps(found), flush=True)


def app_of(folder):
    data.clock()
    folder = Path(folder).resolve()
    os.environ['HOME'] = str(folder)
    if os.environ.get('BENCH_LOG') == 'all':  # every write lock held over 0.2 s, none left out
        from machine import timing
        timing.SLOW_WRITE_SECONDS, timing.SLOW_WRITE_WINDOW = .2, 0
    if os.environ.get('BENCH_LOG'):  # the app's own lines on standard error, such as who held the write lock over 2 s
        logging.basicConfig(level=logging.WARNING)
    else:
        logging.disable(logging.ERROR)
    import assistant
    made = json.loads((folder / 'made.json').read_text())
    return assistant.App({**data.config(folder, made['size']), **({'embeddings': data.MODEL} if made.get('vectors') else {})})


def start(folder):
    marks = [('python and this script', time.monotonic() - BEGAN, memory())]
    data.clock()
    os.environ['HOME'] = str(Path(folder).resolve())
    for name in ('sqlite3', 'http.server', 'graph', 'assistant'):
        began = time.monotonic()
        __import__(name)
        marks.append(('import ' + name, time.monotonic() - began, memory()))
    began = time.monotonic()
    app = app_of(folder)
    marks.append(('App()', time.monotonic() - began, memory()))
    began = time.monotonic()
    with serving(app) as ask:
        marks.append(('serving', time.monotonic() - began, memory()))
        for path in ('/', '/api/status', '/api/status'):
            began = time.monotonic()
            ask(path)
            marks.append(('GET ' + path, time.monotonic() - began, memory()))
        say(part='start', marks=[{'step': n, 'ms': round(s * 1000), 'mb': m} for n, s, m in marks], modules=len(sys.modules), threads=threading.active_count())
        sys.stdout.flush()
        os._exit(0)


class Cleanups:
    """What tests/served.py asks of a test."""

    def __init__(self, app):
        self.app, self.after = app, []

    def addCleanup(self, call, *args):
        self.after.append((call, args))

    def assertTrue(self, value, why=''):
        assert value, why


@contextlib.contextmanager
def serving(app):
    """The app's real web server with its workers stubbed; yields ask(path) -> (code, bytes)."""
    import http.client
    from unittest.mock import patch
    import served
    workers = [n for n in dir(type(app)) if n.endswith('_worker') and n not in served.BACKGROUND]
    port = served.serve(Cleanups(app), patches=[patch.object(type(app), n) for n in workers])

    def ask(path):
        connection = http.client.HTTPConnection('127.0.0.1', port, timeout=120)
        connection.request('GET', path, headers={**HEADERS, 'Accept-Encoding': 'gzip'})
        answer = connection.getresponse()
        size = len(answer.read())
        connection.close()
        return answer.status, size
    yield ask


MAKERS = {}


def mails(app, count, stamp):
    """New mail coming in, as a sync's page brings it."""
    maker = MAKERS.get(1) or MAKERS.setdefault(1, data.Maker('small', seed=1000))
    rnd = __import__('random').Random(stamp)
    events = []
    while len(events) < count:
        events += maker.gmail(rnd, 'work-gmail', data.NOW - data.dt.timedelta(minutes=30 + stamp % 500), f'new{stamp}-{len(events)}')
    return app.store.commit_page('work-gmail', {}, events[:count], record_sync=False)


def background(app):
    """{name: call} of what the workers do over and over, each by its own name."""
    counter = iter(range(10 ** 9))
    MAKERS.setdefault(1, data.Maker('small', seed=1000))  # made before anything is timed
    out = {'20 new mails': lambda: mails(app, 20, next(counter)), 'answered_elsewhere': app.store.answered_elsewhere, 'graph_freshness': app.graph_freshness}
    for name in sorted(n for n in dir(type(app)) if n.endswith('_step') and not SKIPPED.search(n)):
        out[name] = getattr(app, name)
    return out


def on_thread(call, wait=300):
    """call() on a thread of its own, as in the service: (seconds, CPU seconds, error)."""
    found = {}

    def work():
        from machine.timing import round_connections
        cpu = time.thread_time()
        try:
            with round_connections():
                call()
            found['error'] = ''
        except BaseException as error:  # noqa: BLE001
            found['error'] = f'{type(error).__name__}: {str(error)[:80]}'
        found['cpu'] = time.thread_time() - cpu
    began, thread = time.monotonic(), threading.Thread(target=work, daemon=True)
    thread.start()
    thread.join(wait)
    return time.monotonic() - began, found.get('cpu', -1.0), found.get('error', 'still running')


OPENED = [0, 0]  # database connections opened, and Store.connect blocks asked for


def count_connections():
    """Count what Store._connect opens, and how often a step asks for one (a round's kept one is asked for, not opened)."""
    from machine.store import core
    real, asked = core.sqlite3.connect, core.StoreCore._connect

    class Counting:
        def __getattr__(self, name):
            return getattr(__import__('sqlite3'), name)

        def connect(self, *args, **kwargs):
            OPENED[0] += 1
            return real(*args, **kwargs)

    def ask(self, *args, **kwargs):
        OPENED[1] += 1
        return asked(self, *args, **kwargs)
    core.sqlite3, core.StoreCore._connect = Counting(), ask


def steps(folder, rounds=3):
    app, table = app_of(folder), {}
    count_connections()
    first = memory()
    for turn in range(rounds):
        for name, call in background(app).items():
            fresh_peak()
            before, io, opened = memory(), read_bytes(), list(OPENED)
            took, cpu, error = on_thread(call)
            now = read_bytes()
            table.setdefault(name, []).append({'s': took, 'cpu': cpu, 'grew': memory() - before, 'peak': memory('VmHWM') - before,
                                               'read': (now['rchar'] - io['rchar']) / 1e6, 'wrote': (now['wchar'] - io['wchar']) / 1e6, 'error': error,
                                               'opened': OPENED[0] - opened[0], 'asked': OPENED[1] - opened[1]})
    out = []
    for name, runs in table.items():
        middle = lambda key: round(statistics.median(r[key] for r in runs), 3)
        out.append({'step': name, 'first_ms': round(runs[0]['s'] * 1000), 'ms': round(middle('s') * 1000), 'cpu_ms': round(middle('cpu') * 1000),
                    'least_ms': round(min(r['s'] for r in runs) * 1000), 'most_ms': round(max(r['s'] for r in runs) * 1000), 'peak_mb': round(max(r['peak'] for r in runs), 1),
                    'read_mb': round(middle('read'), 1), 'wrote_mb': round(middle('wrote'), 2), 'opened': middle('opened'), 'asked': middle('asked'), **({'error': runs[-1]['error']} if runs[-1]['error'] else {})})
    say(part='steps', rounds=rounds, start_mb=first, end_mb=memory(), steps=sorted(out, key=lambda r: -r['ms']))
    sys.stdout.flush()
    os._exit(0)


def kind_of(function):
    """What a line of cProfile's table is about, by who does the work. SQL includes the sealer's calls made from inside SQLite."""
    file, _, name = function
    text = file + ' ' + name
    if 'sqlite3' in text or (file == '~' and re.search(r'execute|fetch|commit|cursor|connect', name)):
        return 'sql'
    if 'message_seal' in file or re.search('hashlib|hmac|_hashlib|EVP|ctypes', text):
        return 'sealing'
    if 'json' in text:
        return 'json'
    if re.search(r'\bre\b|sre_|re\.Pattern|re/', text):
        return 'regex'
    return 'waiting' if re.search('acquire|sleep|select|poll|wait', name) and file == '~' else 'python'


def kinds(folder):
    app, out = app_of(folder), []
    for name, call in [*background(app).items(), ('graph build in-process', lambda: app.graph_build())]:
        on_thread(call)  # caches warm, as in a service that runs for a while
        table, run = cProfile.Profile(), {}

        def profiled(call=call, table=table):
            table.runcall(call)
        took, cpu, error = on_thread(profiled, 900)
        if cpu < 0:
            continue
        stats = pstats.Stats(table).stats
        for function, (_, _, own, _, _) in stats.items():
            run[kind_of(function)] = run.get(kind_of(function), 0) + own
        if took >= .02:
            top = sorted(stats.items(), key=lambda i: -i[1][2])[:6]
            out.append({'step': name, 'ms': round(took * 1000), 'cpu_ms': round(cpu * 1000), 'share': {k: round(v / max(sum(run.values()), 1e-9), 2) for k, v in sorted(run.items(), key=lambda i: -i[1])},
                        'top': [f'{Path(f[0]).name}:{f[1]} {f[2]} {round(v[2] * 1000)}ms x{v[0]}' for f, v in top], 'error': error})
    say(part='kinds', steps=sorted(out, key=lambda r: -r['ms']))
    sys.stdout.flush()
    os._exit(0)


PAGES = ('/', '/api/status', '/api/reviews/live', '/api/inbox', '/api/graph', '/api/graph/list?list=people', '/api/graph/list?list=orgs',
         f'/api/calendar?from={data.NOW:%Y-%m-%dT00:00:00Z}&to={data.NOW + data.dt.timedelta(days=7):%Y-%m-%dT00:00:00Z}', '/api/activity',
         '/api/events?account=all&words=1&q=', '/api/settings')


def requests(folder, how, count=60):
    global PAGES
    word = data.Text(7).words[300]  # neither rare nor everywhere
    app, stop, locks, built = app_of(folder), threading.Event(), [], [0, 0]

    def writer():  # a small write four times a second: how long the database's write lock keeps it waiting
        import sqlite3
        db = sqlite3.connect(app.store.path, timeout=60, isolation_level=None)
        db.execute('CREATE TABLE IF NOT EXISTS bench_lock(n INTEGER)')
        while not stop.wait(.25):
            began = time.monotonic()
            db.execute('BEGIN IMMEDIATE')
            locks.append(time.monotonic() - began)
            db.execute('COMMIT')

    def busy():
        calls = background(app)
        while not stop.is_set():
            for call in calls.values():
                if stop.is_set():
                    return
                on_thread(call)

    def building():  # as graph_worker does: never the write lock for a whole build; one that met an edit tries again
        import graph
        while not stop.is_set():
            try:
                app.graph_build(apart=True, lock_last=False)
                built[0] += 1
            except graph.Outdated:
                built[1] += 1
    with serving(app) as ask:
        PAGES = tuple(p + word if p.endswith('q=') else p for p in PAGES)
        for path in PAGES:
            ask(path)
        for work in (writer, *{'busy': (busy, building), 'steps': (busy,), 'builds': (building,)}.get(how, ())):
            threading.Thread(target=work, daemon=True).start()
        fresh_peak()
        took, codes = {p: [] for p in PAGES}, {}
        for _ in range(count):
            for path in PAGES:
                began = time.monotonic()
                codes[path] = ask(path)
                took[path].append(time.monotonic() - began)
                time.sleep(.02)
        stop.set()
        say(part='requests', how=how, pages={p: {**spread(v), 'code': codes[p][0], 'kb': codes[p][1] >> 10} for p, v in took.items()},
            write_lock_wait=spread(locks), builds={'done': built[0], 'met an edit': built[1]}, rss_mb=memory(), peak_mb=memory('VmHWM'))
        os._exit(0)


def graph_builds(folder, rounds=3):
    app, out = app_of(folder), []

    def build(what):
        before, began = resource.getrusage(resource.RUSAGE_CHILDREN), time.monotonic()
        made = app.graph_build(apart=True)
        took, after = time.monotonic() - began, resource.getrusage(resource.RUSAGE_CHILDREN)
        out.append({'what': what, 's': round(took, 2), 'cpu': round(after.ru_utime + after.ru_stime - before.ru_utime - before.ru_stime, 2),
                    'most_child_mb': after.ru_maxrss >> 10, 'laps': {k: v for k, v in (made or {}).items() if isinstance(v, (int, float, dict)) and k != 'mark'}})
    build('cold')
    for n in range(rounds):
        build('again')
        mails(app, 100, 7000 + n)
        build('after 100 new mails')
    with app.store.connect() as db:
        nodes = dict(db.execute('SELECT kind,count(*) FROM graph_nodes GROUP BY kind').fetchall())
    say(part='graph', builds=out, nodes=nodes, app_mb=memory())
    os._exit(0)


if __name__ == '__main__':
    if len(sys.argv) < 3 or sys.argv[1] not in ('start', 'steps', 'kinds', 'requests', 'graph'):
        raise SystemExit(__doc__)
    part, where, rest = sys.argv[1], sys.argv[2], sys.argv[3:]
    if part == 'requests':
        requests(where, rest[0], int(rest[1]) if len(rest) > 1 else 60)
    else:
        {'start': start, 'steps': steps, 'kinds': kinds, 'graph': graph_builds}[part](where, *map(int, rest))
