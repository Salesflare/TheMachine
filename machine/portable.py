"""Small operating-system differences in one place: file locks, process groups and the owner's name.

Linux and macOS use flock and process groups. Windows (where only the tests run natively; The Machine itself
runs inside WSL2 there) gets the closest equivalent, so the same code imports and behaves the same."""
import contextlib
import errno
import os
import signal
import stat
import subprocess
import sys
import time

LAYER = 0  # what differs between Linux, macOS and Windows (a leaf)

try:
    import fcntl
except ImportError:  # Windows
    fcntl = None
    import msvcrt


def lock(handle, blocking=True):
    """An exclusive lock on an open file, like fcntl.flock(LOCK_EX). Without blocking it raises
    BlockingIOError when another process holds it, as flock does."""
    if fcntl:
        fcntl.flock(handle, fcntl.LOCK_EX | (0 if blocking else fcntl.LOCK_NB))
        return
    while True:
        handle.seek(0)
        try:
            msvcrt.locking(handle.fileno(), msvcrt.LK_NBLCK, 1)
            return
        except OSError:
            if not blocking:
                raise BlockingIOError('locked by another process') from None
            time.sleep(0.05)


def unlock(handle):
    if fcntl:
        fcntl.flock(handle, fcntl.LOCK_UN)
        return
    handle.seek(0)
    with contextlib.suppress(OSError):
        msvcrt.locking(handle.fileno(), msvcrt.LK_UNLCK, 1)


def new_group():
    """Popen arguments that start a child in its own process group, so it and its children can be ended together."""
    return {'start_new_session': True} if os.name == 'posix' else {'creationflags': subprocess.CREATE_NEW_PROCESS_GROUP}


def end_group(proc, wait=3):
    """End a child started with new_group() and everything it started: TERM first, then KILL."""
    if os.name != 'posix':
        with contextlib.suppress(OSError):
            subprocess.run(['taskkill', '/T', '/F', '/PID', str(proc.pid)], capture_output=True, timeout=30)
        with contextlib.suppress(subprocess.TimeoutExpired):
            proc.wait(wait)
        return
    for sig in (signal.SIGTERM, signal.SIGKILL):
        with contextlib.suppress(OSError):
            os.killpg(proc.pid, sig)
        with contextlib.suppress(subprocess.TimeoutExpired):
            proc.wait(wait)
            return


def tailscale():
    """The tailscale CLI: on PATH, or inside the Tailscale app on a Mac (which does not put it on PATH)."""
    import shutil
    found = shutil.which('tailscale')
    app = '/Applications/Tailscale.app/Contents/MacOS/Tailscale'
    return found or (app if sys.platform == 'darwin' and os.path.exists(app) else None)


def owner_name():
    """The account's full name from the system, or ''."""
    try:
        import pwd
        return pwd.getpwuid(os.getuid()).pw_gecos.split(',')[0].strip()
    except (ImportError, KeyError, AttributeError):
        return ''


def home_of_user():
    """This account's home folder from the system, not from $HOME."""
    try:
        import pwd
        return pwd.getpwuid(os.getuid()).pw_dir
    except (ImportError, KeyError, AttributeError):
        return os.path.expanduser('~')


def allocated(found):
    """The bytes a file (its os.stat) takes on the disk: its size without the holes of a sparse file."""
    return min(found.st_size, getattr(found, 'st_blocks', found.st_size) * 512)


def data_ranges(handle):
    """[(start, end)] of an open file that hold data: all of it, or what is between a sparse file's holes where the file
    system can tell."""
    found = os.fstat(handle.fileno())
    ranges, at, size = [], 0, found.st_size
    if allocated(found) == size or not hasattr(os, 'SEEK_DATA'):
        return [(0, size)]
    while at < size:
        try:
            start = os.lseek(handle.fileno(), at, os.SEEK_DATA)
            end = min(os.lseek(handle.fileno(), start, os.SEEK_HOLE), size)
        except OSError as error:
            return ranges if error.errno == errno.ENXIO else [(0, size)]  # ENXIO: only a hole from here to the end
        ranges.append((start, end))
        at = end
    return ranges


