"""One small change to a store, outside any build: python3 bench/graph/change.py STORE_FOLDER new|recent|delete N

new: N history rows on random days of the past year (the worst spread); recent: N signals of the last day, as a sync
brings them; delete: N history rows marked deleted."""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import stores  # noqa: E402

if __name__ == '__main__':
    folder, what, n = Path(sys.argv[1]).resolve(), sys.argv[2], int(sys.argv[3])
    harness = stores.ready(folder)
    import machine.main as machine_main
    store = machine_main.Store(folder / 'store' / 'events.sqlite')
    rows = harness.Rows(''.join(c for c in folder.name if c.isalpha())[0], seed=n + len(what))
    rows.n = 10_000_000  # ids no row of the store has
    if what == 'new':
        store.commit_page('work', None, [rows.row(rows.when(31, 395)) for _ in range(n)], record_sync=False, history=True)
    elif what == 'recent':
        store.commit_page('work', {}, [rows.row(rows.when(0, 1)) for _ in range(n)], record_sync=False)
    else:
        with store.connect() as db:
            db.execute('UPDATE events SET deleted=1 WHERE id IN (SELECT id FROM events WHERE history=1 AND deleted=0 ORDER BY id LIMIT ?)', (n,))
