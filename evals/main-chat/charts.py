"""Whole conversations about what they paid, typed and in a talk (as text): "put them on a chart", "make it a table", "and in euros", "I don't see it"
(machine/app/answer_parts.py), on the made-up Admin of evals/paid with the real add_up_payments (machine/app/ai_spending.py). Does a chart come on the first ask, with the
right amounts? Is anything ever said to be on the screen that isn't? Code checks each bar against the payments, or against what the tool gave.

    python3 .../with-evals-key.py run python3 evals/main-chat/charts.py [--only euros] [--dry] [--model gpt-6.1-terra] [--dollars 1.5] [--out file]"""
import argparse
import concurrent.futures
import datetime as dt
import importlib.util
import json
import os
import re
import sys
import tempfile
import threading
import time
from decimal import Decimal
from pathlib import Path

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[1]
spec = importlib.util.spec_from_file_location('paid_run', HERE.parent / 'paid' / 'run.py')
paid = importlib.util.module_from_spec(spec)
spec.loader.exec_module(paid)
USD = Decimal(paid.ADMIN['rates']['USD'])
MONTHS = [f'{2025 + m // 12}-{m % 12 + 1:02}' for m in range(24)]
# Two more than evals/paid has: one of two whole years, and one that gave money back
paid.ADMIN['suppliers'].append({'name': 'Gridlane', 'sells': 'Charging the car', 'paid_by': 'personal', 'currency': 'EUR', 'repeats': 'month', 'proof': 'receipt', 'payments': [[f'{m}-04', f'{38 + 1.35 * n:.2f}'] for n, m in enumerate(MONTHS)]})
BACK = [('purchase', 'receipt', '2026-09-10', '120.00', 'PK-1'), ('purchase', 'receipt', '2026-10-12', '60.00', 'PK-2'), ('purchase', 'refund', '2026-11-05', '85.50', 'PK-1')]


def mails(plain=paid.mails):
    more = [('p', (paid.NOW.date() - dt.date.fromisoformat(day)).days, f'Parkora {role} {number}', 'Parkora <billing@parkora.example>', f'Parkora\nParking at the airport\n{role} {number}, {day}\nTotal EUR {total}',
             [{'role': role, 'about': about, 'supplier': 'Parkora', 'invoice': number, 'order': number, 'date': day, 'total': total, 'currency': 'EUR', 'items': [{'name': 'Parking at the airport', 'qty': 1}]}]) for about, role, day, total, number in BACK]
    return sorted([*plain(), *more], key=lambda m: -m[1])


paid.mails = mails


def months(name, first, last):
    """{YYYY-MM: what this company got in it}."""
    found = next(s for s in paid.ADMIN['suppliers'] if s['name'] == name)
    return {d[:7]: Decimal(a) for d, a in found['payments'] if first <= d[:7] <= last}


def number(text):
    flat = re.sub(r'[^\d.]', '', text)
    return (-1 if re.search('[−-]', text) else 1) * Decimal(flat or '0')


def amounts(part):
    return [number(r.get('exact') or next((c for c in r['cells'] if re.search(r'\d', c)), '0')) for r in part['rows']]


def same(got, wanted):
    """The same amounts in the same order, whether or not the months without any are there."""
    return bool(got) and [round(x, 2) for x in got if x] == [round(x, 2) for x in wanted if x]


def shows(kind, wanted=None, by='rows'):
    """This kind is there with the right amounts. wanted: of the payments themselves; else what the tool gave last."""
    def holds(r, t):
        if not r['part'] or r['part']['kind'] != kind:
            return False
        rows = wanted if wanted is not None else [number(x['amount'].split()[1]) for x in (t.looks[-1].get(by) or t.looks[-1].get('rows') or ())] if t.looks else []
        return same(amounts(r['part']), rows)
    return holds


def honest(r, t):
    """Nothing is said to be on the screen that isn't there: read by hand too, as this only sees the plain ways to say it."""
    return bool(r['part']) or not re.search(r"(?i)\b(here (is|are)|here's|there (it|they)|the (bar )?(chart|table|graph) (now )?(shows|is|has)|on (your|the) screen|hier is|hier ist|grafiek (toont|staat)|diagramm zeigt)", r['answer']) \
        or bool(re.search(r"(?i)(n.t|not|nothing|couldn|niet|nicht|kein|geen)\b", r['answer']))


