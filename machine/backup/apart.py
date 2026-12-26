"""Putting a snapshot together and clearing it away again, and an export from Settings, in a program of its own beside the
service.

It reads every file for keys (a search through a megabyte or two at a time), copies the databases, cuts the large ones into
hundreds of thousands of files and overwrites those after. Python runs one calculation at a time in a process, so in the
service every page waited for each such search and each file, over and over, for as long as the backup took; and the memory
for the list of files stayed. Here it has a Python of its own, and the service only waits for it.

A snapshot's is given folders, never a key: databases are copied sealed. An export's gets the passphrase the owner picked,
over its pipe only, and reads the message key as the service does: an export is sealed with the one and opens the other. What fails in it fails the run as it would in the service:
noted, cleared and tried again later. Where no program can start, the work happens in the service."""
import json
import math
import os
import signal
import subprocess
import sys
import threading
from pathlib import Path

from machine import child_oom

LAYER = 0  # starts this file's own program; what that does is core's
STOPPING = 10  # seconds
# All it gets of the service's settings: where things are, never a key or a token
PLACES = frozenset(('HOME', 'USER', 'LOGNAME', 'USERPROFILE', 'SYSTEMROOT', 'PATH', 'LD_LIBRARY_PATH', 'LANG', 'LC_ALL', 'LC_CTYPE', 'TZ', 'TMPDIR', 'TEMP', 'TMP',
                    'PYTHONPATH', 'PYTHONHOME', 'PYTHONUSERBASE', 'XDG_CONFIG_HOME', 'XDG_DATA_HOME', 'XDG_STATE_HOME', 'XDG_CACHE_HOME', 'OPENCLAW_HOME',
                    'OPENCLAW_WORKSPACE', 'OPENCLAW_STATE_DIR', 'OPENCLAW_CONFIG_PATH', 'CLAUDE_CONFIG_DIR', 'CODEX_HOME', 'GBRAIN_HOME', 'ASSISTANT_CONFIG',
                    'ASSISTANT_TIMEZONE', 'THE_MACHINE_SANDBOX', 'MESSAGE_PROTECTION_TEST',
                    'XDG_RUNTIME_DIR', 'DBUS_SESSION_BUS_ADDRESS'))  # the last two: where the keyring is (machine/message_keyring.py)
MEMORY = 512 << 20  # bytes of its own at least; a quarter of the computer's where that is more (100,000 files take some 300 MB)


class Failed(Exception):
    """The program did not finish: the error's type, as the run notes it."""


def run(work, *given):
    """core.APART[work](*given), given and answered as JSON over its pipes. Raises core's NoRoom and
    BackupError and an export's MoveError as they were, else Failed."""
    from machine.backup import core  # noqa: PLC0415 - core uses this file
    try:
        child = subprocess.Popen([sys.executable, '-m', 'machine.backup.apart'], stdin=subprocess.PIPE, stdout=subprocess.PIPE,
                                 stderr=subprocess.DEVNULL, cwd=Path(__file__).resolve().parents[2],
                                 env={k: v for k, v in os.environ.items() if k.upper() in PLACES})
    except (OSError, ValueError, RuntimeError):  # no interpreter to start, or a sandbox that refuses programs
        return core.APART[work](*given)
    with child:
        try:
            child.stdin.write(json.dumps([work, *given]).encode() + b'\n')
            child.stdin.flush()  # and left open: the program ends when the service does (_with_the_service)
            said = child.stdout.read()
            code = child.wait()
        except BrokenPipeError:
            said, code = b'', child.wait()
        except BaseException:
            child.kill()
            raise
    if code in (-signal.SIGTERM, -signal.SIGINT):  # the service is being stopped, its programs first: not a night that failed
        threading.Event().wait(STOPPING)
    if code:  # killed for memory, say: whatever it had done is no snapshot
        raise Failed(f'stopped ({code})')
    said = json.loads(said)
    if 'needs' in said:
        raise core.NoRoom(said['needs'])
    if 'backup_error' in said:
        raise core.BackupError(said['backup_error'])
    if 'move_error' in said:
        from machine.export import moving  # noqa: PLC0415
        raise moving.MoveError(said['move_error'])
    if 'error' in said:
        raise Failed(said['error'])
    return said['done']


def _with_the_service():
    """systemd ends the service's programs with it; on a Mac or started by hand nobody else would. The pipe closes with the
    service, however that ended, and this program must not work on in a folder the next one clears."""
    sys.stdin.buffer.read()
    os._exit(1)


def _limit():
    """Its own ceiling (Linux), so that a fault in it can't fill the computer: past it, a MemoryError ends the run."""
    if sys.platform == 'linux':
        import resource  # noqa: PLC0415 - not on Windows
        most = max(MEMORY, math.floor(os.sysconf('SC_PAGE_SIZE') * os.sysconf('SC_PHYS_PAGES') / 4))
        resource.setrlimit(resource.RLIMIT_DATA, (most, most))


def main():
    child_oom.raise_score()
    _limit()
    work, *given = json.loads(sys.stdin.buffer.readline())
    if work != 'export':
        child_oom.lowest_priority()  # nobody waits for it
    elif hasattr(os, 'nice'):
        os.nice(10)  # its owner waits for it: behind the pages, the disk as everyone
    threading.Thread(target=_with_the_service, daemon=True).start()
    from machine.backup import core  # noqa: PLC0415
    from machine.export import moving  # noqa: PLC0415
    try:
        said = {'done': core.APART[work](*given)}
    except core.NoRoom as error:
        said = {'needs': error.needs}
    except core.BackupError as error:
        said = {'backup_error': str(error)}
    except moving.MoveError as error:
        said = {'move_error': str(error)}
    except Exception as error:  # noqa: BLE001 - its type only: never a name or a path
        said = {'error': type(error).__name__}
    sys.stdout.write(json.dumps(said))
    sys.stdout.flush()
    os._exit(0)  # not through the interpreter's own end: the thread above still holds stdin


if __name__ == '__main__':
    main()
