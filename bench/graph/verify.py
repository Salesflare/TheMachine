"""Equality of a version with today's full build, on tests/graph_equality.py's stores, cases and comparison.

    python3 bench/graph/verify.py FOLDER KIND N VERSION SEED [STEPS]

A store lives through STEPS random changes (every kind of the harness, each one's undo later at a random moment, and the
ones added here). After each change the version builds the store, once, as a Machine would (what it kept from its builds
before included); a copy taken just before is emptied of its Graph and built from scratch by today's untouched code. The
two must agree in every table a build writes, floats to the last bit. Each build is a process of its own."""
import datetime as dt
import json
import random
import shutil
import subprocess
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import stores  # noqa: E402


def ran(path, version, now):
    done = subprocess.run([sys.executable, str(HERE / 'build_once.py'), str(path), version, now], capture_output=True, text=True)
    if done.returncode:
        raise SystemExit(f'{version} failed:\n' + done.stderr[-3000:])
    return json.loads(done.stdout.strip().splitlines()[-1])


def main():
    folder, kind, n, version, seed = Path(sys.argv[1]).resolve(), sys.argv[2], int(sys.argv[3]), sys.argv[4], int(sys.argv[5])
    steps = int(sys.argv[6]) if len(sys.argv) > 6 else 25
    shutil.rmtree(folder, ignore_errors=True)
    folder.mkdir(parents=True)
    h = stores.ready(folder)
    rnd = random.Random(seed)

    # Changes the harness has no case for
    def writes_first(store, rows):
        """The owner writes to someone whose mail counted half until now: every older mail of theirs weighs more."""
        with store.connect() as db:
            known = [r[0] for r in db.execute("SELECT metadata FROM events WHERE history=1 AND deleted=0 AND kind='gmail.message' ORDER BY id DESC LIMIT 400")]
        m = json.loads(rnd.choice(known))
        rows.n += 1
        row = rows.mail(h.NOW - dt.timedelta(days=rnd.uniform(0, 300)), f'Sam <{h.OWNER}>', str(m.get('from')), labels=('SENT',))
        store.commit_page('work', None, [row], record_sync=False, history=True)
        return [row['source_id']]

    def second_mailbox(store, rows):
        """Another account brings copies of mail there already, and mail of its own."""
        batch = [rows.row(rows.when(31, 395)) for _ in range(15)]
        store.commit_page('work', None, batch, record_sync=False, history=True)
        again = [{**r, 'account_id': 'second', 'source_id': 's' + r['source_id']} for r in batch if r['kind'] == 'gmail.message']
        store.commit_page('second', None, again + [{**rows.row(rows.when(31, 395)), 'account_id': 'second'} for _ in range(15)], record_sync=False, history=True)

    def account_removed(store, kept):
        with store.connect() as db:
            db.execute("DELETE FROM events WHERE account_id='second'")

    def warmup(store, rows):
        with store.connect() as db:
            db.execute("INSERT OR REPLACE INTO hidden_domains(domain,hidden,source,created_at) VALUES(?,1,'owner',?)", (rnd.choice(h.DOMAINS[:40]), h.NOW.isoformat()))

    def not_warmup(store, kept):
        with store.connect() as db:
            db.execute('DELETE FROM hidden_domains')

    def shown(store, rows):
        """Show as a person: a hidden sender's mail counts after all."""
        with store.connect() as db:
            db.execute('INSERT OR IGNORE INTO mail_shown(identifier,created_at) SELECT identifier,? FROM mail_hidden ORDER BY mails DESC LIMIT 2', (h.NOW.isoformat(),))

    def not_shown(store, kept):
        with store.connect() as db:
            db.execute('DELETE FROM mail_shown')
    cases = [*h.CASES, ('the owner writes to them for the first time', writes_first, h._drop), ('a second mailbox, then removed', second_mailbox, account_removed),
             ('a warm-up domain', warmup, not_warmup), ('a hidden sender shown', shown, not_shown)]

    store, rows = h.make(folder / 'store', kind, n, live=max(50, n // 10), seed=seed)
    now, undo, bad, log = h.NOW, [], 0, []
    ran(store.path, version, now.isoformat())
    for step in range(steps):
        if undo and rnd.random() < 0.45:
            name, back, kept = undo.pop(rnd.randrange(len(undo)))
            back(store, kept)
            name += ', undone'
        else:
            name, change, back = rnd.choice(cases)
            undo.append((name, back, change(store, rows)))
        if rnd.random() < 0.3:  # time goes by: days age, the oldest leave the horizon
            now += dt.timedelta(hours=rnd.choice((1, 9, 30)))
        fresh = h.scratch(store, folder / 'scratch')
        with fresh.connect() as db:  # and nothing a version kept
            for (table,) in db.execute("SELECT name FROM sqlite_master WHERE type='table' AND name LIKE 'graph_day%'").fetchall():
                db.execute(f'DELETE FROM {table}')
        found = ran(store.path, version, now.isoformat())
        ran(fresh.path, 'today', now.isoformat())
        differs = h.differences(h.outputs(store), h.outputs(fresh))
        bad += bool(differs)
        log.append(name)
        print(f"{step:3} {name}: " + ('equal' if not differs else 'DIFFERS ' + ', '.join(f'{t} -{len(a)} +{len(b)}' for t, a, b in differs)),
              {k: found[k] for k in ('cpu_ms', 'days', 'again') if k in found}, flush=True)
        for t, a, b in differs[:3]:
            print('   ', t, 'only here:', a[:2], 'only from scratch:', b[:2])
    print(f'{kind} {n} {version} seed {seed}: {steps - bad} of {steps} equal')
    raise SystemExit(1 if bad else 0)


if __name__ == '__main__':
    main()
