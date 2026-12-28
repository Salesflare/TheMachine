"""The place of a Machine that never had OpenClaw (`openclaw_off: "never"` in config.json): its choice of AI, the keys and the
assistant's own folder, where OpenClaw's files are on any other Machine.

    ~/.local/share/personal-assistant/ai/   0700: settings.json (the model and addresses, in the format OpenClaw's file has, so
                                            everything that reads one reads the other) and one 0600 file per key
    ~/.the-machine/workspace/               the assistant's files: notes, skills, USER.md

enter() comes first in every program of ours: it names this place in the variables that everything here and every helper reads
already. On a Machine with OpenClaw it does nothing."""
import json
import os
from pathlib import Path

LAYER = 0
NEVER = 'never'
AI = 'ai'  # in the data folder
OFF = ('openclaw_off', 'openclaw_want', 'ai_settings', 'chatgpt_own_sign_in', 'own_loop', 'own_loop_browser', 'own_loop_kinds')  # how a Machine works without an OpenClaw it has
KINDS = ['preparation', 'once', 'review', 'batch_review', 'profile', 'skills', 'routine']  # all of them: nobody else does any


def ai_folder(home):
    return Path(home) / '.local/share/personal-assistant' / AI


def workspace(home):
    return Path(home) / '.the-machine/workspace'


def variables(home):
    ai = ai_folder(home)
    return {'OPENCLAW_CONFIG_PATH': str(ai / 'settings.json'), 'OPENCLAW_STATE_DIR': str(ai), 'OPENCLAW_WORKSPACE': str(workspace(home))}


def config(home):
    """What config.json says on such a Machine."""
    ai = ai_folder(home)
    return {'openclaw_off': NEVER, 'openclaw_config': str(ai / 'settings.json'), 'openclaw_state': str(ai / 'state/openclaw.sqlite'),
            'agent_db': str(ai / 'agent.sqlite'), 'openclaw_workspace': str(workspace(home)),
            'attachment_sources': [str(workspace(home) / 'data/assistant-attachments'), str(workspace(home) / 'memory/assistant')],
            'chatgpt_own_sign_in': True, 'own_loop': True, 'own_loop_browser': True, 'own_loop_kinds': list(KINDS)}


def stays(imported, path):
    """An import's settings with this computer's own answer to whether it has OpenClaw: that doesn't move along. A computer without
    settings yet takes what the export says."""
    try:
        here = json.loads(Path(path).read_text(encoding='utf-8'))
    except (OSError, ValueError):
        return imported
    names = tuple(config('/'))
    if here.get('openclaw_off') == NEVER:
        return {**{k: v for k, v in imported.items() if k not in (*names, 'ai_settings')}, **{k: here[k] for k in names if k in here}}
    came = {k: v for k, v in imported.items() if k not in names} if imported.get('openclaw_off') == NEVER else imported
    if here.get('openclaw_off'):  # its Gateway is stopped, or the owner's own: an export from before would wait for it
        return {**{k: v for k, v in came.items() if k not in OFF}, **{k: here[k] for k in OFF if k in here}}
    return came


def named(argv):
    """The settings file a command line names, else this account's own."""
    for at, word in enumerate(argv):
        if word == '--config' and at + 1 < len(argv):
            return Path(argv[at + 1])
        if word.startswith('--config='):
            return Path(word.partition('=')[2])
    return Path(os.environ.get('ASSISTANT_CONFIG') or Path.home() / '.local/share/personal-assistant/config.json')


def enter(argv=()):
    """Before anything else is imported. Whether this Machine is such a one."""
    try:
        never = json.loads(named(argv).expanduser().read_text(encoding='utf-8')).get('openclaw_off') == NEVER
    except (OSError, ValueError, AttributeError):
        never = False
    if never:
        for name, value in variables(Path.home()).items():
            os.environ.setdefault(name, value)
    return never
