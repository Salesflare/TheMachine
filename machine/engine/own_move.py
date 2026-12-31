"""An installed Machine takes its AI over from OpenClaw (`assistant openclaw unused`, machine/openclaw_switch.py): which models, with the
keys and addresses the owner gave for them there. Into the place a Machine without OpenClaw has them (ai/ beside config.json: settings.json
in the format of OpenClaw's file, one 0600 file per key), which `ai_settings` in config.json names from then on (openclaw_off.ai).

OpenClaw's files are only read and it keeps its own copy. A sign-in never comes along: two programs can't share one, so a ChatGPT plan
is signed in to here and a Claude plan stays with its own `claude` program. What isn't about the model stays in OpenClaw's folder and is
still read there: the assistant's notes and skills, the rules for its tools, and the tool servers with their keys (KEEP, lost)."""
import dataclasses
import functools
import importlib
import json
import os
import re
from pathlib import Path

import chat_model
import model_fallback
import models
import onboarding
from machine import claude_signin, openclaw_off, own_place
from machine.credentials import openclaw_side, own_chatgpt
from machine.credentials.vault import write_private
from machine.engine import account, hearing, own_ai, route
from machine.engine.tools import owner_settings

ENGINE = {'own_loop': True, 'own_loop_browser': True, 'own_loop_kinds': list(own_place.KINDS)}  # nobody else does the work then
NAMES = (openclaw_off.FLAG, openclaw_off.AI, *ENGINE)  # what the switch changes in config.json, and puts back
# What is read of these parts, here and in machine/models/direct.py, chat_model.py, answer_size.py: the rest could hold a key of something else
DEFAULTS = ('model', 'models', 'modelPolicy', 'thinkingDefault', 'imageModel', 'contextTokens')
AGENT, PARAMS = ('id', 'default', 'model', 'thinkingDefault', 'contextTokens'), ('thinking', 'authRequirement')
ENTRY = ('baseUrl', 'api', 'authHeader')
ROW = ('id', 'name', 'api', 'reasoning', 'input', 'contextWindow', 'contextTokens', 'maxTokens', 'compat', 'cost')
GOES_ON = 'goes_on_without'  # in our file: the owner knows that OpenClaw's folder is gone (without)
RULES = 'tool_rules'  # in our file: OpenClaw's had rules for tools, so without it nobody knows them any more
STAYS = 'In OpenClaw only The Machine’s plugin is turned off. Its own AI, keys, tools and files stay as they are.'
KEEP = 'Keep OpenClaw’s folder ({}). The Machine still reads your assistant’s notes and skills, its rules for tools and your tool servers there. OpenClaw itself may stop.'


class Refused(Exception):
    """In plain words; OpenClaw stays in use."""


@dataclasses.dataclass
class Taken:
    settings: dict
    keys: dict = dataclasses.field(default_factory=dict, repr=False)  # {file: key}
    tries: list = dataclasses.field(default_factory=list)  # (provider, model), one for each key, header and plan: each is asked one question before the switch
    left: list = dataclasses.field(default_factory=list)  # models that can't come along
    sound: list = dataclasses.field(default_factory=list)  # speech models the owner listed: they come along, and are tried when they are first needed


def here(config):
    """Whether this Machine is the owner's own: on a hosted one the hosting service keeps the AI in OpenClaw's file."""
    return not str(config.get('manage_url') or '').startswith('https://')


def folder(path):
    return Path(path).expanduser().absolute().parent / own_place.AI


def on_plan(config, ref):
    """Whether OpenClaw uses the owner's ChatGPT plan for this model, or The Machine's own sign-in to it does."""
    ref = ref.partition('@')[0]
    if ref.partition('/')[0] != 'openai' or models.key_configured(config, ref) or route.stored(config, route.theirs(config), 'openai', route.PROVIDERS['openai'][2]):
        return False
    entry = _part(route.theirs(config), 'models', 'providers', 'openai')
    named = _part(route.theirs(config), 'auth', 'profiles').values()
    return not entry.get('baseUrl') and bool(own_chatgpt.status(config).get('signed_in') or any(
        of == 'openai' and kind == 'oauth' for of, kind, _ in openclaw_side.profile_routes(config))
        or any(isinstance(p, dict) and p.get('provider') == 'openai' and p.get('mode') in ('oauth', 'token') for p in named))


def plan_of(config, ref):
    """'claude' or 'chatgpt' for a model that one of the owner's plans pays for."""
    return 'claude' if chat_model.claude_code(config, ref) else 'chatgpt' if on_plan(config, ref) else None


