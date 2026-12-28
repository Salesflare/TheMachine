"""The databases without the time they were last read (chattr +A, Linux only).

Linux writes down when a file was last read, at the first read after each change. For a database that changes all day that
makes nearly every read a small write to the disk, and while the disk is busy writing that read waits for it, on btrfs and on
ext4: a page, the to-do list and the chat stood still for seconds with nothing to compute. Nothing uses that time.

Always by another program: closing a database file here, after opening it for this, would let go of SQLite's own locks on it."""
import os
import subprocess
import sys

from machine.config import LOG

_DONE = set()  # the files asked already, by device and number: a restore puts other ones there


def leave(databases):
    """Stop it for these databases with their log files, once per file. A disk that can't is left as it is."""
    if not sys.platform.startswith('linux'):
        return
    found = {}
    for path in databases:
        for name in (str(path), f'{path}-wal', f'{path}-shm'):
            try:
                at = os.stat(name)
            except OSError:
                continue
            if (at.st_dev, at.st_ino) not in _DONE and at.st_uid == os.getuid():  # only its owner can
                found[os.path.realpath(name)] = (at.st_dev, at.st_ino)
    if not found:
        return
    _DONE.update(found.values())
    try:
        done = subprocess.run(['chattr', '+A', '--', *found], stdin=subprocess.DEVNULL, capture_output=True, timeout=30, check=False).returncode
    except (OSError, subprocess.SubprocessError) as error:
        done = type(error).__name__
    LOG.info('database read times off files=%d result=%s', len(found), done)
