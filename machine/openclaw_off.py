"""Whether this Machine works without OpenClaw (`openclaw_off` in config.json, off by default).

On: OpenClaw's Gateway is stopped, and the app starts no `openclaw` command and no helper that talks to the Gateway. OpenClaw's
files stay where they are, unchanged, and its settings are still read from them, so going back is starting it again
(machine/openclaw_switch.py: `assistant openclaw off` and `back`)."""

import json

LAYER = 0
FLAG = 'openclaw_off'


class Off(FileNotFoundError):
    """An `openclaw` command that was not started because this Machine works without OpenClaw. To its caller the program
    isn't there, which every caller handles already."""


def on(config):
    return (config or {}).get(FLAG) is True


def in_file(path):
    """on, for the installer: from the settings file itself, which a first install doesn't have yet."""
    try:
        return on(json.loads(path.read_text()))
    except (OSError, ValueError, TypeError):
        return False
