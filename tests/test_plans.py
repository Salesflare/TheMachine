"""Every query must find its way without SQLite's statistics: no Machine has any (nothing runs ANALYZE), and with them a bad
query looks fine. Without, SQLite doesn't know that an account holds hundreds of thousands of messages and a thread a few.

A small made-up store without statistics, and the plan of each statement the pages, tools and background steps
(tests/growth/operations.py) send. Two things fail here:
- PER ROW: messages looked up for each row of something else by their account, kind or time alone. That reads an account for
  every meeting, or every later mail for each mail. Never allowed.
- WHOLE: a query that starts with every message of an account, or all there are. Only KNOWN may; it only gets shorter.

What to do: look by the exact key (id, source_id, thread). Where SQLite still takes the account, put a + before the columns
that say little (`+account_id=? AND +kind=?`), or CROSS JOIN to keep the order. For some days in every account:
machine/table_names.py ACCOUNTS beside the days."""
import json
import os
from pathlib import Path
import re
import sqlite3
import subprocess
import sys
import tempfile
import unittest

ROOT = Path(__file__).resolve().parents[1]
KNOWN = {  # place: why it may
    'machine/app/graph_actions.py graph_freshness': 'counts every signal, from an index alone',
    'machine/app/inbox.py _walk': 'newest first, and stops when the page is full',
    'machine/app/inbox_search.py walk': 'newest first, and stops when the page is full',
    'machine/graph/core.py _signals': 'a build reads every signal of its period, most of all there are',
    'machine/people/bounces.py scan_due': 'every mail there is once, at the very first look',
    'machine/search/newest.py rows': 'newest first, and stops when the page is full',
    'machine/sources/coding_chats.py accounts': 'two accounts of coding chats',
    'machine/store/event_counts.py <lambda>': 'counts once, then keeps up',
    'machine/store/voices.py card_own_messages': 'newest first, and stops at enough of them',
}
SAYS_LITTLE = {'account_id', 'kind', 'deleted', 'history'}  # equal to one of these: still a large part of all messages
LITERAL = re.compile(r"'(?:[^']|'')*'|\b\d+(?:\.\d+)?\b")
LOOP = re.compile(r'(SCAN|SEARCH) (\w+)(?: USING (?:COVERING )?(?:INDEX (\w+)|INTEGER PRIMARY KEY))?(?: \((.*)\))?')


def reads(sql, plan):
    """[(per row, its line)] of a plan (EXPLAIN QUERY PLAN's rows) for the messages it reads by nothing that says which."""
    names = {'events'} | {m[1] for m in re.finditer(r'\bevents\s+(?:AS\s+)?(\w+)', sql, re.I)}
    above = {n: (parent, detail) for n, parent, _, detail in plan}
    first, out = {}, []
    for n, parent, _, detail in plan:
        loop = LOOP.match(detail)
        if not loop:
            continue
        before = first.setdefault(parent, n) != n
        how, table, index, by = loop.groups()
        if table not in names or index and index.startswith(('events_kind_', 'events_browsing', 'events_unchecked', 'events_pending')):
            continue  # an index of one rare kind, or of what waits for a review
        if how == 'SEARCH' and not by or re.fullmatch(r'\S+>\?', by or '') and 'min(' in sql:
            continue  # the first or last one, or a step from one value to the next (table_names.ACCOUNTS)
        exact = {part.split('=')[0].strip('( ') for part in (by or '').split(' AND ') if part.endswith('=?')} - SAYS_LITTLE
        while not before and parent:
            parent, over = above[parent]
            before = over.startswith('CORRELATED')
        if not exact and (before or not re.search('[<>]', by or '')):
            out.append((before, detail))
    return out


