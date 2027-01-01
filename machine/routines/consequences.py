"""What follows from a change (flag `consequences`, off): a flight that moved, an appointment that changed, a date somebody was promised.

The change itself is a finding of maker `consequences` (machine/store/findings.py). finding_parts has what it affects, one row each: `text`
sealed, `sure` certain or maybe, the message (`event_id`) or the record (`ref`: a code and an id) that says so, which version of its step
was made (`revision`) and where it stands (`state`: open, sent, waiting, done, not needed). A part goes with its finding, and with its message."""
from __future__ import annotations

FLAG = 'consequences'
SCHEMA = (
    'CREATE TABLE IF NOT EXISTS finding_parts(finding_id TEXT NOT NULL,n INTEGER NOT NULL,text TEXT,sure TEXT NOT NULL,event_id INTEGER,ref TEXT,'
    "revision INTEGER NOT NULL DEFAULT 1,state TEXT NOT NULL DEFAULT 'open',at TEXT NOT NULL,PRIMARY KEY(finding_id,n))",
    'CREATE INDEX IF NOT EXISTS finding_parts_event ON finding_parts(event_id) WHERE event_id IS NOT NULL',
    'CREATE TRIGGER IF NOT EXISTS finding_part_event_deleted AFTER UPDATE OF deleted ON events WHEN new.deleted=1 BEGIN '
    'DELETE FROM finding_parts WHERE event_id=new.id; END',
    'CREATE TRIGGER IF NOT EXISTS finding_part_event_gone AFTER DELETE ON events BEGIN DELETE FROM finding_parts WHERE event_id=old.id; END',
    'CREATE TRIGGER IF NOT EXISTS finding_parts_gone AFTER DELETE ON findings BEGIN DELETE FROM finding_parts WHERE finding_id=old.id; END')


def ensure(db):
    for sql in SCHEMA:
        db.execute(sql)


def look(db, *given):
    """What is worked out by plain code in a process that only reads (machine/steps_apart.py finder)."""
    return {}
