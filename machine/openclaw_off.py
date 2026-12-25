"""Whether this Machine works without OpenClaw (`openclaw_off` in config.json, off by default).

On: OpenClaw's Gateway is stopped, and the app starts no `openclaw` command and no helper that talks to the Gateway. OpenClaw's
files stay where they are, unchanged, and its settings are still read from them, so going back is starting it again
(machine/openclaw_switch.py: `assistant openclaw off` and `back`).

UNUSED: the same for the app, but OpenClaw is the owner's own and runs on: its Gateway, jobs, chats and updates are theirs, and nothing of
ours is in it (`assistant openclaw unused`).

NEVER: it was never here. Its files are ours, in a place of our own (machine/own_place.py), there is nothing to go back to, and no
screen or sentence names it."""

import json

LAYER = 0
FLAG = 'openclaw_off'
LEAN = 'lean'
UNUSED = 'unused'
NEVER = 'never'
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


def chooses_ai(config):
    """Whether the owner chooses the AI on the Machine itself: OpenClaw was never there, and no setup page of a host does it."""
    return never(config) and not str(config.get('manage_url') or '').startswith('https://')


def offers(config, service):
    """Whether a source can be connected here: the Gateway's own log can't without a Gateway."""
    return not (never(config) and service == 'gateway')


def note(config, text):
    """What a source says in a terminal before it asks anything. The browser it signs in with is ours where OpenClaw never was."""
    return 'Sign in from your dashboard: Connections, + Add.' if never(config) and 'OpenClaw' in text else text


def doctor(config, command):
    """The doctor's line (mark, words, fix) on a Machine that starts nothing of OpenClaw's. command None: it isn't on this computer."""
    if never(config):
        import chat_model  # noqa: PLC0415 - it imports this module
        ai = chat_model.main(config)[0]
        return ('✓', f'AI: {ai}') if ai else ('✗', 'no AI chosen yet', 'assistant ai')
    return ('✗', 'openclaw CLI not found', 'install OpenClaw and rerun ./install.sh') if command is None else ('✓', 'OpenClaw is off (back on: assistant openclaw back)')


def in_file(path):
    """on, for the installer: from the settings file itself, which a first install doesn't have yet."""
    try:
        return on(json.loads(path.read_text()))
    except (OSError, ValueError, TypeError):
        return False
