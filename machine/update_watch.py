"""Whether a self-hosted Machine's updates go in, for the team (an error report's signature) and the owner (one to-do).

The nightly update (scripts/release.py update --install, run by the-machine-update.timer on Linux and WSL, and by a
launchd agent on macOS) writes how each run went to STATE in the checkout's git folder: when it tried, how it ended
(current, busy or failed), at which step a failed one stopped, and when the checkout was last on the newest signed
release. The service reads it (check) about once an hour:

- a run that failed at a step other than fetch (a refused signature, a move or an install that did not work) is
  `failed` right away; a fetch that failed (no network that night) only counts once the Machine is behind;
- `behind`: the checkout has not been on the newest release for more than BEHIND, for any reason: the timer is gone
  or switched off, the computer is off or asleep every night, something runs every night, or every run fails. When
  the update never wrote STATE, the date of the newest release in the checkout counts instead, so a Machine whose
  timer never ran is seen too.

Either brings one to-do (Store.update_watch_card) that closes itself once the update is in, and a content-free
signature for the error reports (report): UpdateFailed with the step, UpdateBehind with why. Nothing when the owner
turned the nightly update off ("auto_update": false), on a hosted Machine (its agent updates it) or outside a git
checkout. Plain functions; reads only."""
import datetime as dt
import json
import re
import subprocess
from pathlib import Path

import i18n

LAYER = 0  # how the last nightly update went, read from the checkout (a leaf)

STATE = 'machine-update'  # the same as scripts/release.py's
BEHIND = dt.timedelta(days=7)
STEPS = ('fetch', 'verify', 'move', 'install', 'bridge')
TAG = re.compile(r'release-(\d{8})-(\d{4})')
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


def released_at(app):
    """When the newest release this checkout contains was cut (from its tag's name), else None."""
    found = [m for name in (_git(app, 'tag', '--merged', 'HEAD', '--list', 'release-*') or '').split()
             if (m := TAG.fullmatch(name))]
    if not found:
        return None
    day, time = max(m.groups() for m in found)
    return dt.datetime.strptime(day + time, '%Y%m%d%H%M').replace(tzinfo=dt.timezone.utc)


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


def check(config, app, now):
    """{failed, behind, step, why, key} when the owner should hear about the update, else None. `key`: one per stretch
    without a current update (the to-do's and the report's)."""
    if not wanted(config, app):
        return None
    state = read(app)
    current = max(filter(None, (_when(state.get('current_at')), released_at(app))), default=None)
    if current is None:
        return None  # no release in this checkout and no update run: nothing to compare with
    step = state.get('step') if state.get('step') in STEPS else 'other'
    failed = state.get('outcome') == 'failed' and step != 'fetch' and (_when(state.get('tried')) or now) >= current
    behind = now - current > BEHIND
    if not (failed or behind):
        return None
    tried = _when(state.get('tried'))
    why = (step if state.get('outcome') == 'failed' else 'busy' if state.get('outcome') == 'busy' else 'missed') \
        if tried and now - tried <= dt.timedelta(days=2) else 'missed'
    return {'failed': failed, 'behind': behind, 'step': step, 'why': why, 'key': current.isoformat(timespec='seconds'),
            'tried': state.get('tried') or ''}


def signatures(found):
    """(kind, message) of the error reports for what check found: words error_words.py allows, nothing of this computer."""
    out = []
    if found['failed']:
        out.append(('UpdateFailed', f"update failed: {found['step']}"))
    if found['behind']:
        out.append(('UpdateBehind', f"update behind: {found['why']}"))
    return out


def card(found):
    """(title, body, signal) of the owner's to-do: plain words, no commands. The to-do's chat can look into it."""
    reasons = {
        'verify': i18n.t('The newest version did not pass its signature check, so it was not installed.'),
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
    body = ' '.join((lead, reasons.get(found['why'] if found['behind'] else found['step'], reasons['other']),
                     i18n.t('Everything keeps working on the version you have. Ask in this to-do’s chat and The Machine '
                            'looks into it. This closes by itself once the update is in.')))
    return i18n.t('The update needs a look'), body, i18n.t('The nightly update did not go in.')
