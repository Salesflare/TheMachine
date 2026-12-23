"""One Graph build with search by meaning on, as its own process runs it: python3 bench/graph/vectors_once.py STORE_FOLDER
One JSON line: CPU, wall, the peak of the whole build and of each pass (the kernel's high-water mark, reset per pass)."""
import gc
import json
import os
import sys
import time
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import stores  # noqa: E402

os.environ.setdefault('GRAPH_VECTORS', '1')


def high():
    with open('/proc/self/status') as f:
        found = next(int(line.split()[1]) for line in f if line.startswith('VmHWM')) // 1024
    Path('/proc/self/clear_refs').write_text('5')
    return found


folder = Path(sys.argv[1]).resolve()
harness = stores.ready(folder)
from machine.graph import apart, laps  # noqa: E402
from machine.graph import core as graph  # noqa: E402
from machine.store import graph_history  # noqa: E402
import message_seal  # noqa: E402

gc.disable()  # as apart.main does
graph_history.KEEP = False
peaks, cpu = {}, {}


class Laps(laps.Laps):
    def __init__(self):
        super().__init__()
        self.since = time.process_time()
        high()

    def __call__(self, name, result=None):
        cpu[name], peaks[name] = round((time.process_time() - self.since) * 1000), high()
        self.since = time.process_time()
        return super().__call__(name, result)


laps.Laps = Laps
path = stores.database(folder)
db = apart._connect(str(path), message_seal.load_key(path), True)
start, wall = time.process_time(), time.perf_counter()
found = graph.build(db, harness.CONFIG, harness.NOW.isoformat(), history=True)
print(json.dumps({'store': folder.name, 'cpu_ms': round((time.process_time() - start) * 1000), 'wall_ms': round((time.perf_counter() - wall) * 1000),
                  'peak_mb': max(peaks.values()), 'projects_cpu_ms': cpu['projects'], 'peaks_mb': peaks, 'signals': found['signals']}))
