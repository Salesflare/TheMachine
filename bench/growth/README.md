# What grows with the store

Counts SQLite's own work (steps of its engine, pages asked for) for every page, reading action, model tool and background
step. The counts don't depend on how busy the computer is. Made-up data only; needs Linux and Python 3.12.

| File | What it does |
|---|---|
| `operations.py` | The list of what runs. Add a new page, tool or step here |
| `sweep.py` | Runs them on one store, three times each: first, again, and after one new mail |
| `table.py` | Compares sweeps of two or more sizes and says what grows |
| `causes.py` | The statements and places in the code behind the growth |
| `sqlwatch.py` | The counting. As `sitecustomize` it also records whole test runs |

```bash
python3 bench/core/data.py medium /root/data/medium         # 100,000 messages; large: 600,000
cp -r /root/data/medium /root/run/medium                    # a sweep writes: always on a copy, a new one each time
python3 bench/growth/sweep.py /root/run/medium medium.json              # all of it
python3 bench/growth/sweep.py /root/run/medium medium.json 'project'    # only what matches
python3 bench/growth/table.py medium.json large.json        # what grows; --all, --state first|again|mail
python3 bench/growth/table.py large.json --sql 'record, project'        # its statements
python3 bench/growth/causes.py medium.json large.json 40
```

`tests/test_growth.py` runs the same list on two small stores in the test set and fails when something new grows.
Compare steps and pages between runs, not milliseconds. An operation with 0 steps had nothing to do on this data: that
says nothing about it.
