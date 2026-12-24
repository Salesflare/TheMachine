#!/usr/bin/env python3
"""The pin of a program we build ourselves: our engine (engine/, pins/engine-pin.json), or with --search as the first word the
one for search by meaning (search-core/, pins/search-pin.json). machine/engine/release.py says how they are used.

    python3 scripts/engine_pin.py source            the checksum of engine/ as it is here
    python3 scripts/engine_pin.py check             fails when the pin was built from another engine/
    python3 scripts/engine_pin.py try <program>     fails when it doesn't start on this computer
    python3 scripts/engine_pin.py pack <program> <computer> <folder>   <folder>/the-machine-engine-<computer>.gz, the same every time
    python3 scripts/engine_pin.py write <tag> <folder>                 the pin for the packed programs in <folder>

Its workflow (.github/workflows/engine.yml, search.yml) builds, packs and publishes when its folder changed on main, and opens
a pull request with what `write` made of it. The checksum is of the program itself, not of the .gz."""
import gzip
import hashlib
import json
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT))
from machine.engine import release  # noqa: E402


def check(data=None, source=None, what=release.ENGINE):
    """What is wrong with the pin, or ''. An empty one is fine: nothing is shipped yet."""
    data = data or release.pin(what.pin)
    if not data['tag']:
        return ''
    if set(data['sha256']) != set(release.TARGETS):
        return f'pins/{what.pin.name} does not name a program for every computer'
    if data['source'] != (source or release.source(what=what)):
        return f'{what.source}/ changed since the pinned programs were built: merge the pull request the engine workflow opened first'
    return ''


def pack(program, key, folder, what=release.ENGINE):
    if key not in release.TARGETS:
        raise SystemExit(f'no such computer: {key}')
    target = Path(folder) / release.asset(key, what)
    target.parent.mkdir(parents=True, exist_ok=True)
    target.write_bytes(gzip.compress(Path(program).read_bytes(), 9, mtime=0))
    return target


def write(tag, folder, path=None, what=release.ENGINE):
    path = path or what.pin
    sums = {key: hashlib.sha256(gzip.decompress((Path(folder) / release.asset(key, what)).read_bytes())).hexdigest() for key in sorted(release.TARGETS)}
    path.write_text(json.dumps({**release.pin(path), 'tag': tag, 'source': release.source(what=what), 'sha256': sums}, indent=2) + '\n', encoding='utf-8')


def main(args):
    what = release.SEARCH if args[:1] == ['--search'] else release.ENGINE
    match args[1:] if what is release.SEARCH else args:
        case ['source']:
            print(release.source(what=what))
        case ['check']:
            wrong = check(what=what)
            print(wrong or f'the pin fits {what.source}/')
            return bool(wrong)
        case ['try', program]:
            started = release.starts(program, what.protocol)
            # The Intel one is built on an Apple Mac, whose stand-in for an Intel processor lacks what the search program
            # needs: it runs and says so, and a Machine like that keeps searching by words
            unfit = not started and what is release.SEARCH and release.says(program).get('type') == 'unfit'
            print('it starts' if started else 'it runs, and says this processor is not one for it' if unfit else 'it does not start here')
            return not (started or unfit)
        case ['pack', program, key, folder]:
            print(pack(program, key, folder, what))
        case ['write', tag, folder]:
            write(tag, folder, what=what)
        case _:
            print(__doc__)
            return 2
    return 0


if __name__ == '__main__':
    sys.exit(main(sys.argv[1:]))
