"""Everyone who works on Claude Opus 5.5 goes to Opus 5.6 once, whoever picked it: the main model, its fallbacks, drafts' own model
(`job_models`), the one for chats and those picked in a to-do, on a Claude plan, an Anthropic key or OpenRouter. The thinking level stays.

A model only moves when the new one answered a short question of its own here. Until then 5.5 stays, without a word: the plan or the
account may not have it (claude_plan.refused), the sign-in may have ended, or this OpenClaw or `claude` program doesn't know it yet.
It is asked again a day later, sooner once a sign-in changed. What moved is never moved again, so whoever picks 5.5 after that keeps it.

OpenClaw's settings are changed by its own command, as model_discovery.py adds a model there. Without OpenClaw they are our own file."""
from __future__ import annotations

import importlib
import json
import logging
import os
from pathlib import Path
import re
import subprocess
import time

import chat_model
import model_check
import model_fallback
import onboarding
from machine import claude_plan, openclaw_cli, openclaw_gateway, openclaw_off
from machine.credentials import openclaw_side
from machine.credentials.vault import write_private
from machine.upkeep import memory_rebuild
from models import INCLUDED

LOG = logging.getLogger('personal-assistant')
STATE = 'opus-5-6.json'
DAY, SOON = 86400, 3600  # asked again after; and the soonest, when a sign-in changed
OLD = re.compile(r'((?:claude-cli|anthropic)/claude-opus-5-|openrouter/anthropic/claude-opus-5\.)5((?:[@:].+)?)')


def newer(ref):
    """The same model's place in 5.6, or None when this isn't 5.5."""
    found = OLD.fullmatch(ref) if isinstance(ref, str) else None
    return found and found[1] + '6' + found[2]


def plain(ref):
    return ref.partition('@')[0]


def _load(folder):
    try:
        found = json.loads((Path(folder) / STATE).read_text())
    except (OSError, ValueError):
        return {}
    return found if isinstance(found, dict) else {}


def in_use(config, connect):
    """Each 5.5 that something here works on."""
    main, fallbacks = model_fallback.configured(config)
    jobs = config.get('job_models') if isinstance(config.get('job_models'), dict) else {}
    with connect() as db:
        chats = [row[0] for row in db.execute('SELECT DISTINCT model FROM chat_models WHERE model IS NOT NULL')]
    refs = [main, *fallbacks, *jobs.values(), (config.get('chat_model') or {}).get('model'), *chats]
    return list(dict.fromkeys(ref for ref in refs if newer(ref)))


def step(app, save, run=openclaw_cli.try_run, now=None):
    """One look, for the model worker. save: save_hours, for config.json. Whether something moved."""
    now, folder, config = time.time() if now is None else now, app.store.path.parent, app.config
    state = _load(folder)
    left = state.get('left')  # those that still have to move; None before the first look that could tell
    if left == []:
        return False
    refs = [ref for ref in in_use(config, app.store.connect) if left is None or ref in left]
    main = model_fallback.configured(config)[0]
    away = not main or main.startswith(INCLUDED + '/')  # no sign-in yet, or Included AI while theirs has ended: their own model comes back later
    if not refs:
        if not away:
            _keep(folder, {**state, 'left': []})
        return False
    signed, since = model_check.sign_in_stamp(config), now - state.get('checked', 0)
    if since < SOON or since < DAY and signed == state.get('signed'):
        return False
    try:
        there = [ref for ref in refs if answers(config, folder, ref, run)]
        done = [ref for ref in there if move(app, ref, save, run)]
    except (openclaw_cli.SlotBusy, Later):
        return False  # not a look: on the next round again
    after = left if away else refs
    after = after and [ref for ref in after if ref not in done]
    _keep(folder, {**state, 'checked': now, 'signed': model_check.sign_in_stamp(config), 'left': after})
    if done:
        LOG.info('models moved to Opus 5.6 count=%d', len(done))
    return bool(done)


def _keep(folder, state):
    onboarding.write_private(Path(folder) / STATE, json.dumps(state, sort_keys=True))


class Later(Exception):
    """OpenClaw's settings can't be changed right now."""


def answers(config, folder, ref, run):
    """Whether 5.6 does the work here where this 5.5 does it now, asked with nothing of the owner's."""
    new = plain(newer(ref))
    if chat_model.claude_code(config, plain(ref)) and not chat_model.claude_code(config, new):
        new = 'claude-cli/' + new.partition('/')[2]  # the `claude` program, which their settings name for 5.5 alone
    if not openclaw_off.on(config) and not _listed(config, folder, ref, run):
        return False
    try:
        if openclaw_off.on(config):
            untried = importlib.import_module('machine.engine.route').untried(config, *new.split('/', 1))  # far above this one
            if untried:  # none of us checked this one, as with some of OpenRouter's: its trial first, or work would wait for that
                return not importlib.import_module('machine.engine.trial').run(config, untried, by_itself=True)
        return bool(model_fallback.turn(config, new, run)[0]) and not claude_plan.said_no(new)
    except openclaw_cli.SlotBusy:
        raise
    except (OSError, subprocess.TimeoutExpired):
        return False


