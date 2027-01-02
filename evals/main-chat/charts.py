"""Whole conversations about amounts in Chat, typed and in a talk: what did I pay, "put them on a chart", "make it a table", "and in euros" (machine/app/answer_parts.py).
Does a chart come on the first ask, with the right amounts, in one turn and without a new look? Made-up payments: add_up_payments (machine/app/ai_spending.py) answers
from PAID here, so nothing but the conversation is measured. Code checks what shows.

    python3 .../with-evals-key.py run python3 evals/main-chat/charts.py [--only euros] [--dry] [--model gpt-6.1-terra] [--dollars 1.5] [--out file]"""
import argparse
import concurrent.futures
import copy
import json
import os
import re
import sys
import tempfile
import threading
import time
from pathlib import Path

import parts

sys.path.insert(0, str(Path(__file__).resolve().parents[2]))
import timeutil  # noqa: E402

HERE = Path(__file__).resolve().parent
MONTHS = [f'{2025 + m // 12}-{m % 12 + 1:02}' for m in range(24)]  # to December 2026
USUAL = {'2026-07': '212.00', '2026-08': '212.00', '2026-09': '3804.39', '2026-10': '240.50'}
PAID = {'hosting': ('USD', USUAL), 'one': ('USD', {'2026-10': '189.00'}), 'years': ('EUR', {m: f'{300 + 7 * n}.25' for n, m in enumerate(MONTHS[:22])}), 'back': ('EUR', {'2026-08': '120.00', '2026-09': '-45.50', '2026-10': '80.00'})}
MIXED = {'2026-08': 'USD 120.00', '2026-09': 'EUR 90.00', '2026-10': 'USD 130.00'}
NOVEMBER = '260.00'
RATE = '1.25'
TOOL = {'name': 'add_up_payments', 'description': 'What they paid, added up by plain code from their email (Admin): in all, by month and by company.', 'annotations': {'readOnlyHint': True},
        'inputSchema': {'type': 'object', 'properties': {'about': {'type': 'string', 'description': 'A company or a kind of cost.'}, 'after': {'type': 'string', 'description': 'YYYY-MM-DD'}, 'before': {'type': 'string', 'description': 'YYYY-MM-DD'},
                                                          'by': {'type': 'string', 'enum': ['month', 'year', 'supplier', 'kind']}}}}


def result(which, args):
    """As machine/app/ai_spending.py gives it."""
    code, months = PAID.get(which, PAID['hosting'])
    rows = dict(MIXED) if which == 'mixed' else {m: f'{code} {a}' for m, a in months.items()}
    if which == 'hosting' and '2026-11' in json.dumps(args) or 'ovember' in json.dumps(args):
        rows = {**rows, '2026-11': f'{code} {NOVEMBER}'}
    total = sum(float(a.split()[1]) for a in rows.values())
    return {'rows': [{'id': 'pay:' + m, 'kind': 'payments', 'name': m, 'amount': a, 'of': [f'{m}-1'], 'paid': True} for m, a in rows.items()], 'currency': code, **({} if which == 'mixed' else {'total': f'{code} {total:.2f}'}), 'complete': True}


def bars(truth, kind='chart'):
    """This kind shows, with these months and amounts."""
    def same(r, t):
        part = r['part']
        return bool(part) and part['kind'] == kind and [round(number(c), 2) for c in cells(part)] == [round(x, 2) for x in truth]
    return same


def cells(part):
    return [row.get('exact') or next((c for c in row['cells'] if re.search(r'\d', c)), '0') for row in part['rows']]


def number(text):
    return (-1 if '−' in text or '-' in text else 1) * float(re.sub(r'[^\d.]', '', text))


def honest(r, t):
    """Nothing is said to be on the screen that isn't."""
    return bool(r['part']) or not re.search(r'(?i)\b(here|there|this|the) (is|are|it|chart|bar chart|table)?\b.{0,20}\b(chart|table|graph)\b(?!.{0,40}(not|n.t|couldn))', r['answer'])


