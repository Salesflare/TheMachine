"""Times the dashboard's status poll on a busy Machine: synthetic rows in a temp DB, a worker committing between polls
(as syncs and the Network do every few seconds) and another thread running Python the whole time (as a review getting
its messages ready does). A status build makes about a thousand reads, and each waits its turn behind that thread, so
a poll that builds takes many times its quiet time.

Run: python3 tests/status_poll_measure.py <checkout> [mails, 20000 by default] [to-dos, 1500 by default] [polls, 12].
It prints each poll's time and the median and slowest, with and without the busy thread. Point <checkout> at an older
checkout for the numbers before a change."""
import datetime as dt
import logging
import statistics
import sys
import tempfile
import threading
import time
from pathlib import Path

ROOT = Path(sys.argv[1]).resolve()
sys.path.insert(0, str(ROOT)); sys.path.insert(0, str(ROOT / 'tests'))
import machine.main as machine_main  # noqa: E402
from machine import timing  # noqa: E402

MAILS = int(sys.argv[2]) if len(sys.argv) > 2 else 20000
TODOS = int(sys.argv[3]) if len(sys.argv) > 3 else 1500
POLLS = int(sys.argv[4]) if len(sys.argv) > 4 else 12
NOW = dt.datetime.now(dt.timezone.utc).replace(microsecond=0)
WORK = {'id': 'work', 'email': 'owner@acme.example', 'service': 'gmail', 'boundary': 'work:Acme'}
logging.getLogger('personal-assistant').setLevel(logging.CRITICAL)  # parts of a bare App the status leaves out


def mail(n):
    return {'account_id': 'work', 'source_id': f'm{n}', 'kind': 'gmail.message', 'occurred_at': (NOW - dt.timedelta(minutes=n)).isoformat(),
            'title': f'Mail {n}', 'body': 'Hello, the numbers for this week are attached. ' * 8, 'deleted': False,
            'metadata': {'from': f'Sam Lee <sam{n % 300}@client.example>', 'to': 'owner@acme.example', 'labels': ['INBOX'], 'thread_id': f't{n}'}}


def poll(app):
    """One dashboard poll, as the request handler answers it (a GET: its reads timed, its connections closed at the end)."""
    timing._REQUEST_TIMING.value = spent = {'db_wait': 0.0, 'db_held': 0.0, 'db_connections': 0, 'read': True}
    began = time.perf_counter()
    try:
        app.action('status', {'full': True, 'done': 25})
    finally:
        timing._REQUEST_TIMING.value = None
        timing.close_kept(spent)
    return time.perf_counter() - began


def busy(stop):
    while not stop.is_set():
        sum(i * i for i in range(2000))


with tempfile.TemporaryDirectory() as folder:
    store = machine_main.Store(Path(folder) / 'events.sqlite')
    for start in range(0, MAILS, 2000):
        store.commit_page('work', {}, [mail(n) for n in range(start, min(MAILS, start + 2000))])
    with store.connect() as db:
        ids = [r['id'] for r in db.execute('SELECT id FROM events ORDER BY id LIMIT ?', (TODOS,))]
    for n, event_id in enumerate(ids):
        store.suggest(f'todo-{n}', f'Reply to Sam about item {n}', 'Body', [event_id])
    with store.connect() as db:  # most of them done, as on a Machine used for months
        db.execute("UPDATE suggestions SET status='completed' WHERE rowid % 10 != 0")
    app = object.__new__(machine_main.App)
    app.store, app.config_path, app.config = store, None, {'accounts': [WORK], 'database': str(store.path)}
    store.config = app.config
    poll(app); poll(app)
    for label, threads in (('quiet', 0), ('one busy thread', 1)):
        stop = threading.Event()
        running = [threading.Thread(target=busy, args=(stop,), daemon=True) for _ in range(threads)]
        for thread in running:
            thread.start()
        times = []
        for n in range(POLLS):
            store.commit_page('work', {}, [mail(MAILS + n + (0 if threads == 0 else POLLS))])  # a worker's commit: a build is due
            times.append(poll(app))
            time.sleep(0.5)  # the dashboard polls every few seconds
        stop.set()
        for thread in running:
            thread.join()
        print(f'{label}: polls {" ".join(f"{t:.2f}" for t in times)}')
        print(f'{label}: median {statistics.median(times):.2f}s, slowest {max(times):.2f}s')
