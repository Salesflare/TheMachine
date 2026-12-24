"""Whether this Machine works without OpenClaw (`openclaw_off` in config.json, off by default).

On: OpenClaw's Gateway is stopped, and the app starts no `openclaw` command and no helper that talks to the Gateway. OpenClaw's
files stay where they are, unchanged, and its settings are still read from them, so going back is starting it again
(machine/openclaw_switch.py: `assistant openclaw off` and `back`).

UNUSED: the same for the app, but OpenClaw is the owner's own and runs on: its Gateway, jobs, chats and updates are theirs, and nothing of
ours is in it (`assistant openclaw unused`)."""

import json

LAYER = 0
FLAG = 'openclaw_off'
LEAN = 'lean'
UNUSED = 'unused'
WANT = 'openclaw_want'  # what a hosted Machine is told to be, 'off' or 'lean'; without it nobody switches it by itself


class Off(FileNotFoundError):
    """An `openclaw` command that was not started because this Machine works without OpenClaw. To its caller the program
    isn't there, which every caller handles already."""


def on(config):
    """Whether the app starts nothing of OpenClaw's: off, lean and unused."""
    return (config or {}).get(FLAG) in (True, LEAN, UNUSED)


def lean(config):
    """Whether the Gateway runs with almost nothing in it, only to sign our own engine's model calls in with ChatGPT."""
    return (config or {}).get(FLAG) == LEAN


def unused(config):
    """Whether OpenClaw runs here for the owner alone, and The Machine leaves it be."""
    return (config or {}).get(FLAG) == UNUSED
def followed(config):
    """Whether OpenClaw comes back by itself when our own engine can't do the work here (openclaw_switch.follow)."""
    return on(config) and bool((config or {}).get(WANT))


def in_file(path):
    """on, for the installer: from the settings file itself, which a first install doesn't have yet."""
    try:
        return on(json.loads(path.read_text()))
    except (OSError, ValueError, TypeError):
        return False
