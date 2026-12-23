"""How much memory OpenClaw takes when it only keeps the ChatGPT sign-in and makes our engine's calls (machine/openclaw_lean.py):
per process, idle and working. A made-up sign-in and a made-up OpenAI, in a network and a home of its own, as root on a test server:
  SEALED_PROGRAM=evals/own-loop/lean.py OPENCLAW_MJS=... evals/own-loop/sealed.sh <folder> whole|lean [idle minutes [rounds]]
whole: OpenClaw with our whole plugin, for comparison. rounds: that often a pause of the idle minutes, one run, then six at once."""
import http.client
import json
import os
import sys
import tempfile
import threading
import time
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
sys.path[:0] = [str(ROOT), str(ROOT / 'tests')]
import test_engine_through_openclaw as t  # noqa: E402
from machine.engine import route as routes  # noqa: E402

def tree(pid):
    """[(MB, name)] of a process and everything under it: its share of memory (Pss) and what it has in swap."""
    pids, out = [pid], []
    for one in pids:
        try:
            for task in os.listdir(f'/proc/{one}/task'):
                pids += [int(p) for p in Path(f'/proc/{one}/task/{task}/children').read_text().split()]
            size = sum(int(line.split()[1]) for line in Path(f'/proc/{one}/smaps_rollup').read_text().splitlines() if line.startswith(('Pss:', 'SwapPss:'))) / 1024
            name = Path(f'/proc/{one}/cmdline').read_text().replace('\0', ' ').strip()
            out.append((round(size), name.split('/dist/')[-1][:50] or 'gateway', len(os.listdir(f'/proc/{one}/task'))))
        except OSError:
            pass
    return out


def say(what, pid):
    found = tree(pid)
    print(f'{VARIANT:6} {what:28} {sum(m for m, *_ in found):5} MB  ', '; '.join(f'{m} {n} ({k} threads)' for m, n, k in found), flush=True)


def call(port, key, size):
    ask = http.client.HTTPConnection('127.0.0.1', port, timeout=120)
    ask.request('POST', routes.THROUGH + '/responses', json.dumps({'model': t.MODEL, 'instructions': 'You are an assistant.' + ' word' * (size // 5), 'stream': True,
                'input': [{'type': 'message', 'role': 'user', 'content': [{'type': 'input_text', 'text': 'Hi'}]}]}), {'Authorization': 'Bearer ' + key})
    answer = ask.getresponse()
    text = answer.read()
    ask.close()
    if answer.status != 200 or b'response.completed' not in text:
        print('  a call failed:', answer.status, text[:300], flush=True)


def busy(what, gateway, key, at_once, rounds, size):
    """The most it takes while `at_once` runs make `rounds` calls each."""
    most, over = [], threading.Event()

    def one():
        for _ in range(rounds):
            call(gateway.port, key, size)
    threads = [threading.Thread(target=one) for _ in range(at_once)]
    [x.start() for x in threads]
    threading.Thread(target=lambda: ([x.join() for x in threads], over.set()), daemon=True).start()
    while not over.wait(0.5):
        most.append(sum(m for m, *_ in tree(gateway.proc.pid)))
    print(f'{VARIANT:6} {what:28} {max(most or [0]):5} MB at most', flush=True)


def main():
    idle = float(sys.argv[2]) if len(sys.argv) > 2 else 8
    rounds = int(sys.argv[3]) if len(sys.argv) > 3 else 1
    folder = tempfile.mkdtemp(prefix='lean-' + VARIANT, dir=os.environ.get('TMPDIR'))
    openai = t.OpenAI()

    def answers(handler, body):
        time.sleep(1)
        return [t.says('One two three.')]
    openai.model = t.FakeModel(*[answers] * (100 + 60 * rounds)).server.server_port
    gateway = t.Gateway(folder, openai, lean=VARIANT == 'lean')
    try:
        gateway.start()
        gateway.ready()
        gateway.stop()
        gateway.sign_in(openai.pair())
        began = time.monotonic()
        gateway.start()
        gateway.ready()
        print(VARIANT, 'up after', round(time.monotonic() - began), 's', flush=True)
        say('just started', gateway.proc.pid)
        key = routes.through_key(gateway.config)
        call(gateway.port, key, 0)
        for at in (1, 3):
            time.sleep(max(0, began + at * 60 - time.monotonic()))
            say(f'idle, {at} min after start', gateway.proc.pid)
        for _ in range(rounds):
            time.sleep(idle * 60)
            say(f'idle, {(time.monotonic() - began) / 60:.0f} min after start', gateway.proc.pid)
            busy('one run, 8 calls', gateway, key, 1, 8, 60000)
            busy('six runs at once', gateway, key, 6, 8, 60000)
        say('right after', gateway.proc.pid)
        print(VARIANT, 'calls made', len(openai.calls), 'all signed in', all(c['live'] for c in openai.calls), flush=True)
    finally:
        gateway.stop()


VARIANT = sys.argv[1] if len(sys.argv) > 1 else 'lean'
if __name__ == '__main__':
    main()
