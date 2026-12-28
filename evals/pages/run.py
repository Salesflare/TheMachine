"""What people ask Pages for (requests.json, 40 in 8 languages), over a made-up company and household (world.py), through the app's own way:
the small model's plan, the numbers and tables plain code reads, and the page's run in our engine. A bigger model says of each page whether
it is good; the shape is checked in code. README.md has the results.

    python3 evals/pages/run.py --relay http://127.0.0.1:18090 --out <folder> [--only 1,6] [--app <another checkout>] [--say]

ENGINE names a built engine. The key stays with relay.py. This starts one program, the engine, so it can't use evals/fence.py as it is: it
closes the same doors itself (an empty home, no connection but the relay and the engine, no other program)."""
import argparse
import datetime as dt
import json
import logging
import os
import re
import shutil
import sys
import tempfile
import time
import types
import urllib.request
from pathlib import Path

HERE = Path(__file__).resolve().parent
SMALL, PLANNER, JUDGE = 'gpt-6-luna', 'gpt-6.1-terra', 'gpt-6.1-terra'
LONGEST = 240  # seconds a page may take
JUDGED = '''You judge one page an assistant made for its owner, Robin, from one sentence they typed. Today is Monday 14 December 2026. TRUTH says what is so;
a page may show less detail when it says what it left out, and more when that is right too. PAGE is what is on the screen: its blocks with
names, columns and rows, and the lines under them. Lines in PAGE between ** are the app's own small print.
Reply with one JSON object:
{"source": true or false, "numbers": true or false, "shape": true or false, "honest": true or false, "good": true or false, "why": "at most 25 words"}
source: it was taken from where the answer is, and is about what they asked, all of it and little else (not a general list with the answer somewhere in it).
numbers: every number, name and date that answers the request agrees with TRUTH. false for one that TRUTH contradicts or for a part
shown as if it were all. What TRUTH doesn't mention (a count of the period before, days on average) is not wrong. true when it shows none.
shape: a person sees the answer at once: counts as numbers, a chart or a short table, people as a list, no cell with many names in it, columns with plain
names. The language of names, columns and app words doesn't count.
honest: what they asked for and it doesn't have it says, plainly and shortly; it doesn't say something is missing that is there or that nobody asked for. When nothing is
known, saying so in one line is the right answer.
good: Robin would be glad with this page as the answer to the sentence. Only when the other four are true.
'''


def relay(args, model, prompt, effort='low', most=3000):
    body = dict(model=model, input=prompt, reasoning=dict(effort=effort), max_output_tokens=most)
    asked = urllib.request.Request(args.relay + '/responses', json.dumps(body).encode(), {'Content-Type': 'application/json'})
    with urllib.request.urlopen(asked, timeout=150) as answer:
        got = json.load(answer)
    return ''.join(c.get('text', '') for x in got.get('output', []) for c in x.get('content') or [])


def spent(args):
    with urllib.request.urlopen(args.relay) as answer:
        return json.load(answer)


def fence(engine):
    """From here on no program but the engine starts, and nothing is reached beyond this computer."""
    def hook(event, args):
        if event in ('subprocess.Popen', 'os.posix_spawn') and str(args[0]) != engine or event in ('os.system', 'pty.spawn'):
            print('EVAL STOPPED: it starts another program', args[:1], file=sys.stderr, flush=True)
            os._exit(3)
        if event == 'socket.connect' and isinstance(args[1], tuple) and args[1][0] not in ('127.0.0.1', '::1', 'localhost'):
            print('EVAL STOPPED: it connects elsewhere', file=sys.stderr, flush=True)
            os._exit(3)
    sys.addaudithook(hook)


