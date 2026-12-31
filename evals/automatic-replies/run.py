"""Automatic replies eval: does the app tell someone who left their organization from someone who is only away, in any language? The app's
own cutting, prompt and checks (machine/people/departures.py) on made-up mail; the model is asked with the eval's test key only.

Bar, set before the first run: 97% of what is called "left" is right, and 90% of those who left are found.

    OPENAI_BASE_URL=... OPENAI_API_KEY=... python3 evals/automatic-replies/run.py --model gpt-6-luna [--cases file.json] [--out results.json]
    python3 evals/automatic-replies/run.py --again results.json   # score kept replies again, no model

Where the app is and the key may not be (a work server), in halves: --prompts FILE there, `--ask FILE --out results.json` where the key
is (it loads no part of the app), --again results.json there."""
import argparse
import json
import os
import sys
import urllib.request
from collections import Counter
from pathlib import Path

HERE = Path(__file__).resolve().parent
ROOT = HERE.parent.parent
sys.path[:0] = [str(ROOT), str(ROOT / 'evals')]
CAP = 100_000  # tokens a run


def ask(model, prompts):
    used, replies = [0, 0], []
    for prompt in prompts:
        if sum(used) > CAP:
            sys.exit('The token cap is reached')
        request = urllib.request.Request(os.environ['OPENAI_BASE_URL'].rstrip('/') + '/responses', json.dumps({'model': model, 'input': prompt, 'reasoning': {'effort': 'low'}, 'store': False}).encode(),
                                         {'Authorization': os.environ['OPENAI_API_KEY'], 'Content-Type': 'application/json'})
        with urllib.request.urlopen(request, timeout=180) as response:
            found = json.loads(response.read())
        used = [used[0] + found['usage']['input_tokens'], used[1] + found['usage']['output_tokens']]
        replies.append(''.join(c.get('text', '') for o in found['output'] if o['type'] == 'message' for c in o['content']))
    return {'model': model, 'replies': replies, 'tokens': used}


def write(path, found):
    Path(path).write_text(json.dumps(found, ensure_ascii=False, indent=1), encoding='utf-8')


def main():
    p = argparse.ArgumentParser()
    p.add_argument('--model', default='gpt-6-luna')
    p.add_argument('--cases', default=str(HERE / 'replies.json'))
    p.add_argument('--prompts')
    p.add_argument('--ask')
    p.add_argument('--again')
    p.add_argument('--out')
    a = p.parse_args()
    if a.ask:
        return write(a.out, ask(a.model, json.loads(Path(a.ask).read_text(encoding='utf-8'))))
    import fence
    fence.close()
    from machine.people import departures
    cases = json.loads(Path(a.cases).read_text(encoding='utf-8'))
    cut = {c['id']: departures._own_text(c['subject'], c['body']) for c in cases}
    parts = [cases[at:at + departures.BATCH] for at in range(0, len(cases), departures.BATCH)]
    prompts = [departures.prompt([departures.item(n, f"{c['sender']['name']} <{c['sender']['email']}>", c['sent'], *cut[c['id']]) for n, c in enumerate(part, 1)]) for part in parts]
    if a.prompts:
        return write(a.prompts, prompts)
    found = json.loads(Path(a.again).read_text(encoding='utf-8')) if a.again else ask(a.model, prompts)
    tally, wrong, by_lang = Counter(), [], {}
    for part, reply in zip(parts, found['replies']):
        said = departures.answers(reply, range(1, len(part) + 1)) or {}
        for n, c in enumerate(part, 1):
            want, lang = c['expect'], by_lang.setdefault(c['lang'], Counter())
            if n not in said:
                tally['no answer'] += 1
                wrong.append(f"{c['id']}: no answer")
            state, day, instead = departures.judged(said[n], *cut[c['id']], c['sender']['email'], c['sent']) if n in said else ('other', None, [])
            kind = ('left' if state == 'left' else 'missed') if want['left'] else 'called left' if state == 'left' else 'kept out'
            tally[kind] += 1
            lang[kind] += 1
            if want.get('says') in ('away', 'other') and state != 'left':  # only the newest set says which of the two
                tally[f"{want['says']} right" if state == want['says'] else f"{want['says']} called {state}"] += 1
                if state != want['says']:
                    wrong.append(f"{c['id']}: {want['says']}, got {state}: {c['trap']}")
            if kind in ('missed', 'called left'):
                wrong.append(f"{c['id']}: {kind} ({state}), {c['trap']}: {said.get(n)}")
            if kind != 'left':
                continue
            who = [w for w in (want['successor'], *want.get('others', ())) if w]
            tally['day right' if day == want['last_day'] else 'day missed' if not day else 'day wrong'] += 1
            if day != want['last_day']:
                wrong.append(f"{c['id']}: last day {want['last_day']}, got {day}")
            right = {(w.get('email') or w.get('name') or '').casefold() for w in who}
            got = [(w.get('email') or w.get('name') or '').casefold() for w in instead]
            tally['named'] += bool(who)
            tally['named, first right'] += bool(who and got and got[0] in right)
            tally['somebody else named'] += any(g not in right for g in got)
            if bool(who) != bool(got) or any(g not in right for g in got):
                wrong.append(f"{c['id']}: to write to {who}, got {instead}")
    called = tally['left'] + tally['called left']
    print('\n'.join(wrong))
    print(f"{len(cases)} replies: called left {called}, of which right {tally['left']} = {tally['left'] / max(called, 1):.1%} (bar 97%); "
          f"found {tally['left']} of {tally['left'] + tally['missed']} = {tally['left'] / max(tally['left'] + tally['missed'], 1):.1%} (bar 90%)")
    print(dict(tally), 'tokens', found['tokens'], f"{sum(found['tokens']) / len(cases):.0f} a reply")
    print('by language (found/left, wrongly called): ' + ', '.join(f"{k} {v['left']}/{v['left'] + v['missed']}, {v['called left']}" for k, v in sorted(by_lang.items())))
    if a.out and not a.again:
        write(a.out, found)


if __name__ == '__main__':
    main()
