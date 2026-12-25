#!/usr/bin/env python3
"""How much memory each test file takes at its most, so scripts/test.py never runs files side by side whose peaks together
fill a CI slot (5 GB): the slot's run would be stopped (scripts/ci_memory_tmp.py), and a release starts again.

scripts/test_memory.json holds the measured peak, in MB, of the files that take HEAVY or more. A file it doesn't name counts as
OTHERS, which is about what the biggest of the others take. While files run, scripts/test.py measures them (Watch) and counts
the most a file took so far when that is more than its number here, and says at the end which ones did.

A full run's test-impact map keeps what it measured. To write the numbers down again:
    python3 scripts/test_impact.py fetch map.json.gz && python3 scripts/test_memory.py map.json.gz [another.json.gz ...]
The higher of a file's peaks counts, and a file that isn't in the maps keeps its number."""
import gzip
import json
from pathlib import Path
import sys
import threading

ROOT = Path(__file__).resolve().parent.parent
KEPT = Path(__file__).with_name('test_memory.json')
HEAVY = 700
OTHERS = {'.py': 300, '.mjs': 500}


class Expected:
    def __init__(self, known=None):
        self.known = json.loads(KEPT.read_text(encoding='utf-8')) if known is None else known

    def __call__(self, name):
        return self.known.get(name) or OTHERS[Path(name).suffix]


class Watch:
    """Measures what the running files take: programs() gives [(test file, MB)] of every program in the slot now."""
    def __init__(self, programs, pause=0.5):
        self.programs, self.pause, self.peaks, self.ended = programs, pause, {}, threading.Event()

    def look(self):
        now = {}
        for name, mb in self.programs():
            if name:
                now[name] = now.get(name, 0) + mb
        for name, mb in now.items():
            self.peaks[name] = max(mb, self.peaks.get(name, 0))

    def __enter__(self):
        def go():
            while not self.ended.wait(self.pause):
                try:
                    self.look()
                except OSError:
                    pass  # a program that just ended
        if self.programs:
            threading.Thread(target=go, name='memory-watch', daemon=True).start()
        return self

    def __exit__(self, *_):
        self.ended.set()


def write(maps, kept=KEPT):
    known, seen = json.loads(kept.read_text(encoding='utf-8')) if kept.exists() else {}, {}
    for path in maps:
        with gzip.open(path, 'rt', encoding='utf-8') as source:
            for name, mb in (json.load(source).get('peaks') or {}).items():
                seen[name] = max(mb, seen.get(name, 0))
    known.update(seen)
    there = {name: round(mb) for name, mb in known.items() if mb >= HEAVY and (ROOT / 'tests' / name).exists()}
    kept.write_text(json.dumps(dict(sorted(there.items())), indent=1) + '\n', encoding='utf-8')
    return there


if __name__ == '__main__':
    if len(sys.argv) < 2:
        sys.exit(__doc__)
    print(f'{len(write(sys.argv[1:]))} files of {HEAVY} MB or more -> {KEPT.relative_to(ROOT)}')
