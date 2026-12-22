"""A store as a Machine that has run for over a year has it: every message came in live, none is history.
python3 bench/graph/mature.py COPY_OF_A_MADE_STORE (changed in place)."""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import stores  # noqa: E402

folder = Path(sys.argv[1]).resolve()
stores.ready(folder)
import machine.main as machine_main  # noqa: E402

store = machine_main.Store(stores.database(folder))
with store.connect() as db:
    print('rows that were history and are signals now:', db.execute('UPDATE events SET history=0,analyzed_version=version WHERE history=1').rowcount)
