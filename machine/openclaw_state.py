"""Where OpenClaw keeps its state database, for what reads it (never written)."""
import os
from pathlib import Path

LAYER = 0  # a path from the config and the environment (a leaf)


def state_path(config):
    """OpenClaw's state database: the config's openclaw_state, else under OPENCLAW_STATE_DIR or ~/.openclaw."""
    if config.get('openclaw_state'):
        return Path(config['openclaw_state']).expanduser()
    root = os.environ.get('OPENCLAW_STATE_DIR', '').strip()
    return (Path(root).expanduser() if root else Path.home() / '.openclaw') / 'state/openclaw.sqlite'
