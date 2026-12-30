"""Whether The Machine's own way does the AI work here while OpenClaw is on: then its checks, its model list and what it asks
before work starts go that way too, and OpenClaw is asked only what ours could not answer (machine/openclaw_use.py has the list).

Ours is one of: the ChatGPT sign-in of this app, a key or Included AI in our own engine, or the owner's `claude` program. Following
`own_loop` and the kinds of runs it was switched on for (docs/configuration.md): a Machine whose reviews still run in OpenClaw has OpenClaw checked."""
import importlib

from machine import feature_flags, openclaw_off

LAYER = 1


def _on(config, kind):
    return feature_flags.on(config, 'own_loop') and importlib.import_module('machine.engine.kinds').on(config, kind, kind)  # far above this one, and only with the flag


def runs(config, ref, kind):
    """Whether a run of this kind goes to this model without OpenClaw, now: as the runner decides it (route.route)."""
    if '/' not in str(ref or '') or not _on(config, kind):
        return False
    way = importlib.import_module('machine.engine.route').route(config, *ref.split('@', 1)[0].split('/', 1))
    return way is not None and way.kind() != 'openclaw'


def works(config, ref):
    """Whether the Machine's own work, its reviews most of all, reaches this model without OpenClaw."""
    if openclaw_off.on(config):
        return True
    if not feature_flags.on(config, 'own_loop') or '/' not in str(ref or ''):
        return False
    from machine import chatgpt_plan
    from machine.credentials import own_chatgpt
    if chatgpt_plan.takes(config, ref):
        view = own_chatgpt.status(config)
        return bool(view.get('plan') and view.get('background'))
    return runs(config, ref, 'review')


def chats(config):
    """Whether a to-do's chat runs here on every model the owner's settings name: the main one, its fallbacks and those a chat can pick."""
    return openclaw_off.on(config) or theirs(config) == []


def theirs(config):
    """The models those settings name that only OpenClaw can run a chat on; None: all of them, as chats aren't ours here."""
    if not _on(config, 'preparation'):
        return None
    import chat_model
    import model_fallback
    main, fallbacks = model_fallback.configured(config)
    named = {ref for ref in (main, *fallbacks, *(chat_model.openclaw_settings(config).get('models') or {})) if ref and not ref.endswith('*')}
    return sorted(ref for ref in named if not runs(config, ref, 'preparation')) if main else None
