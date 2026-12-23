"""The files of a confirmed step, put where the browser finds them. The browser takes uploads only from a folder in /tmp, and the
app's service can have a /tmp of its own (PrivateTmp=true, on a Linux that allows it for a user's services): a file written there
is one Chrome never sees. Then this same file writes them, as a small program of its own outside the service."""
import base64
import json
import os
import subprocess
import sys
from pathlib import Path

LAYER = 0
SECONDS = 60
MOUNTS = '/proc/self/mountinfo'


def put(folder, files):
    """files, as (name, bytes), written into folder for the owner's own eyes only. Their paths. ValueError when they can't get there."""
    if not own_tmp(folder):
        return write(folder, files)
    order = json.dumps({'folder': str(folder), 'files': [[name, base64.b64encode(data).decode()] for name, data in files]}).encode()
    try:
        done = subprocess.run(['systemd-run', '--user', '--quiet', '--collect', '--pipe', '--wait', '--description=The Machine: files for the browser',
                               '--working-directory=/', '--', sys.executable, '-I', str(Path(__file__).resolve())], input=order, capture_output=True, timeout=SECONDS)
        return json.loads(done.stdout)
    except (OSError, ValueError, subprocess.SubprocessError):
        raise ValueError('they could not be put where the browser finds them') from None


def own_tmp(folder):
    """Whether this process has its own version of the place that folder is in. Never on macOS, nor where systemd leaves PrivateTmp out."""
    real = os.path.realpath(folder)
    try:
        lines = Path(MOUNTS).read_text().splitlines()
    except OSError:
        return False
    return any('/systemd-private-' in root and real.startswith(place + '/') for root, place in (line.split()[3:5] for line in lines))


def write(folder, files):
    folder = Path(folder)
    folder.mkdir(parents=True, exist_ok=True, mode=0o700)
    paths = []
    for name, data in files:
        path = folder / name
        if path.is_symlink():
            path.unlink()
        fd = os.open(path, os.O_WRONLY | os.O_CREAT | os.O_TRUNC | getattr(os, 'O_NOFOLLOW', 0), 0o600)
        with os.fdopen(fd, 'wb') as out:
            out.write(data)
        paths.append(str(path))
    return paths


if __name__ == '__main__':
    os.umask(0o077)  # as the app's service has it
    given = json.loads(sys.stdin.buffer.read())
    sys.stdout.write(json.dumps(write(given['folder'], [(name, base64.b64decode(data)) for name, data in given['files']])))
