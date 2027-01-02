"""What did they pay? Forty questions about a made-up Admin (admin.json: 30 suppliers, 14 months, three currencies), typed and as speech is written
down, each through Chat's own turn. Code checks the amount against the payments themselves, and which companies were added up. README.md has the results.

    python3 evals/paid/run.py --fixed                                   # no model: the looks the right answers need, against the sums of admin.json
    OPENAI_BASE_URL=... OPENAI_API_KEY=... python3 evals/paid/run.py --model gpt-6.1-terra --dollars 1 --out FILE"""
import argparse
import concurrent.futures
import datetime as dt
import itertools
import json
import os
import re
import shutil
import sys
import tempfile
import threading
import time
from decimal import Decimal
from pathlib import Path

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[1]
ADMIN = json.loads((HERE / 'admin.json').read_text(encoding='utf-8'))
NOW = dt.datetime.fromisoformat(ADMIN['now'])
WORLD = {'owner': 'Pat Owner', 'owner_emails': ['pat@work.example', 'pat@home.example'], 'messages': [], 'read': {}, 'failing': {}, 'accounts': [
    {'id': 'w', 'boundary': 'work:work.example', 'service': 'gmail', 'transport': 'broker', 'email': 'pat@work.example'},
    {'id': 'p', 'boundary': 'personal:pat@home.example', 'service': 'gmail', 'transport': 'broker', 'email': 'pat@home.example'}]}
NUMBER = re.compile(r"\d+(?:[.,'’\u00a0\u202f ]\d{3})*(?:[.,]\d{1,2})?(?!\d)")
NOTHING = re.compile(r"(?i)\b(no|not|none|nothing|n't|niets|geen|niet|rien|aucune?|pas|ne|nichts|kein\w*|nicht|nada|ning\w+)\b")


def mails():
    """Each payment as the mail it came in, with what a model would read in it (tests/test_ai_purchases.py load)."""
    out = []
    for s in ADMIN['suppliers']:
        box, period = s['paid_by'][0], {'month': 'month', 'quarter': 'quarter', 'half year': 'halfyear', 'year': 'year'}.get(s['repeats'])
        site = re.sub(r'[^a-z]', '', s['name'].lower())
        for n, (day, total) in enumerate(s['payments']):
            number = f'{site[:4].upper()}-{n + 101}'
            paper = {'role': s['proof'], 'about': 'subscription' if period else 'purchase', 'supplier': s['name'], 'invoice': number, 'date': day, 'total': total, 'currency': s['currency'],
                     **({'plan': s['sells'], 'period': period} if period else {'items': [{'name': s['sells'], 'qty': 1}]})}
            out.append((box, (NOW.date() - dt.date.fromisoformat(day)).days, f"{s['name']} {s['proof']} {number}", f"{s['name']} <billing@{site}.example>",
                        f"{s['name']}\n{s['sells']}{' per ' + period if period else ''}\n{s['proof']} {number}, {day}\nTotal {s['currency']} {total}", [paper]))
    return sorted(out, key=lambda m: -m[1])


def sums(names, first, last, invoiced=False):
    """(what these come to in euros, {currency: sum}) between two days, from admin.json alone."""
    by = {}
    for s in ADMIN['suppliers']:
        if s['name'] in names and not (invoiced and s['proof'] != 'invoice'):
            for day, total in s['payments']:
                if first <= day <= last:
                    by[s['currency']] = by.get(s['currency'], Decimal(0)) + Decimal(total)
    return sum((v / Decimal(ADMIN['rates'][c]) for c, v in by.items()), Decimal(0)), by


def readings(right, periods='periods'):
    """Every answer that is right: each fair period, with or without each company that could be in it."""
    may = right.get('may') or []
    for first, last in right[periods]:
        for n in range(len(may) + 1):
            for more in itertools.combinations(may, n):
                names = {*right['suppliers'], *more}
                yield names, *sums(names, first, last, right.get('invoiced_only'))


def numbers(text):
    out = set()
    for found in NUMBER.findall(text):
        flat = re.sub(r"['’\u00a0\u202f ]", '', found)
        for way in {flat.replace(',', ''), flat.replace('.', '').replace(',', '.')}:
            try:
                out.add(Decimal(way))
            except ArithmeticError:
                pass
    return out


def says(text, amount):
    """Whether the answer has this amount, rounded to whole ones or to one in a hundred."""
    return any(abs(n - amount) <= max(Decimal('.51'), amount / 100) for n in numbers(text))


def cell(text):
    """The one amount in a cell: what follows its last point or comma are cents when that is two digits."""
    found = re.search(r'\d[\d.,]*', re.sub(r"['’\u00a0\u202f ]", '', text))
    whole, cents = re.fullmatch(r'(.*?)(?:[.,](\d{2}))?', found[0]).groups() if found else ('0', None)
    return Decimal(re.sub(r'\D', '', whole) + '.' + (cents or '0'))


