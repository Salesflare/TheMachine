"""Which model a run uses, at which address and with which key: the main model's provider in openclaw.json, read each
time and never written. Only providers with the Responses API and a key of their own (Included AI, a pasted key): a
ChatGPT or Claude sign-in is not usable here, and None says so."""
from __future__ import annotations

import dataclasses
import json
import urllib.parse
from pathlib import Path

WINDOW = 200_000  # tokens, for a model whose provider entry names none (OpenClaw's own default)


@dataclasses.dataclass(frozen=True)
class Route:
    base_url: str
    key: str = dataclasses.field(repr=False)
    model: str = ''
    provider: str = ''
    window: int = WINDOW
    effort: str | None = None
    api: str = 'responses'  # which way of engine/src/providers

    def told(self):
        """As the engine gets it. The key goes over the pipe only."""
        return {'api': self.api, 'base_url': self.base_url, 'key': self.key, 'model': self.model, 'window': self.window, 'effort': self.effort}


def settings(config):
    path = Path((config or {}).get('openclaw_config') or Path.home() / '.openclaw' / 'openclaw.json').expanduser()
    try:
        found = json.loads(path.read_text(encoding='utf-8'))
    except (OSError, ValueError):
        return {}
    return found if isinstance(found, dict) else {}


def key_of(found, entry):
    """A key written in the entry, or in the file it points to. Anything else (an environment variable, a program): ''."""
    key = entry.get('apiKey')
    if isinstance(key, dict) and key.get('source') == 'file':
        store = ((found.get('secrets') or {}).get('providers') or {}).get(key.get('provider')) or {}
        if store.get('source') != 'file' or store.get('mode') != 'singleValue':
            return ''
        try:
            key = Path(store['path']).expanduser().read_text(encoding='utf-8').strip()
        except (OSError, KeyError):
            return ''
    return key if isinstance(key, str) and not key.startswith('$') else ''


def route(config, provider=None, model=None):
    found = settings(config)
    if not (provider and model):
        main = ((found.get('agents') or {}).get('defaults') or {}).get('model') or ''
        provider, _, model = str(main.get('primary') or '' if isinstance(main, dict) else main).partition('/')
    entry = ((found.get('models') or {}).get('providers') or {}).get(provider)
    if not isinstance(entry, dict):
        return None
    listed = next((m for m in entry.get('models') or [] if isinstance(m, dict) and m.get('id') == model), {})
    url = urllib.parse.urlsplit(str(entry.get('baseUrl') or ''))
    safe = url.scheme == 'https' or (url.scheme == 'http' and url.hostname in ('127.0.0.1', 'localhost'))
    key = key_of(found, entry)
    if (listed.get('api') or entry.get('api')) != 'openai-responses' or not safe or not key or not model:
        return None
    return Route(entry['baseUrl'], key, model, provider, int(listed.get('contextWindow') or WINDOW),
                 None if listed.get('reasoning') else 'none')  # as OpenClaw: no thinking for a model whose entry doesn't name it
