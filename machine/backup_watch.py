"""Whether the built-in backup of a self-hosted Machine (machine/backup/core.py) still makes snapshots, for the owner's one to-do.

A night that failed is tried again hours later (backup.due), so one failure says nothing. Once no snapshot succeeded for
DAYS and at least TRIES tries in a row failed, the last of them within a day, the owner gets one to-do with the reason
(Store.backup_card). It closes itself after the next snapshot, or when the backup is turned off. A computer that was
only off or asleep brings none: it backs up as soon as it is on again. Plain functions of the backup's state; reads
nothing itself."""
import datetime as dt

from machine import i18n

LAYER = 0  # how the built-in backup went, from its state (a leaf)

DAYS = dt.timedelta(days=3)
TRIES = 3
FRESH = dt.timedelta(days=1)


def check(on, state, now):
    """{'status': 'off' or 'current'} (closes the to-do), {'status': 'needs', 'key': one per stretch, 'error', 'needs': the
    free disk space it takes when that was the reason} (makes it), or None when neither is known. `on`: the backup is turned on; `state`: backup.load_state."""
    if not on:
        return {'status': 'off'}
    last, failed = state.get('nightly') or {}, (state.get('failed') or {}).get('nightly')
    if not failed:
        return {'status': 'current'} if last else None
    since = last.get('at') or failed['since']
    age = lambda at: now - dt.datetime.fromisoformat(at)
    if failed['tries'] < TRIES or age(since) < DAYS or age(failed['at']) > FRESH:
        return None
    return {'status': 'needs', 'key': since, 'error': str(failed.get('error') or ''), 'needs': failed.get('needs')}


def card(found):
    """(title, body, signal) of the owner's to-do: plain words, no commands."""
    error = found['error']
    if found.get('needs'):
        why = i18n.t('Not enough free disk space for this backup. It needs about {} free.', found['needs'])
    elif 'not installed' in error:
        why = i18n.t('restic, the program that makes it, is not on this computer.')
    elif 'recovery key' in error:
        why = i18n.t('The place it goes to no longer opens with this Machine’s recovery key.')
    elif error.startswith('restic'):
        why = i18n.t('The place it goes to could not be used: the disk may be full or unplugged, or the server off.')
    elif error == 'PermissionError':
        why = i18n.t('A file it needs could not be read on this computer.')
    else:
        why = i18n.t('Putting it together on this computer stopped on an error. The disk may be full.')
    body = ' '.join((i18n.t('No backup was made for over 3 days.'), why,
                     i18n.t('The Machine keeps trying. Once it is fixed, press Back up now in Settings, General, Export. '
                            'This closes by itself after the next backup.')))
    return i18n.t('Your backup needs a look'), body, i18n.t('The nightly backup keeps failing.')
