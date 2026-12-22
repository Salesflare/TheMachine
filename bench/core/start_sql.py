"""Which SQL a start of the app spends its time on: every statement of App(), grouped by its text, longest first.

    python3 bench/core/start_sql.py <copy of a store> [cold]

cold (needs root): the disk cache is dropped first, as after a server's restart."""
import collections
import json
import re
import subprocess
import sys
import time
from pathlib import Path

sys.path[:0] = [str(Path(__file__).resolve().parents[2]), str(Path(__file__).resolve().parent)]
import app_profile  # noqa: E402
import assistant  # noqa: E402, F401
import data  # noqa: E402
from machine import timing  # noqa: E402

data.clock()
spent = collections.defaultdict(lambda: [0, 0.0, ''])


def counted(name):
    real = getattr(timing.StoreConnection, name)

    def run(self, sql, *args):
        began = time.monotonic()
        try:
            return real(self, sql, *args)
        finally:
            frame, where = sys._getframe(1), []
            while frame and len(where) < 3:  # who asked: the nearest places outside the wrappers
                if 'timing.py' not in frame.f_code.co_filename and '<' not in frame.f_code.co_name:
                    where.append(f'{Path(frame.f_code.co_filename).name}:{frame.f_lineno}')
                frame = frame.f_back
            found = spent[re.sub(r'\s+', ' ', sql)[:150]]
            found[0], found[1], found[2] = found[0] + 1, found[1] + time.monotonic() - began, ' < '.join(where)
    return run


for method in ('execute', 'executescript'):
    setattr(timing.StoreConnection, method, counted(method))
if 'cold' in sys.argv:
    subprocess.run(['sync'], check=True)
    Path('/proc/sys/vm/drop_caches').write_text('3')
read, began = app_profile.read_bytes(), time.monotonic()
app_profile.app_of(sys.argv[1])
took = time.monotonic() - began
print(json.dumps({'app_s': round(took, 2), 'sql_s': round(sum(v[1] for v in spent.values()), 2), 'read': str(read), 'read_after': str(app_profile.read_bytes())}))
for sql, (times, seconds, where) in sorted(spent.items(), key=lambda i: -i[1][1])[:16]:
    print(f'{seconds:7.2f} s x{times:4} {where}\n            {sql}')
sys.stdout.flush()
__import__('os')._exit(0)
