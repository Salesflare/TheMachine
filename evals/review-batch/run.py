"""The signal review as an agent turn against the batched review (always on since 2026-12) on the frozen held-out set,
with the batched arm run twice as the control. Throwaway stores; nothing is sent. README.md has the set and the bar.

    OPENAI_BASE_URL=... OPENAI_API_KEY=... python3 evals/review-batch/run.py --model <model> [--judge <model>] [--cap 1000000]

OPENAI_API_KEY is the whole Authorization value. Both arms run App.review_step on the same seeded store: the agent arm
answers the run's prompt with AGENTS.md and the assistant_signals tool in a loop (each call through App.action, with the
session and run the plugin adds); the batched arm as review_step runs it, its calls to the same model."""
import argparse
import concurrent.futures
import contextlib
import datetime as dt
import importlib.util
import hashlib
import json
import os
import random
import sys
import tempfile
import threading
import time
import urllib.error
import urllib.request
import uuid
from pathlib import Path

HERE = Path(__file__).resolve().parent
ROOT = HERE.parent.parent
# What the plugin lets a review call, and the host-owned args it sets (openclaw-plugin/index.ts, assistant_signals)
# (a plain list for the agent arm's tool: never an *_ACTIONS set, which only machine/actions.py holds)
REVIEW_TOOLS = ('status', 'events', 'begin_analysis', 'analysis_page', 'finish_analysis', 'suggest', 'remember_fact', 'looks_handled',
                'handoff_on_it', 'promise', 'related', 'graph', 'meeting_notes')
HOST_ARGS = ('_review_session', '_review_run', '_session', '_run', '_owner_chat', '_notes_session', '_released_ids', 'full')
STAMPED = ('suggest', 'remember_fact', 'promise', 'graph')
AGENT_CALLS = 40  # model turns of one agent run, at most
SETTLED_MODEL = 'gpt-6-luna'  # the small model the check of new to-dos asks (machine/app/settled.py CALIBRATED)
DIRECTIONS = {'owner': 'mine', 'mine': 'mine', 'theirs': 'theirs'}


def frozen_ok(folder):
    """The held-out files match FROZEN (sha256 per file), written before the first run."""
    lines = (folder.parent / 'FROZEN').read_text().split('\n')
    want = {k: v for k, v in (reversed(line.split('  ', 1)) for line in lines if '  ' in line)}
    have = {f'{folder.name}/{p.name}': hashlib.sha256(p.read_bytes()).hexdigest() for p in sorted(folder.glob('*.json'))}
    return bool(have) and have == want


class Spend:
    """Tokens of the round, against a hard cap (a Machine starts only while its estimate fits)."""

    def __init__(self, cap):
        self.cap, self.lock = cap, threading.Lock()
        self.by = {}

    def add(self, arm, usage):
        with self.lock:
            row = self.by.setdefault(arm, {'input': 0, 'cached': 0, 'output': 0, 'calls': 0})
            row['input'] += usage.get('input_tokens', 0)
            row['cached'] += (usage.get('input_tokens_details') or {}).get('cached_tokens', 0)
            row['output'] += usage.get('output_tokens', 0)
            row['calls'] += 1

    def total(self):
        return sum(r['input'] + r['output'] for r in self.by.values())


def post(base, key, body):
    for attempt in range(6):
        try:
            request = urllib.request.Request(base + '/responses', json.dumps(body).encode(), {'Authorization': key, 'Content-Type': 'application/json'})
            with urllib.request.urlopen(request, timeout=300) as r:
                return json.load(r)
        except urllib.error.HTTPError as error:
            if error.code < 500 and error.code != 429:
                raise ValueError(f'HTTP {error.code}: {error.read()[:300]!r}') from None
            time.sleep(2 ** attempt)
        except (OSError, ValueError):
            if attempt == 5:
                raise
            time.sleep(2 ** attempt)
    raise ValueError('no answer')


def text_of(reply):
    return ''.join(c.get('text', '') for o in reply.get('output', []) if o.get('type') == 'message' for c in o.get('content') or [])