def signed_in(config, plan):
    """Whether this computer has a sign-in to that plan that The Machine can use by itself."""
    if plan == 'claude':
        return bool((claude_signin.read(config) or {}).get('signed_in'))
    said = own_chatgpt.status(config)
    return bool(said.get('signed_in') and said.get('background'))


def _part(value, *names):
    for name in names:
        value = value.get(name) if isinstance(value, dict) else None
    return value if isinstance(value, dict) else {}


def take(config, used, place):
    """Taken, for the models work here runs on (openclaw_switch.used_models), their fallbacks and those for pictures. Writes nothing."""
    theirs = route.theirs(config)
    defaults, agents = _part(theirs, 'agents', 'defaults'), _part(theirs, 'agents')
    entries = _part(theirs, 'models', 'providers')
    out, providers, files = Taken({}), {}, []
    main, more = model_fallback.configured(config)
    beside = [f'{models.INCLUDED}/{row["id"]}' for row in _part(entries, models.INCLUDED).get('models') or [] if isinstance(row, dict) and row.get('id')][:1]
    comes, asks, ready = set(), set(), functools.cache(lambda plan: signed_in(config, plan))

    def kept(provider, value):
        """A key in a file of its own, and how the settings point to it."""
        name = re.sub('[^a-z0-9_-]', '_', provider.lower())  # one name on a Mac's disk too
        while name in files or name + '.key' in own_ai.TRYING or os.path.lexists(place / f'{name}.key'):  # there already: not ours
            name += '-2'
        files.append(name)
        out.keys[name + '.key'] = value
        return {'source': 'file', 'provider': name, 'id': 'value'}

    def ask(provider, ref, what=None):
        if (provider, what) not in asks:
            asks.add((provider, what))
            out.tries.append((provider, ref))

    for ref in dict.fromkeys(r.partition('@')[0] for r in (main, *used, *more, *models.image_route(config), *beside) if r and '/' in r):
        provider, _, model = ref.partition('/')
        entry = _part(entries, provider)
        plan = plan_of(config, ref)
        if plan and (ref == main.partition('@')[0] or ref in used or ready(plan)):  # one the work runs on is a reason to refuse, not to leave out (openclaw_switch.engine)
            ask(plan, ref)
        elif not plan and provider == 'ollama' and not entry.get('baseUrl'):
            ask(provider, ref)
        elif not plan and entry.get('baseUrl') and route.own_entry(config, theirs, entry, provider, model):
            if provider not in providers:
                providers[provider] = _entry(config, theirs, entry, lambda value, provider=provider: kept(provider, value))
            row = next((row for row in entry.get('models') or [] if isinstance(row, dict) and row.get('id') == model), {})
            ask(provider, ref, json.dumps([row.get('api'), row.get('headers')], sort_keys=True))
        elif not plan and not entry.get('baseUrl') and provider in route.PROVIDERS and (key := route.stored(config, theirs, provider, route.PROVIDERS[provider][2])):
            if provider not in providers:
                providers[provider] = {'api': own_ai.API.get(route.PROVIDERS[provider][0], 'openai-completions'), 'apiKey': kept(provider, key)}
            ask(provider, ref)
        else:
            out.left.append(ref)
            continue
        comes.add(ref)
    for provider, entry in entries.items():
        heard = [row for row in _part(entries, provider).get('models') or [] if isinstance(row, dict) and hearing.MODEL.search(str(row.get('id')))]
        if provider == models.INCLUDED or not entry.get('baseUrl') or not (heard := [row for row in heard if route.own_entry(config, theirs, entry, provider, row['id'])]):
            continue
        if provider not in providers:  # nothing else of it is used here
            providers[provider] = _entry(config, theirs, {**entry, 'models': heard}, lambda value, provider=provider: kept(provider, value))
        out.sound += [f'{provider}/{row["id"]}' for row in heard]
    ours = {name: defaults[name] for name in DEFAULTS if name in defaults}
    for name in ('model', 'imageModel'):
        if name in ours:
            ours[name] = _models(ours[name], comes)
    if isinstance(ours.get('models'), dict):
        ours['models'] = {ref: _allowed(row) for ref, row in ours['models'].items()}
    listed = agents.get('list') if isinstance(agents.get('list'), list) else [{**row, 'id': name} for name, row in _part(agents, 'entries').items() if isinstance(row, dict)]
    mine = [{name: row[name] for name in AGENT if name in row} for row in listed if isinstance(row, dict) and row.get('id') == 'main']
    out.settings = {'agents': {'defaults': ours, **({'list': mine} if mine else {})}, 'models': {'providers': providers},
                    'secrets': {'providers': {name: {'source': 'file', 'path': own_ai.at_home(place / f'{name}.key'), 'mode': 'singleValue'} for name in files}},
                    RULES: bool(theirs.get('tools') or any(isinstance(row, dict) and row.get('tools') for row in listed)) or owner_settings.limited(config)}
    return out


