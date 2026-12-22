"""Does the harness's "history rows edited at their source" change any stored row? python3 bench/graph/edit_case_check.py EMPTY_FOLDER"""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import stores  # noqa: E402

folder = Path(sys.argv[1]).resolve()
folder.mkdir(parents=True)
h = stores.ready(folder)
store, rows = h.make(folder / 'store', 'h', 200, live=50)


def stored():
    with store.connect() as db:
        return {r[0]: tuple(r[1:]) for r in db.execute('SELECT source_id,occurred_at,metadata,version FROM events')}


batch = [rows.row(rows.when(31, 395)) for _ in range(20)]
store.commit_page('work', None, batch, record_sync=False, history=True)
before = stored()
store.commit_page('work', None, [{**rows.row(rows.when(31, 395)), 'source_id': r['source_id']} for r in batch], record_sync=False, history=True)
after = stored()
print('rows sent again with other people and another day: 20; stored rows that changed:', sum(before[k] != after[k] for k in before), 'new rows:', len(after) - len(before))