def load_app(also=(), fenced=True):
    """The app, imported behind evals/fence.py: the process ends when anything asks a model but this eval, with its test key. also: a local
    embedding server's URL. fenced=False only for an eval that starts a Gateway in a home of its own."""
    if fenced:
        sys.path.insert(0, str(ROOT / 'evals'))
        import fence
        fence.close(also)
    sys.path.insert(0, str(ROOT))
    sys.path.insert(0, str(ROOT / 'tests'))
    import machine.main as main
    from machine.store.review import REVIEW_SESSION_PREFIX
    main.REVIEW_SESSION_PREFIX = REVIEW_SESSION_PREFIX
    from machine.app import plan_todos
    plan_todos.PASSED = None  # chat_plans is measured here on any model
    return main


def event(m, machine):
    """A held-out message as its source stores it (machine/sources/gmail.py, whatsapp.py)."""
    if m['kind'] == 'gmail.message':
        meta = {'from': m['from'], 'to': ', '.join(m.get('to') or []), 'cc': ', '.join(m.get('cc') or []), 'thread_id': m['thread'],
                'labels': ['SENT'] if m.get('from_me') else ['INBOX', 'UNREAD'], 'attachments': []}
        if m.get('list'):
            meta['list_unsubscribe'] = True
        title = m.get('subject') or '(no subject)'
    else:
        mine = bool(m.get('from_me'))
        name = m['from'] if not mine else 'You'
        meta = {'chat_name': m.get('chat_name') or (m['chat'] if m.get('group') else m['from']), 'chat_id': m['chat'] + ('@g.us' if m.get('group') else '@s.whatsapp.net'),
                'from_me': mine, 'from': name, 'sender_display': name,
                'sender_identity': 'authenticated_account_owner' if mine else 'source_label_unverified'}
        title = meta['chat_name']
    return {'account_id': m['account'], 'source_id': machine['machine'] + '-' + m['key'], 'kind': m['kind'],
            'occurred_at': dt.datetime.fromisoformat(m['at']).astimezone(dt.timezone.utc).isoformat(), 'title': title, 'body': m['body'],
            'metadata': meta, 'deleted': False}


def user_md(owner):
    """The owner arm's USER.md, from the Machine's owner as onboarding's profile draft writes one: who they are, what
    matters, what to leave alone. Made up like the set; the same rules for every Machine."""
    return (f"# About me\n\n- Name: {owner['name']}\n- Role: {owner['role']}\n- Company: {owner['company']}\n- Languages: {owner['language']}\n\n"
            '## What matters\n- Clients and partners waiting on me, and money owed either way\n- Family and home matters with a date\n\n'
            '## Leave alone\n- Newsletters, marketing and product announcements: never a to-do\n'
            '- Notifications that only confirm something already done\n')


