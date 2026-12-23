"""One real check of a provider at its own address, before it may run in our engine. A few tiny calls with made-up data:

    python3 evals/own-loop/check_provider.py openai gpt-6-luna --key-file FILE [--clip CLIP.wav] [--engine PROGRAM]
    python3 evals/own-loop/check_provider.py chatgpt [MODEL] [--config CONFIG.json] [--engine PROGRAM]
    python3 evals/own-loop/check_provider.py openclaw [MODEL] [--config CONFIG.json] [--engine PROGRAM]

It prints what passed, with the lines for CHECKED in machine/engine/route.py. The key is read from its file here, goes to the
provider only, and is never shown. `chatgpt` is the plan of the owner signed in to this app: only with their yes, on their own
computer, as the app does it (their main model and thinking level, three calls to it, nothing kept of the token). `openclaw` is the ChatGPT sign-in OpenClaw
keeps, which makes the calls (docs/models.md, "Through OpenClaw"): with the same yes. `sound` needs a clip in which a made-up sentence is said; every model we use for sound must hear it."""
import argparse
import json
import queue
import sys
import uuid
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent.parent
sys.path[:0] = [str(ROOT)]
import timeutil  # noqa: E402
from machine.engine import hearing, host  # noqa: E402
from machine.config import DEFAULT_CONFIG  # noqa: E402
from machine.engine.route import PROVIDERS, Route, signed_in, through_openclaw  # noqa: E402
from models import openclaw_model  # noqa: E402

SUBJECT = {'type': 'object', 'properties': {'about': {'type': 'string'}}, 'required': ['about']}
TOOLS = [{'name': 'mail', 'description': 'Mail about a subject.', 'parameters': SUBJECT}, {'name': 'events', 'description': 'Calendar events with a person.', 'parameters': SUBJECT}]
FOUND = {'mail': 'Robin: "Can you send the price of 12 chairs before Friday?"', 'events': 'Showroom visit with Robin, Thursday at 14:00.'}
SOUNDS = {'openai': ('gpt-4o-transcribe', 'gpt-transcribe')}  # voice input's and voice notes'; another provider's: hearing.HEARS
SECONDS = 180


def run(engine, way, message, **more):
    """(its last line, the names of its calls in each round, whether each answer said its tokens)"""
    name = uuid.uuid4().hex  # its own each time: the engine drops a start under the name of a run it is still clearing away
    lines, rounds, counted = queue.SimpleQueue(), [[]], []
    engine.start(name, {'route': way.told(), 'instructions': 'You help with mail and the calendar. Be brief.', 'items': [], 'message': message, 'tools': [],
                           'cache_key': 'check', 'max_output': 4000, 'seconds': SECONDS, 'stream': True, **more}, lines.put)
    while True:
        said = lines.get(timeout=SECONDS + 10)
        if said['type'] == 'asked':
            counted.append(bool((said.get('usage') or {}).get('input')))
            rounds.append([])
        elif said['type'] == 'call':
            rounds[-1].append(said['name'])
            engine.send({'type': 'result', 'run': name, 'call': said['call'], 'output': FOUND.get(said['name'], '')})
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


def plan(path, model, through=False):
    """The way to the owner's ChatGPT plan, for a call they asked for; None: not signed in, or not for this model. through: on the
    sign-in OpenClaw keeps."""
    config = json.loads(path.read_text())
    provider, _, main = str(openclaw_model(config) or '').partition('/')
    model = model or (main if provider == 'openai' else '')
    if not model:
        return None
    return through_openclaw(config, model) if through else signed_in(config, model, background=False)


def main(argv=None):
    ask = argparse.ArgumentParser()
    ask.add_argument('provider', choices=sorted([*PROVIDERS, 'chatgpt', 'openclaw']))
    ask.add_argument('model', nargs='?')
    ask.add_argument('--key-file', type=Path)
    ask.add_argument('--config', type=Path, default=DEFAULT_CONFIG)
    ask.add_argument('--clip', type=Path)
    ask.add_argument('--engine')
    a = ask.parse_args(argv)
    plans = a.provider in ('chatgpt', 'openclaw')
    if plans:
        way = plan(a.config, a.model, a.provider == 'openclaw')
        if not way:
            print(f'{a.provider}: no ChatGPT sign-in that may do this')
            return 1
        print(f'{way.model}, thinking {way.effort}')
    elif not (a.model and a.key_file):
        ask.error('a model and --key-file')
    else:
        api, address, _ = PROVIDERS[a.provider]
        way = Route(address, a.key_file.read_text().strip(), a.model, a.provider, api=api)
    engine, passed = host.Host([str(host.program({'engine': a.engine}))]), []
    checks = {'': lambda: tools(engine, way)}
    if a.provider != 'openclaw':  # its calls bring no search: the engine asks for none there
        checks['search'] = lambda: search(engine, way)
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
    did = {'': f'two tools at once and their results given back, with {way.model}', 'search': f'one look on the web with {way.model}', 'sound': 'one made-up clip, with every model we use for it'}
    # Where one address has the models of many, only this one was checked
    whole = a.provider in ('openai', 'anthropic', 'mistral', 'chatgpt', 'openclaw')
    for name in passed:
        entry = f'{a.provider} {name}' if name else a.provider if whole else f'{a.provider} {a.model}'
        print(f'    {entry!r}: {f"{timeutil.today()}: {did[name]}"!r},')
    return 0 if len(passed) == len(checks) else 1


if __name__ == '__main__':
    sys.exit(main())