def _openclaw(config, args, run):
    result = run([str(config.get('openclaw') or 'openclaw'), *args], capture_output=True, text=True, timeout=90,
                 env={**os.environ, 'OPENCLAW_CONFIG_PATH': str(openclaw_side.settings_file(config)), 'OPENCLAW_STATE_DIR': str(openclaw_gateway.state_dir(config))})
    return result.stdout if result.returncode == 0 else None


def _file(config):
    try:
        found = json.loads(openclaw_side.settings_file(config).read_text(encoding='utf-8'))
    except (OSError, ValueError):
        return {}
    return found if isinstance(found, dict) else {}


def _set(config, folder, ops, run):
    """OpenClaw's own command writes these settings, never during a memory rebuild, which a change would start anew."""
    settings = _file(config)
    mode = ((settings.get('gateway') or {}).get('reload') or {}).get('mode')
    if mode in ('restart', 'off') or openclaw_gateway.starting(config) or memory_rebuild.holding(folder) \
            or memory_rebuild.rebuild_running(memory_rebuild.agent_dirs(settings, openclaw_gateway.state_dir(config)), time.time()):
        raise Later
    return _openclaw(config, ['config', 'set', '--batch-json', json.dumps(ops)], run) is not None


def _listed(config, folder, ref, run):
    """Whether OpenClaw knows 5.6, and lets it be used: it goes beside 5.5 in the owner's list of allowed models when they have one."""
    new, old = plain(newer(ref)), plain(ref)
    if new.startswith('anthropic/') and not chat_model.claude_code(config, old):  # a key of theirs, which OpenClaw uses itself
        try:
            rows = json.loads(_openclaw(config, ['models', 'list', '--all', '--provider', new.partition('/')[0], '--json'], run) or '{}').get('models') or []
        except (ValueError, AttributeError):
            return False
        if not any(isinstance(row, dict) and row.get('key') == new and 'missing' not in (row.get('tags') or ()) for row in rows):
            return False
    allowed = chat_model.openclaw_settings(config).get('models')
    if isinstance(allowed, dict) and allowed and new not in allowed:
        entry = {key: value for key, value in (allowed.get(old) or {}).items() if key != 'alias'}
        if not _set(config, folder, [{'path': f'agents.defaults.models[{json.dumps(new)}]', 'value': entry}], run):
            return False
    listed = (chat_model.openclaw_settings(config).get('modelPolicy') or {}).get('allow')  # read after that write: 2026.11.33 makes it then, without the new one
    if isinstance(listed, list) and listed and not {new, new.partition('/')[0] + '/*', '*'} & set(listed):
        return _set(config, folder, [{'path': 'agents.defaults.modelPolicy.allow', 'value': [*listed, new]}], run)
    return True


def _model(config, ref):
    """agents.defaults.model with this 5.5 moved, in the form it has there; None when it isn't in it."""
    kept = chat_model.openclaw_settings(config).get('model')
    if isinstance(kept, str):
        return newer(ref) if kept.strip() == ref else None
    if not isinstance(kept, dict):
        return None
    to = lambda one: newer(ref) if isinstance(one, str) and one.strip() == ref else one  # noqa: E731
    primary = to(kept.get('primary'))
    found = {**kept, 'primary': primary}
    if isinstance(kept.get('fallbacks'), list):
        found['fallbacks'] = [one for one in dict.fromkeys(map(to, kept['fallbacks'])) if one != primary]
    return found if found != kept else None


def move(app, ref, save, run):
    """This 5.5 in every place. Whether it is out of all of them."""
    config, new, folder = app.config, newer(ref), app.store.path.parent
    if model := _model(config, ref):
        if openclaw_off.ours(config):
            if not _own_file(config, ref, model):
                return False
        elif openclaw_off.on(config):
            return False  # its command doesn't run here, and its file isn't ours to write
        elif not _set(config, folder, [{'path': 'agents.defaults.model', 'value': model}], run) or _model(config, ref):
            return False
    jobs, chat = config.get('job_models'), config.get('chat_model')
    values = {}
    if isinstance(jobs, dict) and ref in jobs.values():
        values['job_models'] = {job: new if one == ref else one for job, one in jobs.items()}
    if isinstance(chat, dict) and chat.get('model') == ref:
        values['chat_model'] = {**chat, 'model': new}
    if values and getattr(app, 'config_path', None):
        save(app.config_path, values, by='system')
        config.update(values)
    with app.store.connect() as db:
        chat_model.moved(db, ref, new)
    return True


def _own_file(config, ref, model):
    """The same in our own settings file, whole or not at all."""
    path = Path(openclaw_off.ai(config)['openclaw_config']).expanduser()
    try:
        settings = json.loads(path.read_text(encoding='utf-8'))
        defaults = settings['agents']['defaults']
    except (OSError, ValueError, LookupError, TypeError):
        return False
    defaults['model'], allowed, old, new = model, defaults.get('models'), plain(ref), plain(newer(ref))
    if isinstance(allowed, dict) and allowed and new not in allowed:
        allowed[new] = {key: value for key, value in (allowed.get(old) or {}).items() if key != 'alias'}
    write_private(path, (json.dumps(settings, indent=2) + '\n').encode())
    return True