def seed(A, machine, folder, batch, owner_md=False):
    """A throwaway Machine: earlier messages reviewed, its to-dos as they stand, then the new messages. (app, ids by key, cards by key).
    Its own workspace in the folder, never this computer's: USER.md only for the owner arm."""
    owner = machine['owner']
    if owner_md:
        (Path(folder) / 'USER.md').write_text(user_md(owner))
    store = A.Store(Path(folder) / 'events.sqlite')
    app = object.__new__(A.App)
    app.store = store
    app.quick_first_review = lambda db: 0  # a regular review, not a first look
    app.mailbox_lookup = lambda account_ids, query, limit=5: ([], {})  # a mailbox of made-up mail holds nothing beyond what is collected
    boundary = {'work': 'work:' + owner['company'], 'home': 'personal', 'chat': 'personal'}
    app.config = {'accounts': [{'id': x['id'], 'service': x['service'], 'email': x.get('email', ''), 'boundary': boundary[x['id']], 'language': owner['language']}
                               for x in machine['accounts']],
                  'language': owner['language'], 'owner_name': owner['name'],
                  'review_worker': {'enabled': True, 'gap_seconds': 0, 'timeout_seconds': 3600, 'min_signals': 1},
                  'openclaw_workspace': folder}
    # as App has it (machine/main.py): the store places and checks a to-do's area by the accounts, and its own checks read the settings
    store.accounts, store.config = app.config['accounts'], app.config
    if not batch:  # the agent arm: an agent turn, as after a batched run that failed (batch_review_on)
        app.batch_review_on = lambda: False
    for account in {m['account'] for m in machine['prior'] + machine['signals']}:
        store.commit_page(account, {}, [event(m, machine) for m in machine['prior'] if m['account'] == account])
    accounts = [x['id'] for x in machine['accounts']]
    for _ in range(5):  # the earlier messages, reviewed by an earlier review (Store.begin_analysis and finish_analysis)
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
                              work=todo['area'] == 'work', personal=todo['area'] == 'personal')
        cards[todo['key']] = saved['id']
        if todo.get('waiting_on'):  # as a review says it: on the to-do that is already there
            store.suggest('eval:' + todo['key'], todo['title'], todo['body'], [ids[k] for k in todo['evidence']], 'digest', '08:30', card_id=saved['id'],
                          work=todo['area'] == 'work', personal=todo['area'] == 'personal', waiting_on=todo['waiting_on'])
        if todo['status'] == 'snoozed':  # as the owner left it, through the Store's own decision path
            store.decide(saved['id'], 'snooze', '', 'eval-snooze-' + todo['key'], 'dashboard', snoozed_until=later)
        elif todo['status'] == 'done':
            store.decide(saved['id'], 'complete', '', 'eval-done-' + todo['key'], 'dashboard')
    for account in {m['account'] for m in machine['signals']}:
        store.commit_page(account, {}, [event(m, machine) for m in machine['signals'] if m['account'] == account])
    with store.connect() as db:
        ids = {r['source_id'].split('-', 1)[1]: r['id'] for r in db.execute('SELECT id,source_id FROM events')}
    return app, ids, cards


class Log:
    """Every action an arm's review called, with what it returned (or the refusal)."""

    def __init__(self, app):
        self.calls, original = [], app.action

        def action(name, args, owner_dashboard=False):
            try:
                result = original(name, args, owner_dashboard)
            except ValueError as error:
                self.calls.append((name, dict(args), None, str(error)))
                raise
            self.calls.append((name, dict(args), result, None))
            return result
        app.action = action


def tool(app, name, args, session, run_id):
    """One assistant_signals call as the plugin makes it: host args set by the host, never the model's."""
    from machine.runs import run_stamp
    if name not in REVIEW_TOOLS:
        raise ValueError('Not a review action')
    args = {k: v for k, v in (args or {}).items() if k not in HOST_ARGS}
    if name in ('status', 'graph'):
        args['_review_session'] = session
    if name in ('begin_analysis', 'finish_analysis'):
        args.update(_review_session=session, _review_run=run_id)
    if name in STAMPED:
        args.update(_session=session, _run=run_id)
    with run_stamp.bound(args):
        return app.action(name, args)


def agent_run(A, app, request, base, key, model, effort, spend, arm):
    """Today's review: the run's prompt, AGENTS.md and the tool, in a loop until the model stops calling it."""
    plugin = (ROOT / 'openclaw-plugin' / 'index.ts').read_text()
    start = plugin.index("description: 'Read private account-scoped signals")
    description = plugin[start + len("description: '"):plugin.index("' +", start)]
    tools = [{'type': 'function', 'name': 'assistant_signals', 'description': description,
              'parameters': {'type': 'object', 'additionalProperties': True, 'required': ['action'],
                             'properties': {'action': {'type': 'string', 'enum': list(REVIEW_TOOLS)}, 'args': {'type': 'object', 'additionalProperties': True}}}}]
    session = A.REVIEW_SESSION_PREFIX + request['job_id']
    items = [{'role': 'user', 'content': request['message']}]
    instructions = (ROOT / 'AGENTS.md').read_text()
    for _ in range(AGENT_CALLS):
        reply = post(base, key, {'model': model, 'instructions': instructions, 'input': items, 'tools': tools, 'reasoning': {'effort': effort},
                                 'store': False, 'include': ['reasoning.encrypted_content'], 'max_output_tokens': 16000})
        spend.add(arm, reply.get('usage') or {})
        calls = [o for o in reply.get('output', []) if o.get('type') == 'function_call']
        items += [o for o in reply.get('output', []) if o.get('type') in ('reasoning', 'function_call', 'message')]
        if not calls:
            return
        for c in calls:
            try:
                given = json.loads(c.get('arguments') or '{}')
                result = tool(app, given.get('action'), given.get('args') if isinstance(given.get('args'), dict) else
                              {k: v for k, v in given.items() if k != 'action'}, session, request['job_id'])
                out = json.dumps(result, default=str)
            except (ValueError, KeyError, TypeError) as error:
                out = json.dumps({'error': str(error)[:500]})
            items.append({'type': 'function_call_output', 'call_id': c['call_id'], 'output': out})


