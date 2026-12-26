"""Obsidian from a folder on the Machine's own computer (docs/sources.md, Obsidian): two more ways in beside the desktop
app (machine/sources/obsidian.py), both a vault folder the Machine reads itself, with the desktop app's rules
(desktop/src/vault.rs) and the same plan(), events and manifest.

- 'obsidian-folder', a self-hosted Machine only: a vault already on this computer, kept current by Obsidian itself or by
  the owner's own sync. Read where it is; the reader never writes, moves or deletes a file in it.
- 'obsidian-sync': Obsidian Sync through Obsidian Headless (https://obsidian.md/help/sync/headless). Each read runs one
  `ob sync` first (no process of its own between reads), set up pull-only in an empty folder of its own, so no file of
  the owner's is replaced. With Can do things on, a setup the owner made and set to upload (taken in place, below)
  gets the notes the owner approved, written before the read (obsidian_writes.write_here), and one more `ob sync` sends
  them up. The Machine never changes a setup's mode. Its sign-in and the vault's keys stay in Obsidian Headless's own store on the Machine (files only this
  user reads), typed once in setup and never logged: the password and the vault's encryption password go to `ob` on
  its stdin, never on its command line. A folder that already syncs with another `ob` setup is taken in place, as
  that setup is (its mode too; never unlinked here): setup says to stop that other sync first (two syncs on one folder
  fight; `ob` refuses a second at once).
- Obsidian advises against its desktop Sync and Obsidian Headless on one computer: where Obsidian runs, setup says to
  take the folder.
- Bounded: a read sends at most READ_MAX changed notes (the rest come in the next read, `more`), in pages of
  obsidian.OPS_MAX; a vault keeps obsidian.NOTES_MAX notes. A read that couldn't open a folder or an entry, or found
  no note at all (a drive not mounted), sends no gone notes. Disconnecting removes the notes (obsidian.forget) and, for Sync, unlinks the vault
  from Obsidian Headless; a folder the Machine made for it on a hosted Machine goes too, after the unlink."""
import contextlib
import hashlib
import json
import os
import re
import shutil
import sqlite3
import subprocess
import sys
import time
import unicodedata
from pathlib import Path

from machine.sources import obsidian

FOLDER, SYNC = 'obsidian-folder', 'obsidian-sync'
LOCAL = (FOLDER, SYNC)
OB_VERSION = '0.0.14'  # obsidian-headless, pinned: installed beside the Machine's data the first time Sync is set up
FILE_MAX, PATH_MAX, DEPTH_MAX, STILL = 1_000_000, obsidian.PATH_MAX, 32, 120  # as desktop/src/vault.rs
READ_MAX = 400  # notes a read sends (each at most TEXT_MAX characters): the rest in the next read
READ_SECONDS = 300
WAY = 'How should your Machine read your vault'  # setup's question; + Add's page answers it (connect_form)
# Obsidian Sync: one `ob sync` and a read each minute, run by the collector (machine/app/sync.py): it starts with the
# Machine, backs off after a failure, keeps each failure on the card and in the error feed, and is one thread per
# connection, so never two syncs (ob's own lock refuses a second one too)
SYNC_SECONDS = 60
OB_TIMEOUT = 1800  # one `ob sync`: a big vault's first download
SKIP_MAX = 100
# A folder below the vault's own with one of these is a program's (its code, its packages): what builds or installs it writes
# its notes too, hundreds at a time. .git alone says nothing: people keep their own notes in Git as well
PROGRAM = ('package.json', 'pyproject.toml', 'setup.py', 'Cargo.toml', 'go.mod', 'pom.xml', 'build.gradle', 'build.gradle.kts', 'composer.json', 'Gemfile', 'CMakeLists.txt')
_HASHES = {}  # (account, folder) -> {path: (mtime_ms, size, hash)}: a note that didn't change is never read again


def plain(name):
    """A name read as part of a path (vault.rs plain, obsidian.clean_path): not hidden, no backslash or control character."""
    return bool(name) and not name.startswith('.') and '\\' not in name and not any(unicodedata.category(c) in ('Cc', 'Cf') for c in name)


