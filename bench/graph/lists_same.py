"""The lists (machine/graph/lists.py) kept up to date through random changes say what the full build reads:
python3 bench/graph/lists_same.py FOLDER KIND N SEED STEPS"""
import collections
import datetime as dt
import json
import os
import random
import sys
import time
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent.parent
sys.path[:0] = [str(ROOT), str(ROOT / 'tests')]
os.chdir(ROOT)
folder, kind, n, seed, steps = Path(sys.argv[1]).resolve(), sys.argv[2], int(sys.argv[3]), int(sys.argv[4]), int(sys.argv[5])
folder.mkdir(parents=True, exist_ok=True)
os.environ['HOME'] = str(folder)
import graph_equality as g  # noqa: E402
import timeutil  # noqa: E402
timeutil.pin(g.NOW)
store, rows = g.make(folder / 'store', kind, n, seed=seed)
from machine import own_addresses  # noqa: E402
from machine.graph import fill, core as graph, identities, lists  # noqa: E402
from machine.graph.reading import Reader  # noqa: E402
from machine.graph.units import units  # noqa: E402
from machine.store import graph_history  # noqa: E402

rnd = random.Random(seed)


def readers(db):
    owner = graph.Owner(g.CONFIG, db)
    signals = graph._signals(db, (g.NOW - dt.timedelta(days=graph.HORIZON_DAYS)).isoformat())
    owner.learn(signals)
    return owner, signals


def full(db):
    """{table: {key: values}} as the lists should have it, from the full build's own read."""
    owner, signals = readers(db)
    horizon = (g.NOW - dt.timedelta(days=graph.HORIZON_DAYS)).isoformat()
    old = identities.history_rows(((r[0], r[1], r[2], graph.parse_time(r[3]), r[4]) for r in graph_history.rows(db, horizon, stored=True)), owner, Reader(db))
    past, tz = {r[0] for r in old}, graph.owner_tz(g.CONFIG)
    found = identities.read_identities(db, signals, old, owner, g.NOW, g.CONFIG, past)
    per_event, names = found[5], found[6]
    out = collections.defaultdict(lambda: collections.defaultdict(int))
    for e, (kind, at, account, m, on) in per_event.items():
        day, live, met = at.astimezone(tz).date().toordinal(), e not in past, set()
        for i, name, weight, role in on:
            out['accounts'][(i, account)] += 1
            out['names'][(i, str(name) if name else None)] += 1
            if at > g.NOW:
                continue
            out['days'][(i, day, 'units')] += units(weight)
            out['days'][(i, day, role)] += 1
            if live:
                out['days'][(i, day, 'live')] += units(weight)
                if role != 'seen':
                    out['days'][(i, day, 'live_' + role)] += 1
            if i not in met:
                out['days'][(i, day, 'signals' if live else 'history')] += 1
            met.add(i)
            out['days'][(i, day, 'dated')] += 1
        people = sorted({i for i, *_ in on})
        if at <= g.NOW and 2 <= len(people) <= 8:
            for x, a in enumerate(people):
                for b in people[x + 1:]:
                    out['pairs'][(a, b, at.date().toordinal())] += units(0.2 / (len(people) - 1), 2100)
    out['names'] = {k: v for k, v in out['names'].items() if k[1]}
    out['senders'] = {i: [e for _, e in sorted(v, reverse=True)] for i, v in found[15].items()}
    out['hidden'] = {i: v[:4] for i, v in found[1].found.items()}
    out = {k: dict(v) for k, v in out.items()}
    out['x'], out['crm'], out['paying'], out['appears'] = (dict(found[k]) for k in (7, 8, 9, 11))
    out['evidence'] = own_addresses.detect(g.CONFIG, own_addresses.fetched(db, g.CONFIG), own_addresses.evidence(g.CONFIG, signals))
    return out