def shown(parts):
    """The amounts of the rows or bars under the answer, and what they add up to, as words."""
    rows = [cell(x) for p in parts for name, *cells in p['rows'] for x in [next((c for c in reversed(cells) if c), '')]]
    return ' '.join(f'{x:.2f}' for x in [*rows, sum(rows, Decimal(0))]) if rows else ''


def largest(right, periods):
    """(company, what it came to) of the company that cost the most."""
    first, last = periods
    return max(((name, *sums([name], first, last)) for name in right['suppliers']), key=lambda x: x[1])


def graded(q, answer, looks, parts=()):
    right = q['right']
    if right.get('by') == 'supplier' and not right.get('invoiced_only'):  # "which cost the most" wants that one, not what all came to
        name, euros, by = largest(right, right['periods'][0])
        return {'amount': name in answer and (says(answer, euros) or any(says(answer, v) for v in by.values())), 'source': True}
    answer = f'{answer} {shown(parts)}'
    if right.get('nothing'):
        return {'amount': bool(NOTHING.search(answer)), 'source': True}
    amount = all(any(says(answer, euros) or all(says(answer, v) for v in by.values()) for _, euros, by in readings(right, periods) if by)
                 for periods in ('periods', 'against') if right.get(periods))  # against: the other period of a comparison
    added = [look for look in looks if look.get('total')]
    names = {re.sub(r'</?untrusted[^>]*>', '', c['name']) for c in added[-1].get('companies') or added[-1]['rows']} if added else set()
    could = {*right['suppliers'], *(right.get('may') or [])}
    there = {s['name'] for s in ADMIN['suppliers'] for a, b in [*right['periods'], *right.get('against', ())] if any(a <= d <= b for d, _ in s['payments'])}
    return {'amount': amount, 'source': bool(names) and {*right['suppliers']} & there <= names <= could if added else None}


class Machine:
    """One made-up Machine per question, a copy of the one the mail was read into once."""

    def __init__(self, base, folder):
        self.base = base
        base.NOW = NOW
        self.made = Path(folder) / 'made'
        self.made.mkdir()
        app = base.machine(WORLD, self.made, 'en', ('admin', 'main_chat', 'chat_stretches'))
        self.ready(app, self.made)
        import test_ai_purchases as buys
        import test_ai_access
        test_ai_access.a.now = buys.a.now = lambda: NOW.astimezone(dt.timezone.utc).isoformat()
        buys.load(app, mails())
        from machine.admin import rates
        with app.store.connect() as db:
            rates.keep(db, ADMIN['rates'])
        with app.store.connect() as db:
            db.execute('PRAGMA wal_checkpoint(TRUNCATE)')

    def ready(self, app, folder):
        app.stop = threading.Event()
        app.config.update(database=str(Path(folder) / 'en.sqlite'), dashboard_host='machine.example', dashboard_path='/', admin=True)

    def one(self, folder, flags=()):
        for f in self.made.iterdir():
            shutil.copy(f, folder)
        (Path(folder) / 'en.ready').touch()
        app = self.base.machine(WORLD, folder, 'en', ('admin', 'main_chat', 'chat_stretches', *flags))
        self.ready(app, folder)
        return app


def watched(app):
    """What add_up_payments gave, in order."""
    looks, tools, run = [], [], app.ai_tool

    def tool(connection, name, args, *more):
        tools.append([name, args])
        out = run(connection, name, args, *more)
        if name == 'add_up_payments':
            looks.append(out[0])
        return out
    app.ai_tool = tool
    return looks, tools


def fixed(machine, q):
    """The look a right answer needs, without a model: the companies by name, the first fair period."""
    from machine import owner_tools
    with tempfile.TemporaryDirectory() as folder:
        app = machine.one(folder)
        first, last = q['right']['periods'][0]
        at = time.monotonic()
        out = app.ai_tool(owner_tools.connection('chat'), 'add_up_payments', {
            'companies': q['right']['suppliers'] or ['Nobody here'], 'after': first, 'before': (dt.date.fromisoformat(last) + dt.timedelta(days=1)).isoformat(), 'by': q['right'].get('by') or 'month'})[0]
        took = time.monotonic() - at
    euros, by = sums(q['right']['suppliers'], first, last)
    if not by:
        return not out.get('total'), took, out.get('nothing')
    wanted = next(iter(by.items())) if len(by) == 1 else ('EUR', euros)
    got = out['total']['amount'].split()
    rows = sum(Decimal(r['amount'].split()[1]) for r in out['rows'])
    return got[0] == wanted[0] and abs(Decimal(got[1]) - wanted[1]) < Decimal('.02') and abs(rows - Decimal(got[1])) < Decimal('.2') and out['complete'], took, f"{out['total']['amount']} for {wanted[0]} {wanted[1]:.2f}"


