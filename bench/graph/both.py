"""Any Graph test, with a second look after every build: the same Graph built again from the messages and from the lists
(machine/graph/gather.py) has to be the same, row for row. GRAPH_BOTH=again compares two builds from the messages instead
(what differs there says nothing about the lists): python3 bench/graph/both.py test_graph_joins ..."""
import atexit
import collections
import os
import sys
import traceback
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent.parent
sys.path[:0] = [str(ROOT), str(ROOT / 'tests')]
os.chdir(ROOT)
from machine import own_addresses  # noqa: E402
from machine.graph import core, gather, identities, lists, setup  # noqa: E402

TABLES = ('graph_nodes', 'graph_links', 'graph_events', 'graph_history_events', 'graph_same', 'graph_unnamed', 'graph_probable', 'mail_hidden', 'graph_history')
seen, real, busy = collections.Counter(), core._build_in, []


def rows(db):
    out = {}
    for table in TABLES:
        if core._table(db, table):
            columns = [r[1] for r in db.execute(f'PRAGMA table_info({table})')]
            out[table] = {str(tuple(r)[:2]): dict(zip(columns, tuple(r))) for r in db.execute(f'SELECT * FROM {table}')}
    return out


def fill(db, config, now):
    lists.ensure(db)
    lists.empty(db)
    owner = core.Owner(config, db)
    signals = core._signals(db, (core.parse_time(now) - core.dt.timedelta(days=core.HORIZON_DAYS)).isoformat())
    found = own_addresses.evidence(config, signals)
    setup.learn_sent(owner, found['sent_by'])
    for i in core.self_records(db, owner) if core._table(db, 'person_edits') else ():
        owner.phones.update(core.self_record_numbers(db.execute('SELECT fields FROM person_edits WHERE identifier=?', (i,))))
    lists.Lists(db, owner, identities.Rules(db, owner), config, core.parse_time(now)).apply([r[0] for r in db.execute('SELECT id FROM events')])


def build(db, config, now, team, kin, **how):
    """One more build, history included (the lists always have it), with what it leaves behind cleared like setup.build does."""
    setup.end(db, ())
    try:
        real(db, config, now, team, kin, False, True, **how)
    finally:
        setup.end(db, ())


def both(db, config, now, team, kin, locked, history=False, still=None):
    out = real(db, config, now, team, kin, locked, history, still)
    if busy or locked and db.in_transaction:
        return out
    busy.append(1)
    try:
        build(db, config, now, team, kin)
        want = rows(db)
        gathered = None
        if os.environ.get('GRAPH_BOTH') != 'again':
            fill(db, config, now)
            if db.in_transaction:
                db.execute('COMMIT')
            gathered = gather.Gathered(db)
            seen['read from the lists'] += 1
            for (what, n) in db.execute('SELECT what,count(*) FROM graph_says GROUP BY 1').fetchall():
                seen['says ' + what] += n
            if os.environ.get('GRAPH_BOTH') == 'break':  # does this check notice? One person's days doubled
                db.execute('UPDATE graph_days SET units=units*2 WHERE n=(SELECT min(n) FROM graph_days)')
        build(db, config, now, team, kin, gathered=gathered)
        have = rows(db)
        bad = [(t, k, want[t].get(k), have.get(t, {}).get(k)) for t in want for k in {*want[t], *have.get(t, {})} if want[t].get(k) != have.get(t, {}).get(k)]
        seen['differs' if bad else 'equal'] += 1
        for t, k, a, b in bad[:3]:
            print('DIFFERS', t, k, {c: (a[c], b[c]) for c in a if a[c] != b[c]} if a and b else ('gone' if a else 'extra'), flush=True)
    except Exception:  # noqa: BLE001 - said, and the test goes on
        seen['failed'] += 1
        print('FAILED', traceback.format_exc()[-900:], flush=True)
        if db.in_transaction:
            db.execute('ROLLBACK')
    finally:
        busy.clear()
    return out


core._build_in = both
atexit.register(lambda: print('SEEN', dict(seen)))
unittest.main(module=None, argv=['both', *sys.argv[1:]])
