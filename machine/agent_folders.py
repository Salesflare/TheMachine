"""Where the jobs of Claude Code and Codex work, their settings, and Claude Code's own folder."""
import os
from pathlib import Path

LAYER = 0  # paths from the config and the environment (a leaf)


def root(config):
    """<database folder>/agent-jobs: one folder per job (its id), the work folder in it."""
    return Path(config['database']).expanduser().parent / 'agent-jobs'


def settings(config):
    value = config.get('agents')
    return value if isinstance(value, dict) else ({} if value is None else None)


def claude_dir(config_dir=None):
    """Claude Code's config folder: the jobs' own `config_dir`, else CLAUDE_CONFIG_DIR, else ~/.claude."""
    found = config_dir or os.environ.get('CLAUDE_CONFIG_DIR')
    return Path(os.path.expanduser(str(found))) if found else Path.home() / '.claude'