def left_out(typed):
    """The folders left out, as typed (commas or lines): relative to the vault, '/' between folders."""
    out = []
    for part in re.split(r'[,\n]', str(typed or '')):
        part = part.strip().replace('\\', '/').strip('/')
        if part and not any(p in ('', '.', '..') for p in part.split('/')) and part not in out:
            out.append(part)
    return out[:SKIP_MAX]


def scan(root, skip=(), now=None):
    """([(path, file, mtime_ms, size, fresh)], whole) for the vault at root: its Markdown notes less hidden folders and
    files, links (never followed), notes over FILE_MAX and the folders left out; fresh for one changed in the last STILL
    seconds. whole is False when a folder or an entry couldn't be read: nothing is then sent as gone."""
    now = time.time() if now is None else now
    found, whole = [], True
    for note in notes(root, skip):
        if note is None:
            whole = False
        elif note[2].st_size <= FILE_MAX:
            path, file, info = note
            found.append((path, file, max(int(info.st_mtime * 1000), 1), info.st_size, now - info.st_mtime < STILL))
    return sorted(found), whole


def has_note(root):
    """Whether the vault at root holds at least one note by scan's rules (empty folders, .obsidian, .DS_Store and other
    files don't count): it stops at the first one."""
    return any(note is not None for note in notes(root))


def notes(root, skip=()):
    """(path, file, stat) for each note scan would read, any size, and None for a folder or entry that couldn't be."""
    folders = [(Path(root), '', 0)]
    while folders:
        folder, at, depth = folders.pop()
        try:
            entries = list(os.scandir(folder))
        except OSError:
            yield None
            continue
        for entry in entries:
            name = entry.name
            try:
                if not plain(name) or entry.is_symlink():
                    continue
                path = f'{at}/{name}' if at else name
                if len(path) > PATH_MAX or any(path == s or path.startswith(s + '/') for s in skip):
                    continue
                if entry.is_dir(follow_symlinks=False):
                    if depth < DEPTH_MAX:
                        folders.append((Path(entry.path), path, depth + 1))
                    continue
                if not entry.is_file(follow_symlinks=False) or len(name) <= 3 or not name.lower().endswith('.md'):
                    continue
                info = entry.stat(follow_symlinks=False)
            except OSError:
                yield None
                continue
            yield path, entry.path, info


def of_a_program(root, path, seen):
    """Whether a note is in a program's folder (PROGRAM), at any depth below the vault's own folder. seen: the folders looked
    at in this read. The vault's own folder doesn't count: a vault kept as a project is still the owner's."""
    folder = path.rpartition('/')[0]
    if not folder:
        return False
    if folder not in seen:
        seen[folder] = any((Path(root) / folder / name).is_file() for name in PROGRAM) or of_a_program(root, folder, seen)
    return seen[folder]


def folder_of(account):
    return Path(str(account.get('path') or '')).expanduser()


