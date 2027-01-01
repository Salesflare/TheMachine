"""What the proactive work found before it is a to-do: one memory for the look back (machine/routines/look_further.py), what follows from
a change (machine/routines/consequences.py) and recurring work to take over (machine/routines/takeover.py).

To-dos already remember what was shown and what the owner said to it. This keeps the rest: what was found and not shown, why, and what rests.
Nothing in here is shown anywhere, and none of it has a way to the Team Graph, a Fleet, Family answers or a connected AI.

- findings: one matter. `state`: found (to check), waiting (passed, no room yet), shown (suggestion_id is its to-do), dropped (the gate said
  no, `reason` says why in a code), resting (the owner's no). `text` is sealed JSON ({'title', 'why', 'step', 'line', 'quotes', ...}), gone as soon as
  a finding is dropped. `matter` is a hash of what it is about. `noes` counts the owner's noes, `no_at` the last.
- finding_events: the messages it rests on. `role`: a code of its maker's.
- finding_state: how far each connection was looked at, the month's purse and which veins rest: a code by maker, connection and name.

- finding_parts: what a change affects, one row each. `id` is the part's own and never moves to another part; `n`, its place, can change with
  a new look. `text` sealed, `sure` certain or maybe, the message (`event_id`) or the record (`ref`: a code and an id) that says so, which
  version of its step was made (`revision`) and where it stands (`state`: PART_STATES). A part goes with its finding, and with its message.

Two tables more stand with who writes them: work_kinds and work_kind_items (takeover.py).

A message that goes takes its finding_events row along, and with it every finding not shown yet that rested on it; a shown one loses its
words, which may quote that message, and goes when no message of it is left. A to-do that goes takes its finding."""
from __future__ import annotations

FLAG = 'findings'  # doubles, caps and the gate for the three that run already (Connect the dots, What changed?, Discoveries)
FLAGS = ('look_further', 'consequences', 'takeover')  # one per finder
MAKERS = (*FLAGS, 'dots', 'what_changed', 'discover')
STATES = ('found', 'waiting', 'shown', 'dropped', 'resting')
PART_STATES = ('open', 'sent', 'waiting', 'done', 'skipped')
SCHEMA = (
    'CREATE TABLE IF NOT EXISTS findings(id TEXT PRIMARY KEY,maker TEXT NOT NULL,vein TEXT NOT NULL,area TEXT NOT NULL,matter TEXT NOT NULL,'
    'state TEXT NOT NULL,value INTEGER,sure INTEGER,tie INTEGER NOT NULL DEFAULT 0,due TEXT,text TEXT,newest_at TEXT,found_at TEXT NOT NULL,'
    'looked_at TEXT,looks INTEGER NOT NULL DEFAULT 0,mark TEXT,shown_at TEXT,suggestion_id TEXT,reason TEXT,noes INTEGER NOT NULL DEFAULT 0,'
    'no_at TEXT,tokens INTEGER NOT NULL DEFAULT 0)',
    'CREATE INDEX IF NOT EXISTS findings_matter ON findings(matter)',
    'CREATE INDEX IF NOT EXISTS findings_state ON findings(state,maker)',
    'CREATE INDEX IF NOT EXISTS findings_todo ON findings(suggestion_id) WHERE suggestion_id IS NOT NULL',
    'CREATE TABLE IF NOT EXISTS finding_events(finding_id TEXT NOT NULL,event_id INTEGER NOT NULL,role TEXT,PRIMARY KEY(finding_id,event_id)) WITHOUT ROWID',
    'CREATE INDEX IF NOT EXISTS finding_events_event ON finding_events(event_id)',
    "CREATE TABLE IF NOT EXISTS finding_state(maker TEXT NOT NULL,account_id TEXT NOT NULL DEFAULT '',name TEXT NOT NULL,value TEXT,at TEXT NOT NULL,"
    'PRIMARY KEY(maker,account_id,name)) WITHOUT ROWID',
    'CREATE TRIGGER IF NOT EXISTS finding_event_deleted AFTER UPDATE OF deleted ON events WHEN new.deleted=1 BEGIN '
    'DELETE FROM finding_events WHERE event_id=new.id; END',
    'CREATE TRIGGER IF NOT EXISTS finding_event_gone AFTER DELETE ON events BEGIN DELETE FROM finding_events WHERE event_id=old.id; END',
    'CREATE TRIGGER IF NOT EXISTS finding_loses_event AFTER DELETE ON finding_events BEGIN '
    "DELETE FROM findings WHERE id=old.finding_id AND (state IN ('found','waiting') OR NOT EXISTS(SELECT 1 FROM finding_events WHERE finding_id=old.finding_id)); "
    'UPDATE findings SET text=NULL WHERE id=old.finding_id; END',
    'CREATE TRIGGER IF NOT EXISTS finding_gone AFTER DELETE ON findings BEGIN DELETE FROM finding_events WHERE finding_id=old.id; END',
    'CREATE TRIGGER IF NOT EXISTS finding_todo_gone AFTER DELETE ON suggestions BEGIN DELETE FROM findings WHERE suggestion_id=old.id; END',
    'CREATE TABLE IF NOT EXISTS finding_parts(id TEXT PRIMARY KEY,finding_id TEXT NOT NULL,n INTEGER NOT NULL,text TEXT,sure TEXT NOT NULL,event_id INTEGER,'
    "ref TEXT,revision INTEGER NOT NULL DEFAULT 1,state TEXT NOT NULL DEFAULT 'open',at TEXT NOT NULL)",
    'CREATE INDEX IF NOT EXISTS finding_parts_finding ON finding_parts(finding_id,n)',
    'CREATE INDEX IF NOT EXISTS finding_parts_event ON finding_parts(event_id) WHERE event_id IS NOT NULL',
    'CREATE TRIGGER IF NOT EXISTS finding_part_event_deleted AFTER UPDATE OF deleted ON events WHEN new.deleted=1 BEGIN '
    'DELETE FROM finding_parts WHERE event_id=new.id; END',
    'CREATE TRIGGER IF NOT EXISTS finding_part_event_gone AFTER DELETE ON events BEGIN DELETE FROM finding_parts WHERE event_id=old.id; END',
    'CREATE TRIGGER IF NOT EXISTS finding_parts_gone AFTER DELETE ON findings BEGIN DELETE FROM finding_parts WHERE finding_id=old.id; END')