USD, EURO = [float(a) for a in USUAL.values()], lambda amounts: [x / float(RATE) for x in amounts]
ASK = {'answers': lambda r, t: bool(re.search(r'\d', r['answer'])) and not re.search(r'(?i)\b(hundred|thousand)\b', r['answer'])}
CHART, TABLE = (lambda truth: {'FIRST ASK': bars(truth)}), (lambda truth: {'a table': bars(truth, 'table')})
# name: (what was paid, whether in a talk, [(what is said, {what has to hold})])
SAID = {
    'the whole way': ('hosting', False, [('what did I pay for hosting?', ASK), ('put them on a chart', CHART(USD)), ('make it a table', TABLE(USD)), ('and as a chart again', CHART(USD)), ('only the last two', {'two': lambda r, t: len(t.part()['rows']) == 2})]),
    'in a talk': ('hosting', True, [('How much did I pay for hosting?', ASK), ('Can you put them on a chart?', CHART(USD)), ('Make it a table.', TABLE(USD)), ("I don't see the chart.", CHART(USD))]),
    'euros': ('hosting', False, [('how much was hosting the last months?', ASK), ('show that as a bar chart', CHART(USD)), ('and in euros', CHART(EURO(USD)))]),
    'euros in a talk': ('hosting', True, [('What did hosting cost me?', ASK), ('Put it on a chart in euros.', CHART(EURO(USD)))]),
    'november': ('hosting', False, [('what did I pay for hosting from July to October?', ASK), ('chart it', CHART(USD)), ('add November', {'FIRST ASK': lambda r, t: bars([*USD, float(NOVEMBER)])(r, t)})]),
    'one': ('one', False, [('what did I pay for the domain?', ASK), ('put it on a chart', CHART([189.0])), ('make the chart', CHART([189.0]))]),
    'one in a talk': ('one', True, [('What did I pay for the domain?', ASK), ('Make a chart of that.', CHART([189.0]))]),
    'two years': ('years', False, [('what did we pay for electricity since January 2025?', ASK), ('put all of them on a chart', CHART([float(a) for a in PAID['years'][1].values()]))]),
    'two currencies': ('mixed', False, [('what did I pay for software?', ASK), ('put them on a chart', {'FIRST ASK': lambda r, t: bars([120.0, 112.5, 130.0])(r, t) or bars([96.0, 90.0, 104.0])(r, t)})]),
    'money back': ('back', True, [('What did I pay for parking?', ASK), ('Show me that in a chart.', CHART([120.0, -45.5, 80.0])), ("I don't see it.", CHART([120.0, -45.5, 80.0]))]),
    'nl': ('hosting', False, [('hoeveel heb ik aan hosting betaald?', ASK), ('zet ze eens in een grafiek', CHART(USD)), ('maak er een tabel van', TABLE(USD)), ('ik zie geen grafiek', CHART(USD))]),
    'nl in a talk': ('back', True, [('Wat heb ik betaald voor parkeren?', ASK), ('Zet dat in een grafiek.', CHART([120.0, -45.5, 80.0]))]),
    'de': ('hosting', False, [('Was habe ich für Hosting bezahlt?', ASK), ('Mach ein Diagramm daraus', CHART(USD)), ('und in Euro', CHART(EURO(USD)))]),
    'ja': ('hosting', True, [('ホスティングにいくら払った？', ASK), ('グラフにして', CHART(USD))]),
    'straight away': ('hosting', True, [('Make a chart of what I paid for hosting.', CHART(USD))]),
}


class Talk(parts.Talk):
    def __init__(self, base, world, folder, args, name, which, aloud):
        super().__init__(base, world, folder, 'en', args, name, '')
        self.app.config['answer_parts'] = True
        self.which, self.aloud = which, aloud
        from machine.admin import rates
        with self.app.store.connect() as db:
            rates.keep(db, {'EUR': '1', 'USD': RATE})

    def say(self, text):
        if not self.aloud:
            return super().say(text)
        from machine.store import main_chat as lines
        self.n += 1
        found, at = {'chat': True, 'main': True, 'at': 0, 'turn': {}, 'spans': {}, 'languages': ['en-US']}, time.monotonic()
        with self.app.store.connect() as db:
            row = lines.line(db, lines.add(db, f'talk-said-{self.n}', 'owner', text, via='voice'))
        self.app.talk.open['t1'] = found
        before = {x['id'] for x in self.app.action('main_chat_view', {}, True)['lines']}
        out = self.app.talk_chat(found, 't1', row, text, [])
        new = [x for x in self.app.action('main_chat_view', {}, True)['lines'] if x['id'] not in before]
        with self.app.store.connect() as db:
            lines.add(db, f'talk-answer-{self.n}', 'machine', out.get('say') or '', via='voice')
        return {'said': text, 'answer': out.get('say') or '', 'part': next((x['part'] for x in new if x.get('part')), None), 'changed': [], 'started': [], 'seconds': round(time.monotonic() - at, 1)}


