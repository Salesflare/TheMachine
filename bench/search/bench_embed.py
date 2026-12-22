"""Seconds per message and memory of making vectors, on one core (taskset) or as many as the program takes.

    python3 bench_embed.py MESSAGES.jsonl program PROGRAM MODEL.tmv [--repeat 5] [--n 300] [--cpus 0]
    python3 bench_embed.py MESSAGES.jsonl server NAME -- llama-server -m FILE --port 8799 ...

Standard library only. Prints one JSON line: ms per message (median, p95, p99), tokens and messages a second, CPU
seconds per 1,000 messages, start to first vector (cold: after the page cache was dropped, when run as root; warm), and memory
from /proc: anon (the program's own), file (mapped model pages, which the system may drop), and the peak of both."""
import argparse
import json
import os
import re
import statistics
import subprocess
import sys
import time
import urllib.request


def memory(pid):
    text = open(f'/proc/{pid}/status').read()
    get = lambda k: int(re.search(k + r':\s+(\d+)', text)[1]) / 1024
    return {'anon': round(get('RssAnon'), 1), 'file': round(get('RssFile'), 1), 'now': round(get('VmRSS'), 1), 'peak': round(get('VmHWM'), 1)}


def cpu(pid):
    part = open(f'/proc/{pid}/stat').read().rsplit(')', 1)[1].split()
    return (int(part[11]) + int(part[12])) / os.sysconf('SC_CLK_TCK')


class Program:
    def __init__(self, command, cpus):
        self.child = subprocess.Popen((['taskset', '-c', cpus] if cpus else []) + command, stdin=subprocess.PIPE, stdout=subprocess.PIPE)

    def ask(self, text, dims=256):
        self.child.stdin.write(json.dumps({'id': 1, 'texts': [text], 'dims': dims}).encode() + b'\n'); self.child.stdin.flush()
        return json.loads(self.child.stdout.readline())['tokens'][0]


class Server:
    def __init__(self, command, cpus):
        self.port = command[command.index('--port') + 1]
        self.child = subprocess.Popen((['taskset', '-c', cpus] if cpus else []) + command, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
        while True:
            try:
                urllib.request.urlopen(f'http://127.0.0.1:{self.port}/v1/models', timeout=2).read(); return
            except OSError:
                time.sleep(0.02)

    def ask(self, text):
        r = urllib.request.Request(f'http://127.0.0.1:{self.port}/v1/embeddings', json.dumps({'model': 'x', 'input': [text]}).encode(), {'Content-Type': 'application/json'})
        return json.load(urllib.request.urlopen(r, timeout=300))['usage']['prompt_tokens']


def start(kind, command, cpus, cold):
    if cold:
        os.sync()
        try:
            open('/proc/sys/vm/drop_caches', 'w').write('3')
        except OSError:
            return None, None
    at = time.perf_counter()
    it = (Program if kind == 'program' else Server)(command, cpus)
    it.ask('hello there')
    return it, time.perf_counter() - at


def main():
    argv, command = (sys.argv[1:sys.argv.index('--')], sys.argv[sys.argv.index('--') + 1:]) if '--' in sys.argv else (sys.argv[1:], [])
    p = argparse.ArgumentParser()
    p.add_argument('messages'); p.add_argument('kind'); p.add_argument('rest', nargs='*')
    p.add_argument('--repeat', type=int, default=5); p.add_argument('--n', type=int, default=300); p.add_argument('--cpus', default='')
    a = p.parse_args(argv)
    if a.kind == 'program':
        command = [a.rest[0], 'embed', a.rest[1]]
    rows = [json.loads(line) for line in open(a.messages)]
    rows = rows[::max(1, len(rows) // a.n)][:a.n]
    texts = [(re.sub(r'\s+', ' ', r['title'])[:300] + '\n' + re.sub(r'\s+', ' ', r['body'])[:2000]) for r in rows]
    colds, warms = [], []
    for cold in (True, False):
        for _ in range(a.repeat):
            it, took = start(a.kind, command, a.cpus, cold)
            if it:
                (colds if cold else warms).append(took); it.child.terminate(); it.child.wait()
    it, _ = start(a.kind, command, a.cpus, False)
    pid = it.child.pid
    idle = memory(pid)
    rates, all_ms, used = [], [], []
    for _ in range(a.repeat):
        begin, c, tokens = time.perf_counter(), cpu(pid), 0
        for t in texts:
            at = time.perf_counter(); tokens += it.ask(t); all_ms.append((time.perf_counter() - at) * 1000)
        rates.append(len(texts) / (time.perf_counter() - begin)); used.append((cpu(pid) - c) / len(texts) * 1000)
    all_ms.sort()
    at = lambda q: round(all_ms[int(q * (len(all_ms) - 1))], 1)
    s = lambda v: [round(statistics.median(v), 3), round(min(v), 3), round(max(v), 3)] if v else None
    print(json.dumps({'what': a.rest[-1] if a.rest else command[2], 'messages': len(texts), 'repeat': a.repeat, 'tokens_mean': round(tokens / len(texts)), 'cpus': a.cpus or 'all',
                      'ms_p50': at(.5), 'ms_p95': at(.95), 'ms_p99': at(.99), 'per_second': s(rates), 'cpu_s_per_1000': s(used), 'tokens_per_second': round(statistics.median(rates) * tokens / len(texts)),
                      'start_cold_s': s(colds), 'start_warm_s': s(warms), 'memory_first': idle, 'memory_after': memory(pid)}))
    it.child.terminate()


main()
