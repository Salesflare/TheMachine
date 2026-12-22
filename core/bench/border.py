#!/usr/bin/env python3
"""The proof's measurements: does the core answer exactly as today's Python, and what does each border cost?

    python3 core/bench/border.py <machine_core .so/.pyd> <machine-core program> [--quick] [--json file]

Compares with the app's own code (machine/folding.py, embeddings.py Index.lanes), never a copy of it. Made-up data only.
Times are the median of 7 rounds, with the lowest and highest."""
import array
import importlib.util
import json
import platform
import random
import statistics
import struct
import subprocess
import sys
import time
import unicodedata
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent.parent
sys.path.insert(0, str(ROOT))
import embeddings  # noqa: E402
from machine import folding  # noqa: E402

ROUNDS = 7
NAMES = ['Ann Example', 'Zoë Müller', 'José Muñoz García', 'Łukasz Wójcik', 'РОМАШКА ООО', 'さくら商事', 'Søren Ærø', 'Example Company Ltd',
         'Nguyễn Thị Ánh', 'علي حسن', 'Straße 12', 'plain words in a subject line']


def load(path):
    spec = importlib.util.spec_from_file_location('machine_core', path)
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


class Program:
    """The core as a program of its own."""

    def __init__(self, path):
        self.proc = subprocess.Popen([path], stdin=subprocess.PIPE, stdout=subprocess.PIPE)

    def ask(self, kind, body=b''):
        self.proc.stdin.write(kind + struct.pack('<I', len(body)) + body)
        self.proc.stdin.flush()
        status, size = struct.unpack('<BI', self.proc.stdout.read(5))
        found = self.proc.stdout.read(size)
        if status:
            raise ValueError('refused')
        return found

    def fold_all(self, texts):
        found = self.ask(b'f', b''.join(struct.pack('<I', len(t)) + t for t in (t.encode() for t in texts)))
        out, at = [], 0
        while at < len(found):
            end = at + 4 + struct.unpack_from('<I', found, at)[0]
            out.append(found[at + 4:end].decode())
            at = end
        return out

    def rss_mb(self):
        try:
            text = Path(f'/proc/{self.proc.pid}/status').read_text()
        except OSError:
            return None
        return round(int(text.split('VmRSS:')[1].split()[0]) / 1024, 1)

    def close(self):
        self.proc.stdin.close()
        self.proc.wait(10)


def timed(work, per=1):
    """[median, lowest, highest] in microseconds per `per`."""
    took = []
    for _ in range(ROUNDS):
        start = time.perf_counter()
        work()
        took.append((time.perf_counter() - start) * 1e6 / per)
    return [round(x, 3) for x in (statistics.median(took), min(took), max(took))]


def fold_parity(core, quick):
    """Every character there is, alone and inside a word, and random mixtures: where the two differ."""
    chars = [chr(c) for c in range(0x110000) if not 0xd800 <= c < 0xe000]
    differ = [c for c in chars if core.fold(c) != folding.fold(c)]
    inside = sum(core.fold(f'a{c}e\u0301') != folding.fold(f'a{c}e\u0301') for c in chars)
    known = [c for c in differ if unicodedata.category(c) != 'Cn']
    rng = random.Random(1)
    common = [c for c in chars[:0x3000] if unicodedata.category(c) != 'Cn']
    mixed = [''.join(rng.choices(common, k=12)) for _ in range(20000 if quick else 200000)]
    return {'characters': len(chars), 'differ_alone': len(differ), 'of_these_known_to_this_python': len(known), 'examples': [f'U+{ord(c):04X}' for c in (known or differ)[:8]],
            'differ_inside_a_word': inside, 'random_texts': len(mixed), 'random_differ': sum(a != folding.fold(b) for a, b in zip(core.fold_all(mixed), mixed))}


def index(count, dims=256):
    """The app's own index with made-up vectors, and the same stored bytes one vector after another."""
    rng = random.Random(2)
    kept = embeddings.Index('bench', dims)
    for key in range(count):
        kept.put(key << embeddings.SHIFT, array.array('f', [rng.gauss(0, 1) for _ in range(dims)]).tobytes())
    rows = bytes(kept.added)
    kept.settle()
    probe = [rng.gauss(0, 1) for _ in range(dims)]
    step = max(map(abs, probe)) / 127
    return kept, rows, probe, bytes(round(x / step) & 255 for x in probe)