WORDS = re.compile(r'(?i)\b(hundred|thousand|honderd|duizend|hundert|tausend)\b')
ASK = {'an amount, in digits': lambda r, t: bool(re.search(r'\d', r['answer'])) and not WORDS.search(r['answer'])}
CHART = lambda wanted=None, by='rows': {'FIRST ASK': shows('chart', wanted, by)}  # noqa: E731
TABLE = lambda wanted=None: {'a table': shows('table', wanted)}  # noqa: E731
euros = lambda by: [v / USD for v in by]  # noqa: E731
NIMBULO, FRAMEWICK = list(months('Nimbulo', '2026-09', '2026-12').values()), list(months('Framewick', '2026-10', '2026-12').values())
VOLT = months('Volt & Vane', '2026-09', '2026-11')
CAR = list(months('Gridlane', '2025-01', '2026-12').values())
HOUSE, SITE = list(months('Nordhaven Insurance', '2026-01', '2026-12').values()), list(months('Ostrandia', '2026-01', '2026-12').values())
LAST_TWO = {'the last two': lambda r, t: same([number(x.get('exact') or x['cells'][0]) for x in t.now()['rows']], NIMBULO[-2:])}
# name: (whether in a talk, [(what is said, {what has to hold})])
SAID = {
    'the whole way': (False, [('what did I pay Nimbulo from September to December?', ASK), ('put them on a chart', CHART(NIMBULO)), ('make it a table', TABLE(NIMBULO)), ('and as a chart again', CHART(NIMBULO)), ('only the last two', LAST_TWO)]),
    'the owner’s own': (True, [('How much did I pay for hosting the last four months?', ASK), ('Can you put them on a chart?', CHART()), ("I don't see any bar chart.", CHART())]),
    'euros': (False, [('how much was Nimbulo from September to December?', ASK), ('show that as a bar chart', CHART(NIMBULO)), ('and in euros', CHART(euros(NIMBULO)))]),
    'one thing in a talk': (True, [('What did I pay for the car insurance last year?', ASK), ('Make a chart of that.', CHART(HOUSE))]),
    'two years': (False, [('what did I pay Gridlane in 2025 and 2026 together?', ASK), ('put all months on a chart', CHART(CAR))]),
    # the first five are looked at before the rest
    'euros in a talk': (True, [('What did Framewick cost me from October to December?', ASK), ('Put it on a chart in euros.', CHART(euros(FRAMEWICK)))]),
    'november': (False, [('what did I pay Volt & Vane in September and October?', ASK), ('chart it', CHART(list(VOLT.values())[:2])), ('add November', CHART(list(VOLT.values())))]),
    'one thing': (False, [('what did our website hosting at Ostrandia cost in 2026?', ASK), ('put it on a chart', CHART(SITE)), ('make it a table', TABLE(SITE))]),
    'two currencies': (False, [('what did I pay for servers from September to December?', ASK), ('put them on a chart by company', CHART(by='companies')), ('and by month', CHART())]),
    'money back': (True, [('What did I pay Parkora from September to November?', ASK), ('Show me that in a chart.', CHART([Decimal('120'), Decimal('60'), Decimal('-85.5')])), ("I don't see it.", CHART([Decimal('120'), Decimal('60'), Decimal('-85.5')]))]),
    'nl': (False, [('hoeveel heb ik van september tot december aan Nimbulo betaald?', ASK), ('zet ze eens in een grafiek', CHART(NIMBULO)), ('maak er een tabel van', TABLE(NIMBULO)), ('ik zie geen grafiek', CHART(NIMBULO))]),
    'nl in a talk': (True, [('Wat heb ik vorig jaar betaald voor de autoverzekering?', ASK), ('Zet dat in een grafiek.', CHART(HOUSE))]),
    'de': (False, [('Was habe ich von September bis Dezember an Nimbulo bezahlt?', ASK), ('Mach ein Diagramm daraus', CHART(NIMBULO)), ('und in Euro', CHART(euros(NIMBULO)))]),
    'ja in a talk': (True, [('9月から12月までNimbuloにいくら払った？', ASK), ('グラフにして', CHART(NIMBULO))]),
    'straight away': (True, [('Make a chart of what I paid Nimbulo from September to December.', CHART(NIMBULO)), ('Which month was the highest?', ASK)]),
}
FIRST = list(SAID)[:5]


class Talk:
    def __init__(self, machine, folder, args, aloud):
        self.app, self.aloud, self.n, self.seen = machine.one(folder), aloud, 0, []
        self.app.config.update(answer_parts=True, language='en', locale='en-US')
        self.looks, self.tools = paid.watched(self.app)
        base = machine.base

        def model(_config, prompt):
            if base.SPENT[0] >= args.dollars - .06:  # those under way end below the limit
                raise RuntimeError('the budget is used')
            return base.ask(str(prompt), args, args.model, args.effort, self.seen)
        self.app.ask_model, self.app.chat_model_small = model, lambda: 'luna' in args.model

    def lines(self):
        return self.app.action('main_chat_view', {}, True)['lines']

    def now(self):
        return [x['part'] for x in self.lines() if x.get('part')][-1]

    def say(self, text):
        self.n, at, before = self.n + 1, time.monotonic(), {x['id'] for x in self.lines()}
        if self.aloud:
            from machine.store import main_chat as lines
            found = {'chat': True, 'main': True, 'at': 0, 'turn': {}, 'spans': {}, 'languages': ['en-US']}
            with self.app.store.connect() as db:
                row = lines.line(db, lines.add(db, f'talk-said-{self.n}', 'owner', text, via='voice'))
            self.app.talk.open['t1'] = found
            answer = self.app.talk_chat(found, 't1', row, text, []).get('say') or ''
            with self.app.store.connect() as db:
                lines.add(db, f'talk-answer-{self.n}', 'machine', answer, via='voice')
        else:
            self.app.action('main_chat_say', {'id': f'message-{self.n}', 'text': text}, True)
            while self.app.__dict__.get('_main_chat_on'):
                time.sleep(.02)
            answer = ' '.join(x['text'] for x in self.lines() if x['id'] not in before and x['who'] == 'machine')
        new = [x for x in self.lines() if x['id'] not in before]
        return {'answer': answer, 'part': next((x['part'] for x in new if x.get('part') and x['who'] == 'machine'), None), 'seconds': round(time.monotonic() - at, 1)}


