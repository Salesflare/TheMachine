"""What a to-do's session holds, item by item as the model gets it, in The Machine's own database: the next run in the
same session (the owner's note in its chat, a continued task) continues from here. Not run_record.py, which keeps what
a person reads of a run. No model reasoning is kept. Items folded into a summary stay, marked.

Before this is ever on for someone: `item` holds what messages say, so it joins message_seal.DERIVED, retention and the
delete paths (experience.py) first."""
from __future__ import annotations

import json

import journal_scrub

SCHEMA = '''CREATE TABLE IF NOT EXISTS runtime_items(
  id INTEGER PRIMARY KEY,session TEXT NOT NULL,run_id TEXT NOT NULL,item TEXT NOT NULL,folded INTEGER NOT NULL DEFAULT 0,at TEXT NOT NULL);
CREATE INDEX IF NOT EXISTS runtime_items_session ON runtime_items(session,folded);
CREATE INDEX IF NOT EXISTS runtime_items_run ON runtime_items(run_id);'''
LOST = 'Interrupted before its result was known. Check what is there now before doing it again.'


class Record:
    def __init__(self, connect, session, run_id, now):
        self.connect, self.session, self.run_id, self.now = connect, session, run_id, now
        with connect() as db:
            db.executescript(SCHEMA)

    def items(self):
        """The session so far. A call whose result never came (the app stopped in the middle) gets one that says so:
        the API refuses a call without."""
        with self.connect() as db:
            items = [json.loads(row[0]) for row in db.execute('SELECT item FROM runtime_items WHERE session=? AND folded=0 ORDER BY id', (self.session,))]
        answered = {i['call_id'] for i in items if i.get('type') == 'function_call_output'}
        out = []
        for item in items:
            out.append(item)
            if item.get('type') == 'function_call' and item['call_id'] not in answered:
                out.append({'type': 'function_call_output', 'call_id': item['call_id'], 'output': json.dumps({'error': LOST})})
        return out

    def add(self, items):
        with self.connect() as db:
            self._write(db, items)

    def fold(self, items):
        """These items in the place of everything so far (engine/src/run.rs fold)."""
        with self.connect() as db:
            db.execute('UPDATE runtime_items SET folded=1 WHERE session=?', (self.session,))
            self._write(db, items)

    def _write(self, db, items):
        db.executemany('INSERT INTO runtime_items(session,run_id,item,at) VALUES(?,?,?,?)',
                       [(self.session, self.run_id, journal_scrub.dumps(db, item, keep=('call_id', 'type', 'name'), ensure_ascii=False), self.now())
                        for item in items if item.get('type') != 'reasoning'])


def known(connect, run_id):
    """Whether this loop ever ran this run: after a restart, one that is no longer running is lost."""
    with connect() as db:
        db.executescript(SCHEMA)
        return db.execute('SELECT 1 FROM runtime_items WHERE run_id=? LIMIT 1', (run_id,)).fetchone() is not None
