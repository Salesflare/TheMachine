"""A whole export and two nightly backups of one made-up store: seconds, CPU, own memory, disk, and what the to-do list
and another writer wait beside them.   python3 exports.py FOLDER RESTIC"""
import json, os, shutil, sys, threading, time, statistics as st
sys.path[:0] = ['tests/growth', 'tests', '.']
from pathlib import Path
import app_profile, data, backup, moving, timeutil, datetime as dt
folder, restic = Path(sys.argv[1]), sys.argv[2]
app = app_profile.app_of(folder)
made = json.loads((folder / 'made.json').read_text())
config = folder / 'config.json'; config.write_text(json.dumps(data.config(folder, made['size']))); app.config_path = config
none = folder.parent / (folder.name + '-empty'); shutil.rmtree(none, ignore_errors=True)
for n in ('ws', 'claw', 'home', 'out', 'repo'): (none / n).mkdir(parents=True)
kids = lambda: [p for p in os.listdir('/proc') if p.isdigit() and open(f'/proc/{p}/stat').read().rsplit(')', 1)[1].split()[1] == str(os.getpid())]
def anon():
    total = 0
    for p in [str(os.getpid()), *kids()]:
        try: total += next(int(l.split()[1]) for l in open(f'/proc/{p}/status') if l.startswith('RssAnon')) >> 10
        except (OSError, StopIteration): pass
    return total
size = lambda p: sum(f.stat().st_size for f in Path(p).rglob('*') if f.is_file()) >> 20
def page(): t = time.time(); app.status_built(False); return time.time() - t
def write():
    t = time.time()
    with app.store.connect() as db: db.execute('CREATE TABLE IF NOT EXISTS other_writer(at REAL)'); db.execute('INSERT INTO other_writer VALUES(?)', (t,))
    return time.time() - t
def run(name, call):
    over, said, peak = threading.Event(), {}, [0]
    def go():
        try: said['r'] = call()
        except Exception as e: said['r'] = f'{type(e).__name__}: {str(e)[:200]}'
        over.set()
    def mem():
        while not over.is_set():
            try: peak[0] = max(peak[0], anon())
            except Exception: pass
            time.sleep(0.2)
    t, c = time.time(), os.times(); a = threading.Thread(target=go); a.start(); threading.Thread(target=mem, daemon=True).start()
    pages, writes = [], []
    while not over.is_set():
        pages.append(page()); writes.append(write()); over.wait(0.5)
    a.join(); e = os.times()
    print(f"{name}: {time.time() - t:.0f} s, cpu app {e[0] + e[1] - c[0] - c[1]:.0f} programs {e[2] + e[3] - c[2] - c[3]:.0f}, own memory at most {peak[0]} MB, "
          f"list middle {st.median(pages):.2f} longest {max(pages):.2f} s, write longest {max(writes):.2f} s ({len(pages)})  {str(said['r'])[:160]}", flush=True)
page(); alone = [page() for _ in range(9)]
print(f"{made.get('events') or made['size']} store {size(folder)} MB; list alone middle {st.median(alone):.2f} longest {max(alone):.2f}, memory {anon()} MB", flush=True)
run('export', lambda: moving.export(config, none / 'out', passphrase='made up for a test only', workspace=none / 'ws', openclaw_home=none / 'claw', home=none / 'home')[0].stat().st_size >> 20)
shutil.rmtree(none / 'out')
backup.setup(config, str(none / 'repo'), binary=restic)
night = lambda at: backup.nightly(config, at, workspace=none / 'ws', openclaw_home=none / 'claw', home=none / 'home')
run('first night', lambda: night(timeutil.clock())); one = size(none / 'repo')
app_profile.mails(app, 200, 77)
run('second night, 200 new mails', lambda: night(timeutil.clock() + dt.timedelta(days=1)))
print(f"repository {one} MB, then {size(none / 'repo')} MB", flush=True)
shutil.rmtree(none, ignore_errors=True); sys.stdout.flush(); os._exit(0)
