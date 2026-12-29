"""Whether this Machine works without OpenClaw (`openclaw_off` in config.json, off by default).

On: OpenClaw's Gateway is stopped, and the app starts no `openclaw` command and no helper that talks to the Gateway. OpenClaw's
files stay where they are, unchanged, and its settings are still read from them, so going back is starting it again
(machine/openclaw_switch.py: `assistant openclaw off` and `back`).

UNUSED: the same for the app, but OpenClaw is the owner's own and runs on: its Gateway, jobs, chats and updates are theirs, and nothing of
ours is in it (`assistant openclaw unused`).

NEVER: it was never here. Its files are ours, in a place of our own (machine/own_place.py), there is nothing to go back to, and no
screen or sentence names it."""

import importlib
import json
import os

LAYER = 0
FLAG = 'openclaw_off'
LEAN = 'lean'
UNUSED = 'unused'
NEVER = 'never'
AI = 'ai_settings'  # where its choice of AI is once that was taken over from OpenClaw (machine/engine/own_move.py)
WANT = 'openclaw_want'  # what a hosted Machine is told to be, 'off' or 'lean'; without it nobody switches it by itself. 'unused': its owner gets ready


class Off(FileNotFoundError):
    """An `openclaw` command that was not started because this Machine works without OpenClaw. To its caller the program
    isn't there, which every caller handles already."""


def on(config):
    """Whether the app starts nothing of OpenClaw's: off, lean, unused and never."""
    return (config or {}).get(FLAG) in (True, LEAN, UNUSED, NEVER)


def lean(config):
    """Whether the Gateway runs with almost nothing in it, only to sign our own engine's model calls in with ChatGPT."""
    return (config or {}).get(FLAG) == LEAN


def unused(config):
    """Whether OpenClaw runs here for the owner alone, and The Machine leaves it be."""
    return (config or {}).get(FLAG) == UNUSED


def followed(config):
    """Whether OpenClaw comes back by itself when our own engine can't do the work here (openclaw_switch.follow)."""
    return (config or {}).get(FLAG) in (True, LEAN) and config.get(WANT) in ('off', LEAN)


def never(config):
    """Whether OpenClaw was never on this Machine."""
    return (config or {}).get(FLAG) == NEVER


def ours(config):
    """Whether the AI is chosen in The Machine: OpenClaw was never here, or its choice was taken over from there."""
    return never(config) or bool((config or {}).get(AI))


def ai(config):
    """The config for whoever reads which model there is, with which key: on a Machine that took its AI over from OpenClaw our own file,
    and nothing of OpenClaw's key store. Everything else in OpenClaw's file (tool rules, tool servers, skills) is read with the config itself."""
    place = (config or {}).get(AI)
    if not place:
        return config
    place = os.path.expanduser(str(place))
    return {**config, 'openclaw_config': place, 'openclaw_state': os.path.join(os.path.dirname(place), 'state', 'openclaw.sqlite')}


def chooses_ai(config):
    """Whether the owner chooses the AI on the Machine itself: it isn't OpenClaw's (ours), and no setup page of a host does it."""
    return ours(config) and not str(config.get('manage_url') or '').startswith('https://')


def takes_over(config):
    """Whether choosing another AI here first moves the choice into our own file (own_move.choose): a hosted Machine that was told to work
    without OpenClaw and does. The hosting service kept its AI in OpenClaw's file, which stays as it is."""
    config = config or {}
    return config.get(FLAG) is True and config.get(WANT) == 'off' and not config.get(AI) and str(config.get('manage_url') or '').startswith('https://')


def can_choose(config):
    """Whether The Machine itself can change which AI does the work, without OpenClaw."""
    return ours(config) or takes_over(config)


def offers(config, service):
    """Whether a source can be connected here: the Gateway's own log can't without a Gateway that works for The Machine."""
    return not (on(config) and not lean(config) and service == 'gateway')


def note(config, text):
    """What a source says in a terminal before it asks anything. The browser it signs in with is ours without OpenClaw."""
    return 'Sign in from your dashboard: Connections, + Add.' if on(config) and 'OpenClaw' in text else text


def logs(config):
    """The command that shows what an AI run did: OpenClaw's own log, or The Machine's."""
    return 'assistant service logs' if on(config) else 'openclaw logs'


def doctor(config, command):
    """The doctor's line (mark, words, fix) on a Machine that starts nothing of OpenClaw's. command None: it isn't on this computer."""
    if never(config):
        import chat_model  # noqa: PLC0415 - it imports this module
        ai = chat_model.main(config)[0]
        return ('✓', f'AI: {ai}') if ai else ('✗', 'no AI chosen yet', 'assistant ai')
    if (config or {}).get(AI):
        if gone := importlib.import_module('machine.engine.own_move').lost(config):  # far above this one
            return ('✗', gone, 'assistant openclaw unused --yes')
    return ('✗', 'openclaw CLI not found', 'install OpenClaw and rerun ./install.sh') if command is None else ('✓', 'OpenClaw is off (back on: assistant openclaw back)')


def in_file(path):
    """on, for the installer: from the settings file itself, which a first install doesn't have yet."""
    try:
        return on(json.loads(path.read_text()))
    except (OSError, ValueError, TypeError):
        return False
