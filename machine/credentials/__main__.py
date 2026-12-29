"""`python3 -m machine.credentials <command>`: the sign-in service and its moves (docs/credential-broker.md).

  serve                 run the broker (socket + refresher); only with "credential_broker": true in config.json (with
                        the flag off it ends at once, exit 0: the-machine-credentials.service stays inactive)
  status                what the broker last said of itself (never a value)
  take-over             move the sign-ins from OpenClaw to the broker (flag on); safe to run again
  hand-back             move them back to OpenClaw, with the newest tokens; works with the flag off too, so a move back
                        is always possible; safe to run again
    both: --wait SECONDS  wait up to this long (default 900) for a quiet moment: OpenClaw is never paused while a
                          to-do run, a review or a chat turn runs (quiet.py); --now pauses it anyway
  add-caller NAME SCOPE...  --token-file PATH   a caller allowed SCOPE credentials; its token goes to PATH (0600)
  remove-caller NAME
  chatgpt-sign-in [--background] [--another]  our own official ChatGPT sign-in (own_chatgpt.py), in this computer's
                        browser; --background: also for work the Machine does by itself; --another: another account
                        --link: prints OpenAI's address for a browser elsewhere, which the hosting agent hands the
                        answer of to this computer; --use: works with ChatGPT from then on (no OpenClaw here)
  chatgpt-sign-out      end it, at OpenAI and here
  exec-resolver --token-file PATH   OpenClaw's exec SecretRef provider: API keys only (the ChatGPT sign-in never)

Exit codes: 0 done, 1 failed (rolled back: nothing changed), 2 not allowed here (the flag is off)."""
from __future__ import annotations

import argparse
import contextlib
import importlib
import json
import os
import signal
import sys
import time
import webbrowser
from pathlib import Path

if not __package__:  # run as a file (the unit names this file, so an update restarts it: service.machine_units)
    sys.path[0] = str(Path(__file__).resolve().parents[2])  # the checkout instead of this folder

if __name__ == '__main__':
    from machine import own_place
    own_place.enter(sys.argv)  # before anything reads where its files are

import timeutil  # noqa: E402
from machine import claude_signin
from machine.credentials import CHATGPT, enabled, handover, own_chatgpt, quiet, refresh
from machine.credentials.broker import AlreadyServing, Broker, Client, Refused, runtime_socket, serve
from machine.credentials.openclaw_side import Side
from machine.credentials.vault import (KEYRING_LOCKED, KeyLocked, Vault, VaultError, choose_key, folder, key_file,
                                       read_status, write_private)

KEY_RETRY = 60  # seconds between tries of a locked keyring
MOVE_WAIT = 900  # take-over and hand-back wait this long (seconds) by default for a quiet moment, then give up
MOVE_POLL = 15


def load_config(path=None):
    path = Path(path or os.environ.get('ASSISTANT_CONFIG') or Path.home() / '.local/share/personal-assistant/config.json')
    try:
        return json.loads(path.expanduser().read_text())
    except (OSError, ValueError):
        return {}


def in_window(config, local=None):
    """Whether `local` (a naive local datetime, now by default) is inside credential_broker_window ('HH:MM-HH:MM',
    may wrap past midnight). Without one, any time of day (the default since the owner allowed it): what holds a pause
    back is work running on OpenClaw (quiet.py), not the hour."""
    text = str(config.get('credential_broker_window') or '')
    if not text:
        return True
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


def rotation_gate(config, side):
    """Whether a rotation may go out now: its new pair must reach OpenClaw's copy right after (a short pause), so only
    inside credential_broker_window when one is set, and only at a quiet moment (side.busy, quiet.py). An access token
    that would end within a day goes anyway (broker.URGENT); its copy still waits for a quiet moment (Side.pause)."""
    return in_window(config) and not side.busy()


