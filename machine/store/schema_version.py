"""The database's schema version: `PRAGMA user_version` says which schema a database is at, and `schema_migrations`
keeps one row per step that brought it there (its number, what it was, when, what it did). An export's manifest
carries it (moving.py), so an archive says which schema wrote it, and a newer program opening an older database
knows where it starts.

Tables are made with CREATE TABLE IF NOT EXISTS and columns added when missing, so the schema needs no numbered step
to come into being. What gets a number is the set of tables: a pull request that adds, renames or drops a table
raises SCHEMA_VERSION, adds its line to MIGRATIONS and sets TABLES_DIGEST, and tests/test_schema_version.py fails
until it does. A column added to a table that exists keeps the number: older rows have NULL or its default there,
as every reader already expects.

A step that changes data (a drop, a backfill) is a function in STEPS. It runs once, in the store's start-up
transaction, and its note says what it did. A database newer than the code (after a rollback) keeps its number:
nothing is undone, and the newer code's rows stay."""
import hashlib

import timeutil

SCHEMA_VERSION = 5

MIGRATIONS = {
    1: 'Baseline: the tables of machine/export/inventory.py; network_sent (no code since 2026-10-21) dropped when empty',
    2: 'private_gone: ids of private messages that went (an exclusion or Delete permanently), for the knowledge export',
    3: 'note_versions: earlier versions of USER.md and MEMORY.md (note_history.py), a new table, empty',
    4: "r2_*: the R2 check's own run database (evals/regeneration/rebuild.py), listed; a Machine's tables are unchanged",
    5: 'whatsapp_voice_notes: what a WhatsApp voice note said, written down (whatsapp_voice.py)',
}

# tables_digest(machine/export/inventory.TABLES) at SCHEMA_VERSION
TABLES_DIGEST = '13eb256714c935d96852aaf30d96c30951ef0d2ef5117d94ae178f86a73d766f'


def tables_digest(names):
    return hashlib.sha256('\n'.join(sorted(names)).encode()).hexdigest()


def _drop_network_sent(db):
    """network_sent: which Network questions went out, kept for one day in October 2026 (ids and times, no text);
    the code that wrote and read it is gone. Dropped when empty; with a row left it stays, and exports as it is."""
    if not db.execute("SELECT 1 FROM sqlite_master WHERE type='table' AND name='network_sent'").fetchone():
        return 'network_sent: not there'
    left = db.execute('SELECT count(*) FROM network_sent').fetchone()[0]
    if left:
        return f'network_sent: kept, {left} row(s)'
    db.execute('DROP TABLE network_sent')
    return 'network_sent: dropped, empty'


STEPS = {1: _drop_network_sent}


def version(db):
    return db.execute('PRAGMA user_version').fetchone()[0]


def ensure(db):
    """Bring the database to SCHEMA_VERSION: each step above its version once, with its row, then user_version.
    Returns the version the database is at (a newer one is left as it is)."""
    db.execute('CREATE TABLE IF NOT EXISTS schema_migrations(version INTEGER PRIMARY KEY,name TEXT NOT NULL,at TEXT NOT NULL,note TEXT)')
    have = version(db)
    if have >= SCHEMA_VERSION:
        return have
    for number in sorted(n for n in MIGRATIONS if have < n <= SCHEMA_VERSION):
        step = STEPS.get(number)
        db.execute('INSERT OR IGNORE INTO schema_migrations(version,name,at,note) VALUES(?,?,?,?)',
                   (number, MIGRATIONS[number], timeutil.stamp(), step(db) if step else None))
    db.execute(f'PRAGMA user_version={int(SCHEMA_VERSION)}')
    return SCHEMA_VERSION
