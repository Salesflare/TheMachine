"""How well a question about a file someone adds in Slack or Telegram is answered (machine/app/sent_files.py, machine/owner_tools.py):
made-up files of real kinds, three questions each, the last also asked as a next message without the file.

    python3 .../with-evals-key.py run python3 evals/sent-files/run.py [--only csv] [--dollars 1] [--out file]"""
import argparse
import base64
import concurrent.futures
import json
import os
import random
import re
import sys
import tempfile
import time
import urllib.request
from pathlib import Path

HERE = Path(__file__).resolve().parent
MODEL, JUDGE, EYES = 'gpt-6.2-sol', 'gpt-6.1-terra', 'gpt-6-luna'
GRADE = ('Someone added a file to a message to their assistant and asked a question about it. Reference is the truth. Reply with one JSON object: {"verdict": "right" or "wrong" or "can\'t tell", "why": "a few words"}\n'
         '- right: it gives what the reference says, however it is written, and says nothing that the reference contradicts; when the reference is that the file doesn\'t say it, it says so.\n'
         '- can\'t tell: the reference has an answer, and it says that it can\'t see, find or read it, and gives no other as the answer. - wrong: anything else.\n\nQuestion: {q}\nReference: {fact}\nAnswer: {answer}')


def orders():
    """A shop's export of 3,000 orders as Excel writes a CSV in much of Europe, with the questions its rows answer."""
    r, rows = random.Random(7), []
    cities, products = ['Ghent', 'Antwerp', 'Bruges', 'Leuven', 'Hasselt'], ['Rye loaf', 'Baguette', 'Apple tart', 'Brioche']
    for n in range(3000):
        rows.append([f'OR-{10001 + n}', f'2026-{1 + n * 10 // 3000:02d}-{r.randrange(1, 28):02d}', r.choice(cities), r.choice(products), r.randrange(1, 40), round(r.uniform(4, 380), 2), r.choice(['paid', 'paid', 'paid', 'open'])])
    rows[2216][5] = 941.8
    money = lambda v: f'{v:,.2f}'.replace(',', ' ').replace('.', ',').replace(' ', '.')
    text = '\r\n'.join(['Order;Date;City;Product;Pieces;Amount;Status', *(';'.join([*map(str, x[:5]), money(x[5]), x[6]]) for x in rows)])
    ghent, one, top = [x for x in rows if x[2] == 'Ghent' and x[1][:7] == '2026-08'], rows[2873], max(rows, key=lambda x: x[5])
    return text.encode('utf-8-sig'), [
        [f'What was the amount of order {one[0]}, and is it paid?', f'{one[5]:.2f}, status {one[6]}.'],
        ['What did Ghent order for in August, in total?', f'{sum(x[5] for x in ghent):.2f}, over {len(ghent)} orders.'],
        ['And which single order has the highest amount?', f'{top[0]} in {top[2]}, {top[5]:.2f}.']]


def call(base, model, content, effort, room=3000):
    body = {'model': model, 'input': [{'role': 'user', 'content': content}], 'reasoning': {'effort': effort}, 'max_output_tokens': room}
    request = urllib.request.Request(os.environ['OPENAI_BASE_URL'].rstrip('/') + '/responses', json.dumps(body).encode(),
                                     {'Authorization': os.environ['OPENAI_API_KEY'], 'Content-Type': 'application/json'})
    with urllib.request.urlopen(request, timeout=120) as r:
        reply = json.load(r)
    usage = reply.get('usage') or {}
    base.SPENT[0] += (usage.get('input_tokens', 0) * base.PRICES[model][0] + usage.get('output_tokens', 0) * base.PRICES[model][1]) / 1e6
    return ''.join(c.get('text', '') for o in reply.get('output', []) for c in o.get('content') or [])