def record(folder):
    """{place: [the statement, [(per row, line)]]} of every operation on a store made in this folder."""
    sys.path[:0] = [str(ROOT / 'tests' / 'growth')]
    import data
    import operations
    data.SIZES['plans'] = (300, 80, 40, 30, 8)
    data.SHARES['plans'] = data.SHARES['large']
    data.make(folder, 'plans')
    with sqlite3.connect(folder / 'events.sqlite') as db:
        for (table,) in db.execute("SELECT name FROM sqlite_master WHERE name GLOB 'sqlite_stat[0-9]'").fetchall():
            db.execute({'sqlite_stat1': 'DELETE FROM sqlite_stat1', 'sqlite_stat4': 'DELETE FROM sqlite_stat4'}[table])
    sent, real = {}, sqlite3.connect

    def heard(sql):
        if not re.match(r'\s*(SELECT|WITH|UPDATE|DELETE|INSERT)', sql, re.I) or 'events' not in sql or sql.startswith('SELECT 1 FROM events LIMIT 1'):
            return
        shape = LITERAL.sub('?', sql)
        if shape in sent:
            return
        frame, at = sys._getframe(1), ''
        while frame and not at:
            name = os.path.relpath(frame.f_code.co_filename, ROOT)
            if not name.startswith(('..', 'tests')) and not name.endswith(('message_seal.py', 'machine/store/core.py', 'machine/timing.py')):
                at = f'{name} {frame.f_code.co_name}'
            frame = frame.f_back
        if at:  # else the test's own
            sent[shape] = at, sql

    def connect(*args, **kwargs):
        db = real(*args, **kwargs)
        db.set_trace_callback(heard)
        return db
    sqlite3.connect = connect
    app = operations.app_profile.app_of(folder)
    ran = 0
    with operations.app_profile.serving(app) as ask:
        for n, (kind, name, call) in enumerate(operations.operations(app, ask, operations.ids_of(app))):
            operations.app_profile.mails(app, 1, 500 + n)
            try:
                call()
                ran += 1
            except Exception:  # noqa: BLE001 - what these say is tests/test_growth.py's
                pass
    sqlite3.connect = real
    found, planned = {}, 0
    with app.store.connect() as db:
        for at, sql in list(sent.values()):
            try:
                plan = [tuple(r) for r in db.execute('EXPLAIN QUERY PLAN ' + sql).fetchall()]
            except sqlite3.Error:
                continue  # a table of its own connection
            planned += 1
            for hit in reads(sql, plan):
                found.setdefault(at, []).append((*hit, ' '.join(sql.split())[:400]))
    return {'ran': ran, 'planned': planned, 'found': found}


@unittest.skipUnless(sys.platform == 'linux', 'planned once, on Linux: the statements are the same everywhere')
class PlansTest(unittest.TestCase):
    def test_no_query_needs_statistics(self):
        with tempfile.TemporaryDirectory() as tmp:
            run = subprocess.run([sys.executable, __file__, 'record', tmp], cwd=ROOT, stdout=subprocess.PIPE, stderr=subprocess.STDOUT, text=True, timeout=600)
            self.assertEqual(run.returncode, 0, run.stdout[-3000:])
            got = json.loads(Path(tmp, 'plans.json').read_text())
        self.assertGreater(got['ran'], 100, 'the operations ran')
        self.assertGreater(got['planned'], 200, 'their statements were planned')
        say = lambda per_row: ''.join(f'\n  {at}: {line}\n    {sql}' for at, hits in sorted(got['found'].items())
                                      for each, line, sql in hits if each == per_row and (per_row or at not in KNOWN))
        self.assertFalse(say(True), 'these read an account, or all messages, once for each row (see this file\'s first lines):' + say(True))
        self.assertFalse(say(False), 'these start with every message of an account, or all there are:' + say(False))
        whole = {at for at, hits in got['found'].items() for each, *_ in hits if not each}
        self.assertFalse(KNOWN.keys() - whole, 'these no longer do: take them off KNOWN')

    def test_what_it_looks_for(self):
        db = sqlite3.connect(':memory:')
        db.executescript('CREATE TABLE events(id INTEGER PRIMARY KEY,account_id TEXT,source_id TEXT,kind TEXT,occurred_at TEXT,thread TEXT,UNIQUE(account_id,source_id));'
                         'CREATE INDEX events_account_time ON events(account_id,occurred_at); CREATE INDEX events_thread ON events(thread);')
        look = lambda sql: [each for each, _ in reads(sql, db.execute('EXPLAIN QUERY PLAN ' + sql).fetchall())]
        self.assertEqual(look("SELECT n.id FROM events m CROSS JOIN events n ON n.account_id=m.account_id WHERE m.id=1"), [True])
        self.assertEqual(look("SELECT id FROM events e WHERE e.id<9 AND NOT EXISTS(SELECT 1 FROM events r WHERE r.account_id=e.account_id AND r.occurred_at>e.occurred_at)"), [True])
        self.assertEqual(look("SELECT id FROM events e WHERE e.id<9 AND NOT EXISTS(SELECT 1 FROM events r WHERE +r.account_id=e.account_id AND r.thread=e.thread)"), [])
        self.assertEqual(look("SELECT id FROM events WHERE account_id='a' AND kind='x'"), [False])
        self.assertEqual(look("SELECT id FROM events WHERE occurred_at>'2026'"), [False])
        self.assertEqual(look("SELECT id FROM events WHERE account_id='a' AND occurred_at>'2026'"), [])
        self.assertEqual(look("SELECT id FROM events WHERE account_id='a' AND source_id='s'"), [])


if __name__ == '__main__' and sys.argv[1:2] == ['record']:
    where = Path(sys.argv[2])
    (where / 'plans.json').write_text(json.dumps(record(where)))
    os._exit(0)
if __name__ == '__main__':
    unittest.main()
