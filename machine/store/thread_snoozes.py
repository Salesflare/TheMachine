"""Durable mail thread moves, shared with the reply-and-snooze worker."""


def ensure(db):
    db.execute('''CREATE TABLE IF NOT EXISTS thread_snoozes(
        job_id TEXT PRIMARY KEY,account_id TEXT NOT NULL,thread_id TEXT NOT NULL,until TEXT NOT NULL,
        status TEXT NOT NULL,error TEXT,attempts INTEGER NOT NULL DEFAULT 0,retry_at TEXT,
        created_at TEXT NOT NULL,updated_at TEXT NOT NULL,anchor TEXT,operation TEXT)''')
    columns = {r[1] for r in db.execute('PRAGMA table_info(thread_snoozes)')}
    if 'anchor' not in columns:
        db.execute('ALTER TABLE thread_snoozes ADD COLUMN anchor TEXT')
    if 'operation' not in columns:
        db.execute('ALTER TABLE thread_snoozes ADD COLUMN operation TEXT')


def end_inbox_move(db, choice, stamp, why):
    # Cancel a move that hasn't happened. A snooze already applied goes back via the existing worker.
    db.execute("UPDATE thread_snoozes SET status='returned' WHERE job_id=? AND status='queued'", (choice,))
    if why != 'replace':
        db.execute("UPDATE thread_snoozes SET until=?,retry_at=NULL WHERE job_id=? AND status='snoozed'", (stamp, choice))
    if why == 'undo':
        db.execute("UPDATE thread_snoozes SET status='restore',retry_at=NULL WHERE job_id=? AND status='archived'", (choice,))


def inbox_move(db, choice, account, thread, state, until, stamp, anchor, previous):
    inherited = previous and db.execute("SELECT 1 FROM thread_snoozes WHERE job_id=? AND status='snoozed'", (previous,)).fetchone()
    if inherited:
        db.execute("UPDATE thread_snoozes SET status='returned' WHERE job_id=?", (previous,))
    db.execute('''INSERT INTO thread_snoozes(job_id,account_id,thread_id,until,status,created_at,updated_at,anchor,operation)
                  VALUES(?,?,?,?,?,?,?,?,?)''',
               (choice, account, thread, until or stamp, 'snoozed' if inherited and until else 'queued', stamp, stamp,
                anchor, 'done_after_snooze' if inherited and not until else state))


def inbox_result(db, choice, status, stamp):
    """The provider write ran outside the transaction; catch Undo or a reply that raced it."""
    if status not in ('archived', 'snoozed'):
        return status
    ended = db.execute('SELECT ended_by FROM inbox_state WHERE id=?', (choice,)).fetchone()
    if not ended or not ended[0]:
        return status
    if ended[0] != 'replace':
        if status == 'archived':
            return 'restore'
        db.execute('UPDATE thread_snoozes SET until=? WHERE job_id=?', (stamp, choice))
    elif status == 'snoozed':
        db.execute("UPDATE thread_snoozes SET operation='done_after_snooze' WHERE operation='done' AND status='queued' "
                   'AND job_id IN (SELECT id FROM inbox_state WHERE previous_id=? AND ended_at IS NULL)', (choice,))
        return 'returned'
    return status
