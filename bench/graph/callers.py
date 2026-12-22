"""Who calls a function most in a build, and the time per pass with other first names than the made-up data has.

    python3 bench/graph/callers.py STORE_COPY FUNCTION          its callers, by number of calls
    python3 bench/graph/callers.py STORE_COPY --names           first names shared by how many people"""
import collections
import cProfile
import pstats
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import stores  # noqa: E402

folder = Path(sys.argv[1]).resolve()
harness = stores.ready(folder)
import graph  # noqa: E402
import graph_apart  # noqa: E402
import message_seal  # noqa: E402
from machine.store import graph_history  # noqa: E402

graph_history.KEEP = False
path = stores.database(folder)
db = graph_apart._connect(str(path), message_seal.load_key(path), True)
if sys.argv[2] == '--names':
    firsts = collections.Counter(r[0].split()[0] for r in db.execute("SELECT name FROM graph_nodes WHERE kind='person' AND name LIKE '% %'"))
    print(sum(firsts.values()), 'people with a full name,', len(firsts), 'first names, the commonest on', firsts.most_common(1)[0][1] if firsts else 0,
          'pairs that share one:', sum(n * (n - 1) // 2 for n in firsts.values()))
    raise SystemExit
profile = cProfile.Profile()
profile.runcall(graph.build, db, harness.CONFIG, harness.NOW.isoformat(), history=True)
pstats.Stats(profile).sort_stats('ncalls').print_callers(sys.argv[2] + '$|\\(' + sys.argv[2] + '\\)')