def sync(store, config, account):
    """One read: for Sync an `ob sync` first, then what differs from the manifest goes in as the desktop app's batches
    do (obsidian.plan, commit_page with the manifest)."""
    from machine.sources.reading import SourceError
    root = folder_of(account)
    if not str(account.get('path') or '') or not root.is_dir():
        raise SourceError('obsidian_folder_missing')
    two_way = False
    if account.get('transport') == SYNC:
        status = status_of(config, account)
        # verified to only download: its sync always runs, so a vault emptied in Obsidian empties here too
        down_only = (status or {}).get('syncMode') in DOWN_ONLY
        # the owner's own setup taken over that can upload: an ob sync sends up what the folder lacks as deletes
        two_way = bool(account.get('adopted')) and not down_only
        with store.connect() as db:
            first = not db.execute('SELECT 1 FROM obsidian_notes WHERE account_id=? LIMIT 1', (account['id'],)).fetchone()
        if not down_only and not has_note(root):  # a drive not mounted, a folder emptied
            if two_way or not first:  # a taken-over one also on its first read
                raise SourceError('obsidian_folder_missing')
        if two_way:
            whole_enough(config, account, root, status, first)
        pull(config, account)
    import obsidian_writes  # noqa: PLC0415
    wrote = obsidian_writes.write_here(store, config, account, root)
    if wrote and account.get('transport') == SYNC:
        if two_way:
            whole_enough(config, account, root, status, first)
        pull(config, account)  # sends them up
    found, whole = scan(root, left_out('\n'.join(account.get('skip') or [])))
    with store.connect() as db:
        have = dict(db.execute('SELECT key,hash FROM obsidian_notes WHERE account_id=?', (account['id'],)).fetchall())
    hashes = _HASHES.setdefault((account['id'], str(root)), {})
    now_ms, ops, more, programs = int(time.time() * 1000), [], False, {}
    for path, file, mtime, size, fresh in found:
        key = obsidian.key_of(path)
        cached = hashes.get(path)
        if (fresh and path not in wrote) or (cached and cached[:2] == (mtime, size) and cached[2] == have.get(key)):
            continue
        if len(ops) >= READ_MAX:
            more = True
            break
        try:
            data = Path(file).read_bytes()
        except OSError:
            whole = False
            continue
        digest = hashlib.sha256(data).hexdigest()[:16]
        hashes[path] = (mtime, size, digest)
        if have.get(key) != digest:
            try:
                ops.append({**obsidian._op({'op': 'note', 'path': path, 'mtime_ms': mtime, 'hash': digest,
                                            'text': data.decode('utf-8', 'replace')}, now_ms), 'context': of_a_program(root, path, programs)})
            except ValueError:
                continue
    here = {obsidian.key_of(f[0]) for f in found}
    for path in set(hashes) - {f[0] for f in found}:
        del hashes[path]
    if whole and not more and found:
        ops += [{'op': 'gone', 'key': key} for key in sorted(have) if key not in here]
    vault, stored = obsidian.label_of(account.get('display_name') or root.name), 0
    pages = [ops[i:i + obsidian.OPS_MAX] for i in range(0, len(ops), obsidian.OPS_MAX)] or [[]]
    for n, page in enumerate(pages):
        state = store.checkpoint(account['id'])
        with store.connect() as db:
            try:
                events, changes, state = obsidian.plan(db, account, state, page, vault,
                                                       whole and not more and n == len(pages) - 1, now_ms)
            except obsidian.Refused:
                raise SourceError('obsidian_too_many_notes') from None
        store.commit_page(account['id'], state, events, empty_receipt=False,
                          after=lambda db, rules, left, c=changes: obsidian.write_manifest(db, account['id'], c))
        stored += len(events)
    return {'mode': 'incremental', 'events': stored, 'more': more}


# ---------------------------------------------------------------- Obsidian Headless (`ob`)

def data_dir(config):
    return Path(config['database']).expanduser().parent


def ob_cli(config, ui=None, install=True):
    """[node, cli.js] for Obsidian Headless OB_VERSION, installed beside the Machine's data when missing (npm, its own
    folder; better-sqlite3 needs its install script) unless install is False. Raises RuntimeError with what to do."""
    from machine.model_usage import node_bin
    node = node_bin(config)
    try:
        major = int(subprocess.run([node, '--version'], capture_output=True, text=True, timeout=20).stdout.strip().lstrip('v').split('.')[0])
    except (OSError, ValueError, subprocess.SubprocessError):
        major = 0
    if major < 22:
        raise RuntimeError('Obsidian Sync needs Node.js 22 or later on this computer')
    home = data_dir(config) / 'obsidian-headless'
    cli = home / 'node_modules' / 'obsidian-headless' / 'cli.js'
    try:
        current = json.loads((cli.parent / 'package.json').read_text()).get('version') == OB_VERSION
    except (OSError, ValueError):
        current = False
    if not current:
        if not install:
            raise RuntimeError('Obsidian Headless isn’t installed')
        if ui:
            ui.say('  Installing Obsidian Headless…')
        npm = Path(node).parent / 'npm'
        npm = str(npm) if npm.exists() else shutil.which('npm')
        home.mkdir(mode=0o700, parents=True, exist_ok=True)
        done = subprocess.run([npm, 'install', '--prefix', str(home), f'obsidian-headless@{OB_VERSION}', '--no-audit', '--no-fund', '--omit=dev'],
                              capture_output=True, text=True, timeout=900) if npm else None
        if not done or done.returncode or not cli.exists():
            raise RuntimeError('Obsidian Headless couldn’t be installed (npm)')
    return [node, str(cli)]


