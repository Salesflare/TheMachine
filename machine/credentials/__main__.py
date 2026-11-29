"""`python3 -m machine.credentials <command>`: the sign-in service and its moves (docs/credential-broker.md).

  serve                 run the broker (socket + refresher); only with "credential_broker": true in config.json
  status                what the broker last said of itself (never a value)
  take-over             move the sign-ins from OpenClaw to the broker (flag on); safe to run again
  hand-back             move them back to OpenClaw, with the newest tokens; works with the flag off too, so a move back
                        is always possible; safe to run again
  add-caller NAME SCOPE...  --token-file PATH   a caller allowed SCOPE credentials; its token goes to PATH (0600)
  remove-caller NAME
  exec-resolver --token-file PATH   OpenClaw's exec SecretRef provider: API keys only (the ChatGPT sign-in never)

Exit codes: 0 done, 1 failed (rolled back: nothing changed), 2 not allowed here (the flag is off)."""
from __future__ import annotations

import argparse
import contextlib
import json
import os
import signal
import sys
from pathlib import Path

import timeutil
from machine import claude_signin
from machine.credentials import CHATGPT, enabled, handover, refresh
from machine.credentials.broker import AlreadyServing, Broker, Client, Refused, runtime_socket, serve
from machine.credentials.openclaw_side import Side
from machine.credentials.vault import (KEYRING_LOCKED, KeyLocked, Vault, VaultError, choose_key, folder, key_file,
                                       read_status, write_private)

WINDOW = '03:30-05:00'  # local time when OpenClaw may be paused for a rotation's copy (the hosted nightly window)
KEY_RETRY = 60  # seconds between tries of a locked keyring


def load_config(path=None):
    path = Path(path or os.environ.get('ASSISTANT_CONFIG') or Path.home() / '.local/share/personal-assistant/config.json')
    try:
        return json.loads(path.expanduser().read_text())
    except (OSError, ValueError):
        return {}


def in_window(config, local=None):
    """Whether `local` (a naive local datetime, now by default) is inside credential_broker_window ('HH:MM-HH:MM',
    may wrap past midnight)."""
    text = str(config.get('credential_broker_window') or WINDOW)
    start, _, end = text.partition('-')
    (sh, sm), (eh, em) = timeutil.hour_minute(start, 'window start'), timeutil.hour_minute(end, 'window end')
    local = local or timeutil.clock(timeutil.local_tz()).replace(tzinfo=None)
    minute, first, last = local.hour * 60 + local.minute, sh * 60 + sm, eh * 60 + em
    return first <= minute < last if first <= last else minute >= first or minute < last


def prover(config, side):
    """The take-over's proof: one model call on the ChatGPT route with the service's own copy of the sign-in, on the
    model the app runs there (models.py, through side.chatgpt_model)."""
    url = config.get('credential_broker_probe_url') or refresh.PROBE_URL
    return lambda record: refresh.probe(record, side.chatgpt_model().partition('/')[2], url=url)


def build(config, side=None, say=None, key_source=None):
    """The broker, not loaded yet (load() may wait for a locked keyring: serve)."""
    say = say or (lambda line: print(line, file=sys.stderr, flush=True))
    side = side or Side(config)
    base = folder(config)
    vault = Vault(base, key_source or choose_key(base, key_file(config)))
    broker = Broker(vault, rotation_gate=lambda name, record: in_window(config),
                    claude=lambda: claude_signin.read(config, wait=False), say=say, peer=handover.peer(side))
    broker.on_rotated = handover.sync(broker, side)
    broker.housekeeping = lambda: handover.recover_if_abandoned(broker, side)
    return broker, side


