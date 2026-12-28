"""Settings, Export, Backup: the built-in backup of a self-hosted Machine (machine/backup/core.py) from the dashboard. A mixin of
assistant.App (APP_MIXINS); docs/configuration.md#backup, docs/help/backup.md.

- backup_status: on or off, the recovery key's id (never the key), the last snapshot and check, the last failure,
  whether restic is installed, whether a snapshot runs now;
- backup_setup: turns it on with a place the owner names, and answers with the recovery key, once. The key is in
  that answer only: never kept, logged or in a later status. The first snapshot follows in a thread;
- backup_key: a new recovery key in place of the current one, answered once the same way, with a snapshot after;
- backup_now: a snapshot now, in a thread;
- backup_review: after a restore, one setting it kept as the snapshot had it or restricted, kept as it is or put
  back (machine/backup/review.py); backup_status lists them, by name.

On a hosted Machine the backup is the server's (cloud/backups.py): backup_status gives its recovery key's id and
whether the server has added it yet, backup_key makes one (backup.hosted_key: here, so the server never sees it), and
setup and Back up now refuse."""
import json
import logging
import shutil
import sys
import threading
from pathlib import Path

from machine.backup import core as backup
from machine.backup import review as backup_review
import timeutil
from machine.owner_error import OwnerError

LOG = logging.getLogger('personal-assistant')

INSTALL = (('apt', 'sudo apt install restic'), ('dnf', 'sudo dnf install restic'), ('pacman', 'sudo pacman -S restic'),
           ('zypper', 'sudo zypper install restic'), ('apk', 'sudo apk add restic'))


def install_command(platform=None):
    """The command that installs restic on this computer; '' when we don't know its package manager."""
    platform = platform or sys.platform
    if platform == 'darwin':
        return 'brew install restic'
    if platform == 'win32':
        return 'winget install restic.restic'
    return next((command for tool, command in INSTALL if shutil.which(tool)), '')


class BackupApp:
    ACTIONS = {'backup_status': 'backup_status_action', 'backup_setup': 'backup_setup_action',
               'backup_key': 'backup_key_action', 'backup_now': 'backup_now_action', 'backup_review': 'backup_review_action'}
    backup_paths = {}  # backup.nightly's workspace, openclaw_home and home: its defaults, or a test's folders

    def _backup_hosted(self):
        return bool((getattr(self, 'config', None) or {}).get('manage_url'))

    def _backup_owner(self, owner_dashboard, hosted_too=False):
        if not owner_dashboard:
            raise OwnerError('Backup is only in your own dashboard.')
        if self._backup_hosted() and not hosted_too:
            raise OwnerError('Your server backs up this Machine every night by itself.')
        if not getattr(self, 'config_path', None):
            raise OwnerError('Backup needs a Machine with its own settings file.')

    def _backup_config(self):
        return json.loads(Path(self.config_path).expanduser().read_text())

    def _backup_later(self):
        """The snapshot in a thread of its own, so setup and a new key answer at once, with the key."""
        if backup.RUNNING.locked():
            return
        def run():
            try:
                backup.nightly(self.config_path, timeutil.clock(), **self.backup_paths)
            except Exception as error:  # noqa: BLE001 - state.json keeps the failure; the night tries again
                LOG.error('backup error=%s', type(error).__name__)
        threading.Thread(target=run, name='backup-now', daemon=True).start()

    def backup_status_action(self, name, args, owner_dashboard):
        self._backup_owner(owner_dashboard, hosted_too=True)
        config = self._backup_config()
        if self._backup_hosted():
            return backup.hosted_status(config['database'])
        found = backup.status(config, config['database'])
        there = bool(shutil.which(backup.settings(config)['restic']))
        return {**found, 'hosted': False, 'restic': there, 'install': '' if there else install_command(),
                'running': backup.RUNNING.locked(), 'review': self._backup_review(config)}

    def _backup_review(self, config):
        store = getattr(self, 'store', None)
        return backup_review.shown(config['database'], store, config, getattr(self, 'fleet', None)) if store is not None else []

    def backup_review_action(self, name, args, owner_dashboard):
        self._backup_owner(owner_dashboard)
        args = args or {}
        if args.get('choice') not in ('keep', 'back'):
            raise OwnerError('Keep it or put it back.')
        try:
            backup_review.settle(self._backup_config()['database'], self.store, self.config_path, args.get('id'), args['choice'],
                                 fleet=getattr(self, 'fleet', None))
        except ValueError as error:  # OwnerError included: a setting that can't be put back here, or a rule it no longer takes
            raise OwnerError(str(error) if isinstance(error, OwnerError) else 'This one can’t be put back here. Change it in Settings.') from None
        return self.backup_status_action('backup_status', {}, owner_dashboard)

    def backup_setup_action(self, name, args, owner_dashboard):
        self._backup_owner(owner_dashboard)
        where = str((args or {}).get('repository') or '').strip()
        if not where:
            raise OwnerError('Say where the backup goes: a folder on another disk, or a restic repository.')
        if backup.settings(self._backup_config())['on']:
            raise OwnerError('Backup is on already.')
        try:
            made = backup.setup(self.config_path, where, binary=backup.settings(self._backup_config())['restic'])
        except backup.BackupError as error:
            raise OwnerError(str(error)) from None
        self._backup_later()
        return {**self.backup_status_action(name, args, owner_dashboard), 'running': True, 'new_key': made['key']}

    def backup_key_action(self, name, args, owner_dashboard):
        self._backup_owner(owner_dashboard, hosted_too=True)
        if self._backup_hosted():
            try:
                made = backup.hosted_key(self.config_path)
            except backup.BackupError as error:
                raise OwnerError(str(error)) from None
            return {**self.backup_status_action(name, args, owner_dashboard), 'new_key': made['key']}
        if backup.RUNNING.locked():
            raise OwnerError('A backup is running. Try again when it’s done.')
        try:
            made = backup.new_key(self.config_path, snapshot=False)
        except backup.BackupError as error:
            raise OwnerError(str(error)) from None
        self._backup_later()
        return {**self.backup_status_action(name, args, owner_dashboard), 'running': True, 'new_key': made['key']}

    def backup_now_action(self, name, args, owner_dashboard):
        self._backup_owner(owner_dashboard)
        if not backup.settings(self._backup_config())['on']:
            raise OwnerError('Backup is off. Set it up first.')
        self._backup_later()
        return {**self.backup_status_action(name, args, owner_dashboard), 'running': True}