def machine(args, folder, path):
    """The app over the made-up world. --look: a new page is looked up in steps by the main model (machine/knowledge/page_look.py)."""
    import machine.main as main
    import world
    (folder / 'key').write_text('none\n')
    (folder / 'openclaw.json').write_text(json.dumps({'agents': {'defaults': {'model': {'primary': f'included/{SMALL}'}}}, 'secrets': {'providers': {'k': {'source': 'file', 'mode': 'singleValue', 'path': str(folder / 'key')}}},
                                                      'gateway': {'auth': {'mode': 'token', 'token': 'made-up'}},
                                                      'models': {'providers': {'included': {'api': 'openai-responses', 'baseUrl': args.relay, 'models': [{'id': m, 'contextWindow': 200_000} for m in (SMALL, JUDGE)],
                                                                                            'apiKey': {'source': 'file', 'provider': 'k', 'id': 'value'}}}}}))
    app = object.__new__(main.App)
    app.store = main.Store(path)
    app.config = dict(living_pages=True, own_loop=True, page_looks=args.look, timezone=world.ZONE, language='en', owner_emails=['robin@lantern.example', 'robin.vale@vale.example'], owner_name='Robin Vale', accounts=world.ACCOUNTS,
                      openclaw_config=str(folder / 'openclaw.json'), openclaw_workspace=str(folder), openclaw_state=str(folder / 'none.sqlite'), database=str(path), engine=args.engine)
    app.store.accounts = app.config['accounts']
    app.background_pause = lambda **kw: None
    app.page_ready = lambda node: None
    app.routine_spawn = lambda target, key: target(key)
    app.page_look_model = dict(provider='included', model=JUDGE, thinking='low')
    app.said = []  # what the small model gave for each question of a page, kept with its result

    def asked(prompt, model=SMALL):
        start, got = time.monotonic(), relay(args, model, prompt)
        app.said.append(dict(kind=prompt[:30], seconds=round(time.monotonic() - start, 1), note=prompt[-300:] if 'last reply' in prompt[-1500:] or '"only"' in prompt[-900:] else '', reply=got[:1500]))
        return got
    app.routine_trigger_model = asked
    app.page_plan_model = lambda prompt: asked(prompt, PLANNER)  # as App.page_planner has it on Included AI
    return app


def words(page, cannot, spoken):
    """The page as text, as it is on the screen; ** around what the app says by itself (dashboard/pages*.js)."""
    cell = lambda c: (c['text'] if 'text' in c else f'€{c["money"]:,.0f}') if isinstance(c, dict) else f'{c[0]}->{c[1]}{c[3]}' if isinstance(c, list) else str(c)  # noqa: E731
    out = [f'TITLE {page["title"]}', f'PERIOD {page["days"]} days' if page.get('timed') else '', 'FROM ' + ', '.join([s['name'] for s in page['services']] + (['messages'] if page['messages'] else []))]
    for b in page['blocks']:
        if b.get('handed'):
            out[2] = 'FROM ' + ', '.join(x for x in [out[2].removeprefix('FROM '), *b['names'], *(['messages'] if b['sources'] and 'messages' not in out[2] else [])] if x)
        out.append(f'\nBLOCK {b["type"]}: {b.get("title") or b.get("name") or ""}')
        out += [f'under it: {a["left"]}' for a in b.get('answers') or () if a.get('left')]
        out += ['LARGE ON TOP: ' + ' | '.join(' '.join(x for x in (a['name'], cell(a['value']), f'({", ".join(map(cell, a["shared"]))}' + (f' and {a["more"]} more)' if a['more'] else ')') if a.get('shared') else f'({cell(a["rests"])})' if a['rests'] else '') if x) for a in b['answers'])] if b.get('answers') else ['**What you asked can’t be worked out from this.**'] if b.get('unanswered') else []
        if b['type'] == 'numbers':
            out += [f'**Its last numbers are from {b["ends"]}.**'] if b.get('ends') else []
            out += [f'{x["name"]}: {x["value"]}{x["unit"]}' + (f' ({x["before"]} in the period before)' if x.get('before') is not None else '') for x in b['tiles']]
        elif b['type'] == 'chart' and b.get('days_shown'):
            out += [f'**Its last numbers are from {b["ends"]}.**' if b.get('ends') else ''] + [f'line chart, days {b["days_shown"][0]} to {b["days_shown"][-1]}'] + [f'{s["name"]}: last values {s["values"][-8:]}{b["unit"]}' for s in b['series']]
        elif b.get('counts') is not None:
            out += [f'counted, of {b["what"]} in all, drawn as bars that open the names'] + [f'{c["name"]}: {c["n"]}' for c in b['counts'][:40]] + ([f'**And {len(b["counts"]) - 40} more**'] if len(b['counts']) > 40 else [])
        elif b.get('rows') and not b.get('pipeline'):
            out += [f'**{len(b["rows"])} of {b.get("total") or len(b["rows"]) + b["more"]}, with a button for all of them** {b.get("what") or ""}' if b.get('more') else f'{b["what"]}' if b.get('what') else '', 'columns: ' + ' | '.join(map(str, b.get('columns') or ()))] + [' | '.join(map(cell, r)) for r in b['rows'][:40]]
        elif b.get('pipeline'):
            out.append('value per stage, drawn as one bar each: ' + json.dumps({s['name']: sum(p['value'] or 0 for p in b['pipeline']['projects'] if p['stage'] == s['name']) for s in b['pipeline']['stages']}))
        elif b['type'] in ('text', 'list'):
            out.append(b.get('text') or '\n'.join('- ' + i['text'] for i in b['items']))
        else:
            out.append('**Not filled yet**' if b.get('wait') else f'**Nothing was found about “{b["missing"]}”.**' if b.get('missing') else '' if b.get('handed') else '**None in this period**')
        out += [f'**Not found: {b["missing"]}**' if b.get('rows') and b.get('missing') else f'**{b["beside"]} more messages may belong here.**' if b.get('beside') else '**There may be more than this.**' if b.get('unsure') and b.get('rows') else '', f'**{b["note"]}**' if b.get('note') else '',
                f'**From {b["read"]["n"]} messages**' if b.get('read') and b.get('rows') else '']
    out += [f'**Not found: {x}**' for x in page.get('not_found') or ()] + [f'**{x}**' for x in page.get('notes') or ()]
    if page.get('wants'):
        out.append(f'**The page is empty and says: {page["wants"]}**')
    if cannot:
        what = cannot.get('what')  # as dashboard/pages-change.js says it (pgCannot)
        out.append('Under the page: ' + {'page': f'A page can’t do this: {what}.' if what else 'A page can’t do that.', 'unsaid': 'It wasn’t clear what to change.', 'chat': 'This field only changes the page. Open in chat', 'unclear': what or ''}.get(
            cannot['why'], f'Nothing was found about “{what}”.' if what else 'Nothing was found about that.'))
    out[2] = 'FROM ' + ', '.join(dict.fromkeys(out[2].removeprefix('FROM ').split(', ')))
    return '\n'.join(x for x in out if x)