def scoring(core, program, count):
    kept, rows, probe, q = index(count)
    inside = core.Vectors(256)
    inside.add(rows)
    program.ask(b'n', struct.pack('<I', 256))
    program.ask(b'a', rows)
    values, off, _, _ = kept.lanes(probe)
    today = [v - off for v in values]
    same = today == list(memoryview(inside.scores(q)).cast('i')) == list(memoryview(program.ask(b's', q)).cast('i'))
    return {'vectors': count, 'the_same_numbers': same, 'today_us': timed(lambda: kept.lanes(probe)), 'inside_python_us': timed(lambda: inside.scores(q)),
            'program_us': timed(lambda: program.ask(b's', q)), 'best_20_inside_us': timed(lambda: inside.best(q, 20)),
            'best_20_the_same': inside.best(q, 20) == sorted(enumerate(today), key=lambda p: (-p[1], p[0]))[:20], 'program_rss_mb': program.rss_mb()}


def nearest(core, count, width=32):
    """The closest by one bit a number, against plain Python, and its time over `count` vectors."""
    rng = random.Random(3)
    codes, probe = rng.randbytes(width * count), rng.randbytes(width)
    small = codes[:width * 2000]
    want = sorted((sum((a ^ b).bit_count() for a, b in zip(small[width * i:width * i + width], probe)), i) for i in range(2000))[:300]
    return {'vectors': count, 'bytes_each': width, 'the_same': core.nearest(small, probe, b'', 300) == want, 'best_300_us': timed(lambda: core.nearest(codes, probe, b'', 300))}


def folding_times(core, program):
    many = NAMES * 1000
    return {'texts': len(many), 'today_us': timed(lambda: [folding.fold(t) for t in many], len(many)), 'inside_one_by_one_us': timed(lambda: [core.fold(t) for t in many], len(many)),
            'inside_as_a_list_us': timed(lambda: core.fold_all(many), len(many)), 'program_as_a_list_us': timed(lambda: program.fold_all(many), len(many)),
            'program_one_by_one_us': timed(lambda: [program.fold_all([t]) for t in many[:1200]], 1200)}


def starts(path):
    program = Program(path)
    program.ask(b'v')
    program.close()


def breaks(core):
    """What the app sees when the core breaks, or gets a text that isn't one."""
    found = {}
    for name, work in (('a_panic', core.broken), ('half_a_character', lambda: core.fold('\ud800'))):
        try:
            work()
            found[name] = 'no error'
        except BaseException as error:  # a panic is no Exception for PyO3
            found[name] = f'{type(error).__name__}, caught by `except Exception`: {isinstance(error, Exception)}'
    return found


def main():
    args = [a for a in sys.argv[1:] if not a.startswith('--')]
    out = args.pop(2) if '--json' in sys.argv else None
    quick = '--quick' in sys.argv
    begin = time.perf_counter()
    core = load(args[0])
    loaded = (time.perf_counter() - begin) * 1000
    program = Program(args[1])
    found = {'python': platform.python_version(), 'unicode': unicodedata.unidata_version, 'computer': platform.platform(), 'chip': platform.machine(),
             'load_ms': round(loaded, 2), 'program_start_us': timed(lambda: starts(args[1])), 'program_empty_rss_mb': program.rss_mb(),
             'bytes': {Path(a).name: Path(a).stat().st_size for a in args}, 'breaks': breaks(core),
             'fold': fold_parity(core, quick), 'fold_times': folding_times(core, program), 'round_trip_us': timed(lambda: [program.ask(b'v') for _ in range(1000)], 1000),
             'nearest': [nearest(core, 100000), nearest(core, 1000000)],
             'scores': [scoring(core, program, n) for n in ((5000,) if quick else (20000, 100000))]}
    program.close()
    text = json.dumps(found, indent=1, ensure_ascii=False)
    print(text)
    if out:
        Path(out).write_text(text + '\n', encoding='utf-8')
    return not (all(s['the_same_numbers'] and s['best_20_the_same'] for s in found['scores']) and all(n['the_same'] for n in found['nearest']))


if __name__ == '__main__':
    sys.exit(main())