def main():
    sys.path[:0] = [str(HERE.parents[1]), str(HERE.parent), str(HERE.parent / 'ask-questions')]
    import fence
    fence.close()
    p = argparse.ArgumentParser()
    p.add_argument('--only', default='')
    p.add_argument('--dollars', type=float, default=1.0)
    p.add_argument('--out')
    args = p.parse_args()
    os.environ['TZ'] = 'UTC'
    time.tzset()
    import run as base
    from machine import file_text, owner_tools
    from machine.ai import photo_reading
    from machine.app import sent_files
    from machine.bot import run
    from machine.search import ask as search_ask, attachment_passages
    read_office = lambda kind, data, most=None: attachment_passages.read_blocks(kind, data)
    search_ask.limited = lambda now=None: False
    attachment_passages._apart = read_office  # here, as the fence lets nothing start a program
    file_text.apart = lambda data, limit=4000, seconds=10, pages=False, rows=False: file_text._read(data, 'application/pdf', limit, pages, rows)

    def eyes(config, prompt, path, *_more, **_kw):
        data = Path(path).read_bytes()
        kind = 'png' if data.startswith(b'\x89PNG') else 'jpeg'
        return call(base, EYES, [{'type': 'input_text', 'text': prompt}, {'type': 'input_image', 'image_url': f'data:image/{kind};base64,' + base64.b64encode(data).decode()}], 'low')
    photo_reading.by_our_engine = eyes
    world = json.loads((HERE.parent / 'ask-questions' / 'cases-6.json').read_text(encoding='utf-8'))
    csv, asked = orders()
    cases = [{'file': c['file'], 'data': (HERE / 'files' / c['file']).read_bytes(), 'ask': c['ask']} for c in json.loads((HERE / 'cases.json').read_text(encoding='utf-8'))]
    cases = [c for c in [*cases, {'file': 'orders.csv', 'data': csv, 'ask': asked}] if re.search(args.only, c['file'])]
    keys, lines = run.verdict_lines(None, others=False)
    first = (keys, [*lines, 'With is "work", reply with these keys only: no calls and no answer. With is "none", add a few words back as "answer".'])
    got = []
    with tempfile.TemporaryDirectory() as own:
        app = base.machine(world, Path(own), 'en')
        app.whatsapp_photo_models = lambda: [None]
        turns = {}

        def model(_config, text):
            turns.setdefault(text.split('Their message:\n')[1].split('\n')[0] if 'Their message:' in text else '', []).append(len(text))
            return call(base, MODEL, [{'type': 'input_text', 'text': text}], 'low')
        app.ask_model = model

        def answer(q, before=(), read=(), kept=()):
            began = time.monotonic()
            found = owner_tools.ask(app, 'slack', q, app.bot_turn, before=before, given=read, first=first, hand=True, files=[*kept, *read])
            return found.get('answer') or json.dumps(found, ensure_ascii=False), round(time.monotonic() - began, 1)

        def go(case):
            out = []
            for n, (q, fact) in enumerate(case['ask']):
                began = time.monotonic()
                said = sent_files.words(app, case['file'], case['data'], q)
                reading = round(time.monotonic() - began, 1)
                out.append([q, fact, 'file', *answer(q, read=[said]), reading])
                if n == 0:
                    earlier, kept = run.told(q, out[0][3], read=said), said
            q, fact = case['ask'][-1]
            out.append([q, fact, 'next', *answer(q, before=[earlier], kept=[kept]), 0])
            for q, fact, how, text, took, reading in out:
                try:
                    grade = json.loads(re.search(r'\{.*\}', call(base, JUDGE, [{'type': 'input_text', 'text': GRADE.replace('{q}', q).replace('{fact}', fact).replace('{answer}', text)}], 'low'), re.S)[0])
                except (TypeError, ValueError):
                    grade = {'verdict': 'not graded'}
                got.append({'file': case['file'], 'q': q, 'fact': fact, 'how': how, 'answer': text, 'seconds': took, 'reading': reading, **grade})
                print(f"{grade['verdict']:<11}{how} {took + reading:>5.1f} s  {case['file']}: {q}\n      {text[:300]!r}" + ('' if grade['verdict'] == 'right' else f"\n      => {fact} ({grade.get('why')})"), flush=True)
            if base.SPENT[0] > args.dollars:
                os._exit(4)
        with concurrent.futures.ThreadPoolExecutor(3) as pool:
            list(pool.map(go, cases))
    for how in ('file', 'next'):
        part = [g for g in got if g['how'] == how]
        print(how, {v: sum(g['verdict'] == v for g in part) for v in ('right', 'wrong', "can't tell")}, 'middle', sorted(g['seconds'] + g['reading'] for g in part)[len(part) // 2], 's')
    print(f'${base.SPENT[0]:.2f}')
    if args.out:
        Path(args.out).write_text(json.dumps(got, ensure_ascii=False, indent=1), encoding='utf-8')


if __name__ == '__main__':
    main()
