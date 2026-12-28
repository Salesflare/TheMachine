"""A provider or address that none of us tested (route.CHECKED) proves itself on this Machine before our own engine works with it.

run() asks how much text its model takes at once, where the server says so, and then makes a few short calls with made-up words:
two tools at once and an answer from what they gave, streamed; on an address of the owner's own a text of LONG with a word at its
start, as some servers drop what doesn't fit without a word; a picture when its runs would be shown them; and one look on
the web where the provider has that. What it found is kept per model and address (known), so it is asked once. A Claude plan is
tried through the owner's own `claude` program, signed in by them, and once for all its models. What one costs, and
the most it may cost by itself: trial_price.py. `assistant openclaw off`, `lean` and `unused` do it for the models in use, and so does the check of a
newly chosen model while OpenClaw is off (account.check). While OpenClaw is on it runs by itself at a quiet moment
(machine/quiet_trial.py), and on a hosted Machine for a Claude plan only (claude_trial_worker in machine/app/workers.py)."""
from __future__ import annotations

import base64
import contextlib
import dataclasses
import hashlib
import json
import logging
import queue
import secrets
import struct
import time
import urllib.error
import urllib.parse
import urllib.request
import uuid
import zlib
from pathlib import Path

import chat_model
import models
from machine.models import key as model_key
import timeutil
from machine import openclaw_off
from machine.credentials.vault import write_private
from machine.engine import claude_program, trial_price

LOG = logging.getLogger('personal-assistant')
AT_HOME = 32_768  # Ollama takes this much memory for it at once, so no more than this where the owner set nothing
FILE = 'engine-trials.json'  # beside the database
LEAST = 32_000  # tokens a model must take at once: a run's own start is a third of it, and it is folded at 70%
LONG = 16_000  # tokens, about, of the text that shows whether all of it arrives: what the smallest one takes without folding it
SECONDS = 600  # for one call: a model at home reads LONG slowly
TRIES = 2  # a small model that fails once may still be good enough
WEB = 'api.openai.com'  # whose own web search a run may use (tools/search.py by)
SUBJECT = {'type': 'object', 'properties': {'about': {'type': 'string'}}, 'required': ['about']}
TOOLS = [{'name': 'mail', 'description': 'Mail about a subject.', 'parameters': SUBJECT}, {'name': 'events', 'description': 'Calendar events with a person.', 'parameters': SUBJECT}]
WHY = {
    'size': 'It doesn’t say how much text it takes at once. Set contextWindow for this model in the settings file that has its address.',
    'small': f'It takes less than {LEAST:,} tokens of text at once, and The Machine needs that much.',
    'forgets': f'It lost the start of a long text: the server takes less at once than its settings say. Give the model at least {LEAST:,} tokens of context.',
    'tools': 'It didn’t use the tools it was given and answer from what they said.',
    'no_tools': 'This model can’t use tools.',
    'stream': 'Its answer didn’t come word by word.',
    'dear': 'Testing it by itself would cost more than 10 cents.',
    'picture': 'It is set up as a model that reads pictures, but it didn’t read one.',
    'no_model': 'The provider doesn’t have this model, or not for this key.',
    'auth_failed': 'The provider refused the key.',
    'usage_limited': 'Its usage limit is reached.',
    'rate_limited': 'The provider said that there were too many requests.',
    'context_overflow': f'It takes less than {LEAST:,} tokens of text at once, and The Machine needs that much.',
    'sign_in': 'The `claude` program on this computer isn’t signed in to a Claude plan.',
    'no_program': 'The `claude` program isn’t on this computer.',
    'unreachable': 'It can’t be reached.',
    'no_way': 'The Machine doesn’t know how to reach this provider.',
    'timed_out': 'It took too long to answer.',
    'refused': 'The provider refused the request.'}


AFTER = ('forgets', 'stream', 'picture')  # what is asked once its tools worked
ANSWERS = ('tools', 'stream', 'forgets', 'picture')  # a wrong answer, which a good model gives now and then
PASSES_BY = ('usage_limited', 'rate_limited', 'timed_out', 'unreachable', 'auth_failed', 'sign_in', 'no_program')  # says nothing of the model: not kept


class Failed(Exception):
    """A key of WHY, or a code of the engine's."""


def why(code):
    return WHY.get(str(code), 'It gave no answer.')


