"""Too many to-dos, or the right ones? The batched signal review (machine/app/batch_review.py) on a held-out set of
look-alike pairs: messages that need no to-do (a chat the owner already answered, a teammate's support conversation, a
pitch nobody asked for) next to close cousins that do (an unanswered chat, a conversation that asks for the owner, a
prospect). Precision and recall of to-dos for work that needs the owner, so a fix for noise can't quietly drop real
work. Throwaway stores; nothing is sent. README.md has the set, the bar and the results.

    OPENAI_BASE_URL=... OPENAI_API_KEY=... python3 evals/todo-quality/run.py --model <model> [--cap 1000000] [--arms batched,control]

The review-batch harness (evals/review-batch/run.py) does the seeding, the run and the grading; this adds Intercom
conversations and a support account to its made-up Machines, and its own frozen set and report."""
import argparse
import concurrent.futures
import contextlib
import datetime as dt
import importlib.util
import json
import os
import random
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
spec = importlib.util.spec_from_file_location('review_batch_run', HERE.parent / 'review-batch' / 'run.py')
base_run = importlib.util.module_from_spec(spec)
spec.loader.exec_module(base_run)

OWNER_ADMIN = '101'  # the owner's admin id in the made-up Intercom workspace


def event(m, machine):
    """A held-out message as its source stores it: Intercom's as machine/sources/intercom stores a conversation (its
    assignee, the team's admins by address), the rest as review-batch stores them."""
    if m['kind'] != 'intercom.conversation':
        return base_run.original_event(m, machine)
    owner = machine['owner']
    admins = {OWNER_ADMIN: owner['email']}
    for n, mate in enumerate(owner.get('teammates') or []):
        admins[str(201 + n)] = mate['email']
    meta = {'conversation_id': m['conversation'], 'state': m.get('state', 'open'), 'admin_emails': admins}
    name, _, address = m['from'].partition(' <')
    meta.update(contact_name=name.strip(), contact_email=address.rstrip('>').strip())
    assignee = m.get('assignee') or 'nobody'
    if assignee == 'owner':
        meta.update(admin_assignee_id=OWNER_ADMIN, assignee_name=owner['name'], assignee_email=owner['email'])
    elif isinstance(assignee, dict) and assignee.get('teammate'):
        mate_name, _, mate_email = assignee['teammate'].partition(' <')
        mate_email = mate_email.rstrip('>').strip()
        admin = next((k for k, v in admins.items() if v == mate_email), '299')
        meta.update(admin_assignee_id=admin, assignee_name=mate_name.strip(), assignee_email=mate_email)
    elif assignee == 'team':
        meta['team_assignee_id'] = '5001'
    return {'account_id': m['account'], 'source_id': machine['machine'] + '-' + m['key'], 'kind': m['kind'],
            'occurred_at': dt.datetime.fromisoformat(m['at']).astimezone(dt.timezone.utc).isoformat(), 'title': m.get('subject') or name,
            'body': m['body'], 'metadata': meta, 'deleted': False}


def seed(A, machine, folder, batch, owner_md=False):
    """review-batch's seed, with a support account (Intercom) on the owner's Work."""
    owner = machine['owner']
    store = A.Store(Path(folder) / 'events.sqlite')
    app = object.__new__(A.App)
    app.store = store
    app.quick_first_review = lambda db: 0  # a regular review, not a first look
    boundary = {'work': 'work:' + owner['company'], 'home': 'personal', 'chat': 'personal', 'support': 'work:' + owner['company'], 'billing': 'work:' + owner['company']}
    app.config = {'accounts': [{'id': x['id'], 'service': x['service'], 'email': x.get('email', ''), 'boundary': boundary.get(x['id'], 'personal' if x['id'] == 'phone' else 'work:' + owner['company']), 'language': owner['language']}
                               for x in machine['accounts']],
                  'language': owner['language'], 'owner_name': owner['name'],
                  'review_worker': {'enabled': True, 'gap_seconds': 0, 'timeout_seconds': 3600, 'min_signals': 1},
                  'openclaw_workspace': folder}
    for account in {m['account'] for m in machine['prior'] + machine['signals']}:
        store.commit_page(account, {}, [event(m, machine) for m in machine['prior'] if m['account'] == account])
    accounts = [x['id'] for x in machine['accounts']]
    for _ in range(5):  # the earlier messages, reviewed by an earlier review
        claim = store.begin_analysis(accounts, 120, A.REVIEW_SESSION_PREFIX + 'seed', 'seed')
        if not claim.get('analysis_id'):
            break
        store.finish_analysis(claim['analysis_id'], 'Reviewed', A.REVIEW_SESSION_PREFIX + 'seed', 'seed', released_ids=[])  # not asked back: these are seeded as reviewed
    with store.connect() as db:
        ids = {r['source_id'].split('-', 1)[1]: r['id'] for r in db.execute('SELECT id,source_id FROM events')}
        if db.execute('SELECT 1 FROM events WHERE analyzed_version<version LIMIT 1').fetchone():
            raise ValueError('earlier messages left unreviewed')
    cards, later = {}, (dt.datetime.fromisoformat(machine['now']) + dt.timedelta(days=4)).astimezone(dt.timezone.utc).isoformat()
    for todo in machine['todos']:
        saved = store.suggest('eval:' + todo['key'], todo['title'], todo['body'], [ids[k] for k in todo['evidence']], 'digest', '08:30',
                              work=todo['area'] == 'work', personal=todo['area'] == 'personal', waiting_on=todo.get('waiting_on'))
        cards[todo['key']] = saved['id']
        if todo['status'] == 'snoozed':
            store.decide(saved['id'], 'snooze', '', 'eval-snooze-' + todo['key'], 'dashboard', snoozed_until=later)
        elif todo['status'] == 'done':
            store.decide(saved['id'], 'complete', '', 'eval-done-' + todo['key'], 'dashboard')
    for account in {m['account'] for m in machine['signals']}:
        store.commit_page(account, {}, [event(m, machine) for m in machine['signals'] if m['account'] == account])
    with store.connect() as db:
        ids = {r['source_id'].split('-', 1)[1]: r['id'] for r in db.execute('SELECT id,source_id FROM events')}
    return app, ids, cards


