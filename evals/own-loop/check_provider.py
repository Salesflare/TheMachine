"""One real check of a provider at its own address, before it may run in our engine. A few tiny calls with made-up data:

    python3 evals/own-loop/check_provider.py openai gpt-6-luna --key-file FILE [--clip CLIP.wav] [--engine PROGRAM]
    python3 evals/own-loop/check_provider.py chatgpt [MODEL] [--config CONFIG.json] [--engine PROGRAM]
    python3 evals/own-loop/check_provider.py openclaw [MODEL] [--config CONFIG.json] [--engine PROGRAM]

It prints what passed, with the lines for CHECKED in machine/engine/route.py. The key is read from its file here, goes to the
provider only, and is never shown. `chatgpt` is the plan of the owner signed in to this app: only with their yes, on their own
computer, as the app does it (their main model and thinking level, three calls to it, nothing kept of the token). `openclaw` is the ChatGPT sign-in OpenClaw
keeps, which makes the calls (docs/models.md, "Through OpenClaw"): with the same yes. `--pictures` shows it made-up pictures with a
number in each: one, three, one in a tool's answer where that can hold one, and one as big as we send. `--deep` asks for a long answer that has to come in
pieces and whole, one that is cut off at a length limit, a model that isn't there and a wrong key. `--limit` provokes a real limit:
on OpenRouter an answer that may cost more than the key has left (refused, so free), elsewhere call after call until the provider
says it is enough, so only on a free key. `sound` needs a clip in which a made-up sentence is said; every model we use for sound must hear it."""
import argparse
import base64
import dataclasses
import json
import os
import queue
import re
import secrets
import struct
import sys
import uuid
import zlib
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent.parent
sys.path[:0] = [str(ROOT)]
import timeutil  # noqa: E402
from machine.engine import hearing, host, thinking  # noqa: E402
from machine.engine.tools import documents  # noqa: E402
from machine.config import DEFAULT_CONFIG  # noqa: E402
from machine.engine.route import PROVIDERS, Route, signed_in, through_openclaw  # noqa: E402
from models import openclaw_model  # noqa: E402

SUBJECT = {'type': 'object', 'properties': {'about': {'type': 'string'}}, 'required': ['about']}
TOOLS = [{'name': 'mail', 'description': 'Mail about a subject.', 'parameters': SUBJECT}, {'name': 'events', 'description': 'Calendar events with a person.', 'parameters': SUBJECT}]
FOUND = {'mail': 'Robin: "Can you send the price of 12 chairs before Friday?"', 'events': 'Showroom visit with Robin, Thursday at 14:00.'}
SOUNDS = {'openai': ('gpt-4o-transcribe', 'gpt-transcribe')}  # voice input's and voice notes'; another provider's: hearing.HEARS
SECONDS = 180
PLAIN = 'Do what is asked.'
MOST = 4000  # tokens of one answer; some providers refuse a call that could cost more than is left on the key
USED = []  # (input tokens, output tokens, seconds to the first word) of each call


def run(engine, way, message, shown=None, sees=False, **more):
    """(its last line, the names of its calls in each round, whether each answer said its tokens)"""
    shown = shown or {}
    name, pieces = uuid.uuid4().hex, 0  # its own each time: the engine drops a start under the name of a run it is still clearing away
    lines, rounds, counted = queue.SimpleQueue(), [[]], []
    engine.start(name, {'route': {**way.told(), 'sees': sees, 'pictures': True}, 'instructions': 'You help with mail and the calendar. Be brief.', 'items': [], 'message': message, 'tools': [],
                           'cache_key': 'check', 'max_output': MOST, 'seconds': SECONDS, 'stream': True, **more}, lines.put)
    while True:
        said = lines.get(timeout=SECONDS + 10)
        if said['type'] == 'text':
            pieces += 1
        elif said['type'] == 'asked':
            used = said.get('usage') or {}
            counted.append(bool(used.get('input')))
            USED.append((used.get('input') or 0, used.get('output') or 0, (said.get('first_ms') or 0) / 1000))
            rounds.append([])
        elif said['type'] == 'call':
            rounds[-1].append(said['name'])
            engine.send({'type': 'result', 'run': name, 'call': said['call'], 'output': FOUND.get(said['name'], ''), 'images': shown.get(said['name'], [])})
        elif said['type'] == 'done':
            said['pieces'] = pieces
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