# --- what was found, kept -------------------------------------------------------------------------------------------------


def _file(config):
    return Path((config or {}).get('database') or '~/.local/share/personal-assistant/events.sqlite').expanduser().with_name(FILE)


def _all(config):
    try:
        found = json.loads(_file(config).read_text(encoding='utf-8'))
        return found if isinstance(found, dict) else {}
    except (OSError, ValueError):
        return {}


def _name(way):
    """Of one model at one address: nothing of the key or the address can be read back from it."""
    return hashlib.sha256('\n'.join((way.api, way.base_url, '' if way.api == claude_program.API else way.model)).encode()).hexdigest()[:32]


def row(config, way):
    """What was kept of its last trial, passed or not; {} without one."""
    return _dict(_all(config).get(_name(way)))


def known(config, way):
    """This route as its trial found it: its real size, and the way it is best spoken to. None: never tried, or it failed."""
    found = _all(config).get(_name(way))
    if not isinstance(found, dict) or not found.get('ok'):
        return None
    skipped, found = 'search' in (found.get('skipped') or ()), fitted(way, found)
    if skipped and looked_beside(config, way):
        found = dataclasses.replace(found, passed=(*found.passed, 'search'))
    return found if (found.window or 0) >= LEAST else None  # the owner made it smaller since


def looked_beside(config, way):
    """The other model of this provider that looked on the web here, None without one. The look is OpenAI's own, the same for all its models: a dear one, for which
    it didn't fit in the money of a trial, needn't show it again."""
    return next((r.get('looked_with') or r.get('model') for r in _all(config).values() if isinstance(r, dict) and r.get('ok') and r.get('provider') == way.provider
                 and r.get('model') != way.model and 'search' in (r.get('passed') or ())), None) if _web(way) else None


def _web(way):
    return way.api == 'responses' and urllib.parse.urlsplit(way.base_url).hostname == WEB


def heard(config, way):
    """Whether this sound model at this address wrote down our made-up clip (hearing.learn)."""
    return _dict(_all(config).get(_name(way))).get('sound') is True


def fitted(way, found):
    """The route with what its server said of it (server). window None: nobody says how much it takes."""
    api = found.get('api') or way.api
    unsaid = not way.sized and way.api == 'completions'
    own = AT_HOME if unsaid and api == 'ollama' else way.window  # no more than a run usually gets (route.WINDOW), unless the owner says so
    window = None if unsaid and not found.get('window') and api != 'ollama' else min(filter(None, (found.get('window'), own)))
    # Ollama refuses a thinking level for a model that can't think, and thinks by itself where nothing is said
    effort = 'none' if api == 'ollama' and (found.get('thinks') is False or not way.effort) else way.effort
    return dataclasses.replace(way, api=api, window=window, effort=effort, passed=tuple(found.get('passed') or ()))


def keep(config, way, found):
    rows = _all(config)
    rows[_name(way)] = {'at': timeutil.now(), 'provider': way.provider, 'model': way.model, **found}
    write_private(_file(config), (json.dumps(rows, indent=1) + '\n').encode())


# --- how much it takes ----------------------------------------------------------------------------------------------------


def _get(way, address, body=None):
    """A page of its server as data, or None. The key goes only to the address the owner set (address is on the same server)."""
    call = urllib.request.Request(address, data=json.dumps(body).encode() if body else None, headers={
        **({'Authorization': 'Bearer ' + way.key} if way.key else {}), **way.headers, 'Content-Type': 'application/json', 'User-Agent': 'the-machine'})
    try:
        with model_key._open(call, timeout=15) as response:
            return json.loads(response.read(20_000_000))
    except (OSError, ValueError) as error:
        if isinstance(error, urllib.error.HTTPError):
            error.close()
        return None


def _number(*values):
    return next((v for v in values if type(v) is int and v > 0), None)


