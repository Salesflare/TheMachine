"""Loaded by every Python the test runner starts (scripts/test.py puts tests/ on its path).

A save starts small checks on the side (machine/app/routine_chat.py). One can still be writing next to the database while
a finished test removes its temporary folder: 'Directory not empty', on a test that passed. Removing is tried again for
two seconds; a folder that keeps filling after that still fails the test."""
import errno
import tempfile
import time

_cleanup = tempfile.TemporaryDirectory.cleanup


def cleanup(self):
    until = time.monotonic() + 2
    while True:
        try:
            return _cleanup(self)
        except OSError as error:
            if error.errno != errno.ENOTEMPTY or time.monotonic() > until:
                raise
        time.sleep(0.05)


tempfile.TemporaryDirectory.cleanup = cleanup
