"""The sandbox's seal: once installed, this process can't reach anything but its own machine and can't start any
program. No email, Telegram, Slack, WhatsApp or X send can leave, whatever code path tries, because Python's audit hooks
refuse the connection or the process before it happens (they can't be removed again)."""
import os
import sys
from pathlib import Path

LOCAL =('127.0.0.1', '::1', 'localhost')
BROWSER_PORTS = (9222, 9230, 9333)  # the DevTools of a browser on this computer (9230: the switch), someone's own: never from the sandbox
BLOCKED = []  # what was refused, for the sandbox's own log and tests


def _local(host):
    return isinstance(host, str) and (host in LOCAL or host.startswith('127.'))


def _refuse(kind, target, why):
    BLOCKED.append((kind, target))
    print(f'sandbox: refused {kind} {target}', file=sys.stderr, flush=True)
    raise PermissionError('sandbox: ' + why)


def _hook(event, args):
    if event == 'socket.connect':
        address = args[1]
        if isinstance(address, tuple) and not _local(address[0]):
            _refuse('connect', str(address[0]), 'no network beyond this machine')
        if isinstance(address, tuple) and len(address) > 1 and address[1] in BROWSER_PORTS:
            _refuse('connect', f'browser port {address[1]}', 'not the browser on this computer')
        if isinstance(address, (str, bytes)):  # a local socket file: D-Bus, Tailscale, the Gateway
            _refuse('socket', 'unix', 'no local services')
    elif event == 'socket.getaddrinfo':
        if not _local(args[0]) and args[0] is not None:
            _refuse('dns', str(args[0]), 'no name lookups')
    elif event in ('subprocess.Popen', 'os.system', 'os.exec', 'os.posix_spawn', 'os.spawn', 'os.fork', 'os.forkpty'):
        _refuse('process', str(args[0]).rsplit('/', 1)[-1] if args and event == 'subprocess.Popen' else event, 'no programs')


_installed = False


def real_home():
    """The account's own home folder, whatever HOME says now (the sandbox and the tests point HOME elsewhere)."""
    try:
        import pwd
        return Path(pwd.getpwuid(os.getuid()).pw_dir)
    except (ImportError, KeyError):  # Windows: no pwd; USERPROFILE is the home the sandbox leaves alone
        return Path(os.environ.get('USERPROFILE') or Path.home())


def owner_roots():
    """Where a real install keeps the owner's files: the OpenClaw folder (workspace, USER.md, MEMORY.md, skills) and
    the app's data folder, under the real home and wherever the environment points them."""
    home = real_home()
    roots = {home / '.openclaw', home / '.local/share/personal-assistant'}
    for name in ('OPENCLAW_WORKSPACE', 'ASSISTANT_CONFIG'):
        if os.environ.get(name):
            path = Path(os.environ[name]).expanduser()
            roots.add(path.parent if name == 'ASSISTANT_CONFIG' else path)
    return tuple({p for root in roots for p in (Path(os.path.abspath(root)), Path(os.path.realpath(root)))})


def owners(path, roots=None):
    """True when the path is in a real install's files (owner_roots as the fence found them): the sandbox and its tests
    never write there."""
    try:  # as written and where a symlink leads: a sandbox's USER.md that links to the real one is the real one
        paths = {Path(os.path.abspath(os.fsdecode(path))), Path(os.path.realpath(os.fsdecode(path)))}
    except (TypeError, ValueError):
        return False
    return any(p == root or p.is_relative_to(root) for p in paths for root in (roots or _fenced or owner_roots()))


_WRITE_FLAGS = os.O_WRONLY | os.O_RDWR | os.O_CREAT | os.O_TRUNC | os.O_APPEND
_fenced = None


def _fence_hook(event, args):
    if event == 'open':
        path, mode, flags = args
        writes = any(c in mode for c in 'wax+') if isinstance(mode, str) else bool((flags or 0) & _WRITE_FLAGS)
        targets = (path,) if writes and not isinstance(path, int) else ()
    elif event in ('os.rename', 'os.link'):
        targets = args[:2]
    elif event == 'os.symlink':
        targets = args[1:2]
    elif event in ('os.remove', 'os.rmdir', 'os.mkdir', 'os.truncate', 'os.chmod', 'shutil.rmtree'):
        targets = args[:1] if not isinstance(args[0], int) else ()
    elif event == 'sqlite3.connect':
        targets = (args[0],) if args and args[0] not in (':memory:', b':memory:', '') else ()
    else:
        return
    for target in targets:
        if owners(target, _fenced):
            _refuse('write', os.fsdecode(target), "not the owner's own install")


def fence():
    """From here on this process can't write into a real install (owner_roots): not USER.md, MEMORY.md, the skills
    folder, config.json or the database, whatever path a module computed before the sandbox moved HOME."""
    global _fenced
    if _fenced is None:
        _fenced = owner_roots()
        sys.addaudithook(_fence_hook)


def install():
    global _installed
    fence()
    if not _installed:
        sys.addaudithook(_hook)
        _installed = True