def build(config, side=None, say=None, key_source=None):
    """The broker, not loaded yet (load() may wait for a locked keyring: serve)."""
    say = say or (lambda line: print(line, file=sys.stderr, flush=True))
    side = side or Side(config, quiet=quiet.checker(config))
    base = folder(config)
    vault = Vault(base, key_source or choose_key(base, key_file(config)))
    broker = Broker(vault, rotation_gate=lambda name, record: rotation_gate(config, side),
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
    for move in ('take-over', 'hand-back'):
        command = sub.add_parser(move)
        command.add_argument('--wait', type=int, default=MOVE_WAIT, help='seconds to wait for a quiet moment')
        command.add_argument('--now', action='store_true', help='pause OpenClaw even while work runs on it')
    add = sub.add_parser('add-caller')
    add.add_argument('name')
    add.add_argument('scopes', nargs='+')
    add.add_argument('--token-file', required=True)
    sub.add_parser('remove-caller').add_argument('name')
    sub.add_parser('exec-resolver').add_argument('--token-file', required=True)
    own = sub.add_parser('chatgpt-sign-in')
    own.add_argument('--background', action='store_true')
    own.add_argument('--another', action='store_true')
    own.add_argument('--link', action='store_true')
    own.add_argument('--use', action='store_true')
    sub.add_parser('chatgpt-sign-out')
    args = parser.parse_args(argv)
    config = config if config is not None else load_config(args.config)

    if args.command == 'status':
        print(json.dumps(read_status(folder(config)) or {'owner': 'openclaw', 'running': False}, indent=1, sort_keys=True))
        return 0
    if args.command == 'exec-resolver':
        return exec_resolver(Path(args.token_file).read_text().strip(), sys.stdin, sys.stdout)
    if args.command in ('chatgpt-sign-in', 'chatgpt-sign-out'):
        return own_sign_in(config, args)
    if args.command != 'hand-back' and not enabled(config):
        print('The sign-in service is off on this Machine ("credential_broker" in config.json).', file=sys.stderr)
        # serve under systemd: a clean stop, so an installed unit stays quietly inactive until the flag is turned on
        return 0 if args.command == 'serve' else 2
    broker, side = build(config, side, key_source=key_source)
    if args.command == 'serve':
        return serve_until_stopped(broker, side, args.socket or runtime_socket())
    try:
        broker.load()
        if args.command in ('take-over', 'hand-back'):
            side.force = bool(args.now)
            move = (lambda: handover.take_over(broker, side, prove or prover(config, side))) if args.command == 'take-over' \
                else (lambda: handover.hand_back(broker, side))
            note = lambda: broker._commit(lambda doc: broker._event(doc, kind='move_waiting', move=args.command))  # noqa: E731
            print(f'{args.command}: {when_quiet(move, args.wait, broker.say, note=note)}')
        elif args.command == 'add-caller':
            write_private(args.token_file, broker.add_caller(args.name, args.scopes).encode())
            print(f'caller {args.name}: token in {args.token_file}')
        elif args.command == 'remove-caller':
            broker.remove_caller(args.name)
        return 0
    except (handover.HandoverError, VaultError) as error:
        print(str(error), file=sys.stderr)
        return 1


ASKS = 'The Machine uses your ChatGPT plan for what you ask it.'
BACKGROUND = 'Also for work it does by itself: reviews, briefs and drafts it prepares. The messages for these go to OpenAI too.'


def own_sign_in(config, args, browse=None):
    """chatgpt-sign-in and chatgpt-sign-out (own_chatgpt.py). The address is opened in the browser, and only printed with
    --link: it is worth nothing without the verifier this process keeps."""
    if not own_chatgpt.offered(config):
        print('Switched off on this Machine: "chatgpt_own_sign_in" (or "chatgpt_own_hosted", on a hosted one) is false in config.json.', file=sys.stderr)
        return 2
    if args.command == 'chatgpt-sign-in' and not own_chatgpt.can_sign_in(config):
        print('Signing in needs Node.js, which The Machine runs on too. Install it, then try again.', file=sys.stderr)
        return 2
    try:
        if args.command == 'chatgpt-sign-out':
            confirmed = own_chatgpt.sign_out(config)
            print('Signed out.' if confirmed else 'Signed out here. OpenAI did not confirm: disconnect The Machine in ChatGPT, Settings.')
            return 0
        before = own_chatgpt.status(config)
        kept = bool(before.get('ended') and before.get('background') and not args.another)  # it ended, and no other account is taken: the earlier yes goes on
        said = ' '.join([ASKS, *([BACKGROUND] if args.background or kept else [])])
        print(said)
        attempt = own_chatgpt.Attempt(config, args.background or kept, said, args.another, works=importlib.import_module('machine.chatgpt_plan').works)
        try:
            if args.link:
                print(attempt.url, flush=True)
            elif not (browse or webbrowser.open)(attempt.url):
                print('No browser opened here. Sign in on the computer The Machine runs on.', file=sys.stderr)
                attempt.cancel()
                return 1
            print('Waiting for ChatGPT in your browser…')
            outcome = attempt.wait()
            if outcome == 'signed_in' and args.use:
                own_ai = importlib.import_module('machine.engine.own_ai')
                try:
                    importlib.import_module('machine.engine.own_move').choose(args.config, config, 'chatgpt')
                except own_ai.Refused:
                    outcome = 'no_answer'
        except KeyboardInterrupt:
            attempt.cancel()
            outcome = 'canceled'
        print(outcome)
        return 0 if outcome == 'signed_in' else 1
    except (own_chatgpt.Refused, VaultError, OSError) as error:
        print(f'Not done: {error if isinstance(error, (own_chatgpt.Refused, VaultError)) else type(error).__name__}', file=sys.stderr)
        return 1


def when_quiet(move, wait, say, sleep=None, clock=None, note=None):
    """`move()` at the first quiet moment within `wait` seconds: a move that found work running on OpenClaw changed
    nothing and wrote nothing (HandoverError.busy) and is tried again every MOVE_POLL seconds. One line and one
    `note()` (the vault's event) per wait, not per try. Raises the last HandoverError at the deadline."""
    sleep, clock = sleep or time.sleep, clock or time.monotonic
    end, told = clock() + max(0, wait), False
    while True:
        try:
            return move()
        except handover.HandoverError as error:
            if not told and error.busy:
                told = True
                say(f'credential broker: work runs on OpenClaw ({error}); waiting up to {wait} s for a quiet moment')
                if note:
                    with contextlib.suppress(Exception):
                        note()
            if not error.busy or clock() + MOVE_POLL > end:
                raise
            sleep(MOVE_POLL)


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
