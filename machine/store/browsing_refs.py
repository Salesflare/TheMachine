"""The owner's browsing (machine/kinds.py BROWSING) is read only in their own Search, Ask and Talk: never a to-do's
evidence, a result's, a project's message, a stage move's or a Graph link, so never in what an agent, a preparation,
a card chat, a result check, a Fleet or a connected AI reads through those (docs/sources.md, Browser history).

One place for it, at the store:
- ids, kept and refuse: the Python side, for a writer's own words back (refuse) and the few readers of stored lists
  that are not kept in a table (a result check's ids, sealed with it: kept).
- ensure: triggers on every table and list that holds a message as evidence or a link. A row naming browsing is
  never written, whoever writes it: links are left out (RAISE IGNORE), and evidence lists and moves are refused
  (RAISE ABORT, BROWSING_REFUSED).
- unlink: the one-time cleanup of what was stored before (Store.unlink_browsing, after a copy of the database). An
  evidence row's delete redacts the words that rested on it (proposals.py's trigger), so a kept version says no more.

Only ids and kinds here: no words, nothing sealed."""
import json
import re

from machine.kinds import BROWSING, BROWSING_REFUSED
from machine.owner_error import OwnerError

if not all(re.fullmatch(r'[a-z_]+\.[a-z_]+', k) for k in BROWSING):  # written into the triggers below as they are
    raise ValueError('A browsing kind the triggers cannot hold')
_IN = '(' + ','.join(f"'{k}'" for k in BROWSING) + ')'
_LIST = ("EXISTS(SELECT 1 FROM json_each(CASE WHEN json_valid(new.{col}) THEN new.{col} ELSE '[]' END) j "
         "JOIN events e ON e.id=j.value WHERE e.kind IN " + _IN + ")")
_ONE = '(SELECT kind FROM events WHERE id=new.{col}) IN ' + _IN

# (trigger, table, when it fires, the condition, what it does)
_LINKS = ('event_projects', 'graph_events', 'graph_history_events')
_REFUSE = "RAISE(ABORT,'" + BROWSING_REFUSED.replace("'", "''") + "')"
TRIGGERS = (
    *[(f'browsing_never_{t}', t, 'BEFORE INSERT', _ONE.format(col='event_id'), 'RAISE(IGNORE)') for t in _LINKS],
    *[(f'browsing_never_{t}_{op.split()[0].lower()}', t, f'BEFORE {op}', _LIST.format(col='event_ids'), _REFUSE)
      for t in ('suggestions', 'card_uses') for op in ('INSERT', 'UPDATE OF event_ids')],
    ('browsing_never_project_moves', 'project_moves', 'BEFORE INSERT', _ONE.format(col='event_id'), _REFUSE),
    ('browsing_never_project_stage', 'projects', 'BEFORE UPDATE OF stage_event_id,next_step_event_id',
     f"(new.stage_event_id IS NOT old.stage_event_id AND {_ONE.format(col='stage_event_id')}) OR "
     f"(new.next_step_event_id IS NOT old.next_step_event_id AND {_ONE.format(col='next_step_event_id')})", _REFUSE),
)
EVIDENCE_TRIGGER = 'browsing_never_kept_version_evidence'  # a kept version's evidence: its own module makes it (proposals.keep_out)
TRIGGER_NAMES = (*[t[0] for t in TRIGGERS], EVIDENCE_TRIGGER)


def _numbers(event_ids):
    out = []
    for e in event_ids or ():
        try:
            out.append(int(e))
        except (TypeError, ValueError):
            continue
    return out


def ids(db, event_ids):
    """Of these event ids, the owner's browsing's."""
    found = sorted(set(_numbers(event_ids)))
    if not found:
        return set()
    return {r[0] for r in db.execute('SELECT id FROM events WHERE id IN (SELECT value FROM json_each(?)) '
                                     'AND kind IN (SELECT value FROM json_each(?))', (json.dumps(found), json.dumps(list(BROWSING))))}


def kept(db, event_ids):
    """These ids in their order, without the owner's browsing."""
    event_ids = list(event_ids or ())
    browsing = ids(db, event_ids)
    return [e for e in event_ids if not (isinstance(e, (int, str)) and str(e).lstrip('-').isdigit() and int(e) in browsing)]


def refuse(db, event_ids, error=OwnerError):
    """A writer's check first, in words it can act on: none of these is the owner's browsing."""
    if ids(db, event_ids):
        raise error(BROWSING_REFUSED)


def _tables(db):
    return {r[0] for r in db.execute("SELECT name FROM sqlite_master WHERE type='table'")}


