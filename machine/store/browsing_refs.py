"""The owner's browsing (machine/kinds.py BROWSING) is never a to-do's evidence, a result's, a project's message,
a stage move's, a relation's or a Graph link. A preparation can get private context at its start, separate from
its evidence (docs/sources.md, Browser history).

One place for it, at the store, always by the event's kind in the events table, never by an id's form in a list:
- kept and ids: every reader of stored evidence drops browsing, whatever was stored before this rule ("42", 42.0 and
  42 are the same event to SQLite, and here).
- refuse: every writer is told first, in words it can act on.
- ensure: triggers on the tables that hold one event id in a column (links, moves, a project's stage, relations) and
  on a to-do's and a decision's evidence list: a row naming browsing is never written there, whoever writes it.

Only ids and kinds here: no words, nothing sealed."""
import json
import re

from machine.kinds import BROWSING, BROWSING_REFUSED
from machine.owner_error import OwnerError

if not all(re.fullmatch(r'[a-z_]+\.[a-z_]+', k) for k in BROWSING):  # written into the triggers below as they are
    raise ValueError(BROWSING)
_IN = '(' + ','.join(f"'{k}'" for k in BROWSING) + ')'
_ONE = '(SELECT kind FROM events WHERE id=new.{col}) IN ' + _IN
_LIST = ("EXISTS(SELECT 1 FROM json_each(CASE WHEN json_valid(new.{col}) THEN new.{col} ELSE '[]' END) j "
         "JOIN events e ON e.id=j.value WHERE e.kind IN " + _IN + ")")  # the same match as kept: 42, "42" and 42.0 alike
_KINDS = json.dumps(list(BROWSING))

# (trigger, table, when it fires, the condition, what it does)
_LINKS = ('event_projects', 'graph_events', 'graph_history_events')
_REFUSE = "RAISE(ABORT,'" + BROWSING_REFUSED.replace("'", "''") + "')"
TRIGGERS = (
    *[(f'browsing_never_{t}', t, 'BEFORE INSERT', _ONE.format(col='event_id'), 'RAISE(IGNORE)') for t in _LINKS],
    *[(f'browsing_never_{t}', t, 'BEFORE INSERT', _ONE.format(col='event_id'), _REFUSE) for t in ('project_moves', 'graph_relations')],
    # a to-do's and a decision's evidence: many readers take these lists, so no writer may store one there
    *[(f'browsing_never_{t}_{op.split()[0].lower()}', t, f'BEFORE {op}', _LIST.format(col='event_ids'), _REFUSE)
      for t in ('suggestions', 'card_uses') for op in ('INSERT', 'UPDATE OF event_ids')],
    ('browsing_never_project_stage', 'projects', 'BEFORE UPDATE OF stage_event_id,next_step_event_id',
     f"(new.stage_event_id IS NOT old.stage_event_id AND {_ONE.format(col='stage_event_id')}) OR "
     f"(new.next_step_event_id IS NOT old.next_step_event_id AND {_ONE.format(col='next_step_event_id')})", _REFUSE),
)
EVIDENCE_TRIGGER = 'browsing_never_kept_version_evidence'  # a kept version's evidence: its own module makes it (proposals.keep_out)
TRIGGER_NAMES = (*[t[0] for t in TRIGGERS], EVIDENCE_TRIGGER)


def _found(db, event_ids):
    """(positions in the list, event ids) of the owner's browsing, matched by SQLite as the events table's id."""
    listed = [e for e in event_ids or () if isinstance(e, (int, float, str)) and not isinstance(e, bool)]
    if not listed:
        return set(), set(), listed
    rows = db.execute('SELECT j.key,e.id FROM json_each(?) j JOIN events e ON e.id=j.value '
                      'WHERE e.kind IN (SELECT value FROM json_each(?))', (json.dumps(listed), _KINDS)).fetchall()
    return {listed_at for listed_at, _ in rows}, {event_id for _, event_id in rows}, listed


def ids(db, event_ids):
    """Of these event ids, the owner's browsing's (as the events table's ids)."""
    return _found(db, event_ids)[1]


def kept(db, event_ids):
    """These ids in their order, without the owner's browsing: what every reader of stored evidence goes through."""
    at, _, listed = _found(db, event_ids)
    if not at:
        return list(event_ids or ())
    return [e for i, e in enumerate(listed) if i not in at]


def refuse(db, event_ids, error=OwnerError):
    """A writer's check first, in words it can act on: none of these is the owner's browsing."""
    if ids(db, event_ids):
        raise error(BROWSING_REFUSED)


def _tables(db):
    return {r[0] for r in db.execute("SELECT name FROM sqlite_master WHERE type='table'")}


def ensure(db):
    """Each trigger, on the tables there (again on a later start, for a table made since), and the index legacy reads."""
    tables, made = _tables(db), {r[0] for r in db.execute("SELECT name FROM sqlite_master WHERE type='trigger'")}
    if 'events' in tables:
        db.execute(INDEX)
    for name, table, when, condition, action in TRIGGERS:
        if table in tables and name not in made and 'events' in tables:
            db.execute(f'CREATE TRIGGER {name} {when} ON {table} WHEN {condition} BEGIN SELECT {action}; END')
    from machine.store import proposals  # here: proposals' own imports reach the store modules that import this one
    proposals.keep_out(db, EVIDENCE_TRIGGER, _IN)


INDEX = f'CREATE INDEX IF NOT EXISTS events_browsing ON events(id) WHERE kind IN {_IN}'  # empty without Browser history
_B = f'SELECT id FROM events WHERE kind IN {_IN}'  # the index's own words: each start counts, and read all of events 8 times
LEGACY = {  # what a Machine kept before the rule, counted the way the triggers match: reported, never rewritten
    'suggestions': "SELECT count(*) FROM suggestions s, json_each(CASE WHEN json_valid(s.event_ids) THEN s.event_ids ELSE '[]' END) j "
                   'WHERE j.value IN (' + _B + ')',
    'card_uses': "SELECT count(*) FROM card_uses c, json_each(CASE WHEN json_valid(c.event_ids) THEN c.event_ids ELSE '[]' END) j "
                 'WHERE j.value IN (' + _B + ')',
    'event_projects': 'SELECT count(*) FROM event_projects WHERE event_id IN (' + _B + ')',
    'graph_events': 'SELECT count(*) FROM graph_events WHERE event_id IN (' + _B + ')',
    'graph_history_events': 'SELECT count(*) FROM graph_history_events WHERE event_id IN (' + _B + ')',
    'project_moves': 'SELECT count(*) FROM project_moves WHERE event_id IN (' + _B + ')',
    'graph_relations': 'SELECT count(*) FROM graph_relations WHERE event_id IN (' + _B + ')',
    'projects': 'SELECT count(*) FROM projects WHERE stage_event_id IN (' + _B + ') OR next_step_event_id IN (' + _B + ')',
}


def legacy(db):
    """How many references to the owner's browsing the evidence and link tables hold from before the rule."""
    if not db.execute(_B).fetchone():  # the first one is enough
        return 0  # no browsing here, so nothing refers to it: each start read every link of every table to find that
    tables = _tables(db)
    from machine.store import proposals  # a kept version's evidence: its own module counts it
    return sum(db.execute(sql).fetchone()[0] for table, sql in LEGACY.items() if table in tables) + proposals.evidence_on_browsing(db)


def drop(db):
    """Takes the triggers away, for a rebuild of the events table they read (ensure puts them back)."""
    for name in TRIGGER_NAMES:
        db.execute(f'DROP TRIGGER IF EXISTS {name}')