def cache_key(cache, round_id, machine, arm, model):
    """The batched calls' prompt_cache_key: none (as before), a new one per call ("fresh": the sign-in service's turns
    before stable keys), or one per arm and Machine for the round ("stable": model_direct.cache_key, as a Machine sends
    it; the round's id keeps an earlier round's cache out)."""
    if cache == 'fresh':
        return str(uuid.uuid4())
    if cache == 'stable':
        from machine.models import direct as model_direct
        return model_direct.cache_key(f'eval-{round_id}-{machine["machine"]}-{arm}', 'batch_review', model)
    return None


def loose_plans():
    """The first of two steps in evals/chat-plans: the review only names the chats that may hold a plan."""
    spec = importlib.util.spec_from_file_location('chat_plans_eval', HERE.parent / 'chat-plans' / 'run.py')
    chats = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(chats)
    return chats.LOOSE


def run_arm(A, machine, arm, base, key, model, effort, spend, cache='none', round_id=''):
    """One arm on one Machine (its clock set to the Machine's now by the caller): what it did, and how long it took."""
    with tempfile.TemporaryDirectory() as folder:
        app, ids, cards = seed(A, machine, folder, batch=arm != 'agent', owner_md=arm == 'owner')
        app.config['chat_plans'] = arm == 'plans'
        if arm == 'loose':
            app.batch_plans = lambda model=None: loose_plans()
        log = Log(app)
        started = time.time()
        if arm == 'agent':
            got = []
            app.review_step(lambda request: (got.append(dict(request)), {'status': 'admitted'})[1])
            if got:
                agent_run(A, app, got[0], base, key, model, effort, spend, arm)
            app.review_step(lambda request: {'status': 'ok'})
        else:
            def turn(prompt):
                body = {'model': model, 'input': prompt, 'reasoning': {'effort': effort}, 'max_output_tokens': 24000}
                given = cache_key(cache, round_id, machine, arm, model)
                if given:
                    body['prompt_cache_key'] = given
                reply = post(base, key, body)
                spend.add(arm, reply.get('usage') or {})
                return text_of(reply)
            app.batch_turn = turn

            def small(prompt):  # its check of the new to-dos (machine/app/settled.py)
                reply = post(base, key, {'model': SETTLED_MODEL, 'input': prompt, 'reasoning': {'effort': 'none'}, 'max_output_tokens': 400})
                spend.add('settled', reply.get('usage') or {})
                return text_of(reply)
            app.settled_turn = small
            app.review_step(lambda request: {'status': 'error', 'error': 'runtime_error'})
        seconds = time.time() - started
        with app.store.connect() as db:
            left = db.execute('SELECT count(*) FROM events WHERE analyzed_version<version').fetchone()[0]
            rows = {r['id']: dict(r) for r in db.execute('SELECT * FROM suggestions')}
        return {'calls': log.calls, 'ids': ids, 'cards': cards, 'seconds': seconds, 'left': left, 'rows': rows}


