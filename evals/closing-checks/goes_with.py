"""Does a promise that came due go on with a to-do that is already open, or become its own? Runs cases-goes-with.json
through the real promise check page (promise_check_text) with a real model. Nothing is saved. README.md has the sets.

    OPENAI_BASE_URL=... OPENAI_API_KEY=... python3 evals/closing-checks/goes_with.py --model <model> [--runs 3] [--root <another checkout>]

--no-promise-todos: to-dos made from another promise are left off the page, as before 2026-12-15."""
import argparse
import concurrent.futures
import json
import os
import sys
import tempfile
from pathlib import Path

from run import HERE, PER_TURN, ask, event


def pages(cases, folder, promise_todos):
    """[(prompt, its cases)]; a case with no to-do on its page asks nothing and stays apart, as in the app."""
    import machine.main as main
    store = main.Store(Path(folder) / 'events.sqlite')
    app = object.__new__(main.App)
    app.store, app.config = store, {'accounts': []}
    out, page = [], []
    for case in cases:
        found = []
        for n, message in enumerate(case['since']):
            store.commit_page('a', {}, [event({**case, 'who': case['who']}, n, {'who': case['who'], **message}, {})])
            with store.connect() as db:
                row = db.execute('SELECT id,occurred_at FROM events WHERE source_id=?', (f"{case['id']}-{n}",)).fetchone()
            found.append({'id': row['id'], 'at': row['occurred_at'], 'channel': message['channel'], 'where': 'same conversation',
                          'who': 'the owner' if message['own'] else case['who']})
        alike = [{'id': f"{case['id']}-todo-{n}", 'title': t['title'], 'status': 'pending'} for n, t in enumerate(case['todos']) if promise_todos or not t['promise']]
        if alike:
            page.append((case, {'who': case['who'], 'what': case['what'], 'direction': case['direction'], 'together': 0,
                                'made_at': '2026-03-02T09:00:00+00:00', 'due': None, 'alike': alike}, found))
    for i in range(0, len(page), PER_TURN):
        group = page[i:i + PER_TURN]
        with store.connect() as db:
            out.append((app.promise_check_text(db, [({'id': n, **p}, found) for n, (_, p, found) in enumerate(group, 1)]), [c for c, _, _ in group]))
    return out


def main():
    sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
    import fence
    fence.close()
    p = argparse.ArgumentParser()
    p.add_argument('--model', required=True)
    p.add_argument('--effort', default='low')
    p.add_argument('--runs', type=int, default=3)
    p.add_argument('--jobs', type=int, default=3)
    p.add_argument('--root', default=str(HERE.parent.parent))
    p.add_argument('--no-promise-todos', action='store_true')
    p.add_argument('--cases', default='cases-goes-with.json')
    a = p.parse_args()
    sys.path.insert(0, a.root)
    cases = json.loads((HERE / a.cases).read_text())['cases']
    with tempfile.TemporaryDirectory() as folder:
        turns = pages(cases, folder, not a.no_promise_todos)
    base, key = os.environ['OPENAI_BASE_URL'].rstrip('/'), os.environ['OPENAI_API_KEY']
    with concurrent.futures.ThreadPoolExecutor(a.jobs) as pool:
        jobs = [(run, group, pool.submit(ask, base, key, a.model, a.effort, prompt)) for run in range(a.runs) for prompt, group in turns]
        got = [(run, group, *j.result()) for run, group, j in jobs]
    said, tokens = {}, 0
    for run, group, reply, used in got:
        tokens += used
        start, end = reply.find('['), reply.rfind(']')
        rows = {str(x.get('promise')): x for x in json.loads(reply[start:end + 1]) if isinstance(x, dict)}
        for n, case in enumerate(group, 1):
            said[run, case['id']] = rows.get(str(n)) or {}
    tally, wrong = {}, {}
    for run in range(a.runs):
        for case in cases:
            x = said.get((run, case['id'])) or {}
            want = f"{case['id']}-todo-{case['want']}" if case['want'] is not None else None
            # main before 2026-12-15 knew no how: a to-do it named was the same one
            how = x.get('how') or ('same' if a.no_promise_todos else None)
            todo = x.get('todo') if how in ('same', 'theirs_first') else None
            right = todo == want and (todo is None or (how == 'theirs_first') == (case['set'] == 'exchange'))
            row = tally.setdefault(case['set'], [0, 0, 0])
            row[0] += right
            row[1] += todo == want
            row[2] += 1
            if not right:
                wrong.setdefault(case['id'], []).append('joined' if todo and todo != want else 'apart' if not todo else 'right to-do, wrong kind')
    for name, (right, same, total) in tally.items():
        print(f'{name:10} right {right} of {total} (the right to-do {same})')
    print(f'input tokens per turn {tokens // max(1, len(got))}, turns {len(got)}')
    print('wrong:', '; '.join(f'{c}: {", ".join(v)}' for c, v in sorted(wrong.items())) or 'none')


if __name__ == '__main__':
    main()
