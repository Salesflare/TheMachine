"""Recurring work to take over (machine/routines/takeover.py), on made-up Machines with a real model and the app's own code.

    python3 ~/.local/share/agent-rules/kit/with-evals-key.py run python3 evals/proactive/takeover/run.py kinds [--only NAME ...] [--spend 0.30]

kinds: sorts every counted time, then says per Machine how well the times of one work landed in one kind (found), how much of that kind is really
that work (pure), and which works `enough` would bring up against which it should. --free counts tokens and asks nothing.
today: the same for what runs without this, no model.
The app runs behind evals/fence.py: it can reach the test key's address and nothing else. Nothing is sent, and everything is made up."""
import argparse
import collections
import datetime as dt
import json
import os
import sys
import tempfile
import time
import urllib.error
import urllib.request
from pathlib import Path

HERE = Path(__file__).resolve().parent
ROOT = HERE.parent.parent.parent
sys.path[:0] = [str(ROOT), str(ROOT / 'evals'), str(HERE)]
import fence  # noqa: E402
fence.close()
import cases  # noqa: E402
import timeutil  # noqa: E402

NOW = dt.datetime(2026, 12, 21, 18, tzinfo=dt.timezone.utc)
SMALL, MAIN = 'gpt-6-luna', 'gpt-6-terra'
PRICE = {SMALL: (0.10, 0.50), MAIN: (1.00, 5.00)}  # dollars per million tokens, in and out, list price
ACCOUNTS = [{'id': 'w', 'service': 'gmail', 'boundary': 'work:harbor', 'scope': 'work', 'email': cases.OWNER[1]},
            {'id': 'home', 'service': 'gmail', 'boundary': 'personal', 'scope': 'personal', 'email': cases.HOME}]


class Asked:
    """Calls with the test key, and what they cost; stops before it would pass the most it may spend."""

    def __init__(self, most, free=False):
        self.most, self.free, self.cost, self.calls, self.tokens, self.seconds = most, free, 0.0, 0, collections.Counter(), 0.0

    def __call__(self, text, model=SMALL, effort='low', used=None):
        price = PRICE[model]
        if self.cost + (len(text) / 3.5 * price[0] + 3000 * price[1]) / 1e6 > self.most:
            raise SystemExit(f'stopped: the next call could pass ${self.most}')
        self.calls += 1
        if self.free:
            self.tokens[model, 'in'] += len(text) // 4
            return '{"things": [], "same": []}'
        body = {'model': model, 'input': text, 'reasoning': {'effort': effort}, 'max_output_tokens': 12000}
        began = time.monotonic()
        for attempt in range(6):
            try:
                request = urllib.request.Request(os.environ['OPENAI_BASE_URL'] + '/responses', json.dumps(body).encode(),
                                                 {'Authorization': os.environ['OPENAI_API_KEY'], 'Content-Type': 'application/json'})
                with urllib.request.urlopen(request, timeout=240) as r:
                    reply = json.load(r)
                break
            except (urllib.error.URLError, OSError, ValueError):
                if attempt == 5:
                    raise
                time.sleep(2 ** attempt)
        self.seconds += time.monotonic() - began
        said = reply.get('usage') or {}
        tokens = said.get('input_tokens', 0), said.get('output_tokens', 0)
        self.tokens[model, 'in'] += tokens[0]
        self.tokens[model, 'out'] += tokens[1]
        self.cost += sum(t * p for t, p in zip(tokens, price)) / 1e6
        if used is not None:
            used.append({'model': model, 'input': tokens[0], 'output': tokens[1]})
        return ''.join(c.get('text', '') for o in reply.get('output', []) for c in o.get('content') or [])


def at(m):
    return (NOW - dt.timedelta(days=m['day'])).replace(hour=m['hour'], minute=m['minute'])


class Machine:
    """One made-up Machine in a store of its own, its mail as it would be stored, its times counted."""

    def __init__(self, case, folder, asked):
        import machine.main as main
        from machine import apart
        from machine.routines import drains
        apart.readable = lambda store: None  # the reading stays in this process: the fence lets no program start
        self.case, self.asked, self.ids = case, asked, {}
        self.store = main.Store(Path(folder) / f"{case['name']}.sqlite")
        self.store.accounts = ACCOUNTS
        self.app = object.__new__(main.App)
        self.app.store, self.app.fleet = self.store, None
        self.app.config = {'takeover': True, 'findings': True, 'accounts': ACCOUNTS, 'owner_name': cases.OWNER[0], 'timezone': 'UTC'}
        self.app.takeover_model = lambda text, used: asked(text, used=used)
        self.app.background_pause = lambda **_: None
        timeutil.pin(NOW)
        pages, source = collections.defaultdict(list), {}
        for m in sorted(case['messages'], key=at):
            mine, them = f'{cases.OWNER[0]} <{cases.OWNER[1]}>', f"{m['who'][0]} <{m['who'][1]}>"
            meta = {'from': mine if m['out'] else them, 'to': them if m['out'] else mine, 'thread_id': m['thread'], 'labels': ['SENT' if m['out'] else 'INBOX'], 'message-id': f"<{m['id']}@x>"}
            source[f"{case['name']}-{m['id']}"] = m
            pages[m['account']].append({'account_id': m['account'], 'source_id': f"{case['name']}-{m['id']}", 'kind': 'gmail.message', 'deleted': False,
                                        'occurred_at': at(m).isoformat(), 'title': m['subject'], 'body': m['text'], 'metadata': meta})
        for account, page in pages.items():
            self.store.commit_page(account, {}, page, history=True)
        with self.store.connect() as db:
            self.ids = {r['id']: source[r['source_id']] for r in db.execute('SELECT id,source_id FROM events')}
        assert len(self.ids) == len(case['messages']), 'every message is in'
        while drains.step(self.store, self.app.config, NOW.replace(tzinfo=None, hour=10), ()) is not None:
            pass

    def group(self):
        from machine.store import findings
        findings.left = lambda db, config: 1.0  # the run's own limit holds here (Asked)
        findings.spend = lambda *_: 0.0
        for _ in range(20):
            if not self.app.takeover_group():
                break


