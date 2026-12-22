"""One command where there is no systemd to hold it (a Mac, or The Machine not run as a service): a small program of its own
beside the app. It starts the command in its own process group, writes the exit code down, and ends the group when its
time is over or when the app lets go of its input, which also happens when the app itself dies. Run by commands.py as a
file; its order is one line of JSON on its input."""
import contextlib
import json
import os
import select
import signal
import subprocess
import sys
import time

LAYER = 0
GRACE = 5  # seconds a command gets to end by itself


def main():
    order = json.loads(sys.stdin.buffer.raw.readline())
    given = os.open(os.devnull, os.O_RDONLY)
    try:
        child = subprocess.Popen([order['shell'], '-c', order['command']], stdin=given, start_new_session=True)
    except OSError as error:
        print(f"{order['shell']}: {error.strerror}", flush=True)
        return written(order['status'], 127)
    until, told = time.monotonic() + order['seconds'] if order['seconds'] else None, False
    while told is False or alive(child.pid):  # what it left running stays, as long as the run does
        if not told and child.poll() is not None:
            told = True
            written(order['status'], child.returncode if child.returncode >= 0 else 128 - child.returncode)
            continue
        if select.select([0], [], [], 0.02 if not told else 0.5)[0] or (until and time.monotonic() > until):
            return end(child)


def written(path, code):
    with open(path, 'w', encoding='ascii') as file:
        file.write(f'{code}\n')


def alive(group):
    try:
        os.killpg(group, 0)
    except OSError:
        return False
    return True


def end(child):
    for sign, wait in ((signal.SIGTERM, GRACE), (signal.SIGKILL, 1)):
        with contextlib.suppress(OSError):
            os.killpg(child.pid, sign)
        over = time.monotonic() + wait
        while time.monotonic() < over:
            child.poll()
            if not alive(child.pid):
                return
            time.sleep(0.02)


if __name__ == '__main__':
    main()