def _reflink(source, target):
    """One open file made a copy of another that shares its blocks (btrfs, XFS), or False where that can't be."""
    if sys.platform != 'linux':
        return False
    try:
        fcntl.ioctl(target.fileno(), 0x40049409, source.fileno())  # FICLONE
        return True
    except OSError:
        return False


def copy_file(source, target):
    """shutil.copy2 to a new file, keeping a sparse file's holes: sharing its blocks where the file system can, else only
    the parts that hold data are written."""
    import shutil
    with open(source, 'rb', buffering=0) as data, open(target, 'xb') as out:
        size = os.fstat(data.fileno()).st_size
        if not _reflink(data, out):
            for at, end in data_ranges(data):
                data.seek(at)
                out.seek(at)
                while at < end and (block := data.read(min(1 << 20, end - at))):
                    out.write(block)
                    at += len(block)
            out.truncate(min(size, os.fstat(data.fileno()).st_size))  # a hole at the end, or cut shorter meanwhile
    shutil.copystat(source, target)


def _zero(path, sync=True):
    """What shred() writes over a file, on the disk before it returns with `sync`."""
    try:
        found = os.lstat(path)
        if stat.S_ISREG(found.st_mode) and found.st_nlink == 1:
            with open(path, 'r+b', buffering=0) as handle:
                block = b'\0' * (1 << 20)
                for at, end in data_ranges(handle):
                    handle.seek(at)
                    while at < end:
                        at += handle.write(block[:min(len(block), end - at)])
                if sync:
                    os.fsync(handle.fileno())
    except OSError:
        pass


def shred(path):
    """Overwrite a file with zeros, where it holds data (not a sparse file's holes), then remove it. Best effort: a
    copy-on-write file system or an SSD can keep the old blocks, so this is for files that should never stay readable
    after they are gone, not a guarantee. A file with more than one link (a backup's hard link to it, say) is only
    unlinked: its bytes are still the other name's."""
    _zero(path)
    with contextlib.suppress(FileNotFoundError):
        os.unlink(path)


def shred_tree(folder, at_once=False):
    """shred() every file in a folder, then remove the folder. `at_once`, for very many files: written to the disk
    together, 256 MB at a time, not one by one (which takes hours)."""
    import shutil
    if not os.path.lexists(folder):
        return
    if os.path.islink(folder) or not os.path.isdir(folder):
        return shred(folder)
    together, size = [], 0
    for root, _, files in os.walk(folder, followlinks=False):
        for name in files:
            path = os.path.join(root, name)
            if not at_once or not hasattr(os, 'sync'):
                shred(path)
                continue
            with contextlib.suppress(OSError):
                size += allocated(os.lstat(path))
            _zero(path, sync=False)
            together.append(path)
            if size >= 256 << 20:  # these go before more is written: a copy-on-write disk needs room for the zeros
                _drop(together)
                together, size = [], 0
    if together:
        _drop(together)
    shutil.rmtree(folder, ignore_errors=True)


def _drop(paths):
    """Files _zero wrote over, removed once the zeros are on the disk."""
    os.sync()
    for path in paths:
        with contextlib.suppress(OSError):
            os.unlink(path)


def drop_strays(folder, known, age=86400):
    """Files in a folder of files named by their row's id (WhatsApp photos, files added to to-dos) that no row names:
    left behind when their row went and the file could not (a crash in between). shred() each one older than `age`
    seconds; a newer one may belong to a row about to be written. Hidden files (a write in progress) stay. Returns how
    many went."""
    gone = 0
    try:
        entries = list(os.scandir(folder))
    except OSError:
        return 0
    for entry in entries:
        try:
            if entry.name.startswith('.') or entry.name in known or not entry.is_file(follow_symlinks=False) \
                    or time.time() - entry.stat(follow_symlinks=False).st_mtime < age:
                continue
        except OSError:
            continue
        shred(entry.path)
        gone += 1
    return gone


def private_dir(parent, prefix):
    """A new folder only this account can open (700), inside `parent`: on the same file system as what it is for."""
    import tempfile
    os.makedirs(parent, mode=0o700, exist_ok=True)
    return tempfile.mkdtemp(prefix=prefix, dir=parent)
