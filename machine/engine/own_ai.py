"""Which AI a Machine without OpenClaw uses (machine/own_place.py), or one that took its AI over from there (own_move.py): the owner's ChatGPT plan with their own sign-in here
(machine/credentials/own_chatgpt.py), their Claude plan through their own `claude` program, or a provider's API key. `assistant ai`,
the installer and the dashboard (machine/app/own_ai.py) all come here.

The choice goes into settings.json in the format of OpenClaw's own file, each key into a 0600 file of its own beside it. A key
arrives over stdin or a prompt that shows nothing, and is in no argument, variable, log or answer. A new choice is tried with
one short question first, beside the one in use, and takes its place only when that is answered."""
import json
import os
import re
from pathlib import Path

from machine.help import chat as help_chat
import model_fallback
import models as ai_models
from machine import chatgpt_plan, openclaw_off
from machine.credentials import own_chatgpt
from machine.credentials.vault import write_private
from machine.engine import account, claude_program, route, trial

NAMES = {'chatgpt': 'ChatGPT', 'claude': 'Claude', 'anthropic': 'Anthropic', 'openai': 'OpenAI', 'google': 'Google Gemini', 'mistral': 'Mistral', 'openrouter': 'OpenRouter'}
KEYS = {'anthropic': 'https://platform.claude.com/settings/keys', 'openai': 'https://platform.openai.com/api-keys', 'google': 'https://aistudio.google.com/apikey',
        'mistral': 'https://console.mistral.ai/api-keys', 'openrouter': 'https://openrouter.ai/settings/keys'}  # with a key: where the owner makes one
API = {'messages': 'anthropic-messages', 'responses': 'openai-responses'}  # by route.PROVIDERS' way; the others speak OpenAI's older format
BY = {'chatgpt': 'plan', 'openai': 'key'}  # models.openai_by, for the two that have the same models
TRYING = ('trying.json', 'trying.key')  # a choice while it is tried, beside the one in use
KEY = re.compile(r'[\x21-\x7e]{16,500}')
CLAUDE, GPT = r'claude-(?:sonnet-|\d[\d.-]*-sonnet)', r'gpt-[\d.]+-sol$'
FIRST = {'chatgpt': GPT, 'openai': GPT, 'google': r'gemini-[\d.]+-flash$', 'mistral': 'mistral-medium-latest$', 'openrouter': r'anthropic/claude-sonnet-[\d.]+$'}  # the middle one: good at everything here, and far from the dearest


def at_home(path):
    """With ~ for the home folder, so the file still points right after a move to another computer."""
    path, home = Path(path), Path.home()
    return f'~/{path.relative_to(home)}' if path.is_relative_to(home) else str(path)


class Refused(Exception):
    """In plain words; nothing changed."""


def place(config):
    """settings.json of this Machine. Only where it is ours: OpenClaw's own file is never written here."""
    if not openclaw_off.ours(config):
        raise Refused('This Machine takes its AI from OpenClaw’s settings.')
    return Path(openclaw_off.ai(config)['openclaw_config']).expanduser()


def chosen(config):
    """(provider/model, or None) that this Machine works with."""
    return model_fallback.configured(config)[0] or None


def uses(config):
    """Which of NAMES that is; None when nothing is chosen."""
    provider = (chosen(config) or '').partition('/')[0]
    by = ai_models.openai_by(config) if provider == 'openai' else None
    if by == 'plan' or provider == 'openai' and not by and 'openai' not in ((route.settings(config).get('models') or {}).get('providers') or {}):
        return 'chatgpt'
    return {'claude-cli': 'claude'}.get(provider, provider) or None


def tidy(config):
    """At a start and before a choice: what a try that was cut off left goes, and the folder and our own key files open for this
    account alone (a restored copy may not). A key that is a link is the owner's own arrangement."""
    folder = place(config).parent
    if not folder.is_dir():
        return
    os.chmod(folder, 0o700)
    for name in TRYING:
        (folder / name).unlink(missing_ok=True)
    for file in (folder / 'settings.json', *folder.glob('*.key')):
        if file.is_file() and not file.is_symlink():
            os.chmod(file, 0o600)
    thinks(folder / 'settings.json')


def thinks(path):
    """A key saved before 2026-12-25 stood there as an address of the owner's own, so its model didn't think. Now as written() has it."""
    try:
        kept = json.loads(path.read_text(encoding='utf-8'))
        entries = kept['models']['providers']
        old = [name for name, entry in entries.items() if name in KEYS and set(entry) == {'baseUrl', 'api', 'models', 'apiKey'}
               and entry['baseUrl'] == route.PROVIDERS[name][1] and [set(row) for row in entry['models']] == [{'id'}]]
    except (OSError, ValueError, LookupError, TypeError, AttributeError):  # no file yet, or no key in it
        return
    for name in old:
        entries[name] = {'api': entries[name]['api'], 'apiKey': entries[name]['apiKey']}
    if old:
        write_private(path, (json.dumps(kept, indent=2) + '\n').encode())


