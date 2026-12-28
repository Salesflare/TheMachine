# What grows with the store

Counts SQLite's own work (steps of its engine, pages asked for) for every page, reading action, model tool and background
step. The counts don't depend on how busy the computer is. Made-up data only; needs Linux and Python 3.12.

| File | What it does |
|---|---|
| `operations.py` | The list of what runs. Add a new page, tool or step here |
| `sweep.py` | Runs them on one store, three times each: first, again, and after one new mail |
| `table.py` | Compares sweeps of two or more sizes and says what grows |
| `causes.py` | The statements and places in the code behind the growth |
| `holds.py` | Which writes hold the database's one write lock, and how much work each does meanwhile |
| `sqlwatch.py` | The counting. As `sitecustomize` it also records whole test runs |
| `data.py`, `app_profile.py` | The made-up store in four sizes; the app served without its workers |

```bash
python3 tests/growth/data.py medium /root/data/medium         # 100,000 messages; large: 600,000
cp -r /root/data/medium /root/run/medium                    # a sweep writes: always on a copy, a new one each time
python3 tests/growth/sweep.py /root/run/medium medium.json              # all of it
python3 tests/growth/sweep.py /root/run/medium medium.json 'project'    # only what matches
python3 tests/growth/table.py medium.json large.json        # what grows; --all, --state first|again|mail
python3 tests/growth/table.py large.json --sql 'record, project'        # its statements
python3 tests/growth/causes.py medium.json large.json 40
python3 tests/growth/holds.py /root/run/medium holds.json    # the longest writes of each operation
```

`tests/test_growth.py` runs the same list on two small stores in the test set and fails when something new grows.
Compare steps and pages between runs, not milliseconds. An operation with 0 steps had nothing to do on this data: that
says nothing about it.

## Before a fix goes in

- The answers are the same as before on the same store, on more than one size.
- **The same on a store with sealed messages**, in a test. There SQL sees only the plain fields of a message
  (`PLAIN_METADATA` in `machine/message_seal.py`) and gets nothing for the others, without an error: a condition on one of them is
  quietly never true. Read the rows and decide in Python. The made-up stores here are sealed.
- Steps and pages at two sizes, before and after, and also after one new mail.
- What is not there: a person with no messages, a kind the account never had, a word nobody wrote. Looking for something
  that isn't there often reads everything.
- Its line is off `KNOWN` in `tests/test_growth.py`.
