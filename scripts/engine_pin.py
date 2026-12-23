#!/usr/bin/env python3
"""The pin of our own engine (engine/, pins/engine-pin.json; machine/engine/release.py says how it is used).

    python3 scripts/engine_pin.py source            the checksum of engine/ as it is here
    python3 scripts/engine_pin.py check             fails when the pin was built from another engine/
    python3 scripts/engine_pin.py try <program>     fails when it doesn't start on this computer
    python3 scripts/engine_pin.py pack<program> <computer> <folder>   <folder>/the-machine-engine-<computer>.gz, the same every time
    python3 scripts/engine_pin.py write <tag> <folder>                 the pin for the packed programs in <folder>

The engine workflow (.github/workflows/engine.yml) builds, packs and publishes when engine/ changed on main, and opens a
pull request with what `write` made of it. The checksum is of the program itself, not of the .gz."""
import gzip
import hashlib
import json
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT))
from machine.engine import release  # noqa: E402


def check(data=None, source=None):
    """What is wrong with the pin, or ''. An empty one is fine: nothing is shipped yet."""
    data = data or release.pin()
    if not data['tag']:
        return ''
    if set(data['sha256']) != set(release.TARGETS):
        return 'pins/engine-pin.json does not name a program for every computer'
    if data['source'] != (source or release.source()):
        return 'engine/ changed since the pinned programs were built: merge the pull request the engine workflow opened first'
    return ''


def pack(program, key, folder):
    if key not in release.TARGETS:
        raise SystemExit(f'no such computer: {key}')
    target = Path(folder) / release.asset(key)
    target.parent.mkdir(parents=True, exist_ok=True)
    target.write_bytes(gzip.compress(Path(program).read_bytes(), 9, mtime=0))
    return target


def write(tag, folder, path=release.PIN):
    sums = {key: hashlib.sha256(gzip.decompress((Path(folder) / release.asset(key)).read_bytes())).hexdigest() for key in sorted(release.TARGETS)}
    path.write_text(json.dumps({**release.pin(path), 'tag': tag, 'source': release.source(), 'sha256': sums}, indent=2) + '\n', encoding='utf-8')


def main(args):
    match args:
        case ['source']:
            print(release.source())
        case ['check']:
            wrong = check()
            print(wrong or 'the pin fits engine/')
            return bool(wrong)
        case ['try', program]:
            started = release.starts(program)
            print('it starts' if started else 'it does not start here')
            return not started
        case ['pack', program, key, folder]:
            print(pack(program, key, folder))
        case ['write', tag, folder]:
            write(tag, folder)
        case _:
            print(__doc__)
            return 2
    return 0


if __name__ == '__main__':
    sys.exit(main(sys.argv[1:]))
