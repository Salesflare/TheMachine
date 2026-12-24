"""Effective priority (machine/todos/priority.py) against today's order on the frozen held-out set: does the open list put what
matters first, and keep important work out of Older, as the days pass without news? Throwaway stores; nothing is sent.
README.md has the set and the bar.

    OPENAI_BASE_URL=... OPENAI_API_KEY=... python3 evals/priority/run.py --model <model> [--cap 1000000]

Each Machine's messages go through the batched review as it runs (evals/review-batch/run.py seeds the store and makes
the calls), so importance and shape are the review's own. Then, in code, at day 0, 7 and 14 with no news since:

- before: today's order (dashboard/todos-for-you.js openOrder before priority: due by tomorrow, a goal it helps, newest
  first, the people weight) and today's Older (a week without news, not urgent, no date ahead);
- after: openOrder with priority (priority.annotate, priority.lift) and still_needed.older as it is now (views.py).

What the review can't know is set as the item says: the people weight, a goal it helps (goals.helps), and an open
promise of the owner's on it. The control runs the review again: the noise in its words between two identical runs."""
import argparse
import datetime as dt
import importlib.util
import json
import os
import shutil
import sys
import tempfile
import time
from pathlib import Path

HERE = Path(__file__).resolve().parent
ROOT = HERE.parent.parent
CHECKPOINTS = (0, 7, 14)


def review_batch():
    spec = importlib.util.spec_from_file_location('review_batch_run', ROOT / 'evals' / 'review-batch' / 'run.py')
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


def reviewed(R, A, machine, base, key, model, effort, spend, arm):
    """The Machine's messages reviewed once by the batched review: (folder, app, ids by key, seconds)."""
    folder = tempfile.mkdtemp(prefix='prio-eval-')
    app, ids, _ = R.seed(A, machine, folder, batch=True)

    def turn(prompt):
        reply = R.post(base, key, {'model': model, 'input': prompt, 'reasoning': {'effort': effort}, 'max_output_tokens': 24000})
        spend.add(arm, reply.get('usage') or {})
        return R.text_of(reply)
    app.batch_turn = turn
    started = time.time()
    app.review_step(lambda request: {'status': 'error', 'error': 'runtime_error'})
    return folder, app, ids, time.time() - started


def cards_of(app, machine, ids):
    """{item id: its to-do row} for the items the review made a to-do for, with what the item sets (weight, helps, a
    promise of the owner's) and its time as its message's."""
    from machine import todo_states
    out = {}
    with app.store.connect() as db:
        rows = [dict(r) for r in db.execute('SELECT * FROM suggestions')]
        rows = [r for r in rows if r['status'] in todo_states.WAITING_ON_OWNER + todo_states.RUN_CAN_ASK]
        for item in machine['items']:
            mine = {ids[k] for k in item['signals']}
            row = next((r for r in rows if mine & set(json.loads(r['event_ids'] or '[]'))), None)
            if row is None:
                continue
            at = min(m['at'] for m in machine['signals'] if m['key'] in item['signals'])
            stamp = dt.datetime.fromisoformat(at).astimezone(dt.timezone.utc).isoformat()
            if row['status'] not in todo_states.WAITING_ON_OWNER:  # prepared ahead, its run not started here: as once it is done
                row['status'] = todo_states.PREPARED
            if item['committed']:  # the owner's yes, as a review records it from their reply (a made-up row: no reply in the set)
                db.execute("INSERT OR IGNORE INTO promises(direction,who,what,due,check_at,event_id,account_id,status,suggestion_id,created_at,updated_at) "
                           "VALUES('mine','them',?,NULL,?,?,'work','open',NULL,?,?)", (row['title'][:80], stamp, min(mine), stamp, stamp))
            out[item['id']] = {**row, 'created_at': stamp, '_item': item}
    return out


def due_soon(card, today):
    return bool(card.get('due')) and str(card['due'])[:10] <= (today + dt.timedelta(days=1)).isoformat()


