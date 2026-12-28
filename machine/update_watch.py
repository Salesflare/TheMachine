"""Whether a self-hosted Machine's updates go in, for the team (an error report's signature) and the owner (one to-do).

The nightly update (scripts/release.py update --install, run by the-machine-update.timer on Linux and WSL, and by a
launchd agent on macOS) writes how each run went to STATE in the checkout's git folder: when it tried, how it ended
(current, busy or failed; moving until then), at which step a failed one stopped, and when the checkout was last on the newest signed
release (install.sh seeds that on the first install, so a fresh install starts current). The service reads it
(check) about once an hour:

- a run that failed at a step other than fetch (a refused signature, a move or an install that did not work) is
  `failed` right away; a fetch that failed (no network that night) only counts once the Machine is behind;
- `behind`: the checkout has not been on the newest release for more than BEHIND, for any reason: the timer is gone
  or switched off, the computer is off or asleep every night, something runs every night, or every run fails.

Either brings one to-do (Store.update_watch_card). It stays open through nights that tell nothing new (no network,
work running) and closes itself only once a run went in, or when the owner turns the update off; a later stretch
behind brings a new one. Also a content-free signature for the error reports (signatures): UpdateFailed with the
step, UpdateBehind with why. Nothing when the owner turned the nightly update off ("auto_update": false), on a hosted
Machine (its agent updates it) or outside a git checkout. Plain functions; reads only."""
import datetime as dt
import json
import subprocess
from pathlib import Path

import i18n

LAYER = 0  # how the last nightly update went, read from the checkout (a leaf)

STATE = 'machine-update'  # the same as scripts/release.py's
BEHIND = dt.timedelta(days=7)
CUT_OFF = dt.timedelta(hours=1)
STEPS = ('fetch', 'verify', 'disk', 'move', 'install', 'bridge')
# Which part of a nightly ./install.sh failed, by its exit code (machine/setup/nightly.py). STATE keeps the word as `part`.
# In all but the last the new version never started: scripts/release.py then goes back to the one before it.
INSTALL_PARTS = {20: 'deps', 21: 'openclaw', 22: 'config', 23: 'bridge', 24: 'service', 25: 'health'}
NOT_STARTED = ('deps', 'openclaw', 'config', 'bridge', 'service')
WHERE = ('scripts/release.py', 'update')  # where a report says it happened


def _git(app, *args, timeout=30):
    try:
        result = subprocess.run(['git', '-C', str(app), *args], capture_output=True, text=True, timeout=timeout)
    except (OSError, subprocess.TimeoutExpired):
        return None
    return result.stdout if result.returncode == 0 else None


def read(app):
    """The STATE the last update wrote, as a dict ({} when there is none)."""
    where = _git(app, 'rev-parse', '--git-path', STATE)
    try:
        state = json.loads((Path(app) / where.strip()).read_text()) if where else {}
    except (OSError, ValueError):
        return {}
    return state if isinstance(state, dict) else {}


def _when(text):
    try:
        found = dt.datetime.fromisoformat(str(text))
    except (TypeError, ValueError):
        return None
    return found if found.tzinfo else found.replace(tzinfo=dt.timezone.utc)


def wanted(config, app):
    """Whether this Machine updates itself at night: self-hosted, from git, not turned off."""
    return (config.get('auto_update', True) is not False and not str(config.get('manage_url') or '').startswith('https://')
            and (Path(app) / '.git').exists())


def platform():
    """Which update steps fit this computer: 'mac', 'windows-wsl' (Linux inside WSL2) or 'linux'; nothing more."""
    import sys
    if sys.platform == 'darwin':
        return 'mac'
    if not sys.platform.startswith('linux'):
        return ''
    try:
        return 'windows-wsl' if 'microsoft' in Path('/proc/sys/kernel/osrelease').read_text().lower() else 'linux'
    except OSError:
        return 'linux'


