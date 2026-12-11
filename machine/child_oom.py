"""Prefer killing a heavy child to killing the server when the Linux memory ceiling is reached."""
import contextlib
import os
import sys
from pathlib import Path

LAYER = 0


def raise_score():
    """Best effort, Linux only. Call this in the child, never in the server."""
    if sys.platform == 'linux':
        with contextlib.suppress(OSError):
            Path('/proc/self/oom_score_adj').write_text('800', encoding='ascii')


def main(args):
    raise_score()
    try:
        os.execvp(args[0], args)
    except OSError as error:
        sys.exit(f'{args[0]}: {error.strerror}')


if __name__ == '__main__':
    main(sys.argv[1:])
