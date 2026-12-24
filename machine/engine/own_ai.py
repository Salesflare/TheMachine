"""Which AI a Machine without OpenClaw uses (machine/own_place.py): the owner's Claude plan through their own `claude` program, or a
provider's API key. `assistant ai` and the installer both come here.

The choice goes into settings.json in the format of OpenClaw's own file, each key into a 0600 file of its own beside it. A key
arrives over stdin or a prompt that shows nothing, and is in no argument, variable, log or answer. A new choice is tried with
one short question first and kept only when that is answered."""
import json
import os
import re
from pathlib import Path

import model_fallback
from machine import openclaw_off
from machine.credentials.vault import write_private
from machine.engine import account, claude_program, route

NAMES = {'claude': 'Claude', 'anthropic': 'Anthropic'}
KEYS = {'anthropic': 'https://platform.claude.com/settings/keys'}  # a provider with a key of its own, and where the owner makes one
API = {'messages': 'anthropic-messages', 'responses': 'openai-responses'}  # by route.PROVIDERS' way; the others speak OpenAI's older format
KEY = re.compile(r'[\x21-\x7e]{16,500}')
FIRST = re.compile(r'claude-(?:sonnet-|\d[\d.-]*-sonnet)')  # the middle one: good at everything here, and far from the dearest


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


def written(config, provider, model, key):
    """settings.json as it would be, and the key's file with what goes in it."""
    path = place(config)
    kept = route.settings(config)
    if provider == 'claude':
        kept['agents'] = {'defaults': {'model': {'primary': 'claude-cli/' + model}}}
        return kept, None
    way, address, _ = route.PROVIDERS[provider]
    file = path.parent / f'{provider}.key'
    kept['agents'] = {'defaults': {'model': {'primary': f'{provider}/{model}'}}}
    kept.setdefault('models', {}).setdefault('providers', {})[provider] = {
        'baseUrl': address, 'api': API.get(way, 'openai-completions'), 'apiKey': {'source': 'file', 'provider': provider, 'id': 'value'}, 'models': [{'id': model}]}
    kept.setdefault('secrets', {}).setdefault('providers', {})[provider] = {'source': 'file', 'path': at_home(file), 'mode': 'singleValue'}
    return kept, (file, key)


def offered(provider, key=None, config=None, asked=account.asked, claude=account.of_claude):
    """The models this plan or key has, the one to start with first."""
    if provider == 'claude':
        rows = claude(config or {})
    else:
        way, address, _ = route.PROVIDERS[provider]
        rows = asked(route.Route(address, key, '', provider, api=way))
    names = [row['id'] for row in rows]
    return sorted(names, key=lambda name: not FIRST.match(name))


def choose(config, provider, key=None, model=None, check=account.check, models=offered):
    """Uses this AI from now on. The model it took; Refused with everything as it was."""
    if provider not in NAMES:
        raise Refused('Choose one of: ' + ', '.join(NAMES) + '.')
    path = place(config)
    if provider == 'claude':
        if not claude_program.program(config):
            raise Refused('Claude Code is not on this computer. Install it from https://claude.com/product/claude-code, sign in, then try again.')
    elif not KEY.fullmatch(key or ''):
        raise Refused('That doesn’t look like an API key.')
    model = model or next(iter(models(provider, key, config)), None)
    if not model:
        raise Refused('Claude Code is not signed in to a Claude plan. Run: claude auth login' if provider == 'claude' else
                      f'{NAMES[provider]} gave no models for this key. Check the key, then try again.')
    settings, secret = written(config, provider, model, key)
    before = {file: file.read_bytes() if file.exists() else None for file in (path, *(secret[:1] if secret else ()))}
    path.parent.mkdir(mode=0o700, parents=True, exist_ok=True)
    os.chmod(path.parent, 0o700)
    done = False
    try:
        if secret:
            write_private(secret[0], secret[1].encode())
        write_private(path, (json.dumps(settings, indent=2) + '\n').encode())
        done, why = check(config)
    finally:
        if not done:
            for file, was in before.items():
                write_private(file, was) if was is not None else file.unlink(missing_ok=True)
    if not done:
        raise Refused(f'{NAMES[provider]} did not answer, so nothing changed. {why or ""}'.strip())
    return model
