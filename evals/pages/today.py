"""Today's Pages (a checkout of the app, --app) over a made-up world, for the comparison with run_queries.py: the same requests, search by meaning and main model. Pages only,
no judge (judge_mixed.py). It starts one program, the engine, so it closes the doors itself, as run.py does.

    ENGINE=<engine> OPENAI_BASE_URL=http://127.0.0.1:18095 MEANING_URL=... WORLD=<folder> python3 evals/pages/today.py --app <checkout> --data <folder> --requests <file> --out <folder>"""
import argparse
import json
import logging
import os
import shutil
import sys
import tempfile
import time
import types
from pathlib import Path

HERE = Path(__file__).resolve().parent
MAIN = 'gpt-6.2-sol'


def filled(page):
    """Whether something of the answer is on the screen: a block that isn't waiting and shows something."""
    return any(not b.get('wait') and any(b.get(k) for k in ('rows', 'tiles', 'counts', 'text', 'items', 'pipeline', 'series', 'answers')) for b in page['blocks'])


def whole(page, text):
    """All of a chart and of a long table for the judge, as run_queries.shown gives them for the other side."""
    more = []
    for b in page['blocks']:
        if b['type'] == 'chart' and b.get('days_shown'):
            more.append('drawn, first to last: ' + '; '.join(f'{s["name"]} ' + ', '.join(f'{d} {v}' for d, v in zip(b['days_shown'], s['values'])) for s in b['series']))
    return '\n'.join([text, *more])


def one(app, run, case):
    from machine.knowledge import page_work
    act = lambda op, **more: app.living_action('living_page', dict(more, op=op), True)  # noqa: E731
    start = time.monotonic()
    since = lambda: round(time.monotonic() - start, 1)  # noqa: E731
    app.said.clear()
    node, out = act('new')['id'], dict(n=case['n'], say=case['say'], lang=case['lang'])
    try:
        got = act('shape', id=node, say=case['say'])
        out.update(shaped=since(), cannot=got.get('cannot'))
        page = got.get('page') or act('read', id=node)['page']
        first = since() if filled(page) else None
        while page['work'] and page['work']['state'] != 'part' and time.monotonic() - start < run.LONGEST:
            page_work.go(app)
            time.sleep(.3)
            page = act('read', id=node)['page']
            first = first or (since() if filled(page) else None)
        if page['work'] and page['work']['state'] != 'part':
            out['stopped'], page = True, act('stop', id=node)['page']
        out.update(seconds=since(), first=first or since(), page=page, text=whole(page, run.words(page, got.get('cannot'), case['lang'])), shape=run.shape(page), said=list(app.said))
    except Exception as error:  # noqa: BLE001 - a page that fails isn't good
        out.update(seconds=since(), failed=f'{type(error).__name__}: {str(error)[:300]}', shape=['failed'])
    act('drop', id=node)
    return out


def main():
    p = argparse.ArgumentParser()
    for name in ('--app', '--data', '--requests', '--out'):
        p.add_argument(name, required=True)
    p.add_argument('--only', default='')
    p.add_argument('--shaper', default='gpt-6-luna', help='the model that shapes the page: the app takes the small one of the same sign-in')
    args = p.parse_args()
    engine, meant, base, worlds = (os.environ[k] for k in ('ENGINE', 'MEANING_URL', 'OPENAI_BASE_URL', 'WORLD'))
    out, folder = Path(args.out).resolve(), Path(tempfile.mkdtemp(prefix='pages-today-'))
    out.mkdir(parents=True, exist_ok=True)
    for name in [n for n in os.environ if n.startswith(('OPENCLAW', 'CLAUDE', 'ANTHROPIC', 'CODEX', 'ASSISTANT_', 'OPENAI')) or n == 'DBUS_SESSION_BUS_ADDRESS']:
        del os.environ[name]
    os.environ.update(HOME=str(folder), PATH='/usr/bin:/bin', XDG_CONFIG_HOME=str(folder), XDG_DATA_HOME=str(folder), XDG_RUNTIME_DIR=str(folder))
    sys.path[:0] = [worlds, args.app, str(HERE)]
    import run
    run.fence(engine)
    logging.basicConfig(level=logging.INFO, format='LOG %(message)s')
    import meaning
    sys.path.remove(str(HERE.parent.parent))  # it puts its own checkout first; here all of the app is that of --app
    import timeutil
    import world
    timeutil.set_timezone(world.ZONE)
    timeutil.pin(world.NOW)
    import machine
    assert str(Path(machine.__file__ or list(machine.__path__)[0]).resolve()).startswith(args.app) and str(world.__file__).startswith(worlds)
    run.SMALL = args.shaper
    shutil.copy(Path(args.data) / 'world.sqlite', folder / 'x.sqlite')
    app = run.machine(types.SimpleNamespace(relay=f'{base}/{os.getpid()}', engine=engine, look=False), folder, folder / 'x.sqlite')
    ai = json.loads((folder / 'openclaw.json').read_text())
    ai['agents']['defaults']['model']['primary'] = f'included/{MAIN}'
    ai['models']['providers']['included']['models'] = [{'id': m, 'contextWindow': 200_000} for m in (MAIN, 'gpt-6-luna')]
    (folder / 'openclaw.json').write_text(json.dumps(ai))
    app.config['embeddings'] = meaning.block(meant)
    wanted = {int(n) for n in args.only.split(',') if n}
    for case in json.loads((HERE / args.requests).read_text()):
        if wanted and case['n'] not in wanted:
            continue
        got = one(app, run, case)
        (out / f'{case["n"]}.json').write_text(json.dumps(got, ensure_ascii=False, indent=1, default=str))
        print(f'{case["n"]} {got["seconds"]:5.1f}s first {got.get("first")} {got.get("failed", "")} {"STOPPED" if got.get("stopped") else ""}', flush=True)
    if loop := app.own_loop():
        loop.engine.close()


if __name__ == '__main__':
    main()
