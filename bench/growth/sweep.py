"""Every page, reading action, model tool and background step on one made-up store, with the work each does counted by
SQLite (sqlwatch.py) and its CPU. Run it on stores of several sizes and compare with table.py.

    python3 bench/growth/sweep.py FOLDER OUT.json [only]     FOLDER: a copy of a store made by bench/core/data.py; it writes

Each one runs three times: `first` (right after the start, nothing kept), `again` (nothing changed) and `mail` (after one
new mail). What a page costs after one new mail is what a Machine pays all day."""
import json
import os
import re
import sys
import time
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path[:0] = [str(HERE), str(HERE.parent / 'core'), str(HERE.parents[1]), str(HERE.parents[1] / 'tests')]
os.environ.setdefault('SQLWATCH_ROOT', str(HERE.parents[1]))
import sqlwatch  # noqa: E402
sqlwatch.on()
import app_profile  # noqa: E402
from operations import ids_of, operations  # noqa: E402

folder, out, only = Path(sys.argv[1]).resolve(), Path(sys.argv[2]), re.compile(sys.argv[3] if len(sys.argv) > 3 else '')
LONGEST = float(os.environ.get('SWEEP_LONGEST') or 900)


def measure(call):
    began, cpu = time.monotonic(), time.process_time()
    with sqlwatch.counted() as work:
        try:
            said = call()
            error = '' if not (isinstance(said, tuple) and said and isinstance(said[0], int) and said[0] >= 400) else f'HTTP {said[0]}'
        except Exception as problem:  # noqa: BLE001
            said, error = None, f'{type(problem).__name__}: {str(problem)[:100]}'
        except SystemExit as problem:
            said, error = None, f'SystemExit {problem}'
    took, cpu = time.monotonic() - began, time.process_time() - cpu
    top = sorted(work.rows.items(), key=lambda r: -r[1][1])
    top = {k: v for k, v in [*top[:12], *sorted(work.rows.items(), key=lambda r: -r[1][4])[:5], *sorted(work.rows.items(), key=lambda r: -r[1][0])[:3]]}
    return {'s': round(took, 4), 'cpu': round(cpu, 4), 'runs': work.total(0), 'steps': work.total(1), 'scanned': work.total(2), 'pages': work.total(4), 'error': error,
            'bytes': said[1] if isinstance(said, tuple) and len(said) > 1 and isinstance(said[1], int) else None, 'top': [[*k, *v] for k, v in top.items()]}


def main():
    found = []
    began = time.monotonic()
    with sqlwatch.counted() as work:
        app = app_profile.app_of(folder)
    found.append({'kind': 'start', 'name': 'App()', 'first': {'s': round(time.monotonic() - began, 3), 'cpu': 0, 'runs': work.total(0), 'steps': work.total(1), 'scanned': work.total(2),
                                                             'pages': work.total(4), 'error': '', 'top': [[*k, *v] for k, v in sorted(work.rows.items(), key=lambda r: -r[1][1])[:15]]}})
    at, stamp = ids_of(app), 100
    print(at, flush=True)
    with app_profile.serving(app) as ask:
        for kind, name, call in operations(app, ask, at):
            if not only.search(f'{kind}: {name}'):
                continue
            row = {'kind': kind, 'name': name, 'first': measure(call)}
            if row['first']['s'] < LONGEST:
                row['again'] = measure(call)
                stamp += 1
                app_profile.mails(app, 1, stamp)
                row['mail'] = measure(call)
            found.append(row)
            print(f"{kind:7} {name:32} " + ' | '.join(f"{row[w]['s'] * 1000:8.0f} ms {row[w]['steps']:>11,} steps {row[w]['pages']:>8,} p" for w in ('first', 'again', 'mail') if w in row)
                  + ' ' + row['first']['error'], flush=True)
            out.write_text(json.dumps({'folder': str(folder), 'at': at, 'rows': found}))
    os._exit(0)


if __name__ == '__main__':
    main()