def outcomes(machine, got):
    """Per item: (what the arm did, its card text, its card's Work or Personal, the promise directions it recorded)."""
    ids, cards = got['ids'], got['cards']
    seeded = {v: k for k, v in cards.items()}
    out = {}
    for item in machine['items']:
        mine = {ids[k] for k in item['signals']}
        did, card, text, personal, promises = 'none', None, None, None, set()
        for name, args, result, refused in got['calls']:
            if refused is not None:
                continue
            evidence = {int(i) for i in args.get('event_ids') or [] if str(i).isdigit()}
            if name == 'looks_handled' and (args.get('suggestion_id') in seeded and (seeded[args['suggestion_id']] == item.get('card') or evidence & mine)):
                did, card = 'handled', seeded[args['suggestion_id']]
            elif name == 'suggest' and evidence & mine and isinstance(result, dict) and result.get('id') and did != 'handled':
                card = seeded.get(result['id'])
                did = ('wait' if args.get('waiting_on') else 'update') if card else 'todo'
                text = f"{args.get('title', '')}\n{args.get('body', '')}"
                row = got['rows'].get(result['id']) or {}
                personal = bool(row.get('personal')) if 'personal' in row else args.get('personal') is True
            elif name == 'promise' and str(args.get('event_id')) in {str(i) for i in mine}:
                promises.add(args.get('direction'))
        out[item['id']] = {'did': did, 'card': card, 'text': text, 'personal': personal, 'promises': promises}
    return out


def grade(machine, got):
    """(right outcomes, items, right area, to-dos made, right promises, promise items, wrong)"""
    seen = outcomes(machine, got)
    right = area = made = promised = promise_items = 0
    wrong = []
    for item in machine['items']:
        s = seen[item['id']]
        ok = s['did'] == item['outcome'] and (item['outcome'] in ('todo', 'none') or s['card'] == item.get('card'))
        right += ok
        if not ok:
            wrong.append(f"{machine['machine']}/{item['id']} want {item['outcome']} got {s['did']}")
        if s['did'] in ('todo', 'update', 'wait') and s['personal'] is not None:
            made += 1
            area += s['personal'] == (item['area'] == 'personal')
        want = DIRECTIONS.get(item.get('promise'))
        if want:
            promise_items += 1
            promised += want in s['promises']
        elif s['promises']:
            wrong.append(f"{machine['machine']}/{item['id']} promise not wanted")
    return right, len(machine['items']), area, made, promised, promise_items, wrong


JUDGE = '''You rate to-dos an assistant made from someone's messages. For each item: the messages, what a good to-do would say
(expected), and the to-do the assistant made (or none). Rate how useful the made to-do is to its owner, 0 to 5: 5 says
exactly what to do next with the key detail (who, amount, date); 3 is right but vague or missing a key detail; 1 is about
the wrong thing or misleading; 0 is no to-do where one was needed. Answer with JSON only: {"I1": n, ...}.

'''


def judge(machine, got, base, key, model, spend):
    """{item id: 0..5} for the items that want a to-do, blind to the arm."""
    seen = outcomes(machine, got)
    signals = {s['key']: s for s in machine['signals']}
    wanted = [i for i in machine['items'] if i['outcome'] in ('todo', 'update') and i.get('useful')]
    if not wanted:
        return {}
    page = [{'item': i['id'], 'messages': [{'from': signals[k]['from'], 'subject': signals[k].get('subject'), 'body': signals[k]['body'][:1500]} for k in i['signals']],
             'expected': i['useful'], 'made': seen[i['id']]['text'] if seen[i['id']]['did'] in ('todo', 'update', 'wait') else None} for i in wanted]
    reply = post(base, key, {'model': model, 'input': JUDGE + json.dumps(page, ensure_ascii=False), 'reasoning': {'effort': 'low'}, 'max_output_tokens': 4000})
    spend.add('judge', reply.get('usage') or {})
    text = text_of(reply)
    scores = json.loads(text[text.find('{'):text.rfind('}') + 1])
    return {i['id']: float(scores.get(i['id'], 0)) for i in wanted}


