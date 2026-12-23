"""Deleting two people for good: seconds, highest memory, and how long another writer waits for the database meanwhile."""
import os, resource, sqlite3, subprocess, sys, time
sys.path[:0] = ['tests/growth', 'tests', '.']
import app_profile
folder = sys.argv[1]
app = app_profile.app_of(folder); app.graph_worker_on = True
path = str(app.store.path)
OTHER = '''
import sqlite3,sys,time
db=sqlite3.connect(sys.argv[1],timeout=600,isolation_level=None); worst=0
db.execute("CREATE TABLE IF NOT EXISTS other_writer(at REAL)")
end=time.time()+3000
while time.time()<end:
    t=time.time(); db.execute("INSERT INTO other_writer VALUES(?)",(t,)); worst=max(worst,time.time()-t)
    open(sys.argv[2],"w").write(str(worst)); time.sleep(0.05)
'''
with app.store.connect() as db:
    who = [r[0] for q in ("ORDER BY strength LIMIT 1", "ORDER BY strength DESC LIMIT 1 OFFSET 5") for r in db.execute("SELECT id FROM graph_nodes WHERE kind='person' " + q)]
rss = lambda: int(open('/proc/self/statm').read().split()[1]) * 4096 >> 20
print('memory before', rss(), 'MB', flush=True)
for node in who:
    note = folder + '/worst.txt'
    other = subprocess.Popen([sys.executable, '-c', OTHER, path, note]); time.sleep(1)
    t, c = time.time(), time.process_time()
    done = app.action('graph_person_delete', {'node_id': node}, True)
    took, cpu = time.time() - t, time.process_time() - c
    time.sleep(0.3); other.kill(); other.wait()
    print(f"messages {done.get('events')}  {took:.1f} s  cpu {cpu:.1f}  another writer waited {float(open(note).read()):.2f} s  highest memory {resource.getrusage(resource.RUSAGE_SELF).ru_maxrss >> 10} MB", flush=True)
sys.stdout.flush(); os._exit(0)