def _entry(config, theirs, entry, kept):
    def heads(row):
        return {'headers': {name: kept(route.secret(config, theirs, value)) for name, value in row['headers'].items()}} if row.get('headers') else {}  # one may be a key
    key = route.secret(config, theirs, entry.get('apiKey'))
    return {**{name: entry[name] for name in ENTRY if name in entry}, **heads(entry), **({'apiKey': kept(key)} if key else {}),
            'models': [{**{name: row[name] for name in ROW if name in row}, **heads(row)} for row in entry.get('models') or [] if isinstance(row, dict)]}


def _models(value, comes):
    """A main model and its fallbacks, without the name of a sign-in of OpenClaw's (@) and those that stay behind."""
    if not isinstance(value, dict):
        return str(value).partition('@')[0]
    return {**({'primary': value['primary'].partition('@')[0]} if isinstance(value.get('primary'), str) else {}),
            'fallbacks': [ref for one in value.get('fallbacks') or [] if (ref := str(one).partition('@')[0]) in comes]}


def _allowed(row):
    row = row if isinstance(row, dict) else {}
    params = {name: value for name, value in _part(row, 'params').items() if name in PARAMS}
    return {**{name: row[name] for name in ('alias', 'agentRuntime', 'authRequirement') if name in row}, **({'params': params} if params else {})}


def told(config, used, path):
    """What the owner reads before they say yes: what comes along, what doesn't, and what stays where it is."""
    found = take(config, used, folder(path))
    out, signed = [], own_chatgpt.status(config).get('signed_in')
    for provider, ref in found.tries:
        name = own_ai.NAMES.get(provider) or {models.INCLUDED: 'Included AI', 'ollama': 'Ollama'}.get(provider, provider)
        out.append({'chatgpt': f'{ref} goes on with The Machine’s own sign-in to your ChatGPT plan' + ('.' if signed else ', once you sign in: assistant openclaw sign-ins'), 'claude': f'{ref} goes on through Claude Code, with your sign-in there.'}.get(
            provider, f'{ref} comes along' + (f', and so does your key for {name}' if provider != models.INCLUDED and _part(found.settings, 'models', 'providers', provider).get('apiKey') else '') + '.'))
    out += [f'{ref} comes along, to write down what you say and your voice notes.' for ref in found.sound]
    for ref in found.left:
        first = {'chatgpt': ' To take it along, sign in to ChatGPT for The Machine first: assistant openclaw sign-ins',
                 'claude': ' To take it along, sign in to Claude Code first: claude auth login'}.get(plan_of(config, ref), '')
        out.append(f'{ref} stays behind in OpenClaw, and The Machine no longer uses it.{first}')
    return [*out, 'From then on you choose The Machine’s AI in Settings, Model. A change in OpenClaw no longer reaches it.', STAYS,
            KEEP.format(own_ai.at_home(openclaw_side.settings_file(config).parent))]


def bring(config, used, path, prove):
    """The settings and keys written beside everything, and each key and address asked one short question. What config.json should say then;
    Refused with nothing left behind. prove(config): what still speaks against it, once the AI is ours."""
    place = folder(path)
    forget(path)
    found = take(config, used, place)
    new = {**ENGINE, openclaw_off.FLAG: openclaw_off.UNUSED, openclaw_off.AI: str(place / 'settings.json')}
    after = {**config, **new}
    try:
        place.mkdir(mode=0o700, parents=True, exist_ok=True)
        os.chmod(place, 0o700)
        write_private(place / 'settings.json', (json.dumps(found.settings, indent=2) + '\n').encode())  # first: it names the files that are ours (forget)
        for name, key in found.keys.items():
            write_private(place / name, key.encode())
        for provider, ref in found.tries:
            if provider in ('chatgpt', 'claude'):  # a plan that is only there for when the main model fails needs its sign-in, no question
                ok, why = own_ai.answers(after, provider) if ref == own_ai.chosen(after) else (True, None)
            else:
                ok, why = account.check(after, ref)
            if not ok:
                raise Refused(f'{ref} didn’t answer a short question, so OpenClaw stays in use. {why or ""}'.strip() + ' Fix it, or take that model out in OpenClaw, then try again.')
        if reasons := prove(after):
            raise Refused(' '.join(reasons))
    except OSError as error:
        forget(path)
        raise Refused(f'The Machine couldn’t save its own copy of the AI’s settings ({error.strerror or type(error).__name__}), so OpenClaw stays in use.') from None
    except BaseException:
        forget(path)
        raise
    return new