def check(config, app, now):
    """How the update stands, as {'status': ...}, or None when that is not known (no update has run or been installed
    here yet, or the last run neither went in nor counts yet: a night without network or with work running).
    - 'off': the owner turned it off, a hosted Machine or not from git;
    - 'current': the last run went in, so an earlier failure is over;
    - 'needs': the owner should hear, with failed, behind, step, why and key (one per stretch without a current
      update: the to-do's and the report's)."""
    if not wanted(config, app):
        return {'status': 'off'}
    state = read(app)
    current = _when(state.get('current_at'))
    if current is None:
        return None  # no baseline yet: scripts/release.py and install.sh write one on the first signed install
    step = state.get('step') if state.get('step') in STEPS else 'other'
    failed = state.get('outcome') == 'failed' and step != 'fetch' and (_when(state.get('tried')) or now) >= current
    behind = now - current > BEHIND
    if not (failed or behind):
        return {'status': 'current'} if state.get('outcome') == 'current' else None
    tried = _when(state.get('tried'))
    part = state.get('part') if step == 'install' and state.get('part') in INSTALL_PARTS.values() else ''
    why = (step if state.get('outcome') == 'failed' else 'busy' if state.get('outcome') == 'busy' else 'missed') \
        if tried and now - tried <= dt.timedelta(days=2) else 'missed'
    return {'status': 'needs', 'failed': failed, 'behind': behind, 'step': step, 'why': why, 'part': part,
            'key': current.isoformat(timespec='seconds'), 'tried': state.get('tried') or ''}


def cut_off(config, app, now):
    """Whether an update stopped halfway, by a power cut or a restart: its files moved, or were about to, and its install never came.
    One that still runs is younger than CUT_OFF."""
    state = read(app) if wanted(config, app) else {}
    tried = _when(state.get('tried'))
    return bool(state.get('outcome') == 'moving' and state.get('install_pending') and tried and now - tried > CUT_OFF)


def signatures(found):
    """(kind, message) of the error reports for what check found: words error_words.py allows, nothing of this computer."""
    out = []
    named = lambda step: f"install.{found['part']}" if step == 'install' and found.get('part') else step
    if found['failed']:
        out.append(('UpdateFailed', ': '.join(('update failed', named(found['step'])))))
    if found['behind']:
        out.append(('UpdateBehind', ': '.join(('update behind', named(found['why'])))))
    return out


def card(found):
    """(title, body, signal) of the owner's to-do: plain words, no commands, and what they can do where there is
    something (parts). The to-do's chat can look into it."""
    parts = {
        'deps': i18n.t('Node.js or Python on this computer is missing or too old for the newest version. Update it, and the next '
                       'nightly update goes in.'),
        'openclaw': i18n.t('A program The Machine runs on was not found on this computer. Once it is back, the next nightly update goes in.'),
        'config': i18n.t('The newest version could not use the settings file on this computer.'),
        'service': i18n.t('The newest version could not be started. Restart the computer, and the next nightly update tries again.'),
        'health': i18n.t('The newest version took too long to start. The next nightly update tries again.'),
    }
    reasons = {
        'verify': i18n.t('The newest version did not pass its signature check, so it was not installed.'),
        'disk': i18n.t('This computer’s disk is full. Free some space, and the next nightly update goes in.'),
        'move': i18n.t('Changes made on this computer got in the way of the newest version.'),
        'install': i18n.t('Installing the newest version did not work.'),
        'bridge': i18n.t('Installing the newest version did not work.'),
        'other': i18n.t('The update stopped on an error.'),
        'fetch': i18n.t('The newest version could not be downloaded.'),
        'busy': i18n.t('Something was running each night, so the update waited.'),
        'missed': i18n.t('The update has not run: the computer may be off or asleep at night, or the update is switched off.'),
    }
    lead = (i18n.t('The Machine has not been up to date for over a week.') if found['behind']
            else i18n.t('Last night’s update did not go in.'))
    step = found['why'] if found['behind'] else found['step']
    body = ' '.join((lead, step == 'install' and parts.get(found.get('part')) or reasons.get(step, reasons['other']),
                     i18n.t('Everything keeps working on the version you have. Ask in this to-do’s chat and The Machine '
                            'looks into it. This closes by itself once the update is in.')))
    return i18n.t('The update needs a look'), body, i18n.t('The nightly update did not go in.')