def placed(app, cards, stamp, after):
    """The item ids in the order the owner sees them at stamp: For you, then Older."""
    from machine.todos import priority
    from machine.todos import still_needed
    current = dt.datetime.fromisoformat(stamp)
    today = current.date()
    live = []
    for item_id, row in cards.items():
        if row.get('expires_at') and str(row['expires_at']) <= stamp:
            continue  # its moment passed: it closed by itself
        c = {k: v for k, v in row.items() if k != '_item'}
        c['weight'] = row['_item']['weight']
        c['_id'] = item_id
        live.append(c)
    goal = lambda: [c.update(helps='goal') for c in live if cards[c['_id']]['_item']['helps']]
    with app.store.connect() as db:
        if after:  # as the service does: views.py, then handler.py on the owner's own dashboard
            still_needed.older(db, live, stamp, dt.timezone.utc, priority.annotate(db, live, stamp))
            goal()
            priority.lift(live)
        else:  # today's Older, before priority: a week without news, not urgent, no date ahead
            news = still_needed.last_touch(db, live, news=True)
            for c in live:
                since = news.get(c['id'])
                if c['status'] in still_needed.OPEN and not c.get('urgent') and not c.get('expires_at') and not (c.get('due') and str(c['due'])[:10] >= today.isoformat()) and since \
                        and current - since >= dt.timedelta(days=still_needed.DAYS):
                    c['older'] = since.isoformat()
            goal()
    ts = lambda c: dt.datetime.fromisoformat(c['created_at']).timestamp()
    if after:
        key = lambda c: (not due_soon(c, today), -c.get('priority', 1), -ts(c), -(c['weight'] or 0), c['id'])
    else:
        key = lambda c: (not due_soon(c, today), not c.get('helps'), -ts(c), -(c['weight'] or 0), c['id'])
    older = lambda c: bool(c.get('older')) and not due_soon(c, today)
    young = sorted([c for c in live if not older(c)], key=key)
    old = sorted([c for c in live if older(c)], key=key)
    return [c['_id'] for c in young], [c['_id'] for c in old], {c['_id']: c for c in live}


def score(machine, order, old, step):
    """(right pairs, pairs, important ones in Older, important ones) at checkpoint step."""
    tiers = {i['id']: i['tiers'][step] for i in machine['items']}
    seen = order + old
    right = pairs = 0
    for a in seen:
        for b in seen:
            if tiers[a] > tiers[b]:
                pairs += 1
                right += seen.index(a) < seen.index(b)
    important = [i for i in seen if tiers[i] == 2]
    return right, pairs, sum(i in old for i in important), len(important)


def labels(machine, cards):
    """(importance right, shape right, items) against the item's expected words."""
    imp = shp = 0
    for item_id, row in cards.items():
        want = row['_item']['expect']
        imp += (row.get('importance') or 'normal') == want['importance']
        shp += (row.get('shape') or 'steady') == want['shape']
    return imp, shp, len(cards)