def listed(db):
    who = {r[0]: r[1] for r in db.execute('SELECT n,who FROM graph_who')}
    sealer = db.sealer
    who = {k: sealer.open(v) for k, v in who.items()}
    name = lambda i: who[i].removeprefix('name:')
    out = {'days': {}, 'pairs': {}}
    for r in db.execute('SELECT * FROM graph_days'):
        for c in lists.DAYS:
            if r[c]:
                out['days'][(who[r['n']], r['day'], c)] = r[c]
    out['accounts'] = {(who[r['n']], r['account']): r['c'] for r in db.execute('SELECT * FROM graph_accounts')}
    out['names'] = {(who[r['n']], name(r['name'])): r['c'] for r in db.execute('SELECT * FROM graph_names_on')}
    for r in db.execute('SELECT * FROM graph_pairs'):
        out['pairs'][(*sorted((who[r['a']], who[r['b']])), r['day'])] = r['steps']
    out['senders'] = collections.defaultdict(list)
    for r in db.execute(f'SELECT n,event_id FROM graph_on WHERE bits&{lists.SENDER} ORDER BY n,at DESC,event_id DESC'):
        out['senders'][who[r['n']]].append(r['event_id'])
    out['hidden'] = {}
    for r in db.execute(f'SELECT n,at,name,why FROM graph_on WHERE bits&{lists.HIDDEN} ORDER BY n,at'):
        row = out['hidden'].setdefault(who[r['n']], ['', '', 0, ''])
        row[0], row[1], row[2] = (name(r['name']) if r['name'] else '') or row[0], {v: k for k, v in lists.SAID.items()}[r['why']], row[2] + 1
        row[3] = lists.moment(r['at']).isoformat()
    out['senders'] = dict(out['senders'])
    says = {'x': {}, 'crm': {}, 'paying': {}, 'appears': {}}
    for r in db.execute('SELECT what,key,value FROM graph_says ORDER BY at,event_id,seq'):
        if r['what'] == 'appears':
            says['appears'].setdefault(who[r['key']], set()).add(name(r['value']))
        else:
            says[r['what']][who[r['key']]] = name(r['value'])
    owner = graph.Owner(g.CONFIG, db)
    it = lists.Lists(db, owner, identities.Rules(db, owner), g.CONFIG, g.NOW)
    evidence = own_addresses.detect(g.CONFIG, own_addresses.fetched(db, g.CONFIG), lists.own_evidence(db, g.CONFIG, it.who))
    return {**out, **says, 'evidence': evidence}


def update(db, ids=None):
    owner, _ = readers(db)
    it = lists.Lists(db, owner, identities.Rules(db, owner), g.CONFIG, g.NOW)
    ids = [r[0] for r in db.execute('SELECT event_id FROM graph_touched')] if ids is None else ids
    before = len(ids)
    _, done = it.apply(ids)
    db.execute('DELETE FROM graph_touched')
    return before, len(done - set(ids))


with store.connect() as db:
    fill.ensure(db)
    ids = [r[0] for r in db.execute('SELECT id FROM events')]
    start = time.perf_counter()
    for chunk in lists.chunks(ids, 700):
        update(db, chunk)
    print(f'filled {len(ids)} in {time.perf_counter() - start:.1f} s')
bad = 0
cases = [c for c in g.CASES if c[0] != 'a person deleted permanently']
for step in range(steps + 1):
    what = 'first'
    if step:
        what, change, undo = rnd.choice(cases)
        had = change(store, rows)
        if rnd.random() < 0.4:
            undo(store, had)
            what += ', undone'
        if rnd.random() < 0.3:  # the owner writes to a mailing
            with store.connect() as db:
                found = db.execute("SELECT metadata FROM events WHERE kind='gmail.message' ORDER BY random() LIMIT 1").fetchone()[0]
            sender = json.loads(found if isinstance(found, str) else db.sealer.open(found)).get('from')
            store.commit_page('work', {}, [rows.mail(rows.when(0, 9), f'Sam <{g.OWNER}>', str(sender), labels=('SENT',))], record_sync=False)
            what += ', written to'
    with store.connect() as db:
        did = update(db) if step else (0, 0)
        want, have = full(db), listed(db)
    for table in sorted(set(want) | set(have)):
        a, b = want.get(table, {}), have.get(table, {})
        if a != b:
            bad += 1
            diff = [(k, a.get(k), b.get(k)) for k in {*a, *b} if a.get(k) != b.get(k)]
            print('DIFFERS', step, what, table, len(diff), str(diff[:3])[:600])
            break
    else:
        print('equal', step, what, did)
print('differ', bad)
