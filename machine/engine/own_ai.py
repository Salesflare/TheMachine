"""Which AI a Machine without OpenClaw uses (machine/own_place.py): the owner's ChatGPT plan with their own sign-in here
(machine/credentials/own_chatgpt.py), their Claude plan through their own `claude` program, or a provider's API key. `assistant ai`,
the installer and the dashboard (machine/app/own_ai.py) all come here.

The choice goes into settings.json in the format of OpenClaw's own file, each key into a 0600 file of its own beside it. A key
arrives over stdin or a prompt that shows nothing, and is in no argument, variable, log or answer. A new choice is tried with
one short question first and kept only when that is answered."""
import json
import os
import re
from pathlib import Path

import help_chat
import model_fallback
from machine import chatgpt_plan, openclaw_off
from machine.credentials import own_chatgpt
from machine.credentials.vault import write_private
from machine.engine import account, claude_program, route, trial

NAMES = {'chatgpt': 'ChatGPT', 'claude': 'Claude', 'anthropic': 'Anthropic', 'openai': 'OpenAI', 'google': 'Google Gemini', 'mistral': 'Mistral', 'openrouter': 'OpenRouter'}
KEYS = {'anthropic': 'https://platform.claude.com/settings/keys', 'openai': 'https://platform.openai.com/api-keys', 'google': 'https://aistudio.google.com/apikey',
        'mistral': 'https://console.mistral.ai/api-keys', 'openrouter': 'https://openrouter.ai/settings/keys'}  # with a key: where the owner makes one
API = {'messages': 'anthropic-messages', 'responses': 'openai-responses'}  # by route.PROVIDERS' way; the others speak OpenAI's older format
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
    if not openclaw_off.never(config):
        raise Refused('This Machine takes its AI from OpenClaw’s settings.')
    return Path(config['openclaw_config']).expanduser()


def chosen(config):
    """(provider/model, or None) that this Machine works with."""
    return model_fallback.configured(config)[0] or None


def uses(config):
    """Which of NAMES that is; None when nothing is chosen."""
    provider = (chosen(config) or '').partition('/')[0]
    if provider == 'openai' and 'openai' not in ((route.settings(config).get('models') or {}).get('providers') or {}):
        return 'chatgpt'
    return {'claude-cli': 'claude'}.get(provider, provider) or None


def written(config, provider, model, key):
    """settings.json as it would be, and the key's file with what goes in it."""
    path = place(config)
    kept = route.settings(config)
    if provider in ('claude', 'chatgpt'):
        kept['agents'] = {'defaults': {'model': {'primary': {'claude': 'claude-cli/', 'chatgpt': 'openai/'}[provider] + model}}}
        if provider == 'chatgpt':  # else the key pays for it
            (kept.get('models') or {}).get('providers', {}).pop('openai', None)
        return kept, None
    way, address, _ = route.PROVIDERS[provider]
    file = path.parent / f'{provider}.key'
    kept['agents'] = {'defaults': {'model': {'primary': f'{provider}/{model}'}}}
    kept.setdefault('models', {}).setdefault('providers', {})[provider] = {
        'baseUrl': address, 'api': API.get(way, 'openai-completions'), 'apiKey': {'source': 'file', 'provider': provider, 'id': 'value'}, 'models': [{'id': model}]}
    kept.setdefault('secrets', {}).setdefault('providers', {})[provider] = {'source': 'file', 'path': at_home(file), 'mode': 'singleValue'}
    return kept, (file, key)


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
        return bool(chatgpt_plan.run(config, model_fallback.PROMPT, chosen(config), timeout=60, asked=True)), None
    except (chatgpt_plan.Down, help_chat.Unavailable):
        return False, 'Its usage limit is reached.' if chatgpt_plan.limited(config) else None


def choose(config, provider, key=None, model=None, check=answers, models=offered):
    """Uses this AI from now on. The model it took; Refused with everything as it was."""
    if provider not in NAMES:
        raise Refused('Choose one of: ' + ', '.join(NAMES) + '.')
    path = place(config)
    if provider == 'claude':
        if not claude_program.program(config):
            raise Refused('Claude Code is not on this computer. Install it from https://claude.com/product/claude-code, sign in, then try again.')
    elif provider == 'chatgpt':
        if not own_chatgpt.status(config).get('plan'):
            raise Refused('Sign in with ChatGPT in your dashboard first: Settings, Model.')
    elif not KEY.fullmatch(key or ''):
        raise Refused('That doesn’t look like an API key.')
    model = model or next(iter(models(provider, key, config)), None)
    if not model:
        raise Refused({'claude': 'Claude Code is not signed in to a Claude plan. Run: claude auth login', 'chatgpt': 'ChatGPT gave no models for your plan. Try again in a few minutes.'}.get(
            provider, f'{NAMES[provider]} gave no models for this key. Check the key, then try again.'))
    settings, secret = written(config, provider, model, key)
    before = {file: file.read_bytes() if file.exists() else None for file in (path, *(secret[:1] if secret else ()))}
    path.parent.mkdir(mode=0o700, parents=True, exist_ok=True)
    os.chmod(path.parent, 0o700)
    done = False
    try:
        if secret:
            write_private(secret[0], secret[1].encode())
        write_private(path, (json.dumps(settings, indent=2) + '\n').encode())
        done, why = check(config, provider)
    finally:
        if not done:
            for file, was in before.items():
                write_private(file, was) if was is not None else file.unlink(missing_ok=True)
    if not done:
        raise Refused(f'{NAMES[provider]} did not answer, so nothing changed. {why or ""}'.strip())
    return model