def ob_home():
    """Obsidian Headless's own store (its sign-in, and per vault sync/<id>/config.json and state.db), as ob finds it."""
    if sys.platform.startswith('linux'):
        xdg = os.environ.get('XDG_CONFIG_HOME')
        return Path(xdg) / 'obsidian-headless' if xdg else Path.home() / '.config/obsidian-headless'
    return Path.home() / '.obsidian-headless'


def is_note(path):
    """Whether a vault path is a note by scan's rules: Markdown, no hidden folder or file."""
    parts = str(path).split('/')
    return all(plain(p) for p in parts) and len(parts[-1]) > 3 and parts[-1].lower().endswith('.md')


def missing_files(root, vault_id, left_out=()):
    """The files ob's sync state tracks for this vault that the folder lacks, and how many it tracks: (missing, count).
    Every tracked file counts (notes, PDFs, pictures, settings; not folders or the server's deleted ones), from both of
    its lists in its state.db (read only): local_files, and server_files too, since an old sync stopped midway may have
    dropped a file from local_files already. Folders the setup leaves out don't count. ([], 0) before any sync, None
    when the state can't be read."""
    if not re.fullmatch(r'[0-9A-Za-z_-]{1,64}', str(vault_id or '')):
        return None
    db = ob_home() / 'sync' / vault_id / 'state.db'
    if not db.exists():
        return [], 0
    known = set()
    try:
        with contextlib.closing(sqlite3.connect(f'{db.as_uri()}?mode=ro', uri=True, timeout=5)) as conn:
            for table in ('local_files', 'server_files'):
                for path, data in conn.execute(f'SELECT path, data FROM {table}'):  # noqa: S608 (the two names above)
                    try:
                        info = json.loads(data)
                        gone = bool(info.get('folder') or info.get('deleted'))
                    except (ValueError, AttributeError):
                        gone = False
                    if path and not gone and not str(path).endswith('/'):
                        known.add(str(path))
    except sqlite3.Error:
        return None
    skip = [str(f).strip('/') for f in left_out or () if str(f).strip('/')]
    known = {p for p in known if not any(p == f or p.startswith(f + '/') for f in skip)}
    root = Path(root)
    return sorted(p for p in known if not os.path.lexists(root / p)), len(known)


def lacking(root, vault_id, left_out=(), first=True):
    """Whether a two-way `ob sync` must not run, as it would send up what the folder lacks as deletes: at takeover and
    its first sync, any tracked file missing (a vault restored in part); later, many at once (half of them, or over
    50), as fewer deletes are the owner's. ob's state not read: yes."""
    found = missing_files(root, vault_id, left_out)
    if found is None:
        return True
    gone, count = found
    return bool(gone) if first else (len(gone) * 2 > count or len(gone) > 50)


def whole_enough(config, account, root, status, first):
    """Before a two-way `ob sync` of a taken-over setup: refused when its folder lacks what lacking says."""
    from machine.sources.reading import SourceError
    vault_id = account.get('vault_id')
    if not vault_id:
        try:
            vault_id = next((v for v, at in local_setups(config).items() if at.resolve() == root.resolve()), None)
        except RuntimeError:
            raise SourceError('obsidian_sync_failed') from None
    if not vault_id or lacking(root, vault_id, (status or {}).get('excludedFolders'), first):
        raise SourceError('obsidian_notes_missing')


def lock_held(path, config_dir='.obsidian'):
    """Whether an `ob sync` holds this vault's lock now: ob keeps a folder <vault>/<config dir>/.sync.lock and touches it
    each second while it runs (one older than 5 seconds it takes as left over)."""
    try:
        return time.time() - (Path(path) / config_dir / '.sync.lock').stat().st_mtime < 10
    except OSError:
        return False