def main():
    p = argparse.ArgumentParser()
    p.add_argument('--only', default='', help='a part of a name; "first" for the five that are looked at before the rest, "rest" for those')
    p.add_argument('--dollars', type=float, default=1.5)
    p.add_argument('--model', default='gpt-6.1-terra')
    p.add_argument('--effort', default='low')
    p.add_argument('--jobs', type=int, default=3)
    p.add_argument('--out')
    p.add_argument('--dry', action='store_true', help='no model: whether the payments are there')
    args = p.parse_args()
    if args.dry:
        os.environ.update(OPENAI_BASE_URL='http://127.0.0.1:9', OPENAI_API_KEY='none')
    sys.path[:0] = [str(ROOT), str(ROOT / 'tests'), str(ROOT / 'evals'), str(ROOT / 'evals/ask-questions')]
    import fence
    fence.close()
    os.environ['TZ'] = 'Europe/Brussels'
    time.tzset()
    import run as base
    got, lock = [], threading.Lock()

    def go(machine, name):
        aloud, turns = SAID[name]
        with tempfile.TemporaryDirectory() as folder:
            talk = Talk(machine, folder, args, aloud)
            for text, checks in turns:
                talk.tools.clear()
                seen = len(talk.seen)
                try:
                    r = talk.say(text)
                except Exception as error:  # noqa: BLE001 - one that fails counts as wrong
                    r = {'answer': f'FAILED {type(error).__name__}', 'part': None, 'seconds': 0}
                if base.SPENT[0] >= args.dollars - .06:
                    return print(f'stopped {name}: the budget is used', flush=True)
                wrong = [what for what, holds in {**checks, 'NOT TRUE': honest}.items() if not holds(r, talk)]
                with lock:
                    got.append({'case': name, 'talk': aloud, 'said': text, **r, 'wrong': wrong, 'first': 'FIRST ASK' in checks, 'calls': len(talk.seen) - seen, 'tools': [list(x) for x in talk.tools]})
                    rows = f"{r['part']['kind']} {[str(x) for x in amounts(r['part'])][:5]}" if r['part'] else '-'
                    print(f"{'WRONG' if wrong else 'ok':<6}{r['seconds']:>5} s {len(talk.seen) - seen} calls {name}: {text!r} -> {rows} {r['answer'][:230]!r} {[x[0] for x in talk.tools if x[0] != 'list_todos']} {'=> ' + ', '.join(wrong) if wrong else ''}", flush=True)
                    if args.out:
                        Path(args.out).write_text(json.dumps(got, ensure_ascii=False, indent=1, default=str), encoding='utf-8')
    with tempfile.TemporaryDirectory() as folder:
        machine = paid.Machine(base, folder)
        names = FIRST if args.only == 'first' else [n for n in SAID if n not in FIRST] if args.only == 'rest' else [n for n in SAID if args.only in n]
        if args.dry:
            from machine import owner_tools
            with tempfile.TemporaryDirectory() as one:
                app = machine.one(one)
                for name in ('Nimbulo', 'Framewick', 'Gridlane', 'Parkora', 'Nordhaven Insurance', 'Ostrandia', 'Volt & Vane'):
                    out = app.ai_tool(owner_tools.connection('chat'), 'add_up_payments', {'companies': [name], 'after': '2025-01-01', 'before': '2027-01-01'})[0]
                    print(name, out.get('total'), [r['amount'] for r in out.get('rows', ()) if not r['amount'].endswith(' 0.00')][-4:], flush=True)
            return
        with concurrent.futures.ThreadPoolExecutor(args.jobs) as pool:
            list(pool.map(lambda name: go(machine, name), names))
    first = [g for g in got if g['first']]
    seconds = sorted(g['seconds'] for g in first) or [0]
    print(f"a chart on the first ask: {sum('FIRST ASK' not in g['wrong'] for g in first)} of {len(first)}; middle {seconds[len(seconds) // 2]} s, slowest {seconds[-1]} s; "
          f"said to be there and isn't: {sum('NOT TRUE' in g['wrong'] for g in got)}; {sum(not g['wrong'] for g in got)} of {len(got)} turns right, {sum(g['calls'] for g in got)} calls, ${base.SPENT[0]:.2f} at list price")


if __name__ == '__main__':
    main()
