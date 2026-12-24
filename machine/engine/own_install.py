"""The installer's part for a computer without OpenClaw: it isn't asked for, installed or named, and the AI is chosen here."""
import json
import os
import shutil

import onboarding
from machine import openclaw_off, own_place
from machine.engine import host, own_ai, own_bring, release

brought = []  # own_bring.Found: with OpenClaw here, what the owner's yes takes along (without_it)


def never(path):
    """Whether this Machine never had OpenClaw: config.json says so, or it is a first install on a computer without it, or beside it."""
    if path.exists():
        try:
            return openclaw_off.never(json.loads(path.read_text()))
        except (OSError, ValueError):
            return False
    return bool(brought) or not shutil.which('openclaw') and not onboarding.openclaw_settings()


def enter(paths):
    """own_place.enter() for the installer, whose first run has no config.json yet."""
    if never(paths.config):
        for name, value in own_place.variables(paths.home).items():
            os.environ.setdefault(name, value)


def without_it(paths, ui):
    """A first install next to an OpenClaw: whether the Machine works by itself instead, with the model and keys from there. One question, and
    Enter keeps it as it was: with that OpenClaw."""
    if paths.config.exists() or never(paths.config):
        return False
    found = own_bring.there()
    if not found or not ui.yes('\nOpenClaw is on this computer. Your Machine can also work without it, with the model and keys you set up there;'
                               ' your OpenClaw stays as it is. Copy them and work without OpenClaw?', False):
        return False
    brought[:] = found
    enter(paths)
    return True


def ready(paths, say):
    """Its folders, and an engine that starts: nobody else does the AI work there, so without one the install stops."""
    for folder in (paths.workspace, own_place.ai_folder(paths.home)):
        folder.mkdir(mode=0o700, parents=True, exist_ok=True)
    own_place.ai_folder(paths.home).chmod(0o700)  # also one that was there
    if release.starts(host.program({'database': str(paths.data / 'events.sqlite')})):
        return True
    say('FAIL  the part that runs your AI could not be fetched or does not start here. Check the internet connection, then run ./install.sh again.')
    return False


def offer_ai(config, ui, claude):
    """This computer's Claude Code with one yes (`claude`: installer.offer_claude), else a key. Every step can be skipped."""
    if own_ai.chosen(config) or brought and own_bring.bring(config, brought, ui):
        return
    if brought and brought[0].provider == 'chatgpt':
        return  # it was said where to sign in
    try:
        choice = {'provider': 'claude'} if claude(ui) else None
        if not choice:
            ui.say('\nYour Machine needs an AI. ChatGPT, or another provider\'s key: choose it in the dashboard, under Settings, Model. Or use an Anthropic API key here: ' + own_ai.KEYS['anthropic'])
            key = ui.secret('Paste the key (it doesn\'t show; Enter skips this)')
            choice = {'provider': 'anthropic', 'key': key} if key else None
        if choice:
            ui.say('  Trying it with one short question...')
            return ui.say(f'  ✓ Your Machine uses {own_ai.NAMES[choice["provider"]]} ({own_ai.choose(config, **choice)})')
    except own_ai.Refused as refused:
        return ui.say(f'  ✗ {refused}\n    Try again: assistant ai')
    except (KeyboardInterrupt, EOFError):
        pass
    ui.say('\n  No AI chosen yet. Choose one in the dashboard, under Settings, Model.')


def next_step(config):
    return ['  - Choose your AI in the dashboard: Settings, Model (or: assistant ai)'] if openclaw_off.never(config) and not own_ai.chosen(config) else []