@contextlib.contextmanager
def setup_lock():
    """One new setup at a time on this computer, from + Add, the terminal or a hosted Machine's setup: the last list of
    ob's setups, sync-setup and the mode change run under it (in ob's own store, so every Machine here shares it)."""
    from machine import portable  # noqa: PLC0415
    ob_home().mkdir(mode=0o700, parents=True, exist_ok=True)
    with open(ob_home() / 'machine-setup.lock', 'a') as handle:
        portable.lock(handle)
        try:
            yield
        finally:
            portable.unlock(handle)


def ob(config, *args, stdin='', timeout=120, install=True):
    """One `ob` command: (exit code, its output). Output stays here: it may name the account, so it is never logged."""
    command = ob_cli(config, install=install)
    try:
        done = subprocess.run([*command, *args], input=stdin, capture_output=True, text=True, timeout=timeout,
                              env={**os.environ, 'PATH': f"{Path(command[0]).parent}{os.pathsep}{os.environ.get('PATH', '')}"})
    except subprocess.TimeoutExpired:
        return 124, ''
    return done.returncode, (done.stdout or '') + (done.stderr or '')


def pull(config, account):
    """`ob sync` once for the account's folder: what changed in the vault comes down (pull-only, set at setup)."""
    from machine.sources.reading import SourceError
    try:
        code, out = ob(config, 'sync', '--path', str(folder_of(account)), timeout=OB_TIMEOUT)
    except RuntimeError:
        raise SourceError('obsidian_headless_missing') from None
    if code:
        raise SourceError('obsidian_sync_busy' if 'already running' in out else 'obsidian_signed_out' if 'login' in out
                          else 'obsidian_sync_failed')


DOWN_ONLY = ('pull-only', 'mirror-remote')  # ob's modes that send nothing up


def status_of(config, account):
    """The account's ob setup as `sync-status --json` has it (its mode, left-out folders, settings folder), or None."""
    try:
        return existing(config, folder_of(account))
    except RuntimeError:
        return None


def uploads(config, account):
    """Whether what the Machine writes in this Sync vault goes up: a setup the owner made (taken in place) set to
    bidirectional. Only read: the Machine never changes a setup's mode."""
    return bool(account.get('adopted')) and (status_of(config, account) or {}).get('syncMode') == 'bidirectional'


def existing(config, path):
    """The `ob` setup this folder already has (another sync, or one set up by hand), or None."""
    code, out = ob(config, 'sync-status', '--path', str(path), '--json')
    try:
        return json.loads(out[out.index('{'):]) if code == 0 else None
    except ValueError:
        return None


def local_setups(config):
    """{vault id: folder} of every Obsidian Headless setup on this computer (`ob sync-list-local`: ob's own store, the
    owner's own syncs too). Raises when ob can't say: a new setup never goes ahead unchecked."""
    code, out = ob(config, 'sync-list-local', '--json')
    try:
        vaults = json.loads(out[out.index('{'):]).get('vaults') if code == 0 else None
    except ValueError:
        vaults = None
    if not isinstance(vaults, list):
        raise RuntimeError('Obsidian Headless couldn’t list the syncs on this computer')
    return {str(v['id']): Path(str(v['path'])).expanduser() for v in vaults if isinstance(v, dict) and v.get('id') and v.get('path')}


def apart(path, here, own=None):
    """Raises when this folder is an ob setup's folder, holds one or sits inside one (`here`, from local_setups; compared
    resolved), the setup `own` (the vault id taken over) left out: one sync's files would be another's."""
    want = Path(path).resolve()
    for vault_id, at in here.items():
        at = at.resolve()
        if vault_id != own and (at == want or at in want.parents or want in at.parents):
            raise RuntimeError('That folder overlaps another Obsidian Headless sync’s folder: give a folder apart from it')