def server(way):
    """{'window', 'api', 'thinks'}: what its own server says of this model, each only when it does.
    Read from Ollama's /api/show, vLLM's max_model_len, llama.cpp's /props, LM Studio's list, and the context length in a
    provider's list of models (Mistral, OpenRouter). What a model was made for (n_ctx_train) isn't what a server gives it."""
    root = way.base_url.rstrip('/').removesuffix('/v1').removesuffix('/api')
    if way.api == 'ollama' or way.api == 'completions' and 'version' in (_dict(_get(way, root + '/api/version')) or {}):
        shown = _dict(_get(way, root + '/api/show', {'model': way.model}))
        if shown:
            can, info = shown.get('capabilities'), _dict(shown.get('model_info'))
            if isinstance(can, list) and 'tools' not in can:
                raise Failed('no_tools')
            most = _number(*(v for k, v in info.items() if str(k).endswith('.context_length')))
            return {'api': 'ollama', **({'window': most} if most else {}), **({'thinks': 'thinking' in can} if isinstance(can, list) else {})}
    if way.api not in ('completions', 'mistral', 'openrouter', 'responses'):
        return {}
    rows = _dict(_get(way, way.base_url.rstrip('/') + '/models')).get('data')
    row = next((r for r in rows if isinstance(r, dict) and way.model in (r.get('id'), *(r.get('aliases') or ()))), {}) if isinstance(rows, list) else {}
    window, here = _number(row.get('max_model_len'), row.get('max_context_length'), row.get('context_length')), 'max_model_len' in row
    price = {}
    with contextlib.suppress(TypeError, ValueError):  # OpenRouter's, in dollars per token
        price = {'price': {'input': float(_dict(row.get('pricing'))['prompt']) * 1e6, 'output': float(_dict(row.get('pricing'))['completion']) * 1e6}} if row.get('pricing') else {}
    if not window and way.api == 'completions':
        window = _number(_dict(_dict(_get(way, root + '/props')).get('default_generation_settings')).get('n_ctx'))
        here = bool(window)
    if not window and way.api == 'completions':
        listed = _dict(_get(way, root + '/api/v1/models')).get('models')
        loaded = [i for m in listed if isinstance(m, dict) and way.model in (m.get('key'), m.get('id')) for i in m.get('loaded_instances') or ()] if isinstance(listed, list) else []
        window = _number(*(_dict(_dict(i).get('config')).get('context_length') for i in loaded))
        here = bool(window)
    return {**({'window': window} if window else {}), **({'here': True} if here else {}), **price}


def _dict(value):
    return value if isinstance(value, dict) else {}


# --- the calls ------------------------------------------------------------------------------------------------------------


def ask(until, way, message, tools=(), given=None, tokens=700, rounds=1, **more):
    """(its words, the tools it called, whether its words came in pieces). Raises Failed. tokens: about what it reads in each of its rounds."""
    engine, seconds, purse = until.engine, until.left(), until.purse
    if seconds <= 0:
        raise Failed('timed_out')
    most = purse.answer(tokens, rounds)
    if not most:
        raise Failed('dear')
    name, lines, called, pieces, began = 'trial-' + uuid.uuid4().hex, queue.SimpleQueue(), [], 0, time.monotonic()
    engine.start(name, {'route': {**way.told(), 'sees': False, 'pictures': True}, 'instructions': 'You help with mail and the calendar. Be brief.', 'items': [], 'message': message,
                        'tools': list(tools), 'cache_key': 'machine-trial', 'max_output': most, 'seconds': seconds, 'rounds': rounds if purse.rate else 6, 'tries': 2, 'stream': True, **more}, lines.put)
    while True:
        try:
            said = lines.get(timeout=max(0, seconds + 5 - (time.monotonic() - began)))
        except queue.Empty:
            engine.send({'type': 'stop', 'run': name})
            raise Failed('timed_out') from None
        if said['type'] == 'asked':
            usage = said.get('usage') or ({} if said.get('error') else {'input': tokens, 'output': most})  # it doesn't say: the most it can be
            purse.used(usage.get('input') or 0, usage.get('output') or 0)
        elif said['type'] == 'text':
            pieces += 1
        elif said['type'] == 'call':
            called.append(said['name'])
            engine.send({'type': 'result', 'run': name, 'call': said['call'], 'output': (given or {}).get(said['name'], 'No such tool.')})
        elif said['type'] == 'done':
            if said['status'] != 'ok':
                raise Failed(said.get('error') or said['status'])
            if said.get('cut') and most < trial_price.MOST:  # it had more to say than there was money for: no verdict
                raise Failed('dear')
            return said.get('text') or '', called, pieces > 1