def ensure(db):
    """Each trigger, on the tables there (again on a later start, for a table made since)."""
    tables, made = _tables(db), {r[0] for r in db.execute("SELECT name FROM sqlite_master WHERE type='trigger'")}
    for name, table, when, condition, action in TRIGGERS:
        if table in tables and name not in made and 'events' in tables:
            db.execute(f'CREATE TRIGGER {name} {when} ON {table} WHEN {condition} BEGIN SELECT {action}; END')
    from machine.store import proposals  # here: proposals' own imports reach the store modules that import this one
    proposals.keep_out(db, EVIDENCE_TRIGGER, _IN)


def drop(db):
    """Takes the triggers away, for a rebuild of the events table they read (ensure puts them back)."""
    for name in TRIGGER_NAMES:
        db.execute(f'DROP TRIGGER IF EXISTS {name}')


FOUND = {  # what unlink changes, counted first: whether a copy of the database is due
    'suggestions': f'SELECT count(DISTINCT suggestion_id) FROM ref_suggestion_events WHERE ref IN (SELECT id FROM events WHERE kind IN {_IN})',
    'card_uses': f'SELECT count(DISTINCT decision_id) FROM ref_card_use_events WHERE ref IN (SELECT id FROM events WHERE kind IN {_IN})',
    'graph_unnamed': f'SELECT count(DISTINCT key) FROM ref_graph_unnamed_events WHERE ref IN (SELECT id FROM events WHERE kind IN {_IN})',
    'board_backfill_asks': f'SELECT count(*) FROM ref_board_backfill_ask_events WHERE ref IN (SELECT id FROM events WHERE kind IN {_IN})',
    **{t: f'SELECT count(*) FROM {t} WHERE event_id IN (SELECT id FROM events WHERE kind IN {_IN})' for t in (*_LINKS, 'project_moves')},
    'projects': f'SELECT count(*) FROM projects WHERE stage_event_id IN (SELECT id FROM events WHERE kind IN {_IN}) '
                f'OR next_step_event_id IN (SELECT id FROM events WHERE kind IN {_IN})',
}


def found(db):
    """{table: rows naming browsing}, only the ones with any."""
    tables, out = _tables(db), {}
    for table, sql in FOUND.items():
        side = re.search(r'FROM (ref_[a-z_]+)', sql)
        if table in tables and (not side or side.group(1) in tables):
            n = db.execute(sql).fetchone()[0]
            if n:
                out[table] = n
    from machine.store import proposals
    if proposals.evidence_on(db, BROWSING):
        out['kept versions'] = proposals.evidence_on(db, BROWSING)
    return out


_LISTS = {table: (f'SELECT rowid,event_ids FROM {table} WHERE event_ids IS NOT NULL', f'UPDATE {table} SET event_ids=? WHERE rowid=?')
          for table in ('suggestions', 'card_uses', 'graph_unnamed', 'board_backfill_asks')}  # fixed names only


def _lists(db, table, browsing):
    """Every list of this table that holds browsing, written again without it."""
    read, write = _LISTS[table]
    changed = 0
    for rowid, value in db.execute(read).fetchall():
        try:
            listed = json.loads(value)
        except (TypeError, ValueError):
            continue
        if not isinstance(listed, list):
            continue
        left = [e for e in listed if not (isinstance(e, int) and not isinstance(e, bool) and e in browsing)]
        if len(left) != len(listed):
            db.execute(write, (json.dumps(left), rowid))
            changed += 1
    return changed


def unlink(db):
    """Once: every stored reference to the owner's browsing removed, in the caller's write. Returns {table: rows}."""
    tables = _tables(db)
    browsing = {r[0] for r in db.execute('SELECT id FROM events WHERE kind IN (SELECT value FROM json_each(?))', (json.dumps(list(BROWSING)),))}
    if not browsing:
        return {}
    done = {}
    for table in _LISTS:
        if table in tables:
            done[table] = _lists(db, table, browsing)
    for table in (*_LINKS, 'project_moves'):
        if table in tables:
            # a move keeps its stage; only the message (and its words) that showed it go
            done[table] = db.execute(f'UPDATE project_moves SET event_id=NULL,reason=NULL WHERE event_id IN (SELECT id FROM events WHERE kind IN {_IN})').rowcount \
                if table == 'project_moves' else db.execute(f'DELETE FROM {table} WHERE event_id IN (SELECT id FROM events WHERE kind IN {_IN})').rowcount
    from machine.store import proposals
    done['kept versions'] = proposals.evidence_on(db, BROWSING, drop=True)  # what rested on one is redacted with it
    if 'projects' in tables:
        done['projects'] = db.execute(f'UPDATE projects SET stage_event_id=NULL,stage_reason=NULL WHERE stage_event_id IN (SELECT id FROM events WHERE kind IN {_IN})').rowcount + \
            db.execute(f'UPDATE projects SET next_step_event_id=NULL WHERE next_step_event_id IN (SELECT id FROM events WHERE kind IN {_IN})').rowcount
    return {t: n for t, n in done.items() if n}