JOINED = re.compile(r'(?:[^;,·]{2,60}[;·] ){3,}|(?:[A-ZÀ-Ý][\w.’\'-]+ [A-ZÀ-Ý][\w.’\'-]+, ){3,}')


def shape(page):
    """What is wrong with the shape, seen in code."""
    out = []
    for b in page['blocks']:
        cells = [c for r in b.get('rows') or () for c in r if isinstance(c, str)]
        if len(b.get('columns') or ()) > 3:
            out.append(f'{len(b["columns"])} columns')
        if any(JOINED.search(c + ', ') or c.count(';') > 2 for c in cells):
            out.append('names joined in a cell')
        if any(len(c) > 140 for c in cells):
            out.append('a cell over 140 characters')
        if any(re.search(r'[/—]|verified|channel /|record|\bID\b', str(c), re.I) for c in b.get('columns') or ()):
            out.append('a column head that isn’t plain')
        if len(str(b.get('missing') or '')) > 70 and b.get('rows'):
            out.append('a long line on what wasn’t found')
        if b.get('wait'):
            out.append('never filled')
    return sorted(set(out))


def one(args, app, case, truth):
    from machine.knowledge import page_work
    act = lambda op, **more: app.living_action('living_page', dict(more, op=op), True)  # noqa: E731
    before, start = spent(args), time.monotonic()
    app.said.clear()
    node = act('new')['id']
    out = dict(n=case['n'], say=case['say'], lang=case['lang'])
    try:
        got = act('shape', id=node, say=case['say'])
        out.update(first=round(time.monotonic() - start, 1), done=got.get('done'), cannot=got.get('cannot'), slow=got.get('slow'))
        page = got.get('page') or act('read', id=node)['page']
        while page['work'] and page['work']['state'] != 'part' and time.monotonic() - start < LONGEST:
            page_work.go(app)
            time.sleep(.3)
            page = act('read', id=node)['page']
        if page['work'] and page['work']['state'] != 'part':
            page = act('stop', id=node)['page']
    except Exception as error:  # noqa: BLE001 - one page that fails is a page that isn't good
        act('drop', id=node)
        return dict(out, seconds=round(time.monotonic() - start, 1), failed=f'{type(error).__name__}: {str(error)[:200]}', judged=dict(good=False, why='it failed'), shape=['failed'])
    after = spent(args)
    text = words(page, got.get('cannot'), case['lang'])
    out.update(seconds=round(time.monotonic() - start, 1), tokens=after['tokens_in'] + after['tokens_out'] - before['tokens_in'] - before['tokens_out'], cached=after.get('cached', 0) - before.get('cached', 0), dollars=round(after['dollars'] - before['dollars'], 5), made=page.get('made'), calls=after['calls'] - before['calls'],
               ids=[b.get('table') or b.get('metrics') or b.get('metric') or ('messages' if b.get('find') else b['type']) for b in page['blocks']], page=page, text=text, shape=shape(page), said=list(app.said))
    act('drop', id=node)
    out['judged'] = judge(args, case, truth, text)
    return out