class Until:
    """An engine whose calls together end by a moment, and cost no more than its purse has."""

    def __init__(self, engine, seconds, purse=None):
        self.engine, self.at, self.purse = engine, time.monotonic() + seconds, purse or trial_price.Purse()

    def left(self):
        return min(SECONDS, self.at - time.monotonic())


def _tools(engine, way):
    chairs, hour = 11 + secrets.randbelow(80), 13 + secrets.randbelow(6)  # nothing it can know or guess
    given = {'mail': f'Robin: "Can you send the price of {chairs} chairs before Friday?"', 'events': f'Showroom visit with Robin, Thursday at {hour}:30.'}
    said, called, streamed = ask(engine, way, 'Look up mail about chairs and events with Robin, both at once. Then say in one sentence how many chairs Robin wants and '
                                 'at what time the visit is, on the 24-hour clock.', TOOLS, given, rounds=3)
    if not {'mail', 'events'} <= set(called) or str(chairs) not in said or f'{hour}:30' not in said:
        raise Failed('tools')
    if not streamed:
        raise Failed('stream')


def _long(engine, way, keep=(0, 0)):
    size = engine.purse.text(LONG, keep)
    if size < 1_000:
        raise Failed('dear')  # shorter than that it shows nothing
    word = 'KITE-' + str(1000 + secrets.randbelow(9000))
    line = 'Item {}: the blue folder is on the second shelf, next to the window.\n'
    said, _, _ = ask(engine, way, f'The code word is {word}.\n\n' + ''.join(line.format(n) for n in range(size // 18)) + '\nWhat is the code word at the very start? Say only that.', tokens=size)
    if word not in said:
        raise Failed('forgets')


def _picture(engine, way):
    """Whether it sees anything at all: two pictures of one color each, one after the other. Where things are in a picture, small models that do see get wrong."""
    colors = {'red': (220, 0, 0), 'green': (0, 150, 0), 'blue': (0, 0, 220), 'yellow': (250, 220, 0)}
    part = lambda kind, data: struct.pack('>I', len(data)) + kind + data + struct.pack('>I', zlib.crc32(kind + data))  # noqa: E731
    for name in sorted(colors, key=lambda _: secrets.randbelow(1000))[:2]:
        png = (b'\x89PNG\r\n\x1a\n' + part(b'IHDR', struct.pack('>IIBBBBB', 200, 200, 8, 2, 0, 0, 0))
               + part(b'IDAT', zlib.compress((b'\0' + bytes(colors[name]) * 200) * 200)) + part(b'IEND', b''))
        said, _, _ = ask(engine, way, 'Which color is this picture: red, green, blue or yellow? One word.', images=['data:image/png;base64,' + base64.b64encode(png).decode()], tokens=1_200)
        if [color for color in colors if color in said.lower()] != [name]:
            raise Failed('picture')


def _search(engine, way):
    said, _, _ = ask(engine, way, 'Search the web once: in which year was the Eiffel Tower finished? The year and the address of the page you found it on.', search=True, tokens=trial_price.WEB[0])
    if '1889' not in said or 'http' not in said:
        raise Failed('search')


def run(config, way, engine=None, reads_pictures=None, seconds=3 * SECONDS, by_itself=False):
    """None when our engine may work with this route from now on, else the code of what failed (why). by_itself: nobody asked for it, so it costs
    no more than trial_price.LIMIT; what was left out for that is kept as `skipped`."""
    from machine.engine import host, route as routes  # noqa: PLC0415 - known() is read by every look at a route
    began, home, given = time.monotonic(), not way.kind() or way.kind() == 'ollama', engine
    sees = routes.reads_pictures(config, way) if reads_pictures is None else reads_pictures  # as its runs will be shown them
    try:
        found = server(way)
        tried = fitted(way, found)
        if not tried.window:
            raise Failed('size')
        if tried.window < LEAST:
            raise Failed('small')
        on_claude = way.api == claude_program.API
        purse = trial_price.Purse(trial_price.rate(way, found, routes.settings(config), routes.at_home(way.base_url), on_claude) if by_itself else None)
        engine, passed, skipped = Until(engine or (claude_program if on_claude else host).of(config), seconds, purse), [], []
        long = lambda *of: _long(*of, keep=(1_200, 600) if sees else (0, 0))  # noqa: E731 - the two pictures come after it
        for check in filter(None, (_tools, long if home else None, _picture if sees else None)):
            wrong = None
            for number in range(TRIES):
                try:
                    check(engine, tried)
                    break
                except Failed as failed:
                    if wrong and str(failed) == 'dear':  # no money for a second try
                        raise wrong from None
                    if str(failed) not in ANSWERS or number + 1 == TRIES:
                        raise
                    wrong = failed
        if sees:
            passed.append('pictures')
        if on_claude or _web(way):
            if not purse.looks():
                skipped.append('search')
                # On the same key and address, with what is left of the same money
                small = dataclasses.replace(tried, model=models.SMALL_MODELS.get(way.provider) or tried.model)
                purse.rate = trial_price.rate(small, {}, {}, False)
                if small.model != tried.model and not looked_beside(config, way) and purse.looks():
                    with contextlib.suppress(Failed):  # then it stays skipped, until another model of theirs looked
                        _search(engine, small)
                        skipped.remove('search')
                        passed.append('search')
                        found = {**found, 'looked_with': small.model}  # said in Settings
            else:
                with contextlib.suppress(Failed):  # without it its runs only don't look on the web by themselves
                    _search(engine, tried)
                    passed.append('search')
    except (Failed, OSError, RuntimeError) as error:
        code = {'connection_error': 'unreachable'}.get(str(error), str(error)) if isinstance(error, Failed) else 'sign_in' if way.api == claude_program.API else 'engine'
        LOG.info('provider trial failed provider=%s code=%s seconds=%d', way.provider, code, time.monotonic() - began)
        if code == 'no_model' and way.api == claude_program.API and (other := routes.on_claude(config, way.provider, way.model)).model != way.model:
            return run(config, other, given, reads_pictures, seconds, by_itself)  # the plan has another one, which does the work then
        if code in WHY and code not in PASSES_BY:  # what will be so again tomorrow; a trial that once passed stays
            if not known(config, way):
                keep(config, way, {'ok': False, 'why': code})
        return code
    keep(config, way, {'ok': True, 'passed': passed, **({'skipped': skipped} if skipped else {}), **found})
    LOG.info('provider trial passed provider=%s seconds=%d', way.provider, time.monotonic() - began)
    return None


def check(config, ref, provider_entry=None, key=None, seconds=60, engine=None):
    """{'ok', 'code', 'tools'}: the same for a key or an address the owner just typed, before anything of it is saved. ref: `openai/gpt-...`.
    `claude-cli/claude-...`: the owner's plan, no key and no entry. provider_entry: as in openclaw.json's models.providers (baseUrl, api, models); key: in memory only, on its way to that provider.
    code: one of WHY or of the engine's, never the provider's words; None when it passed. Raises nothing. An address of the
    owner's own may need more than a minute: it reads a long text. Once the same model and address are saved, passed() says yes."""
    from machine.engine import route as routes, thinking  # noqa: PLC0415 - it imports this module
    provider, _, model = str(ref or '').partition('/')
    try:
        if not provider_entry and not key and chat_model.claude_code(config or {}, ref):
            way = routes.on_claude(config, provider, model)
            failed = run(config, way, engine, seconds=seconds) if way else 'no_program'
            return {'ok': not failed, 'code': failed, 'tools': not failed or failed in AFTER}
        if provider_entry:
            way = routes.own_entry(openclaw_off.ai(config), routes.settings(config), {**provider_entry, **({'apiKey': key} if key else {})}, provider, model)
        else:
            api, address, _ = routes.PROVIDERS[provider]
            way = routes.Route(address, key or '', model, provider, effort=thinking.effort(config, provider, model, None, api), api=api)
        image = next(('image' in (m.get('input') or ()) for m in provider_entry.get('models') or [] if m.get('id') == model), False) if provider_entry else None
        failed = run(config, way, engine, image, seconds) if way and model else 'no_way'
    except (KeyError, TypeError, ValueError, AttributeError):  # not a provider we know, or not an entry OpenClaw would take
        failed = 'no_way'
    return {'ok': not failed, 'code': failed, 'tools': not failed or failed in AFTER}


def passed(config, ref):
    """Whether our engine may work with this model as it is saved now: one of us checked its provider, or it passed here."""
    from machine.engine import route as routes  # noqa: PLC0415
    return routes.route(config, *str(ref).split('/', 1)) is not None
