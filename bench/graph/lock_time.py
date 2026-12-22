"""How long a build holds the write lock, and for what: python3 bench/graph/lock_time.py STORE_COPY [--with=VERSION].
From the publish's BEGIN IMMEDIATE to the end of its COMMIT, split per step; nested steps are shown apart (table ...)."""
import json
import sys
import time
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import stores  # noqa: E402

folder = Path(sys.argv[1]).resolve()
harness = stores.ready(folder)
import graph  # noqa: E402
import graph_apart  # noqa: E402
import graph_joins  # noqa: E402
import graph_publish  # noqa: E402
import mail_senders  # noqa: E402
import message_seal  # noqa: E402
from machine.graph import setup  # noqa: E402
from machine.store import graph_history  # noqa: E402

graph_history.KEEP = False
version = next((a[7:] for a in sys.argv if a.startswith('--with=')), 'today')
if version != 'today':
    name, _, kernel = version.partition(':')
    __import__(name).install(*([kernel] if kernel else []))
steps, held, since = {}, [], None


class Connection(message_seal.Connection):
    """The build's own connection, its lock timed: execute sees BEGIN IMMEDIATE and COMMIT."""

    def execute(self, sql, *args):
        global since
        at = time.perf_counter()
        found = super().execute(sql, *args)
        if sql == 'BEGIN IMMEDIATE':
            since = time.perf_counter()
            steps.clear()
        elif sql == 'COMMIT' and since is not None:
            steps['commit'] = time.perf_counter() - at
            held.append((time.perf_counter() - since, dict(steps)))
            since = None
        return found


message_seal.Connection, inner = Connection, message_seal.Connection


def timed(owner, name, label=None):
    run = getattr(owner, name)

    def wrapped(*args, **kwargs):
        at = time.perf_counter()
        try:
            return run(*args, **kwargs)
        finally:
            key = label(args) if callable(label) else label or name
            steps[key] = steps.get(key, 0) + time.perf_counter() - at
    setattr(owner, name, wrapped)


timed(graph_publish, 'replace', lambda args: 'table ' + args[1])
timed(graph_publish, 'publish', 'publish (its tables)')
timed(graph_history, 'publish', 'history links')
timed(graph, 'side_changes')
timed(graph, 'fill_orgs')
timed(graph, 'fold_self_records')
timed(graph_joins, 'private_parts')
timed(graph_joins, 'keep_private')
timed(setup, 'counters')
timed(setup, 'mark')
timed(mail_senders.Hidden, 'publish', 'hidden senders')
db = graph_apart._connect(str(stores.database(folder)), message_seal.load_key(stores.database(folder)), True)
start = time.perf_counter()
graph.build(db, harness.CONFIG, harness.NOW.isoformat(), history=True)
whole = time.perf_counter() - start
print(json.dumps({'store': folder.name, 'version': version, 'build_ms': round(whole * 1000), 'locks_ms': [round(t * 1000) for t, _ in held],
                  'last_lock_ms': {k: round(v * 1000) for k, v in sorted(held[-1][1].items(), key=lambda p: -p[1]) if v > .0005}}))