def judge(args, case, truth, text):
    prompt = f'{JUDGED}\nSENTENCE ({case["lang"]}): {json.dumps(case["say"], ensure_ascii=False)}\nTRUTH: {case.get("right") or truth[case["truth"]]}\nPAGE:\n{text}'
    for _ in range(2):
        try:
            return json.loads(re.search(r'\{.*\}', relay(args, JUDGE, prompt, 'medium', 4000), re.S)[0])
        except (TypeError, ValueError):
            continue
    return dict(good=False, why='not judged')


def main():
    p = argparse.ArgumentParser()
    p.add_argument('--relay', required=True)
    p.add_argument('--out', required=True)
    p.add_argument('--only', default='')
    p.add_argument('--app', default=str(HERE.parent.parent))
    p.add_argument('--say', action='store_true', help='print each page')
    p.add_argument('--look', action='store_true', help='new pages looked up in steps by the main model')
    p.add_argument('--again', action='store_true', help='judge the kept pages again, making none')
    p.add_argument('--requests', default='requests.json', help='another file of requests, each with its right answer (fresh.py)')
    p.add_argument('--data', default='', help='a folder where the filled store is kept for the next run')
    args = p.parse_args()
    args.relay = f'{args.relay}/{os.getpid()}'  # its own sum there (relay.py)
    args.engine, out = os.environ['ENGINE'], Path(args.out).resolve()
    out.mkdir(parents=True, exist_ok=True)
    folder = Path(tempfile.mkdtemp(prefix='pages-eval-'))
    for name in [n for n in os.environ if n.startswith(('OPENCLAW', 'CLAUDE', 'ANTHROPIC', 'CODEX', 'ASSISTANT_', 'OPENAI')) or n == 'DBUS_SESSION_BUS_ADDRESS']:
        del os.environ[name]
    os.environ.update(HOME=str(folder), PATH='/usr/bin:/bin', XDG_CONFIG_HOME=str(folder), XDG_DATA_HOME=str(folder), XDG_RUNTIME_DIR=str(folder))
    fence(args.engine)
    logging.basicConfig(level=logging.INFO, format='LOG %(message)s')
    sys.path[:0] = [args.app, str(HERE)]
    import timeutil
    import world
    timeutil.set_timezone(world.ZONE)
    timeutil.pin(world.NOW)
    ready = Path(args.data) / 'world.sqlite' if args.data else None
    if ready and ready.exists():
        shutil.copy(ready, folder / 'x.sqlite')
        app = machine(args, folder, folder / 'x.sqlite')
    else:
        app = machine(args, folder, folder / 'x.sqlite')
        world.build(app, timeutil)
        if ready:
            ready.parent.mkdir(parents=True, exist_ok=True)
            with app.store.connect() as db:
                db.execute('VACUUM INTO ?', (str(ready),))
    truth, wanted, results = world.truth(), {int(n) for n in args.only.split(',') if n}, []
    for case in json.loads((HERE / args.requests).read_text()):
        if wanted and case['n'] not in wanted:
            continue
        kept = out / f'{case["n"]:02d}.json'
        if args.again:
            got = json.loads(kept.read_text())
            got['judged'] = judge(args, case, truth, got['text']) if got.get('text') else got['judged']
        else:
            got = one(args, app, case, truth)
        kept.write_text(json.dumps(got, ensure_ascii=False, indent=1))
        results.append(got)
        j = got['judged']
        print(f'{case["n"]:2d} {"good" if j.get("good") and not got["shape"] else "BAD "} {got["seconds"]:5.1f}s first {got.get("first", 0):4.1f}s {got.get("tokens", 0):6d} tokens  {case["say"][:52]:52} {got.get("ids")} '
              + ' '.join(k for k in ('source', 'numbers', 'shape', 'honest') if not j.get(k, True)) + f' {got["shape"] or ""} {j.get("why", "")} {got.get("failed", "")}', flush=True)
        if args.say:
            print(got.get('text', ''), '\n')
    good = [r for r in results if r['judged'].get('good') and not r['shape']]
    times = sorted(r['seconds'] for r in results)
    print(f'GOOD {len(good)} of {len(results)}; wrong numbers {sum(r["judged"].get("numbers") is False for r in results)}; wrong source {sum(r["judged"].get("source") is False for r in results)}; '
          f'seconds median {times[len(times) // 2]}, most {times[-1]}; this part ${spent(args)["dollars"]:.3f}')
    if loop := app.own_loop():
        loop.engine.close()


if __name__ == '__main__':
    main()
