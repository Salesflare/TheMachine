"""One real check of a provider at its own address, before it may run in our engine. A few tiny calls with made-up data:

    python3 evals/own-loop/check_provider.py openai gpt-6-luna --key-file FILE [--clip CLIP.wav] [--engine PROGRAM]

It prints what passed, with the lines for CHECKED in machine/engine/route.py. The key is read from its file here, goes to the
provider only, and is never shown. `sound` needs a clip in which a made-up sentence is said; every model we use for sound must hear it."""
import argparse
import json
import queue
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent.parent
sys.path[:0] = [str(ROOT)]
import timeutil  # noqa: E402
from machine.engine import hearing, host  # noqa: E402
from machine.engine.route import PROVIDERS, Route  # noqa: E402

SUBJECT = {'type': 'object', 'properties': {'about': {'type': 'string'}}, 'required': ['about']}
TOOLS = [{'name': 'mail', 'description': 'Mail about a subject.', 'parameters': SUBJECT}, {'name': 'events', 'description': 'Calendar events with a person.', 'parameters': SUBJECT}]
FOUND = {'mail': 'Robin: "Can you send the price of 12 chairs before Friday?"', 'events': 'Showroom visit with Robin, Thursday at 14:00.'}
SOUNDS = {'openai': ('gpt-4o-transcribe', 'gpt-transcribe')}  # voice input's and voice notes'; another provider's: hearing.HEARS
SECONDS = 180


def run(engine, way, message, **more):
    """(its last line, the names of its calls in each round, whether each answer said its tokens)"""
    lines, rounds, counted = queue.SimpleQueue(), [[]], []
    engine.start('check', {'route': way.told(), 'instructions': 'You help with mail and the calendar. Be brief.', 'items': [], 'message': message, 'tools': [],
                           'cache_key': 'check', 'max_output': 4000, 'seconds': SECONDS, 'stream': True, **more}, lines.put)
    while True:
        said = lines.get(timeout=SECONDS + 10)
        if said['type'] == 'asked':
            counted.append(bool((said.get('usage') or {}).get('input')))
            rounds.append([])
        elif said['type'] == 'call':
            rounds[-1].append(said['name'])
            engine.send({'type': 'result', 'run': 'check', 'call': said['call'], 'output': FOUND.get(said['name'], '')})
        elif said['type'] == 'done':
            return said, [sorted(names) for names in rounds if names], all(counted)


def tools(engine, way):
    said, rounds, counted = run(engine, way, 'Make two calls at once: mail about chairs, and events with Robin. Then say who wants how many chairs, and when the visit is.', tools=TOOLS)
    if said['status'] != 'ok':
        return said['error'] or said['status']
    return '' if rounds == [['events', 'mail']] and '12' in said['text'] and counted else 'not two calls at once, a wrong answer, or no token counts'


def search(engine, way):
    said, _, _ = run(engine, way, 'Search the web once: in which year was the Eiffel Tower finished? The year and the address of the page you found it on.', search=True)
    if said['status'] != 'ok':
        return said['error'] or said['status']
    return '' if '1889' in said['text'] and 'http' in said['text'] else 'no year with a page'


def sound(way, clip):
    for model in SOUNDS.get(way.provider) or [hearing.HEARS[way.provider]]:
        try:
            if not hearing.written(Route(way.base_url, way.key, model, way.provider, api=way.api), clip.read_bytes(), clip.suffix[1:]):
                return f'{model}: nothing heard'
        except hearing.Failed as error:
            return f'{model}: {error}'
    return ''


def main(argv=None):
    ask = argparse.ArgumentParser()
    ask.add_argument('provider', choices=sorted(PROVIDERS))
    ask.add_argument('model')
    ask.add_argument('--key-file', type=Path, required=True)
    ask.add_argument('--clip', type=Path)
    ask.add_argument('--engine')
    a = ask.parse_args(argv)
    api, address, _ = PROVIDERS[a.provider]
    way = Route(address, a.key_file.read_text().strip(), a.model, a.provider, api=api)
    engine, passed = host.Host([str(host.program({'engine': a.engine}))]), []
    checks = {'': lambda: tools(engine, way), 'search': lambda: search(engine, way)}
    if a.clip and a.provider in hearing.HEARS:
        checks['sound'] = lambda: sound(way, a.clip)
    try:
        for name, check in checks.items():
            wrong = check()
            print(f'{name or "tools"}: {wrong or "passed"}')
            if not wrong:
                passed.append(name)
    finally:
        engine.close()
    did = {'': f'two tools at once and their results given back, with {a.model}', 'search': f'one look on the web with {a.model}', 'sound': 'one made-up clip, with every model we use for it'}
    # Where one address has the models of many, only this one was checked
    whole = a.provider in ('openai', 'anthropic', 'mistral')
    for name in passed:
        entry = f'{a.provider} {name}' if name else a.provider if whole else f'{a.provider} {a.model}'
        print(f'    {entry!r}: {f"{timeutil.today()}: {did[name]}"!r},')
    return 0 if len(passed) == len(checks) else 1


if __name__ == '__main__':
    sys.exit(main())
