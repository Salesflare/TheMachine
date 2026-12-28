"""Only the plan of a page (living_pages.say's question to the model that plans it), made by several models from the same question: no table is read from
messages and no page is judged. What each plan would show of what The Machine keeps is worked out by code, for who compares them.

    python3 evals/pages/plans.py --relay http://127.0.0.1:18090 --data <folder> --requests <file> --cases <file> --out <file> [--part 0/4] [--arms terra]

cases: a JSON list of [request number, which time]. Every arm of ARMS plans each of them. Keeps {case, arm, ops, cannot, asks, seconds, dollars, text}."""
import argparse
import json
import os
import shutil
import sys
import tempfile
import time
import urllib.request
from pathlib import Path

HERE = Path(__file__).resolve().parent
ARMS = {'luna': ('gpt-6-luna', 'low', 3000), 'luna-medium': ('gpt-6-luna', 'medium', 8000), 'terra': ('gpt-6.1-terra', 'low', 3000)}


def main():
    p = argparse.ArgumentParser()
    for name in ('relay', 'data', 'requests', 'cases', 'out'):
        p.add_argument('--' + name, required=True)
    p.add_argument('--part', default='0/1')
    p.add_argument('--arms', default=','.join(ARMS))
    args = p.parse_args()
    args.engine = os.environ['ENGINE']
    folder = Path(tempfile.mkdtemp(prefix='pages-plans-'))
    for name in [n for n in os.environ if n.startswith(('OPENCLAW', 'CLAUDE', 'ANTHROPIC', 'CODEX', 'ASSISTANT_', 'OPENAI')) or n == 'DBUS_SESSION_BUS_ADDRESS']:
        del os.environ[name]
    os.environ.update(HOME=str(folder), PATH='/usr/bin:/bin', XDG_CONFIG_HOME=str(folder), XDG_DATA_HOME=str(folder), XDG_RUNTIME_DIR=str(folder))
    sys.path[:0] = [str(HERE.parent.parent), str(HERE)]
    import relay as prices
    import run
    import timeutil
    import world
    run.fence(args.engine)
    timeutil.set_timezone(world.ZONE)
    timeutil.pin(world.NOW)
    shutil.copy(Path(args.data) / 'world.sqlite', folder / 'x.sqlite')
    app = run.machine(args, folder, folder / 'x.sqlite')
    from machine.knowledge import living_pages, page_shape
    says = {c['n']: c['say'] for c in json.loads((HERE / args.requests).read_text())}
    at, of = map(int, args.part.split('/'))
    out = []
    for n, time_ in json.loads(Path(args.cases).read_text())[at::of]:
        for arm, (model, effort, most) in ((a, ARMS[a]) for a in args.arms.split(',')):
            calls = []

            def ask(prompt, model=model, effort=effort, most=most, calls=calls):
                body = dict(model=model, input=prompt, reasoning=dict(effort=effort), max_output_tokens=most)
                start = time.monotonic()
                asked = urllib.request.Request(args.relay + '/responses', json.dumps(body).encode(), {'Content-Type': 'application/json'})
                with urllib.request.urlopen(asked, timeout=170) as answer:
                    got = json.load(answer)
                used, price = got.get('usage') or {}, prices.PRICES[model]
                reply = ''.join(c.get('text', '') for x in got.get('output', []) for c in x.get('content') or [])
                calls.append(dict(seconds=time.monotonic() - start, dollars=(used.get('input_tokens', 0) * price[0] + used.get('output_tokens', 0) * price[1]) / 1e6, reply=reply, note=prompt[-400:] if calls else ''))
                return reply
            node = app.living_action('living_page', dict(op='new'), True)['id']
            with app.store.connect() as db:
                data, _ = living_pages.sources(app, db)
                page = living_pages.read(db, node, data)
            told = dict(data, mail=living_pages.subjects(app), messages=living_pages.talks(app))
            one = dict(n=n, time=time_, arm=arm, say=says[n], ops=[], cannot=None, text='')
            try:
                one['ops'], one['cannot'] = page_shape.ask(ask, page, says[n], told)
                kept = [o for o in one['ops'] if not o.get('find')]
                after, _ = page_shape.apply(page, kept, data)
                one['text'] = run.words(dict(page_shape.view(after, data), work=None), None, '')
            except Exception as error:  # noqa: BLE001 - a plan that can't be read is a plan that failed
                one['failed'] = f'{type(error).__name__}: {str(error)[:200]}'
            app.living_action('living_page', dict(op='drop', id=node), True)
            out.append(dict(one, asks=len(calls), seconds=round(sum(c['seconds'] for c in calls), 2), dollars=sum(c['dollars'] for c in calls), calls=calls))
            Path(args.out).write_text(json.dumps(out, ensure_ascii=False, indent=1))
            print(n, time_, arm, len(calls), one.get('failed', ''), flush=True)


if __name__ == '__main__':
    main()
