"""Voice without OpenClaw on a self-hosted Machine (`voice_own` in config.json, off by default): what the owner says is turned into text with the
key Talk has of its own (`talk_gpt_live`), straight from here. On the owner's Azure resource only once they agreed (cloud_voice.CONSENT);
an OpenAI key of theirs as it always went there. Without either, or when it doesn't answer, the model on this Machine does it (tiny.py)."""
from __future__ import annotations

import json
import urllib.parse
from pathlib import Path

from machine import feature_flags

FLAG = 'voice_own'
MODEL = 'gpt-4o-transcribe'
NAME = 'voice_own_model'  # config.json: what its deployment is called on that Azure resource, when not MODEL
OPENAI = 'https://api.openai.com/v1'


def on(config):
    return feature_flags.on(config, FLAG)


def _way(config):
    from machine.engine import route  # here: only with the flag
    from machine.models import key as model_key
    from machine.models.direct import Down
    talk = (config or {}).get('talk_gpt_live')
    if not on(config) or not isinstance(talk, dict) or not talk.get('key_file'):
        return None
    parts = urllib.parse.urlsplit(str(talk.get('url') or OPENAI))
    host = parts.hostname or ''
    if parts.scheme != 'https' or host != 'api.openai.com' and not host.endswith(route.AZURE):
        return None
    try:
        key = model_key.private_key(talk['key_file'])
    except Down:
        return None
    if host == 'api.openai.com':
        return route.Route(OPENAI, key, MODEL, 'openai')
    return route.Route(f'https://{host}/openai/v1', '', str((config or {}).get(NAME) or MODEL), 'azure', headers={'api-key': key})


def azure(config):
    """The way to the owner's own Azure resource, or None."""
    way = _way(config)
    return way if way and way.kind() == 'azure' else None


def openai(config):
    """The way to OpenAI with Talk's own key, or None."""
    way = _way(config)
    return way if way and way.kind() == 'openai' else None


def _file(config):
    return Path(config['database']).expanduser().parent / 'voice' / 'azure-agreed.json'


def agreed(config, way):
    """Whether the owner agreed to this very resource: another one is asked about again."""
    try:
        return json.loads(_file(config).read_text(encoding='utf-8')) == {'to': way.base_url}
    except (OSError, ValueError, KeyError):
        return False


def agree(config, way, yes):
    file = _file(config)
    if not yes:
        return file.unlink(missing_ok=True)
    file.parent.mkdir(parents=True, exist_ok=True, mode=0o700)
    file.write_text(json.dumps({'to': way.base_url}), encoding='utf-8')
    return None


def ready(config):
    way = azure(config)
    return bool(way and agreed(config, way))