def written(config, provider, model, file, entry=None, beside=False):
    """settings.json as it would be, with the provider's key in `file` (None: it has none). beside: the model there is stays the
    one it works with, and this one is for when that gives no answer."""
    kept = route.settings(config)
    main = ((kept.get('agents') or {}).get('defaults') or {}).get('model') or {}
    ref = {'claude': 'claude-cli', 'chatgpt': 'openai'}.get(provider, provider) + '/' + model
    kept['agents'] = {'defaults': {'model': {**main, 'fallbacks': [*main.get('fallbacks', []), ref]} if beside else {'primary': ref}}}
    if provider == 'chatgpt':  # else the key pays for it
        (kept.get('models') or {}).get('providers', {}).pop('openai', None)
    if provider in KEYS or entry:
        # Without an address of its own a provider keeps all that route.py knows of it; with one its model would count as one that can't think
        entry = dict(entry or {'api': API.get(route.PROVIDERS[provider][0], 'openai-completions')})
        if file:
            entry['apiKey'] = {'source': 'file', 'provider': provider, 'id': 'value'}
            kept.setdefault('secrets', {}).setdefault('providers', {})[provider] = {'source': 'file', 'path': at_home(file), 'mode': 'singleValue'}
        kept.setdefault('models', {}).setdefault('providers', {})[provider] = entry
    return kept


def newest(name):
    return [int(n) for n in re.findall(r'\d+', name) if len(n) < 6]


def offered(provider, key=None, config=None, asked=account.asked, claude=account.of_claude):
    """The models this plan or key has, the one to start with first."""
    if provider == 'claude':
        rows = claude(config or {})
    elif provider == 'chatgpt':
        way = route.signed_in(config, 'any', False)
        rows = asked(way) if way else []
    else:
        way, address, _ = route.PROVIDERS[provider]
        rows = asked(route.Route(address, key, '', provider, api=way))
    names, first = [row['id'] for row in rows], re.compile(FIRST.get(provider, CLAUDE))
    return sorted(filter(first.match, names), key=newest, reverse=True) + [name for name in names if not first.match(name)]


def answers(config, provider):
    """(ok, why not): a short test the way its work goes. A plan has a way of its own (chatgpt_plan.py, the `claude` program); `asked`:
    the owner is there, so a ChatGPT plan answers this also without their yes for work it does by itself."""
    if provider == 'claude':
        said = trial.check(config, chosen(config), seconds=180)
        return said['ok'], None if said['ok'] else trial.why(said['code'])
    if provider != 'chatgpt':
        return account.check(config)
    try:
        return bool(chatgpt_plan.run(config, model_fallback.PROMPT, chosen(config), timeout=60, purpose='model_check', asked=True)), None
    except (chatgpt_plan.Down, help_chat.Unavailable):
        return False, 'Its usage limit is reached.' if chatgpt_plan.limited(config) else None


def choose(config, provider, key=None, model=None, check=answers, models=offered, entry=None, beside=False):
    """Uses this AI from now on. entry, beside: only from own_bring.py, which also knows providers that aren't in NAMES. The model it took; Refused with everything as it was."""
    if provider not in NAMES and not entry and provider != 'ollama':
        raise Refused('Choose one of: ' + ', '.join(NAMES) + '.')
    path = place(config)
    if provider == 'claude':
        if not claude_program.program(config):
            raise Refused('Claude Code is not on this computer. Install it from https://claude.com/product/claude-code, sign in, then try again.')
    elif provider == 'chatgpt':
        if not own_chatgpt.status(config).get('plan'):
            raise Refused('Sign in with ChatGPT in your dashboard first: Settings, Model.')
    elif (key or provider in KEYS and not entry) and not KEY.fullmatch(key or ''):
        raise Refused('That doesn’t look like an API key.')
    key = None if provider in ('claude', 'chatgpt') else key
    options = [model] if model else models(provider, key, config)
    before = str(config.get('model_before') or '').partition('/')[2]  # the one from before a move to this computer
    if not model and before in options and not chosen(config):
        options = [before, *(name for name in options if name != before)]
    if provider == 'chatgpt':  # the list can name a model that this plan doesn't have
        options = list(dict.fromkeys([*options[:1], *([] if model else [name for name in chatgpt_plan.STAND_INS if name in options])]))
    model = next(iter(options), None)
    if not model:
        raise Refused({'claude': 'Claude Code is not signed in to a Claude plan. Run: claude auth login', 'chatgpt': 'ChatGPT gave no models for your plan. Try again in a few minutes.'}.get(
            provider, f'{NAMES[provider]} gave no models for this key. Check the key, then try again.'))
    path.parent.mkdir(mode=0o700, parents=True, exist_ok=True)
    tidy(config)
    trying, file = (path.parent / name for name in TRYING)
    lasting = path.parent / f'{provider}.key'
    save = lambda where, key_at, **more: write_private(where, (json.dumps(written(config, provider, model, key and key_at, entry, **more), indent=2) + '\n').encode())  # noqa: E731
    try:
        if key:
            write_private(file, key.encode())
        for model in options if provider == 'chatgpt' else (model,):
            save(trying, file)
            tried = {**config, openclaw_off.AI: str(trying), **({'openai_by': BY[provider]} if provider in BY else {})}  # answered by this one, not by the other
            done, why = check(tried, provider)
            if done or provider != 'chatgpt' or not chatgpt_plan.missing(tried, f'openai/{model}'):
                break
        if not done:
            raise Refused(f'{NAMES.get(provider, provider)} did not answer, so nothing changed. {why or ""}'.strip())
        if key:
            write_private(lasting, key.encode())
        save(path, lasting, beside=beside)  # the one step that changes which AI it uses
    finally:
        for left in (trying, file):
            left.unlink(missing_ok=True)
    return model
