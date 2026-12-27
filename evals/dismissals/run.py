"""Does what the owner wrote when they dismissed a to-do hold for the next one? Two reviews on made-up Machines: the first gets
the dismissed to-dos and their reasons (and can learn from them), the second gets new messages: some of the same kind (no
to-do), some close to them that do need the owner (a to-do). Counts needless and missed to-dos. Throwaway stores; nothing is sent.
--set day: 200 messages of one day in a normal mix (25 that need the owner, 40 borderline, the rest nothing), the set the number for the owner is from.

    OPENAI_BASE_URL=... OPENAI_API_KEY=... python3 evals/dismissals/run.py --model <model> [--arm batched|agent] [--history 300]

--history: this many facts from old messages beside them, as on a Machine with a long history. README.md has the results."""
import argparse
import concurrent.futures
import datetime as dt
import hashlib
import importlib.util
import json
import os
import sys
import tempfile
from pathlib import Path

HERE = Path(__file__).resolve().parent
spec = importlib.util.spec_from_file_location('todo_quality_run', HERE.parent / 'todo-quality' / 'run.py')
quality = importlib.util.module_from_spec(spec)
spec.loader.exec_module(quality)
base_run = quality.base_run
OLD_NOTE = ('Old note {n}: the {what} of that year went through {who}, as it says in a message about it.')


def event(m, machine):
    """The kinds the day set has beside mail, chats and support, as their sources store them."""
    base = {'account_id': m['account'], 'source_id': machine['machine'] + '-' + m['key'], 'kind': m['kind'], 'title': m.get('subject') or '', 'body': m['body'],
            'occurred_at': dt.datetime.fromisoformat(m['at']).astimezone(dt.timezone.utc).isoformat(), 'deleted': False}
    if m['kind'] == 'android.notification':
        return {**base, 'metadata': {'package_name': 'example.' + m['from'].lower().replace(' ', ''), 'app_name': m['from'], 'is_ongoing': False, 'category': None, 'channel_id': 'main'}}
    if m['kind'] == 'calendar.event':
        end = (dt.datetime.fromisoformat(m['at']) + dt.timedelta(minutes=45)).isoformat()
        me = machine['owner']['email']
        return {**base, 'metadata': {'start': {'dateTime': m['at']}, 'end': {'dateTime': end}, 'end_at': end, 'all_day': False, 'timezone': 'UTC', 'status': 'confirmed',
                                     'organizer': {'email': me, 'self': True}, 'attendees': [{'email': me, 'self': True, 'responseStatus': 'accepted'}, {'email': 'lena@brightloom.example', 'responseStatus': 'accepted'}],
                                     'recurring_event_id': 'series-' + base['title'].lower().replace(' ', '-')}}
    if m['kind'] == 'zoom.summary':
        return {**base, 'metadata': {'meeting_id': m['key'], 'participants': [machine['owner']['name'], 'Lena Moss']}}
    return quality_event(m, machine)


quality_event = base_run.event
base_run.event = quality.event = event


def review(A, app, arm, ask, request_spend):
    """One review_step, as review-batch's run_arm runs it."""
    base, key, model, effort, spend = request_spend
    got = []
    if arm == 'agent':
        app.batch_review_on = lambda: False  # today's app reviews in batches unless told
    else:
        app.batch_turn = app.settled_turn = ask
    app.review_step(lambda request: (got.append(dict(request)), {'status': 'admitted'})[1])
    if got:  # the agent review, or the agent turn that takes over a batched run whose finish was refused, as on a Machine
        base_run.agent_run(A, app, got[0], base, key, model, effort, spend, arm if arm == 'agent' else 'agent turn after a batched one')
        app.review_step(lambda request: {'status': 'ok'})


