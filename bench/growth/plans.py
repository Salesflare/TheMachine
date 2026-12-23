"""Every statement the test suite recorded, planned by SQLite on a large made-up store: which read a whole large table.
python3 plans.py REC_FOLDER STORE_FOLDER OUT.json   (run in a checkout; writes nothing to the store)"""
import collections, glob, json, os, re, sys
sys.path[:0] = ['tests/growth', 'tests', '.']
import app_profile
rec, folder, out = sys.argv[1:4]
seen = collections.defaultdict(set)
for f in glob.glob(rec + '/*.json'):
    try:
        for r in json.load(open(f))['rows']:
            sql, place = r[0], r[1]
            if not str(place).startswith('tests/') and re.match(r'\s*(SELECT|WITH|UPDATE|DELETE|INSERT)', sql, re.I):
                seen[re.sub(r'IN \((\?,)+\?\)', 'IN (?)', sql)].add(re.sub(r':\d+ ', ' ', str(place)))
    except Exception as e:
        print('skipped', f, type(e).__name__)
app = app_profile.app_of(folder)
found, bad = [], collections.Counter()
LOW = {'account_id', 'kind', 'deleted', 'history', 'direct', 'status', 'source', 'n', 'side'}
with app.store.connect() as db:
    db.execute('PRAGMA query_only=ON')
    big = {}
    for (t,) in [(r[0],) for r in db.execute("SELECT name FROM sqlite_master WHERE type='table'")]:
        try:
            n = db.execute(f'SELECT count(*) FROM (SELECT 1 FROM "{t}" LIMIT 5001)').fetchone()[0]
        except Exception:
            continue
        if n > 5000:
            big[t] = n
    for t in big:
        big[t] = db.execute(f'SELECT count(*) FROM "{t}"').fetchone()[0] if not t.startswith('event_search') else 0
    print('large tables', big)
    for sql, places in seen.items():
        n = 0
        while True:
            try:
                plan = [tuple(r)[3] for r in db.execute('EXPLAIN QUERY PLAN ' + sql, (None,) * n)]
                break
            except Exception as e:
                m = re.search(r'uses (\d+), and there are', str(e))
                if m and int(m[1]) != n:
                    n = int(m[1]); continue
                bad[re.sub(r"[\"'].*|: .*", '', str(e))[:60]] += 1; plan = []
                break
        alias = {a: t for t, a in re.findall(r'(?:FROM|JOIN|,|UPDATE|INTO)\s+"?(\w+)"?(?:\s+(?:AS\s+)?(\w+))?', sql, re.I) if a}
        for line in plan:
            m = re.match(r'(SCAN|SEARCH) (\w+)(.*)', line)
            if not m:
                continue
            t = alias.get(m[2], m[2])
            if t not in big or big[t] < 5000:
                continue
            cols = re.findall(r'(\w+)(=|>|<)', m[3])
            if m[1] == 'SCAN' or (cols and all(c in LOW for c, _ in cols)):
                found.append([t, line, sorted(places), sql])
json.dump(found, open(out, 'w'))
print('statements', len(seen), 'not planned', dict(bad), 'flagged', len(found))
os._exit(0)
