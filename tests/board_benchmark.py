"""Compare the board read with the pre-change version on the same synthetic database.

Run from a worktree: python3 tests/board_benchmark.py BASE_REVISION
"""
import datetime as dt
import json
import statistics
import subprocess
import sys
import tempfile
import time
import types
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))

from machine.graph import core as graph
from machine.graph import boards as graph_boards
from machine.main import Store


AT = '2026-10-20T12:00:00+00:00'


def fixture(db):
    graph.save_board(db, {'name': 'Pilot pipeline', 'stages': ['Contacted', 'Planning', 'Proposal', 'Review', 'Agreement', 'Kickoff', 'Live']}, AT)
    at = dt.datetime.fromisoformat(AT)
    db.executemany("INSERT INTO projects(id,name,board_id,stage,stage_by,created_at,org) VALUES(?,?,1,'Contacted','review',?,?)",
                   [(i, f'Pilot {i}', AT, f'org{i % 877}.example') for i in range(1, 901)])
    db.executemany("INSERT INTO graph_nodes(id,kind,name,strength,signals,info) VALUES(?,'person',?,1,10,'{}')",
                   [(f'email:contact{i}@sample.example', f'Pilot contact {i}') for i in range(1, 901)])
    db.executemany("INSERT INTO graph_links(a,b,kind,strength) VALUES(?,?,'project',1)",
                   [(f'email:contact{i}@sample.example', f'project:{i}') for i in range(1, 901)])
    events, links = [], []
    for pid in range(1, 901):
        for n in range(24):
            event = len(events) + 1
            when = (at + dt.timedelta(days=n - 19)).isoformat()
            kind = 'gmail.message' if n < 23 else 'calendar.event'
            meta = ({'labels': ['SENT'] if n % 2 else []} if n < 23 else
                    {'attendees': [{'email': f'contact{pid}@sample.example'}], 'created': AT})
            events.append((event, f'signal-{event}', kind, when, json.dumps(meta), AT))
            links.append((f'project:{pid}', event, when))
    db.executemany("INSERT INTO events(id,account_id,source_id,kind,occurred_at,title,body,metadata,content_hash,ingested_at) "
                   "VALUES(?,'work',?,?,?,'Synthetic signal','Synthetic evidence',?,'made-up',?)", events)
    db.executemany('INSERT INTO graph_events(node_id,event_id,at) VALUES(?,?,?)', links)
    db.executemany("INSERT INTO event_projects(event_id,project_id,source,created_at) VALUES(?,?,'review',?)",
                   [(24 * (i - 1) + 1, i, AT) for i in range(1, 901)])


def main(revision):
    old = types.ModuleType('baseline')
    exec(subprocess.check_output(['git', 'show', revision + ':machine/graph/boards.py']), old.__dict__)
    with tempfile.TemporaryDirectory() as temp:
        store = Store(Path(temp) / 'board.sqlite')
        with store.connect() as db:
            fixture(db)
            times = [[], []]
            reads = (old.boards, graph_boards.boards)
            for turn in range(35):
                for i in (range(2) if turn % 2 else reversed(range(2))):
                    start = time.perf_counter()
                    assert len(reads[i](db, AT)[0]['projects']) == 900
                    if turn >= 5:
                        times[i].append((time.perf_counter() - start) * 1000)
            base, now = map(statistics.median, times)
            print(f'900 projects, 21,600 signals, 30 warm reads each: {base:.2f} ms → {now:.2f} ms ({(now / base - 1):+.1%})')
            return int(now > base * 1.10)


if __name__ == '__main__':
    sys.exit(main(sys.argv[1]))