# Which of its seven bars a digit has: top, left and right above, middle, left and right below, bottom
BARS = {'0': '1110111', '1': '0010010', '2': '1011101', '3': '1011011', '4': '0111010', '5': '1101011', '6': '1101111', '7': '1010010', '8': '1111111', '9': '1111011'}


def picture(number, wide=640, high=240, noise=0):
    """A PNG with this number in large digits, as a data address. noise: bytes of it under the digits, to make it big."""
    size, rows = 20, [bytearray(b'\xff' * wide * 3) for _ in range(high)]
    for place, digit in enumerate(number):
        x = 40 + place * 100
        for bar, (left, top, w, h) in enumerate(((0, 0, 3, 1), (0, 0, 1, 4), (2, 0, 1, 4), (0, 3, 3, 1), (0, 3, 1, 4), (2, 3, 1, 4), (0, 6, 3, 1))):
            if BARS[digit][bar] == '1':
                for y in range(30 + top * size, 30 + (top + h) * size):
                    rows[y][(x + left * size) * 3:(x + (left + w) * size) * 3] = bytes(w * size * 3)
    for y in range(200, 200 + -(-noise // (wide * 3))):
        rows[y][:] = os.urandom(wide * 3)
    part = lambda kind, data: struct.pack('>I', len(data)) + kind + data + struct.pack('>I', zlib.crc32(kind + data))  # noqa: E731
    data = b'\x89PNG\r\n\x1a\n' + part(b'IHDR', struct.pack('>IIBBBBB', wide, high, 8, 2, 0, 0, 0)) + part(b'IDAT', zlib.compress(b''.join(b'\0' + r for r in rows))) + part(b'IEND', b'')
    if len(data) > documents.PICTURE or max(documents.sides(data)) > documents.SIDE:
        raise SystemExit('the picture is bigger than a run sends')
    return 'data:image/png;base64,' + base64.b64encode(data).decode()


def holds(way):
    """Whether a tool's answer can hold a picture on this way; on the others the model is told that it can't be shown one."""
    return way.api in ('responses', 'messages', 'chatgpt', 'openclaw')


def pictures(engine, way):
    number = lambda: str(secrets.randbelow(9000) + 1000)  # noqa: E731
    one, three, read, big = number(), [number() for _ in range(3)], number(), number()
    look = [{'name': 'look', 'description': 'Opens the picture on the desk.', 'parameters': {'type': 'object', 'properties': {}}}]
    for what, wanted, message, more in (
            ('one', [one], 'Which number is in the picture? Only the number.', {'images': [picture(one)]}),
            ('three', three, 'Which number is in each picture, in their order? Only the numbers.', {'images': [picture(n) for n in three]}),
            ('from a tool', [read], 'Open the picture on the desk with look. Which number is in it? Only the number.', {'tools': look, 'shown': {'look': [picture(read)]}, 'sees': True}),
            ('big', [big], 'Which number is at the top left of the picture? Only the number.', {'images': [picture(big, documents.SIDE, 400, 3_600_000)]})):
        if what == 'from a tool' and not holds(way):
            continue
        said, _, _ = run(engine, way, message, **more)
        found = [said['text'].find(n) for n in wanted] if said['status'] == 'ok' else [-1]
        if min(found) < 0 or found != sorted(found):
            return f"{what}: {f"{said['text'][:60]!r} for {wanted}" if said['status'] == 'ok' else said['error'] or said['status']}"
    return ''


def long(engine, way):
    said, _, _ = run(engine, way, 'Write the whole numbers from 1 to 400, separated by commas. All of them, nothing else.', instructions=PLAIN, max_output=MOST)
    if said['status'] != 'ok':
        return said['error'] or said['status']
    if said.get('cut') or [int(n) for n in re.findall(r'\d+', said['text'])] != list(range(1, 401)):
        return 'not whole'
    return '' if said['pieces'] >= 10 else f"only {said['pieces']} pieces"


def cut(engine, way):
    said, _, _ = run(engine, way, 'Write the whole numbers from 1 to 4000, separated by commas. All of them, nothing else.', instructions=PLAIN, max_output=600)
    return '' if said['status'] == 'ok' and said.get('cut') or said.get('error') == 'cut' else f"{said['status']} {said.get('error')}, not cut off: ...{said['text'][-60:]!r}"


def fails(engine, way, code, **more):
    said, _, _ = run(engine, way, 'Say yes.', tries=1, **more)
    return '' if said.get('error') == code else f"{said['status']} {said.get('error')} instead of {code}"


def limit(engine, way):
    if way.provider == 'openrouter':
        return fails(engine, way, 'usage_limited', max_output=128_000)
    for number in range(60):
        said, _, _ = run(engine, way, 'Say yes.', tries=1, max_output=200)
        if said.get('error') in ('rate_limited', 'usage_limited'):
            print(f"    {said['error']} after {number} calls")
            return ''
    return 'no limit in 60 calls'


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
    ask.add_argument('--pictures', action='store_true')
    ask.add_argument('--deep', action='store_true')
    ask.add_argument('--limit', action='store_true')
    ask.add_argument('--only', help='names of checks with a comma between, `tools` for the first')
    ask.add_argument('--most', type=int, default=MOST, help='tokens of one answer')
    ask.add_argument('--engine')
    a = ask.parse_args(argv)
    globals()['MOST'] = a.most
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
        way = Route(address, a.key_file.read_text().strip(), a.model, a.provider, effort=thinking.effort({}, a.provider, a.model, None, api), api=api)
    engine, passed = host.Host([str(host.program({'engine': a.engine}))]), []
    checks = {'': lambda: tools(engine, way)}
    if a.provider != 'openclaw':  # its calls bring no search: the engine asks for none there
        checks['search'] = lambda: search(engine, way)
    if a.pictures:
        checks['pictures'] = lambda: pictures(engine, way)
    if a.deep:
        checks |= {'long': lambda: long(engine, way), 'cut': lambda: cut(engine, way),
                   'gone': lambda: fails(engine, dataclasses.replace(way, model='nobody/nothing-9' if a.provider == 'openrouter' else 'nothing-9'), 'no_model'),
                   'key': lambda: fails(engine, dataclasses.replace(way, key='made-up-key'), 'auth_failed')}
    if a.limit:
        checks['limit'] = lambda: limit(engine, way)
    if a.clip and a.provider in hearing.HEARS:
        checks['sound'] = lambda: sound(way, a.clip)
    if a.only:
        checks = {name: check for name, check in checks.items() if (name or 'tools') in a.only.split(',')}
    try:
        for name, check in checks.items():
            wrong = check()
            print(f'{name or "tools"}: {wrong or "passed"}', [f'{i} in, {o} out, {s:.1f} s' for i, o, s in USED], flush=True)
            USED.clear()
            if not wrong:
                passed.append(name)
    finally:
        engine.close()
    did = {'': f'two tools at once and their results given back, with {way.model}', 'search': f'one look on the web with {way.model}', 'pictures': f'one, three{", one in a tool answer" if holds(way) else ""} and a big one with {way.model}', 'sound': 'one made-up clip, with every model we use for it'}
    # Where one address has the models of many, only this one was checked
    whole = a.provider in ('openai', 'anthropic', 'mistral', 'chatgpt', 'openclaw')
    for name in passed:
        if name not in did:
            continue
        entry = f'{a.provider} {name}' if name else a.provider if whole else f'{a.provider} {a.model}'
        print(f'    {entry!r}: {f"{timeutil.today()}: {did[name]}"!r},')
    return 0 if len(passed) == len(checks) else 1


if __name__ == '__main__':
    sys.exit(main())
