"""What installer.py keeps track of in the nightly update's run: the part of the install it is in, so a failure ends with
that part's exit code (machine/update_watch.py INSTALL_PARTS) and its report and to-do can name it, and the wait for the
app to answer. An install by hand has no part and ends as it always did."""
import json
import sys
import time
import traceback
import urllib.request

from machine import update_watch

HEALTH_WAIT, NIGHTLY_HEALTH_WAIT = 120, 600  # seconds; at night nobody waits, and a slow computer may need them
_part = None  # the nightly update only


def begin(nightly):
    global _part
    _part = 'deps' if nightly else None


def at(part):
    global _part
    if _part:
        _part = part


def ended(main, argv=None):
    """main's exit code; for the nightly update a failure, also an error, ends with the code of the part it was in."""
    try:
        code = main(argv)
    except (SystemExit, Exception) as error:
        if not _part:
            raise
        code = 1
        if isinstance(error, SystemExit):
            print(error.code, file=sys.stderr, flush=True)
        else:
            traceback.print_exc()
    return next(c for c, part in update_watch.INSTALL_PARTS.items() if part == _part) if code and _part else code


def health(config, timeout):
    deadline = time.monotonic() + timeout  # not the wall clock: that runs on while a laptop sleeps in the middle of this
    url = f"http://127.0.0.1:{config.get('port', 8787)}/health"
    while True:
        try:
            with urllib.request.urlopen(url, timeout=3) as response:
                if json.loads(response.read()).get('ok'):
                    return True
        except (OSError, ValueError):
            pass
        if time.monotonic() >= deadline:
            return False
        time.sleep(1)
