"""Every test watches who opens a database's file itself (open, read_bytes, copyfile, a hash, an archive) and not through SQLite.
Linux drops every lock a program has on a file as soon as it closes that file once. The service keeps our databases open:
after one such look, another program that closes the database deletes the -wal the service still writes to, and writes are
lost without an error (SQLite guards against it from 3.51.0; Ubuntu 24.04 has 3.45.1). Ask SQLite instead, read only.
The evals (evals/) hash frozen copies, in programs of their own: not watched. Loaded by sitecustomize.py; scripts/test.py fails a file whose output has OPENED."""
import os
import sys
from pathlib import Path

OPENED = "a database's file opened without SQLite"
ROOT = str(Path(__file__).resolve().parent.parent) + os.sep
ENDS = ('.sqlite', '.sqlite-wal', '.sqlite-shm')
# Where it is fine, with why: {(file, function): reason}
ALLOWED = {
    ('machine/backup/core.py', '_cut'): "a backup's staged copy, cut into pieces",
    ('machine/export/home.py', 'restore_db'): "an import: an unpacked OpenClaw database, and the one it replaces only while nobody has it open",
    ('machine/export/inventory.py', 'file_digest'): 'copies in an export or a backup, packed or unpacked',
    ('machine/export/moving.py', '_add_file'): 'copies SQLite made for the export',
    ('machine/export/moving.py', '_atomic_copy'): 'an unpacked export, on its way to its place',
    ('machine/export/moving.py', '_import'): 'an import, a program of its own that has no database open while it copies',
    ('machine/export/moving.py', '_keep_copy'): 'an import, as above',
    ('machine/text.py', 'open_copy'): 'a copy made here, not in use yet',
    ('machine/portable.py', '_zero'): 'a file being deleted for good',
    ('retention.py', '_is_sqlite'): 'old copies next to the database; the live ones are left out before it (backup_copies)',
    ('machine/routines/routine_imports.py', '_wal_mode'): "another app's database, which we only read",
    ('machine/routines/routine_imports.py', '_acquire'): "another app's database, which we only read",
}
_said = set()


def _look(event, args):
    if event != 'open' or not isinstance(args[0], (str, bytes, os.PathLike)):
        return
    path = os.fsdecode(args[0])
    if not path.endswith(ENDS) or isinstance(args[1], str) and 'x' in args[1] or isinstance(args[2], int) and args[2] & os.O_EXCL:
        return  # a new file: nobody has it open
    frame = sys._getframe(1)
    while frame and not frame.f_code.co_filename.startswith(ROOT):
        frame = frame.f_back  # shutil, pathlib, hashlib, tarfile
    where = frame and (frame.f_code.co_filename[len(ROOT):].replace(os.sep, '/'), frame.f_code.co_name)
    if where and not where[0].startswith(('tests/', 'evals/')) and where not in ALLOWED and where not in _said and os.path.exists(path):
        _said.add(where)
        print(f'{OPENED}: {where[0]} {where[1]}: {os.path.basename(path)}', file=sys.__stderr__, flush=True)


def watch():
    sys.addaudithook(_look)