def precision_recall(rows):
    """To-dos for work that needs the owner: an item wants one when its outcome is todo or update; the arm made one when
    it made or updated a to-do (or set one waiting) from that item's messages. (precision, recall, made, wanted, hits)."""
    made = wanted = hits = 0
    for machine, got, *_ in rows:
        seen = base_run.outcomes(machine, got)
        for item in machine['items']:
            want = item['outcome'] in ('todo', 'update')
            did = seen[item['id']]['did'] in ('todo', 'update', 'wait')
            made += did
            wanted += want
            hits += did and want
    return hits / max(1, made), hits / max(1, wanted), made, wanted, hits


def main():
    p = argparse.ArgumentParser()
    p.add_argument('--model', required=True)
    p.add_argument('--judge')
    p.add_argument('--effort', default='low')
    p.add_argument('--cap', type=int, default=1_000_000)
    p.add_argument('--machines', default='')
    p.add_argument('--out', default='')
    p.add_argument('--arms', default='batched,control')
    p.add_argument('--verbose', action='store_true', help='every item: what the arm did and the promises it recorded')
    a = p.parse_args()
    folder = HERE / 'held-out'
    if not base_run.frozen_ok(folder):
        sys.exit('held-out set differs from FROZEN')
    base, key = os.environ['OPENAI_BASE_URL'].rstrip('/'), os.environ['OPENAI_API_KEY']
    A = base_run.load_app()
    from seams import patch_everywhere
    machines = [json.loads(f.read_text()) for f in sorted(folder.glob('*.json'))]
    if a.machines:
        machines = [m for m in machines if m['machine'] in a.machines.split(',')]
    random.Random(7).shuffle(machines)
    spend = base_run.Spend(a.cap)
    arms = tuple(x for x in ('batched', 'control') if x in a.arms.split(','))
    results, per_machine = {arm: [] for arm in arms}, []
    for machine in machines:
        if per_machine and spend.total() + max(per_machine) > a.cap:
            print(f"cap: stopped before {machine['machine']} at {spend.total()} tokens")
            break
        before = spend.total()
        clock = dt.datetime.fromisoformat(machine['now']).astimezone(dt.timezone.utc).isoformat()
        with patch_everywhere(A, 'now', return_value=clock), concurrent.futures.ThreadPoolExecutor(2) as pool:
            jobs = {arm: pool.submit(base_run.run_arm, A, machine, arm, base, key, a.model, a.effort, spend) for arm in arms}
            got = {arm: job.result() for arm, job in jobs.items()}
        for arm in arms:
            scores = base_run.judge(machine, got[arm], base, key, a.judge or a.model, spend) if a.judge else {}
            results[arm].append((machine, got[arm], base_run.grade(machine, got[arm]), scores))
        per_machine.append(spend.total() - before)
        print(f"{machine['machine']}: {per_machine[-1]} tokens; " + '; '.join(
            f"{arm} {results[arm][-1][2][0]}/{results[arm][-1][2][1]}" for arm in arms), flush=True)
    report = {}
    for arm in arms:
        rows = results[arm]
        n = sum(r[2][1] for r in rows)
        precision, recall, made, wanted, hits = precision_recall(rows)
        scores = [v for *_, s in rows for v in s.values()]
        report[arm] = {'agreement': sum(r[2][0] for r in rows) / max(1, n), 'items': n, 'precision': precision, 'recall': recall,
                       'made': made, 'wanted': wanted, 'hits': hits,
                       'promises': sum(r[2][4] for r in rows) / max(1, sum(r[2][5] for r in rows)),
                       'usefulness': sum(scores) / max(1, len(scores)) if scores else None,
                       'wrong': [w for r in rows for w in r[2][6]]}
        r = report[arm]
        print(f"{arm:8} agreement {r['agreement']:.2f} of {n}  precision {precision:.2f} ({hits}/{made})  recall {recall:.2f} ({hits}/{wanted})  "
              f"promises {r['promises']:.2f}" + (f"  useful {r['usefulness']:.2f}" if scores else ''))
        for w in r['wrong']:
            print('   ', w)
        if a.verbose:
            for machine, got, *_ in rows:
                for item_id, seen in base_run.outcomes(machine, got).items():
                    print('   ', machine['machine'], item_id, seen['did'], sorted(x for x in seen['promises'] if x))
    report['spend'] = {'total': spend.total(), 'by': spend.by}
    print('total tokens', spend.total())
    if a.out:
        Path(a.out).write_text(json.dumps(report, indent=1, default=list))


base_run.original_event = base_run.event
base_run.event = event
base_run.seed = seed

if __name__ == '__main__':
    with contextlib.suppress(KeyboardInterrupt):
        main()