def main():
    p = argparse.ArgumentParser()
    p.add_argument('--model', required=True)
    p.add_argument('--judge')
    p.add_argument('--effort', default='low')
    p.add_argument('--cap', type=int, default=1_000_000)
    p.add_argument('--machines', default='')
    p.add_argument('--out', default='')
    p.add_argument('--arms', default='agent,batched,control', help='which arms run, comma separated (a rerun of one arm); owner: batched with a USER.md (user_md); plans: batched with chat_plans on; loose: with its looser first step (evals/chat-plans)')
    p.add_argument('--cache-key', default='none', choices=('none', 'fresh', 'stable'),
                   help="the batched calls' prompt_cache_key: none, a new one per call, or one per arm and Machine")
    a = p.parse_args()
    folder = HERE / 'held-out'
    if not frozen_ok(folder):
        sys.exit('held-out set differs from FROZEN')
    base, key = os.environ['OPENAI_BASE_URL'].rstrip('/'), os.environ['OPENAI_API_KEY']
    A = load_app()
    from seams import patch_everywhere
    machines =[json.loads(f.read_text()) for f in sorted(folder.glob('*.json'))]
    if a.machines:
        machines = [m for m in machines if m['machine'] in a.machines.split(',')]
    random.Random(7).shuffle(machines)
    spend = Spend(a.cap)
    round_id = uuid.uuid4().hex[:8]
    arms = tuple(x for x in ('agent', 'batched', 'control', 'plans', 'loose', 'owner') if x in a.arms.split(','))
    results = {arm: [] for arm in arms}
    per_machine = []
    for machine in machines:
        if per_machine and spend.total() + max(per_machine) > a.cap:
            print(f"cap: stopped before {machine['machine']} at {spend.total()} tokens")
            break
        before = spend.total()
        clock = dt.datetime.fromisoformat(machine['now']).astimezone(dt.timezone.utc).isoformat()
        with patch_everywhere(A, 'now', return_value=clock), concurrent.futures.ThreadPoolExecutor(3) as pool:
            jobs = {arm: pool.submit(run_arm, A, machine, arm, base, key, a.model, a.effort, spend, a.cache_key, round_id) for arm in arms}
            got = {arm: job.result() for arm, job in jobs.items()}
        for arm in arms:
            scores = judge(machine, got[arm], base, key, a.judge or a.model, spend)
            results[arm].append((machine, got[arm], grade(machine, got[arm]), scores))
        per_machine.append(spend.total() - before)
        print(f"{machine['machine']}: {per_machine[-1]} tokens; " + '; '.join(
            f"{arm} {results[arm][-1][2][0]}/{results[arm][-1][2][1]} in {got[arm]['seconds']:.0f}s left {got[arm]['left']}" for arm in arms), flush=True)
    report = {}
    for arm in arms:
        rows = results[arm]
        n = sum(r[2][1] for r in rows)
        signals = sum(len(m['signals']) for m, *_ in rows)
        scores = [v for *_, s in rows for v in s.values()]
        use = spend.by.get(arm, {})
        report[arm] = {'agreement': sum(r[2][0] for r in rows) / max(1, n), 'items': n,
                       'area': sum(r[2][2] for r in rows) / max(1, sum(r[2][3] for r in rows)),
                       'promises': sum(r[2][4] for r in rows) / max(1, sum(r[2][5] for r in rows)),
                       'usefulness': sum(scores) / max(1, len(scores)),
                       'tokens_per_signal': (use.get('input', 0) + use.get('output', 0)) / max(1, signals),
                       'uncached_per_signal': (use.get('input', 0) - use.get('cached', 0) + use.get('output', 0)) / max(1, signals),
                       'seconds_per_signal': sum(r[1]['seconds'] for r in rows) / max(1, signals),
                       'calls': use.get('calls', 0), 'left_unreviewed': sum(r[1]['left'] for r in rows),
                       'wrong': [w for r in rows for w in r[2][6]]}
    report['spend'] = {'total': spend.total(), 'by': spend.by}
    for arm in arms:
        r = report[arm]
        print(f"{arm:8} agreement {r['agreement']:.2f} of {r['items']}  area {r['area']:.2f}  promises {r['promises']:.2f}  useful {r['usefulness']:.2f}  "
              f"tokens/signal {r['tokens_per_signal']:.0f} (uncached {r['uncached_per_signal']:.0f})  s/signal {r['seconds_per_signal']:.1f}  calls {r['calls']}  left {r['left_unreviewed']}")
    print('total tokens', spend.total())
    if a.out:
        Path(a.out).write_text(json.dumps(report, indent=1, default=list))


if __name__ == '__main__':
    with contextlib.suppress(KeyboardInterrupt):
        main()
