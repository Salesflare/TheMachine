"""Every statement the test suite recorded, planned with and without SQLite's statistics: which plans change on a large table.
A real Machine has none (data.py), so the second plan is what runs there; a store with them shows what the same query could do.
python3 statistics_plans.py REC_FOLDER STORE_WITH STORE_WITHOUT OUT.json   (reads both stores, writes to neither)"""
import collections, glob, json, os, re, sys
sys.path[:0] = [os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'core')]
import app_profile  # noqa: E402
rec, with_, without, out = sys.argv[1:5]
seen = collections.defaultdict(set)
for f in glob.glob(rec + '/*.json'):
    for r in json.load(open(f))['rows']:
        if not str(r[1]).startswith(('tests/', 'bench/')) and re.match(r'\s*(SELECT|WITH|UPDATE|DELETE|INSERT)', r[0], re.I):
            seen[re.sub(r'IN \((\?,)+\?\)', 'IN (?)', r[0])].add(re.sub(r':\d+ ', ' ', str(r[1])))


def plan(db, sql):
    n = 0
    while True:
        try:
            return [tuple(r)[3] for r in db.execute('EXPLAIN QUERY PLAN ' + sql, (None,) * n)]
        except Exception as error:  # noqa: BLE001 - how many values it wants
            wants = re.search(r'uses (\d+), and there are', str(error))
            if wants and int(wants[1]) != n:
                n = int(wants[1])
                continue
            return None


plans = []
for folder in (with_, without):
    app = app_profile.app_of(folder)
    with app.store.connect() as db:
        if not plans:
            big = {t for (t,) in db.execute("SELECT name FROM sqlite_master WHERE type='table' AND sql NOT LIKE 'CREATE VIRTUAL%'").fetchall()
                   if db.execute(f'SELECT count(*) FROM (SELECT 1 FROM "{t}" LIMIT 3001)').fetchone()[0] > 3000}
        print(folder, 'statistics:', db.execute("SELECT count(*) FROM sqlite_master WHERE name='sqlite_stat1'").fetchone()[0], 'large tables', len(big))
        plans.append({sql: plan(db, sql) for sql in seen})
found = []
for sql, places in seen.items():
    a, b = plans[0][sql], plans[1][sql]
    if a is None or a == b:
        continue
    alias = {}
    for t, x in re.findall(r'(?:FROM|JOIN|,|UPDATE|INTO)\s+"?(\w+)"?(?:\s+(?:AS\s+)?(\w+))?', sql, re.I):
        alias[t] = t
        if x and x.upper() not in ('WHERE', 'ON', 'SET', 'ORDER', 'GROUP', 'JOIN', 'LEFT', 'INDEXED', 'NOT', 'CROSS', 'LIMIT', 'USING', 'UNION', 'INNER'):
            alias[x] = t
    lines = [x for x in b if (m := re.match(r'(?:SCAN|SEARCH) (\w+)', x)) and alias.get(m[1], m[1]) in big and x not in a]
    if lines:
        found.append({'places': sorted(places), 'sql': sql, 'with': a, 'without': b, 'lines': lines})
with open(out, 'w') as f:
    json.dump(found, f, indent=1)
print(len(seen), 'statements,', sum(p is None for p in plans[0].values()), 'not planned,', sum(plans[0][s] != plans[1][s] for s in seen), 'plans differ,', len(found), 'on a large table')
sys.stdout.flush()
os._exit(0)
