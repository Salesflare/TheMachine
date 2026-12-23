"""Where the write part of deleting the most-written people goes, by statement and by Python function."""
import sys, time, os, cProfile, pstats
sys.path[:0] = ['tests/growth', 'tests', '.']
import sqlwatch; sqlwatch.on()
import app_profile
from machine.graph import core as graph
app = app_profile.app_of(sys.argv[1]); app.graph_worker_on = True
with app.store.connect() as db:
    who = db.execute("SELECT id FROM graph_nodes WHERE kind='person' ORDER BY strength DESC LIMIT 1 OFFSET 5").fetchone()[0]
whole, marks, prof = graph._messages_of, [], cProfile.Profile()
def reading(*a, **k):
    out = whole(*a, **k)
    if not marks: marks.append(time.time()); prof.enable()
    return out
graph._messages_of = reading
with sqlwatch.counted() as work:
    done = app.action('graph_person_delete', {'node_id': who}, True)
prof.disable()
print(done.get('events'), 'messages; after reading', round(time.time() - marks[0], 1), 's')
for k, v in sorted(work.rows.items(), key=lambda r: -r[1][1])[:9]: print(k[1][:60], '|', ' '.join(k[0].split())[:110], '|', v[:5])
print('by pages')
for k, v in sorted(work.rows.items(), key=lambda r: -r[1][4])[:6]: print(k[1][:60], '|', ' '.join(k[0].split())[:110], '|', v[:5])
sys.stdout.flush(); pstats.Stats(prof).sort_stats('cumtime').print_stats(28); sys.stdout.flush(); os._exit(0)
