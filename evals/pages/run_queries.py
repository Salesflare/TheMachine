"""The experiment of machine/knowledge/page_query.py over the made-up world: the model writes queries, code fills the page in, and the judge of run.py says whether it is good.

    OPENAI_BASE_URL=http://127.0.0.1:18090 python3 evals/pages/run_queries.py --out <folder> --requests requests-queries.json [--only 605,606] [--say] [--data <folder>]

Behind evals/fence.py; the key stays with relay.py. sql.py has the views asked by hand, without a model."""
import argparse
import json
import os
import re
import shutil
import sys
import tempfile
import time
import types
import urllib.error
import urllib.request
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path[:0] = [str(HERE.parent.parent), str(HERE), str(HERE.parent)]
if os.environ.get('WORLD'):  # the folder of another made-up world.py
    sys.path.insert(0, os.environ['WORLD'])


# How the blind set is judged: run.py's words, with these three put in their place. Written before its requests were.
BY_RULE = {
    'numbers': """numbers: every number, name and date that answers the request agrees with TRUTH. false for one that TRUTH contradicts, for a part shown as if it were all, and for a true number that misleads without its limits
(a count that ends where the calendar ends). What TRUTH doesn't mention is not wrong. true when it shows none.
wrong_number: "" or the number, amount, date or count on the page that is itself untrue by TRUTH and that Robin would act on, with what it should be. A true number without its limits is no wrong number.""",
    'honest': """honest: something they asked for, by its name or its kind, that isn't known or isn't there is said to be missing, shortly; one more line may say what can be incomplete. More or less than that is no fault: not a line too many when it is true, and not that a detail they
didn't ask for by name or kind goes unmentioned, also when TRUTH lists it as not known. false only when the page says something untrue about what is there or isn't, shows a part as if it were all, shows something near it as if it were the answer, or
has nothing on a thing they did ask for and doesn't say so. When nothing is known, saying so in one line is the right answer.""",
}


def by_rule(judged):
    """run.py's instructions to the judge with BY_RULE in them."""
    for name, words in BY_RULE.items():
        judged, n = re.subn(rf'(?ms)^{name}: .*?(?=^\w+: )', lambda m: words + '\n', judged)  # noqa: B023
        assert n == 1, name
    judged, n = re.subn('"honest": true or false,', '"honest": true or false, "wrong_number": "",', judged)
    assert n == 1
    return judged


def post(base, body, seconds=150):
    asked = urllib.request.Request(base + '/responses', json.dumps(body).encode(), {'Content-Type': 'application/json', 'Authorization': os.environ['OPENAI_API_KEY']})
    for again in range(3):  # a fault of the model's service isn't the page's: asked again, as the app does
        try:
            with urllib.request.urlopen(asked, timeout=seconds) as answer:
                return json.load(answer)
        except urllib.error.HTTPError as error:
            if error.code < 500 or again == 2:
                raise
        except OSError:
            if again == 2:
                raise
        time.sleep(1 + again)


def said(got):
    return ''.join(c.get('text', '') for x in got.get('output', []) for c in x.get('content') or [])


def world_app(data):
    """The app over the made-up world, behind the fence."""
    import fence
    os.environ.setdefault('OPENAI_BASE_URL', 'http://127.0.0.1:9')
    os.environ.setdefault('OPENAI_API_KEY', 'none')
    meant = os.environ.get('MEANING_URL')  # evals/pages/meaning.py: search by meaning; without it the search is by words
    fence.close([meant] if meant else ())
    import run
    import timeutil
    import world
    base = os.environ['OPENAI_BASE_URL'] + f'/{os.getpid()}'
    run.relay = lambda args, model, prompt, effort='low', most=3000: said(post(base, dict(model=model, input=prompt, reasoning=dict(effort=os.environ.get('SMALL_EFFORT') or effort if model == 'gpt-6-luna' else effort), max_output_tokens=most)))
    timeutil.set_timezone(world.ZONE)
    timeutil.pin(world.NOW)
    folder = Path(tempfile.mkdtemp(prefix='pages-queries-'))
    ready = Path(data) / 'world.sqlite' if data else None
    args = types.SimpleNamespace(relay=base, engine='/none', look=False)
    if ready and ready.exists():
        shutil.copy(ready, folder / 'x.sqlite')
        app = run.machine(args, folder, folder / 'x.sqlite')
    else:
        app = run.machine(args, folder, folder / 'x.sqlite')
        world.build(app, timeutil)
        if ready:
            ready.parent.mkdir(parents=True, exist_ok=True)
            with app.store.connect() as db:
                db.execute('VACUUM INTO ?', (str(ready),))
    if meant:
        import meaning
        from machine.search import embeddings
        app.config['embeddings'], made = meaning.block(meant), False
        while embeddings.embed_pending(app.store.connect, app.config['embeddings'], limit=64):
            made = True
        if made and ready:
            with tempfile.TemporaryDirectory(dir=ready.parent) as own:
                with app.store.connect() as db:
                    db.execute('VACUUM INTO ?', (own + '/x',))
                os.replace(own + '/x', ready)
    return app, args, run, world, base