def syncs_folder(args, cwd, want):
    """Whether a command line is ob's own `sync` (its bin, or node running the package's cli.js; not sync-status) for the
    folder `want` (resolved): its --path (`--path X` or `--path=X`), else its working folder, ob's default."""
    cwd = Path(cwd)
    if not args or not (Path(args[0]).name == 'ob' or Path(args[0]).name.startswith('node')):
        return False
    cli = next((i for i, a in enumerate(args) if Path(a).name == 'ob' or (  # node's own flags may come first
        Path(a).name == 'cli.js' and 'obsidian-headless' in str((cwd / a).resolve()))), None)
    if cli is None or args[cli + 1:cli + 2] != ['sync']:
        return False
    given = [args[i + 1] for i, a in enumerate(args[:-1]) if a == '--path'] + [a[7:] for a in args if a.startswith('--path=')]
    return str((cwd / given[-1]).resolve() if given else cwd.resolve()) == str(want)


def running_syncs(path, proc=Path('/proc')):
    """[(pid, its user systemd unit or None)] of the `ob sync` processes for this folder, this Machine's own left out
    (Linux: /proc; elsewhere none are seen, and ob's own lock still refuses a second sync)."""
    own, want, found = _unit(proc / str(os.getpid())), Path(path).resolve(), []
    for entry in proc.glob('[0-9]*'):
        try:
            args = [a.decode('utf-8', 'replace') for a in (entry / 'cmdline').read_bytes().split(b'\0') if a]
            if not syncs_folder(args, os.readlink(entry / 'cwd'), want):
                continue
        except (OSError, ValueError):
            continue
        unit = _unit(entry)
        if not (own and unit == own):
            found.append((int(entry.name), unit))
    return found


def _unit(entry):
    """The user systemd service a process runs in (from its cgroup), or None."""
    try:
        match = re.search(r'/user@\d+\.service/(?:[^/\n]+\.slice/)*([\w@.\\-]+\.service)$', (entry / 'cgroup').read_text().strip(), re.M)
    except OSError:
        return None
    return match[1] if match else None


def take_over(ui, path, config_dir='.obsidian'):
    """A folder that syncs already: the Machine takes that setup over as it is (its folder, mode and sync state, so its
    first sync is the one the old sync would have run next), and the old sync ends first, never two on one folder. The
    owner stops and turns off the old sync (only they know what starts it: a service, a scheduled job, a terminal); the
    processes that look like it are shown, and setup goes on only once no `ob sync` runs for the folder or holds its lock."""
    ui.say('This folder already syncs with Obsidian Headless: your Machine takes over that sync, its settings as they are.')
    for pid, unit in running_syncs(path):
        ui.say(f'  Your old sync looks like the service {unit}.' if unit else f'  Your old sync looks like process {pid}.')
    if not ui.yes('Stop your old sync and turn it off, so it won’t start again. Done?', False):
        raise RuntimeError('Stop and turn off your old sync, so only your Machine syncs this folder, then try again')
    if running_syncs(path) or lock_held(path, config_dir):
        raise RuntimeError('Your old sync still runs for this folder: stop it, then try again')


def unlink(config, account):
    """Disconnected: the vault unlinked from Obsidian Headless (its keys go from ob's store; the files stay), and a folder
    the Machine made for it (a hosted Machine's) removed after that. Never raises: the notes are gone already."""
    if account.get('transport') != SYNC or account.get('adopted'):
        return
    try:
        code, _ = ob(config, 'sync-unlink', '--path', str(folder_of(account)), install=False)
    except RuntimeError:
        return
    root = folder_of(account)
    if code == 0 and account.get('managed') and root.is_relative_to(data_dir(config) / 'obsidian'):
        shutil.rmtree(root, ignore_errors=True)


# ---------------------------------------------------------------- setup (`assistant connect obsidian`, + Add)