def kinds(machine):
    """[{'work', 'times', 'found', 'pure', 'label', 'offer', 'offered'}] and how many other kinds would be brought up."""
    from machine.routines import takeover
    with machine.store.connect() as db:
        of = {r['ref']: r['kind_id'] for r in db.execute('SELECT ref,kind_id FROM work_kind_items')}
        shown = {k['id']: k for k in takeover.counted(db, NOW, dt.timezone.utc)}
    truth = {f'e:{i}': m['work'] for i, m in machine.ids.items() if m['out'] and f'e:{i}' in of}
    out, best = [], set()
    for work in machine.case['work']:
        refs = [r for r, w in truth.items() if w == work['key']]
        kind, n = next(iter(collections.Counter(of[r] for r in refs if of[r] != takeover.NONE).most_common(1)), (None, 0))
        best.add(kind)
        inside = [r for r, k in of.items() if k == kind]
        out.append({'work': work['key'], 'times': len(refs), 'found': n / len(refs) if refs else 0, 'pure': n / len(inside) if inside else 0,
                    'label': shown.get(kind, {}).get('label'), 'offer': work['offer'], 'offered': bool(shown.get(kind, {}).get('enough'))})
    return out, [k['label'] for i, k in shown.items() if k['enough'] and i not in best]


def today(machine):
    """The same table for what runs without kinds: each exact person or subject by itself (drains.report), no model."""
    from machine.routines import drains
    with machine.store.connect() as db:
        key = {r['ref']: r['key'] for r in db.execute('SELECT ref,key FROM time_drain_times')}
        groups = collections.defaultdict(list)
        for r in db.execute('SELECT key,kind,at FROM time_drain_times WHERE at>=?', ((NOW - dt.timedelta(days=drains.SHOWN_DAYS)).isoformat(timespec='seconds'),)):
            groups[r['key']].append(r)
    enough = {k for k, rows in groups.items() if len(rows) >= (drains.OFTEN_CHASE if rows[0]['kind'] == 'chase' else drains.OFTEN)
              and len({drains._utc(r['at']).isocalendar()[:2] for r in rows}) >= drains.WEEKS}
    out = []
    for work in machine.case['work']:
        refs = [f'e:{i}' for i, m in machine.ids.items() if m['work'] == work['key'] and f'e:{i}' in key]
        best, n = next(iter(collections.Counter(key[r] for r in refs).most_common(1)), (None, 0))
        inside = [r for r, k in key.items() if k == best]
        out.append({'work': work['key'], 'times': len(refs), 'found': n / len(refs) if refs else 0, 'pure': n / len(inside) if inside else 0, 'label': None,
                    'offer': work['offer'], 'offered': any(key[r] in enough for r in refs)})
    return out, []


def main():
    args = argparse.ArgumentParser()
    args.add_argument('what', choices=('kinds', 'today'))
    args.add_argument('--only', nargs='*')
    args.add_argument('--spend', type=float, default=0.30)
    args.add_argument('--free', action='store_true')
    args = args.parse_args()
    asked, wrong = Asked(args.spend, args.free), 0
    with tempfile.TemporaryDirectory() as folder:
        for case in cases.machines():
            if args.only and case['name'] not in args.only:
                continue
            machine = Machine(case, folder, asked)
            if args.what == 'kinds':
                machine.group()
            rows, more = (kinds if args.what == 'kinds' else today)(machine)
            for r in rows:
                wrong += r['offer'] != r['offered']
                print(f"{'ok ' if r['offer'] == r['offered'] else 'BAD'} {case['name']:<16} {r['work']:<12} times={r['times']:<3} found={r['found']:.0%} pure={r['pure']:.0%} offered={r['offered']} {r['label']!r}")
            wrong += len(more)
            if more:
                print(f"BAD {case['name']:<16} also brought up: {more}")
    print(f'wrong={wrong} calls={asked.calls} tokens={dict(asked.tokens)} seconds={asked.seconds:.0f} cost=${asked.cost:.4f}')


if __name__ == '__main__':
    main()
