"""Which program on this computer a dashboard connection came from, for the login Tailscale Serve sends along.

Serve connects from this computer, as the account its daemon runs as (usually root). When Serve answers the dashboard's
address itself, a login header counts only from that account, root, or this service's own (which can read the database
anyway). Anything that can't be told keeps counting as before: macOS (no /proc), no readable Serve status or daemon, an
address Serve doesn't hold (your own proxy that sends the same header, docs/operations.md) and hosted Machines."""
import os
import socket
import struct
import sys
import time

from machine.upkeep import serve_heal
from machine.web import serving

TABLES = ('/proc/net/tcp', '/proc/net/tcp6')
SOCKETS = ('/run/tailscale/tailscaled.sock', '/var/run/tailscale/tailscaled.sock')
KEPT = 60  # seconds a reading of Serve's status and daemon holds
GONE = -1  # the caller closed its end before it could be looked up
_SERVE = {}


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
        for _ in range(2):  # the table is read while it changes
            four = _rows(TABLES[0])
            here, there = _hex(*server), _hex(*client)
            if not any(row[1] == here and row[2] == there for row in four):
                return None  # not even our own end is listed: this table says nothing
            try:
                six = _rows(TABLES[1])
            except OSError:
                six = []
            for rows, me, them in ((four, here, there), (six, _hex(*server, True), _hex(*client, True))):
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


def _serve():
    """(Serve's status, its daemon's account), each None when unreadable."""
    hit = _SERVE.get('kept')
    if not hit or hit[0] < time.monotonic():
        hit = _SERVE['kept'] = (time.monotonic() + KEPT, serve_heal.status(), daemon_uid())
    return hit[1:]


def may_send_login(config, host, uid):
    """Whether a login header on a connection from this account (uid_of) counts for this dashboard address."""
    if uid is None or uid in (0, os.getuid()) or config.get('manage_url'):
        return True
    found, daemon = _serve()
    return daemon is None or uid == daemon or not serving.serve_holds(config, found, host)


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
    told = sys.platform.startswith('linux') and daemon_uid() is not None
    hosts = [host for host in serving.dashboard_hosts(config) if host and not (told and serving.serve_holds(config, found, host))]
    if hosts:
        own = 'run The Machine on a computer, or in a virtual machine, where only you have an account'
        yield ('!', f'{", ".join(hosts)}: other people have an account on this computer, and The Machine can\'t check here that a login really comes from Tailscale',
               f'answer the address with tailscale serve instead of another proxy (docs/operations.md), or {own}' if told else own)
