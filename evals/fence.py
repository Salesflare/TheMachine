"""An eval asks a model with its own test key only. The app under test has other ways of its own: its model service starts this
computer's OpenClaw, its plan sign-in asks with the owner's account. On December 27, 2026 one eval took the first one, because the
version it ran no longer used the hook the eval had set.

close() before the app is imported: an empty home, no OpenClaw or Claude settings from the environment, a PATH with the system's own
programs only, and an audit hook, which nothing in the process can take off again. From then on the process ends at once (exit code
STOPPED, no result written) when it
- connects to, or looks up, anything but the address in OPENAI_BASE_URL (and the ones in `also`, like a local embedding server),
- asks that address with another key than OPENAI_API_KEY,
- starts any program, or
- opens what OpenClaw, Codex, Claude Code or The Machine keep in the real home.
An eval that must start a program of its own (a Gateway in a home of its own) doesn't use this and says so where it loads the app."""
import os
import socket
import sys
import tempfile
from urllib.parse import urlsplit

STOPPED = 3
PRIVATE = ('.openclaw', '.claude', '.claude-max', '.codex', '.config/the-machine', '.local/share/personal-assistant')
STARTS = ('subprocess.Popen', 'os.system', 'os.exec', 'os.posix_spawn', 'os.spawn', 'os.startfile', 'os.fork', 'os.forkpty', 'pty.spawn')
_closed = None


def stop(why):
    print(f'EVAL STOPPED: {why}. An eval asks a model with its test key only (evals/fence.py).', file=sys.stderr, flush=True)
    os._exit(STOPPED)


def place(url):
    parts = urlsplit(url)
    return parts.hostname, parts.port or (443 if parts.scheme == 'https' else 80)


def close(also=()):
    """Once per process; again is nothing. also: URLs that may be asked besides OPENAI_BASE_URL, never a model."""
    global _closed
    if _closed:
        return
    base, key = os.environ.get('OPENAI_BASE_URL', ''), os.environ.get('OPENAI_API_KEY', '')
    allowed = {place(url) for url in (base, *also) if url}
    names, seen = {host for host, _ in allowed}, set()
    real, _closed = os.path.realpath(os.path.expanduser('~')), tempfile.TemporaryDirectory()
    for name in [n for n in os.environ if n.startswith(('OPENCLAW', 'CLAUDE', 'ANTHROPIC', 'CODEX', 'ASSISTANT_')) or n == 'DBUS_SESSION_BUS_ADDRESS']:
        del os.environ[name]
    os.environ.update(HOME=_closed.name, PATH='/usr/bin:/bin', XDG_CONFIG_HOME=_closed.name, XDG_DATA_HOME=_closed.name, XDG_RUNTIME_DIR=_closed.name)
    private = tuple(os.path.join(real, name) for name in PRIVATE)
    look_up = socket.getaddrinfo

    def getaddrinfo(host, port, *args, **kwargs):
        found = look_up(host, port, *args, **kwargs)
        if host in names:
            seen.update(row[4][0] for row in found)
        return found
    socket.getaddrinfo = getaddrinfo

    def hook(event, args):
        if event in ('open', 'sqlite3.connect'):
            path = args[0] if args else None
            path = os.fsdecode(path) if isinstance(path, (str, bytes)) else ''
            if path.startswith(private) or path.startswith(tuple('file:' + p for p in private)):
                stop('it opened the real home')
        elif event in STARTS:
            stop(f'it starts a program ({event})')
        elif event == 'socket.getaddrinfo' and args[0] not in names:
            stop('it looks up another address')
        elif event in ('socket.connect', 'socket.sendto', 'socket.sendmsg'):
            to = args[1]
            if to is not None and not (isinstance(to, tuple) and (to[0] in seen or to[0] in names) and any(to[1] == port for _, port in allowed)):
                stop('it connects to another address')
        elif event == 'urllib.Request' and base and place(args[0]) == place(base):
            given = {k.lower(): v for k, v in dict(args[2] or {}).items()}.get('authorization')
            if given not in (key, 'Bearer ' + key):
                stop('it asks with another key')
    sys.addaudithook(hook)
