"""OpenClaw with nothing left to do but keep the ChatGPT sign-in and make our own engine's calls on it (docs/models.md, "Through
OpenClaw"): the settings for that, each a documented one. Nothing here writes a file or restarts anything; whoever switches a
Machine does that, keeps what was there and puts it back. Only for a Machine whose runs, chats and channels all left OpenClaw."""
from __future__ import annotations

import copy
from pathlib import Path

LAYER = 0  # imports nothing of the app
PLUGIN = 'the-machine-route'
# Heartbeats are one of its jobs now (cron): the old setting for them makes it refuse the whole file.
# `browser` stays as it is: our own engine reads it too. It also keeps OpenClaw's own browser on, whatever `plugins.allow` says.
OFF = {'cron': {'enabled': False}, 'diagnostics': {'enabled': False}, 'update': {'checkOnStart': False},
       'discovery': {'mdns': {'mode': 'off'}}, 'gateway': {'controlUi': {'enabled': False}}}


def _into(whole, part):
    for key, value in part.items():
        if isinstance(value, dict):
            whole[key] = _into(whole[key] if isinstance(whole.get(key), dict) else {}, value)
        else:
            whole[key] = value
    return whole


def settings(whole, root=None):
    """openclaw.json for it, made from the one that is there: the sign-in, the models, the port and its key stay as they are."""
    made = _into(copy.deepcopy(whole), OFF)
    route = Path(root or Path(__file__).resolve().parents[1]) / 'openclaw-plugin/route'
    # Each by name: one that is on in `entries` is loaded whatever `allow` says (2026.11.33; about 150 MB). The browser stays the owner's choice
    others = {name: {**entry, 'enabled': False} for name, entry in ((made.get('plugins') or {}).get('entries') or {}).items() if name not in ('openai', 'browser') and isinstance(entry, dict)}
    made['plugins'] = {**(made.get('plugins') or {}), 'allow': [PLUGIN, 'openai'], 'slots': {'memory': 'none'}, 'load': {'paths': [str(route)]},
                       'entries': {**((made.get('plugins') or {}).get('entries') or {}), **others, PLUGIN: {'enabled': True}}}
    return made
