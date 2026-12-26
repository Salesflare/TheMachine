"""Add only newer siblings OpenClaw can run. The model worker checks this on its normal tick."""
import json
import logging
import os
from pathlib import Path
import re
import shutil
import subprocess
import time

from machine import openclaw_cli, openclaw_gateway
from machine.credentials import openclaw_side
from machine.upkeep import memory_rebuild
from machine import model_family
from models import INCLUDED, openclaw_version, uncached_chatgpt_sol
import onboarding

LOG = logging.getLogger('personal-assistant')
STATE = 'model-discovery.json'
DAY = 86400
MAX_ROWS = 10000
REF = re.compile(r'([a-z0-9][a-z0-9._-]{0,39})/([a-zA-Z0-9.-]{1,120})')


class CheckFailed(Exception):
    """OpenClaw's command failed or did not return a usable catalog."""


def family(ref):
    """((provider, family), version), or None. Included AI's catalog is fixed."""
    match = REF.fullmatch(ref)
    if match and match[1] != INCLUDED:
        found = model_family.versioned(match[2])
        if found:
            return (match[1], found[0]), found[1]
    return None


def additions(allowed, rows, added, main, config):
    """One newest runnable entry per family, plus a first Sol for an Astra main."""
    siblings, newest, versions = {}, {}, {}
    for ref, entry in sorted(allowed.items()):
        found = family(ref)
        if found and isinstance(entry, dict):
            group, version = found
            if group not in siblings or version > versions[group]:
                siblings[group] = ref, entry
                versions[group] = version
    bootstrap = (main.partition('/')[0], model_family.GPT_SOL) if main in allowed and model_family.astra(main) else None
    if bootstrap in siblings or not isinstance(allowed.get(main), dict):
        bootstrap = None
    for ref in added:
        found = family(ref)
        if not found:
            continue
        group, version = found
        if group == bootstrap:  # the owner removed the Sol we added; don't seed the family again
            bootstrap = None
        if group in versions:
            versions[group] = max(versions[group], version)
    if bootstrap:
        siblings[bootstrap] = main, allowed[main]
        versions[bootstrap] = ()
    uncached = uncached_chatgpt_sol(config, main) if bootstrap else None
    for row in rows:
        if not isinstance(row, dict) or row.get('available') is not True or not isinstance(row.get('key'), str):
            continue
        ref = row['key']
        found = family(ref)
        if not found or ref in allowed or 'missing' in (row.get('tags') or ()):
            continue
        group, version = found
        if group not in versions or version <= versions[group]:
            continue
        if group == bootstrap and ref.partition('/')[2].lower() == uncached:
            continue
        # At the same version prefer the shorter id (e.g. a Claude alias over its dated snapshot).
        rank = version, -len(ref), ref
        if group not in newest or rank > newest[group]:
            newest[group] = rank
    return {rank[2]: {'from': siblings[group][0],
                       'entry': {key: value for key, value in siblings[group][1].items() if key != 'alias'}}
            for group, rank in newest.items()}


def _stamp(path):
    try:
        return path.stat().st_mtime_ns
    except OSError:
        return 0


def _load(path):
    try:
        state = json.loads(path.read_text())
    except FileNotFoundError:
        return {}
    return state if isinstance(state, dict) else {}


def _settings(path):
    try:
        content = path.read_text()
        try:
            settings = json.loads(content)
        except ValueError:
            settings = onboarding.json5(content)
        return settings if isinstance(settings, dict) else {}
    except (OSError, ValueError):
        return {}


def _allowlist(settings):
    defaults = ((settings.get('agents') or {}).get('defaults') or {})
    allowed = defaults.get('models')
    policy = (defaults.get('modelPolicy') or {}).get('allow') or ()
    if not isinstance(allowed, dict) or any(isinstance(key, str) and (key == '*' or key.endswith('/*'))
                                           for key in (*allowed, *policy)):
        return {}
    return allowed


def step(config, folder, run=openclaw_cli.try_run, now=None):
    """Do not count a busy slot, startup, or a memory rebuild as a check. Errors wait until the next check."""
    now = time.time() if now is None else now
    folder = Path(folder)
    path = Path(config.get('openclaw_config') or os.environ.get('OPENCLAW_CONFIG_PATH')
                or openclaw_gateway.state_dir(config) / 'openclaw.json').expanduser()
    mtime = _stamp(path)
    settings = _settings(path)
    allowed = _allowlist(settings)
    reload_mode = ((settings.get('gateway') or {}).get('reload') or {}).get('mode')
    if not allowed or not any(family(ref) for ref in allowed) or reload_mode in ('restart', 'off'):
        return False
    state_path = folder / STATE
    state = _load(state_path)
    state_dir = openclaw_gateway.state_dir(config)
    agents = memory_rebuild.agent_dirs(settings, state_dir)
    auth_files = [*(Path.home() / '.claude' / name for name in ('.credentials.json', 'the-machine-token.json')),
                  *(agent / 'auth-profiles.json' for agent in agents)]
    openclaw = str(config.get('openclaw') or 'openclaw')
    version = openclaw_version(config)
    launcher = shutil.which(openclaw) if not version else None
    stamp = [list(version) if version else (_stamp(Path(launcher)) if launcher else None),
             mtime, *map(_stamp, auth_files), openclaw_side.profile_routes(config)]
    if stamp == state.get('stamp') and now - state.get('checked', 0) < DAY:
        return False

    def rebuilding():
        return memory_rebuild.holding(folder) or memory_rebuild.rebuild_running(agents, time.time())

    if rebuilding() or openclaw_gateway.starting(config):
        return False
    env = {**os.environ, 'OPENCLAW_CONFIG_PATH': str(path), 'OPENCLAW_STATE_DIR': str(state_dir)}
    added = state.get('added', {})
    changed = False
    try:
        result = run([openclaw, 'models', 'list', '--all', '--json'], capture_output=True, text=True, timeout=90, env=env)
        rows = json.loads(result.stdout).get('models') if result.returncode == 0 else None
        if not isinstance(rows, list) or len(rows) > MAX_ROWS:
            raise CheckFailed()
        model = ((settings.get('agents') or {}).get('defaults') or {}).get('model')
        primary = model.get('primary') if isinstance(model, dict) else model
        new = additions(allowed, rows, added, primary.strip() if isinstance(primary, str) else '', config)
        if new:
            if _stamp(path) != mtime or rebuilding() or openclaw_gateway.starting(config):
                return False
            ops = [{'path': f'agents.defaults.models[{json.dumps(ref)}]', 'value': info['entry']} for ref, info in new.items()]
            result = run([openclaw, 'config', 'set', '--batch-json', json.dumps(ops)], capture_output=True, text=True,
                         timeout=90, env=env)
            if result.returncode != 0:
                raise CheckFailed()
            stamp[1] = _stamp(path)
            added.update({ref: {'from': info['from'], 'at': now, 'openclaw': stamp[0]} for ref, info in new.items()})
            LOG.info('model discovery added %d model(s)', len(new))
            changed = True
    except openclaw_cli.SlotBusy:
        return False
    except (CheckFailed, OSError, ValueError, AttributeError, subprocess.TimeoutExpired) as error:
        LOG.warning('model discovery did not finish error=%s', type(error).__name__)
    onboarding.write_private(state_path, json.dumps({'checked': now, 'stamp': stamp, 'added': added}, sort_keys=True))
    return changed
