"""Recurring work The Machine could take over (flag `takeover`, off): the single times machine/routines/drains.py counted, grouped by what
kind of work they are.

- work_kinds: one kind of work in one area. `label` (what it is) and `procedure` (how the owner does it, as learned) are sealed; `state` a
  code; kept 26 weeks after the last time.
- work_kind_items: which counted time (time_drain_times.ref) is of which kind. It goes with that time.

When the message or to-do behind a time is deleted, what was learned from it goes too: the kind's procedure is emptied, to be learned again
from what is left, and a kind with no time left goes whole. A time that only grew old takes nothing along."""
from __future__ import annotations

FLAG = 'takeover'
SCHEMA = (
    'CREATE TABLE IF NOT EXISTS work_kinds(id TEXT PRIMARY KEY,area TEXT NOT NULL,label TEXT,procedure TEXT,state TEXT NOT NULL,'
    'first_at TEXT NOT NULL,last_at TEXT NOT NULL,looked_at TEXT,finding_id TEXT)',
    'CREATE TABLE IF NOT EXISTS work_kind_items(ref TEXT PRIMARY KEY,kind_id TEXT NOT NULL) WITHOUT ROWID',
    'CREATE INDEX IF NOT EXISTS work_kind_items_kind ON work_kind_items(kind_id)',
    'CREATE TRIGGER IF NOT EXISTS work_kind_source_gone AFTER DELETE ON time_drain_times '
    'WHEN NOT EXISTS(SELECT 1 FROM events WHERE id=old.event_id AND deleted=0) AND NOT EXISTS(SELECT 1 FROM suggestions WHERE id=old.suggestion_id) BEGIN '
    'UPDATE work_kinds SET procedure=NULL WHERE id=(SELECT kind_id FROM work_kind_items WHERE ref=old.ref); '
    'DELETE FROM work_kinds WHERE id=(SELECT kind_id FROM work_kind_items WHERE ref=old.ref) '
    'AND NOT EXISTS(SELECT 1 FROM work_kind_items i WHERE i.kind_id=work_kinds.id AND i.ref<>old.ref); '
    'DELETE FROM work_kind_items WHERE ref=old.ref; END',
    'CREATE TRIGGER IF NOT EXISTS work_kind_time_gone AFTER DELETE ON time_drain_times '
    'WHEN EXISTS(SELECT 1 FROM events WHERE id=old.event_id AND deleted=0) OR EXISTS(SELECT 1 FROM suggestions WHERE id=old.suggestion_id) BEGIN '
    'DELETE FROM work_kind_items WHERE ref=old.ref; END')


def ensure(db):
    for sql in SCHEMA:
        db.execute(sql)


def drop_triggers(db):
    """Takes the triggers away, for a rebuild of the events table they read (ensure puts them back)."""
    db.execute('DROP TRIGGER IF EXISTS work_kind_source_gone')
    db.execute('DROP TRIGGER IF EXISTS work_kind_time_gone')


def look(db, *given):
    """What is worked out by plain code in a process that only reads (machine/steps_apart.py finder)."""
    return {}