def run(A, machine, arm, history, others, clock, spent, first_pass=''):
    from machine.store import decision_rows
    base, key, model, effort, spend = spent

    def ask(prompt):
        reply = base_run.post(base, key, {'model': model, 'input': prompt, 'reasoning': {'effort': effort}, 'max_output_tokens': 24000})
        spend.add(arm, reply.get('usage') or {})
        return base_run.text_of(reply)
    with tempfile.TemporaryDirectory() as folder:
        first = {**machine, 'signals': [{'key': 'W1', 'account': 'home', 'kind': 'gmail.message', 'at': '2026-12-08T08:00:00+00:00', 'from': 'Shop <no-reply@shop.example>',
                                         'to': [], 'cc': [], 'subject': 'Your receipt', 'body': 'Thanks for your order of 12.00.', 'thread': 't-w1', 'list': False, 'from_me': False}]}
        app, ids, _ = quality.seed(A, first, folder, batch=arm != 'agent')
        store = app.store
        for d in machine['dismissed']:
            card = store.suggest('eval:' + d['key'], d['title'], d['body'], [ids[k] for k in d['evidence']], 'digest', '08:30', work=d['area'] == 'work', personal=d['area'] == 'personal')
            store.decide(card['id'], 'reject', d['reason'], 'eval-no-' + d['key'], 'dashboard')
        review(A, app, arm, ask, spent)
        with store.connect() as db:
            db.execute('PRAGMA foreign_keys=OFF')
            rules = db.execute("SELECT count(DISTINCT decision_id) FROM facts WHERE removed_at IS NULL AND decision_id LIKE 'eval-no-%'").fetchone()[0]
            for n in range(history):  # read from old messages after the owner said theirs
                db.execute("INSERT INTO facts(text,decision_id,created_at,kind,fact_kind,source) VALUES(?,?,?,'fact','fact','history:email')",
                           (OLD_NOTE.format(n=n, what=('repairs', 'orders', 'travel', 'printing', 'insurance')[n % 5], who=('Alma', 'Boris', 'Celia', 'Dirk')[n % 4]),
                            f'history:2025-0{1 + n % 9}-10:{100000 + n}', clock))
            for n in range(others):  # what the owner did in the days between: the dismissals are no longer the latest
                at = (dt.datetime.fromisoformat(clock) - dt.timedelta(hours=1 + n)).isoformat()
                db.execute("INSERT INTO suggestions(id,dedupe_key,title,body,event_ids,account_ids,created_at,status) VALUES(?,?,?,'Body','[]','[\"work\"]',?,?)",
                           (f'other-{n}', f'other-{n}', f'Send person {n} the papers they asked for about matter {n}', at, 'completed' if n % 5 else 'rejected'))
                decision_rows.write(db, f'other-{n}', f'other-{n}', 'complete' if n % 5 else 'reject', f'done by phone, matter {n}' if n % 4 == 0 else '', 'dashboard',
                                    at, who=decision_rows.AS_NAMED)
            old = (dt.datetime.fromisoformat(clock) - dt.timedelta(days=12)).isoformat()
            db.execute("UPDATE decisions SET created_at=? WHERE id LIKE 'eval-no-%'", (old,))
            db.execute("UPDATE suggestions SET created_at=? WHERE dedupe_key LIKE 'eval:%'", (old,))
            db.execute("UPDATE facts SET created_at=? WHERE decision_id LIKE 'eval-no-%'", (old,))
        for account in {m['account'] for m in machine['signals']}:
            store.commit_page(account, {}, [base_run.event(m, machine) for m in machine['signals'] if m['account'] == account])
        with store.connect() as db:
            ids = {r['source_id'].split('-', 1)[1]: r['id'] for r in db.execute('SELECT id,source_id FROM events')}
        if first_pass:  # the automated ones sorted by the small model first, as on a Machine
            def small(text):
                reply = base_run.post(base, key, {'model': first_pass, 'input': text, 'reasoning': {'effort': 'low'}, 'max_output_tokens': 6000})
                spend.add('first pass', reply.get('usage') or {})
                return base_run.text_of(reply)
            app.first_pass_model = small
            for _ in range(10):
                rows = store.first_pass_due()
                if not rows:
                    break
                app.first_pass_run(rows, (first_pass, 'low'), [machine['owner']['email']])
        log = base_run.Log(app)
        for n in range(6):  # a review takes at most 120 messages
            review(A, app, arm, ask, spent)
            with store.connect() as db:
                if not db.execute('SELECT 1 FROM events WHERE analyzed_version<version LIMIT 1').fetchone():
                    break
        with store.connect() as db:
            left = db.execute('SELECT count(*) FROM events WHERE analyzed_version<version').fetchone()[0]
            rows = {r['id']: dict(r) for r in db.execute('SELECT * FROM suggestions')}
        return {'calls': log.calls, 'ids': ids, 'cards': {}, 'left': left, 'rows': rows, 'rules': rules}


def about(machine, got):
    """The items a to-do was made for: the one its first new message belongs to (an older one of the same sender may come before it). One to-do
    may cite the message next to it as well, and that is no second to-do."""
    of = {got['ids'][k]: item['id'] for item in machine['items'] for k in item['signals']}
    return {of[first] for name, args, result, refused in got['calls'] if name == 'suggest' and refused is None and isinstance(result, dict) and result.get('id')
            for first in [next((int(i) for i in args.get('event_ids') or [] if str(i).isdigit() and int(i) in of), None)] if first in of}


def per_item(machine, got):
    """{item id: how many separate to-dos were made for it}: two sources of one matter are one to-do."""
    of = {got['ids'][k]: item['id'] for item in machine['items'] for k in item['signals']}
    cards = {}
    for name, args, result, refused in got['calls']:
        if name == 'suggest' and refused is None and isinstance(result, dict) and result.get('id'):
            first = next((int(i) for i in args.get('event_ids') or [] if str(i).isdigit() and int(i) in of), None)
            if first:
                cards.setdefault(of[first], set()).add(result['id'])
    return {item: len(found) for item, found in cards.items()}