def along(path, config, then=lambda config: None):
    """A hosted Machine that is off (openclaw_off.takes_over) gets its AI in our own file, as it is; `config`, the caller's, follows. then: what has
    to go well with it before it counts. Else everything is as it was. Its keys work already, so nothing is asked again."""
    openclaw_switch = importlib.import_module('machine.openclaw_switch')  # far above this one
    place = folder(path)
    forget(path)
    found, settings = take(config, openclaw_switch.used_models(config), place), place / 'settings.json'
    try:
        place.mkdir(mode=0o700, parents=True, exist_ok=True)
        os.chmod(place, 0o700)
        write_private(settings, (json.dumps(found.settings, indent=2) + '\n').encode())  # first: it names the files that are ours (forget)
        for name, value in found.keys.items():
            write_private(place / name, value.encode())
        said = then({**config, openclaw_off.AI: str(settings)})
        openclaw_switch.settle(path, {openclaw_off.AI: str(settings)})  # the one step that changes which AI it uses
    except BaseException:
        forget(path)
        raise
    config[openclaw_off.AI] = str(settings)
    return said


def choose(path, config, provider, key=None, model=None, **more):
    """own_ai.choose(), also on a hosted Machine that is off: the AI it has comes along first, so it can be chosen again. OpenClaw is never
    started for this, and its settings stay as they are."""
    if not openclaw_off.takes_over(config) or not path:
        took = own_ai.choose(config, provider, *([key, model] if model or more else [key] if key else []), **more)
    else:
        took = along(path, config, lambda config: own_ai.choose(config, provider, key, model, **more))
    _chosen_by(path, config, None if more.get('beside') else own_ai.BY.get(provider))
    return took


def _chosen_by(path, config, by):
    """Kept once it answered: the ChatGPT plan or the OpenAI key, where the other one is here too or was the choice before (models.openai_by)."""
    if not by or models.openai_by(config) == by or not models.openai_by(config) and not (by == 'key' and own_chatgpt.status(config).get('signed_in')):
        return
    if path:
        onboarding.save(path, {**onboarding.load(path), 'openai_by': by})
    config['openai_by'] = by


def forget(path):
    """Our copy of the settings and keys goes, on the way back and after a try that failed: only the key files our settings.json names, and none
    that OpenClaw's settings name too. A link is the owner's own arrangement."""
    place, config = folder(path), onboarding.load(path)
    ours, theirs = (_key_files(found) for found in (route.settings({**config, openclaw_off.AI: str(place / 'settings.json')}), route.theirs(config)))
    for file in (*(file for file in ours if file.parent == place), *(place / name for name in own_ai.TRYING), place / 'settings.json'):
        if file not in theirs and not file.is_symlink():
            file.unlink(missing_ok=True)


def _key_files(settings):
    return {Path(row['path']).expanduser() for row in _part(settings, 'secrets', 'providers').values() if isinstance(row, dict) and isinstance(row.get('path'), str)}


def lost(config):
    """What is missing of the folder that OpenClaw has to leave here, in a sentence for the owner; '' when all is there."""
    if not (config or {}).get(openclaw_off.AI) or route.settings(config).get(GOES_ON) is True:
        return ''
    file = openclaw_side.settings_file(config)
    notes = Path(config.get('openclaw_workspace') or file.parent / 'workspace').expanduser()
    gone = [own_ai.at_home(one) for one, there in ((file, file.is_file()), (notes, notes.is_dir())) if not there]
    if not gone:
        return ''
    stops = ruled(config) and not file.is_file()
    return (f'Missing: {" and ".join(gone)}. The Machine still needs {"them" if gone[1:] else "it"} for your assistant’s notes and skills, its rules for tools and your tool servers.'
            + (' To-dos wait, because nobody knows which tools you had turned off.' if stops else '') + ' Put OpenClaw’s folder back, or go on without what was in it: assistant openclaw unused --yes')


def ruled(config):
    """Whether OpenClaw's file had rules for tools when the AI was taken over."""
    return route.settings(config).get(RULES) is True


def without(config):
    """The owner goes on without what was in that folder."""
    place = own_ai.place(config)
    write_private(place, (json.dumps({**route.settings(config), RULES: False, GOES_ON: True}, indent=2) + '\n').encode())
    notes = Path(config.get('openclaw_workspace') or openclaw_side.settings_file(config).parent / 'workspace').expanduser()
    notes.mkdir(mode=0o700, parents=True, exist_ok=True)