def connect(config_path, ui, account_id=None, restart=True):
    """`assistant connect obsidian` and + Add, Obsidian (onboarding.connect hands it here): which way in, then the
    folder or the Sync sign-in. The desktop app's way is set up in the app. Reconnect (account_id) keeps the account:
    Sync signs in again when ob has no sign-in."""
    import onboarding
    config = onboarding.load(config_path)
    again = next((a for a in config.get('accounts', []) if account_id and a.get('id') == account_id), None)
    if again and again.get('transport') in (FOLDER, SYNC):
        if again.get('transport') == SYNC:
            try:
                ob_cli(config, ui)
                sign_in(config, ui)
            except RuntimeError as error:
                raise onboarding.SetupError(str(error), 'try again') from None
        if restart:
            onboarding.restart_and_sync(config, [again['id']], ui, config_path=config_path)
        return again
    hosted = str(config.get('manage_url') or '').startswith('https://')
    # + Add's Obsidian page shows the desktop app's steps and a button for each other way (connect_form answers WAY);
    # a hosted Machine has only Obsidian Sync
    ways = ([] if getattr(ui, 'web', False) else [('desktop', 'The Machine desktop app, on the computer with your vault')]) + [
        ('sync', 'Obsidian Sync, without the desktop app')]
    if not hosted:
        ui.say('Obsidian runs on this computer? Pick A folder on this computer: Obsidian advises against two syncs on one device.')
        ways.append(('folder', 'A folder on this computer'))
    way = ui.choose(WAY, ways)
    if way == 'desktop':
        raise onboarding.SetupError('Obsidian connects from The Machine desktop app', 'open its Settings, then Obsidian, and pick your vault')
    # asked before anything is set up or taken over, so leaving here leaves nothing behind
    def skip():
        return left_out(ui.ask('Folders to leave out, comma-separated (optional)', ''))
    try:
        found = sync_setup(config, ui, hosted, skip) if way == 'sync' else folder_setup(config, ui, skip)
    except RuntimeError as error:
        raise onboarding.SetupError(str(error), 'try again, or connect it from The Machine desktop app') from None
    path, vault, more = found
    account = {**obsidian.new_account(config, vault, SYNC if way == 'sync' else FOLDER), 'poll_seconds': SYNC_SECONDS if way == 'sync' else READ_SECONDS, 'path': str(path),
               **{k: v for k, v in more.items() if v}}
    config['accounts'] = [*config.get('accounts', []), account]
    onboarding.save(config_path, config)
    ui.say('  ✓ Obsidian connected')
    if restart:
        onboarding.restart_and_sync(config, [account['id']], ui, config_path=config_path)
    return account


def folder_setup(config, ui, skip=list):
    path = Path(ui.ask('Vault folder on this computer')).expanduser()
    if not path.is_absolute() or not path.is_dir():
        raise RuntimeError('That folder isn’t on this computer')
    taken(config, path)
    return path.resolve(), path.name, {'skip': skip()}


def taken(config, path):
    """A folder another Obsidian connection reads already: refused (disconnect that one first)."""
    if connected(config, path):
        raise RuntimeError('That folder is connected already')


def connected(config, path):
    return any(a.get('service') == obsidian.SERVICE and a.get('path') and folder_of(a).resolve() == path.resolve() for a in config.get('accounts', []))