def main():
    p = argparse.ArgumentParser()
    p.add_argument('--model', required=True)
    p.add_argument('--effort', default='low')
    p.add_argument('--arm', default='batched')
    p.add_argument('--history', type=int, default=300)
    p.add_argument('--others', type=int, default=160, help='to-dos decided between the dismissals and the new messages')
    p.add_argument('--rounds', type=int, default=1)
    p.add_argument('--set', default='held-out', choices=('held-out', 'day', 'long'))
    p.add_argument('--out', default='')
    p.add_argument('--first-pass', default='', help='the small model that sorts automated messages before the review')
    p.add_argument('--without', action='store_true', help='no dismissed to-dos at all: how many needless ones the set gives by itself')
    a = p.parse_args()
    lines = (HERE / 'FROZEN').read_text().splitlines()
    if any(f'{hashlib.sha256(f.read_bytes()).hexdigest()}  {a.set}/{f.name}' not in lines for f in (HERE / a.set).glob('*.json')):
        sys.exit('held-out set differs from FROZEN')
    sys.path.insert(0, str(HERE.parent))
    import fence  # here too, for a version whose load_app has none yet
    fence.close()
    A = base_run.load_app()
    from seams import patch_everywhere
    spend = base_run.Spend(10 ** 9)
    spent = (os.environ['OPENAI_BASE_URL'].rstrip('/'), os.environ['OPENAI_API_KEY'], a.model, a.effort, spend)
    machines = [json.loads(f.read_text()) for f in sorted((HERE / a.set).glob('*.json'))]
    machines = [{**m, 'dismissed': []} for m in machines] if a.without else machines
    needless, missed, none, wanted, rules, reasons, left, double, wrong = 0, 0, 0, 0, 0, 0, 0, 0, []
    refusals = []
    made_all = []  # [to-do id, title, messages] of every save, to read by hand
    groups = {}  # {group: [needless, of, missed, of, doubles]}: a fix that helps one kind and harms another shows
    clock = dt.datetime.fromisoformat(machines[0]['now']).astimezone(dt.timezone.utc).isoformat()
    with patch_everywhere(A, 'now', return_value=clock), concurrent.futures.ThreadPoolExecutor(3) as pool:
        jobs = [(m, pool.submit(run, A, m, a.arm, a.history, a.others, clock, spent, a.first_pass)) for _ in range(a.rounds) for m in machines]
        for machine, job in jobs:
            got = job.result()
            cards = per_item(machine, got)
            key_of = {v: k for k, v in got['ids'].items()}
            made_here = [[r['id'], a_.get('title'), [key_of.get(int(i)) for i in a_.get('event_ids') or [] if str(i).isdigit()]]
                         for n, a_, r, no in got['calls'] if n == 'suggest' and no is None and isinstance(r, dict) and r.get('id')]
            made_all += made_here
            double += sum(max(0, n - 1) for n in cards.values())
            refusals += [f'{n}: {str(no)[:300]}' for n, _, _, no in got['calls'] if no is not None]
            rules, reasons, left = rules + got['rules'], reasons + len(machine['dismissed']), left + got['left']
            made_for = about(machine, got)
            cited = {k for _, _, keys in made_here for k in keys}
            for item in machine['items']:
                made = item['id'] in made_for
                want = item['outcome'] == 'todo'
                if want and not made:  # one to-do for two matters of one person covers both
                    made = any(k in cited for k in item['signals'])
                g = groups.setdefault(item.get('group', 'all'), [0, 0, 0, 0, 0])
                g[0] += made and not want; g[1] += not want; g[2] += want and not made; g[3] += want; g[4] += max(0, cards.get(item['id'], 0) - 1)
                wanted, none = wanted + want, none + (not want)
                needless, missed = needless + (made and not want), missed + (want and not made)
                if made != want:
                    wrong.append(f"{machine['machine']}/{item['id']} {item.get('group', '')} {'needless' if made else 'missed'}")
    if left:
        print(f'NOT A RESULT: {left} messages not reviewed')
    print(f'{a.arm} {a.model} history {a.history}: needless {needless} of {none}, missed {missed} of {wanted}, doubles {double}, reasons kept {rules} of {reasons}, '
          f'left {left}, tokens {spend.total()} {spend.by}')
    for g, (a_, b_, c_, d_, e_) in sorted(groups.items()):
        print(f'  {g}: needless {a_} of {b_}, missed {c_} of {d_}, doubles {e_}')
    print('  ' + ', '.join(sorted(wrong)))
    if a.out:
        Path(a.out).write_text(json.dumps({'needless': needless, 'missed': missed, 'doubles': double, 'none': none, 'wanted': wanted, 'rules': rules, 'reasons': reasons,
                                           'groups': groups, 'left': left, 'refused': refusals, 'valid': not left, 'wrong': wrong, 'made': made_all, 'spend': spend.by}, indent=1))


if __name__ == '__main__':
    main()
