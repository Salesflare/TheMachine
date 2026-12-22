# Benchmarks for the Machine Core experiment

Made-up data only. Needs Linux and Python 3.12 or newer; nothing to install.

| File | What it does |
|---|---|
| `data.py` | Makes a real app database (sealed, through `Store.commit_page`) in four sizes, the same for the same seed |
| `app_profile.py` | Start-up, background steps, pages (alone and beside background work), Graph builds, on a copy of such a store |
| `threads.py` | CPU by thread and child process of a running service, from `/proc` only |

```bash
python3 bench/core/data.py medium /root/data/medium
cp -r /root/data/medium /root/run/medium            # the parts write: always on a copy
python3 bench/core/app_profile.py graph /root/run/medium 5
```

In your own script: `sys.path.insert(0, 'bench/core'); import data; store, config = data.open_store(folder)`. The clock is
pinned at `data.NOW`; a script that opens a store itself calls `data.clock()` first. `app_profile.py`'s docstring says
which parts there are. Name the server, the Python and SQLite versions and the commit with every number.