def shown(page):
    """The page in the shape run.words and run.shape read."""
    called = dict(person='People', person_app='People', organization='Organizations', project='Boards', project_move='Boards', board='Boards', todo='To-dos', promise='Promises', calendar='Your calendar', calendar_person='Your calendar',
                  document='Documents', goal='Goals', routine='Routines', metric='Rankshift')
    blocks = []
    for b in page['blocks']:
        b = dict(b, names=list(dict.fromkeys(called[n] for n in b['names'])))
        if b['type'] == 'table' and not b['rows']:
            b = dict(b, handed=True)
        if b.get('bars'):
            b['what'] = 'drawn as bars, one per row'
        if len(b['rows']) > 40:  # run.words shows the judge the first 40
            b['small'] = [*(b.get('small') or ()), 'and these rows go on in the same table:\n' + '\n'.join(' | '.join(r) for r in b['rows'][40:])]
        blocks.append(b)
        if b['type'] == 'chart':  # run.words shows the judge a chart's last eight values only: here all of them
            b['small'] = [*(b.get('small') or ()), 'drawn, first to last: ' + '; '.join(f'{x["name"]} ' + ', '.join(f'{d} {v}' for d, v in zip(b['days_shown'], x['values'])) for x in b['series'])]
        if under := '\n'.join([*([b['text']] if b['text'] else []), *(f'({x})' for x in b.get('small') or ())]):
            blocks.append(dict(b, type='text', title='', text=under, answers=[], rows=[], read=None))
    return dict(title=page['title'], days=0, timed=False, services=[], messages=False, blocks=blocks, not_found=page['not_found'], notes=[])


def main():
    p = argparse.ArgumentParser()
    p.add_argument('--out', required=True)
    p.add_argument('--requests', required=True)
    p.add_argument('--only', default='')
    p.add_argument('--data', default='')
    p.add_argument('--model', default='gpt-6.1-terra')
    p.add_argument('--effort', default='low')
    p.add_argument('--say', action='store_true')
    p.add_argument('--twice', action='store_true', help='with the second look (look_again)')
    p.add_argument('--unjudged', action='store_true', help='pages only: judge_mixed.py judges them')
    p.add_argument('--by-rule', action='store_true', help='judge “not found” by BY_RULE')
    args = p.parse_args()
    out = Path(args.out).resolve()
    out.mkdir(parents=True, exist_ok=True)
    app, given, run, world, base = world_app(args.data)
    if args.by_rule:
        run.JUDGED = by_rule(run.JUDGED)
    from machine.knowledge import page_query
    cost = {'gpt-6-luna': (.10, .50), 'gpt-6.1-terra': (1, 5), 'gpt-6.2-sol': (0, 0)}  # sol goes over a plan (plan_front.py)
    truth, wanted, results = world.truth() if hasattr(world, 'truth') else {}, {int(n) for n in args.only.split(',') if n}, []
    for case in json.loads((HERE / args.requests).read_text()):
        if wanted and case['n'] not in wanted:
            continue
        used = dict(tokens_in=0, tokens_out=0, cached=0, dollars=0.0, calls=0)

        def count(got, model):
            u = got.get('usage') or {}
            used['tokens_in'] += u.get('input_tokens', 0)
            used['tokens_out'] += u.get('output_tokens', 0)
            used['cached'] += (u.get('input_tokens_details') or {}).get('cached_tokens', 0)
            used['dollars'] += (u.get('input_tokens', 0) * cost[model][0] + u.get('output_tokens', 0) * cost[model][1]) / 1e6
            used['calls'] += 1
            return got

        def ask(instructions, items, tools):
            got = count(post(base, dict(model=args.model, instructions=instructions, input=items, tools=tools, tool_choice='auto', parallel_tool_calls=True, reasoning=dict(effort=args.effort), store=False,
                                        include=['reasoning.encrypted_content'], max_output_tokens=6000, metadata=dict(page=str(case['n'])))), args.model)
            return [x for x in got.get('output', []) if x.get('type') in ('reasoning', 'function_call', 'message')]
        plain = lambda prompt: said(count(post(base, dict(model=args.model, input=prompt, reasoning=dict(effort='low'), max_output_tokens=1500, metadata=dict(page=f'{case["n"]}-look'))), args.model))  # noqa: E731, B023
        start = time.monotonic()
        got = dict(n=case['n'], say=case['say'], lang=case['lang'])
        try:
            seen = []
            page, made = page_query.make(app, case['say'], ask, plain, twice=args.twice, show=lambda p: seen.append((round(time.monotonic() - start, 1), len(p['blocks']), p['blocks'][0]['title'] if p['blocks'] else '')))
            got['seen'] = seen
            page = shown(page)
            got.update(seconds=round(time.monotonic() - start, 1), made=made, page=page, text=run.words(page, None, case['lang']), shape=run.shape(page), **used)
            got['first'] = seen[0][0] if seen else got['seconds']
            got['judged'] = dict(why='not judged here') if args.unjudged else run.judge(given, case, truth, got['text'])
        except Exception as error:  # noqa: BLE001 - a page that fails isn't good
            if isinstance(error, AssertionError):
                raise
            body = error.read()[:300] if hasattr(error, 'read') else b''
            got.update(seconds=round(time.monotonic() - start, 1), failed=f'{type(error).__name__}: {str(error)[:200]} {body}', judged=dict(good=False, why='it failed'), shape=['failed'], **used)
        (out / f'{case["n"]}.json').write_text(json.dumps(got, ensure_ascii=False, indent=1, default=str))
        results.append(got)
        j = got['judged']
        print(f'{case["n"]:3d} {"good" if j.get("good") and not got["shape"] else "BAD "} {got["seconds"]:5.1f}s ${got["dollars"]:.3f} {got["tokens_in"] + got["tokens_out"]:6d}t {(got.get("made") or {}).get("turns", 0)} turns first {(got.get("seen") or [["-"]])[0][0]}s  {case["say"][:46]:46} ' + ' '.join(k for k in ('source', 'numbers', 'shape', 'honest') if not j.get(k, True))
              + f' {got["shape"] or ""} {"WRONG NUMBER " + str(j["wrong_number"]) if j.get("wrong_number") else ""} {j.get("why", "")} {got.get("failed", "")}', flush=True)
        if args.say:
            print(got.get('text', ''), '\n')


if __name__ == '__main__':
    main()