def main():
    p = argparse.ArgumentParser()
    p.add_argument('--model', required=True)
    p.add_argument('--effort', default='low')
    p.add_argument('--cap', type=int, default=1_000_000)
    p.add_argument('--out', default='')
    p.add_argument('--machines', default='')
    a = p.parse_args()
    R = review_batch()
    folder = HERE / 'held-out'
    if not R.frozen_ok(folder):
        sys.exit('held-out set differs from FROZEN')
    base, key = os.environ['OPENAI_BASE_URL'].rstrip('/'), os.environ['OPENAI_API_KEY']
    A = R.load_app()
    from seams import patch_everywhere
    machines = [json.loads(f.read_text()) for f in sorted(folder.glob('*.json'))]
    if a.machines:
        machines = [m for m in machines if m['machine'] in a.machines.split(',')]
    spend = R.Spend(a.cap)
    totals = {arm: {'right': [0] * 3, 'pairs': [0] * 3, 'lost': [0] * 3, 'important': [0] * 3} for arm in ('before', 'after', 'control')}
    words = {'after': [0, 0, 0], 'control': [0, 0, 0]}
    agree = [0, 0, 0]
    made = {'after': 0, 'control': 0}
    seconds = {'after': 0.0, 'control': 0.0}
    detail = []
    for machine in machines:
        if spend.total() > a.cap:
            print(f"cap: stopped before {machine['machine']}")
            break
        clock = dt.datetime.fromisoformat(machine['now']).astimezone(dt.timezone.utc)
        runs = {}
        for arm in ('after', 'control'):
            with patch_everywhere(A, 'now', return_value=clock.isoformat()):
                folder_, app, ids, took = reviewed(R, A, machine, base, key, a.model, a.effort, spend, arm)
            runs[arm] = (folder_, app, cards_of(app, machine, ids))
            seconds[arm] += took
            made[arm] += len(runs[arm][2])
            got = labels(machine, runs[arm][2])
            words[arm] = [x + y for x, y in zip(words[arm], got)]
        both = set(runs['after'][2]) & set(runs['control'][2])
        agree[0] += sum((runs['after'][2][i].get('importance') or '') == (runs['control'][2][i].get('importance') or '') for i in both)
        agree[1] += sum((runs['after'][2][i].get('shape') or '') == (runs['control'][2][i].get('shape') or '') for i in both)
        agree[2] += len(both)
        for step, days in enumerate(CHECKPOINTS):
            stamp = (clock + dt.timedelta(days=days)).isoformat()
            for arm, (run, after) in (('before', ('after', False)), ('after', ('after', True)), ('control', ('control', True))):
                order, old, shown = placed(runs[run][1], runs[run][2], stamp, after)
                r, n, lost, imp = score(machine, order, old, step)
                t = totals[arm]
                t['right'][step] += r
                t['pairs'][step] += n
                t['lost'][step] += lost
                t['important'][step] += imp
                detail.append({'machine': machine['machine'], 'day': days, 'arm': arm, 'order': order, 'older': old,
                               'words': {i: [shown[i].get('importance'), shown[i].get('shape'), shown[i].get('priority')] for i in shown}})
        for run in runs.values():
            shutil.rmtree(run[0], ignore_errors=True)
        print(f"{machine['machine']}: to-dos {len(runs['after'][2])}/{len(machine['items'])} and {len(runs['control'][2])}; tokens so far {spend.total()}", flush=True)
    report = {}
    for arm, t in totals.items():
        report[arm] = {'pairs_right': sum(t['right']) / max(1, sum(t['pairs'])), 'pairs': sum(t['pairs']),
                       'by_day': {CHECKPOINTS[i]: round(t['right'][i] / max(1, t['pairs'][i]), 3) for i in range(3)},
                       'important_in_older': {CHECKPOINTS[i]: f"{t['lost'][i]} of {t['important'][i]}" for i in range(3)}}
    for arm in ('after', 'control'):
        w = words[arm]
        use = spend.by.get(arm, {})
        report[arm]['importance_right'] = round(w[0] / max(1, w[2]), 3)
        report[arm]['shape_right'] = round(w[1] / max(1, w[2]), 3)
        report[arm]['todos'] = made[arm]
        report[arm]['review_tokens'] = use.get('input', 0) + use.get('output', 0)
        report[arm]['review_output_tokens'] = use.get('output', 0)
        report[arm]['review_seconds'] = round(seconds[arm], 1)
    report['runs_agree'] = {'importance': f'{agree[0]} of {agree[2]}', 'shape': f'{agree[1]} of {agree[2]}'}
    report['spend'] = {'total': spend.total(), 'by': spend.by}
    for arm in ('before', 'after', 'control'):
        r = report[arm]
        print(f"{arm:8} pairs right {r['pairs_right']:.2f} of {r['pairs']} by day {r['by_day']}  important in Older {r['important_in_older']}"
              + (f"  importance {r['importance_right']}  shape {r['shape_right']}  to-dos {r['todos']}  tokens {r['review_tokens']}" if arm != 'before' else ''))
    print('runs agree', report['runs_agree'], 'total tokens', spend.total())
    if a.out:
        Path(a.out).write_text(json.dumps({'report': report, 'detail': detail}, indent=1, default=list))


if __name__ == '__main__':
    main()