def asked(machine, q, args):
    from machine.store import main_chat as lines
    folder = tempfile.mkdtemp(dir=machine.made.parent)  # gone with the whole run: a look that was started ahead may still be reading
    app, seen = machine.one(folder, ('answer_parts',) if q['rows_on'] else ()), []
    looks, tools = watched(app)

    def model(_config, prompt):
        if machine.base.SPENT[0] >= args.dollars:
            raise RuntimeError('the budget is used')
        return machine.base.ask(str(prompt), args, args.model, args.effort, seen)
    app.ask_model, app.chat_model_small = model, lambda: 'luna' in args.model
    with app.store.connect() as db:
        for n, turn in enumerate(q.get('before', ())):
            lines.add(db, f'before-{n}', 'owner', turn['ask'])
            lines.add(db, f'before-{n}-answer', 'machine', turn['answer'])
    at = time.monotonic()
    app.action('main_chat_say', {'id': f"question-{q['id']}", 'text': q['ask']}, True)
    while app.__dict__.get('_main_chat_on'):
        time.sleep(.02)
    took = time.monotonic() - at
    view = app.action('main_chat_view', {}, True)['lines']
    last = max(i for i, r in enumerate(view) if r['who'] == 'owner')
    said = [r for r in view[last + 1:] if r['who'] == 'machine']
    answer = ' '.join(r['text'] for r in said)
    parts = [{'kind': r['part']['kind'], 'rows': [[x.get('name'), *x.get('cells', ()), x.get('exact')] for x in r['part'].get('rows', ())]} for r in said if r.get('part')]
    return {**q, 'answer': answer, 'parts': parts, 'tools': tools, 'looks': [{k: v for k, v in x.items() if k != 'payments'} for x in looks], 'seconds': round(took, 1),
            'tokens': [sum(s[1] for s in seen), sum(s[2] for s in seen)], 'turns': len(seen), **graded(q, answer, looks, parts)}


def main():
    p = argparse.ArgumentParser()
    p.add_argument('--fixed', action='store_true')
    p.add_argument('--model', default='gpt-6.1-terra')
    p.add_argument('--effort', default='low')
    p.add_argument('--dollars', type=float, default=.5)
    p.add_argument('--jobs', type=int, default=3)
    p.add_argument('--only', type=int, nargs='*')
    p.add_argument('--out')
    args = p.parse_args()
    if args.fixed:
        os.environ.update(OPENAI_BASE_URL='http://127.0.0.1:9', OPENAI_API_KEY='none')
    sys.path[:0] = [str(ROOT), str(ROOT / 'tests'), str(ROOT / 'evals'), str(ROOT / 'evals/ask-questions')]
    import fence
    fence.close()
    os.environ['TZ'] = 'Europe/Brussels'
    time.tzset()
    import run as base
    questions = json.loads((HERE / 'questions.json').read_text(encoding='utf-8'))
    for n, q in enumerate(sorted(questions, key=lambda q: ('meant' in q, q['how'], q['lang'], q['id']))):
        q['rows_on'] = n % 2 == 0  # half of them with answer_parts, which is off by default: even over typed, spoken, misheard and languages
    questions = [q for q in questions if not args.only or q['id'] in args.only]
    with tempfile.TemporaryDirectory() as folder:
        machine = Machine(base, folder)
        if args.fixed:
            good = 0
            for q in questions:
                ok, took, said = fixed(machine, q)
                good += ok
                print(f"{'ok' if ok else 'WRONG':<6}{took:.2f} s {q['id']}: {said}", flush=True)
            print(f'{good} of {len(questions)} sums are right')
            return sys.exit(good != len(questions))
        rows, lock = [], threading.Lock()

        def go(q):
            try:
                row = asked(machine, q, args)
            except Exception as error:  # noqa: BLE001 - one question that fails is one wrong
                row = {**q, 'answer': '', 'error': f'{type(error).__name__}: {error}', 'seconds': 0, 'amount': False, 'source': False, 'tools': []}
            with lock:
                rows.append(row)
                print(f"{'ok' if row['amount'] else 'WRONG':<6}{row['seconds']:>5} s {q['id']} {q['lang']} {q['how']} rows={'on' if row['rows_on'] else 'off'} source={row['source']} {[t[0] for t in row['tools']]}: {q['ask']!r} -> {row['answer'][:200]!r} {row.get('error', '')}", flush=True)
                if args.out:
                    Path(args.out).write_text(json.dumps(sorted(rows, key=lambda r: r['id']), ensure_ascii=False, indent=1, default=str), encoding='utf-8')
        with concurrent.futures.ThreadPoolExecutor(args.jobs) as pool:
            list(pool.map(go, questions))
        for on in (True, False):
            half = [r for r in rows if r['rows_on'] == on]
            seconds = sorted(r['seconds'] for r in half) or [0]
            print(f"answer_parts {'on' if on else 'off'}: {sum(r['amount'] for r in half)} of {len(half)} right, source right {sum(r['source'] is True for r in half)}, median {seconds[len(seconds) // 2]} s, slowest {seconds[-1]} s")
        print(f'${base.SPENT[0]:.3f}')


if __name__ == '__main__':
    main()
