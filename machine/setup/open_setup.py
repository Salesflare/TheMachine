"""Whether ./install.sh is asking its questions in a terminal: the nightly update (scripts/release.py) leaves the files alone
then, for one night. A lock the setup's process holds says so, never the file by itself: it ends with that process however
that ends, so a file left behind means nothing."""
import contextlib
import subprocess
import time
from pathlib import Path

import portable
import timeutil

FILE = 'machine-setup-open'  # in the checkout's git folder, beside the update's own state


def _path(app):
    """None for an install that isn't from git: nothing updates it at night."""
    try:
        found = subprocess.run(['git', '-C', str(app), 'rev-parse', '--git-path', FILE], capture_output=True, text=True, timeout=30)
    except (OSError, subprocess.TimeoutExpired):
        return None
    return Path(app) / found.stdout.strip() if found.returncode == 0 and found.stdout.strip() else None


@contextlib.contextmanager
def held(app, tries=5):
    """Around the setup. It never waits for another one in a second terminal, nor stops for a folder it can't write."""
    path, handle = _path(app), None
    with contextlib.suppress(OSError):
        handle = path and path.open('a')
    try:
        for _ in range(tries if handle else 0):
            try:
                portable.lock(handle, blocking=False)
            except BlockingIOError:  # opened() looks for an instant; a second setup holds it to its end
                time.sleep(0.05)
                continue
            with contextlib.suppress(OSError):
                handle.truncate(0)
                handle.write(timeutil.clock().isoformat())
                handle.flush()
            break
        yield
    finally:
        if handle:
            handle.close()  # and the lock with it


def opened(app):
    """When the setup that is open now was opened, as text that tells it from the next one; '' when none is."""
    path = _path(app)
    try:
        if not path:
            return ''
        with path.open('r+') as handle:
            try:
                portable.lock(handle, blocking=False)
            except BlockingIOError:
                return path.read_text().strip() or 'open'
            return ''
    except OSError:
        return ''
