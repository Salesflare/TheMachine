"""The incremental Graph's ground rules (docs/graph-incremental.md): contact adds up in whole units, so the same rows
give the same strengths in any order, and after each kind of change a store's Graph equals a build from scratch of the
same rows (tests/graph_equality.py, on small synthetic stores of each kind)."""
import datetime as dt
import math
import os
import random
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path
from unittest.mock import patch

from machine.graph import core as graph
from machine import mail_senders
from machine.graph import units
from machine.graph.relations import relation_links
from machine.graph.strength import weigh_contact

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / 'tests'))
import graph_equality  # noqa: E402

NOW = dt.datetime(2026, 12, 8, 9, tzinfo=dt.timezone.utc)
TZ = dt.timezone(dt.timedelta(hours=1))
TODAY = units.fade_day(NOW, TZ)


def contact(seed):
    """Signals with the weights touches() gives (1/sqrt(n) shares, 0.15, 0.3, a met share), several a day."""
    rnd = random.Random(seed)
    out = {}
    for event_id in range(1, 400):
        n = rnd.randrange(1, 9)
        people = rnd.sample(range(12), n)
        at = NOW - dt.timedelta(days=rnd.randrange(60), hours=rnd.randrange(24))
        found = [(f'email:p{p}@x.example', None, rnd.choice((1 / math.sqrt(n), 0.15, 0.3, 0.6 / math.sqrt(n), 0.05)),
                  rnd.choice(('them', 'seen', 'met', 'owner'))) for p in people]
        out[event_id] = ('gmail.message', at, 'work', {}, found)
    return out


class Units(unittest.TestCase):
    def weigh(self, per_event):
        out = weigh_contact(per_event, graph.Union(), NOW, TZ, set(range(1, 200)))
        return dict(out[11]), dict(out[12]), dict(out[2].items())  # strength, live, pair days

    def pair_days(self, per_event):
        return weigh_contact(per_event, graph.Union(), NOW, TZ, set())[2]

    def test_any_order_gives_the_same_strengths(self):
        rows = list(contact(1).items())
        want = self.weigh(dict(rows))
        for seed in range(5):
            random.Random(seed).shuffle(rows)
            self.assertEqual(self.weigh(dict(rows)), want)  # exactly, to the last bit

    def test_units_keep_a_floats_precision_so_no_cutoff_moves(self):
        at = dt.datetime(2026, 1, 1, 12, tzinfo=dt.timezone.utc)
        for n in (2, 3, 7, 12, 15, 40):
            for share in (1 / math.sqrt(n), 0.15, 0.3, 0.05 / math.sqrt(n)):
                per_event = {1: ('gmail.message', at, 'work', {}, [('email:a@x.example', None, share, 'them')])}
                want = graph.fade(share, units.day_age(TODAY, at.astimezone(TZ).date()), graph.HALF_LIFE['person'])
                self.assertAlmostEqual(self.weigh(per_event)[0]['email:a@x.example'], want, places=12)

    def test_a_day_is_capped_in_whole_units(self):
        found = [('email:a@x.example', None, 0.6, 'them')]
        per_event = {i: ('gmail.message', NOW - dt.timedelta(hours=i), 'work', {}, found) for i in range(1, 4)}
        strength = self.weigh(per_event)[0]['email:a@x.example']
        self.assertEqual(strength, units.faded_days({(NOW - dt.timedelta(hours=1)).astimezone(TZ).date(): units.UNIT},
                                                    TODAY, graph.HALF_LIFE['person'], units.UNIT))

    def test_pairs_add_up_in_whole_units(self):
        for n in range(2, 9):
            self.assertEqual(units.units(0.2 / (n - 1), units.PAIR_UNIT) * (n - 1), 420)  # exact: no rounding lost
        rows = list(contact(2).items())
        links = []
        relation_links(self.pair_days(dict(rows)), lambda day: units.day_age(TODAY, day), [], graph.Union(),
                       {f'email:p{p}@x.example' for p in range(12)}, links, [])
        random.Random(3).shuffle(rows)
        again = []
        relation_links(self.pair_days(dict(rows)), lambda day: units.day_age(TODAY, day), [], graph.Union(),
                       {f'email:p{p}@x.example' for p in range(12)}, again, [])
        self.assertEqual(sorted(again), sorted(links))
        self.assertTrue(links)

    def test_a_hidden_sender_adds_up_per_day(self):
        mails = [(NOW - dt.timedelta(days=d, hours=h), w) for d in range(30) for h, w in ((1, 0.15), (3, 0.3), (5, 1 / math.sqrt(3)))]

        def strength(order):
            hidden = mail_senders.Hidden(graph.FLOOR, lambda at: at.astimezone(TZ).date(), units.units,
                                         lambda days: units.faded_days(days, TODAY, graph.HALF_LIFE['person'], math.inf))
            for at, w in order:
                hidden.add([('email:news@shop.example', 'Deals', w, 'them')], 'mailing', at)
            hidden.settle()
            return hidden.found['email:news@shop.example']

        want = strength(mails)
        self.assertEqual(want[2], 90)
        days = {}  # independently: per owner-local day in plain floats, faded once by whole days
        for at, w in mails:
            days[at.astimezone(TZ).date()] = days.get(at.astimezone(TZ).date(), 0.0) + w
        expected = sum(graph.fade(w, (TODAY - d).days,
                                  graph.HALF_LIFE['person']) for d, w in days.items())
        self.assertGreater(expected, graph.FLOOR)
        self.assertAlmostEqual(want[4], expected, places=9)
        for seed in range(5):
            random.Random(seed).shuffle(mails)
            self.assertEqual(strength(mails)[4], want[4])


    def test_a_hidden_senders_name_and_reason_come_out_the_same_in_any_order(self):
        at = NOW - dt.timedelta(days=3)
        mails = [('Shop Deals', 'list', at - dt.timedelta(days=5)), ('', 'list', at), ('Shop', 'reply_to', at),
                 ('Shop', 'company', at - dt.timedelta(days=9))]

        def row(order):
            hidden = mail_senders.Hidden(graph.FLOOR, lambda when: when.astimezone(TZ).date(), units.units,
                                         lambda days: units.faded_days(days, TODAY, graph.HALF_LIFE['person'], math.inf))
            for name, why, when in order:
                hidden.add([('email:news@shop.example', name, 0.3, 'them')], why, when)
            hidden.settle()
            return hidden.found['email:news@shop.example']

        want = row(mails)
        self.assertEqual(want[:4], ['Shop', 'reply_to', 4, at.isoformat()])
        for seed in range(6):
            random.Random(seed).shuffle(mails)
            self.assertEqual(row(mails), want)


