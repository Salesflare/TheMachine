"""Prefer killing a heavy child to killing the server when the Linux memory ceiling is reached."""
import contextlib
import os
import sys
from pathlib import Path

LAYER = 0
IOPRIO_SYSCALL = {'x86_64': 251, 'aarch64': 30, 'arm64': 30}
# Node gives new objects up to 48 MB in every thread, and an `openclaw` command starts several. At 2 MB a piece the same
# command peaked at 370 MB instead of 522 (models status, 2026.11.33), as fast and for the same CPU time.
SMALL_YOUNG = '--max-semi-space-size=2'


def lowest_priority():
    """This thread at nice 19 and idle disk priority (Linux: both are per thread, and wacli started from it inherits
    them). Best effort: elsewhere, or refused, it runs as it is."""
    import platform  # noqa: PLC0415 - here: every openclaw command starts through this file
    import threading  # noqa: PLC0415
    with contextlib.suppress(Exception):
        os.setpriority(os.PRIO_PROCESS, threading.get_native_id(), 19)
    number = IOPRIO_SYSCALL.get(platform.machine())
    if number and platform.system() == 'Linux':
        with contextlib.suppress(Exception):  # ioprio_set(IOPRIO_WHO_PROCESS, this thread, IOPRIO_CLASS_IDLE)
            import ctypes  # here: a Python whose ctypes doesn't load still runs everything else
            ctypes.CDLL(None, use_errno=True).syscall(number, 1, threading.get_native_id(), 3 << 13)


def raise_score():
    """Best effort, Linux only. Call this in the child, never in the server."""
    if sys.platform == 'linux':
        with contextlib.suppress(OSError):
            Path('/proc/self/oom_score_adj').write_text('800', encoding='ascii')


def main(args):
    raise_score()
    os.environ['NODE_OPTIONS'] = ' '.join(filter(None, (os.environ.get('NODE_OPTIONS'), SMALL_YOUNG)))
    try:
        os.execvp(args[0], args)
    except OSError as error:
        sys.exit(f'{args[0]}: {error.strerror}')


if __name__ == '__main__':
    main(sys.argv[1:])