def ensure(db):
    for sql in SCHEMA:
        db.execute(sql)


# What the finders write against, agreed in the first commit so that the three are built side by side. Until the rest of this module
# is here each gives its empty answer: nothing known, nothing kept, no room.

def known(db, area, event_ids, people=()):
    """What is there already on the matter of these messages, in any state: [{'what': 'todo' or 'finding', 'id', 'status', 'at', 'same':
    'event', 'conversation' or 'people'}], the closest first. Look here before any model is asked."""
    return []


def add(db, maker, vein, area, text, event_ids, value, sure, matter=None):
    """Keeps a finding (state `found`) and gives its id, or None when the matter rests, was refused for good or is there already.
    text: {'title', 'why', 'step', 'line' (the gate's one sentence), 'quotes': [{'event_id', 'quote'}], ...}. matter: what it is about, when the messages alone don't say it
    (a change's own key). In the caller's write transaction."""
    return None


def room(db, maker, now):
    """How many more this maker may show now."""
    return 0


def left(db, config):
    """Dollars left in this month's purse, the three together."""
    return 0.0


def spend(db, config, tokens_in, tokens_out, model):
    """Takes a turn's tokens from the purse; gives the dollars it was."""
    return 0.0


def show(app, finding_id, key, steps=None):
    """Makes the to-do of a finding that passed the gate, or adds to the open one on the same matter: its id, or None when there is no
    room or it isn't true any more. The only way from a finding to a to-do. key: the to-do's own dedupe key."""
    return None


def keep_parts(db, finding_id, parts):
    """Writes what a change affects after a look: [{'id' (None for a new one), 'text', 'sure', 'event_id', 'ref'}], in the order to show them.
    One that keeps its id keeps its state; one sent, done or skipped is never taken away. Gives their ids. In the caller's write transaction."""
    return []


def part_state(db, part_id, state):
    """Where a part stands now (PART_STATES); True when it changed. A skip goes through skip_part."""
    return False


# What Chat, the welcome and the robot read of a to-do that was made from a finding

def parts(db, suggestion_id):
    """[{'id', 'n', 'text', 'sure', 'state'}] in their order, [] for a to-do without. Keep the id, never the place: a new look can change it."""
    return []


def skip_part(app, part_id):
    """The one way to skip a part, for a tap, voice and typing alike. Cancels nothing that was sent and approves nothing. True when it is skipped."""
    return False


def line(db, suggestion_id):
    """One sentence of at most 140 characters that says the finding, in the owner's language, or None. It goes with the finding's words."""
    return None


def unasked(db, suggestion_id):
    """True for a to-do `show` made, until the owner presses Do it or Start preparing on it."""
    return False