class Harness(unittest.TestCase):
    def test_differences_name_the_rows(self):
        self.assertEqual(graph_equality.differences({'graph_nodes': ['a', 'b']}, {'graph_nodes': ['a', 'c']}),
                         [('graph_nodes', ['b'], ['c'])])
        self.assertEqual(graph_equality.differences({'graph_links': ['x']}, {'graph_links': ['x']}), [])

    def test_a_case_that_changes_no_row_is_reported(self):
        store = object()
        with tempfile.TemporaryDirectory() as folder, patch.multiple(
                graph_equality, make=lambda *a, **k: (store, None), build=lambda *a: None, outputs=lambda *a: {'mail_hidden': ['x']},
                stored=lambda *a: {1: ('same',)}, compared=lambda *a: [], CASES=[('edits nothing', lambda *a: None, lambda *a: None)]):
            self.assertTrue(any(graph_equality.run(folder, 'h', 1, report=lambda *a: None).values()))

    def run_kind(self, kind, n, *cases):
        """The harness in a process of its own (the store sets HOME before it imports anything)."""
        done = subprocess.run([sys.executable, str(ROOT / 'tests' / 'graph_equality.py'), kind, str(n), *cases], cwd=ROOT,
                              capture_output=True, text=True, timeout=600, env={**os.environ, 'PYTHONHASHSEED': '0'})
        self.assertEqual(done.returncode, 0, done.stdout[-3000:] + done.stderr[-3000:])

    def test_the_order_messages_are_read_in_decides_nothing(self):
        """The same rows read in any order give the same Graph (which copy of one mail counts is a rule of its own:
        the copies are left out here)."""
        code = """import random, sys
from pathlib import Path
import graph_equality as g
from machine import timeutil
timeutil.pin(g.NOW)
kind, n = sys.argv[2], int(sys.argv[3])
store, rows = g.make(Path(sys.argv[1]), kind, n)
tied = []  # two names, companies and conversations seen equally often, and one person on three addresses in one of them
for i in range(12):
    word = 'abcdefghijkl'[i] * 3
    for j, name in enumerate((f'Kit {word}', f'Kim {word}', f'Kit {word} from Blue {word}', f'Kit {word} from Red {word}')):
        tied.append(rows.mail(rows.when(1, 20), f'{name} <kit@{word}.example>', g.OWNER, thread=f'tied{i}'))
    for address in (f'one@{word}1.example', f'two@{word}2.example', f'three@{word}3.example'):
        tied.append(rows.mail(rows.when(1, 20), f'Robin {word} <{address}>', g.OWNER, thread=f'tied{i}-{address[:3]}'))
    tied.append(rows.mail(rows.when(1, 20), f'Robin {word} <three@{word}3.example>', g.OWNER, cc=f'Robin {word} <one@{word}1.example>'))
    tied.append(rows.mail(rows.when(1, 20), f'Robin {word} <two@{word}2.example>', g.OWNER, cc=f'Robin {word} <three@{word}3.example>'))
    tied.append(rows.mail(rows.when(1, 20), f'Robin {word} <one@{word}1.example>', g.OWNER, cc=f'Robin {word} <two@{word}2.example>'))
store.commit_page('work', {}, tied, record_sync=False)
from machine.graph import core as graph
from machine.graph.reading import Reader
from machine.store import graph_history
signals, history = graph._signals, graph_history.rows
seed, mixed = None, 0

def once(rows, opened, had):
    out = []
    for r in rows:
        mail = opened(r).get('message-id')
        if not mail or mail not in had:
            had.add(mail)
            out.append(r)
    if seed is not None:
        random.Random(seed).shuffle(out)
    return out

def read(db, horizon, *rest):
    read.had = set()
    return once(signals(db, horizon, *rest), lambda r: r[4], read.had)

def older(db, horizon, stored=False):
    return once(list(history(db, horizon, stored)), lambda r: Reader(db).opened(r[4]), read.had)

graph._signals, graph_history.rows = read, older
g.build(store)
first = g.outputs(store)
assert first['graph_nodes'] and first['graph_links'] and first['graph_events'] and first['graph_history_events']
for seed in range(4):
    with store.connect() as db:
        for table in ('graph_nodes', 'graph_links', 'graph_events', 'graph_history_events', 'graph_same', 'mail_hidden'):
            db.execute(f'DELETE FROM {table}')
    g.build(store)
    assert not (found := g.differences(g.outputs(store), first)), (seed, str(found)[:2000])
"""
        for kind, n in (('h', 500), ('g', 300)):
            with self.subTest(kind=kind), tempfile.TemporaryDirectory() as folder:
                done = subprocess.run([sys.executable, '-c', code, folder, kind, str(n)], cwd=ROOT, capture_output=True, text=True, timeout=600,
                                      env={**os.environ, 'HOME': folder, 'PYTHONPATH': f"{ROOT}{os.pathsep}{ROOT / 'tests'}"})
                self.assertEqual(done.returncode, 0, done.stderr[-3000:])

    def test_a_day_goes_by_whole_days(self):
        """A score fades once a day, at FADE_HOUR in the owner's time: later that day the same rows give the same rows."""
        code = ("import datetime as dt, sys\nfrom pathlib import Path\nfrom machine import timeutil\nimport graph_equality as g\n"
                "timeutil.pin(g.NOW)\nstore, _ = g.make(Path(sys.argv[1]), 'h', 300)\n"
                "def rows(at):\n    g.build(store, at)\n    return {t: g.outputs(store)[t] for t in ('graph_nodes', 'graph_links', 'graph_same', 'mail_hidden')}\n"
                "first = rows(g.NOW)\nassert first['graph_nodes'] and first['graph_links'] and first['mail_hidden']\n"
                "assert rows(g.NOW + dt.timedelta(hours=17, minutes=59)) == first\n"  # 03:59 the next day
                "assert rows(g.NOW + dt.timedelta(hours=18))['graph_nodes'] != first['graph_nodes']\n")
        with tempfile.TemporaryDirectory() as folder:
            done = subprocess.run([sys.executable, '-c', code, folder], cwd=ROOT, capture_output=True, text=True, timeout=600,
                                  env={**os.environ, 'HOME': folder, 'PYTHONPATH': f"{ROOT}{os.pathsep}{ROOT / 'tests'}"})
        self.assertEqual(done.returncode, 0, done.stderr[-3000:])

    def test_every_change_on_one_to_one_mail(self):
        self.run_kind('h', 600)

    def test_group_mail_and_distinct_pairs(self):
        self.run_kind('g', 400, 'new history rows', 'history rows deleted', 'history rows edited, still history',
                      'two people merged, then the merge undone')
        self.run_kind('p', 120, 'new history rows', 'history rows deleted', 'history rows edited, still history',
                      'two people merged, then the merge undone')


if __name__ == '__main__':
    unittest.main()