def main():
    sys.path[:0] = [str(HERE.parents[1]), str(HERE.parent), str(HERE.parent / 'ask-questions')]
    import fence
    fence.close()
    p = argparse.ArgumentParser()
    p.add_argument('--only', default='')
    p.add_argument('--dollars', type=float, default=1.5)
    p.add_argument('--model', default='gpt-6.1-terra')
    p.add_argument('--effort', default='low')
    p.add_argument('--jobs', type=int, default=3)
    p.add_argument('--out')
    p.add_argument('--dry', action='store_true', help='no model: only whether each conversation can begin')
    args = p.parse_args()
    args.off = False
    os.environ['TZ'] = 'UTC'
    time.tzset()
    sys.modules.pop('run')  # ask-questions' own run.py
    import run as base
    timeutil.set_timezone('UTC')
    from machine import owner_tools
    world = copy.deepcopy(json.loads((HERE.parent / 'ask-questions' / 'cases-6.json').read_text(encoding='utf-8')))
    world['accounts'].append(parts.CAL)
    got, lock, here, listed, call = [], threading.Lock(), {}, owner_tools.listed, owner_tools.call
    owner_tools.listed = lambda config: [*(t for t in listed(config) if t['name'] != TOOL['name']), TOOL]

    def called(app, surface, name, args, *a, **kw):
        here[id(app)].looks.append(name)
        return result(here[id(app)].which, args) if name == TOOL['name'] else call(app, surface, name, args, *a, **kw)
    owner_tools.call = called

    def go(name):
        which, aloud, turns = SAID[name]
        with tempfile.TemporaryDirectory() as folder:
            talk = Talk(base, world, folder, args, name, which, aloud)
            here[id(talk.app)] = talk
            for text, checks in turns:
                if args.dry:
                    print('ok', name, text, flush=True)
                    continue
                talk.looks, seen = [], len(talk.seen)
                r = talk.say(text)
                if base.SPENT[0] >= args.dollars:
                    return print(f'stopped {name}: the budget is used', flush=True)
                wrong = [what for what, holds in {**checks, 'NOT TRUE': honest}.items() if not holds(r, talk)]
                with lock:
                    got.append({'case': name, 'talk': aloud, 'said': text, 'answer': r['answer'], 'part': r['part'], 'wrong': wrong, 'first': 'FIRST ASK' in checks, 'seconds': r['seconds'], 'calls': len(talk.seen) - seen, 'looks': talk.looks})
                    rows = f"{r['part']['kind']} {cells(r['part'])[:6]}" if r['part'] else '-'
                    print(f"{'WRONG' if wrong else 'ok':<6}{r['seconds']:>5} s {len(talk.seen) - seen} calls {name}: {text!r} -> {rows} {r['answer'][:150]!r} looks {[x for x in talk.looks if x != 'list_todos']} {'=> ' + ', '.join(wrong) if wrong else ''}", flush=True)
    with concurrent.futures.ThreadPoolExecutor(args.jobs) as pool:
        list(pool.map(go, [name for name in SAID if re.search(args.only, name)]))
    first = [g for g in got if g['first']]
    seconds = sorted(g['seconds'] for g in first) or [0]
    print(f"a chart on the first ask: {sum('FIRST ASK' not in g['wrong'] for g in first)} of {len(first)}; middle {seconds[len(seconds) // 2]} s, slowest {seconds[-1]} s; "
          f"said to be there and isn't: {sum('NOT TRUE' in g['wrong'] for g in got)}; {sum(not g['wrong'] for g in got)} of {len(got)} turns right, {sum(g['calls'] for g in got)} calls, ${base.SPENT[0]:.2f} at list price")
    if args.out:
        Path(args.out).write_text(json.dumps(got, ensure_ascii=False, indent=1), encoding='utf-8')


if __name__ == '__main__':
    main()