def serve_until_stopped(broker, side, socket_path, retry=KEY_RETRY):
    """The `serve` command: waits for a locked keyring (with a clear status line), rolls back a half-done move, takes
    a pair OpenClaw refreshed meanwhile, then serves until SIGTERM (exit 0). Never ends quietly: a thread that died
    or a socket already served is exit 1, with a line saying why."""
    while True:
        try:
            broker.load()
            break
        except KeyLocked as locked:
            with contextlib.suppress(OSError):
                broker.vault.write_status({'running': True, 'owner': None, 'line': KEYRING_LOCKED})
            broker.say(f'credential broker: {locked}')
            if broker.stop.wait(retry):
                return 0
    with contextlib.suppress(Exception):  # each one runs again at every tick (housekeeping, refresh)
        handover.recover_if_abandoned(broker, side)
    with contextlib.suppress(Exception):
        handover.reconcile(broker, side)
    try:
        server, threads = serve(broker, socket_path)
    except AlreadyServing as error:
        broker.say(f'credential broker: {error}')
        return 1
    try:
        previous = signal.signal(signal.SIGTERM, lambda *_: broker.stop.set())
    except ValueError:  # not the main thread (a test): stop comes from broker.stop
        previous = None
    try:
        while not broker.stop.wait(1):
            if not all(thread.is_alive() for thread in threads):
                broker.say('credential broker: a thread ended; stopping so systemd starts it again')
                return 1
    except KeyboardInterrupt:
        pass
    finally:
        broker.stop.set()
        broker.wake.set()
        server.shutdown()
        server.server_close()
        if previous is not None:
            signal.signal(signal.SIGTERM, previous)
    broker.say('credential broker: stopped')
    return 0


def main(argv=None, config=None, side=None, key_source=None, prove=None):
    parser = argparse.ArgumentParser(prog='python3 -m machine.credentials')
    parser.add_argument('--config')
    sub = parser.add_subparsers(dest='command', required=True)
    sub.add_parser('serve').add_argument('--socket')
    sub.add_parser('status')
    sub.add_parser('take-over')
    sub.add_parser('hand-back')
    add = sub.add_parser('add-caller')
    add.add_argument('name')
    add.add_argument('scopes', nargs='+')
    add.add_argument('--token-file', required=True)
    sub.add_parser('remove-caller').add_argument('name')
    sub.add_parser('exec-resolver').add_argument('--token-file', required=True)
    args = parser.parse_args(argv)
    config = config if config is not None else load_config(args.config)

    if args.command == 'status':
        print(json.dumps(read_status(folder(config)) or {'owner': 'openclaw', 'running': False}, indent=1, sort_keys=True))
        return 0
    if args.command == 'exec-resolver':
        return exec_resolver(Path(args.token_file).read_text().strip(), sys.stdin, sys.stdout)
    if args.command != 'hand-back' and not enabled(config):
        print('The sign-in service is off on this Machine ("credential_broker" in config.json).', file=sys.stderr)
        return 2
    broker, side = build(config, side, key_source=key_source)
    if args.command == 'serve':
        return serve_until_stopped(broker, side, args.socket or runtime_socket())
    try:
        broker.load()
        if args.command == 'take-over':
            print(f'take-over: {handover.take_over(broker, side, prove or prover(config, side))}')
        elif args.command == 'hand-back':
            print(f'hand-back: {handover.hand_back(broker, side)}')
        elif args.command == 'add-caller':
            write_private(args.token_file, broker.add_caller(args.name, args.scopes).encode())
            print(f'caller {args.name}: token in {args.token_file}')
        elif args.command == 'remove-caller':
            broker.remove_caller(args.name)
        return 0
    except (handover.HandoverError, VaultError) as error:
        print(str(error), file=sys.stderr)
        return 1


def exec_resolver(token, stdin, stdout, path=None):
    """OpenClaw's exec SecretRef protocol: {"protocolVersion": 1, "provider", "ids": [...]} in, {"protocolVersion": 1,
    "values": {id: value}} out. Only API keys: OpenClaw refuses a SecretRef on an OAuth profile, and the ChatGPT sign-in
    is never handed out this way."""
    try:
        request = json.loads(stdin.read() or '{}')
    except ValueError:
        request = {}
    client, values = Client(token, path), {}
    try:
        for ident in request.get('ids') or []:
            if not isinstance(ident, str) or ident == CHATGPT:
                continue
            try:
                found = client.get(ident)
            except Refused:
                continue
            if found.get('kind') == 'api_key' and found.get('key'):
                values[ident] = found['key']
    finally:
        client.close()
    stdout.write(json.dumps({'protocolVersion': 1, 'values': values}))
    return 0


if __name__ == '__main__':
    sys.exit(main())
