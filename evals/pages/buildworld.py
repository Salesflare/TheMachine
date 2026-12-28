import sys
from pathlib import Path
import run_queries
f = Path(sys.argv[1]) / 'world.sqlite'
f.unlink(missing_ok=True)
app, *_ = run_queries.world_app(sys.argv[1])
with app.store.connect() as db:
    print('built:', db.execute('SELECT count(*) FROM events').fetchone()[0], 'events')
