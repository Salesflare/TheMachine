"""Which program on this computer a dashboard connection came from, for the login Tailscale Serve sends along, and
whether Serve answers an address itself (then a Caddy without its key has no say there: handler.py caddy_peer).

Serve connects from this computer, as the account its daemon runs as (usually root). When Serve answers the dashboard's
address itself, a login header counts only from that account, root, or this service's own (which can read the database
anyway). Anything that can't be told keeps counting as before: macOS (no /proc), no readable Serve status or daemon, an
address Serve doesn't hold (your own proxy that sends the same header, docs/operations.md) and hosted Machines."""
import json
import os
import socket
import struct
import sys
import threading
import time
import urllib.request

from machine.sources import gateway
from machine.upkeep import serve_heal
from machine.web import serving

TABLES = ('/proc/net/tcp', '/proc/net/tcp6')
SOCKETS = ('/run/tailscale/tailscaled.sock', '/var/run/tailscale/tailscaled.sock')
FRESH, KEPT = 5, 60  # seconds before a reading of Serve is renewed on the side, and before a request waits for the new one
WAIT = 2  # seconds it waits at most
GONE = -1  # the caller closed its end before it could be looked up
_SERVE = {}  # at, read: the last reading; busy: the Event of the one under way
_LOCK = threading.Lock()


def looks_up(config):
    """Whether connections to this service are looked up at all: on Linux, apart from hosted Machines."""
    return sys.platform.startswith('linux') and not gateway.hosted(config)


def _hex(address, port, six=False):
    """An IPv4 address and port as /proc/net/tcp spells them, or as tcp6 does for a v4-mapped one."""
    word = '%08X' % int.from_bytes(socket.inet_aton(address), sys.byteorder)
    mapped = '0' * 16 + '%08X' % int.from_bytes(b'\0\0\xff\xff', sys.byteorder)
    return (mapped if six else '') + word + ':%04X' % port


def _rows(path):
    with open(path, encoding='ascii') as table:
        next(table, None)
        return [line.split() for line in table]


def uid_of(client, server):
    """The account whose program holds the client end of a connection to this service (both are (address, port)). GONE
    when it closed that end already; None when this computer can't say."""
    try:
        rows, me, them = _rows(TABLES[0]), _hex(*server), _hex(*client)
        if not any(row[1] == me and row[2] == them for row in rows):
            return None  # not even our own end is listed: this table says nothing
        for six in (False, True):
            if six:  # a program that reached us over an IPv6 socket
                rows, me, them = _rows(TABLES[1]) if os.path.exists(TABLES[1]) else [], _hex(*server, True), _hex(*client, True)
            for row in rows:
                if row[1] == them and row[2] == me and row[9] != '0':  # inode 0: no program holds it any more
                    return int(row[7])
        return GONE
    except (OSError, ValueError, IndexError):
        return None


def daemon_uid():
    """The account tailscaled runs as, from the socket it listens on; None when it can't be asked."""
    for path in SOCKETS:
        try:
            with socket.socket(socket.AF_UNIX) as sock:
                sock.settimeout(2)
                sock.connect(path)
                return struct.unpack('3i', sock.getsockopt(socket.SOL_SOCKET, socket.SO_PEERCRED, struct.calcsize('3i')))[1]
        except (OSError, AttributeError):
            continue
    return None


def _read(done):
    read = None, None
    try:
        read = serve_heal.status(), daemon_uid()
    finally:
        with _LOCK:
            _SERVE.update(at=time.monotonic(), read=read, busy=None)
        done.set()


def _serve():
    """(Serve's status, its daemon's account), each None when unreadable. One reading at a time, on the side, for every
    request; a request waits for it (WAIT at most) when the last one is too old, or found no Serve and isn't fresh."""
    with _LOCK:
        read, done = _SERVE.get('read') or (None, None), _SERVE.get('busy')
        age = time.monotonic() - _SERVE['at'] if 'at' in _SERVE else KEPT + 1
        if age > FRESH and not done:
            done = _SERVE['busy'] = threading.Event()
            threading.Thread(target=_read, args=(done,), name='serve-status', daemon=True).start()
    if age > (KEPT if read[0] and read[1] is not None else FRESH):
        done.wait(WAIT)
    return _SERVE.get('read') or (None, None)


def serve_answers(config, host):
    """Whether Serve is known to answer this dashboard address itself. Never on a hosted Machine."""
    return not gateway.hosted(config) and serving.serve_holds(config, _serve()[0], host)


def may_send_login(config, host, uid):
    """Whether a login header on a connection from this account (uid_of) counts for this dashboard address."""
    if uid is None or uid in (0, os.getuid()):
        return True
    found, daemon = _serve()
    return daemon is None or uid == daemon or not serving.serve_holds(config, found, host)


def service_looks_up(config):
    """Whether the running service can look its callers up, as it says itself (/health); None when it doesn't say."""
    from machine.sources.reading import credential
    try:
        request = urllib.request.Request(f"http://127.0.0.1:{config.get('port', 8787)}/health",
                                         headers={'Authorization': 'Bearer ' + credential(config, 'api-token')})
        with urllib.request.urlopen(request, timeout=3) as response:
            return json.loads(response.read()).get('callers')
    except Exception:  # noqa: BLE001 - the doctor has its own lines for a service that doesn't answer
        return None


def others_here():
    """Whether someone else can sign in on this computer: another person's account, with a shell and a home."""
    try:
        import pwd
    except ImportError:  # Windows
        return False
    first = 501 if sys.platform == 'darwin' else 1000
    return any(first <= who.pw_uid < 60000 and who.pw_uid != os.getuid() and os.path.isdir(who.pw_dir)
               and os.path.basename(who.pw_shell) not in ('', 'nologin', 'false') for who in pwd.getpwall())


def doctor(config, found):
    """The doctor's line for dashboard addresses where a login can't be traced to Serve (found: its status), only when
    someone else has an account here: with nobody else there is nothing to do."""
    if not config.get('dashboard_host') or not others_here():
        return
    blind = sys.platform.startswith('linux') and service_looks_up(config) is False
    told = sys.platform.startswith('linux') and not blind and daemon_uid() is not None
    hosts = [host for host in serving.dashboard_hosts(config) if host and not (told and serving.serve_holds(config, found, host))]
    if hosts:
        own = 'run The Machine on a computer, or in a virtual machine, where only you have an account'
        yield ('!', f'{", ".join(hosts)}: other people have an account on this computer, and The Machine can\'t check here that a login '
               'really comes from Tailscale, so they could open the dashboard too',
               f'let the service read /proc/net/tcp (ProcSubset=pid in its systemd unit hides it) and restart it, or {own}' if blind else
               f'answer the address with tailscale serve instead of another proxy (docs/operations.md), or {own}' if told else own)