def sync_setup(config, ui, hosted, skip=list):
    """(folder, vault name, more for the account). A folder that syncs already with another `ob` setup is taken as it
    is, its mode too (the owner stops the other sync); else a sign-in when ob has none, the vault, and its pull-only setup
    in an empty folder (pull-only replaces what differs from the vault). ob keeps one setup per vault, so a vault set up
    here already is only ever taken over in its own folder: a second sync-setup would rewrite the first one's folder and
    mode and share its sync state, and that sync then deletes in the vault what its folder lacks."""
    ob_cli(config, ui)
    here = local_setups(config)
    path = None
    if not hosted:
        free = [str(p) for p in here.values() if not connected(config, p)]  # the owner's own syncs, not this Machine's
        if free:  # the folder question shows, also after + Add's form (always), with the sync already here filled in
            ui.say('Obsidian Headless already syncs here: ' + ', '.join(free) + '. Give that folder and your Machine takes over that sync, its settings as they are.')
        path = Path(ui.ask('Vault folder on this computer (a new one, or one your own Obsidian Headless sync uses)',
                           next(iter(free), '~/Obsidian'), always=True)).expanduser()
        if not path.is_absolute():
            raise RuntimeError('Give the folder’s full path')
        taken(config, path)
    have = existing(config, path) if path is not None and path.is_dir() else None
    if have:
        here = local_setups(config)
        own = next((v for v, at in here.items() if at.resolve() == path.resolve()), None)
        if not own:
            raise RuntimeError('Obsidian Headless couldn’t list the syncs on this computer')
        apart(path, here, own)
        # its first sync could delete in the vault what the folder lacks (a drive not mounted, a vault restored in part)
        if not has_note(path) or (have.get('syncMode') not in DOWN_ONLY and lacking(path, own, have.get('excludedFolders'))):
            raise RuntimeError('That folder lacks notes your old sync had: check it’s the vault’s folder and its drive is there, then try again')
        more = {'adopted': True, 'vault_id': own, 'skip': skip()}
        config_dir = str(have.get('configDir') or '')  # the vault's settings folder, where ob keeps its lock
        take_over(ui, path, config_dir if config_dir.startswith('.') and '/' not in config_dir and config_dir not in ('.', '..') else '.obsidian')
        # ob's own folder for its calls, as it reports it (a symlink kept); compared resolved only
        return Path(str(have.get('vaultPath') or path)).expanduser(), str(have.get('vaultName') or path.name), more
    if path is not None and path.is_dir() and any(path.iterdir()):
        raise RuntimeError('Give an empty or new folder: for a vault already on this computer, pick A folder on this computer')
    if path is not None:
        apart(path, here)
    sign_in(config, ui)
    code, out = ob(config, 'sync-list-remote', '--json')
    try:
        vaults = json.loads(out[out.index('{'):]).get('vaults') or []
    except ValueError:
        vaults = []
    if code or not vaults:
        raise RuntimeError('No Obsidian Sync vault on that account')
    picked = ui.choose('Which vault', [(v, obsidian.label_of(v.get('name')) or v.get('id')) for v in vaults[:50]])
    vault, more = obsidian.label_of(picked.get('name')) or 'Obsidian', {}
    if path is None:
        path, more = data_dir(config) / 'obsidian' / re.sub(r'[^0-9A-Za-z_-]', '', str(picked.get('id')))[:64], {'managed': True}
        taken(config, path)
    more['skip'] = skip()
    secret = ui.secret('The vault’s end-to-end encryption password (leave empty if it has none)')
    # checked again after the last question, right before the setup, and one setup at a time: a vault or folder set up
    # meanwhile is never set up twice
    with setup_lock():
        here, vid = local_setups(config), str(picked.get('id'))
        if vid in here and here[vid].resolve() != path.resolve():
            raise RuntimeError('That vault already syncs to another folder on this computer: give that folder to take its sync over')
        apart(path, here)  # a hosted Machine's own unsaved setup too
        if path.is_dir() and any(path.iterdir()):
            raise RuntimeError('Give an empty or new folder: for a vault already on this computer, pick A folder on this computer')
        path.mkdir(mode=0o700, parents=True, exist_ok=True)
        if ob(config, 'sync-setup', '--vault', vid, '--path', str(path), '--device-name', 'The Machine', stdin=secret, timeout=120)[0]:
            raise RuntimeError('Obsidian Sync couldn’t set up that vault here (its encryption password?)')
        if ob(config, 'sync-config', '--path', str(path), '--mode', 'pull-only')[0]:
            raise RuntimeError('Obsidian Sync couldn’t be set to download only')
    return path, vault, more


def sign_in(config, ui):
    """Obsidian's sign-in in Obsidian Headless, asked only when it has none (its password on stdin)."""
    if ob(config, 'sync-list-remote', '--json')[0]:
        email = ui.ask('Your Obsidian account’s email')
        password = ui.secret('Your Obsidian password')
        code = ui.ask('Two-factor code (leave empty if you don’t use one)', '')
        if ob(config, 'login', '--email', email, *(('--mfa', code) if code else ()), stdin=password, timeout=60)[0]:
            raise RuntimeError('Obsidian didn’t take that sign-in')
